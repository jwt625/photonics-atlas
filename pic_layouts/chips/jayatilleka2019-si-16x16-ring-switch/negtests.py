"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is
caught; logs stay). The list of cases is CASES below; GUARD_CASES are those of the build guards (guards.py), run in
memory. Edits inside a shared cell (unit_cell, ring_adddrop, crossing, pc_heater, lead_sig, pad80, a guide length)
reach every copy of it; the count is given in brackets.

Run from the repository root:
    uv run python -m pic_layouts.chips.jayatilleka2019-si-16x16-ring-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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

from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
GDS = CHIP / "outputs" / "layout.gds"
PKG = "pic_layouts.chips.jayatilleka2019-si-16x16-ring-switch"
W = 0.5
CELL = "u05_05"  # the unit cell most cases break (row 5, column 5)


@cache
def _gds() -> Path:
    """The GDS under test: --gds from the command line, else the chip's built layout."""
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--gds", type=Path)
    a, _ = ap.parse_known_args()
    return a.gds or GDS


def _mod(name: str):
    chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.{name}")


def _origin(v: Variant, u: str = CELL) -> np.ndarray:
    d = v.inst("top", u).dcplx_trans.disp
    return np.array([d.x, d.y], float)


def _guide_cell(v: Variant, gid: str) -> str:
    return v.inst("guides", gid).cell.name


def _guide_ends(v: Variant, cell: str) -> tuple[np.ndarray, np.ndarray]:
    """Ends of the centre line of a guide cell (from its WG box: vertical or horizontal)."""
    bb = kdb.Region(v.cell(cell).shapes(v.layer("WG"))).bbox().to_dtype(v.dbu)
    if bb.height() > bb.width():
        x = (bb.left + bb.right) / 2
        return np.array([x, bb.top]), np.array([x, bb.bottom])
    y = (bb.bottom + bb.top) / 2
    return np.array([bb.left, y]), np.array([bb.right, y])


def kinked_guide(gid: str, deg: float):
    """The core of a guide length rebuilt with the part past 80 % turned by `deg`: one tangent break."""

    def f(v: Variant) -> None:
        cell = _guide_cell(v, gid)
        a, b = _guide_ends(v, cell)
        k = a + 0.8 * (b - a)
        n = float(np.hypot(*(b - k)))
        u = (b - a) / np.hypot(*(b - a))
        t = math.radians(deg)
        R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        sh = v.cell(cell).shapes(v.layer("WG"))
        sh.clear()
        path = kdb.DPath([kdb.DPoint(*q) for q in (a, k, k + n * (R @ u))], W, 0, 0)
        sh.insert(kdb.Region(path.polygon().to_itype(v.dbu)))

    return f


def guide_copy(gid: str, dy: float):
    def f(v: Variant) -> None:
        i = v.inst("guides", gid)
        v.cell("guides").insert(kdb.DCellInstArray(i.cell_index, kdb.DTrans(i.dcplx_trans.disp + kdb.DVector(0.0, dy))))

    return f


def cut_guide(gid: str, gap: float):
    """Cut a gap across the middle of a guide length (every guide of that length)."""

    def f(v: Variant) -> None:
        cell = _guide_cell(v, gid)
        a, b = _guide_ends(v, cell)
        x, y = (a + b) / 2
        vert = abs(a[0] - b[0]) < 1e-6
        box = (x - 1.0, y - gap / 2, x + 1.0, y + gap / 2) if vert else (x - gap / 2, y - 1.0, x + gap / 2, y + 1.0)
        v.cut_metal(cell, "WG", box)

    return f


def top_box(layer: str, box: tuple[float, float, float, float]):
    """A box in the top cell, in the coordinates of unit cell CELL."""

    def f(v: Variant) -> None:
        o = _origin(v)
        v.add_box(v.top(), layer, (box[0] + o[0], box[1] + o[1], box[2] + o[0], box[3] + o[1]))

    return f


def label_onto_bus(v: Variant) -> None:
    """The signal label of CELL moved onto the ground bus, beside the ground label."""
    g = v._texts(v.top(), r"^gnd(@\w+)?$", "NET_LABEL")[0].dtext
    v.move_label(v.top(), rf"^{CELL}_sig(@\w+)?$", g.x, g.y + 20.0)


def clear_layer(cell: str, layer: str):
    def f(v: Variant) -> None:
        sh = v.cell(cell).shapes(v.layer(layer))
        if not sum(1 for _ in sh.each()):
            raise ValueError(f"{cell} has no {layer} shapes")
        sh.clear()

    return f


def shift(cell: str, layer: str, dx: float, dy: float):
    return lambda v: v.shift_layer(cell, layer, dx, dy)


CASES = [
    Case("a", "ports", f"unit cell {CELL} shifted 0.5 um", lambda v: v.move("top", CELL, 0.5)),
    Case("b", "ports", "crossing deleted from the unit cell (256)", lambda v: v.delete_instance("unit_cell", "xing")),
    Case("c", "wg", "second copy of the row guide out of cell 5.5, 0.3 um up", guide_copy("wh_05_05", 0.3)),
    Case("d", "optical", "2 um gap cut across the row guides between two cells (all of that length)", cut_guide("wh_05_05", 2.0)),
    Case("e", "wg", "6 nm gap cut across the same guides", cut_guide("wh_05_05", 0.006)),
    Case("f", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("g", "bends", "row guides between two cells rebuilt with a 2 deg kink", kinked_guide("wh_05_05", 2.0)),
    Case("h", "metal", "pad metal box 1 um west of the pad of cell 5.5", top_box("M2", (37.0, 40.0, 41.29, 48.0))),
    Case("i", "nets", "2 um gap across every signal lead (256); each half keeps its terminals, so the nets check sees it", lambda v: v.cut_metal("lead_sig", "M1", (49.0, 0.0, 51.0, 16.0))),
    Case("j", "metal", "lower-metal bridge from the signal lead of cell 5.5 to its ground tap", top_box("M1", (10.0, 9.0, 12.0, 24.5))),
    Case("k", "metal", "signal label of cell 5.5 moved onto the ground bus", label_onto_bus),
    Case("l", "metal", "vias under every pad removed (256)", clear_layer("pad80", "VIA1")),
    Case("m", "nets", "signal labels of cells 5.5 and 5.6 swapped", lambda v: v.swap_labels(v.top(), f"{CELL}_sig", "u05_06_sig")),
    Case("n", "conn", "names of the column guides into cells 5.5 and 5.6 swapped", lambda v: v.swap_names("guides", "wv_05_05", "wv_05_06")),
    Case("o", "conn", "names of the row guides out of cells 5.5 and 6.5 swapped", lambda v: v.swap_names("guides", "wh_05_05", "wh_06_05")),
    Case("p", "conn", "every crossing turned into a bar (west to north, east to south; 256)",
         lambda v: v.rewire("unit_cell", "xing", [("o1", "o2"), ("o3", "o4")], width=W, shared=True)),
    Case("q", "active", "heater doping shifted 30 um north, off its ring (256)", shift("pc_heater", "DOPE_N", 0.0, 30.0)),
    Case("r", "active", "highly doped contact regions shifted 30 um up (256)", shift("pc_heater", "NPP", 0.0, 30.0)),
    Case("s", "active", "heater doping deleted (256)", clear_layer("pc_heater", "DOPE_N")),
]


def _ring_halves(v: Variant, dx: float, dy: float = 0.0) -> None:
    """Move the two ring halves of the ring cell by (dx, dy); its bus pieces stay."""
    for s in v.cell("ring_adddrop").shapes(v.layer("WG")).each():
        bb = s.dbbox()
        if bb.width() > 5.0 and bb.height() > 5.0:
            s.transform(kdb.DTrans(kdb.DVector(dx, dy)))


def _slab_off_contact(v: Variant) -> None:
    """The slab under the outer contact box removed from the ring cell (256)."""
    x0, y0, x1, y1 = (float(q) for q in _mod("cells.common").params("heater")["outer_npp"])
    v.cut_metal("ring_adddrop", "SLAB90", (x0 - 0.5, y0, x1 + 0.5, y1 + 0.5))


def _stray_via(v: Variant) -> None:
    o = _origin(v)
    v.add_box(v.top(), "VIA1", (o[0] + 40.0, o[1] + 40.0, o[0] + 42.4, o[1] + 43.0))


# tag, note, edit, guard, text expected in a finding
GUARD_CASES = [
    ("g1", "rings cut open by 0.1 um (256)", lambda v: v.cut_metal("ring_adddrop", "WG", (8.65, 16.0, 8.75, 17.0)), "core_guard", "closed loops"),
    ("g2", "rings moved 0.2 um onto the column guide (256)", lambda v: _ring_halves(v, -0.2), "core_guard", "pieces"),
    ("g3", "rings moved 0.1 um towards the column guide (256)", lambda v: _ring_halves(v, -0.1), "core_guard", "gaps"),
    ("g4", "6 nm gap across the row guides between two cells", cut_guide("wh_05_05", 0.006), "core_guard", "pieces"),
    ("g5", "heater doping shifted 30 um off its contacts (256)", shift("pc_heater", "DOPE_N", 30.0, 0.0), "heater_guard", "not between"),
    ("g6", "contacts of the highly doped regions deleted (256)", clear_layer("pc_heater", "CONT"), "heater_guard", "without a contact"),
    ("g7", "vias under every pad removed (256)", clear_layer("pad80", "VIA1"), "via_guard", "vias, expected"),
    ("g8", "stray via in cell 5.5 off the lower metal", _stray_via, "via_guard", "outside the lower metal"),
    ("g9", "rings moved 0.8 um east, away from the column guide (256)", lambda v: _ring_halves(v, 0.8), "core_guard", "coupling regions"),
    ("g10", "rings moved 0.5 um north, away from the row guide (256)", lambda v: _ring_halves(v, 0.0, 0.5), "core_guard", "coupling regions"),
    ("g11", "slab under the outer contact box removed (256)", _slab_off_contact, "heater_guard", "off silicon"),
    ("g12", "heater doping moved 1 um north (256)", shift("pc_heater", "DOPE_N", 0.0, 1.0), "heater_guard", "north axis"),
    ("g13", "heater doping moved 3 um east (256)", shift("pc_heater", "DOPE_N", 3.0, 0.0), "heater_guard", "north axis"),
    ("g14", "pad metal of cell 5.5 extended west across its column guide", top_box("M2", (-2.0, 40.0, 43.0, 44.0)), "pad_metal_guard", "outside the ground bus"),
]


def guard_cases() -> int:
    """Every guard passes on the built layout and reports each broken copy. Returns the number of failures."""
    guards, bad = _mod("guards"), 0

    def show(tag: str, note: str, out: list[str], want: str | None) -> None:
        nonlocal bad
        ok = not out if want is None else any(want in o for o in out)
        bad += not ok
        print(f"{tag} build guard -> {len(out)} findings {'ok' if ok else 'NOT AS EXPECTED'} {note}: {'; '.join(out[:2]) or 'clean'}", flush=True)

    v = Variant(_gds())
    show("g0", "built layout", guards.all_guards(v.layout.top_cell()), None)
    for tag, note, edit, guard, want in GUARD_CASES:
        v = Variant(_gds())
        edit(v)
        show(tag, note, getattr(guards, guard)(v.layout.top_cell()), want)
    print("GUARD TESTS", "PASS" if not bad else f"FAIL ({bad})")
    return bad


def main() -> int:
    return 1 if cli(CHIP, CASES, __doc__) + guard_cases() else 0


if __name__ == "__main__":
    sys.exit(main())
