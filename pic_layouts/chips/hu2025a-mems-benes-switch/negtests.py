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
    k  SI_FIELD bridge from a lower spring anchor to the signal island in the east switch cell
                                                             -> metal (SHORT sig / gnd through the silicon)
    p2 names fo_01 and fo_02 swapped in io_out, geometry kept -> conn
    p4 crossing x05_01_02 replaced by a bar (o1-o4, o2-o3)   -> conn
    p5 crossing x05_01_02 replaced by a pass-through (o1-o3) -> conn
    p6 SHALLOW_ETCH box over the centre of every crossing core -> etch
    p7 the shared crossing cell redrawn as a bar (o1-o4, o2-o3), all 1824 crossings -> conn
Chip-level cases on localchecks.py (no harness class; the GDS copy is edited in memory and checked directly):
    l1 WG bridge from a lower spring anchor to the signal island in the east switch cell -> island
    l2 WG bridge across the SWX OFF gap in the east switch cell -> swx_gap
The kinks (2 deg) sit in the middle of the cell's longest straight (a tent turning 2 deg there and 1 deg back at the
segment ends, both cell ends kept). A 1 deg kink is below the check: the tangent-break limit at the 20 um floor and
the 1 nm grid is sqrt(8 x 0.001 / 20) rad = 1.15 deg per vertex, the turn of a sampled 20 um arc.

Run from the repository root:
    uv run python -m pic_layouts.chips.hu2025a-mems-benes-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
--tags selects the chip-level cases (l1, l2) too.
"""

from __future__ import annotations

import argparse
import importlib
import math
import sys
from pathlib import Path

import klayout.db as kdb
import numpy as np
import yaml

from pic_layouts.harness import chipcfg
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


def _sc(key: str):
    return importlib.import_module(f"{PKG}.cells.common").params("switch_cell")[key]


def _pad(v: Variant, sw: str) -> kdb.DBox:
    """Signal pad box of switch cell `sw` in its stage cell (cells.yaml switch_cell pad_x, pad_y, cell frame)."""
    t = v.inst(f"stage{sw[2:4]}", sw).dcplx_trans
    (x0, x1), (y0, y1) = (float(a) for a in _sc("pad_x")), (float(a) for a in _sc("pad_y"))
    return kdb.DBox(x0, y0, x1, y1).transformed(t)


def _anchor_to_island() -> tuple[float, float, float, float]:
    """Box from the bottom of the east lower anchor of the lower spring down into the signal island (cell frame)."""
    x0, x1 = (float(a) for a in _sc("anchor_x"))
    return (x0, float(_sc("island_cavity_bottom")) - 0.5, x1, float(_sc("island_cavity_bottom")) + 2.5)


def _swx_bridge() -> tuple[float, float, float, float]:
    """Box across the SWX OFF gap at the crossing centre (cell frame)."""
    ys = float(_sc("swx_y"))
    return (-0.2, ys - 0.7, 0.2, ys + 0.7)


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
    Case("k", "metal", "SI_FIELD bridge from a lower anchor to the signal island in switch_cell_swx_Le",
         lambda v: v.add_box("switch_cell_swx_Le", "SI_FIELD", _anchor_to_island())),
    Case("p2", "conn", "names fo_01 and fo_02 swapped, geometry kept", lambda v: v.swap_names("io_out", "fo_01", "fo_02")),
    Case("p4", "conn", "crossing x05_01_02 replaced by a bar (o1-o4, o2-o3), ports kept",
         lambda v: v.rewire("shuffle05", "x05_01_02", [("o1", "o4"), ("o2", "o3")], width=1.2)),
    Case("p5", "conn", "crossing x05_01_02 replaced by a pass-through guide (o1-o3 only)",
         lambda v: v.rewire("shuffle05", "x05_01_02", [("o1", "o3")], width=1.2)),
    Case("p6", "etch", "SHALLOW_ETCH box over the centre of every crossing core",
         lambda v: v.add_box("crossing_varied_width", "SHALLOW_ETCH", (-1.0, -1.0, 1.0, 1.0))),
    Case("p7", "conn", "the shared crossing cell redrawn as a bar (o1-o4, o2-o3), all 1824 crossings",
         lambda v: v.rewire("shuffle05", "x05_01_02", [("o1", "o4"), ("o2", "o3")], width=1.2, shared=True)),
]

# chip-level cases on localchecks.py: (tag, issue prefix expected, note, edit)
LOCAL = [
    ("l1", "island", "WG bridge from a lower anchor to the signal island in switch_cell_swx_Le",
     lambda v: v.add_box("switch_cell_swx_Le", "WG", _anchor_to_island())),
    ("l2", "swx_gap", "WG bridge across the SWX OFF gap in switch_cell_swx_Le",
     lambda v: v.add_box("switch_cell_swx_Le", "WG", _swx_bridge())),
]


def run_local(gds: Path | None, tags: list[str] | None) -> int:
    """Each LOCAL case edits an in-memory copy of the GDS and must make localchecks.run report its class; the
    unmodified GDS must report nothing."""
    chipcfg.use(CHIP)
    local = importlib.import_module(f"{PKG}.localchecks")
    gds = gds or CHIP / str(yaml.safe_load((CHIP / "config" / "lvs.yaml").read_text())["gds"])
    bad = 0
    issues, _ = local.run(Variant(gds).layout)
    if issues:
        bad += 1
        print(f"unmodified GDS: localchecks report {len(issues)} issues: {issues[:2]}")
    for tag, cls, note, edit in LOCAL:
        if tags and tag not in tags:
            continue
        v = Variant(gds)
        edit(v)
        issues, _ = local.run(v.layout)
        hit = [i for i in issues if i.startswith(cls)]
        bad += not hit
        print(f"{tag} expect {cls:8s} -> {len(hit)} issues {'ok' if hit else 'NOT CAUGHT'} {note}", flush=True)
    print("LOCAL NEGATIVE TESTS", "PASS" if bad == 0 else f"FAIL ({bad})")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--gds", type=Path)
    ap.add_argument("--tags")
    a, _ = ap.parse_known_args()
    tags = a.tags.split(",") if a.tags else None
    code = cli(CHIP, CASES, __doc__)
    if tags and not any(t.startswith("l") for t in tags):
        return code
    return max(code, run_local(a.gds, tags))


if __name__ == "__main__":
    sys.exit(main())
