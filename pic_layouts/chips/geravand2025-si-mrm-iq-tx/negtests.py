"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is
caught; logs stay). The list of cases is CASES below; GUARD_CASES are those of the build guards
(guards.py), run in memory.

Run from the repository root:
    uv run python -m pic_layouts.chips.geravand2025-si-mrm-iq-tx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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
PKG = "pic_layouts.chips.geravand2025-si-mrm-iq-tx"
W = 0.5


@cache
def _gds() -> Path:
    """The GDS under test: --gds from the command line, else the chip's built layout."""
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--gds", type=Path)
    a, _ = ap.parse_known_args()
    return a.gds or GDS


@cache
def _ports(cell: str) -> dict[str, np.ndarray]:
    chipcfg.use(CHIP)
    kc = ck.load(_gds()).kcl[cell]
    return {p.name: np.array(p.center, float) * kc.kcl.dbu for p in kc.ports}


def _mod(name: str):
    chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.{name}")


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
        a, b = P["o1"], P["o2"]
        k = a + 0.8 * (b - a)
        n = float(np.hypot(*(b - k)))
        u = (b - a) / np.hypot(*(b - a))
        t = math.radians(deg)
        R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        _set_wg(v, cell, np.array([a, k, k + n * (R @ u)]))

    return f


def tight_loop(v: Variant) -> None:
    """The loop between grating couplers 4 and 6 rebuilt with 2.5 um Euler corners."""
    r = next(r for r in _mod("blocks.optics").routes() if r.id == "loop46")
    _set_wg(v, "loop46", _mod("cells.euler").smooth(np.array(r.pts), [2.5] * (len(r.pts) - 2)))


def arm_copy(v: Variant) -> None:
    i = v.inst("arms", "arm2_w")
    v.cell("arms").insert(kdb.DCellInstArray(i.cell_index, kdb.DTrans(0.0, 0.3)))


def cut_guide(cell: str, gap: float):
    """Cut a gap across a straight route."""

    def f(v: Variant) -> None:
        P = _ports(cell)
        x, y = (P["o1"] + P["o2"]) / 2
        v.cut_metal(cell, "WG", (x - gap / 2, y - 1.0, x + gap / 2, y + 1.0))

    return f


def _trace(name: str):
    return next(t for t in _mod("blocks.dc").traces() if t.name == name)


def trace_cut(name: str):
    """Cut a 2 um gap across the middle of the longest straight part of a lead."""

    def f(v: Variant) -> None:
        t = _trace(name)
        pts = [np.asarray(p, float) for p in t.pts]
        k = int(np.argmax([np.hypot(*(q - p)) for p, q in zip(pts, pts[1:], strict=False)]))
        m, h = (pts[k] + pts[k + 1]) / 2, t.width
        vert = abs(pts[k + 1][0] - pts[k][0]) < 1e-6
        v.cut_metal(name, "M2", (m[0] - h, m[1] - 1, m[0] + h, m[1] + 1) if vert else (m[0] - 1, m[1] - h, m[0] + 1, m[1] + h))

    return f


def pad_spacing(v: Variant) -> None:
    bb = v.inst("dc", "dcpad_6").dbbox()
    v.add_box("dc", "M2", (bb.left - 6.0, 92.0, bb.left - 1.0, 96.0))


def pad_short(v: Variant) -> None:
    a, b = v.inst("dc", "dcpad_5").dbbox(), v.inst("dc", "dcpad_6").dbbox()
    v.add_box("dc", "M2", (a.right - 1.0, 92.0, b.left + 1.0, 96.0))


def link_short(v: Variant) -> None:
    """A via where the lower-metal link of photodetector 1 passes under the heater lead of ring 2."""
    t, h = _trace("tr_mrm1_e4"), _trace("tr_mrm2_e1")
    y = t.pts[1][1]  # the row of the link
    x = h.pts[0][0]  # the lead runs up from its pad there
    v.add_box("dc", "VIA1", (x - 2.0, y - 2.0, x + 2.0, y + 2.0))


def swap_pad_end(a: str, b: str):
    """Swap the names of the labels on two pads (the labels at the devices keep theirs)."""

    def f(v: Variant) -> None:
        dc = _mod("blocks.dc")
        pa, pb = (dc.pad_centre(int(n[2:])) for n in (a, b))
        sa = min(v._texts("dc", rf"^{a}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pa))
        sb = min(v._texts("dc", rf"^{b}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pb))
        ta, tb = sa.dtext, sb.dtext
        ta.string, tb.string = b, a
        sa.dtext, sb.dtext = ta, tb

    return f


def clear_layer(cell: str, layer: str):
    """Delete every shape of a layer from a cell."""

    def f(v: Variant) -> None:
        sh = v.cell(cell).shapes(v.layer(layer))
        if not sum(1 for _ in sh.each()):
            raise ValueError(f"{cell} has no {layer} shapes")
        sh.clear()

    return f


def shift(cell: str, layer: str, dx: float, dy: float):
    return lambda v: v.shift_layer(cell, layer, dx, dy)


def etch_over_guide(v: Variant) -> None:
    """A trench opening that runs across arm 2 (the gap round the guide forgotten)."""
    geo, plan = _mod("blocks.geo"), _mod("blocks.plan")
    x, y = plan.X(632.5), geo.level(1, 2)
    v.add_box("iso", "TRENCH", (x - 9.0, y - 12.0, x + 9.0, y + 12.0))


def second_pad(v: Variant) -> None:
    v.add_box(v.top(), "M2", (700.0, 560.0, 720.0, 580.0))


CASES = [
    Case("a", "ports", "ring unit 2 shifted 0.5 um", lambda v: v.move("top", "mrm2", 0.5)),
    Case("b", "ports", "guide between the upper and the final combiner deleted", lambda v: v.delete_instance("comb", "cb5")),
    Case("c", "wg", "second copy of the arm 2 guide 0.3 um up", arm_copy),
    Case("d", "optical", "2 um gap cut across the guide from the lower combiner to the I/Q phase shifter", cut_guide("cb6", 2.0)),
    Case("e", "wg", "6 nm gap cut across the same guide", cut_guide("cb6", 0.006)),
    Case("f", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("g", "bends", "cb6 rebuilt with a 4 deg kink", kinked_straight("cb6", 4.0)),
    Case("h", "bends", "cb6 rebuilt with a 2 deg kink", kinked_straight("cb6", 2.0)),
    Case("i", "bends", "coupler loop rebuilt with 2.5 um corners", tight_loop),
    Case("j", "metal", "M2 box 1 um from pad 6", pad_spacing),
    Case("k", "metal", "2 um gap across the lead of the ring 1 heater", trace_cut("tr_mrm1_e2")),
    Case("l", "metal", "M2 bridge between pads 5 and 6", pad_short),
    Case("m", "metal", "labels of pads 5 and 6 swapped, device ends kept", swap_pad_end("dc05", "dc06")),
    Case("n", "metal", "lead of the upper contact of photodetector 4 deleted", lambda v: v.delete_instance("dc", "tr_mrm4_e4")),
    Case("o", "metal", "vias removed from the phase shifter cell (8)", clear_layer("phase_shifter", "VIA1")),
    Case("p", "metal", "vias of a lower-metal link removed", clear_layer("tr_mrm1_e4", "VIA1")),
    Case("q", "metal", "via between a lower-metal link and the lead that crosses it", link_short),
    Case("r", "metal", "unlabelled metal island", second_pad),
    Case("s", "nets", "labels dc05 and dc06 swapped at every end", lambda v: v.swap_labels("dc", "dc05", "dc06")),
    Case("t", "conn", "names of the arm 2 and arm 3 guides swapped", lambda v: v.swap_names("arms", "arm2_w", "arm3_w")),
    Case("u", "conn", "names of return guides 1 and 2 swapped", lambda v: v.swap_names("ret", "ret1", "ret2")),
    Case("v", "etch", "trench opening across arm 2", etch_over_guide),
    Case("w", "active", "phase-shifter heaters shifted 20 um off their guide (8)", shift("phase_shifter", "HEATER", 0.0, 20.0)),
    Case("x", "active", "ring heater shifted 30 um west (4)", shift("ring_modulator", "HEATER", -30.0, 0.0)),
    Case("y", "active", "ring contacts shifted 40 um up (4)", shift("ring_modulator", "M1", 0.0, 40.0)),
    Case("z", "active", "photodetector contacts shifted 40 um up (4)", shift("photodetector", "M1", 0.0, 40.0)),
    Case("ac", "active", "germanium shifted 3 um off the guide (4)", shift("photodetector", "GE", 0.0, 3.0)),
    Case("ad", "active", "implant deleted from the ring cell (4)", clear_layer("ring_modulator", "DOPE")),
    Case("ae", "active", "slab deleted from the ring cell (4)", clear_layer("ring_modulator", "SLAB90")),
    Case("aa", "active", "heater deleted from the ring cell (4)", clear_layer("ring_modulator", "HEATER")),
]


def _rings(v: Variant, dy: float) -> None:
    """Move the two halves of every ring by dy; the bus and drop guides of the cell stay."""
    for s in v.cell("ring_modulator").shapes(v.layer("WG")).each():
        if s.dbbox().height() > 5.0:
            s.transform(kdb.DTrans(kdb.DVector(0.0, dy)))


# tag, note, edit, text expected in a finding
GUARD_CASES = [
    ("g1", "rings cut open by 0.1 um (4)", lambda v: v.cut_metal("ring_modulator", "WG", (-11.0, 1.0, -9.0, 1.1)), "closed loops"),
    ("g2", "loops behind the photodetectors cut by 0.1 um (4)", lambda v: v.cut_metal("refl_loop", "WG", (25.0, 0.0, 31.0, 0.1)), "closed loops"),
    ("g3", "rings moved 0.2 um onto the drop guide (4)", lambda v: _rings(v, 0.2), "pieces"),
    ("g4", "spiral ends cut by 0.1 um (4)", lambda v: v.cut_metal("spiral_end", "WG", (-10.0, -1.0, -9.9, 1.0)), "pieces"),
    ("g5", "rings moved 0.1 um (4)", lambda v: _rings(v, 0.1), "gaps"),
]


def guard_cases() -> int:
    """The core guard passes on the built layout and reports every broken copy; the radius guard passes on the drawn
    corners and reports arm 3 drawn at 10 um. Returns the number of failures."""
    guards, bad = _mod("guards"), 0

    def show(tag: str, note: str, out: list[str], want: str | None) -> None:
        nonlocal bad
        ok = not out if want is None else any(want in o for o in out)
        bad += not ok
        print(f"{tag} build guard -> {len(out)} findings {'ok' if ok else 'NOT AS EXPECTED'} {note}: {'; '.join(out[:2]) or 'clean'}", flush=True)

    v = Variant(_gds())
    show("g0", "built layout", guards.core_guard(v.layout.top_cell()), None)
    for tag, note, edit, want in GUARD_CASES:
        v = Variant(_gds())
        edit(v)
        show(tag, note, guards.core_guard(v.layout.top_cell()), want)
    table = guards.corner_table()
    show("g6", "drawn corners", guards.radius_guard(table), None)
    r = next(r for r in _mod("blocks.optics").routes() if r.id == "arm3_w")
    tight = _mod("cells.route").drawn_radii(np.array(r.pts), [10.0] * len(r.r_max), r.ps)  # the steps of arm 3 drawn at 10 um
    show("g7", "arm 3 at 10 um", guards.radius_guard([(n, q, tight if n == r.id else u) for n, q, u in table]), "arm3_w")
    print("GUARD TESTS", "PASS" if not bad else f"FAIL ({bad})")
    return bad


def main() -> int:
    return 1 if cli(CHIP, CASES, __doc__) + guard_cases() else 0


if __name__ == "__main__":
    sys.exit(main())
