"""Device cells, drawn in um from config/cells.yaml.

  grating(k)        guide k of the grating stack: 11 um wide section with 15 grooves at the measured offset, tapers to the
                    1.3 um guide on both ends; o1 west end (TE light), o2 east end (TM light); origin at the stack centre
  split(pol)        1 x 2 MMI with its tapers; o1 input, o2 north and o3 south output at the arm ends
  comb(pol)         2 x 2 MMI with its tapers; o1 north and o2 south input at the arm ends, o3 north and o4 south output
  arm_up(pol)       upper (north) arm: S-bend, straight, S-bend; o1 at the 1 x 2 side, o2 at the 2 x 2 side
  phase_shifter(pol) lower (south) arm with the thermo-optic heater over its middle; o1 / o2 as arm_up; e1 heater end on
                    the 2 x 2 side (return bar), e2 end on the 1 x 2 side (lead); a short contact tab north from each end
                    with an M2 land and a via
  mzi(pol)          demultiplexer cell of the four above, origin at the 2 x 2 centre; drawn for the light direction of
                    the half (TE west, TM east), so the instances are translations only
  photodiode()      Ge photodiode fed from both ends: o1 west, o2 east; e1 north contact (bias), e2 south (signal)
  pad(kind)         "gsg" lower probe pads, "dc" upper d.c. pads; e1 at the centre
  boxes(...)        lead, line and plate cells from polygons in chip coordinates

The demultiplexer parts are drawn in flow coordinates u (along the light, 2 x 2 centre at 0, 1 x 2 at u = -D) and put on
the chip axis by x = flow u (blocks/geo.py `flow`). Arm shapes: Euler S-bends measured on Fig. 3 (cells.yaml).
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from functools import cache

import gdsfactory as gf
import numpy as np

from ..blocks import geo
from . import euler, route
from .common import add_region, box, layer, params, path_polygon, region

Pt = tuple[float, float]
VIA_ENCLOSURE_UM = 1.0  # [assumed] heater around each heater-end via


def _eport(c: gf.Component, name: str, xy, ori: float, width: float, lay: str) -> None:
    c.add_port(name, center=(float(xy[0]), float(xy[1])), width=round(width / 2, 3) * 2, orientation=ori % 360,
               layer=layer(lay), port_type="electrical")


def _oport(c: gf.Component, name: str, xy, ori: float, width: float) -> None:
    c.add_port(name, center=(float(xy[0]), float(xy[1])), width=width, orientation=ori % 360, layer=layer("WG"))


def _wgw() -> float:
    return float(params("waveguide")["width_um"])


def _mw() -> float:
    return float(params("waveguide")["mmi_width_um"])


def _x(pts, f: int) -> list[Pt]:
    """Flow coordinates -> cell coordinates."""
    return [(round(f * float(u), 4), round(float(y), 4)) for u, y in pts]


def _ori(o: float, f: int) -> float:
    """Port orientation in flow coordinates -> cell coordinates."""
    return o % 360 if f > 0 else (180 - o) % 360


def _taper(u0: float, w0: float, u1: float, w1: float, y: float) -> list[Pt]:
    return [(u0, y - w0 / 2), (u1, y - w1 / 2), (u1, y + w1 / 2), (u0, y + w0 / 2)]


# ------------------------------------------------------------------ grating stack
@cache
def grating(k: int = 4) -> gf.Component:
    g = params("grating")
    W, L, T = float(g["wide_width_um"]), float(g["wide_length_um"]) / 2, float(g["taper_length_um"])
    w = _wgw()
    c = gf.Component(name=f"grating_{k}")
    add_region(c, region([box(-L, -W / 2, L, W / 2), _taper(-L, W, -L - T, w, 0.0), _taper(L, W, L + T, w, 0.0)]), "WG")
    off, per, gw, n = float(g["offsets_um"][k - 1]), float(g["period_um"]), float(g["groove_width_um"]), int(g["grooves"])
    grooves = [box(off + (m - (n - 1) / 2) * per - gw / 2, -W / 2, off + (m - (n - 1) / 2) * per + gw / 2, W / 2) for m in range(n)]
    add_region(c, region(grooves), "GRATING")
    _oport(c, "o1", (-L - T, 0.0), 180, w)
    _oport(c, "o2", (L + T, 0.0), 0, w)
    c.info["grating_centre_um"] = off
    return c


# ------------------------------------------------------------------ demultiplexer parts
def arm_lines(pol: str) -> dict[str, np.ndarray]:
    """Centre lines (flow coordinates) of the upper and lower arm, from the 1 x 2 side to the 2 x 2 side."""
    m = geo.mzi(pol)
    a, b, d = -m["arm_end_um"], -m["arm_start_um"], m["port_offset_um"]
    span = b - a
    fu = m["upper_flat_um"]
    ru = (span - fu) / 2
    hu, hl = m["upper_offset_um"], m["lower_offset_um"]
    up1, _ = route.sbend_points(np.array([a, d]), np.array([a + ru, hu]), 0.0)
    up2, _ = route.sbend_points(np.array([a + ru + fu, hu]), np.array([b, d]), 0.0)
    up = route.join(up1, np.array([[a + ru, hu], [a + ru + fu, hu]]), up2)
    mid = (a + b) / 2
    lo1, _ = route.sbend_points(np.array([a, -d]), np.array([mid, -hl]), 0.0)
    lo2, _ = route.sbend_points(np.array([mid, -hl]), np.array([b, -d]), 0.0)
    return {"up": up, "lo": route.join(lo1, lo2), "mid": np.array([mid, -hl])}


def arm_radius(pol: str, which: str) -> float:
    m = geo.mzi(pol)
    span = m["arm_end_um"] - m["arm_start_um"]
    if which == "up":
        return euler.sbend((span - m["upper_flat_um"]) / 2, m["upper_offset_um"] - m["port_offset_um"])[1]
    return euler.sbend(span / 2, m["lower_offset_um"] - m["port_offset_um"])[1]


def _cut(C: np.ndarray, u0: float, u1: float) -> np.ndarray:
    """Part of a centre line (monotonic in u) between u0 and u1, end points interpolated."""
    C = np.asarray(C, float)
    ys = lambda u: float(np.interp(u, C[:, 0], C[:, 1]))  # noqa: E731
    inner = C[(C[:, 0] > u0) & (C[:, 0] < u1)]
    return np.vstack([[u0, ys(u0)], inner, [u1, ys(u1)]])


def heater_ends(pol: str) -> tuple[np.ndarray, np.ndarray]:
    """Heater ends (cell coordinates): e1 on the 2 x 2 side, e2 on the 1 x 2 side."""
    m, A = geo.mzi(pol), arm_lines(pol)
    mid, h = float(A["mid"][0]), m["heater_length_um"] / 2
    H = _cut(A["lo"], mid - h, mid + h)
    f, t = geo.flow(pol), float(params("heater")["tab_um"])
    return np.array(_x([H[-1]], f)[0]) + [0.0, t], np.array(_x([H[0]], f)[0]) + [0.0, t]


@cache
def split(pol: str = "te") -> gf.Component:
    m, f, w, mw = geo.mzi(pol), geo.flow(pol), _wgw(), _mw()
    D, L, W, d = m["split_distance_um"], m["split_length_um"], m["width_um"], m["port_offset_um"]
    u0, u1, ua = -D - L / 2, -D + L / 2, -m["arm_end_um"]
    ui = u0 - m["in_taper_um"]
    polys = [box(u0, -W / 2, u1, W / 2), _taper(ui, w, u0, mw, 0.0), _taper(u1, mw, ua, w, d), _taper(u1, mw, ua, w, -d)]
    c = gf.Component(name=f"split_{pol}")
    add_region(c, region([_x(p, f) for p in polys]), "WG")
    _oport(c, "o1", _x([(ui, 0.0)], f)[0], _ori(180, f), w)
    _oport(c, "o2", _x([(ua, d)], f)[0], _ori(0, f), w)
    _oport(c, "o3", _x([(ua, -d)], f)[0], _ori(0, f), w)
    return c


@cache
def comb(pol: str = "te") -> gf.Component:
    m, f, w, mw = geo.mzi(pol), geo.flow(pol), _wgw(), _mw()
    L, W, d = m["comb_length_um"], m["width_um"], m["port_offset_um"]
    ua, uo = -m["arm_start_um"], L / 2 + m["out_taper_um"]
    polys = [box(-L / 2, -W / 2, L / 2, W / 2)]
    for y in (d, -d):
        polys += [_taper(ua, w, -L / 2, mw, y), _taper(L / 2, mw, uo, w, y)]
    c = gf.Component(name=f"comb_{pol}")
    add_region(c, region([_x(p, f) for p in polys]), "WG")
    _oport(c, "o1", _x([(ua, d)], f)[0], _ori(180, f), w)
    _oport(c, "o2", _x([(ua, -d)], f)[0], _ori(180, f), w)
    _oport(c, "o3", _x([(uo, d)], f)[0], _ori(0, f), w)
    _oport(c, "o4", _x([(uo, -d)], f)[0], _ori(0, f), w)
    return c


@cache
def arm_up(pol: str = "te") -> gf.Component:
    C = np.array(_x(arm_lines(pol)["up"], geo.flow(pol)))
    return route.route_cell(f"arm_up_{pol}", C, arm_radius(pol, "up"))


@cache
def phase_shifter(pol: str = "te") -> gf.Component:
    m, f, A = geo.mzi(pol), geo.flow(pol), arm_lines(pol)
    hp = params("heater")
    C = np.array(_x(A["lo"], f))
    c = gf.Component(name=f"phase_shifter_{pol}")
    w = _wgw()
    add_region(c, region([path_polygon(C, w)]), "WG")
    mid, h = float(A["mid"][0]), m["heater_length_um"] / 2
    H = np.array(_x(_cut(A["lo"], mid - h, mid + h), f))
    e1, e2 = heater_ends(pol)
    hw = float(hp["width_um"]) / 2
    vw = float(hp["via_um"]) / 2
    # contact tabs north to the vias, past each via by 1 um so that the via lies fully on the heater [assumed: 1 um enclosure]
    tabs = [box(p[0] - hw, q[1], p[0] + hw, p[1] + vw + VIA_ENCLOSURE_UM) for p, q in ((e1, H[-1]), (e2, H[0]))]
    add_region(c, region([path_polygon(H, 2 * hw), *tabs]), "HEATER")
    lw = float(hp["land_um"]) / 2
    add_region(c, region([box(p[0] - lw, p[1] - lw, p[0] + lw, p[1] + lw) for p in (e1, e2)]), "M2")
    add_region(c, region([box(p[0] - vw, p[1] - vw, p[0] + vw, p[1] + vw) for p in (e1, e2)]), "VIA1")
    h0 = math.degrees(math.atan2(*(C[1] - C[0])[::-1]))
    h1 = math.degrees(math.atan2(*(C[-1] - C[-2])[::-1]))
    _oport(c, "o1", C[0], round((h0 + 180) % 360, 6), w)
    _oport(c, "o2", C[-1], round(h1 % 360, 6), w)
    _eport(c, "e1", e1, 90, 2 * lw, "M2")
    _eport(c, "e2", e2, 90, 2 * lw, "M2")
    c.info["min_bend_radius"] = round(arm_radius(pol, "lo"), 3)
    c.info["length_um"] = round(route.length(C), 3)
    return c


@cache
def mzi(pol: str = "te") -> gf.Component:
    """Demultiplexer of one row; children named split, arm_up, ps, comb (netlist ids `<row>_<child>`)."""
    c = gf.Component(name=f"mzi_{pol}")
    r = {"split": c.add_ref(split(pol), name="split"), "arm_up": c.add_ref(arm_up(pol), name="arm_up"),
         "ps": c.add_ref(phase_shifter(pol), name="ps"), "comb": c.add_ref(comb(pol), name="comb")}
    c.add_port("o1", port=r["split"].ports["o1"])
    c.add_port("o3", port=r["comb"].ports["o3"])
    c.add_port("o4", port=r["comb"].ports["o4"])
    c.add_port("e1", port=r["ps"].ports["e1"])
    c.add_port("e2", port=r["ps"].ports["e2"])
    return c


# ------------------------------------------------------------------ photodiode, pads
@cache
def photodiode() -> gf.Component:
    p, w = params("photodiode"), _wgw()
    bx, by = (float(v) / 2 for v in p["body_um"])
    gx, gy = (float(v) / 2 for v in p["ge_um"])
    T, tw = float(p["taper_length_um"]), float(p["taper_width_um"])
    c = gf.Component(name="photodiode")
    add_region(c, region([box(-bx, -by, bx, by), _taper(-bx, tw, -bx - T, w, 0.0), _taper(bx, tw, bx + T, w, 0.0)]), "WG")
    add_region(c, region([box(-gx, -gy, gx, gy)]), "GE")
    cw, reach = float(p["contact_width_um"]) / 2, float(p["contact_reach_um"])
    vx, vy = (float(v) / 2 for v in p["via_um"])
    le = float(p["line_end_um"])
    # north contact on the silicon beside the germanium (bias), south contact on the germanium (signal) [assumed]
    add_region(c, region([box(-cw, gy + 1.0, cw, reach), box(-cw, -reach, cw, -gy + 3.0)]), "M1")
    vc = (le + reach) / 2
    add_region(c, region([box(-vx, vc - vy, vx, vc + vy), box(-vx, -vc - vy, vx, -vc + vy)]), "VIA1")
    _oport(c, "o1", (-bx - T, 0.0), 180, w)
    _oport(c, "o2", (bx + T, 0.0), 0, w)
    _eport(c, "e1", (0.0, reach), 90, 2 * cw, "M1")
    _eport(c, "e2", (0.0, -reach), 270, 2 * cw, "M1")
    return c


@cache
def pad(kind: str = "gsg") -> gf.Component:
    wx, wy = (float(v) / 2 for v in params("pad")[f"{kind}_size_um"])
    c = gf.Component(name=f"pad_{kind}")
    add_region(c, region([box(-wx, -wy, wx, wy)]), "M2")
    o = float(params("pad")["open_inset_um"])
    add_region(c, region([box(-wx + o, -wy + o, wx - o, wy - o)]), "PADOPEN")
    _eport(c, "e1", (0.0, 0.0), 90, 2 * wx, "M2")
    return c


def boxes(name: str, shapes: dict[str, list[Sequence[Pt]]], ports: Sequence[tuple[str, Sequence[float], float, float, str]]) -> gf.Component:
    """Cell `name` from polygons per layer in chip coordinates (um); ports (name, centre, orientation, width, layer)."""
    c = gf.Component(name=name)
    for lay, polys in shapes.items():
        add_region(c, region(polys), lay)
    for pn, xy, ori, w, lay in ports:
        _eport(c, pn, xy, ori, w, lay)
    return c
