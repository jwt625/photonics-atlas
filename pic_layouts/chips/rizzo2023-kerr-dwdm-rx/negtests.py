"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count; unmated optical ports count under `ports`, `optical` is WG
continuity inside port faces and along two-port routes). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  shift block bankB by 0.5 um                -> ports (feed B to ring B1 and the heater traces unmated)
    b  delete route dropA3                        -> ports (ring A3 drop and photodiode A3 input unmated)
    c  second copy of busA3, 0.3 um up            -> wg (overlap between the two bus copies)
    d  cut a 2 um gap across busA3                -> optical (bus WG broken into two pieces)
    e  checks with a 600 um bend minimum          -> bends (every route corner and the rings)
    f  busA3 rebuilt with a 4 deg kink            -> bends (tangent break on a smooth route)
    g  dropA3 rebuilt with 3 um Euler corners     -> bends (centre-line radius below the 5 um minimum)
    h  ring floor exception removed               -> bends (32 rings below the 5 um route minimum)
    i  M3 box 0.3 um from the edge of pad t6      -> metal (spacing below the 0.5 um minimum)
    j  2 um gap cut across trace tr_A3            -> metal (net heater_A3 split: pad-end and ring-end labels on two
                                                     islands)
    k  M3 bridge between pads t6 and t7           -> metal (short: heater_A1 and heater_B1 on one island)
    l  pad-end labels of heater_A3 / heater_A5 swapped -> metal (each trace island carries both names)
    m  trace tr_A3 deleted                        -> metal (net heater_A3 split: pad and ring heater lead left as two
                                                     islands). Deleting one of the two labels alone is not an error:
                                                     the island keeps the other label
    n  VIA1 removed from the ring heater cell     -> metal (heater without two M2 contacts)
    o  busA3 rebuilt with a 2 deg kink            -> bends (just above the 1.2 deg smooth-route turn limit)
    p  one heater-lead VIA2 removed on ring C4    -> metal (that heater's M2 run is left as a floating island; the
                                                     other 31 filters keep the shared cell)
    q  labels heater_C2 and heater_C3 swapped at both ends -> nets (consistent swap: the C2 trace carries heater_C3;
                                                     the name-set compare of `nets:` and the metal checks pass)
    r  names busA3 and busA4 swapped, geometry kept -> conn (each bus lies on the other's connection)
    active  loop heater comb (HEATER_C) shifted 20 um off the widened loop guide, all 3 loop heaters -> active (OFF-CORE)
    active_ring  ring heater disc (HEATER) shifted 20 um west, all 32 add-drop filters share the cell -> active (FAR,
                                                     gap about 10 um: the curved-piece gap once read 0 and passed)
Ports for the rebuilt routes are read from the GDS given by --gds (default outputs/layout.gds).
Run from the repository root:
    uv run python -m pic_layouts.chips.rizzo2023-kerr-dwdm-rx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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
GDS = CHIP / "outputs" / "layout.gds"
PKG = "pic_layouts.chips.rizzo2023-kerr-dwdm-rx"
W = 0.48


@cache
def _gds() -> Path:
    """The GDS under test: --gds from the command line, else the chip's built layout."""
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--gds", type=Path)
    a, _ = ap.parse_known_args()
    return a.gds or GDS


@cache
def _ports(cell: str) -> dict[str, tuple[np.ndarray, float]]:
    chipcfg.use(CHIP)
    kc = ck.load(_gds()).kcl[cell]
    return {p.name: (np.array(p.center, float) * kc.kcl.dbu, float(p.orientation)) for p in kc.ports}


def _set_wg(v: Variant, cell: str, C: np.ndarray) -> None:
    sh = v.cell(cell).shapes(v.layer("WG"))
    for s in [s for s in sh.each() if not s.is_text()]:
        s.delete()
    path = kdb.DPath([kdb.DPoint(*q) for q in C], W, 0, 0)
    sh.insert(kdb.Region(path.polygon().to_itype(v.dbu)))


def kinked_straight(cell: str, deg: float):
    """A straight route rebuilt from its ports with the part past 80 % turned by `deg`: one tangent break."""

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


def tight_sbend(cell: str, radius: float):
    """Rebuild a two-port S-bend route as a Manhattan path with Euler corners of `radius`."""

    def f(v: Variant) -> None:
        eul = importlib.import_module(f"{PKG}.cells.euler")
        P = _ports(cell)
        a, b = P["o1"][0], P["o2"][0]
        xm = (a[0] + b[0]) / 2
        C = eul.smooth(np.array([a, [xm, a[1]], [xm, b[1]], b]), [radius, radius])
        _set_wg(v, cell, C)

    return f


def bus_copy(v: Variant) -> None:
    i = v.inst("bankA", "busA3")
    v.cell("bankA").insert(kdb.DCellInstArray(i.cell_index, kdb.DTrans(0.0, 0.3)))


def cut_bus(v: Variant) -> None:
    bb = kdb.Region(v.cell("busA3").shapes(v.layer("WG"))).bbox().to_dtype(v.dbu)
    x = (bb.left + bb.right) / 2
    v.cut_metal("busA3", "WG", (x - 1.0, bb.bottom - 1.0, x + 1.0, bb.top + 1.0))


def _trace(name: str):
    dc = importlib.import_module(f"{PKG}.blocks.dc")
    chipcfg.use(CHIP)
    return next(t for t in dc.traces() if t.name == name)


def trace_cut(name: str):
    """Cut a 2 um gap across the middle of the trace's longest segment."""

    def f(v: Variant) -> None:
        pts = [np.asarray(p, float) for p in _trace(name).pts]
        k = int(np.argmax([np.hypot(*(q - p)) for p, q in zip(pts, pts[1:], strict=False)]))
        m = (pts[k] + pts[k + 1]) / 2
        vert = abs(pts[k + 1][0] - pts[k][0]) < 1e-6
        box = (m[0] - 5, m[1] - 1, m[0] + 5, m[1] + 1) if vert else (m[0] - 1, m[1] - 5, m[0] + 1, m[1] + 5)
        v.cut_metal(name, "M3", box)

    return f


def _pad_box(v: Variant, pid: str) -> kdb.DBox:
    return v.inst("dc", pid).dbbox()


def pad_spacing(v: Variant) -> None:
    bb = _pad_box(v, "dcpad_t6")
    y = (bb.bottom + bb.top) / 2
    v.add_box("dc", "M3", (bb.left - 5.3, y - 2.0, bb.left - 0.3, y + 2.0))


def pad_short(v: Variant) -> None:
    a, b = _pad_box(v, "dcpad_t6"), _pad_box(v, "dcpad_t7")
    y = (a.bottom + a.top) / 2
    v.add_box("dc", "M3", (a.right - 1.0, y - 2.0, b.left + 1.0, y + 2.0))


def swap_pad_end(a: str, b: str):
    """Swap the names of the pad-end labels of two heater nets (the ring-end labels keep theirs)."""

    def f(v: Variant) -> None:
        pa, pb = _trace(f"tr_{a}").pts[0], _trace(f"tr_{b}").pts[0]
        sa = min(v._texts("dc", rf"^heater_{a}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pa))
        sb = min(v._texts("dc", rf"^heater_{b}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pb))
        ta, tb = sa.dtext, sb.dtext
        ta.string, tb.string = f"heater_{b}", f"heater_{a}"
        sa.dtext, sb.dtext = ta, tb

    return f


def no_heater_via(v: Variant) -> None:
    cell = next(c for c in v.layout.each_cell() if c.name.startswith("ring_filter"))
    sh = cell.shapes(v.layer("VIA1"))
    n = sum(1 for _ in sh.each())
    if n == 0:
        raise ValueError("ring_filter has no VIA1 shapes")
    sh.clear()


def one_lead_via(bank: str, ring: str):
    """Give one ring its own copy of the filter cell and delete one VIA2 (heater-lead M2 to M3) in that copy."""

    def f(v: Variant) -> None:
        i = v.inst(bank, ring)
        old = v.layout.cell(i.cell_index)
        new = v.layout.create_cell(f"{old.name}_{ring}")
        new.copy_tree(old)
        sh = new.shapes(v.layer("VIA2"))
        vias = list(sh.each())
        if len(vias) < 2:
            raise ValueError(f"{old.name} has {len(vias)} VIA2 shapes")
        sh.erase(vias[0])
        i.cell_index = new.cell_index()

    return f


def _no_ring_exception(cfg: dict) -> None:
    cfg["bends"]["exceptions"] = []


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block bankB shifted 0.5 um", lambda v: v.move("top", "bankB", 0.5)),
    Case("b", "ports", "route dropA3 deleted", lambda v: v.delete_instance("bankA", "dropA3")),
    Case("c", "wg", "second copy of busA3 0.3 um up", bus_copy),
    Case("d", "optical", "2 um gap cut across busA3", cut_bus),
    Case("e", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("f", "bends", "busA3 rebuilt with a 4 deg kink", kinked_straight("busA3", 4.0)),
    Case("g", "bends", "dropA3 rebuilt with 3 um corners", tight_sbend("dropA3", 3.0)),
    Case("h", "bends", "ring floor exception removed", None, config=("checks.yaml", _no_ring_exception)),
    Case("i", "metal", "M3 box 0.3 um from pad t6", pad_spacing),
    Case("j", "metal", "2 um gap across trace tr_A3", trace_cut("tr_A3")),
    Case("k", "metal", "M3 bridge between pads t6 and t7", pad_short),
    Case("l", "metal", "pad-end labels of heater_A3 and heater_A5 swapped", swap_pad_end("A3", "A5")),
    Case("m", "metal", "trace tr_A3 deleted", lambda v: v.delete_instance("dc", "tr_A3")),
    Case("n", "metal", "VIA1 removed from the ring heater cell", no_heater_via),
    Case("o", "bends", "busA3 rebuilt with a 2 deg kink", kinked_straight("busA3", 2.0)),
    Case("p", "metal", "one heater-lead VIA2 removed on ring C4", one_lead_via("bankC", "ringC4")),
    Case("q", "nets", "labels heater_C2 and heater_C3 swapped at both ends",
         lambda v: v.swap_labels("dc", "heater_C2", "heater_C3")),
    Case("r", "conn", "names busA3 and busA4 swapped", lambda v: v.swap_names("bankA", "busA3", "busA4")),
    Case("active", "active", "loop heater comb shifted 20 um off the widened loop guide (all 3 loop heaters)",
         shift_device("deint", "s1_heater", "HEATER_C", 0.0, 20.0)),
    Case("active_ring", "active", "ring heater disc shifted 20 um west (all 32 add-drop filters share the cell)",
         shift_device("bankA", "ringA1", "HEATER", -20.0, 0.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
