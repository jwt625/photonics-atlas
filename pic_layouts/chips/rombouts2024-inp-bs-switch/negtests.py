"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  shift block split2 by 0.5 um                    -> ports (split2 outputs no longer meet the fabric routes)
    b  M3 bridge between pads n5 and n6                -> metal (SHORT between soa_i2o2 and soa_i2o1)
    c  delete fabric route i2o2_w3                     -> ports (two route ends unmated)
    d  move crossing x_i4o4_i2o2 right by 2 um         -> wg (crossing arm overlaps the route it should abut)
    e  checks with a 101 um bend minimum               -> bends (every 100 um route bend reported)
    f  move the soa_i1o1 label onto pad s3 (soa_i3o2)  -> metal (two names on one island)
    g  1 deg kink in fan cell fan_i1o3_w1 (ends kept)  -> bends (tangent break above the 0.93 deg limit of the 30 um floor)
    h  1 deg kink in loop cell loop_t_wg_loop (ends kept) -> bends (tangent break above the 0.72 deg limit of the 50 um floor)
Kinks g and h sit in the middle of the cell's longest straight: on the dense 0.5 um vertices of a tight curve the grid-
noise allowance (about 0.3 deg per vertex) plus the floor limit exceeds 1 deg, so a 1 deg tent there is below the check.
    i  fan_split1_fa redrawn as an S-bend over half its run -> bends (radius below the 30 um fan floor)
    j  names of fan_i1o1_w1 and fan_i1o2_w1 swapped, geometry kept -> conn (each via lies on the other's connection)
    k  crossing x_i4o4_i2o2 replaced by a bar (o1-o4, o2-o3), ports kept -> conn (its core joins its ports unlike the
       built-in crossing rule; every port still mates)
    m  the shared crossing cell redrawn as a bar, all 41 instances -> conn (each one against the crossing rule)
    l  labels soa_i1o1 and soa_i2o2 swapped (both names stay, consistent swap) -> nets (the trace of path i1o1 carries
       soa_i2o2; the name-set compare of `nets:` passes)
    active  SOA i1o2 electrode bar (M3) shifted 20 um off its guide -> active (OFF-CORE)
Run from the repository root:
    uv run python -m pic_layouts.chips.rombouts2024-inp-bs-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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
PKG = "pic_layouts.chips.rombouts2024-inp-bs-switch"
WG_WIDTH = 2.0


def _wire_pts(wid: str) -> np.ndarray:
    plan = importlib.import_module(f"{PKG}.blocks.plan")
    return np.asarray(next(w for w in plan.plan().wires if w.id == wid).pts, float)


def _redraw(v: Variant, cell: str, pts: np.ndarray) -> None:
    """Replace the WG shapes of a wire cell (drawn in absolute um) by a new centre line of the same width."""
    common = importlib.import_module(f"{PKG}.cells.common")
    li = v.layer("WG")
    c = v.cell(cell)
    c.shapes(li).clear()
    poly = common.path_polygon([tuple(q) for q in pts], WG_WIDTH)
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def _tent(pts: np.ndarray, deg: float) -> np.ndarray:
    """Insert a vertex at the middle of the longest segment, displaced sideways so the line turns by `deg` there
    (and by deg / 2 back at the segment ends); both ends of the wire unchanged."""
    C = pts.copy()
    seg = np.hypot(*np.diff(C, axis=0).T)
    k = int(np.argmax(seg))
    a, b = C[k], C[k + 1]
    t = (b - a) / seg[k]
    m = 0.5 * (a + b) + np.array([-t[1], t[0]]) * 0.5 * seg[k] * math.tan(math.radians(deg / 2))
    return np.vstack([C[: k + 1], m, C[k + 1 :]])


def kink(cell: str, wid: str):
    return lambda v: _redraw(v, cell, _tent(_wire_pts(wid), 1.0))


def squeeze_fan(v: Variant) -> None:
    wg = importlib.import_module(f"{PKG}.cells.wg")
    C = _wire_pts("split1_fa")
    a, b = C[0], C[-1]
    mid = (float(a[0] + 0.5 * (b[0] - a[0])), float(a[1]))
    Q, _ = wg.sbend(mid, (float(b[0]), float(b[1])))
    _redraw(v, "fan_split1_fa", np.vstack([a, Q]))


def bridge(v: Variant) -> None:
    a = v.inst("metal", "pad_n5").dbbox()
    b = v.inst("metal", "pad_n6").dbbox()
    y = a.center().y
    v.add_box("metal", "M3", (a.right - 2.0, y - 5.0, b.left + 2.0, y + 5.0))


def label_swap(v: Variant) -> None:
    p = v.inst("metal", "pad_s3").dbbox().center()
    v.move_label("metal", "^soa_i1o1$", p.x, p.y)


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block split2 shifted 0.5 um", lambda v: v.move("top", "split2", 0.5)),
    Case("b", "metal", "M3 bridge between pads n5 and n6", bridge),
    Case("c", "ports", "route i2o2_w3 deleted", lambda v: v.delete_instance("fabric", "i2o2_w3")),
    Case("d", "wg", "crossing x_i4o4_i2o2 moved 2 um right", lambda v: v.move("fabric", "x_i4o4_i2o2", 2.0)),
    Case("e", "bends", "101 um bend minimum", None, extra=["--min-radius", "101"]),
    Case("f", "metal", "soa_i1o1 label on pad s3", label_swap),
    Case("g", "bends", "1 deg kink in fan_i1o3_w1", kink("fan_i1o3_w1", "i1o3_w1")),
    Case("h", "bends", "1 deg kink in loop_t_wg_loop", kink("loop_t_wg_loop", "t_wg_loop")),
    Case("i", "bends", "fan_split1_fa squeezed to half its run", squeeze_fan),
    Case("j", "conn", "names i1o1_w1 and i1o2_w1 swapped", lambda v: v.swap_names("fabric", "i1o1_w1", "i1o2_w1")),
    Case("k", "conn", "crossing x_i4o4_i2o2 replaced by a bar",
         lambda v: v.rewire("fabric", "x_i4o4_i2o2", [("o1", "o4"), ("o2", "o3")], width=WG_WIDTH)),
    Case("l", "nets", "labels soa_i1o1 and soa_i2o2 swapped", lambda v: v.swap_labels("metal", "soa_i1o1", "soa_i2o2")),
    Case("m", "conn", "shared crossing cell redrawn as a bar",
         lambda v: v.rewire("fabric", "x_i4o4_i2o2", [("o1", "o4"), ("o2", "o3")], width=WG_WIDTH, shared=True)),
    Case("active", "active", "SOA i1o2 electrode bar shifted 20 um off its guide",
         shift_device("fabric", "i1o2_soa", "M3", 0.0, 20.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
