"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  block split2 shifted 0.5 um                         -> ports (splitter outputs no longer meet the switch paths)
    b  M3 bridge between pads t62 and t95                  -> metal (short between the leads of paths 4 to 5, 3 to 2)
    c  guide piece i3o3_w2 deleted                         -> ports (two ends unmated)
    d  crossing x_i3o3_i7o1 moved 2 um to the right        -> wg (its arm overlaps the guide it should abut)
    e  checks with a 101 um bend minimum                   -> bends (every 100 um corner reported)
    f  label i3o2 moved onto pad t62                       -> metal (two names on one island)
    g  1 deg kink in the gate guide of path 6 to 7     -> bends (tangent break)
    h  1 deg kink in the output 4 facet guide, ends kept   -> bends (tangent break)
    i  fan guide of the output 4 combiner squeezed into half its run -> bends (radius below the 100 um floor)
    j  names of the gate inputs i3o4_w1 and i3o5_w1 swapped, geometry kept -> conn (each lies on the other's connection)
    k  crossing x_i3o3_i7o1 replaced by a bar (o1-o4, o2-o3), ports kept -> conn (joins its ports unlike a crossing)
    m  the shared crossing cell redrawn as a bar, every placement -> conn
    l  labels i3o3 and i5o5 swapped                        -> nets (each lead carries the other SOA's name)
    n  lead of booster 5 cut in two                        -> metal (one labelled net on two islands or an open lead)
    p  the two outputs of one fan swapped at the gates: names of SOAs i3o4 and i3o5 swapped -> conn
    q  shuffle corner of path 2 to 4 redrawn at 45 um     -> bends (not one of the four named exceptions)
    active       contact bar of gate SOA i3o3 shifted 30 um off its guide -> active (off the core)
    active_boost contact bar of the input 4 booster shifted 30 um off its guide -> active

The two guards of build.py stop the build itself and are tested on copies of the built GDS in memory:
    r  one row of the output 1 bundle moved 6 um to its neighbour -> guide_gaps
    s  lead of booster 5 deleted                           -> lead_islands
Run from the repository root:
    uv run python -m pic_layouts.chips.rombouts2025-inp-8x8-bs-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import importlib
import math
import sys
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
PKG = "pic_layouts.chips.rombouts2025-inp-8x8-bs-switch"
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
    C = _wire_pts("c4_fa_w1")
    a, b = C[0], C[-1]
    Q, _ = wg.sbend((float(a[0] + 0.5 * (b[0] - a[0])), float(a[1])), (float(b[0]), float(b[1])))
    _redraw(v, "wg_c4_fa_w1", np.vstack([a, Q]))


def tight_corner(v: Variant) -> None:
    """Path 2 to 4, turn from its gate row into its column, redrawn with a 45 um arc; both ends kept."""
    wg = importlib.import_module(f"{PKG}.cells.wg")
    C = _wire_pts("i2o4_w2")
    a, b = C[0], C[-1]
    Q, _, _ = wg.corners([tuple(a), (float(b[0]), float(a[1])), tuple(b)], 45.0)
    _redraw(v, "wg_i2o4_w2", Q)


def guards() -> int:
    """Both guards must accept the built GDS and refuse a broken copy. Returns the number of cases not caught."""
    build = importlib.import_module(f"{PKG}.build")
    plan = importlib.import_module(f"{PKG}.blocks.plan")
    common = importlib.import_module(f"{PKG}.cells.common")
    p = plan.plan()
    gap = float(common.params("xsection")["min_guide_gap"])
    missed = 0

    def top(change=None) -> gf.Component:
        kcl = gf.kcl.__class__(f"guard_{change.__name__ if change else 'clean'}")
        kcl.read(str(CHIP / "outputs" / "layout.gds"))
        t = kcl[build.TOP]
        if change:
            change(kcl.layout)
        return t

    def row(ly: kdb.Layout) -> None:
        w = max((w for w in p.wires if w.link == "i5o1"), key=lambda w: abs(float(w.pts[0][0] - w.pts[-1][0])))
        ly.cell(f"{w.family}_{w.id}").shapes(ly.find_layer(*chipcfg.layer("WG"))).transform(kdb.DTrans(0.0, -6.0))

    def lead(ly: kdb.Layout) -> None:
        ly.cell("lead_b5").clear_shapes()

    for tag, name, change, fn in (
        ("r", "guide spacing", row, lambda t: build.guide_gaps(t, p, gap)[0]),
        ("s", "missing lead", lead, lambda t: build.lead_islands(t, p)),
    ):
        clean, hit = fn(top()), fn(top(change))
        ok = not clean and bool(hit)
        missed += not ok
        print(
            f"  {tag:<12} build guard, {name}: {'caught' if ok else 'NOT CAUGHT'} ({len(clean)} clean, {len(hit)} broken) {hit[:3]}"
        )
    return missed


def bridge(v: Variant) -> None:
    a = v.inst("metal", "pad_t62").dbbox()
    b = v.inst("metal", "pad_t95").dbbox()
    y0, y1 = max(a.bottom, b.bottom), min(a.top, b.top)
    if y1 <= y0:  # staggered rows: the box spans the gap between them
        y0, y1 = y1, y0
    v.add_box("metal", "M3", (a.right - 5.0, y0 - 5.0, max(b.left + 5.0, a.right + 5.0), y1 + 5.0))


def label_move(v: Variant) -> None:
    p = v.inst("metal", "pad_t62").dbbox().center()
    v.move_label("metal", "^i3o2$", p.x, p.y)


def cut_lead(v: Variant) -> None:
    b = v.inst("metal", "lead_b5").dbbox()
    y = 0.5 * (b.bottom + b.top)
    v.cut_metal("lead_b5", "M3", (b.left - 5.0, y - 10.0, b.left + 45.0, y + 10.0))


def shift_bar(parent: str, name: str):
    """Shift the contact bar of one SOA cell 30 um sideways (every placement of that cell moves with it)."""
    return lambda v: v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, "M3", 0.0, 30.0)


X = "x_i3o3_i7o1"
CASES = [
    Case("a", "ports", "block split2 shifted 0.5 um", lambda v: v.move("top", "split2", 0.5)),
    Case("b", "metal", "M3 bridge between pads t62 and t95", bridge),
    Case("c", "ports", "guide piece i3o3_w2 deleted", lambda v: v.delete_instance("fabric", "i3o3_w2")),
    Case("d", "wg", f"crossing {X} moved 2 um right", lambda v: v.move("fabric", X, 2.0)),
    Case("e", "bends", "101 um bend minimum", None, extra=["--min-radius", "101"]),
    Case("f", "metal", "label i3o2 on pad t62", label_move),
    Case("g", "bends", "1 deg kink in i6o7_w1", kink("wg_i6o7_w1", "i6o7_w1")),
    Case("h", "bends", "1 deg kink in c4_out_w1", kink("wg_c4_out_w1", "c4_out_w1")),
    Case("i", "bends", "c4_fa_w1 squeezed to half its run", squeeze_fan),
    Case("j", "conn", "names i3o4_w1 and i3o5_w1 swapped", lambda v: v.swap_names("fabric", "i3o4_w1", "i3o5_w1")),
    Case(
        "k",
        "conn",
        f"crossing {X} replaced by a bar",
        lambda v: v.rewire("fabric", X, [("o1", "o4"), ("o2", "o3")], width=WG_WIDTH),
    ),
    Case("l", "nets", "labels i3o3 and i5o5 swapped", lambda v: v.swap_labels("metal", "i3o3", "i5o5")),
    Case(
        "m",
        "conn",
        "shared crossing cell redrawn as a bar",
        lambda v: v.rewire("fabric", X, [("o1", "o4"), ("o2", "o3")], width=WG_WIDTH, shared=True),
    ),
    Case("n", "metal", "lead of booster 5 cut in two", cut_lead),
    Case("p", "conn", "names of SOAs i3o4 and i3o5 swapped", lambda v: v.swap_names("fabric", "i3o4_soa", "i3o5_soa")),
    Case("q", "bends", "shuffle corner of i2o4_w2 at 45 um", tight_corner),
    Case("active", "active", "contact bar of SOA i3o3 shifted 30 um off its guide", shift_bar("fabric", "i3o3_soa")),
    Case(
        "active_boost",
        "active",
        "contact bar of booster 4 shifted 30 um off its guide",
        shift_bar("split4", "split4_boost"),
    ),
]


def main() -> int:
    chipcfg.use(CHIP)
    rc = cli(CHIP, CASES, __doc__)
    return rc or int(guards() > 0)


if __name__ == "__main__":
    sys.exit(main())
