"""Device cells, all drawn in um from config/cells.yaml.

Couplers, tapers, crossing and heaters take `angle` (degrees CCW): they are drawn natively along that direction (the chip
runs its grating arms at 45 deg), so instances only need 90 deg steps and mirrors. "Left" = left of the direction of
travel `angle`.

  grating()            2-D grating, square with sides normal to the four arms; o1 NW, o2 NE, o3 SE, o4 SW
  arm_taper(angle)     o1 wide end at the origin, o2 narrow end
  crossing45()         plain crossing on the diagonals; o1 SW, o2 NW, o3 NE, o4 SE (o1-o3 and o2-o4 are straight through)
  mmi1x2(angle)        o1 single port at the origin, o2 left and o3 right port at the far end
  mmi2x2()             travel east from the west face at the origin: o1 / o2 north / south in, o3 / o4 north / south out
  mmi2x4()             travel west from the taper tips at the origin: o1-o4 in, o5-o8 out, each north to south
  cleanup(angle)       directional coupler: o1 -> o2 through, o3 end of the dropped stub on the left
  heater(length, angle) strip centred on the origin; contact tabs on the left, e1 at the start, e2 at the end
  photodiode(kind)     light enters from the east at o1; e1 bias, e2 signal. "strip": bias from the west on the germanium,
                       signal strip over both contacts on the silicon beside it; "edge": signal from the north on the
                       germanium, bias from the east on the silicon south of it. One diode of each kind in series has the
                       same polarity along the path bias - signal - bias
  pad(kind)            "m2" or "m2m1" (with the lower metal frame); e1 at the centre
  boxes(...)           lead, plate and bar cells from boxes and paths in chip coordinates
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, layer, params, path_polygon, region

Pt = tuple[float, float]


def _rot(pts: Sequence[Pt], angle: float) -> list[Pt]:
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    return [(x * c - y * s, x * s + y * c) for x, y in pts]


def _rect(x0: float, y0: float, x1: float, y1: float) -> list[Pt]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _oport(c: gf.Component, name: str, xy: Pt, ori: float, angle: float, width: float) -> None:
    c.add_port(name, center=_rot([xy], angle)[0], width=width, orientation=(ori + angle) % 360, layer=layer("WG"))


def _eport(c: gf.Component, name: str, xy: Pt, ori: float, width: float, lay: str) -> None:
    c.add_port(name, center=xy, width=round(width / 2, 3) * 2, orientation=ori % 360, layer=layer(lay),
               port_type="electrical")


def _wgw() -> float:
    return float(params("xsection")["wg_width"])


@gf.cell
def grating() -> gf.Component:
    p = params("grating")
    c = gf.Component()
    h = p["size"] / 2
    add_region(c, region([_rot(_rect(-h, -h, h, h), 45)]), "WG")
    n = int(math.floor((p["span"] / 2 - p["hole_radius"]) / p["period"]))
    k = int(p["hole_sides"])
    holes = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = _rot([(i * p["period"], j * p["period"])], 45)[0]
            holes.append([(x + p["hole_radius"] * math.cos(2 * math.pi * (m + 0.5) / k),
                           y + p["hole_radius"] * math.sin(2 * math.pi * (m + 0.5) / k)) for m in range(k)])
    add_region(c, region(holes), "HOLE_ETCH")
    for name, a in (("o1", 135), ("o2", 45), ("o3", 315), ("o4", 225)):
        _oport(c, name, (h, 0), 0, a, p["size"])
    return c


@gf.cell
def arm_taper(angle: float = 45.0) -> gf.Component:
    p, w = params("arm_taper"), _wgw()
    c = gf.Component()
    L, W = p["length"], p["width"]
    add_region(c, region([_rot([(0, -W / 2), (L, -w / 2), (L, w / 2), (0, W / 2)], angle)]), "WG")
    _oport(c, "o1", (0, 0), 180, angle, W)
    _oport(c, "o2", (L, 0), 0, angle, w)
    return c


@gf.cell
def crossing45() -> gf.Component:
    h, w = params("crossing")["length"] / 2, _wgw()
    c = gf.Component()
    add_region(c, region([_rot(_rect(-h, -w / 2, h, w / 2), 45), _rot(_rect(-h, -w / 2, h, w / 2), 135)]), "WG")
    for name, a in (("o1", 225), ("o2", 135), ("o3", 45), ("o4", 315)):
        _oport(c, name, (h, 0), 0, a, w)
    return c


@gf.cell
def mmi1x2(angle: float = 0.0) -> gf.Component:
    p, w = params("combiner"), _wgw()
    c = gf.Component()
    L, W, d = p["length"], p["width"], p["port_offset"]
    add_region(c, region([_rot(_rect(0, -W / 2, L, W / 2), angle)]), "WG")
    _oport(c, "o1", (0, 0), 180, angle, w)
    _oport(c, "o2", (L, d), 0, angle, w)
    _oport(c, "o3", (L, -d), 0, angle, w)
    return c


@gf.cell
def mmi2x2() -> gf.Component:
    p, w = params("mmi2x2"), _wgw()
    c = gf.Component()
    L, W, d = p["length"], p["width"], p["port_offset"]
    add_region(c, region([_rect(0, -W / 2, L, W / 2)]), "WG")
    _oport(c, "o1", (0, d), 180, 0, w)
    _oport(c, "o2", (0, -d), 180, 0, w)
    _oport(c, "o3", (L, d), 0, 0, w)
    _oport(c, "o4", (L, -d), 0, 0, w)
    return c


@gf.cell
def mmi2x4() -> gf.Component:
    p, w = params("mmi2x4"), _wgw()
    c = gf.Component()
    L, W, T, tw = p["length"], p["width"], p["taper_length"], p["taper_width"]
    polys = [_rect(-T - L, -W / 2, -T, W / 2)]
    for k, m in enumerate((3, 1, -1, -3)):
        y = m * W / 8
        polys.append([(0, y - w / 2), (0, y + w / 2), (-T, y + tw / 2), (-T, y - tw / 2)])
        polys.append([(-T - L, y - tw / 2), (-T - L, y + tw / 2), (-2 * T - L, y + w / 2), (-2 * T - L, y - w / 2)])
        _oport(c, f"o{k + 1}", (0, y), 0, 0, w)
        _oport(c, f"o{k + 5}", (-2 * T - L, y), 180, 0, w)
    add_region(c, region(polys), "WG")
    return c


@gf.cell
def cleanup(angle: float = 45.0) -> gf.Component:
    p, w = params("cleanup"), _wgw()
    c = gf.Component()
    d, R = p["gap"] + w, p["bend_radius"]
    b = euler.points(R, 90, params("xsection")["euler_p"], 2.0)
    b = b + np.array([p["stub_at"] - b[-1][0], d])
    line = [(p["lead_in"], d), *map(tuple, b), (p["stub_at"], p["stub"])]
    add_region(c, region([_rot(_rect(0, -w / 2, p["length"], w / 2), angle), _rot(path_polygon(line, w), angle)]), "WG")
    _oport(c, "o1", (0, 0), 180, angle, w)
    _oport(c, "o2", (p["length"], 0), 0, angle, w)
    _oport(c, "o3", (p["stub_at"], p["stub"]), 90, angle, w)
    c.info["min_bend_radius"] = float(R)
    return c


@gf.cell
def heater(length: float = 250.0, angle: float = 0.0) -> gf.Component:
    p = params("heater")
    c = gf.Component()
    w, t, d, v = p["width"], p["tab"] / 2, p["tab_offset"], p["tab"] / 2 - p["via_inset"]
    h = length / 2
    strip = [_rect(-h - t, -w / 2, h + t, w / 2)]
    tabs = [_rect(x - t, 0, x + t, d + t) for x in (-h, h)]
    lands = [_rect(x - t, d - t, x + t, d + t) for x in (-h, h)]
    vias = [_rect(x - v, d - v, x + v, d + v) for x in (-h, h)]
    add_region(c, region([_rot(q, angle) for q in strip + tabs]), "HEATER")
    add_region(c, region([_rot(q, angle) for q in lands]), "M2")
    add_region(c, region([_rot(q, angle) for q in vias]), "VIA1")
    for name, x in (("e1", -h), ("e2", h)):
        _eport(c, name, _rot([(x, d)], angle)[0], 90 + angle, p["tab"], "M2")
    return c


@gf.cell
def photodiode(kind: str = "strip") -> gf.Component:
    if kind not in ("strip", "edge"):
        raise ValueError(kind)
    p, w = params("photodiode"), _wgw()
    c = gf.Component()
    bx, by = (v / 2 for v in p["body"])
    gx, gy = (v / 2 for v in p["ge"])
    T, tw = p["taper_length"], p["taper_width"]
    add_region(c, region([_rect(-bx, -by, bx, by),
                          [(bx, -tw / 2), (bx + T, -w / 2), (bx + T, w / 2), (bx, tw / 2)]]), "WG")
    add_region(c, region([_rect(-gx, -gy, gx, gy)]), "GE")
    fw, so, sw, sl = p["finger_width"] / 2, p["side_offset"], p["side_width"] / 2, p["side_length"] / 2
    xe, ew = -p["finger_far"], p["end_width"]  # dark block end on the picture
    if kind == "strip":
        m1 = [_rect(xe, -by, xe + ew, by), _rect(-p["finger_far"], -fw, gx - 2, fw)]
        via = []
        for s in (1, -1):
            m1.append(_rect(-sl, s * so - sw, sl, s * so + sw))
            via.append(_rect(-sl + 1, s * so - sw + 0.5, sl - 1, s * so + sw - 0.5))
        e1, e2, bias_o, sig_o = (-p["finger_far"], 0), (0, so), 180, 90
    else:
        f, tr, hw = p["finger_far_via"], p["tab_reach"], p["tab_width"] / 2
        b0, b1 = p["edge_bar"]
        m1 = [_rect(xe, -by, xe + ew, by), _rect(xe, -fw, gx - 2, fw), _rect(-hw, 0, hw, tr),  # signal on the germanium
              _rect(-sl, -so - sw, b1, -so + sw), _rect(b0, -so - sw, b1, fw), _rect(b0, -fw, f, fw)]  # bias
        via = [_rect(f - 6, -2, f - 2, 2), _rect(-hw + 1, tr - 3, hw - 1, tr - 1)]
        e1, e2, bias_o, sig_o = (f, 0), (0, tr), 0, 90
    add_region(c, region(m1), "M1")
    add_region(c, region(via), "VIA1")
    _oport(c, "o1", (bx + T, 0), 0, 0, w)
    _eport(c, "e1", e1, bias_o, p["finger_width"], "M1")
    _eport(c, "e2", e2, sig_o, 2 * (hw if kind == "edge" else sl), "M1")
    return c


@gf.cell
def pad(kind: str = "m2") -> gf.Component:
    p = params("pad")
    c = gf.Component()
    x, y = p["width"] / 2, p["height"] / 2
    add_region(c, region([_rect(-x, -y, x, y)]), "M2")
    o = p["open_inset"]
    add_region(c, region([_rect(-x + o, -y + o, x - o, y - o)]), "PADOPEN")
    if kind == "m2m1":
        g, v = p["m1_grow"], p["via_inset"]
        add_region(c, region([_rect(-x - g, -y - g, x + g, y + g)]), "M1")
        add_region(c, region([_rect(-x + v, -y + v, x - v, y - v)]), "VIA1")
    _eport(c, "e1", (0, 0), 270, p["width"], "M2")
    return c


def boxes(name: str, shapes: dict[str, list[list[Pt]]], ports: Sequence[tuple[str, Pt, float, float, str]]
          ) -> gf.Component:
    """Cell `name` (unique) from polygons per layer in chip coordinates (um); ports (name, centre, orientation, width,
    layer)."""
    c = gf.Component(name=name)
    for lay, polys in shapes.items():
        add_region(c, region(polys), lay)
    for pn, xy, ori, w, lay in ports:
        _eport(c, pn, xy, ori, w, lay)
    return c


def line(pts: Sequence[Pt], width: float) -> list[Pt]:
    return path_polygon(pts, width)

