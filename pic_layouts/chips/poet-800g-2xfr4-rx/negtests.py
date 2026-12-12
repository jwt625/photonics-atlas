"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count; unmated optical ports count under `ports`, `optical` is WG
continuity inside port faces and along two-port routes). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  shift block demux2 by 0.5 um               -> ports (demux2 o_lane1..4 to rx o_lane5..8 unmated, 8 ports)
    b  delete route demux1_in                     -> ports (input coupler and AWG input o2 unmated)
    c  move loop2_wg 80.6 um up onto loop1        -> wg (overlap with the outer loopback and its coupler)
    d  cut a 2 um gap across route demux1_out1    -> optical (route WG broken into two pieces)
    e  checks with a 600 um bend minimum          -> bends (every bend below 600 um: route corners, the 120 um arm fan
                                                     bends, star slab edges, smooth-route radius limits)
    f  M3 box 10 um left of the top pad row       -> metal (spacing below the 20 um minimum)
    g  demux1_out1 rebuilt with a 1 deg kink      -> bends (tangent break; the route otherwise smooth, 600 um corners)
    h  demux1_out1 rebuilt with 60 um corners     -> bends (centre-line radius below the 100 um minimum)
    i  cut a 2 um gap across AWG 1 arm 12         -> optical (arm WG broken into two pieces)
    j  2 deg kink in AWG 1 arm 12                 -> bends (tangent break on the arm centre line)
    k  second copy of AWG 1 arm 12, 0.3 um up     -> wg (overlap between sibling arms)
    l  AWG 2 output star shifted 0.5 um           -> ports (array and I/O ports of the star unmated)
    m  2 um gap cut across output line rf3_s1     -> metal (net rfout/rf3_s1 split: pad-end and TIA-end labels on two
                                                     islands)
    n  AU_PAD bridge from line rf1_s2 to pad 3    -> metal (short: signal rf1_s2 and ground gnd1 on one island)
    o  pad-end labels of rf3_s1 / rf3_s2 swapped  -> metal (each line island carries both names: short, and both
                                                     nets split). A swap of both ends of a channel passes metal
                                                     (names only) and fails nets (case u)
    p  2 um gap cut across strip pd3_s1           -> metal (net pdtia/pd3_s1 split: photodiode-end and TIA-end labels
                                                     on two islands)
    q  AU_PAD bridge across pair 2 (s1 to s2)     -> metal (short: pd2_s1 and pd2_s2 on one island)
    r  swap route names demux1_out1 / demux1_out2 -> conn (each route's ports on the other's pieces)
    s  swap strip labels pd1_s1 / pd2_s1          -> nets (netlist net not on its strip)
    t  swap strip labels pd1_s1 / pd1_s2          -> nets (inside one pair: each strip end is a port, so its own end)
    u  swap line labels rf1_s1 / rf1_s2 (both ends) -> nets (inside one channel, both ends: metal sees no change)
Run from the repository root:
    uv run python -m pic_layouts.chips.poet-800g-2xfr4-rx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import importlib
import math
import sys
from functools import cache
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import checks as ck
from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
GDS = CHIP / "outputs" / "layout.gds"


@cache
def _ports(cell: str) -> dict[str, tuple[np.ndarray, float]]:
    """Ports (um, orientation deg) of a cell of the built GDS, read back with the checks' loader."""
    chipcfg.use(CHIP)
    kc = ck.load(GDS).kcl[cell]
    return {p.name: (np.array(p.center, float) * kc.kcl.dbu, float(p.orientation)) for p in kc.ports}


def _set_wg(v: Variant, cell: str, reg: kdb.Region) -> None:
    sh = v.cell(cell).shapes(v.layer("WG"))
    for s in [s for s in sh.each() if not s.is_text()]:
        s.delete()
    sh.insert(reg)


def rebuilt(cell: str, radius: float, kink_deg: float = 0.0, lead: float = 400.0):
    """Replace a two-port route's WG by its own ports joined with Euler corners of `radius`; with kink_deg, the
    longest straight gets one vertex kinked by that angle."""
    def f(v: Variant) -> None:
        eul = importlib.import_module("pic_layouts.chips.poet-800g-2xfr4-rx.cells.euler")
        P = _ports(cell)
        (p0, o0), (p1, o1) = P["o1"], P["o2"]
        d0 = np.array([math.cos(math.radians(o0 + 180)), math.sin(math.radians(o0 + 180))])
        d1 = np.array([math.cos(math.radians(o1)), math.sin(math.radians(o1))])
        C = eul.smooth(np.array([p0, p0 + lead * d0, p1 - lead * d1, p1]), [radius, radius])
        if kink_deg:
            seg = np.hypot(*np.diff(C, axis=0).T)
            k = int(np.argmax(seg))
            u = (C[k + 1] - C[k]) / seg[k]
            m = (C[k] + C[k + 1]) / 2 + 0.5 * seg[k] * math.tan(math.radians(kink_deg) / 2) * np.array([-u[1], u[0]])
            C = np.vstack([C[:k + 1], m, C[k + 1:]])
        path = kdb.DPath([kdb.DPoint(*q) for q in C], 0.5, 0, 0)
        _set_wg(v, cell, kdb.Region(path.polygon().to_itype(v.dbu)))
    return f


def arm_kink(cell: str, deg: float):
    """Rebuild the arm from its own centre line (midpoints of the two polygon sides) with the part past 80 % of the
    centre-line length turned by `deg` about the point there: one tangent break, nothing else changed."""
    def f(v: Variant) -> None:
        polys = [sh.polygon for sh in v.cell(cell).shapes(v.layer("WG")).each() if sh.is_polygon()]
        if len(polys) != 1:
            raise ValueError(f"{cell}: expected one WG polygon, got {len(polys)}")
        P = np.array([[q.x, q.y] for q in polys[0].each_point_hull()], float) * v.dbu
        n = len(P) // 2
        side = np.hypot(*(P[:n] - P[::-1][:n]).T)
        if abs(side.min() - 0.5) > 0.01 or abs(side.max() - 0.5) > 0.01:
            raise ValueError(f"{cell}: polygon sides are not a 0.5 um path ({side.min():.3f}-{side.max():.3f})")
        C = (P[:n] + P[::-1][:n]) / 2
        k = int(0.8 * n)
        a = math.radians(deg)
        R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        C[k + 1:] = (C[k + 1:] - C[k]) @ R.T + C[k]
        path = kdb.DPath([kdb.DPoint(*q) for q in C], 0.5, 0, 0)
        _set_wg(v, cell, kdb.Region(path.polygon().to_itype(v.dbu)))
    return f


def arm_cut(cell: str):
    def f(v: Variant) -> None:
        bb = kdb.Region(v.cell(cell).shapes(v.layer("WG"))).bbox().to_dtype(v.dbu)
        x = (bb.left + bb.right) / 2
        v.cut_metal(cell, "WG", (x - 1.0, bb.bottom - 1.0, x + 1.0, bb.top + 1.0))
    return f


def arm_copy(v: Variant) -> None:
    i = v.inst("awg1", "awg1_arm12")
    v.cell("awg1").insert(kdb.DCellInstArray(i.cell_index, kdb.DTrans(0.0, 0.3)))


def cut_route(v: Variant) -> None:
    cell = v.inst("demux1", "demux1_out1").cell
    bb = kdb.Region(cell.shapes(v.layer("WG"))).bbox().to_dtype(v.dbu)
    x = (bb.left + bb.right) / 2
    v.cut_metal(cell.name, "WG", (x - 1.0, bb.bottom - 1.0, x + 1.0, bb.top + 1.0))


def _rf_px(k: int):
    plan = importlib.import_module("pic_layouts.chips.poet-800g-2xfr4-rx.blocks.plan")
    rfout = importlib.import_module("pic_layouts.chips.poet-800g-2xfr4-rx.blocks.rfout")
    chipcfg.use(CHIP)
    return plan, rfout.rf_lines_px(plan.raw())[k - 1]


def rf_cut(k: int, s: int):
    """Cut a 2 um gap across line s of channel k at its middle (the cut box spans the line only)."""
    def f(v: Variant) -> None:
        plan, pair = _rf_px(k)
        (_, _), (xm, ym), (xt, yt) = pair[s - 1]
        x, y = plan.P((xm + xt) / 2, (ym + yt) / 2)
        v.cut_metal(f"rf_out{k}_lines", "AU_PAD", (x - 1.0, y - 40.0, x + 1.0, y + 40.0))
    return f


def rf_short(v: Variant) -> None:
    """AU_PAD box from line rf1_s2 (x 110-112 px, y 99-101) onto the single pad 3 (y 106.6-115.6 px)."""
    plan, _ = _rf_px(1)
    (x0, y0), (x1, y1) = plan.P(107.0, 108.0), plan.P(112.0, 100.0)
    v.add_box("rfout", "AU_PAD", (float(x0), float(y0), float(x1), float(y1)))


def rf_swap_pad_end(k: int):
    """Swap the names of the two pad-end labels of channel k (the TIA-end labels keep theirs)."""
    def f(v: Variant) -> None:
        a = min(v._texts("rfout", rf"^rf{k}_s1$", "NET_LABEL"), key=lambda t: t.dtext.x)
        b = min(v._texts("rfout", rf"^rf{k}_s2$", "NET_LABEL"), key=lambda t: t.dtext.x)
        ta, tb = a.dtext, b.dtext
        ta.string, tb.string = f"rf{k}_s2", f"rf{k}_s1"
        a.dtext, b.dtext = ta, tb
    return f


def _pdtia_px(k: int):
    plan = importlib.import_module("pic_layouts.chips.poet-800g-2xfr4-rx.blocks.plan")
    pdtia = importlib.import_module("pic_layouts.chips.poet-800g-2xfr4-rx.blocks.pdtia")
    chipcfg.use(CHIP)
    return plan, pdtia.pair_boxes_px(plan.raw())[k - 1]


def pdtia_cut(k: int, s: int):
    """Cut a 2 um gap across strip s of pair k at its middle (the cut box spans that strip only)."""
    def f(v: Variant) -> None:
        plan, pr = _pdtia_px(k)
        (x0, x1), (y0, y1) = pr["x"], pr["strips"][s - 1]
        xa, ya = plan.P((x0 + x1) / 2, y1)
        _, yb = plan.P((x0 + x1) / 2, y0)
        v.cut_metal(f"pd_pair{k}_lines", "AU_PAD", (float(xa) - 1.0, float(ya), float(xa) + 1.0, float(yb)))
    return f


def pdtia_short(k: int):
    """AU_PAD box over the middle of pair k from its upper strip to its lower strip (across the thin line)."""
    def f(v: Variant) -> None:
        plan, pr = _pdtia_px(k)
        (x0, x1), (a, b) = pr["x"], pr["strips"]
        xm = (x0 + x1) / 2
        (xa, ya), (xb, yb) = plan.P(xm - 2.0, b[0] + 2.0), plan.P(xm + 2.0, a[1] - 2.0)
        v.add_box("pdtia", "AU_PAD", (float(xa), float(ya), float(xb), float(yb)))
    return f


def pad_spacing(v: Variant) -> None:
    bb = v.inst("frame", "pads_top").dbbox()
    y = (bb.bottom + bb.top) / 2
    v.add_box("frame", "M3", (bb.left - 30.0, y - 10.0, bb.left - 10.0, y + 10.0))


CASES = [
    Case("a", "ports", "block demux2 shifted 0.5 um", lambda v: v.move("top", "demux2", 0.5)),
    Case("b", "ports", "route demux1_in deleted", lambda v: v.delete_instance("demux1", "demux1_in")),
    Case("c", "wg", "loop2_wg moved 80.6 um up onto loop1", lambda v: v.move("loops", "loop2_wg", 0.0, 80.6)),
    Case("d", "optical", "2 um gap cut across demux1_out1", cut_route),
    Case("e", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("f", "metal", "M3 box 10 um from the top pad row", pad_spacing),
    Case("g", "bends", "demux1_out1 rebuilt with a 1 deg kink", rebuilt("demux1_out1", 600.0, 1.0)),
    Case("h", "bends", "demux1_out1 rebuilt with 60 um corners", rebuilt("demux1_out1", 60.0)),
    Case("i", "optical", "2 um gap across awg1_arm12", arm_cut("awg1_arm12")),
    Case("j", "bends", "2 deg kink in awg1_arm12", arm_kink("awg1_arm12", 2.0)),
    Case("k", "wg", "second copy of awg1_arm12 0.3 um up", arm_copy),
    Case("l", "ports", "awg2 output star shifted 0.5 um", lambda v: v.move("awg2", "awg2_star_out", 0.5)),
    Case("m", "metal", "2 um gap across output line rf3_s1", rf_cut(3, 1)),
    Case("n", "metal", "AU_PAD bridge from line rf1_s2 to ground pad 3", rf_short),
    Case("o", "metal", "pad-end labels of rf3_s1 and rf3_s2 swapped", rf_swap_pad_end(3)),
    Case("p", "metal", "2 um gap across strip pd3_s1", pdtia_cut(3, 1)),
    Case("q", "metal", "AU_PAD bridge across pair 2", pdtia_short(2)),
    Case("r", "conn", "route names demux1_out1 and demux1_out2 swapped",
         lambda v: v.swap_names("demux1", "demux1_out1", "demux1_out2")),
    Case("s", "nets", "strip labels pd1_s1 and pd2_s1 swapped", lambda v: v.swap_labels("pdtia", "pd1_s1", "pd2_s1")),
    Case("t", "nets", "strip labels pd1_s1 and pd1_s2 swapped", lambda v: v.swap_labels("pdtia", "pd1_s1", "pd1_s2")),
    Case("u", "nets", "line labels rf1_s1 and rf1_s2 swapped", lambda v: v.swap_labels("rfout", "rf1_s1", "rf1_s2")),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
