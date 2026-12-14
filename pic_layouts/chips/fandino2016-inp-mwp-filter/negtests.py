"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  shift block mzm by 0.5 um                          -> ports (MZM ends no longer meet the laser and output routes)
    b  M3 bridge between DC pads t01 and t02              -> metal (SHORT between the two contacts of one heater)
    c  delete route r_mo1_2 (MZM output 1 into the filter) -> ports (two ends unmated)
    d  move crossing x_c682 right by 2 um                 -> wg (crossing arm overlaps the route it should abut)
    e  checks with a 151 um bend minimum                  -> bends (every 150 um corner reported)
    f  move the rz_h_ul_e1 label onto pad t03             -> metal (two names on one island)
    g  1 deg kink in wg_r_out (ends kept)                 -> bends (tangent break above the 0.42 deg limit at 150 um)
    h  1 deg kink in the racetrack half wg_rz_ring_ul_a   -> bends (tangent break)
    i  names of filter arms rz_arm_u2 and rz_arm_l2 swapped, geometry kept -> conn (each via lies on the other's
       connection)
    j  crossing x_in (Input over the PD 4 line) replaced by a bar (o1-o4, o2-o3), ports kept -> conn (its core joins
       its ports unlike the built-in crossing rule)
    k  labels rz_h_ul_e1 and rz_h_ur_e1 swapped (both names stay, consistent swap) -> nets (the lead of pad t01
       carries the other heater's name; the name-set compare of `nets:` passes)
    l  RF line tr_rf2 (RF pad 2 to the west MZM arm) cut across its middle -> metal (the electrode side and the pad
       side are two islands of one labelled net)
    active  laser 1 section electrodes (M3) shifted 70.5 um north, off the ridge -> active (OFF-CORE, 4 pieces)
Run from the repository root:
    uv run python -m pic_layouts.chips.fandino2016-inp-mwp-filter.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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
PKG = "pic_layouts.chips.fandino2016-inp-mwp-filter"
WG_WIDTH = 1.5


def _plan():
    return importlib.import_module(f"{PKG}.blocks.plan").plan()


def _wire_pts(wid: str) -> np.ndarray:
    return np.asarray(next(w for w in _plan().wires if w.id == wid).pts, float)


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


def bridge(v: Variant) -> None:
    a = v.inst("metal", "pad_t01").dbbox()
    b = v.inst("metal", "pad_t02").dbbox()
    y = a.center().y
    v.add_box("metal", "M3", (a.right - 2.0, y - 5.0, b.left + 2.0, y + 5.0))


def label_move(v: Variant) -> None:
    p = v.inst("metal", "pad_t03").dbbox().center()
    v.move_label("metal", "^rz_h_ul_e1$", p.x, p.y)


def cut_rf2(v: Variant) -> None:
    t = next(t for t in _plan().traces if t.id == "tr_rf2")
    P = np.asarray(t.pts, float)
    seg = np.hypot(*np.diff(P, axis=0).T)
    k = int(np.argmax(seg))
    m = 0.5 * (P[k] + P[k + 1])
    h = t.width
    v.cut_metal("lead_tr_rf2", "M3", (m[0] - 5.0, m[1] - h, m[0] + 5.0, m[1] + h))


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block mzm shifted 0.5 um", lambda v: v.move("fandino2016_inp_mwp_filter", "mzm", 0.5)),
    Case("b", "metal", "M3 bridge between pads t01 and t02", bridge),
    Case("c", "ports", "route r_mo1_2 deleted", lambda v: v.delete_instance("routes", "r_mo1_2")),
    Case("d", "wg", "crossing x_c682 moved 2 um right", lambda v: v.move("routes", "x_c682", 2.0)),
    Case("e", "bends", "151 um bend minimum", None, extra=["--min-radius", "151"]),
    Case("f", "metal", "rz_h_ul_e1 label on pad t03", label_move),
    Case("g", "bends", "1 deg kink in wg_r_out", kink("wg_r_out", "r_out")),
    Case("h", "bends", "1 deg kink in wg_rz_ring_ul_a", kink("wg_rz_ring_ul_a", "rz_ring_ul_a")),
    Case("i", "conn", "names rz_arm_u2 and rz_arm_l2 swapped", lambda v: v.swap_names("ramzi", "rz_arm_u2", "rz_arm_l2")),
    Case("j", "conn", "crossing x_in replaced by a bar",
         lambda v: v.rewire("routes", "x_in", [("o1", "o4"), ("o2", "o3")], width=WG_WIDTH)),
    Case("k", "nets", "labels rz_h_ul_e1 and rz_h_ur_e1 swapped",
         lambda v: v.swap_labels("metal", "rz_h_ul_e1", "rz_h_ur_e1")),
    Case("l", "metal", "RF line tr_rf2 cut", cut_rf2),
    Case("active", "active", "laser 1 section electrodes shifted 70.5 um north",
         shift_device("laser1", "tl1", "M3", 0.0, 70.5)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
