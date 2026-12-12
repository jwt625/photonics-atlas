"""Chip-level geometry checks of the switch cells that the harness check classes do not express, run on the built GDS
by build.py (the build fails on an issue) and broken on purpose by negtests.py (cases l1, l2).

  swx_gap  the two SWX halves stay apart by the OFF-state gap (switch_cell.off_gap, 0.9 um [paper: p.9]): inside the
           window between the aligner roots (|x| < aligner_inner_x, within 1.2 um of the facet, below the aligner
           beams) the WG must fall into exactly two pieces, and the lower piece moved up by the gap must not touch the
           upper one (the complementary teeth keep a uniform vertical gap). The halves are one WG piece through the
           aligners (p.35), so the harness port groups cannot keep them separate.
  island   the WG piece of the signal island (the one under the pad centre) touches no grounded WG: it must not reach
           the shuttle box, and must not touch the unetched silicon of the opening (SI_UNETCHED) [paper: p.8, all
           silicon except the stationary comb is grounded]. The conductor model (SI_FIELD, metal check) sees the same
           isolation as a sig / gnd short.

Every cell whose name starts with switch_cell_swx is checked, in its own frame (all instances share it).
"""

from __future__ import annotations

import re

import klayout.db as kdb

from .cells.common import layer, params

CELL_RE = re.compile(r"^switch_cell_swx")


def _flat(ly: kdb.Layout, cell: kdb.Cell, name: str) -> kdb.Region:
    li = ly.find_layer(*layer(name))
    return kdb.Region(cell.begin_shapes_rec(li)).merged() if li is not None else kdb.Region()


def _box(ly: kdb.Layout, x0: float, y0: float, x1: float, y1: float) -> kdb.Region:
    return kdb.Region(kdb.DBox(x0, y0, x1, y1).to_itype(ly.dbu))


def swx_gap(ly: kdb.Layout, cell: kdb.Cell) -> list[str]:
    p = params("switch_cell")
    dbu = ly.dbu
    ys, gap, xa = float(p["swx_y"]), float(p["off_gap"]), float(p["aligner_inner_x"])
    wg = _flat(ly, cell, "WG") & _box(ly, -xa + 0.05, ys - 1.2, xa - 0.05, ys + 1.2)
    pieces = list(wg.merged().each())
    if len(pieces) != 2:
        return [f"swx_gap {cell.name}: {len(pieces)} WG pieces between the aligner roots (2 expected: the halves "
                f"are joined or one is missing)"]
    lo, up = sorted(pieces, key=lambda q: q.bbox().center().y)
    shifted = kdb.Region(lo).moved(0, round(gap / dbu) - 2)
    if not (shifted & kdb.Region(up)).is_empty():
        return [f"swx_gap {cell.name}: SWX halves closer than the {gap:g} um OFF gap"]
    return []


def island(ly: kdb.Layout, cell: kdb.Cell) -> list[str]:
    p = params("switch_cell")
    py0, py1 = (float(v) for v in p["pad_y"])
    sw, sy0, sy1 = float(p["shuttle_width"]) / 2, float(p["shuttle_y"][0]), float(p["shuttle_y"][1])
    wg = _flat(ly, cell, "WG")
    q = kdb.DPoint(0.0, 0.5 * (py0 + py1)).to_itype(ly.dbu)
    hit = [poly for poly in wg.each() if poly.bbox().contains(q) and poly.inside(q)]
    if not hit:
        return [f"island {cell.name}: no WG under the pad centre (signal island missing)"]
    isl = kdb.Region(hit[0])
    out = []
    if not (isl & _box(ly, -sw, sy1, sw, sy0)).is_empty():
        out.append(f"island {cell.name}: the signal island's WG piece reaches the shuttle (grounded MEMS joined)")
    if not (isl.sized(1) & _flat(ly, cell, "SI_UNETCHED")).is_empty():
        out.append(f"island {cell.name}: the signal island's WG touches the grounded unetched silicon")
    return out


def run(ly: kdb.Layout) -> tuple[list[str], list[str]]:
    """(issues, info) over every switch cell of the layout."""
    issues: list[str] = []
    names = []
    for c in ly.each_cell():
        if CELL_RE.match(c.name) and not c.is_ghost_cell():
            names.append(c.name)
            issues += swx_gap(ly, c) + island(ly, c)
    if not names:
        issues.append("no switch_cell_swx cell in the layout")
    return issues, [f"localchecks: swx_gap and island over {len(names)} switch cells ({', '.join(sorted(names))})"]
