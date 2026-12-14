"""Unit cells. Dimensions: config/cells.yaml (tags there); lengths given in px there are converted by the caller.

mmi          rectangular multimode section on WG with nw ports on the west face and ne on the east face, centred at
             the origin; ports numbered counter-clockwise from the west-bottom (gdsfactory order): west o1.. bottom
             to top, then east top to bottom. Outer ports at +-port_offset, a middle port (3 per face) at 0.
             No access tapers (not resolved).
cpl_ring     the RAMZI ring coupler: 2 x 2 MMI with a tapered body (end width -> middle width -> end width) [paper:
             p.4]; ports like mmi (2 + 2).
heater       thermo-optic heater on a straight waveguide piece: WG through (o1 west, o2 east), HEATER strip between
             the two lead ends, one M3 contact under each lead end (e1 west, e2 east; facing the side the leads come
             from). HEATER is a resistor, so e1 and e2 are two nets.
phase        electro-optic phase section (MZM arm, phase modulator): WG from o1 (origin, west) to o2 (east) with the
             M3 electrode on top; e1 on the electrode next to the o2 end (where the RF line leaves), facing +y.
laser        tunable DBR laser: WG from the rear end to o1 (origin, east end); per section one M3 electrode: the
             contact strip on the ridge (over the waveguide, across the measured bright bar, split at the measured
             gaps), the pad box north of it joined to it, and where measured a lower link box (section 3 runs east
             under the gap to section 4); each section is one metal island. e1..e4 at the lead landings on the box
             tops (facing north). The active and grating regions are not resolved (not drawn).
pd           waveguide photodiode: WG stub from o1 (origin, facing east) to the west, M3 contact square on it, e1 on
             the contact edge (south for e_side -1, north for +1).
crossing     two straights crossing at the origin, drawn in chip axes (placed without rotation): arm A at `rot` deg
             (o1 at its back end, o3 at its front end), arm B at `rot + angle` deg (o2 front, o4 back). Arm ends are
             snapped to the 1 nm grid and the end faces are normal to the nominal arm direction, so the routes that
             meet them share the face points exactly. Plan view not resolved [assumed].
pad          rectangular DC pad or round RF pad on M3 with a bond opening (PADOPEN); e1 at the centre.
trace        metal lead on M3 along a centre line with rounded corners (blocks/plan.py rounds them; any angle); the
             two ends square, extended by half the width so the landings on pads and electrodes are filled.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf

from .common import add_region, layer, params, region


def _box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _wg() -> float:
    return float(params("xsection")["wg_width"])


def _pw(v: float) -> float:
    """Port width on the 2 nm grid kfactory needs (port centre on the 1 nm grid)."""
    return round(float(v) / 0.002) * 0.002


def _offsets(n: int, d: float) -> list[float]:
    return {1: [0.0], 2: [-d, d], 3: [-d, 0.0, d]}[n]


@gf.cell
def mmi(length: float, width: float, port_offset: float, nw: int, ne: int) -> gf.Component:
    L, W, d, w = float(length), float(width), float(port_offset), _wg()
    c = gf.Component()
    add_region(c, region([_box(-L / 2, -W / 2, L / 2, W / 2)]), "WG")
    k = 1
    for y in _offsets(nw, d):  # west, bottom to top
        c.add_port(f"o{k}", center=(-L / 2, y), width=w, orientation=180, layer=layer("WG"))
        k += 1
    for y in reversed(_offsets(ne, d)):  # east, top to bottom
        c.add_port(f"o{k}", center=(L / 2, y), width=w, orientation=0, layer=layer("WG"))
        k += 1
    c.info["length_um"] = L
    return c


@gf.cell
def cpl_ring(length: float, taper: float, end_width: float, mid_width: float, port_offset: float) -> gf.Component:
    L, t, we, wm, d, w = float(length), float(taper), float(end_width), float(mid_width), float(port_offset), _wg()
    c = gf.Component()
    poly = [(-L / 2, -we / 2), (-L / 2 + t, -wm / 2), (L / 2 - t, -wm / 2), (L / 2, -we / 2),
            (L / 2, we / 2), (L / 2 - t, wm / 2), (-L / 2 + t, wm / 2), (-L / 2, we / 2)]
    add_region(c, region([poly]), "WG")
    wg = layer("WG")
    c.add_port("o1", center=(-L / 2, -d), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(-L / 2, d), width=w, orientation=180, layer=wg)
    c.add_port("o3", center=(L / 2, d), width=w, orientation=0, layer=wg)
    c.add_port("o4", center=(L / 2, -d), width=w, orientation=0, layer=wg)
    c.info["length_um"] = L
    return c


@gf.cell
def heater(span: float, side: str) -> gf.Component:
    """span: distance between the two lead ends (um); side n / s: the leads come from +y / -y."""
    h = params("heater")
    sw, ct, w = float(h["strip_width"]), float(h["contact"]), _wg()
    a = float(span) / 2
    L = 2 * a + ct
    c = gf.Component()
    add_region(c, region([_box(-L / 2, -w / 2, L / 2, w / 2)]), "WG")
    add_region(c, region([_box(-a, -sw / 2, a, sw / 2)]), "HEATER")
    add_region(c, region([_box(-a - ct / 2, -ct / 2, -a + ct / 2, ct / 2)]), "M3")
    add_region(c, region([_box(a - ct / 2, -ct / 2, a + ct / 2, ct / 2)]), "M3")
    wg = layer("WG")
    c.add_port("o1", center=(-L / 2, 0), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(L / 2, 0), width=w, orientation=0, layer=wg)
    ori, ye = (90, ct / 2) if side == "n" else (270, -ct / 2)  # terminals on the contact edge facing the leads
    c.add_port("e1", center=(-a, ye), width=_pw(ct / 2), orientation=ori, layer=layer("M3"), port_type="electrical")
    c.add_port("e2", center=(a, ye), width=_pw(ct / 2), orientation=ori, layer=layer("M3"), port_type="electrical")
    c.info["length_um"] = L
    return c


@gf.cell
def phase(length: float) -> gf.Component:
    we = float(params("phase")["electrode_width"])
    wrf = float(params("trace")["rf_width"])
    L, w = float(length), _wg()
    c = gf.Component()
    add_region(c, region([_box(0, -w / 2, L, w / 2)]), "WG")
    add_region(c, region([_box(0, -we / 2, L, we / 2)]), "M3")
    wg = layer("WG")
    c.add_port("o1", center=(0, 0), width=w, orientation=180, layer=wg)
    c.add_port("o2", center=(L, 0), width=w, orientation=0, layer=wg)
    c.add_port("e1", center=(L - wrf / 2, we / 2), width=_pw(we / 2), orientation=90, layer=layer("M3"),
               port_type="electrical")
    c.info["length_um"] = L
    return c


@gf.cell
def laser(rear: float, el_y: tuple[float, float], sections: tuple[tuple[float, float], ...],
          land: tuple[float, ...], bar: tuple[float, float], strips: tuple[tuple[float, float], ...],
          links: tuple[tuple[float, float, float], ...] = ()) -> gf.Component:
    """All x relative to o1 (the east end, x 0; rear < 0); y relative to the waveguide (um, +y north).
    el_y = (bottom, top) of the pad boxes; bar = (bottom, top) of the contact strips on the ridge (the box bottom is
    the bar top, so box and strip touch); strips[k] = x extent of section k's strip; links = (x0, x1, top) boxes from
    the bar top up to `top`, joined to the section whose strip they sit on."""
    w = _wg()
    c = gf.Component()
    add_region(c, region([_box(rear, -w / 2, 0.0, w / 2)]), "WG")
    y0, y1 = el_y
    b0, b1 = bar
    polys = [_box(a, y0, b, y1) for a, b in sections]
    polys += [_box(a, b0, b, b1) for a, b in strips]
    polys += [_box(a, b1, b, t) for a, b, t in links]
    m = region(polys)
    if m.count() != len(sections):
        raise ValueError(f"laser: {m.count()} metal islands for {len(sections)} sections (strips, boxes or links touch)")
    add_region(c, m, "M3")
    c.add_port("o1", center=(0, 0), width=w, orientation=0, layer=layer("WG"))
    lw = float(params("trace")["lead_width"])
    for k, x in enumerate(land, start=1):
        c.add_port(f"e{k}", center=(x, y1), width=_pw(lw), orientation=90, layer=layer("M3"), port_type="electrical")
    c.info["length_um"] = -rear
    return c


@gf.cell
def pd(length: float, contact: float, contact_at: float, e_side: int) -> gf.Component:
    w = _wg()
    L, ct, xc = float(length), float(contact), float(contact_at)
    c = gf.Component()
    add_region(c, region([_box(-L, -w / 2, 0, w / 2)]), "WG")
    add_region(c, region([_box(-xc - ct / 2, -ct / 2, -xc + ct / 2, ct / 2)]), "M3")
    c.add_port("o1", center=(0, 0), width=w, orientation=0, layer=layer("WG"))
    c.add_port("e1", center=(-xc, e_side * ct / 2), width=_pw(ct / 2), orientation=90 if e_side > 0 else 270,
               layer=layer("M3"), port_type="electrical")
    c.info["length_um"] = L
    return c


def _g(v: float) -> float:
    return round(float(v), 3)


@gf.cell
def crossing(arm: float, angle: float = 90.0, rot: float = 0.0) -> gf.Component:
    a, w = float(arm), _wg()
    da, db = float(rot), float(rot) + float(angle)
    ua = (math.cos(math.radians(da)), math.sin(math.radians(da)))
    ub = (math.cos(math.radians(db)), math.sin(math.radians(db)))
    o1 = (_g(-a / 2 * ua[0]), _g(-a / 2 * ua[1]))
    o3 = (_g(a / 2 * ua[0]), _g(a / 2 * ua[1]))
    o2 = (_g(a / 2 * ub[0]), _g(a / 2 * ub[1]))
    o4 = (_g(-a / 2 * ub[0]), _g(-a / 2 * ub[1]))
    c = gf.Component()
    add_region(c, region([_arm(o1, o3, da, w), _arm(o4, o2, db, w)]), "WG")
    wg = layer("WG")
    c.add_port("o1", center=o1, width=w, orientation=(da + 180) % 360, layer=wg)
    c.add_port("o2", center=o2, width=w, orientation=db % 360, layer=wg)
    c.add_port("o3", center=o3, width=w, orientation=da % 360, layer=wg)
    c.add_port("o4", center=o4, width=w, orientation=(db + 180) % 360, layer=wg)
    return c


def _arm(p: tuple[float, float], q: tuple[float, float], deg: float, w: float) -> list[tuple[float, float]]:
    """Straight arm p -> q with both faces normal to the nominal direction `deg` (the same corner points the routes
    meeting these faces compute, cells/wg.py _normal)."""
    from .wg import _normal

    n = _normal(deg) * w / 2
    return [(p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), (q[0] - n[0], q[1] - n[1]),
            (p[0] - n[0], p[1] - n[1])]


@gf.cell
def pad_rect(sx: float, sy: float, inset: float) -> gf.Component:
    t = float(inset)
    c = gf.Component()
    add_region(c, region([_box(-sx / 2, -sy / 2, sx / 2, sy / 2)]), "M3")
    add_region(c, region([_box(-sx / 2 + t, -sy / 2 + t, sx / 2 - t, sy / 2 - t)]), "PADOPEN")
    c.add_port("e1", center=(0, 0), width=_pw(min(sx, sy) / 2), orientation=90, layer=layer("M3"), port_type="electrical")
    return c


@gf.cell
def pad_round(diameter: float, inset: float) -> gf.Component:
    r, ri, n = float(diameter) / 2, float(diameter) / 2 - float(inset), 96
    c = gf.Component()
    add_region(c, region([[(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]]),
               "M3")
    add_region(c, region([[(ri * math.cos(2 * math.pi * k / n), ri * math.sin(2 * math.pi * k / n))
                           for k in range(n)]]), "PADOPEN")
    c.add_port("e1", center=(0, 0), width=_pw(r), orientation=180, layer=layer("M3"), port_type="electrical")
    return c


_TR: dict[str, gf.Component] = {}


def trace(name: str, pts: Sequence[tuple[float, float]], width: float) -> gf.Component:
    """Metal lead cell `name` along a centre line (um) whose corners are already rounded (blocks/plan.py); mitred
    sides, both ends square and extended by half the width, so the landings on pads and electrodes are filled."""
    if name in _TR:
        return _TR[name]
    import numpy as np

    from .wg import _strips

    w = float(width)
    P = np.asarray(pts, float)
    P = P[np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-6]]
    u0 = (P[1] - P[0]) / np.hypot(*(P[1] - P[0]))
    u1 = (P[-1] - P[-2]) / np.hypot(*(P[-1] - P[-2]))
    P[0] -= u0 * w / 2
    P[-1] += u1 * w / 2
    d0, d1 = math.degrees(math.atan2(u0[1], u0[0])), math.degrees(math.atan2(u1[1], u1[0]))
    c = gf.Component(name=name)
    add_region(c, region(_strips(P, w, d0, d1)), "M3")
    _TR[name] = c
    return c


def clear_cache() -> None:
    _TR.clear()
