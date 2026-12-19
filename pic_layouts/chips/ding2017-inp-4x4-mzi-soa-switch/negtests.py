"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is
caught; logs stay). The list of cases is CASES below; GUARD_CASES are those of the build guards (guards.py), run in
memory.

Run from the repository root:
    uv run python -m pic_layouts.chips.ding2017-inp-4x4-mzi-soa-switch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import argparse
import importlib
import sys
from functools import cache
from pathlib import Path

import numpy as np

from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
GDS = CHIP / "outputs" / "layout.gds"
PKG = "pic_layouts.chips.ding2017-inp-4x4-mzi-soa-switch"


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


def _route(rid: str):
    return next(r for r in _mod("blocks.routes").plan()[0] if r.id == rid)


def _mid(rid: str) -> tuple[np.ndarray, np.ndarray]:
    """Mid point of a route's centre line and its unit direction there."""
    C = np.asarray(_route(rid).C, float)
    i = len(C) // 2
    d = C[i + 1] - C[i]
    return C[i], d / np.hypot(*d)


def cut_route(rid: str, gap: float):
    """Cut a gap across a route at the middle of its centre line (the route runs along x there)."""

    def f(v: Variant) -> None:
        p, d = _mid(rid)
        if abs(d[0]) < 0.99:
            raise ValueError(f"{rid}: not horizontal at its middle")
        v.cut_metal(f"wg_{rid}", "WG", (p[0] - gap / 2, p[1] - 3.0, p[0] + gap / 2, p[1] + 3.0))

    return f


def _redraw(v: Variant, rid: str, C) -> None:
    common = _mod("cells.common")
    sh = v.cell(f"wg_{rid}").shapes(v.layer("WG"))
    for s in [s for s in sh.each() if not s.is_text()]:
        s.delete()
    sh.insert(common.region([common.path_polygon(np.asarray(C, float), 2.0)]))


def _corner_polyline(rid: str) -> np.ndarray:
    """Start, corner, end of a one-corner route: the corner at the meeting of its end tangents."""
    C = np.asarray(_route(rid).C, float)
    p0, d0 = C[0], C[1] - C[0]
    p1, d1 = C[-1], C[-1] - C[-2]
    t = np.linalg.solve(np.column_stack([d0, -d1]), p1 - p0)
    return np.array([p0, p0 + t[0] * d0, p1])


def sharp_route(rid: str):
    return lambda v: _redraw(v, rid, _corner_polyline(rid))


def radius_route(rid: str, radius: float):
    """The route redrawn with its circular corner at `radius`: an under-radius bend without a kink."""

    def f(v: Variant) -> None:
        C, used = _mod("cells.route").corners(_corner_polyline(rid), radius, circular=True)
        if used > radius + 1e-6:
            raise ValueError(f"{rid}: corner drawn at {used}, asked {radius}")
        _redraw(v, rid, C)

    return f


def sbend_route(rid: str, radius: float):
    """The route redrawn as a straight and one short Euler S-bend of about `radius` at its end: an under-radius S-bend."""

    def f(v: Variant) -> None:
        euler = _mod("cells.euler")
        C = np.asarray(_route(rid).C, float)
        p, q = C[0], C[-1]
        dy = q[1] - p[1]
        for run in np.arange(20.0, abs(q[0] - p[0]), 1.0):
            loc, R = euler.sbend(run, dy)
            if R >= radius:
                break
        sgn = 1.0 if q[0] > p[0] else -1.0
        S = np.column_stack([q[0] - sgn * run + sgn * loc[:, 0], p[1] + loc[:, 1]])
        _redraw(v, rid, np.vstack([p, S]))

    return f


def shuffle_radius(rid: str, radius: float):
    """A one-piece shuffle route redrawn with its two circular corners at `radius` (drawn 110 um)."""

    def f(v: Variant) -> None:
        route = _mod("cells.route")
        C = np.asarray(_route(rid).C, float)
        xv = C[:, 0].max()
        k = next(i for i in range(len(C)) if C[i, 0] <= xv - 119.999 and i > 2)  # end of the corner part (corner + 10 um)
        pts = np.array([C[0], (xv, C[0, 1]), (xv, C[k, 1]), C[k]])
        Cc, used = route.corners(pts, radius, circular=True)
        if used > radius + 1e-6:
            raise ValueError(f"{rid}: corners drawn at {used}, asked {radius}")
        _redraw(v, rid, route.join(Cc, C[k:]))

    return f


def kink(rid: str, deg: float):
    """A tent kink of `deg` in the middle of the longest straight of a route (its ends unchanged)."""

    def f(v: Variant) -> None:
        C = np.asarray(_route(rid).C, float)
        L = np.hypot(*np.diff(C, axis=0).T)
        i = int(np.argmax(L))
        a, b = C[i], C[i + 1]
        u = (b - a) / L[i]
        m = (a + b) / 2 + np.array([-u[1], u[0]]) * (L[i] / 2) * np.tan(np.radians(deg / 2))
        _redraw(v, rid, np.vstack([C[: i + 1], m, C[i + 1:]]))

    return f


def pad_spacing(v: Variant) -> None:
    b = v.inst("stage_in12_a", "pp1").dbbox()
    v.add_box("stage_in12_a", "M2", (b.right + 2.0, b.bottom, b.right + 6.0, b.top))


def lpad_short(v: Variant) -> None:
    a, b = v.inst("stage_in12_a", "sp1").dbbox(), v.inst("stage_in12_a", "sp2").dbbox()
    x = (max(a.left, b.left) + min(a.right, b.right)) / 2
    v.add_box("stage_in12_a", "M2", (x - 3.0, b.top - 5.0, x + 3.0, a.bottom + 5.0))


def lead_cut(v: Variant) -> None:
    b = v.inst("stage_in12_a", "l1").dbbox()
    y = b.center().y
    v.cut_metal("lead_in12_a_1", "M1", (b.left - 20.0, y - 1.0, b.right + 20.0, y + 1.0))


def island(v: Variant) -> None:
    x0, y0, _, _ = _mod("blocks.geo").die_um()
    v.add_box(v.top(), "M2", (x0 + 2000.0, y0 + 1990.0, x0 + 2030.0, y0 + 2020.0))


def clear_layer(cell: str, layer: str):
    def f(v: Variant) -> None:
        sh = v.cell(cell).shapes(v.layer(layer))
        if not sum(1 for _ in sh.each()):
            raise ValueError(f"{cell} has no {layer} shapes")
        sh.clear()

    return f


def shift(cell: str, layer: str, dx: float, dy: float):
    return lambda v: v.shift_layer(cell, layer, dx, dy)


BAR = [("o1", "o4"), ("o2", "o3")]

CASES = [
    Case("a", "ports", "stage in12_c (second switch, inputs 1-2) shifted 0.5 um", lambda v: v.move(v.top(), "in12_c", 0.5)),
    Case("b", "conn", "route from in12_a to in12_c deleted", lambda v: v.delete_instance("in12_wg", "in12_r1")),
    Case("c", "conn", "names of the routes in12_r1 and in12_r4 swapped", lambda v: v.swap_names("in12_wg", "in12_r1", "in12_r4")),
    Case("d", "conn", "names of the facet routes r_fin3u and r_fin3l swapped", lambda v: v.swap_names("in34_wg", "r_fin3u", "r_fin3l")),
    Case("e", "conn", "shuffle crossing 1 redrawn as a bar (o1-o4, o2-o3)", lambda v: v.rewire("shuffle", "sh_x1", BAR, width=2.0)),
    Case("f", "conn", "45 deg crossing of the output block 3-4 redrawn as a bar", lambda v: v.rewire("out34_wg", "out34_x", BAR, width=2.0)),
    Case("g", "optical", "2 um gap cut across route in12_r1", cut_route("in12_r1", 2.0)),
    Case("h", "wg", "6 nm gap cut across route in34_r4", cut_route("in34_r4", 0.006)),
    Case("i", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("j", "bends", "route in12_r2a rebuilt with a sharp corner", sharp_route("in12_r2a")),
    Case("k", "bends", "route out34_r3b redrawn with a 60 um circular corner (drawn 100, floor 100)", radius_route("out34_r3b", 60.0)),
    Case("l", "metal", "M2 box 2 um from round pad 1 of in12_a", pad_spacing),
    Case("m", "metal", "2 um gap across lead 1 of in12_a", lead_cut),
    Case("n", "metal", "M2 bridge between the two L pads of in12_a", lpad_short),
    Case("o", "metal", "unlabelled metal island", island),
    Case("p", "nets", "contact window under round pad 1 of in12_a removed (pad cut off from its lead)", clear_layer("lead_in12_a_1", "VIA1")),
    Case("q", "nets", "labels pm1 and pm2 swapped in stage in12_a", lambda v: v.swap_labels("stage_in12_a", "pm1", "pm2")),
    Case("r", "nets", "labels soa1 and soa2 swapped in stage out34_d", lambda v: v.swap_labels("stage_out34_d", "soa1", "soa2")),
    Case("s", "active", "electrodes of the 1000 um modulators (west to east) shifted 12 um north, off their arm (8)", shift("pm_1000_e", "M1", 0.0, 12.0)),
    Case("t", "active", "contact strips of the 230 um SOAs (west to east) shifted 4 um north, off their guide (8)", shift("soa_230_e", "M1", 0.0, 4.0)),
    Case("u", "bends", "facet route r_fin1u redrawn as a straight and a 130 um S-bend (drawn 735.7, floor 650)", sbend_route("r_fin1u", 130.0)),
    Case("v", "bends", "shuffle route sh_in12_c1 redrawn with 98 um corners (drawn 110, floor 106)", shuffle_radius("sh_in12_c1", 98.0)),
    Case("w", "bends", "1 deg tent kink in the vertical of shuffle route sh_in12_c1", kink("sh_in12_c1", 1.0)),
    Case("x", "active", "SOA sections of the 230 um SOAs (west to east) shifted 3 um north, off their guide (8)", shift("soa_230_e", "SOA", 0.0, 3.0)),
    Case("y", "active", "transitions of the 230 um SOAs (west to east) shifted 6 um north, off their guide (16)", shift("soa_230_e", "TRANS", 0.0, 6.0)),
]


def add_wg_box(cell: str, box):
    return lambda v: v.add_box(cell, "WG", box)


def _beside(rid: str, gap: float):
    """A 2 x 20 um core box `gap` um north of the middle of a horizontal route."""
    p, _ = _mid(rid)
    y = p[1] + 1.0 + gap
    return (p[0] - 10.0, y, p[0] + 10.0, y + 2.0)


# tag, note, edit, text expected in a finding
GUARD_CASES = [
    ("g1", "both arms of every 1000 um modulator (west to east) cut by 0.1 um", lambda v: v.cut_metal("pm_1000_e", "WG", (500.0, -3.0, 500.1, 3.0)), "closed loops"),
    ("g2", "route in12_r1 cut by 0.1 um", cut_route("in12_r1", 0.1), "closed loops"),
    ("g3", "core box 1 um beside route in34_r1", lambda v: v.add_box("wg_in34_r1", "WG", _beside("in34_r1", 1.0)), "gaps"),
    ("g4", "facet route r_fin1u deleted (facet stub cut off)", lambda v: v.delete_instance("in12_wg", "r_fin1u"), "pieces"),
]


def stray_transition(v: Variant) -> None:
    p, _ = _mid("in12_r1")
    v.add_box("wg_in12_r1", "TRANS", (p[0] - 10.0, p[1] - 4.0, p[0] + 10.0, p[1] + 4.0))

# tag, note, cell, layer, dx, dy, text expected in a device guard finding
DEVICE_CASES = [
    ("g6", "contact window under round pad 1 of in12_a moved 5 um across the lead", "lead_in12_a_1", "VIA1", 5.0, -5.0, "not inside M1"),
    ("g7", "SOA sections of the 230 um SOAs (west to east) moved 40 um north (8; one lands under the contact of the SOA above)", "soa_230_e", "SOA", 0.0, 40.0, "not under their gold"),
    ("g8", "contact windows of the 250 um SOAs moved 3 um north (8)", "soa_250_e", "VIA1", 0.0, 3.0, "not inside M1"),
]


def guard_cases() -> int:
    """The core guard passes on the built layout and reports every broken copy; the device guard passes on the built
    layout and reports contact windows moved out of their metal, SOA sections moved off their gold contact and a stray
    transition marker.
    Returns the number of failures."""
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
    v = Variant(_gds())
    show("g5", "built layout (device guard)", guards.device_guard(v.layout.top_cell()), None)
    for tag, note, cell, lay, dx, dy, want in DEVICE_CASES:
        v = Variant(_gds())
        v.shift_layer(cell, lay, dx, dy)
        show(tag, note, guards.device_guard(v.layout.top_cell()), want)
    v = Variant(_gds())
    stray_transition(v)
    show("g9", "stray transition marker on route in12_r1", guards.device_guard(v.layout.top_cell()), "transition pieces")
    print("GUARD TESTS", "PASS" if not bad else f"FAIL ({bad})")
    return bad


def main() -> int:
    return 1 if cli(CHIP, CASES, __doc__) + guard_cases() else 0


if __name__ == "__main__":
    sys.exit(main())
