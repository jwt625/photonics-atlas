"""Unit cells: 1 x 2 MMI, SOA, waveguide crossing, bond pad, metal lead. Dimensions: config/cells.yaml (tags there).

mmi1x2      rectangular multimode section on WG; o1 at the middle of the west face, o2 (upper, +y) and o3 (lower) at
            +-port_offset on the east face. Splitters are placed rotated by 180 deg (light runs west). Access tapers are
            not resolved on the picture and not drawn. [paper: p.2 Sec. II, 1x2 MMIs]
soa         butt-joint SOA: passive-width WG through the section (continuity), the active section on SOA and the top
            contact bar on M3 over the same length, on the ridge; o1 west, o2 east; e1 where the pad lead lands.
crossing    two straights crossing at any angle (shallow-etched crossing, plan view not resolved): path 1 runs o1 -> o3
            along a1, path 2 runs o2 -> o4 along a2 (degrees).
pad         bond pad on M3 with a bond opening (PADOPEN); e1 at the centre.
lead        Manhattan metal lead on M3 (one polygon, no ports).
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf

from .common import add_region, layer, params, path_polygon, region


def _box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@gf.cell
def mmi1x2() -> gf.Component:
    m = params("mmi1x2")
    w = float(params("xsection")["wg_width"])
    L, W, d = float(m["length"]), float(m["width"]), float(m["port_offset"])
    c = gf.Component()
    add_region(c, region([_box(-L / 2, -W / 2, L / 2, W / 2)]), "WG")
    wg = layer("WG")
    c.add_port("o1", center=(-L / 2, 0.0), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(L / 2, d), width=w, orientation=0, layer=wg)
    c.add_port("o3", center=(L / 2, -d), width=w, orientation=0, layer=wg)
    c.info["length_um"] = L
    return c


@gf.cell
def soa(length: float, land: str = "w", dx: float = 0.0, metal_w: float = 0.0) -> gf.Component:
    """SOA of `length`; land w / e = the lead arrives at the west / east bar end, n / s = on the north / south edge
    at dx from the centre. metal_w: contact metal beyond the west end of the section (over the passive guide)."""
    s = params("soa")
    w = float(params("xsection")["wg_width"])
    we, wa = float(s["electrode_width"]), float(s["active_width"])
    L = float(length)
    c = gf.Component()
    add_region(c, region([_box(-L / 2, -w / 2, L / 2, w / 2)]), "WG")
    add_region(c, region([_box(-L / 2, -wa / 2, L / 2, wa / 2)]), "SOA")
    add_region(c, region([_box(-L / 2 - metal_w, -we / 2, L / 2, we / 2)]), "M3")
    wg = layer("WG")
    c.add_port("o1", center=(-L / 2, 0), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(L / 2, 0), width=w, orientation=0, layer=wg)
    at = {"w": ((-L / 2, 0.0), 180), "e": ((L / 2, 0.0), 0), "n": ((dx, we / 2), 90), "s": ((dx, -we / 2), 270)}
    (ex, ey), ori = at[land]
    c.add_port("e1", center=(ex, ey), width=we / 2, orientation=ori, layer=layer("M3"), port_type="electrical")
    c.info["length_um"] = L
    return c


@gf.cell
def crossing(a1: float = 0.0, a2: float = 90.0) -> gf.Component:
    a = float(params("crossing")["arm_length"])
    w = float(params("xsection")["wg_width"])
    c = gf.Component()
    ends = []
    for ang in (a1, a2):
        t = math.radians(ang)
        ends.append((a / 2 * math.cos(t), a / 2 * math.sin(t)))
    add_region(c, region([path_polygon([(-x, -y), (x, y)], w) for x, y in ends]), "WG")
    wg = layer("WG")
    for name, (x, y), ori in (
        ("o1", (-ends[0][0], -ends[0][1]), a1 + 180),
        ("o3", ends[0], a1),
        ("o2", (-ends[1][0], -ends[1][1]), a2 + 180),
        ("o4", ends[1], a2),
    ):
        c.add_port(name, center=(x, y), width=w, orientation=ori % 360, layer=wg)
    return c


@gf.cell
def pad() -> gf.Component:
    p = params("pad")
    s, o = float(p["size"]), float(p["opening"])
    c = gf.Component()
    add_region(c, region([_box(-s / 2, -s / 2, s / 2, s / 2)]), "M3")
    add_region(c, region([_box(-o / 2, -o / 2, o / 2, o / 2)]), "PADOPEN")
    c.add_port("e1", center=(0, 0), width=o, orientation=90, layer=layer("M3"), port_type="electrical")
    return c


def lead(name: str, pts: Sequence[tuple[float, float]]) -> gf.Component:
    """Manhattan lead cell `name` (unique) along pts (um); square ends extended by half the width, so the landing on a
    pad or a contact bar is filled; the outer corner of every turn is cut at 45 deg (cells.yaml lead.corner_cut)."""
    w, k = float(params("lead")["width"]), float(params("lead")["corner_cut"])
    c = gf.Component(name=name)
    polys = []
    for a, b in zip(pts[:-1], pts[1:], strict=True):
        if abs(a[0] - b[0]) > 1e-9 and abs(a[1] - b[1]) > 1e-9:
            raise ValueError(f"lead {name}: segment {a} -> {b} is not Manhattan")
        x0, x1 = sorted((a[0], b[0]))
        y0, y1 = sorted((a[1], b[1]))
        polys.append(_box(x0 - w / 2, y0 - w / 2, x1 + w / 2, y1 + w / 2))
    r = region(polys)
    for p, q, s in zip(pts[:-2], pts[1:-1], pts[2:], strict=True):
        sx = math.copysign(1.0, (q[0] - p[0]) + (q[0] - s[0]))  # the outer corner points away from both neighbours
        sy = math.copysign(1.0, (q[1] - p[1]) + (q[1] - s[1]))
        if abs(p[0] - s[0]) < 1e-9 or abs(p[1] - s[1]) < 1e-9:
            continue  # straight on
        x, y = q[0] + sx * w / 2, q[1] + sy * w / 2
        r -= region([[(x, y), (x - sx * k, y), (x, y - sy * k)]])
    add_region(c, r, "M3")
    return c
