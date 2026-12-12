"""Chip-specific negative tests of the layout checks: each case breaks one thing on a copy and expects the named check
class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is caught;
logs stay). Each case runs only its check class (`--only`), so the suite takes minutes, not the full 2 min per case.

    shift    spiral_k081 (row 5) moved 0.5 um         -> ports (4 unmated port ends: the spiral and its two routes)
    overlap  spiral_k081 moved 70 um onto its neighbour -> wg (overlap between spiral_k081 and spiral_k082)
    allow    output allowlist removed (config copy)     -> ports (51 unmated output waveguide ends at the PD sites)
    radius   minimum radius raised to 6.5 um            -> bends (6 um route Euler bends below the minimum)
    kink     route of arm 82 redrawn with a 10 deg corner in its longest straight -> bends (tangent break)
    tight    route of arm 82 redrawn with a smooth 1.5 um lateral bump over 10 um (radius 3.4 um, no corner)
             -> bends (centre-line radius below 6 um)
    swap     names of the arm 82 and 83 input routes (wg_in_k081 / wg_in_k082) exchanged -> conn (each route's ports on
             the other's pieces)
Run from the repository root:
    uv run python -m pic_layouts.chips.murakowski2024-si-awg.neg_tests [--gds PATH] [--out DIR] [--keep] [--tags shift]
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any

import klayout.db as kdb
import numpy as np

from pic_layouts.harness.checks import _outline_caps, _outline_centre_line
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
ROUTE = "route_in_arm082"


def drop_output_allow(cfg: dict[str, Any]) -> None:
    cfg["ports"]["optical_open_allow"] = [e for e in cfg["ports"]["optical_open_allow"] if "wg_pd" not in e["pattern"]]


def _outline(C: np.ndarray, width: float) -> np.ndarray:
    """Waveguide outline of a centre line (miter vertex normals)."""
    d = np.diff(C, axis=0)
    d /= np.hypot(*d.T)[:, None]
    ns = np.column_stack([-d[:, 1], d[:, 0]])
    nv = np.vstack([ns[:1], ns[:-1] + ns[1:], ns[-1:]])
    nv /= np.hypot(*nv.T)[:, None]
    cos_half = np.r_[1.0, (ns[:-1] * ns[1:]).sum(1), 1.0]
    nv *= (1 / np.sqrt((1 + cos_half) / 2))[:, None]          # miter length keeps the width across a corner
    return np.vstack([C + nv * width / 2, (C - nv * width / 2)[::-1]])


def _redraw(v: Variant, insert) -> None:
    """Rebuild ROUTE's centre line from its outline, replace the middle of its longest segment by insert(a, u, L)
    (start point, unit direction, segment length -> points), and redraw the outline (width from the caps)."""
    cell = v.cell(ROUTE)
    li = v.layer("WG")
    reg = kdb.Region(cell.shapes(li)).merged()
    poly = next(iter(reg.each()))
    P = np.array([(q.x, q.y) for q in poly.each_point_hull()], float) * v.dbu
    caps = _outline_caps(P, [])
    E = np.roll(P, -1, 0) - P
    width = float(np.hypot(*E[caps[0]]))
    C = _outline_centre_line(P, caps)
    seg = np.hypot(*np.diff(C, axis=0).T)
    k = int(np.argmax(seg))
    u = (C[k + 1] - C[k]) / seg[k]
    C2 = np.vstack([C[:k + 1], insert(C[k], u, seg[k]), C[k + 1:]])
    cell.shapes(li).clear()
    cell.shapes(li).insert(kdb.DPolygon([kdb.DPoint(*p) for p in _outline(C2, width)]))


def kink(v: Variant) -> None:
    def ins(a: np.ndarray, u: np.ndarray, L: float) -> np.ndarray:
        n = np.array([-u[1], u[0]])
        return np.array([a + u * L / 2 + n * math.tan(math.radians(5.0)) * L / 2])   # 5 + 10 + 5 deg corners
    _redraw(v, ins)


def tight(v: Variant) -> None:
    def ins(a: np.ndarray, u: np.ndarray, L: float) -> np.ndarray:
        n = np.array([-u[1], u[0]])
        lam, amp = 10.0, 1.5                                   # y = amp (1 - cos(2 pi x / lam)) / 2: R_min 3.4 um
        x = np.linspace(0, lam, 201)
        y = amp * (1 - np.cos(2 * math.pi * x / lam)) / 2
        x0 = L / 2 - lam / 2
        return a + np.outer(x0 + x, u) + np.outer(y, n)
    _redraw(v, ins)


CASES = [
    Case("shift", "ports", "spiral_k081 moved 0.5 um", lambda v: v.move("row05", "spiral_k081", 0.5)),
    Case("overlap", "wg", "spiral_k081 moved 70 um onto spiral_k082", lambda v: v.move("row05", "spiral_k081", 70.0)),
    Case("allow", "ports", "output allowlist removed", None, config=("checks.yaml", drop_output_allow)),
    Case("radius", "bends", "minimum radius 6.5 um", None, extra=["--min-radius", "6.5"]),
    Case("kink", "bends", f"{ROUTE} with a 10 deg corner (tangent break)", kink),
    Case("tight", "bends", f"{ROUTE} with a smooth 3.4 um radius bump (under-radius)", tight),
    Case("swap", "conn", "route names wg_in_k081 and wg_in_k082 swapped",
         lambda v: v.swap_names("row05", "wg_in_k081", "wg_in_k082")),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
