"""Unit cells: 2 x 2 MMI, SOA, waveguide crossing, bond pad, metal trace. Dimensions: config/cells.yaml (tags there).

mmi2x2      rectangular multimode section on WG, length and width from the picture; ports at +-port_offset on the
            two end faces, gdsfactory order: o1 west lower, o2 west upper, o3 east upper, o4 east lower (lower = -y).
            No access tapers (not resolved). [paper: p.3 Sec. II 2 x 2 MMIs]
soa         butt-joint SOA [paper: p.3]: passive-width WG through the section (continuity), the active section on SOA
            and the top electrode on M3 over the same length; o1 west, o2 east; e1 where the pad trace lands.
crossing    two straights crossing at right angles (shallow-etched crossing, p.4; its plan view is not resolved):
            o1 west, o2 north, o3 east, o4 south.
pad         bond pad on M3 with a bond opening (PADOPEN); e1 at the centre.
trace       Manhattan metal trace on M3 (one polygon, no ports).
"""

from __future__ import annotations

from collections.abc import Sequence

import gdsfactory as gf

from .common import add_region, layer, params, path_polygon, region


def _box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@gf.cell
def mmi2x2() -> gf.Component:
    m = params("mmi2x2")
    w = float(params("xsection")["wg_width"])
    L, W, d = float(m["length"]), float(m["width"]), float(m["port_offset"])
    c = gf.Component()
    add_region(c, region([_box(-L / 2, -W / 2, L / 2, W / 2)]), "WG")
    wg = layer("WG")
    c.add_port("o1", center=(-L / 2, -d), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(-L / 2, d), width=w, orientation=180, layer=wg)
    c.add_port("o3", center=(L / 2, d), width=w, orientation=0, layer=wg)
    c.add_port("o4", center=(L / 2, -d), width=w, orientation=0, layer=wg)
    c.info["length_um"] = L
    return c


@gf.cell
def soa(length: float, land: str = "w", dx: float = 0.0) -> gf.Component:
    """SOA of `length`; e1 sits where the pad trace lands on the electrode: land w / e = the west / east end (facing
    out along the row), n / s = the north / south edge at dx from the centre (facing out)."""
    s = params("soa")
    w = float(params("xsection")["wg_width"])
    we, wa = float(s["electrode_width"]), float(s["active_width"])
    L = float(length)
    c = gf.Component()
    add_region(c, region([_box(-L / 2, -w / 2, L / 2, w / 2)]), "WG")
    add_region(c, region([_box(-L / 2, -wa / 2, L / 2, wa / 2)]), "SOA")
    add_region(c, region([_box(-L / 2, -we / 2, L / 2, we / 2)]), "M3")
    wg = layer("WG")
    c.add_port("o1", center=(-L / 2, 0), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(L / 2, 0), width=w, orientation=0, layer=wg)
    at = {"w": ((-L / 2, 0.0), 180), "e": ((L / 2, 0.0), 0), "n": ((dx, we / 2), 90), "s": ((dx, -we / 2), 270)}
    if land not in at:
        raise ValueError(f"soa land {land!r}")
    (ex, ey), ori = at[land]
    c.add_port("e1", center=(ex, ey), width=we / 2, orientation=ori, layer=layer("M3"), port_type="electrical")
    c.info["length_um"] = L
    return c


@gf.cell
def crossing() -> gf.Component:
    a = float(params("crossing")["arm_length"])
    w = float(params("xsection")["wg_width"])
    c = gf.Component()
    add_region(c, region([_box(-a / 2, -w / 2, a / 2, w / 2), _box(-w / 2, -a / 2, w / 2, a / 2)]), "WG")
    wg = layer("WG")
    c.add_port("o1", center=(-a / 2, 0), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(0, a / 2), width=w, orientation=90, layer=wg)
    c.add_port("o3", center=(a / 2, 0), width=w, orientation=0, layer=wg)
    c.add_port("o4", center=(0, -a / 2), width=w, orientation=270, layer=wg)
    return c


@gf.cell
def pad(sx: float, sy: float) -> gf.Component:
    t = float(params("pad")["opening_inset"])
    c = gf.Component()
    add_region(c, region([_box(-sx / 2, -sy / 2, sx / 2, sy / 2)]), "M3")
    add_region(c, region([_box(-sx / 2 + t, -sy / 2 + t, sx / 2 - t, sy / 2 - t)]), "PADOPEN")
    c.add_port("e1", center=(0, 0), width=min(sx, sy) / 2, orientation=90, layer=layer("M3"), port_type="electrical")
    return c


_TR: dict[str, gf.Component] = {}


def trace(name: str, pts: Sequence[tuple[float, float]]) -> gf.Component:
    """Metal trace cell `name` along Manhattan points (um); square ends extended by half the width so that corners
    and the landing on a pad or electrode are filled."""
    if name in _TR:
        return _TR[name]
    w = float(params("trace")["width"])
    c = gf.Component(name=name)
    polys = []
    for a, b in zip(pts[:-1], pts[1:], strict=True):
        if abs(a[0] - b[0]) > 1e-9 and abs(a[1] - b[1]) > 1e-9:
            raise ValueError(f"trace {name}: segment {a} -> {b} is not Manhattan")
        polys.append(_ext(a, b, w))
    add_region(c, region(polys), "M3")
    _TR[name] = c
    return c


def _ext(a: tuple[float, float], b: tuple[float, float], w: float) -> list[tuple[float, float]]:
    x0, x1 = sorted((a[0], b[0]))
    y0, y1 = sorted((a[1], b[1]))
    return _box(x0 - w / 2, y0 - w / 2, x1 + w / 2, y1 + w / 2)


def clear_cache() -> None:
    _TR.clear()


__all__ = ["mmi2x2", "soa", "crossing", "pad", "trace", "path_polygon"]
