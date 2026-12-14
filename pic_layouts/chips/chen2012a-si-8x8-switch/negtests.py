"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a   shift block out3 by 0.5 um                                 -> ports (its seams to the network no longer meet)
    b   delete row segment p11_r0 in the network                   -> ports (taper and crossing ports unmated)
    c   move crossing x21_13 right by 2 um                         -> wg (crossing arm overlaps its row segments)
    d   checks with a 10 um bend minimum                           -> bends (every 9 um Euler bend reported)
    e   2 deg kink in input route wg_ri1                           -> bends (tangent break)
    h   M2 bridge between top pads pt001 and pt003                 -> metal (SHORT between two heater nets)
    i   heater net label in5_m1_h1 moved off its wire               -> metal (label not on metal)
    n   labels in5_m1_h1 and in5_m1_h2 swapped in metal_in          -> nets (consistent net swap)
    o   1 um slice cut across the top-bus run of signal line s_in5_m1_h1 -> metal (OPEN: the line splits)
    s   1 um M2 box across the gap of the in5_m1_h1 / in5_m1_h2 bus wires -> metal (SHORT between two heater nets)
    p2  names ri1 and ri2 swapped in inputs, geometry kept          -> conn
    p4  crossing x21_13 replaced by a bar (o1-o4, o2-o3), 2 um guides -> conn (the built-in rule: a crossing is one
        core piece; two separate 2 um guides fail it; a 6 um bar cannot be drawn as two separate guides here)
    p6  SHALLOW_ETCH box over the centre of every crossing core      -> etch
    p7  the shared crossing cell redrawn as a 2 um bar, all 784 crossings -> conn (the same one-piece rule)
    active  the upper-arm heater cell (HEATER) shifted 20 um away from both arms, all 112 placements
            -> active (OFF-CORE)

Run from the repository root:
    uv run python -m pic_layouts.chips.chen2012a-si-8x8-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import importlib
import math
import sys
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
PKG = "pic_layouts.chips.chen2012a-si-8x8-switch"
KINK_DEG = 2.0
BAR_W = 2.0  # bar guides 2 um wide: two 6 um Bezier guides would merge at the core centre (midpoints 3.5 um apart)


def _tent(pts: np.ndarray, deg: float) -> np.ndarray:
    C = np.asarray(pts, float).copy()
    seg = np.hypot(*np.diff(C, axis=0).T)
    k = int(np.argmax(seg))
    a, b = C[k], C[k + 1]
    t = (b - a) / seg[k]
    m = 0.5 * (a + b) + np.array([-t[1], t[0]]) * 0.5 * seg[k] * math.tan(math.radians(deg / 2))
    return np.vstack([C[: k + 1], m, C[k + 1 :]])


def kink_ri1(v: Variant) -> None:
    """Redraw the WG core of route cell wg_ri1 with a 2 deg tent in its longest straight (cell frame = instance frame
    inverted; width as built)."""
    plan = importlib.import_module(f"{PKG}.blocks.plan")
    common = importlib.import_module(f"{PKG}.cells.common")
    w = next(w for w in plan.plan().wires if w.id == "ri1")
    inv = v.inst("inputs", "ri1").dcplx_trans.inverted()
    pts = [inv * kdb.DPoint(float(x), float(y)) for x, y in _tent(w.pts, KINK_DEG)]
    c = v.cell("wg_ri1")
    li = v.layer("WG")
    c.shapes(li).clear()
    poly = common.path_polygon([(p.x, p.y) for p in pts], w.width)
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def _bus_run(mid: str) -> tuple[float, float, float]:
    """(y, x0, x1) of the horizontal top-bus run of signal line `mid` (plan geometry, um)."""
    plan = importlib.import_module(f"{PKG}.blocks.plan")
    m = next(m for m in plan.plan().metal if m.id == mid)
    b = m.lines[1]  # heater lead, bundle wire, pad lead
    (xa, ya), (xb, yb) = b[-2], b[-1]
    if abs(ya - yb) > 1e-6:
        raise ValueError(f"{mid}: last bundle segment is not horizontal")
    return float(ya), float(min(xa, xb)), float(max(xa, xb))


def cut_bus(v: Variant) -> None:
    y, x0, x1 = _bus_run("s_in5_m1_h1")
    xm = (x0 + x1) / 2
    v.cut_metal("s_in5_m1_h1", "M2", (xm - 0.5, y - 1.5, xm + 0.5, y + 1.5))


def short_bus(v: Variant) -> None:
    ya, a0, a1 = _bus_run("s_in5_m1_h1")
    yb, b0, b1 = _bus_run("s_in5_m1_h2")
    lo, hi = max(a0, b0), min(a1, b1)
    if hi - lo < 10.0 or abs(ya - yb) > 5.0:
        raise ValueError("in5_m1_h1 / in5_m1_h2: no parallel bus run")
    xm = (lo + hi) / 2
    v.add_box("metal_in", "M2", (xm - 0.5, min(ya, yb), xm + 0.5, max(ya, yb)))


def pad_bridge(v: Variant) -> None:
    a, b = v.inst("metal_in", "pt001").dbbox(), v.inst("metal_in", "pt003").dbbox()
    yc = a.center().y
    v.add_box("metal_in", "M2", (a.right - 2.0, yc - 5.0, b.left + 2.0, yc + 5.0))


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block out3 shifted 0.5 um", lambda v: v.move("top", "out3", 0.5)),
    Case("b", "ports", "row segment p11_r0 deleted", lambda v: v.delete_instance("network", "p11_r0")),
    Case("c", "wg", "crossing x21_13 moved 2 um right", lambda v: v.move("network", "x21_13", 2.0)),
    Case("d", "bends", "10 um bend minimum", None, extra=["--min-radius", "10"]),
    Case("e", "bends", f"{KINK_DEG:g} deg kink in wg_ri1", kink_ri1),
    Case("h", "metal", "M2 bridge between top pads pt001 and pt003", pad_bridge),
    Case("i", "metal", "heater net label in5_m1_h1 moved off its wire",
         lambda v: v.move_label("metal_in", "^in5_m1_h1$", 0.0, 0.0)),
    Case("n", "nets", "labels in5_m1_h1 and in5_m1_h2 swapped",
         lambda v: v.swap_labels("metal_in", "in5_m1_h1", "in5_m1_h2")),
    Case("o", "metal", "1 um slice cut across the top-bus run of s_in5_m1_h1", cut_bus),
    Case("s", "metal", "M2 box across the gap of the in5_m1_h1 / in5_m1_h2 bus wires", short_bus),
    Case("p2", "conn", "names ri1 and ri2 swapped, geometry kept", lambda v: v.swap_names("inputs", "ri1", "ri2")),
    Case("p4", "conn", "crossing x21_13 replaced by a 2 um bar (o1-o4, o2-o3), ports kept: one-piece crossing rule",
         lambda v: v.rewire("network", "x21_13", [("o1", "o4"), ("o2", "o3")], width=BAR_W)),
    Case("p6", "etch", "SHALLOW_ETCH box over the centre of every crossing core",
         lambda v: v.add_box("crossing_ridge", "SHALLOW_ETCH", (-1.0, -1.0, 1.0, 1.0))),
    Case("p7", "conn", "the shared crossing cell redrawn as a 2 um bar (o1-o4, o2-o3), all 784 crossings: one-piece rule",
         lambda v: v.rewire("network", "x21_13", [("o1", "o4"), ("o2", "o3")], width=BAR_W, shared=True)),
    Case("active", "active", "upper-arm heater cell shifted 20 um off its arm (all 112 placements)",
         shift_device("in1", "in1_m1_h1", "HEATER", 0.0, 20.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
