"""Unit cells: the third-order ring element, the crossing, the coupler electrodes, SOAs, photodiodes, monitor taps,
pads and tracks.

Element coordinates: x from the ring centre, y up from the input bus centre line. Every dimension from
config/cells.yaml (tags there); positions from blocks/geo.py.
"""

from __future__ import annotations

import math
from functools import cache

import gdsfactory as gf
import numpy as np

from ..blocks import geo
from . import euler
from .common import add_region, box, deep_window, layer, params, path_polygon, region, snap, wgm_bend


def _w() -> float:
    return float(params("waveguide")["width_um"])


def _arm(y_end: float, y_cpl: float, half: float) -> np.ndarray:
    """Centre line of one racetrack arm from x = -half to +half: taper run at y_end, Euler S-bend to the coupler line,
    the coupler, and back [paper: p.1 S-type bends between the couplers and the 180 deg bends]."""
    r = params("ring")
    ls = float(r["sbend_um"])
    x0 = -half + float(r["taper_um"])
    if abs(y_cpl - y_end) < 1e-9:
        return np.array([[-half, y_end], [half, y_end]])
    sb, _ = euler.sbend(ls, y_cpl - y_end)
    left = np.column_stack([x0 + sb[:, 0], y_end + sb[:, 1]])
    right = np.column_stack([-left[::-1, 0], left[::-1, 1]])
    return np.vstack([[[-half, y_end]], left, right, [[half, y_end]]])


def sbend_radius(rise: float) -> float:
    return float(euler.sbend(float(params("ring")["sbend_um"]), rise)[1])


@cache
def ring_element(top: bool) -> gf.Component:
    """Input bus, three racetrack rings, drop guide b; rows 2-4 (top = False): b turns south at the output bus and its
    west end returns through a 180 deg bend as guide a, which turns north at the output bus; row 1 (top = True): no a,
    the west end of b turns north to the output line. Ports: o1 bus west, o2 bus east (to the crossing), o3 drop out
    (north), o4 drop in (from the crossing, south) [paper: p.1 Fig. 1(a), Fig. 2(a)] [measured: Fig. 2(a)]."""
    g, r = geo.ring_geom(), geo.ring()
    w, R, half = _w(), g["R"], g["half"]
    xd, xw, xo = r["drop_x_um"], r["bus_west_um"], r["out_x_um"]
    ca = r["crossing_arm_um"]
    core, win = [], []
    pieces = []
    core.append(path_polygon([(xw, 0.0), (xd - ca, 0.0)], w))
    for k in range(3):
        lo, hi, cl, ch = g["lo"][k], g["hi"][k], g["c_lo"][k], g["c_hi"][k]
        yc = lo + R
        pieces.append([path_polygon(_arm(lo, cl, half), w), path_polygon(_arm(hi, ch, half), w),
                       wgm_bend((half, yc), -90.0, 180.0), wgm_bend((-half, yc), 90.0, 180.0)])
        win += [deep_window((half, yc), -90.0, 180.0), deep_window((-half, yc), 90.0, 180.0)]
    yb, ya = g["yb"], g["ya"]
    # drop guide b: east end turns south at the output bus
    xb0 = (xo + R) if top else -half
    core.append(path_polygon([(xb0, yb), (xd - R, yb)], w))
    core.append(wgm_bend((xd - R, yb - R), 90.0, -90.0))
    win.append(deep_window((xd - R, yb - R), 90.0, -90.0))
    if top:
        core.append(wgm_bend((xo + R, yb + R), 270.0, -90.0))
        win.append(deep_window((xo + R, yb + R), 270.0, -90.0))
    else:
        core.append(wgm_bend((-half, yb + R), 270.0, -180.0))  # 180 deg bend b -> a at the ring bends' column
        win.append(deep_window((-half, yb + R), 270.0, -180.0))
        core.append(path_polygon([(-half, ya), (xd - R, ya)], w))
        core.append(wgm_bend((xd - R, ya + R), 270.0, 90.0))
        win.append(deep_window((xd - R, ya + R), 270.0, 90.0))
    # deep windows along the arms of every bend (the deep-shallow tapers) [measured: Fig. 1(c)]
    t, hw = float(r["taper_um"]), float(params("wgm")["deep_half_um"])
    arm_ys = [*g["lo"], *g["hi"]]
    for y in arm_ys:
        win += [box(half - t, y - hw, half, y + hw), box(-half, y - hw, -half + t, y + hw)]
    win.append(box(xd - R - t, yb - hw, xd - R, yb + hw))
    # vertical arms of the 90 deg turns at the output bus (and the row 1 north turn): the guide continues outside this
    # cell (crossing stub below b, output bus above a, output line above the row 1 turn), so that guide is kept clear
    # [measured: Fig. 1(a), both arms of the bus turns shaded]
    win.append(box(xd - hw, yb - R - t, xd + hw, yb - R))
    keep = [box(xd - w / 2, yb - R - t - 1.0, xd + w / 2, yb - R)]
    if top:
        win += [box(xo + R, yb - hw, xo + R + t, yb + hw), box(xo - hw, yb + R, xo + hw, yb + R + t)]
        keep.append(box(xo - w / 2, yb + R, xo + w / 2, yb + R + t + 1.0))
    else:
        win += [box(-half, yb - hw, -half + t, yb + hw), box(-half, ya - hw, -half + t, ya + hw),
                box(xd - R - t, ya - hw, xd - R, ya + hw), box(xd - hw, ya + R, xd + hw, ya + R + t)]
        keep.append(box(xd - w / 2, ya + R, xd + w / 2, ya + R + t + 1.0))
    c = gf.Component(name="ring3_top" if top else "ring3")
    rc = region(core + [p for ps in pieces for p in ps])
    add_region(c, rc, "WG")
    add_region(c, region(win) - rc - region(keep), "DEEP")
    L = layer("WG")
    c.add_port("o1", center=(xw, 0.0), width=w, orientation=180, layer=L)
    c.add_port("o2", center=(xd - ca, 0.0), width=w, orientation=0, layer=L)
    if top:
        c.add_port("o3", center=(xo, yb + R), width=w, orientation=90, layer=L)
    else:
        c.add_port("o3", center=(xd, ya + R), width=w, orientation=90, layer=L)
    c.add_port("o4", center=(xd, yb - R), width=w, orientation=270, layer=L)
    c.info["min_bend_radius"] = R
    c.info["circumference_um"] = round(g["circ"], 3)
    return c


@cache
def cal_circuit() -> gf.Component:
    """Calibration circuit below row 4 [measured: Fig. 2(a) 12x crops, all four columns]: one racetrack ring of the element
    design [measured: Fig. 2(a), U-bend apexes +-35.4 to +-36.3 px from the column centre, equal to the element rings
    within 0.3 px, so the 1305 um ring; line pitch 4.98 px] [assumed: gaps 1.1 um and 20 um whispering-gallery bends of
    the element design, below the drawing's resolution] between a folded input guide and a drop guide. Coordinates: x
    from the column centre, y up from the drop guide. Input guide: from the output bus (o1, x 376 um, heading north)
    west along the line 88 um above the drop guide, a 180 deg bend at the ring's west bends, east along the ring's upper
    arm (48 um, coupled at 1.1 um), south at the east end (o3, through port, to the east photodiode). Drop guide (0 um,
    coupled to the ring's lower arm): west end south (o2, drop port, to the west photodiode), east end south and back
    west as a hook (o4, open termination)."""
    g, r, cp = geo.ring_geom(), geo.ring(), geo.cal()
    w, R, half = _w(), g["R"], g["half"]
    t, hw = float(r["taper_um"]), float(params("wgm")["deep_half_um"])
    so = w + r["gap_outer_um"]
    xb, xw, xe, xh, yk, xk = r["drop_x_um"], cp["xw"], cp["xe"], cp["xh"], cp["yk"], cp["xk"]
    yl, yh, yu, y1 = 4.0, 4.0 + 2 * R, 4.0 + 2 * R + 4.0, 4.0 + 2 * R + 4.0 + 2 * R  # ring arms 4 / 44, bus 48, input 88
    core = [path_polygon(_arm(yl, so, half), w), path_polygon(_arm(yh, yu - so, half), w),
            wgm_bend((half, yl + R), -90.0, 180.0), wgm_bend((-half, yl + R), 90.0, 180.0)]
    win = [deep_window((half, yl + R), -90.0, 180.0), deep_window((-half, yl + R), 90.0, 180.0)]
    for y in (yl, yh):
        win += [box(half - t, y - hw, half, y + hw), box(-half, y - hw, -half + t, y + hw)]
    keep = []
    # input guide
    bends = [((xb - R, y1 + R), 0.0, -90.0), ((-half, y1 - R), 90.0, 180.0), ((xe - R, yu - R), 90.0, -90.0)]
    core += [path_polygon([(xb - R, y1), (-half, y1)], w), path_polygon([(-half, yu), (xe - R, yu)], w)]
    win += [box(xb - hw, y1 + R, xb + hw, y1 + R + t), box(xb - R - t, y1 - hw, xb - R, y1 + hw),
            box(-half, y1 - hw, -half + t, y1 + hw), box(-half, yu - hw, -half + t, yu + hw),
            box(xe - R - t, yu - hw, xe - R, yu + hw), box(xe - hw, yu - R - t, xe + hw, yu - R)]
    keep += [box(xb - w / 2, y1 + R, xb + w / 2, y1 + R + t + 1.0), box(xe - w / 2, yu - R - t - 1.0, xe + w / 2, yu - R)]
    # drop guide with its west turn and the east hook
    sh = (-(yk + R) - R) / 2  # half of the vertical run of the hook, shared by its two corners
    bends += [((xw + R, -R), 90.0, 90.0), ((xh - R, -R), 90.0, -90.0), ((xh - R, yk + R), 0.0, -90.0)]
    core += [path_polygon([(xw + R, 0.0), (xh - R, 0.0)], w), path_polygon([(xh, -R), (xh, yk + R)], w),
             path_polygon([(xh - R, yk), (xk, yk)], w)]
    win += [box(xw + R, -hw, xw + R + t, hw), box(xw - hw, -R - t, xw + hw, -R),
            box(xh - R - t, -hw, xh - R, hw), box(xh - hw, -R - sh, xh + hw, -R),
            box(xh - hw, yk + R, xh + hw, yk + R + sh), box(xh - R - t, yk - hw, xh - R, yk + hw)]
    keep.append(box(xw - w / 2, -R - t - 1.0, xw + w / 2, -R))
    for q, a0, sw in bends:
        core.append(wgm_bend(q, a0, sw))
        win.append(deep_window(q, a0, sw))
    c = gf.Component(name="cal_circuit")
    rc = region(core)
    add_region(c, rc, "WG")
    add_region(c, region(win) - rc - region(keep), "DEEP")
    L = layer("WG")
    c.add_port("o1", center=(xb, y1 + R), width=w, orientation=90, layer=L)
    c.add_port("o2", center=(xw, -R), width=w, orientation=270, layer=L)
    c.add_port("o3", center=(xe, yu - R), width=w, orientation=270, layer=L)
    c.add_port("o4", center=(xk, yk), width=w, orientation=180, layer=L)
    c.info["min_bend_radius"] = R
    c.info["circumference_um"] = round(g["circ"], 3)
    return c


@cache
def crossing() -> gf.Component:
    """90 deg crossing of the vertical output bus and the input bus: a plain perpendicular intersection of two straight
    2 um guides [measured: Fig. 1(a) "WG crossings" and Fig. 1(c), about 1.2 um/px, no taper or widening]; arm length
    [assumed: 10 um]. Ports o1 west, o2 north, o3 east, o4 south."""
    a, w = float(params("ring")["crossing_arm_um"]), _w()
    c = gf.Component(name="crossing")
    add_region(c, region([box(-a, -w / 2, a, w / 2), box(-w / 2, -a, w / 2, a)]), "WG")
    L = layer("WG")
    for n, (p, o) in {"o1": ((-a, 0.0), 180), "o2": ((0.0, a), 90), "o3": ((a, 0.0), 0), "o4": ((0.0, -a), 270)}.items():
        c.add_port(n, center=p, width=w, orientation=o, layer=L)
    return c


@cache
def electrode(k: int, feed: str) -> gf.Component:
    """Coupler electrode k (M3 over the p+ InGaAs contact kept along the 450 um couplers [paper: p.2]), 450 um long,
    centred on the couplers [measured: Fig. 1(c), 373 px at 1.20 um/px]. Port e1 where its track joins: feed 'east' at the strip, 'top' / 'bottom' at the
    straight track of row 1 / row 4."""
    e = params("electrode")
    hl, tw = float(e["length_um"]) / 2, float(e["width_um"])
    y0, y1 = geo.electrode(k)
    c = gf.Component(name=f"electrode_e{k}_{feed}")
    add_region(c, region([box(-hl, y0, hl, y1)]), "M3")
    L = layer("M3")
    if feed == "east":
        c.add_port("e1", center=(hl, geo.strip_dy(k)), width=tw, orientation=0, layer=L, port_type="electrical")
    else:
        dx = float(geo.raw()["electrodes"]["direct_top" if feed == "top" else "direct_bot"]) * geo.s()
        c.add_port("e1", center=(round(dx, 3), y1 if feed == "top" else y0), width=tw,
                   orientation=90 if feed == "top" else 270, layer=L, port_type="electrical")
    return c


@cache
def soa() -> gf.Component:
    """500 um SOA [paper: p.2]: guide, active section and the metal box (contact and bond area) [measured: box 17 px
    high, guide 3.3 px above its bottom edge]. o1 west, o2 east, e1 box centre."""
    p = params("soa")
    L, H, off, aw = float(p["length_um"]), float(p["box_um"]), float(p["guide_above_bottom_um"]), float(p["active_width_um"])
    w = _w()
    c = gf.Component(name="soa")
    add_region(c, region([box(-L / 2, -w / 2, L / 2, w / 2)]), "WG")
    add_region(c, region([box(-L / 2, -aw / 2, L / 2, aw / 2)]), "ACTIVE")
    add_region(c, region([box(-L / 2, -off, L / 2, H - off)]), "M3")
    c.add_port("o1", center=(-L / 2, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(L / 2, 0.0), width=w, orientation=0, layer=layer("WG"))
    c.add_port("e1", center=(0.0, round(H / 2 - off, 3)), width=L, orientation=90, layer=layer("M3"), port_type="electrical")
    return c


@cache
def photodiode() -> gf.Component:
    """Photodiode at an arrow tip (labelled PIN on the drawing): a short guide into the active box with its contact
    [estimate: dark box 2-3 px at the tip; contact assumed]. o1 at the tip (light enters heading +x), e1 contact centre."""
    p = params("pin")
    la, wa = (float(v) for v in p["active_um"])
    lc, wc = (float(v) for v in p["contact_um"])
    st, w = float(p["stub_um"]), _w()
    xm = st + la / 2
    c = gf.Component(name="photodiode")
    add_region(c, region([box(0.0, -w / 2, st + la, w / 2)]), "WG")
    add_region(c, region([box(st, -wa / 2, st + la, wa / 2)]), "ACTIVE")
    add_region(c, region([box(xm - lc / 2, -wc / 2, xm + lc / 2, wc / 2)]), "M3")
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("e1", center=(xm, 0.0), width=wc, orientation=90, layer=layer("M3"), port_type="electrical")
    return c


@cache
def tap() -> gf.Component:
    """Monitor tap on an output line: the line straight through (o1 east, o2 west) and a parallel tap guide above it
    (west end o3 to the photodiode loop; east end curls north, o4 open) [measured: Fig. 2(a) x 213-231 px tap guide,
    hook at 231-236 px] [assumed: gap]. Element of the tap cell: x from the west end of the tap guide, y up from the
    line."""
    t, tp = geo.raw()["taps"], params("tap")
    S = geo.s()
    xm0, xm1 = (float(v) for v in t["main"])
    xw, xe = float(t["tap_west"]), float(t["tap_east"])
    w = _w()
    dy = w + float(tp["gap_um"])
    a, b, e = (xm0 - xw) * S, (xm1 - xw) * S, (xe - xw) * S
    hook = euler.points(float(tp["hook_radius_um"]), 90.0)
    H = np.array([e, dy]) + hook
    tap_line = np.vstack([[[0.0, dy]], H])
    c = gf.Component(name="tap")
    add_region(c, region([box(a, -w / 2, b, w / 2), path_polygon(tap_line, w)]), "WG")
    L = layer("WG")
    c.add_port("o1", center=tuple(snap((b, 0.0))), width=w, orientation=0, layer=L)
    c.add_port("o2", center=tuple(snap((a, 0.0))), width=w, orientation=180, layer=L)
    c.add_port("o3", center=tuple(snap((0.0, dy))), width=w, orientation=180, layer=L)
    c.add_port("o4", center=tuple(snap(H[-1])), width=w, orientation=90, layer=L)
    c.info["min_bend_radius"] = float(tp["hook_radius_um"])
    return c


@cache
def pad(row: str) -> gf.Component:
    """Bond pad of one row (right: the plain east pads, right_pin: the PIN pads of the east column), size measured
    [Fig. 2(a)]; e1 at the centre."""
    p = geo.raw()["pads"]
    S = geo.s()
    if row in ("right", "right_pin"):
        x0, x1 = (float(v) for v in p["right"]["x_pin" if row == "right_pin" else "x"])
        hw = (x1 - x0) * S / 2
        hh = float(np.mean([b - a for a, b in p["right"]["y"]])) * S / 2
    else:
        y0, y1 = (float(v) for v in p[row]["y"])
        hw, hh = float(p["w"]) * S / 2, (y1 - y0) * S / 2
    hw, hh = round(hw, 3), round(hh, 3)
    c = gf.Component(name=f"pad_{row}")
    add_region(c, region([box(-hw, -hh, hw, hh)]), "M3")
    m = float(params("pad")["open_inset_um"])
    add_region(c, region([box(-hw + m, -hh + m, hw - m, hh - m)]), "PADOPEN")
    c.add_port("e1", center=(0.0, 0.0), width=2 * hw, orientation=90, layer=layer("M3"), port_type="electrical")
    return c


def lead(name: str, pts_um, extra=()) -> gf.Component:
    """Metal track along a centre line (um, absolute), 30 um wide [measured]; e1 at the start (pad), e2 at the end.
    extra: further polygons (um) of the same net drawn in the track cell (the stubs at the tap photodiodes)."""
    w = float(params("electrode")["width_um"])
    P = snap(pts_um)
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-3]
    P = P[keep]
    c = gf.Component(name=name)
    add_region(c, region([path_polygon(P, w), *extra]), "M3")
    L = layer("M3")
    h0 = math.degrees(math.atan2(*(P[1] - P[0])[::-1]))
    h1 = math.degrees(math.atan2(*(P[-1] - P[-2])[::-1]))
    c.add_port("e1", center=tuple(P[0]), width=w, orientation=round((h0 + 180) % 360, 3), layer=L, port_type="electrical")
    c.add_port("e2", center=tuple(P[-1]), width=w, orientation=round(h1 % 360, 3), layer=L, port_type="electrical")
    return c
