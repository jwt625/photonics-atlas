"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is
caught; logs stay). The list of cases is CASES below; GUARD_CASES are those of the build guards (guards.py), run in
memory.

Run from the repository root:
    uv run python -m pic_layouts.chips.stabile2016-inp-4x4-ring-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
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
PKG = "pic_layouts.chips.stabile2016-inp-4x4-ring-switch"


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


def _route(name: str):
    return next(r for r in _mod("blocks.plan").routes() if r.id == name)


def _mid(name: str) -> tuple[float, float]:
    """Midpoint of the first straight run of a route (cell coordinates = chip coordinates)."""
    (x0, y0), (x1, y1) = _route(name).pts[:2]
    return (x0 + x1) / 2, (y0 + y1) / 2


def cut_route(name: str, gap: float):
    """A gap of `gap` um across the (horizontal) first run of a route."""

    def f(v: Variant) -> None:
        x, y = _mid(name)
        v.cut_metal(name, "WG", (x - gap / 2, y - 3.0, x + gap / 2, y + 3.0))

    return f


def sharp_route(name: str):
    """A route rebuilt from its corner polyline without bends: right-angle corners."""

    def f(v: Variant) -> None:
        pts = _route(name).pts
        c = v.cell(name)
        for lay in ("WG", "DEEP"):
            sh = c.shapes(v.layer(lay))
            for s in [s for s in sh.each() if not s.is_text()]:
                s.delete()
        c.shapes(v.layer("WG")).insert(kdb.DPath([kdb.DPoint(*q) for q in pts], 2.0, 1.0, 1.0).polygon())

    return f


def jog_route(name: str):
    """A two-point route (S-bend) redrawn as a polyline with two right-angle jogs."""

    def f(v: Variant) -> None:
        (x0, y0), (x1, y1) = _route(name).pts[:2]
        xm = (x0 + x1) / 2
        c = v.cell(name)
        for lay in ("WG", "DEEP"):
            sh = c.shapes(v.layer(lay))
            for s in [s for s in sh.each() if not s.is_text()]:
                s.delete()
        c.shapes(v.layer("WG")).insert(kdb.DPath([kdb.DPoint(*q) for q in ((x0, y0), (xm, y0), (xm, y1), (x1, y1))],
                                                 2.0).polygon())

    return f


def tight_ring_bend(v: Variant) -> None:
    """The east 180 deg bend of the first ring of the inner-row ring cell (12 rings) redrawn at 5 um radius."""
    g = _mod("blocks.geo").ring_geom()
    half, lo = g["half"], g["lo"][0]
    c, li = v.cell("ring3"), v.layer("WG")
    reg = kdb.Region(c.shapes(li)) - kdb.Region(kdb.DBox(half, lo - 2.0, half + 23.0, lo + 40.0 + 2.0).to_itype(v.dbu))
    c.clear(li)
    c.shapes(li).insert(reg)
    arc = [(half + 10.0 + 5.0 * math.cos(a), lo + 5.0 + 5.0 * math.sin(a)) for a in np.linspace(-math.pi / 2, 0.0, 12)]
    arc2 = [(half + 10.0 + 5.0 * math.cos(a), lo + 35.0 + 5.0 * math.sin(a)) for a in np.linspace(0.0, math.pi / 2, 12)]
    pts = [(half, lo), *arc, *arc2, (half, lo + 40.0)]
    c.shapes(li).insert(kdb.DPath([kdb.DPoint(*q) for q in pts], 2.0).polygon())


def move_ring1(dy: float):
    """The first ring of the inner-row ring cell (12 rings) moved dy um north."""

    def f(v: Variant) -> None:
        g = _mod("blocks.geo").ring_geom()
        c, li = v.cell("ring3"), v.layer("WG")
        reg = kdb.Region(c.shapes(li)).merged()
        pt = kdb.DPoint(0.0, g["c_lo"][0]).to_itype(v.dbu)
        ring = next(p for p in reg.each() if p.inside(pt))
        rest = reg - kdb.Region(ring)
        c.clear(li)
        c.shapes(li).insert(rest)
        c.shapes(li).insert(kdb.Region(ring).moved(0, round(dy / v.dbu)))

    return f


def stray_box(layer: str):
    def f(v: Variant) -> None:
        x, y = _mid("h11")
        v.add_box("h11", layer, (x - 20.0, y - 1.0, x + 20.0, y + 1.0))

    return f


def track_on_bus(v: Variant) -> None:
    """Metal of track sw11 e1 laid 120 um along input bus 1 between elements 1 x 1 and 1 x 2 (route h11)."""
    x, y = _mid("h11")
    v.add_box("ld_sw11_e1", "M3", (x - 60.0, y - 15.0, x + 60.0, y + 15.0))


def deep_over_core(v: Variant) -> None:
    x, y = _mid("h21")
    v.add_box("h21", "DEEP", (x - 10.0, y - 4.0, x + 10.0, y + 4.0))


def pad_spacing(v: Variant) -> None:
    b = v.inst("metal", "pad_sw11_e1").dbbox()
    v.add_box("metal", "M3", (b.right + 2.0, b.center().y - 20.0, b.right + 8.0, b.center().y + 20.0))


def pad_short(v: Variant) -> None:
    a, b = v.inst("metal", "pad_sw41_e3").dbbox(), v.inst("metal", "pad_sw41_e2").dbbox()
    y = min(a.top, b.top) - 20.0
    v.add_box("metal", "M3", (a.right - 1.0, y - 3.0, b.left + 1.0, y + 3.0))


def lead_cut(v: Variant) -> None:
    b = v.inst("metal", "ld_sw11_e1").dbbox()
    y = (b.bottom + b.top) / 2
    v.cut_metal("ld_sw11_e1", "M3", (b.left - 1.0, y - 3.0, b.right + 1.0, y + 3.0))


def island(v: Variant) -> None:
    v.add_box(v.top(), "M3", (3290.0, 1290.0, 3310.0, 1310.0))


def shift(cell: str, layer: str, dx: float, dy: float):
    return lambda v: v.shift_layer(cell, layer, dx, dy)


def crossing_bar(v: Variant) -> None:
    v.rewire("element_mid", "x", [("o1", "o2"), ("o3", "o4")], width=2.0)


CASES = [
    Case("a", "ports", "switch element 2 x 3 shifted 0.5 um east", lambda v: v.move("top", "sw23", 0.5)),
    Case("b", "conn", "input bus 1 between elements 1 x 1 and 1 x 2 deleted", lambda v: v.delete_instance("guides", "h11")),
    Case("c", "optical", "2 um gap cut across input bus 1 between elements 1 x 1 and 1 x 2", cut_route("h11", 2.0)),
    Case("d", "wg", "6 nm gap cut across the same bus", cut_route("h11", 0.006)),
    Case("e", "bends", "bend minimum raised to 70 um: every cell under it is reported (the 20 um bends, the 58-65 um tap loops, "
         "the tap 4 riser and the photodiode S-bends)", None, extra=["--min-radius", "70"]),
    Case("f", "bends", "tap loop route tp1 rebuilt with right-angle corners", sharp_route("tp1")),
    Case("g", "conn", "names of input bus routes h11 and h21 swapped", lambda v: v.swap_names("guides", "h11", "h21")),
    Case("h", "conn", "crossings of the rows 2 and 3 elements redrawn as bars (8)", crossing_bar),
    Case("i", "nets", "labels sw11_e1 and sw11_e2 swapped on their pads", lambda v: v.swap_labels("metal", "sw11_e1", "sw11_e2")),
    Case("j", "etch", "deep-etch box over input bus 2 between elements 2 x 1 and 2 x 2", deep_over_core),
    Case("k", "metal", "M3 box 2 um from the pad of electrode 1 of element 1 x 1", pad_spacing),
    Case("l", "metal", "M3 bridge between the pads of electrodes 3 and 2 of element 4 x 1", pad_short),
    Case("m", "metal", "6 um gap across the lead of electrode 1 of element 1 x 1", lead_cut),
    Case("n", "metal", "unlabelled metal island", island),
    Case("o", "active", "row 1 electrodes 1 moved 70 um north, off the guides (4)", shift("electrode_e1_top", "M3", 0.0, 70.0)),
    Case("p", "active", "SOA active stripes moved 1.5 um north, half off the guide (8)", shift("soa", "ACTIVE", 0.0, 1.5)),
    Case("q", "active", "SOA contacts moved 160 um north, off the guide (8)", shift("soa", "M3", 0.0, 160.0)),
    Case("r", "active", "photodiode contacts moved 30 um north (16)", shift("photodiode", "M3", 0.0, 30.0)),
    Case("s", "bends", "photodiode S-bend pr2 redrawn with two right-angle jogs", jog_route("pr2")),
]


# tag, note, edit, text expected in a finding
GUARD_CASES = [
    ("g1", "upper arm of the first ring of the inner-row elements cut by 0.1 um (8)",
     lambda v: v.cut_metal("ring3", "WG", (100.0, 42.0, 100.1, 46.0)), "closed loops"),
    ("g2", "input bus 1 between elements 1 x 1 and 1 x 2 cut by 0.1 um", cut_route("h11", 0.1), "closed loops"),
]


# tag, note, edit, guard, text expected in a finding (geometry guards on the GDS)
GEO_CASES = [
    ("g11", "whispering-gallery route ob1 with a right-angle corner", sharp_route("ob1"), "wgm_guard", "ob1 corner"),
    ("g12", "calibration output route ca1a with right-angle corners", sharp_route("ca1a"), "wgm_guard", "ca1a corner"),
    ("g13", "east bend of ring 1 of the inner-row ring cell at 5 um (12 rings)", tight_ring_bend, "wgm_guard", "off the core"),
    ("g14", "the same 5 um bend", tight_ring_bend, "ring_length_guard", "drawn"),
    ("g15", "ring 1 of the inner-row ring cell moved 0.5 um north (gaps 1.6 and 1.06 um)", move_ring1(0.5), "gap_guard",
     "not a stated gap"),
    ("g16", "stray 40 x 2 um ACTIVE box on input bus h11", stray_box("ACTIVE"), "layer_guard", "ACTIVE outside"),
    ("g17", "stray PADOPEN box on input bus h11", stray_box("PADOPEN"), "layer_guard", "PADOPEN outside"),
    ("g18", "track sw11 e1 laid 120 um along input bus 1 (h11)", track_on_bus, "track_guard", "along h11"),
    ("g19", "SOA contacts moved 30 um east, over the guide beyond each SOA (8)", shift("soa", "M3", 30.0, 0.0), "layer_guard",
     "SOA metal"),
]
GEO_GUARDS = ("ring_length_guard", "wgm_guard", "gap_guard", "layer_guard", "track_guard")


def guard_cases() -> int:
    """The core guard passes on the built layout and reports every broken copy; the ring guard passes on the drawn
    racetrack and reports a 1300 um one; the radius guard passes on the drawn corners and reports a corner asked at
    200 um; the electrode guard passes on the built layout and reports coupler electrodes moved 44 um onto the
    neighbouring coupler; the geometry guards pass on the built layout and report each case of GEO_CASES. Returns the
    number of failures."""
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
    show("g4", "drawn racetracks", guards.ring_guard(), None)
    show("g5", "racetrack 1300 um around", guards.ring_guard(1300.0), "racetrack")
    table = guards.corner_table()
    show("g6", "drawn corners", guards.radius_guard(table), None)
    show("g7", "corners of tp1 asked at 200 um", guards.radius_guard([(n, [200.0] * len(q) if n == "tp1" else q, u) for n, q, u in table]), "tp1")
    v = Variant(_gds())
    show("g8", "built layout (electrode guard)", guards.electrode_guard(v.layout.top_cell()), None)
    v = Variant(_gds())
    v.shift_layer("electrode_e2_east", "M3", 0.0, 44.0)
    show("g9", "electrodes 2 moved 44 um north, onto the next coupler (16)", guards.electrode_guard(v.layout.top_cell()), "not covered")
    v = Variant(_gds())
    v.shift_layer("electrode_e3_east", "M3", 0.0, -15.0)
    show("g10", "electrodes 3 of rows 1-3 moved 15 um south, off the bus coupler (12)", guards.electrode_guard(v.layout.top_cell()), "not covered")
    v = Variant(_gds())
    for g in GEO_GUARDS:
        show(f"g0 {g}", "built layout", getattr(guards, g)(v.layout.top_cell()), None)
    for tag, note, edit, g, want in GEO_CASES:
        v = Variant(_gds())
        edit(v)
        show(tag, f"{note} ({g})", getattr(guards, g)(v.layout.top_cell()), want)
    print("GUARD TESTS", "PASS" if not bad else f"FAIL ({bad})")
    return bad


def main() -> int:
    return 1 if cli(CHIP, CASES, __doc__) + guard_cases() else 0


if __name__ == "__main__":
    sys.exit(main())
