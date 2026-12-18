"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is
caught; logs stay). The list of cases is CASES below; GUARD_CASES are those of the build guards (guards.py), run in
memory.

Run from the repository root:
    uv run python -m pic_layouts.chips.doerr2011b-si-mcf-diversity-rx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import argparse
import importlib
import sys
from functools import cache
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
GDS = CHIP / "outputs" / "layout.gds"
PKG = "pic_layouts.chips.doerr2011b-si-mcf-diversity-rx"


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


def _lane_point(j: int, pol: str = "te") -> tuple[float, float]:
    """A point on the straight lane part of the route into photodiode j from the TE side."""
    geo = _mod("blocks.geo")
    x = (geo.turn_x(pol, j) + geo.pd_port(j, pol)[0]) / 2
    return float(x), float(geo.lane_y(j))


def route_of_lane(j: int) -> str:
    k = (j + 1) // 2
    return f"te{k}_{'n' if j % 2 else 's'}"


def cut_lane(j: int, gap: float):
    def f(v: Variant) -> None:
        x, y = _lane_point(j)
        v.cut_metal(route_of_lane(j), "WG", (x - gap / 2, y - 2.0, x + gap / 2, y + 2.0))

    return f


def lane_copy(v: Variant) -> None:
    i = v.inst("te_wg", "te3_n")
    v.cell("te_wg").insert(kdb.DCellInstArray(i.cell_index, kdb.DTrans(0.0, 0.3)))


def sharp_route(name: str):
    """A route rebuilt from its corner polyline without bends: right-angle corners."""

    def f(v: Variant) -> None:
        r = next(r for r in _mod("blocks.optics").routes() if r.id == name)
        pts = [*map(tuple, r.lead_in), *map(tuple, r.pts[1:])]
        sh = v.cell(name).shapes(v.layer("WG"))
        for s in [s for s in sh.each() if not s.is_text()]:
            s.delete()
        sh.insert(kdb.Region(kdb.DPath([kdb.DPoint(*q) for q in pts], 1.3, 0, 0).polygon().to_itype(v.dbu)))

    return f


def radius_route(name: str, radius: float):
    """A route redrawn with its corners at `radius` (Euler, smooth): an under-radius bend without a kink."""

    def f(v: Variant) -> None:
        r = next(r for r in _mod("blocks.optics").routes() if r.id == name)
        euler, common = _mod("cells.euler"), _mod("cells.common")
        C, used = euler.fit_radii(np.array(r.pts, float), [radius] * len(r.r), radius / 2)
        if min(used) > radius + 1e-6:
            raise ValueError(f"{name}: corners drawn at {used}, asked {radius}")
        if r.lead_in:
            C = _mod("cells.route").join(np.array(r.lead_in, float), C)
        sh = v.cell(name).shapes(v.layer("WG"))
        for s in [s for s in sh.each() if not s.is_text()]:
            s.delete()
        sh.insert(common.region([common.path_polygon(C, 1.3)]))

    return f


def _pad(v: Variant, name: str) -> kdb.DBox:
    return v.inst("heat" if name.startswith(("htpad", "bias")) else "rx", name).dbbox()


def pad_spacing(v: Variant) -> None:
    b = _pad(v, "htpad_te3")
    v.add_box("heat", "M2", (b.right + 2.0, b.bottom, b.right + 6.0, b.top))


def pad_short(v: Variant) -> None:
    a, b = _pad(v, "pad_s1"), _pad(v, "pad_g1")
    v.add_box("rx", "M2", (a.right - 1.0, a.center().y - 2.0, b.left + 1.0, a.center().y + 2.0))


def lead_cut(v: Variant) -> None:
    geo = _mod("blocks.geo")
    s = geo.lead_start("te", 3)
    y = s[1] - 120.0
    v.cut_metal("lead_te3", "M2", (s[0] - 40.0, y - 1.0, s[0] + 40.0, y + 1.0))


def island(v: Variant) -> None:
    v.add_box(v.top(), "M2", (1900.0, 1300.0, 1930.0, 1330.0))


def grating_over_lane(v: Variant) -> None:
    x, y = _lane_point(9)
    v.add_box("te_wg", "GRATING", (x - 3.0, y - 3.0, x + 3.0, y + 3.0))


def shift(cell: str, layer: str, dx: float, dy: float):
    return lambda v: v.shift_layer(cell, layer, dx, dy)


def clear_layer(cell: str, layer: str):
    def f(v: Variant) -> None:
        sh = v.cell(cell).shapes(v.layer(layer))
        if not sum(1 for _ in sh.each()):
            raise ValueError(f"{cell} has no {layer} shapes")
        sh.clear()

    return f


CASES = [
    Case("a", "ports", "TE demultiplexer of row 3 shifted 0.5 um", lambda v: v.move("top", "te3", 0.5)),
    Case("b", "conn", "route from the TE 2 x 2 coupler of row 2 to photodiode 3 deleted", lambda v: v.delete_instance("te_wg", "te2_n")),
    Case("c", "wg", "second copy of route te3_n 0.3 um up", lane_copy),
    Case("d", "optical", "2 um gap cut across the lane into photodiode 5", cut_lane(5, 2.0)),
    Case("e", "wg", "6 nm gap cut across the same lane", cut_lane(5, 0.006)),
    Case("f", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("g", "bends", "route te4_s rebuilt with right-angle corners", sharp_route("te4_s")),
    Case("u", "bends", "fan route te3_in redrawn with 24 um corners (drawn 30, floor 30)", radius_route("te3_in", 24.0)),
    Case("v", "bends", "U-turn route te4_s redrawn with 26 um corners (drawn 40, floor 40)", radius_route("te4_s", 26.0)),
    Case("w", "bends", "U-turn route te4_s redrawn with 36 um corners (above the 30 um project floor, below the 40 um U-turn floor)", radius_route("te4_s", 36.0)),
    Case("h", "metal", "M2 box 2 um from heater pad TE 3", pad_spacing),
    Case("i", "metal", "2 um gap across the heater lead of TE row 3", lead_cut),
    Case("j", "metal", "M2 bridge between signal pad 1 and ground pad 1", pad_short),
    Case("k", "metal", "vias removed from the capacitor (bias plate cut off from the bias lines)", clear_layer("cap", "VIA1")),
    Case("l", "metal", "unlabelled metal island", island),
    Case("m", "nets", "labels sig1 and sig2 swapped on the signal pads", lambda v: v.swap_labels("rx", "sig1", "sig2")),
    Case("n", "nets", "labels ht_te1 and ht_te2 swapped on the heater pads", lambda v: v.swap_labels("heat", "ht_te1", "ht_te2")),
    Case("o", "conn", "names of the routes te2_n and te3_n swapped", lambda v: v.swap_names("te_wg", "te2_n", "te3_n")),
    Case("p", "conn", "names of the routes tm1_in and tm2_in swapped", lambda v: v.swap_names("tm_wg", "tm1_in", "tm2_in")),
    Case("q", "etch", "grating groove box over the lane into photodiode 9", grating_over_lane),
    Case("r", "active", "TE heaters shifted 40 um south, off their arm (7)", shift("phase_shifter_te", "HEATER", 0.0, -40.0)),
    Case("s", "active", "photodiode contacts shifted 30 um north (14)", shift("photodiode", "M1", 0.0, 30.0)),
    Case("t", "active", "germanium shifted 10 um off the body centre (14)", shift("photodiode", "GE", 0.0, 10.0)),
]


def _move_gc(v: Variant, k: int, dy: float) -> None:
    v.move("gc", f"gc{k}", 0.0, dy)


def cut_inputs(k: int):
    """Cut both input routes of core k on their row straights: the grating guide is cut off from its circuit."""

    def f(v: Variant) -> None:
        geo = _mod("blocks.geo")
        for pol in geo.POLS:
            x = (geo.fan_p(pol, k)[0] + geo.split_in(pol, k)[0]) / 2
            y = geo.row(pol, k)[1]
            v.cut_metal(f"{pol}{k}_in", "WG", (x - 0.05, y - 2.0, x + 0.05, y + 2.0))

    return f


# tag, note, edit, text expected in a finding
GUARD_CASES = [
    ("g1", "upper arm of the TE demultiplexers cut by 0.1 um (7)", lambda v: v.cut_metal("arm_up_te", "WG", (240.0, 45.0, 240.1, 55.0)), "closed loops"),
    ("g2", "lane into photodiode 5 cut by 0.1 um", cut_lane(5, 0.1), "closed loops"),
    ("g3", "grating guide 3 moved 0.6 um toward guide 4 (0.8 um gap)", lambda v: _move_gc(v, 3, -0.6), "gaps"),
    ("g4", "both input routes of core 1 cut by 0.1 um", cut_inputs(1), "pieces"),
]


def heater_end_off(cell: str, run_um: float, dy_um: float):
    """The last run_um (x) of the heater at its east end, with its contact tab, moved dy_um north: a partial offset."""

    def f(v: Variant) -> None:
        c = v.cell(cell)
        li = v.layer("HEATER")
        dbu = v.dbu
        heat = kdb.Region(c.shapes(li)).merged()
        xe = max(p.bbox().center().x for p in kdb.Region(c.shapes(v.layer("VIA1"))).merged().each())
        big = 10**9
        end = heat & kdb.Region(kdb.Box(xe - round(run_um / dbu), -big, big, big))
        new = (heat - end) + end.moved(0, round(dy_um / dbu))
        c.shapes(li).clear()
        c.shapes(li).insert(new)

    return f


# tag, note, cell, layer, dx, dy, text expected in a device guard finding
DEVICE_CASES = [
    ("g10", "TE heaters moved 2 um north (7)", "phase_shifter_te", "HEATER", 0.0, 2.0, "heater centre"),
    ("g11", "TM heaters moved 2 um south (7)", "phase_shifter_tm", "HEATER", 0.0, -2.0, "heater centre"),
    ("g12", "TE heater-end vias moved 3 um north, off the heater tab (14)", "phase_shifter_te", "VIA1", 0.0, 3.0, "via not on its heater"),
    ("g13", "germanium moved 3 um along the guide (14)", "photodiode", "GE", 3.0, 0.0, "germanium"),
]


def guard_cases() -> int:
    """The core guard passes on the built layout and reports every broken copy; the radius guard passes on the drawn
    corners and reports a corner asked at 200 um; the heater guard passes on the drawn ends and reports ends moved 15 um
    off the bar; the device guard passes on the built layout and reports heaters moved 2 um north or south of their arm,
    heater-end vias moved off the heater tab, the east 30 um of a heater moved 3 um north and germanium moved
    along the guide. Returns the number of failures."""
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
    show("g5", "drawn corners", guards.radius_guard(table), None)
    show("g6", "corner of te7_n asked at 200 um", guards.radius_guard([(n, [200.0] * len(q) if n == "te7_n" else q, u) for n, q, u in table]), "te7_n")
    elec, geo = _mod("blocks.elec"), _mod("blocks.geo")
    ends = {f"{p}{k}_{e}": elec.heater_end(p, k, e) for p in geo.POLS for k in geo.KS for e in ("e1", "e2")}
    show("g7", "drawn heater ends", guards.heater_guard(ends), None)
    ends["te4_e1"] = ends["te4_e1"] + np.array([0.0, -15.0])
    ends["tm2_e2"] = ends["tm2_e2"] + np.array([15.0, 0.0])
    out = guards.heater_guard(ends)
    show("g8", "heater ends of TE 4 (return side) and TM 2 (lead side) moved 15 um", out, "te4")
    if not any("tm2" in o for o in out):
        bad += 1
        print("g8 lead-side end of TM 2 NOT reported", flush=True)
    v = Variant(_gds())
    show("g9", "built layout (device guard)", guards.device_guard(v.layout.top_cell()), None)
    for tag, note, cell, lay, dx, dy, want in DEVICE_CASES:
        v = Variant(_gds())
        v.shift_layer(cell, lay, dx, dy)
        show(tag, note, guards.device_guard(v.layout.top_cell()), want)
    v = Variant(_gds())
    heater_end_off("phase_shifter_te", 30.0, 3.0)(v)
    show("g14", "east 30 um of the TE heater moved 3 um north (partial offset, about 18 % of the span)",
         guards.device_guard(v.layout.top_cell()), "heater centre")
    print("GUARD TESTS", "PASS" if not bad else f"FAIL ({bad})")
    return bad


def main() -> int:
    return 1 if cli(CHIP, CASES, __doc__) + guard_cases() else 0


if __name__ == "__main__":
    sys.exit(main())
