"""Unit cells of the microring I/Q transmitter. All sizes come from config/cells.yaml (um, or px of the close-up a
section names, converted by `Px`). Optical ports o1, o2, ... (WG), electrical ports e1, e2, ... (M2).

    coupler4          four-port 3-dB coupler, o1 SW, o2 NW, o3 NE, o4 SE
    phase_shifter     guide with heater, lead pads e1 (west), e2 (east) and a trench on each side; o1 west, o2 east
    ring_modulator    add-drop racetrack microring: bus o1 (west), o2 (east), drop o3 (west), o4 (east); heater e1, e2;
                      ground e3 (west), e5 (east), signal e4
    photodetector     Ge photodetector o1, o2; e1 lower plate, e2 upper plate
    loop_reflector    Y branch closed by a loop, o1
    spiral_end        open end of the drop guide, o1
    grating_coupler   focusing grating coupler, o1 at the neck
    edge_coupler      inverse taper, o1; edge_coupler_idle: the same with a free guide in front and no port
    wide_guide        wide section with its two tapers, o1, o2
    rf_pad            probe pad with its taper (signal, ground), e1 at the ring end
    dc_pad            wirebond pad, e1 at its inner edge
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from . import route
from .common import add_region, box, circle, layer, params, path_polygon, region


class Px:
    """Close-up px -> cell um (y up) about an origin px."""

    def __init__(self, section: str, scale_key: str) -> None:
        self.o = [float(v) for v in params(section)["origin_px"]]
        self.s = float(params("scales")[scale_key])

    def x(self, px: float) -> float:
        return (float(px) - self.o[0]) * self.s

    def y(self, px: float) -> float:
        return (self.o[1] - float(px)) * self.s

    def p(self, q) -> tuple[float, float]:
        return self.x(q[0]), self.y(q[1])

    def box(self, b) -> list[tuple[float, float]]:
        return box(self.x(b[0]), self.y(b[3]), self.x(b[2]), self.y(b[1]))


def W() -> float:
    return float(params("waveguide")["width_um"])


def opt(c: gf.Component, name: str, x: float, y: float, deg: float, width: float | None = None) -> None:
    c.add_port(name, center=(round(x, 3), round(y, 3)), width=width or W(), orientation=deg, layer=layer("WG"))


def el(c: gf.Component, name: str, x: float, y: float, deg: float, width: float) -> None:
    c.add_port(name, center=(round(x, 3), round(y, 3)), width=2 * round(width / 0.002) * 0.001, orientation=deg,
               layer=layer("M2"), port_type="electrical")


def raw_polys(c: gf.Component, polys, layer_name: str) -> None:
    """Insert polygons one by one, not merged: closed guides stay free of holes."""
    for p in polys:
        add_region(c, region([p]), layer_name)


def rim_of(openings: kdb.Region) -> kdb.Region:
    """Sloped oxide rim round trench openings: outline grown by the rim width with rounded corners."""
    t, dbu = params("trench"), gf.kcl.dbu
    r = openings.sized(round(float(t["rim_um"]) / dbu), 2).merged()
    return r.rounded_corners(0.0, float(t["rim_corner_um"]) / dbu, 48)


def trench(c: gf.Component, polys, short=()) -> None:
    """Trench openings with their rims. short: lines (x, y0, x, y1 as boxes of no width) of the pieces whose rims meet."""
    r = region(polys)
    add_region(c, r, "TRENCH")
    add_region(c, rim_of(r), "RIM")
    t = params("trench")
    h, m = float(t["short_rim_um"]) / 2, float(t["rim_um"])
    for q in short:
        (x, y0), (_, y1) = q[0], q[2]
        s = region([box(x - h, y0 - m, x + h, y1 + m)]).rounded_corners(0.0, min(h, float(t["rim_corner_um"])) / gf.kcl.dbu, 48)
        add_region(c, s, "RIM")


# ---------------------------------------------------------------- passives
def split4_off(which: str) -> np.ndarray:
    p = params("coupler4")
    h = float(p["length_um"]) / 2 + float(p["port_dx_um"])
    d = float(p["port_dy_um"])
    return np.array([h if which[1] == "e" else -h, d if which[0] == "n" else -d])


@gf.cell
def coupler4() -> gf.Component:
    p = params("coupler4")
    c = gf.Component()
    h, v, d = float(p["length_um"]) / 2, float(p["width_um"]) / 2, float(p["port_dy_um"])
    e = h + float(p["port_dx_um"])
    add_region(c, region([box(-h, -v, h, v), *[box(s * h, y - W() / 2, s * e, y + W() / 2) for s in (-1, 1) for y in (-d, d)]]), "WG")
    for n, w, a in (("o1", "sw", 180), ("o2", "nw", 180), ("o3", "ne", 0), ("o4", "se", 0)):
        q = split4_off(w)
        opt(c, n, q[0], q[1], a)
    return c


def ps_px() -> Px:
    return Px("phase_shifter", "tc")


def ps_port(port: str) -> np.ndarray:
    """Lead port e1 (west) or e2 (east) of the phase shifter, at the outer edge of its pad."""
    q, b = ps_px(), params("phase_shifter")["head_px"][0 if port == "e1" else 1]
    v = params("phase_shifter")["via_px"][0 if port == "e1" else 1]
    return np.round([q.x((v[0] + v[2]) / 2), q.y(b[3])], 3)


def ps_half() -> float:
    return float(params("phase_shifter")["half_um"])


@gf.cell
def phase_shifter() -> gf.Component:
    p, q = params("phase_shifter"), ps_px()
    c = gf.Component()
    h = ps_half()
    add_region(c, region([box(-h, -W() / 2, h, W() / 2)]), "WG")
    w = float(p["heater_w_um"])
    x0, x1 = (ps_port(e)[0] for e in ("e1", "e2"))
    vias = [q.box(b) for b in p["via_px"]]
    lead = [box(x - 4.6, q.y(b[3]) - 0.6, x + 4.6, w / 2) for x, b in ((x0, p["via_px"][0]), (x1, p["via_px"][1]))]
    add_region(c, region([box(x0, -w / 2, x1, w / 2), *lead]), "HEATER")
    add_region(c, region(vias), "VIA1")
    add_region(c, region([q.box(b) for b in p["head_px"]]), "M2")
    trench(c, [q.box(b) for b in p["trench_px"]])
    opt(c, "o1", -h, 0, 180)
    opt(c, "o2", h, 0, 0)
    for e in ("e1", "e2"):
        xy = ps_port(e)
        el(c, e, xy[0], xy[1], 270, 10.0)
    return c


@gf.cell
def side_trench(which: str = "west") -> gf.Component:
    """L-shaped trench under one coupler of a tunable coupler; origin as the phase shifter."""
    c = gf.Component()
    trench(c, [ps_px().box(b) for b in params("tc_trench")[f"{which}_px"]])
    return c


@gf.cell
def grating_coupler() -> gf.Component:
    p = params("grating_coupler")
    c = gf.Component()
    L, a = float(p["length_um"]), math.radians(float(p["half_angle_deg"]))
    d = W() / 2 / math.tan(a)  # apex behind the neck, so that the fan starts at the guide width
    t = np.linspace(-a, a, 41)

    def arc(r: float, th=t):
        return [((r + d) * math.cos(u) - d, (r + d) * math.sin(u)) for u in th]

    add_region(c, region([[(0.0, -W() / 2), *arc(L), (0.0, W() / 2)]]), "WG")
    r, per = float(p["teeth_from_um"]), float(p["period_um"])
    teeth, ti = [], np.linspace(-a * 0.97, a * 0.97, 33)
    while r + per * (1 - float(p["fill"])) <= float(p["teeth_to_um"]):
        teeth.append([*arc(r, ti), *arc(r + per * (1 - float(p["fill"])), ti)[::-1]])
        r += per
    add_region(c, region(teeth), "GRATING")
    opt(c, "o1", 0, 0, 180)
    return c


def _ec(c: gf.Component, x0: float) -> None:
    p = params("edge_coupler")
    L, t = float(p["taper_um"]), float(p["tip_um"])
    polys = [[(0.0, -W() / 2), (L, -t / 2), (L, t / 2), (0.0, W() / 2)]]
    if x0 < 0:
        polys.append(box(x0, -W() / 2, 0.0, W() / 2))
    add_region(c, region(polys), "WG")


@gf.cell
def edge_coupler() -> gf.Component:
    c = gf.Component()
    _ec(c, 0.0)
    opt(c, "o1", 0, 0, 180)
    return c


@gf.cell
def edge_coupler_idle(lead_um: float = 10.0) -> gf.Component:
    c = gf.Component()
    _ec(c, -lead_um)
    return c


@gf.cell
def wide_guide(length_um: float = 1000.0) -> gf.Component:
    p = params("wide_guide")
    w, t = float(p["width_um"]) / 2, float(p["taper_um"])
    c, n = gf.Component(), W() / 2
    up = [(0.0, n), (t, w), (length_um - t, w), (length_um, n)]
    add_region(c, region([[*up, *[(x, -y) for x, y in up[::-1]]]]), "WG")
    opt(c, "o1", 0, 0, 180)
    opt(c, "o2", length_um, 0, 0)
    return c


@gf.cell
def spiral_end() -> gf.Component:
    """Open end of the drop guide: half turns of falling radius, inward. o1 faces east; the guide runs west."""
    p = params("termination")
    pts = [np.array([[0.0, 0.0], [-float(p["in_um"]), 0.0]])]
    sgn = -1.0  # running west
    for r, s in zip(p["r_um"], p["straight_um"], strict=True):
        a = pts[-1][-1]
        t = np.linspace(0, np.pi, 91)[1:]
        pts.append(np.column_stack([a[0] + sgn * r * np.sin(t), a[1] - (sgn * r) * (1 - np.cos(t))]))
        sgn = -sgn
        pts.append(np.array([pts[-1][-1] + [sgn * float(s), 0.0]]))
    C = np.vstack(pts)
    c = gf.Component()
    add_region(c, region([path_polygon(C, W())]), "WG")
    opt(c, "o1", 0, 0, 0)
    c.info["min_bend_radius"] = min(float(r) for r in p["r_um"])
    return c


def reflector_loop() -> np.ndarray:
    """Corner points of the loop behind a photodetector, from the upper arm of the Y branch round to the lower one."""
    p = params("reflector")
    xa, e, dy = float(p["arm_x_um"]), float(p["arm_dy_um"]), float(p["loop_dy_um"])
    x0, x1 = (float(v) for v in p["loop_x_um"])
    return np.array([[xa, e], [x0, e], [x0, dy], [x1, dy], [x1, -dy], [x0, -dy], [x0, -e], [xa, -e]])


@gf.cell
def loop_reflector() -> gf.Component:
    p = params("reflector")
    c = gf.Component()
    a, (L, w) = float(p["in_um"]), (float(v) for v in p["body_um"])
    d, xa = (w - W()) / 2, float(p["arm_x_um"])
    arm, r0 = route.sbend_points(np.array([L, d]), np.array([xa, float(p["arm_dy_um"])]), 0.0)
    loop, r1 = route.centreline(reflector_loop(), float(p["radius_um"]))
    C = np.vstack([arm, loop[1:], (arm * [1, -1])[::-1][1:]])
    raw_polys(c, [box(-a, -W() / 2, 0.0, W() / 2), box(0.0, -w / 2, L, w / 2)], "WG")
    k = gf.Component(name="refl_loop")  # a cell of its own, so that the bend check follows its centre line
    add_region(k, region([path_polygon(C, W())]), "WG")
    k.info["min_bend_radius"] = round(min(r0, r1), 3)
    c.add_ref(k, name="loop")
    opt(c, "o1", -a, 0, 180)
    c.info["min_bend_radius"] = round(min(r0, r1), 3)
    return c


# ---------------------------------------------------------------- ring modulator
def mod_px() -> Px:
    return Px("modulator", "mrm")


def bus_dy() -> float:
    p = params("modulator")
    return round(float(p["radius_um"]) + float(p["gap_um"]) + W(), 3)


def mod_heater_port(port: str) -> np.ndarray:
    q, p = mod_px(), params("modulator")
    i = 0 if port == "e1" else 1
    return np.round([q.x((p["head_px"][i][0] + p["head_px"][i][2]) / 2), q.y(p["head_px"][i][3])], 3)


def rf_contacts() -> dict[str, tuple[float, float]]:
    """x range (um) of the two ground strips (e3 west, e5 east) and the signal strip (e4) at the upper edge."""
    q, p = mod_px(), params("modulator")
    g = (q.x(p["ground_px"][0][0]), q.x(p["ground_px"][-1][0]))
    return {"e3": g, "e4": (q.x(p["signal_px"][0][0]), q.x(p["signal_px"][1][0])), "e5": (-g[1], -g[0])}


def mod_top() -> float:
    return round(mod_px().y(0.0), 3)


def _sector(r0: float, r1: float, a0: float, a1: float) -> list[tuple[float, float]]:
    t = np.radians(np.linspace(a0, a1, max(13, int(abs(a1 - a0) / 3) + 1)))
    return [(r1 * math.cos(u), r1 * math.sin(u)) for u in t] + [(r0 * math.cos(u), r0 * math.sin(u)) for u in t[::-1]]


@gf.cell
def ring_modulator() -> gf.Component:
    p, q = params("modulator"), mod_px()
    c, dbu = gf.Component(), gf.kcl.dbu
    R, s, w, h, yb = float(p["radius_um"]), float(p["straight_um"]) / 2, W(), float(p["bus_half_um"]), bus_dy()
    # racetrack drawn as two halves that meet at the centre line, so that no polygon has a hole
    t = np.linspace(-np.pi / 2, np.pi / 2, 181)
    half = np.vstack([[0.0, -R], np.column_stack([s + R * np.cos(t), R * np.sin(t)]), [0.0, R]])
    raw_polys(c, [path_polygon(half, w), path_polygon(half * [-1, 1], w), box(-h, -yb - w / 2, h, -yb + w / 2), box(-h, yb - w / 2, h, yb + w / 2)], "WG")
    # slab field with its tapers on the lower bus
    b = q.box(p["slab_px"])
    x0, x1 = b[0][0], b[2][0]
    tl, tw = float(p["slab_taper_um"]), float(p["slab_taper_w_um"]) / 2
    tip = [[(x1, -yb - tw), (x1 + tl, -yb - w / 2), (x1 + tl, -yb + w / 2), (x1, -yb + tw)], [(x0, -yb - tw), (x0 - tl, -yb - w / 2), (x0 - tl, -yb + w / 2), (x0, -yb + tw)]]
    add_region(c, region([b, *tip]), "SLAB90")
    # implanted field, split at the centre line (it is open between the heater legs)
    disc = region([circle(0, 0, float(p["dope_r_um"]), 144)]) - region([box(*p["dope_notch_um"])])
    for side in (box(-50, -50, 0, 50), box(0, -50, 50, 50)):
        add_region(c, disc & region([side]), "DOPE")
    ri, ro = (float(v) for v in p["dope_c_r_um"])
    ya, yc = (float(v) for v in p["dope_c_y_um"])
    big = region([circle(0, 0, ro, 144)])
    ann = big - region([circle(0, 0, ri, 144)])
    add_region(c, (ann & region([box(-50, -ya, 50, ya)])) + (big & region([box(-50, yc, 50, 50), box(-50, -50, 50, -yc)])), "DOPE_C")
    # heater ring, open toward its two legs
    hi, ho = (float(v) for v in p["heater_r_um"])
    lx, lw = [float(v) for v in p["heater_leg_x_um"]], float(p["heater_leg_w_um"])
    rm = (hi + ho) / 2
    a1 = math.degrees(math.acos(lx[0] / rm))  # leg angles below the x axis
    a0 = math.degrees(math.acos(lx[1] / rm))
    ext = math.degrees(lw / 2 / rm)
    ring = _sector(hi, ho, -a0 - ext, 180 + (180 - a1) + ext)
    heads = [q.box([b_[0], b_[1] - 2.0, b_[2], b_[3] - 5.0]) for b_ in p["head_px"]]
    legs = [box(x - lw / 2, heads[0][2][1] - 1.0, x + lw / 2, -math.sqrt(rm**2 - x**2)) for x in lx]
    add_region(c, region([ring, *legs, *heads]), "HEATER")
    # lower metal: disc of the centre contact; side arcs, the band over the ring and the finger of the signal contact
    ci = region([circle(0, 0, float(p["inner_m1_r_um"]), 72)])
    add_region(c, ci, "M1")
    oi, oo = (float(v) for v in p["outer_m1_r_um"])
    low = float(p["outer_m1_low_um"])
    arcs = region([_sector(oi, oo, -60.0, 62.0), _sector(oi, oo, 118.0, 240.0)]) & region([box(-50, low, 50, 50)])
    st, v = q.box(p["strap_px"]), q.box(p["via_signal_px"])
    fw = float(p["finger_w_um"]) / 2
    outer = (arcs + region([st, box(-fw, st[0][1], fw, v[2][1] + 1.0)])).merged()
    for side in (box(-50, -50, 0, 50), box(0, -50, 50, 50)):
        add_region(c, outer & region([side]), "M1")
    add_region(c, region([q.box(p["via_centre_px"]), v, *[q.box(b_) for b_ in p["head_via_px"]]]), "VIA1")
    # upper metal: ground (both strips meet on the centre contact), signal finger, heater lead pads
    g = [q.p(u) for u in p["ground_px"]]
    add_region(c, region([g, [(-x, y) for x, y in g], [q.p(u) for u in p["signal_px"]], *[q.box(b_) for b_ in p["head_px"]]]), "M2")
    for n, x, y, a in (("o1", -h, -yb, 180), ("o2", h, -yb, 0), ("o3", -h, yb, 180), ("o4", h, yb, 0)):
        opt(c, n, x, y, a)
    for e in ("e1", "e2"):
        xy = mod_heater_port(e)
        el(c, e, xy[0], xy[1], 270, 10.0)
    for e, (u0, u1) in rf_contacts().items():
        el(c, e, (u0 + u1) / 2, mod_top(), 90, u1 - u0 - 0.2)
    c.info["min_bend_radius"] = R
    assert dbu == 0.001
    return c


# ---------------------------------------------------------------- photodetector
def pd_px() -> Px:
    return Px("photodetector", "pd")


def pd_port(port: str) -> np.ndarray:
    q, p = pd_px(), params("photodetector")
    if port == "e1":
        v, b = p["via_lo_px"], p["head_lo_px"]
    else:
        v, b = p["via_hi_px"], p["head_hi_px"]
    return np.round([q.x((v[0] + v[2]) / 2), q.y(b[3])], 3)


def pd_half() -> float:
    return float(params("photodetector")["half_um"])


@gf.cell
def photodetector() -> gf.Component:
    p, q = params("photodetector"), pd_px()
    c = gf.Component()
    h, w, r, f, s = pd_half(), W() / 2, float(p["core_w_um"]) / 2, float(p["slab_flat_um"]), float(p["slab_w_um"]) / 2
    up = [(-h, w), (-f, r), (f, r), (h, w)]
    add_region(c, region([[*up, *[(x, -y) for x, y in up[::-1]]]]), "WG")
    sl = [(-h + 1.0, w), (-f, s), (f, s), (h - 1.0, w)]
    add_region(c, region([[*sl, *[(x, -y) for x, y in sl[::-1]]]]), "SLAB90")
    gx, gy = (float(v) / 2 for v in p["ge_um"])
    add_region(c, region([box(-gx, -gy, gx, gy)]), "GE")
    add_region(c, region([q.box(p[k]) for k in ("plate_hi_px", "stem_hi_px", "plate_lo_px", "stem_lo_px")]), "M1")
    add_region(c, region([q.box(b) for b in p["bars_px"]]), "BARS")
    add_region(c, region([q.box(p["via_lo_px"]), q.box(p["via_hi_px"])]), "VIA1")
    add_region(c, region([q.box(p["head_lo_px"]), q.box(p["head_hi_px"])]), "M2")
    opt(c, "o1", -h, 0, 180)
    opt(c, "o2", h, 0, 0)
    for e in ("e1", "e2"):
        xy = pd_port(e)
        el(c, e, xy[0], xy[1], 270, 10.0)
    return c


# ---------------------------------------------------------------- pads
@gf.cell
def rf_pad(role: str = "signal", length_um: float = 196.0, taper_um: float = 177.0) -> gf.Component:
    """Probe pad and taper. Origin: lower edge of the pad opening, pad centre. role signal, ground_w or ground_e."""
    w, o = float(params("rf_pad")["width_um"]) / 2, float(params("rf_pad")["open_inset_um"])
    dx = {"signal": 0.0, "ground_w": float(params("rf_pad")["pitch_um"]), "ground_e": -float(params("rf_pad")["pitch_um"])}[role]
    x0, x1 = (x + dx for x in rf_contacts()[{"signal": "e4", "ground_w": "e3", "ground_e": "e5"}[role]])
    c = gf.Component()
    add_region(c, region([box(-w, 0.0, w, length_um), [(-w, 0.0), (x0, -taper_um), (x1, -taper_um), (w, 0.0)]]), "M2")
    add_region(c, region([box(-w + o, 0.0, w - o, length_um - o)]), "PADOPEN")
    el(c, "e1", (x0 + x1) / 2, -taper_um, 270, x1 - x0 - 0.2)
    return c


@gf.cell
def dc_pad(side: str = "top") -> gf.Component:
    p = params("dc_pad")
    h, o = float(p["size_um"]) / 2, float(p["open_inset_um"])
    c = gf.Component()
    add_region(c, region([box(-h, -h, h, h)]), "M2")
    add_region(c, region([box(-h + o, -h + o, h - o, h - o)]), "PADOPEN")
    x, y, a = {"top": (0.0, h, 90), "right": (h, 0.0, 0)}[side]
    el(c, "e1", x, y, a, 10.0)
    return c
