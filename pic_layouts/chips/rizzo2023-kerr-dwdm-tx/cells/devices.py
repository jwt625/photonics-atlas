"""Device cells of the Rizzo 2023 32-channel transmitter. Dimensions: config/cells.yaml (tags there); ports per
gdsfactory numbering (o1 west-bottom, o2 west-top, o3 east-top, o4 east-bottom).

  edge_coupler     Si3N4 inverse taper from the facet (x = 0) and an escalator to the Si strip; one port o1 (Si side,
                   facing east); the facet is not a port (light leaves the die there)
  termination      linear taper of an unused waveguide port to a tip; o1 at the origin facing west
  split4           four-port 3 dB splitter: one multimode body, two tapered guides with a slit between them at each end
  split3           three-port 3 dB splitter: body, two tapered arms west (o1 lower, o2 upper), input taper east (o3)
  ring_coupler     two parallel straight lines: MZI arm above (o2 -> o3), ring side below (o1, o4)
  tap_coupler      the same for the 10 % tap: MZI arm above, tap line below
  crossing         waveguide crossing of four equal arms with the measured width profile; o1 W, o2 N, o3 E, o4 S
  phase_shifter    thermo-optic phase shifter as on its close-up: wide section with linear tapers around the guide, a
                   continuous upper bar with five full fingers (e2), six lower bar segments, five with short fingers that
                   pass under the upper bar on M2 (e1); leads toward -y; origin = comb centre on the guide
  modulator        microdisk modulator as on its close-up: disk, bus below running around it (cell mod_bus), two d.c. leads from the
                   west (e1 upper, e2 lower) to the heater, two RF fingers from above (e3 left: ring contact, e4 right:
                   centre contact); origin = disk centre
  rf_pad           RF probe pad with its triangular lead, drawn in the modulator frame (origin = disk centre)
  dc_pad           d.c. wirebond pad (M3 square + opening); e1 on the named side
"""

from __future__ import annotations

from functools import cache

import gdsfactory as gf
import numpy as np

from .common import add_region, box, circle, layer, params, region
from .route import join, route_cell, sbend_points, wg


def _w() -> float:
    return float(wg()["width_um"])


def _opt(c: gf.Component, name: str, xy, ori: float, width: float | None = None) -> None:
    c.add_port(
        name, center=(float(xy[0]), float(xy[1])), width=float(width or _w()), orientation=ori, layer=layer("WG")
    )


def _el(c: gf.Component, name: str, xy, ori: float, width: float) -> None:
    c.add_port(
        name,
        center=(float(xy[0]), float(xy[1])),
        width=2 * round(float(width) / 0.002) * 0.001,
        orientation=ori,
        layer=layer("M3"),
        port_type="electrical",
    )


def _dots(c: gf.Component, pts, size: float, layer_name: str) -> None:
    h = size / 2
    add_region(c, region([box(float(x) - h, float(y) - h, float(x) + h, float(y) + h) for x, y in pts]), layer_name)


class Px:
    """Close-up px -> cell um (y up) about an anchor px."""

    def __init__(self, origin, scale: float) -> None:
        self.ox, self.oy, self.s = float(origin[0]), float(origin[1]), float(scale)

    def x(self, v: float) -> float:
        return (float(v) - self.ox) * self.s

    def y(self, v: float) -> float:
        return -(float(v) - self.oy) * self.s

    def p(self, q) -> np.ndarray:
        return np.array([self.x(q[0]), self.y(q[1])])

    def b(self, b) -> list[tuple[float, float]]:
        x0, y0, x1, y1 = (float(v) for v in b)
        return box(self.x(x0), self.y(y1), self.x(x1), self.y(y0))


def scale(name: str) -> float:
    return float(params("scales")[name])


@gf.cell
def edge_coupler(length: float) -> gf.Component:
    p = params("edge_coupler")
    w = _w()
    tip, sw, lt = float(p["sin_tip_um"]), float(p["sin_width_um"]), float(p["sin_taper_um"])
    esc, stip = float(p["escalator_um"]), float(p["si_tip_um"])
    c = gf.Component()
    sin = [
        [(0, -tip / 2), (lt, -sw / 2), (lt, sw / 2), (0, tip / 2)],
        box(lt, -sw / 2, length - esc, sw / 2),
        [(length - esc, -sw / 2), (length, -tip / 2), (length, tip / 2), (length - esc, sw / 2)],
    ]
    add_region(c, region(sin), "SIN")
    add_region(
        c, region([[(length - esc, -stip / 2), (length, -w / 2), (length, w / 2), (length - esc, stip / 2)]]), "WG"
    )
    _opt(c, "o1", (length, 0.0), 0)
    return c


@gf.cell
def termination() -> gf.Component:
    p = params("termination")
    w, lt, tip = _w(), float(p["taper_um"]), float(p["tip_um"])
    c = gf.Component()
    add_region(c, region([[(0, -w / 2), (lt, -tip / 2), (lt, tip / 2), (0, w / 2)]]), "WG")
    _opt(c, "o1", (0.0, 0.0), 180)
    return c


def split4_half() -> float:
    """Distance from the body centre to the ports along x."""
    p = params("split4")
    return float(p["length_um"]) / 2 + float(p["taper_um"])


@gf.cell
def split4() -> gf.Component:
    p = params("split4")
    w, L, W = _w(), float(p["length_um"]), float(p["width_um"])
    t, sl, dy = float(p["taper_um"]), float(p["slit_um"]), float(p["port_dy_um"])
    X = split4_half()
    polys = [box(-L / 2, -W / 2, L / 2, W / 2)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            polys.append(
                [
                    (sx * L / 2, sy * sl / 2),
                    (sx * L / 2, sy * W / 2),
                    (sx * X, sy * dy + w / 2 * sy),
                    (sx * X, sy * dy - w / 2 * sy),
                ]
            )
    if X <= L / 2 + t - 1e-9:
        raise ValueError("split4: taper length")
    c = gf.Component()
    add_region(c, region(polys), "WG")
    for n, sx, sy, o in (("o1", -1, -1, 180), ("o2", -1, 1, 180), ("o3", 1, 1, 0), ("o4", 1, -1, 0)):
        _opt(c, n, (sx * X, sy * dy), o)
    return c


def split3_arm_x() -> float:
    p = params("split3")
    return float(p["length_um"]) / 2 + float(p["taper_arm_um"])


def split3_in_x() -> float:
    p = params("split3")
    return float(p["length_um"]) / 2 + float(p["taper_in_um"])


@gf.cell
def split3() -> gf.Component:
    p = params("split3")
    w, L, W = _w(), float(p["length_um"]), float(p["width_um"])
    tw, dy = float(p["taper_w_um"]), float(p["port_dy_um"])
    xa, xi = split3_arm_x(), split3_in_x()
    polys = [box(-L / 2, -W / 2, L / 2, W / 2)]
    for sy in (-1, 1):
        y = sy * dy
        polys.append([(-L / 2, y - tw / 2), (-L / 2, y + tw / 2), (-xa, y + w / 2), (-xa, y - w / 2)])
    polys.append([(L / 2, -tw / 2), (xi, -w / 2), (xi, w / 2), (L / 2, tw / 2)])
    c = gf.Component()
    add_region(c, region(polys), "WG")
    _opt(c, "o1", (-xa, -dy), 180)
    _opt(c, "o2", (-xa, dy), 180)
    _opt(c, "o3", (xi, 0.0), 0)
    return c


def _pair(c: gf.Component, L: float, pitch: float) -> gf.Component:
    w = _w()
    add_region(c, region([box(-L / 2, -w / 2, L / 2, w / 2)]), "WG")
    add_region(c, region([box(-L / 2, -pitch - w / 2, L / 2, -pitch + w / 2)]), "WG")
    _opt(c, "o1", (-L / 2, -pitch), 180)
    _opt(c, "o2", (-L / 2, 0.0), 180)
    _opt(c, "o3", (L / 2, 0.0), 0)
    _opt(c, "o4", (L / 2, -pitch), 0)
    return c


@gf.cell
def ring_coupler() -> gf.Component:
    p = params("ring_coupler")
    return _pair(gf.Component(), float(p["length_um"]), float(p["pitch_um"]))


@gf.cell
def tap_coupler() -> gf.Component:
    p = params("tap_coupler")
    return _pair(gf.Component(), float(p["length_um"]), float(p["pitch_um"]))


@gf.cell
def crossing() -> gf.Component:
    p = params("crossing")
    H, w = float(p["half_um"]), _w()
    xs = np.array([q[0] for q in p["profile_um"]] + [H], float)
    ws = np.array([q[1] for q in p["profile_um"]] + [w], float)
    up = [(x, v / 2) for x, v in zip(xs, ws, strict=True)]
    arm = [(-x, y) for x, y in up[::-1][:-1]] + up + [(x, -y) for x, y in up[::-1]] + [(-x, -y) for x, y in up[1:]]
    c = gf.Component()
    add_region(c, region([arm, [(y, x) for x, y in arm]]), "WG")
    for n, q, o in (("o1", (-H, 0), 180), ("o2", (0, H), 90), ("o3", (H, 0), 0), ("o4", (0, -H), 270)):
        _opt(c, n, q, o)
    return c


def phase_shifter_half() -> float:
    p, s = params("phase_shifter"), scale("phaseshifter")
    return (float(p["body_px"][1]) - float(p["body_px"][0])) / 2 * s + float(p["taper_um"])


@gf.cell
def phase_shifter() -> gf.Component:
    p = params("phase_shifter")
    q = Px(p["origin_px"], scale("phaseshifter"))
    w, sw, t = _w(), float(p["slab_w_um"]), float(p["taper_um"])
    x0, x1 = q.x(p["body_px"][0]), q.x(p["body_px"][1])
    c = gf.Component()
    X = phase_shifter_half()
    add_region(c, region([box(-X, -w / 2, X, w / 2)]), "WG")
    add_region(
        c,
        region(
            [
                box(x0, -sw / 2, x1, sw / 2),
                [(x0 - t, -w / 2), (x0, -sw / 2), (x0, sw / 2), (x0 - t, w / 2)],
                [(x1, -sw / 2), (x1 + t, -w / 2), (x1 + t, w / 2), (x1, sw / 2)],
            ]
        ),
        "SLAB",
    )
    hh = float(p["heater_h_um"]) / 2
    add_region(c, region([box(x0 + 0.5, -hh, x1 - 0.5, hh)]), "HEATER")
    fw, (fy0, fy1) = float(p["finger_w_px"]) / 2, p["finger_y_px"]
    by0, by1 = p["bar_bot_y_px"]
    cy0, cy1 = p["cap_y_px"]
    m3 = [q.b(p["bar_top_px"])]
    for xa, xb in p["bar_bot_px"]:
        m3.append(q.b((xa, by0, xb, by1)))
    m2, v1, v2 = [], [], []
    v = float(p["via_um"])
    for xc in p["full_x_px"]:
        xc = float(xc)
        m3.append(q.b((xc - fw, fy0, xc + fw, fy1)))
        m3.append(q.b((xc + float(p["cap_full_px"][0]), cy0, xc + float(p["cap_full_px"][1]), cy1)))
        # lower-metal patch and vias to the wide section, under the finger's crossing with the upper bar
        m2.append(q.b((xc - fw + 0.5, 54.0, xc + fw - 0.5, 60.0)))
        v1.append((q.x(xc - 1.5), q.y(57.0)))
        v2.append((q.x(xc + 1.5), q.y(57.0)))
    lo0, lo1 = p["short_low_px"]
    lk = float(p["link_w_px"]) / 2
    for xc in p["short_x_px"]:
        xc = float(xc)
        m3.append(q.b((xc - fw, float(lo0) - 1.5, xc + fw, lo1)))
        m3.append(q.b((xc + float(p["cap_short_px"][0]), cy0, xc + float(p["cap_short_px"][1]), cy1)))
        m2.append(q.b((xc - lk, cy0 + 1, xc + lk, by1 - 0.5)))
        v2 += [(q.x(xc), q.y(43.5)), (q.x(xc + 1.2), q.y(67.0))]
        v1 += [(q.x(xc), q.y(54.0)), (q.x(xc - 1.2), q.y(68.5))]
    ty0, ty1 = p["tie_y_px"]
    xs = [float(x) for x in p["short_x_px"]]
    xr = float(p["bar_bot_px"][-1][1]) - 1.0
    m2.append(q.b((xs[0], ty0, xr, ty1)))
    v2.append((q.x(xr - 1.5), q.y((ty0 + ty1) / 2)))
    lw, ye = float(p["lead_w_um"]), float(p["lead_end_um"])
    for n, xc, xl in zip(("e1", "e2"), (xs[2], float(p["full_x_px"][2])), phase_shifter_lead_x(), strict=True):
        m3.append(q.b((xc - fw, fy1 - 1.0, xc + fw, p["lead_finger_y_px"])))
        m3.append(box(xl - lw / 2, ye, xl + lw / 2, q.y(p["lead_y_px"])))
        _el(c, n, (xl, ye), 270, lw)
    add_region(c, region(m3), "M3")
    add_region(c, region(m2), "M2")
    _dots(c, v1, v, "VIA1")
    _dots(c, v2, v, "VIA2")
    _opt(c, "o1", (-X, 0.0), 180)
    _opt(c, "o2", (X, 0.0), 0)
    return c


def phase_shifter_lead_x() -> tuple[float, float]:
    """x of the leads e1 and e2 (they sit beside the axis of their fingers)."""
    p, s = params("phase_shifter"), scale("phaseshifter")
    ox = float(p["origin_px"][0]) - float(p["lead_dx_px"])
    return (float(p["short_x_px"][2]) - ox) * s, (float(p["full_x_px"][2]) - ox) * s


def _ring_sector(r0: float, r1: float, n: int = 180):
    return region([circle(0.0, 0.0, r1, n)]) - region([circle(0.0, 0.0, r0, n)])


def mod_px() -> Px:
    return Px(params("modulator")["origin_px"], scale("modulator"))


def mod_lead_ports() -> dict[str, tuple[float, float, float]]:
    """(x, y, width) of the d.c. lead ports e1 / e2 (west edge) in the modulator frame."""
    p, q = params("modulator"), mod_px()
    out = {}
    for n, k in (("e1", "lead1_px"), ("e2", "lead2_px")):
        x0, y0, _, y1 = (float(v) for v in p[k][0])
        out[n] = (q.x(x0), (q.y(y0) + q.y(y1)) / 2, (y1 - y0) * q.s)
    return out


@cache
def mod_bus() -> gf.Component:
    """Bus of a modulator: two Euler S-bends that meet below the disk (no curvature step)."""
    p, q = params("modulator"), mod_px()
    H, half = float(p["bus_half_um"]), float(p["bulge_half_um"])
    y0, y1 = q.y(p["bus_y_px"]), q.y(p["bus_y_disk_px"])
    a, r = sbend_points(np.array([-half, y0]), np.array([0.0, y1]), 0.0)
    b, _ = sbend_points(np.array([0.0, y1]), np.array([half, y0]), 0.0)
    return route_cell("mod_bus", join([[-H, y0], [-half, y0]], a, b, [[half, y0], [H, y0]]), r)


@gf.cell
def modulator(leads: bool = True) -> gf.Component:
    p = params("modulator")
    q = mod_px()
    c = gf.Component()
    bus = c.add_ref(mod_bus(), name="bus")
    dx, dy = q.p(p["disk_c_px"])
    add_region(c, region([circle(dx, dy, float(p["disk_r_um"]), 256)]), "WG")
    # RF fingers, leads (M3)
    m3 = [q.b(b) for b in [*p["rf1_px"], *p["rf2_px"]]]
    l1, l2 = list(p["lead1_px"]), list(p["lead2_px"])
    if not leads:  # the modulator without d.c. traces shows only a short stub
        l1, l2 = l1[2:], l2[2:]
    m3 += [q.b(b) for b in l1 + l2]
    add_region(c, region(m3), "M3")
    # lower metal
    g0, g1 = p["ringc_gap_px"]
    r0, r1 = (float(v) * q.s for v in p["ringc_r_px"])
    cut = region([box(-9, q.y(g1), 9, q.y(g0))])
    m2 = _ring_sector(r0, r1) - cut
    m2 += region([q.b(b) for b in [*p["line1_px"], *p["line2_px"], p["bar_px"], p["riser_px"], p["centre_px"]]])
    m2.merge()
    add_region(c, m2, "M2")
    # heater: half ring between the two heater-line ends
    hr, hw = float(p["heater_r_um"]), float(p["heater_w_um"])
    yl = (q.y(p["line2_px"][0][1]) + q.y(p["line2_px"][0][3])) / 2
    ht = _ring_sector(hr - hw / 2, hr + hw / 2) & region([box(-9, yl, 9, 9)])
    xe = q.x(p["line2_px"][0][2])
    ht += region([box(xe - 0.4, yl - hw / 2, -hr + hw / 2, yl + hw / 2), box(hr - hw / 2, yl - hw / 2, hr + hw / 2, yl)])
    ht.merge()
    add_region(c, ht, "HEATER")
    v = float(p["via_um"])
    cv = q.p(p["centre_via_px"])
    ra = (r0 + r1) / 2 + 0.25
    ring_v = [(ra * np.cos(np.radians(a)), ra * np.sin(np.radians(a))) for a in (45, 70, 110, 135, 220, 240, 300, 320)]
    _dots(c, [(xe - 0.2, yl), (hr, yl), (cv[0], cv[1] + 0.25), *ring_v], v, "VIA1")
    f1x = (q.x(p["rf1_px"][0][0]) + q.x(p["rf1_px"][0][2])) / 2
    vias2 = [(f1x, q.y(175.0)), (cv[0], cv[1]), (q.x(112.0), q.y(101.0)), (q.x(122.0), q.y(148.0))]
    _dots(c, vias2, v, "VIA2")
    for n in ("o1", "o2"):
        c.add_port(n, port=bus.ports[n])
    if leads:
        for n, (x, y, lw) in mod_lead_ports().items():
            _el(c, n, (x, y), 180, lw)
    for n, k in (("e3", "tip_left_px"), ("e4", "tip_right_px")):
        x, y, tw = _tip(k)
        _el(c, n, (x, y), 90, tw)
    return c


def _tip(key: str) -> tuple[float, float, float]:
    """Centre and width of the joint between an RF finger and its triangular lead (modulator frame)."""
    (xa, ya), (xb, _) = params("rf_pad")[key]
    q = mod_px()
    return (q.x(xa) + q.x(xb)) / 2, q.y(ya), (float(xb) - float(xa)) * q.s


def _pad_shapes(c: gf.Component, cx: float, cy: float, s: float, inset: float, kind: str) -> None:
    add_region(c, region([box(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2)]), "M3")
    k = s / 2 - inset
    add_region(c, region([box(cx - k, cy - k, cx + k, cy + k)]), "PADOPEN")
    # dark dot array of the pad opening (rotated square lattice, phase locked to the pad centre), dots fully inside
    q = params("pad_dots")
    a, b = np.array(q["a_um"], float), np.array(q["b_um"], float)
    o = np.array(q[f"anchor_{kind}_um"], float)
    h = float(q["size_um"]) / 2
    n = int(s / min(np.hypot(*a), np.hypot(*b))) + 2
    pts = [o + i * a + j * b for i in range(-n, n + 1) for j in range(-n, n + 1)]
    dots = [box(cx + x - h, cy + y - h, cx + x + h, cy + y + h) for x, y in pts if abs(x) + h <= k and abs(y) + h <= k]
    add_region(c, region(dots), "PADDOT")


@gf.cell
def rf_pad(side: str) -> gf.Component:
    p = params("rf_pad")
    s, inset = float(p["size_um"]), float(p["open_inset_um"])
    sx = {"left": -1.0, "right": 1.0}[side]
    cx, cy = sx * float(p["dx_um"]), float(p["dy_um"])
    c = gf.Component()
    _pad_shapes(c, cx, cy, s, inset, "rf")
    x, y, tw = _tip(f"tip_{side}_px")
    yb = cy - s / 2
    add_region(
        c,
        region(
            [
                [(cx - s / 2, yb + 0.5), (x - tw / 2, y), (x + tw / 2, y), (cx + s / 2, yb + 0.5)],
                box(x - tw / 2, y - 0.2, x + tw / 2, y + 0.1),
            ]
        ),
        "M3",
    )
    _el(c, "e1", (x, y), 270, tw)
    return c


@gf.cell
def dc_pad(side: str = "bottom") -> gf.Component:
    p = params("dc_pad")
    s, inset = float(p["size_um"]), float(p["open_inset_um"])
    c = gf.Component()
    _pad_shapes(c, 0.0, 0.0, s, inset, "dc")
    if side == "none":  # a pad without any metal leaving it
        return c
    xy, ori = {
        "bottom": ((0.0, -s / 2), 270),
        "top": ((0.0, s / 2), 90),
        "right": ((s / 2, 0.0), 0),
        "left": ((-s / 2, 0.0), 180),
    }[side]
    _el(c, "e1", xy, ori, float(params("trace")["width_um"]))
    return c
