"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  block arms_lo shifted 0.5 um                    -> ports (17 arms off their star array ports)
    b  route wg_in_a20 deleted                          -> ports (star array port and switchback input unmated)
    c  second copy of sb_r_a20, 0.3 um up               -> wg (overlap between the two switchback copies)
    d  2 um gap cut across rib_l_a20                    -> optical (arm WG broken into two pieces)
    e  checks with a 600 um bend minimum                -> bends (every switchback and route corner)
    f  rib_l_a20 rebuilt with a 4 deg kink              -> bends (tangent break on a smooth section)
    g  wg_in_a20 rebuilt with 10 um Euler corners       -> bends (route radius below the 20 um route floor, above the
                                                           6 um switchback exception)
    h  M2 box 0.3 um from the edge of pad t05           -> metal (spacing below the 2 um minimum)
    i  2 um gap cut across signal run run_a20          -> metal (split: the lead and the near piece of the run,
                                                           bridged by the lead joint, are cut off from the far piece
                                                           and its line to the pad)
    j  M2 bridge between pads t05 and t06               -> metal (short: two signal nets on one island)
    k  riser labels of sig_a20 / sig_a21 swapped        -> metal (each name on an island its withheld line does not
                                                           bridge: split)
    l  signal run run_a20 deleted                       -> metal (split: with both run ports gone, neither withheld
                                                           part has two drawn ends, so the lead and the pad of sig_a20
                                                           are two unbridged islands; the lead end itself is not OPEN,
                                                           it is the drawn end of the withheld lead joint)
    m  VIA1 removed from the phase-shifter cell         -> metal (heaters without their two M2 contacts)
    n  rib_l_a20 rebuilt with a 2 deg kink              -> bends (just above the 1.6 deg smooth-section turn limit)
    o  labels sig_a05 and sig_a06 swapped at both ends  -> nets (consistent swap; the metal checks pass)
    p  names rib_l_a20 and rib_r_a20 swapped            -> conn (each section lies on the other's connection)
    q  one VIA1 removed from phase shifter 20 only      -> metal (one heater strip with a single contact)
    r  straight pass 8 of sb_r_a20 deleted              -> optical (arm 20 broken inside its switchback)
    s  port o2 of sb_r_a20 defined 0.5 um off its guide -> ports (switchback and output route unmated)
    t  riser of sec_a32 cut next to the wedge           -> metal (the detached sector, with its neck port, is an open
                                                           terminal)
    u  sector of sec_a32 deleted down to its riser stub -> ports (the neck port has no metal)
    active  doped heater strips (HEATER) of phase shifters 1 and 35 (shared cell) shifted 10 um across the rib
            -> active (FAR: 4 strips beyond 1.4 um)
No etch case: the process has no etch-only layer (the rib slab is drawn as SLAB90, not as an etch).
Ports for the rebuilt sections are read from the GDS given by --gds (default outputs/layout.gds).
Run from the repository root:
    uv run python -m pic_layouts.chips.gehl2017-si-awg-1ghz.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import argparse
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
TOP = "gehl2017_si_awg_1ghz"  # holds the net labels
GDS = CHIP / "outputs" / "layout.gds"
PKG = "pic_layouts.chips.gehl2017-si-awg-1ghz"
W = 1.0


@cache
def _gds() -> Path:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--gds", type=Path)
    a, _ = ap.parse_known_args()
    return a.gds or GDS


@cache
def _layout():
    chipcfg.use(CHIP)
    return ck.load(_gds())


@cache
def _ports(cell: str) -> dict[str, tuple[np.ndarray, float]]:
    kc = _layout().kcl[cell]
    return {p.name: (np.array(p.center, float) * kc.kcl.dbu, float(p.orientation)) for p in kc.ports}


@cache
def _plan():
    cfg = chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.plan").Plan(cfg.um_per_px())


def _set_wg(v: Variant, cell: str, C: np.ndarray) -> None:
    sh = v.cell(cell).shapes(v.layer("WG"))
    for s in [s for s in sh.each() if not s.is_text()]:
        s.delete()
    sh.insert(kdb.Region(kdb.DPath([kdb.DPoint(*q) for q in C], W, 0, 0).polygon().to_itype(v.dbu)))


def kinked_straight(cell: str, deg: float):
    """A straight section rebuilt from its ports with the part past 80 % turned by `deg`: one tangent break."""

    def f(v: Variant) -> None:
        P = _ports(cell)
        a, b = P["o1"][0], P["o2"][0]
        k = a + 0.8 * (b - a)
        L = float(np.hypot(*(b - k)))
        u = (b - a) / np.hypot(*(b - a))
        t = math.radians(deg)
        R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        _set_wg(v, cell, np.array([a, k, k + L * (R @ u)]))

    return f


def tight_route(cell: str, radius: float):
    """Rebuild a two-port route as a Manhattan path with Euler corners of `radius`."""

    def f(v: Variant) -> None:
        eul = importlib.import_module(f"{PKG}.cells.euler")
        P = _ports(cell)
        a, b = P["o1"][0], P["o2"][0]
        ym = (a[1] + b[1]) / 2
        C = eul.smooth(np.array([a, [a[0], ym], [b[0], ym], b]), [radius, radius])
        _set_wg(v, cell, C)

    return f


def sb_copy(v: Variant) -> None:
    i = v.inst("arm20", "sb_r_a20")
    v.cell("arm20").insert(kdb.DCellInstArray(i.cell_index, i.dcplx_trans * kdb.DCplxTrans(0.0, 0.3)))


def cut_rib(v: Variant) -> None:
    bb = kdb.Region(v.cell("rib_l_a20").shapes(v.layer("WG"))).bbox().to_dtype(v.dbu)
    x = (bb.left + bb.right) / 2
    v.cut_metal("rib_l_a20", "WG", (x - 1.0, bb.bottom - 1.0, x + 1.0, bb.top + 1.0))


def _trace(n: int) -> list[np.ndarray]:
    p = _plan()
    k = next(a.k for a in p.arms if a.n == n)
    return next([np.asarray(q, float) for q in pts] for kk, _r, _i, pts in p.signal_traces() if kk == k)


def trace_cut(n: int):
    """Cut a 2 um gap across the middle of the signal run's longest segment (the row run)."""

    def f(v: Variant) -> None:
        pts = _trace(n)
        k = int(np.argmax([np.hypot(*(q - p)) for p, q in zip(pts, pts[1:], strict=False)]))
        m = (pts[k] + pts[k + 1]) / 2
        vert = abs(pts[k + 1][0] - pts[k][0]) < 1e-6
        box = (m[0] - 10, m[1] - 1, m[0] + 10, m[1] + 1) if vert else (m[0] - 1, m[1] - 10, m[0] + 1, m[1] + 10)
        v.cut_metal(f"run_a{n:02d}", "M2", box)

    return f


def pad_spacing(v: Variant) -> None:
    bb = v.inst("dc", "pad_t05").dbbox()
    y = (bb.bottom + bb.top) / 2
    v.add_box("dc", "M2", (bb.left - 5.3, y - 2.0, bb.left - 0.3, y + 2.0))


def pad_short(v: Variant) -> None:
    a, b = v.inst("dc", "pad_t05").dbbox(), v.inst("dc", "pad_t06").dbbox()
    y = (a.bottom + a.top) / 2
    v.add_box("dc", "M2", (a.right - 1.0, y - 2.0, b.left + 1.0, y + 2.0))


def _riser_label(n: int) -> tuple[float, float]:
    p = _plan()
    return p.riser_label(next(a.k for a in p.arms if a.n == n))


def swap_pad_end(a: int, b: int):
    """Swap the names of the riser labels of two signal nets (the heater-end labels keep theirs)."""

    def f(v: Variant) -> None:
        pa, pb = _riser_label(a), _riser_label(b)
        na, nb = f"sig_a{a:02d}", f"sig_a{b:02d}"
        sa = min(v._texts(TOP, rf"^{na}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pa))
        sb = min(v._texts(TOP, rf"^{nb}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pb))
        ta, tb = sa.dtext, sb.dtext
        ta.string, tb.string = nb, na
        sa.dtext, sb.dtext = ta, tb

    return f


def _copy_cell(v: Variant, src_name: str, new_name: str) -> kdb.Cell:
    src = v.cell(src_name)
    new = v.layout.create_cell(new_name)
    new.copy_tree(src)
    for m in src.each_meta_info():
        new.add_meta_info(kdb.LayoutMetaInfo(m.name, m.value, m.description, True))
    return new


def one_heater_via(v: Variant) -> None:
    """ps_a20 only: its cell replaced by a copy of phase_shifter without the upper-left contact's VIA1."""
    new = _copy_cell(v, "phase_shifter", "phase_shifter_negtest_a20")
    sh = new.shapes(v.layer("VIA1"))
    gone = [s for s in sh.each() if abs(s.dbbox().left + 0.5) < 1e-3 and abs(s.dbbox().bottom - 2.3) < 1e-3]
    if len(gone) != 1:
        raise ValueError(f"expected one VIA1 at (-0.5, 2.3), found {len(gone)}")
    gone[0].delete()
    v.inst("arm20", "ps_a20").cell_index = new.cell_index()


def cut_pass(i_pass: int):
    """Delete one straight pass of sb_r_a20 (local y = 12 i) between the two bend ends."""

    def f(v: Variant) -> None:
        b = v.cell("sb_r_a20").dbbox()
        y = 12.0 * i_pass
        v.cut_metal("sb_r_a20", "WG", (6.2, y - 0.6, b.right - 6.4, y + 0.6))

    return f


def move_port_meta(cell: str, port: str, dx: float, dy: float):
    """Shift one port's definition (cell meta info) by (dx, dy) um; geometry unchanged."""

    def f(v: Variant) -> None:
        c = v.cell(cell)
        for m in list(c.each_meta_info()):
            if m.name.startswith("kfactory:ports:") and isinstance(m.value, dict) and m.value.get("name") == port:
                val = dict(m.value)
                t = val["trans"]
                val["trans"] = kdb.Trans(t.rot, t.is_mirror(), t.disp.x + round(dx / v.dbu),
                                         t.disp.y + round(dy / v.dbu))
                c.add_meta_info(kdb.LayoutMetaInfo(m.name, val, m.description, True))
                return
        raise KeyError(port)

    return f


def _riser_cut_y(v: Variant, net: str, raw_y: float) -> tuple[float, float]:
    """x of the riser label of `net` and the GDS y (um) on its riser where the raw picture px y reaches raw_y
    (walking from the label towards the wedge)."""
    fr = chipcfg.use(CHIP).frame
    labs = [(t.dtext.x, t.dtext.y) for t in v._texts(TOP, rf"^{net}$", "NET_LABEL")]
    xl, yl = max(labs, key=lambda q: q[1])               # top pads: the riser label is the highest label of the net
    y = yl
    while fr.um_to_px(xl, y)[1] < raw_y:
        y -= 0.5
    return xl, y


def riser_cut_near_wedge(v: Variant) -> None:
    """sec_a32 (top-right wedge, top pad 15): 3 um cut across its riser at raw y 190.8 px, next to the wedge, so the
    detached sector lies between the pad row and the column."""
    xl, y = _riser_cut_y(v, "sig_a32", 190.8)
    v.cut_metal("sec_a32", "M2", (xl - 100, y - 3.0, xl + 100, y))


def sector_deleted(v: Variant) -> None:
    """sec_a32: everything of its wedge sector deleted, only the riser stub above raw y 190.8 px kept."""
    xl, y = _riser_cut_y(v, "sig_a32", 190.8)
    c, li = v.cell("sec_a32"), v.layer("M2")
    keep = kdb.Region(c.shapes(li)).merged() & kdb.Region(kdb.DBox(xl - 100, y, xl + 100, y + 400).to_itype(v.dbu))
    for s in [s for s in c.shapes(li).each() if not s.is_text()]:
        s.delete()
    c.shapes(li).insert(keep)


def no_heater_via(v: Variant) -> None:
    sh = v.cell("phase_shifter").shapes(v.layer("VIA1"))
    if sum(1 for _ in sh.each()) == 0:
        raise ValueError("phase_shifter has no VIA1 shapes")
    sh.clear()


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block arms_lo shifted 0.5 um", lambda v: v.move("top", "arms_lo", 0.5)),
    Case("b", "ports", "route wg_in_a20 deleted", lambda v: v.delete_instance("arm20", "wg_in_a20")),
    Case("c", "wg", "second copy of sb_r_a20 0.3 um up", sb_copy),
    Case("d", "optical", "2 um gap cut across rib_l_a20", cut_rib),
    Case("e", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("f", "bends", "rib_l_a20 rebuilt with a 4 deg kink", kinked_straight("rib_l_a20", 4.0)),
    Case("g", "bends", "wg_in_a20 rebuilt with 10 um corners", tight_route("wg_in_a20", 10.0)),
    Case("h", "metal", "M2 box 0.3 um from pad t05", pad_spacing),
    Case("i", "metal", "2 um gap across signal run run_a20", trace_cut(20)),
    Case("j", "metal", "M2 bridge between pads t05 and t06", pad_short),
    Case("k", "metal", "riser labels of sig_a20 and sig_a21 swapped", swap_pad_end(20, 21)),
    Case("l", "metal", "signal run run_a20 deleted", lambda v: v.delete_instance("dc", "run_a20")),
    Case("m", "metal", "VIA1 removed from the phase-shifter cell", no_heater_via),
    Case("n", "bends", "rib_l_a20 rebuilt with a 2 deg kink", kinked_straight("rib_l_a20", 2.0)),
    Case("o", "nets", "labels sig_a05 and sig_a06 swapped at both ends",
         lambda v: v.swap_labels(TOP, "sig_a05", "sig_a06")),
    Case("p", "conn", "names rib_l_a20 and rib_r_a20 swapped", lambda v: v.swap_names("arm20", "rib_l_a20", "rib_r_a20")),
    Case("q", "metal", "one VIA1 removed from phase shifter 20", one_heater_via),
    Case("r", "optical", "straight pass 8 of sb_r_a20 deleted", cut_pass(8)),
    Case("s", "ports", "port o2 of sb_r_a20 defined 0.5 um off its guide", move_port_meta("sb_r_a20", "o2", 0.0, 0.5)),
    Case("t", "metal", "riser of sec_a32 cut next to the wedge", riser_cut_near_wedge),
    Case("u", "ports", "wedge sector of sec_a32 deleted down to its riser stub", sector_deleted),
    Case("active", "active", "doped heater strips of phase shifters 1 and 35 (shared cell) shifted 10 um",
         shift_device("arm35", "ps_a35", "HEATER", 0.0, 10.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
