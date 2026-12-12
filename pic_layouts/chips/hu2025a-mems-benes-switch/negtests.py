"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  shift block shuffle03 by 0.5 um                       -> ports (its route ends no longer meet stages 3 and 4)
    b  delete route w01_02_1 in shuffle01                    -> ports (two crossing ports unmated)
    c  move crossing x01_01_32 right by 2 um                 -> wg (crossing arm overlaps the routes it should abut)
    d  checks with a 21 um bend minimum                      -> bends (every 20 um Euler bend reported)
    e  2 deg kink in the shared shuffle segment cell wg_seg_dn -> bends (tangent break above the 1.15 deg limit)
    f  2 deg kink in fan cell wg_fan_in_25                   -> bends (tangent break above the 1.15 deg limit)
    g  fan wg_fan_in_25 redrawn as one S-bend over 4 % of its run -> bends (radius below the 20 um floor)
    h  M3 bridge between the pads of sw01_01 and sw01_02     -> metal (SHORT between two switch nets)
    i  switch-cell net label moved off its pad onto the SWX  -> metal (label not on metal; 320 expected nets missing)
    j  M3 bridge from the pad of sw01_01 across its trench ring to the ground field -> metal (SHORT sig / gnd)
The kinks (2 deg) sit in the middle of the cell's longest straight (a tent turning 2 deg there and 1 deg back at the
segment ends, both cell ends kept). A 1 deg kink is below the check: the tangent-break limit at the 20 um floor and
the 1 nm grid is sqrt(8 x 0.001 / 20) rad = 1.15 deg per vertex, the turn of a sampled 20 um arc.

Run from the repository root:
    uv run python -m pic_layouts.chips.hu2025a-mems-benes-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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
PKG = "pic_layouts.chips.hu2025a-mems-benes-switch"
WG_WIDTH = 1.2
KINK_DEG = 2.0


def _wire(wid: str):
    plan = importlib.import_module(f"{PKG}.blocks.plan")
    return next(w for w in plan.plan().wires if w.id == wid)


def _redraw(v: Variant, cell: str, pts: np.ndarray) -> None:
    """Replace the WG shapes of a route cell (local um, as the cell is drawn) by a new centre line of the same width."""
    common = importlib.import_module(f"{PKG}.cells.common")
    li = v.layer("WG")
    c = v.cell(cell)
    c.shapes(li).clear()
    poly = common.path_polygon([tuple(q) for q in pts], WG_WIDTH)
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def _tent(pts: np.ndarray, deg: float) -> np.ndarray:
    C = np.asarray(pts, float).copy()
    seg = np.hypot(*np.diff(C, axis=0).T)
    k = int(np.argmax(seg))
    a, b = C[k], C[k + 1]
    t = (b - a) / seg[k]
    m = 0.5 * (a + b) + np.array([-t[1], t[0]]) * 0.5 * seg[k] * math.tan(math.radians(deg / 2))
    return np.vstack([C[: k + 1], m, C[k + 1 :]])


def kink(cell: str, wid: str):
    return lambda v: _redraw(v, cell, _tent(_wire(wid).pts, KINK_DEG))


def squeeze_fan(v: Variant) -> None:
    euler = importlib.import_module(f"{PKG}.cells.euler")
    C = np.asarray(_wire("fi_25").pts, float)
    a, b = C[0], C[-1]
    run = 0.04 * float(b[0] - a[0])
    Q, _, _ = euler.sbend(run, float(b[1] - a[1]), 0.5)
    _redraw(v, "wg_fan_in_25", np.vstack([a + Q, [b]]))


def _pad(v: Variant, sw: str) -> kdb.DBox:
    """Signal pad box of switch cell `sw` in its stage cell (pad x -47.5..47.5, y -132..-89 um in the cell frame)."""
    t = v.inst(f"stage{sw[2:4]}", sw).dcplx_trans
    return kdb.DBox(-47.5, -132.0, 47.5, -89.0).transformed(t)


def bridge(v: Variant) -> None:
    a, b = _pad(v, "sw01_01"), _pad(v, "sw01_02")
    v.add_box("stage01", "M3", (a.center().x - 10.0, b.top - 2.0, a.center().x + 10.0, a.bottom + 2.0))


def label_off_pad(v: Variant) -> None:
    v.move_label("switch_cell_swx_Le", "^sig$", 0.0, 0.0)


def pad_to_ground(v: Variant) -> None:
    a = _pad(v, "sw01_01")
    v.add_box("stage01", "M3", (a.left - 15.0, a.center().y - 5.0, a.left + 5.0, a.center().y + 5.0))


CASES = [
    Case("a", "ports", "block shuffle03 shifted 0.5 um", lambda v: v.move("top", "shuffle03", 0.5)),
    Case("b", "ports", "route w01_02_1 deleted", lambda v: v.delete_instance("shuffle01", "w01_02_1")),
    Case("c", "wg", "crossing x01_01_32 moved 2 um right", lambda v: v.move("shuffle01", "x01_01_32", 2.0)),
    Case("d", "bends", "21 um bend minimum", None, extra=["--min-radius", "21"]),
    Case("e", "bends", f"{KINK_DEG:g} deg kink in wg_seg_dn", kink("wg_seg_dn", "w01_02_1")),
    Case("f", "bends", f"{KINK_DEG:g} deg kink in wg_fan_in_25", kink("wg_fan_in_25", "fi_25")),
    Case("g", "bends", "wg_fan_in_25 squeezed to 4 % of its run", squeeze_fan),
    Case("h", "metal", "M3 bridge between the pads of sw01_01 and sw01_02", bridge),
    Case("i", "metal", "switch-cell net label moved off its pad", label_off_pad),
    Case("j", "metal", "M3 bridge from the pad of sw01_01 to the ground field", pad_to_ground),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
