"""Device cells of the Rizzo 2023 32-channel receiver. Dimensions: config/cells.yaml (tags there); ports per gdsfactory
numbering (2x2 couplers: o1 west-bottom, o2 west-top, o3 east-top, o4 east-bottom).

  edge_coupler     Si3N4 inverse taper from the facet (x = 0) and an escalator to the Si strip; one port o1 (Si side,
                   facing east); the facet is not a port (light leaves the die there)
  termination      linear taper of an unused waveguide port to a tip; o1 at the origin facing west
  ring_filter      add-drop microring filter as imaged on the ring inset: the ring (annulus), its internal heater (the
                   disc inside it), through bus below (o1 west, o2 east) and drop line above (o3 west; east end tapered, the
                   terminated add port), both bending toward the ring; two M3 leads from the west stepping narrower twice:
                   the upper lead ends in a finger with a cross bar inside the ring, the lower lead in a U around it (e1
                   upper, e2 lower, facing west); M2 tabs with VIA1 to the heater and VIA2 to M3 at the imaged via dots;
                   origin = ring centre
  pd_ge            Ge photodiode at the drop port, in the ring frame (origin = ring centre): body with two contacts on M3,
                   (a) top strip joined to a finger between the two light regions (e1, upper triangle), (b) finger along
                   the right edge (e2, lower triangle); the drop line enters the body's top-left corner through a bend
                   inside the cell (o1 at the bend start, facing west); a square opening on the top strip (SLOT)
  rf_pad           RF probe pad (M3 square + opening) with a triangular lead from its left edge to a tip (e1, facing
                   west) at (tip_dx, tip_dy) from the pad centre; the lead carries a square lattice of small openings (SLOT)
  dc_pad           d.c. wirebond pad (M3 square + opening); e1 at the inner edge (`side` = direction of the inner
                   edge, 'bottom' for the top row)
  coupler_point    2x2 coupler with a straight bus on top (o2 -> o3) and the loop side below (o1, o4), S-bends of the
                   loop side only; origin = touch point centre on the bus
  coupler_x        X-shaped 2x2 coupler, S-bends on both sides; origin = centre
  loop_heater      phase shifter on a de-interleaver loop: widened waveguide (o1 west, o2 east), heater strip, VIA1 to
                   two M2 runs back to the middle, VIA2 to M3 leads e1 (west) and e2 (east) facing south
  splitter         three-port 3 dB splitter: 1x2 MMI (input taper, body, two output tapers side by side); o1 west,
                   o2 (upper) / o3 (lower) east at the output taper ends
  mon_pd           monitor photodiode, one cell for all five monitors: a Si bar with four Ge segments, one input
                   per segment entering the left face just below the segment's top end through a downward bend inside
                   the cell (o1 at the segment nearest the contacts ... o4, at the bend starts, facing west), two M3 contact lines
                   along the bar continued past its contact end (e1, e2, facing +y); origin = bar left edge on the
                   axis of the monitor's input splitter (monitor frame of config/cells.yaml `monitor`)
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from . import euler
from .common import add_region, box, circle, layer, params, path_polygon, region
from .route import wg


def _w() -> float:
    return float(wg()["width_um"])


def _opt(c: gf.Component, name: str, xy: tuple[float, float], ori: float, width: float | None = None) -> None:
    c.add_port(
        name, center=(float(xy[0]), float(xy[1])), width=float(width or _w()), orientation=ori, layer=layer("WG")
    )


def _el(c: gf.Component, name: str, xy: tuple[float, float], ori: float, width: float) -> None:
    c.add_port(
        name,
        center=(float(xy[0]), float(xy[1])),
        width=float(width),
        orientation=ori,
        layer=layer("M3"),
        port_type="electrical",
    )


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


def _dip(x0: float, x1: float, y_far: float, y_near: float, half: float, n: int = 161) -> np.ndarray:
    """Centre line from x0 to x1 at y_far that bends toward the ring (y_near at x = 0) over |x| < half (raised cosine)."""
    xs = np.unique(np.r_[np.linspace(x0, x1, n), np.linspace(-half, half, n)])
    xs = xs[(xs >= x0) & (xs <= x1)]
    ys = np.where(np.abs(xs) < half, y_far + (y_near - y_far) * (1 + np.cos(np.pi * xs / half)) / 2, y_far)
    return np.c_[xs, ys]


def _boxes(c: gf.Component, boxes, layer_name: str) -> None:
    add_region(c, region([box(*[float(v) for v in b]) for b in boxes]), layer_name)


def _dots(c: gf.Component, pts, size: float, layer_name: str) -> None:
    h = size / 2
    add_region(c, region([box(float(x) - h, float(y) - h, float(x) + h, float(y) + h) for x, y in pts]), layer_name)


@gf.cell
def ring_filter(bus_half: float = 8.0) -> gf.Component:
    p = params("ring")
    w = _w()
    ro, ri, g = float(p["r_out_um"]), float(p["r_in_um"]), float(p["gap_um"])
    yb, yd, half = float(p["bus_y_um"]), float(p["drop_y_um"]), float(p["dip_half_um"])
    near = ro + g + w / 2
    c = gf.Component()
    bus = _dip(-bus_half, bus_half, yb, -near, half)
    xe = float(p["drop_end_x_um"])
    lt, tip = (float(v) for v in p["drop_end_taper_um"])
    if xe - lt < half:
        raise ValueError("ring: the drop end taper must lie on the straight part past the dip")
    drop = _dip(-bus_half, xe - lt, yd, near, half)
    ring = region([circle(0.0, 0.0, ro, 256)]) - region([circle(0.0, 0.0, ri, 256)])
    wgr = region(
        [
            path_polygon(bus, w),
            path_polygon(drop, w),
            [(xe - lt, yd - w / 2), (xe, yd - tip / 2), (xe, yd + tip / 2), (xe - lt, yd + w / 2)],
        ]
    )
    add_region(c, wgr, "WG")
    # the annulus as two half rings (upper, lower): one polygon with a hole is written to GDS as a keyhole, which
    # some viewers (gdsjam) fill solid
    for y0, y1 in ((0.0, ro + 1.0), (-ro - 1.0, 0.0)):
        add_region(c, ring & region([box(-ro - 1.0, y0, ro + 1.0, y1)]), "WG")
    add_region(c, region([circle(0.0, 0.0, float(p["heater_r_um"]), 128)]), "HEATER")
    _boxes(c, p["lead1"], "M3")
    _boxes(c, p["lead2"], "M3")
    _boxes(c, [p["m2_inner"], p["m2_outer"]], "M2")
    v = float(p["via_um"])
    _dots(c, list(p["vias_inner"]) + list(p["vias_outer"]), v, "VIA1")
    _dots(c, [p["via2_inner"], p["via2_outer"]], v, "VIA2")
    lx = float(p["lead_x_um"])
    l1, l2 = [float(t) for t in p["lead1"][0]], [float(t) for t in p["lead2"][0]]
    _opt(c, "o1", (-bus_half, yb), 180)
    _opt(c, "o2", (bus_half, yb), 0)
    _opt(c, "o3", (-bus_half, yd), 180)
    _el(c, "e1", (lx, (l1[1] + l1[3]) / 2), 180, l1[3] - l1[1])
    _el(c, "e2", (lx, (l2[1] + l2[3]) / 2), 180, l2[3] - l2[1])
    c.info["min_bend_radius"] = ri
    return c


def pd_entry(p: dict) -> tuple[np.ndarray, np.ndarray]:
    """Drop entry bend of the photodiode (ring frame): (centre line, start point = port o1). The line leaves the drop
    top run heading east and bends down through the body's top edge at entry_x."""
    R, top = float(p["entry_r_um"]), float(params("drop")["top_y_um"])
    ex, ey = float(p["entry_x_um"]), float(p["y_um"][1]) - float(p["entry_depth_um"])
    th = math.acos(1.0 - (top - ey) / R)
    sx = ex - R * math.sin(th)
    phi = np.linspace(math.pi / 2, math.pi / 2 - th, 64)
    C = np.c_[sx + R * np.cos(phi), top - R + R * np.sin(phi)]
    return C, np.array([sx, top])


@gf.cell
def pd_ge() -> gf.Component:
    p = params("pd")
    x0, x1 = (float(v) for v in p["x_um"])
    y0, y1 = (float(v) for v in p["y_um"])
    c = gf.Component()
    C, start = pd_entry(p)
    xg = float(p["ge_x1_um"])
    add_region(c, region([box(x0, y0, xg, y1), path_polygon(C, _w())]), "WG")
    add_region(c, region([box(x0, y0, xg, y1)]), "GE")
    _boxes(c, [p["strip"], p["finger_a"], p["finger_b"], p["tab_b"]], "M3")
    sx0, sy0, sx1, sy1 = (float(v) for v in p["slot"])
    t = float(p["slot_frame_um"])
    add_region(c, region([box(sx0, sy0, sx1, sy1)]) - region([box(sx0 + t, sy0 + t, sx1 - t, sy1 - t)]), "SLOT")
    _opt(c, "o1", tuple(start), 180)
    _el(c, "e1", (x1, float(p["e1_y_um"])), 0, float(p["e1_w_um"]))
    _el(c, "e2", (x1, float(p["e2_y_um"])), 0, float(p["e2_w_um"]))
    c.info["min_bend_radius"] = float(p["entry_r_um"])
    return c


def _pad_shapes(c: gf.Component, s: float, inset: float, kind: str) -> None:
    add_region(c, region([box(-s / 2, -s / 2, s / 2, s / 2)]), "M3")
    add_region(c, region([box(-s / 2 + inset, -s / 2 + inset, s / 2 - inset, s / 2 - inset)]), "PADOPEN")
    # dark dot array of the pad opening (rotated square lattice, phase locked to the pad centre), dots fully inside
    q = params("pad_dots")
    a, b = np.array(q["a_um"], float), np.array(q["b_um"], float)
    o = np.array(q[f"anchor_{kind}_um"], float)
    h, lim = float(q["size_um"]) / 2, s / 2 - inset
    n = int(s / min(np.hypot(*a), np.hypot(*b))) + 2
    pts = [o + i * a + j * b for i in range(-n, n + 1) for j in range(-n, n + 1)]
    dots = [box(x - h, y - h, x + h, y + h) for x, y in pts if abs(x) + h <= lim and abs(y) + h <= lim]
    add_region(c, region(dots), "PADDOT")


@gf.cell
def rf_pad(tip_dx: float, tip_dy: float, tip_w: float, side: str) -> gf.Component:
    p = params("rf_pad")
    s, inset = float(p["size_um"]), float(p["open_inset_um"])
    c = gf.Component()
    _pad_shapes(c, s, inset, "rf")
    tri = [
        (-s / 2 + 0.01, -s / 2),
        (-s / 2 + 0.01, s / 2),
        (tip_dx - 0.5, tip_dy + tip_w / 2),
        (tip_dx - 0.5, tip_dy - tip_w / 2),
    ]
    tr = region([tri])
    add_region(c, tr, "M3")
    # openings: square lattice anchored at the measured opening next to the tip, kept inside the triangle
    a, b = np.array(p["slot_a_um"], float), np.array(p["slot_b_um"], float)
    o = np.array([tip_dx, tip_dy]) + np.array(p[f"slot_anchor_{side}_um"], float)
    h = float(p["slot_um"]) / 2
    n = int(2 * s / min(np.hypot(*a), np.hypot(*b))) + 4  # the triangle spans up to about 1.5 pad sizes from the anchor
    ij = np.array([(i, j) for i in range(-n, n + 1) for j in range(-n, n + 1)], float)
    pts = o + ij[:, :1] * a + ij[:, 1:] * b
    inner = tr.sized(-round(float(p["slot_margin_um"]) / c.kcl.dbu))
    x0, y0, x1, y1 = min(q[0] for q in tri), min(q[1] for q in tri), max(q[0] for q in tri), max(q[1] for q in tri)
    sq = region([box(x - h, y - h, x + h, y + h) for x, y in pts if x0 < x < x1 and y0 < y < y1])
    add_region(c, sq.inside(inner), "SLOT")
    _el(c, "e1", (tip_dx, tip_dy), 180, tip_w)
    return c


@gf.cell
def dc_pad(side: str = "bottom") -> gf.Component:
    p = params("dc_pad")
    s, inset = float(p["size_um"]), float(p["open_inset_um"])
    c = gf.Component()
    _pad_shapes(c, s, inset, "dc")
    xy, ori = {"bottom": ((0.0, -s / 2), 270), "top": ((0.0, s / 2), 90)}[side]
    _el(c, "e1", xy, ori, 1.8)
    return c


def _sb(run: float, rise: float) -> tuple[np.ndarray, float]:
    return euler.sbend(run, rise)


@gf.cell
def coupler_point() -> gf.Component:
    p = params("coupler_point")
    w = _w()
    g, L, run, dy = float(p["gap_um"]), float(p["length_um"]), float(p["run_um"]), float(p["dy_um"])
    yc = -(w + g)
    s1, R1 = _sb(run, dy + yc)  # from (-(run + L/2), -dy) up to (-L/2, yc)
    left = s1 + np.array([-(run + L / 2), -dy])
    right = (s1 * np.array([-1, 1]))[::-1] + np.array([run + L / 2, -dy])
    lower = np.vstack([left[:-1], [[-L / 2, yc], [L / 2, yc]], right[1:]])
    X = run + L / 2
    c = gf.Component()
    add_region(c, region([box(-X, -w / 2, X, w / 2), path_polygon(lower, w)]), "WG")
    _opt(c, "o1", (-X, -dy), 180)
    _opt(c, "o2", (-X, 0.0), 180)
    _opt(c, "o3", (X, 0.0), 0)
    _opt(c, "o4", (X, -dy), 0)
    c.info["min_bend_radius"] = round(R1, 3)
    return c


@gf.cell
def coupler_x() -> gf.Component:
    p = params("coupler_x")
    w = _w()
    g, L, run, pitch = float(p["gap_um"]), float(p["length_um"]), float(p["run_um"]), float(p["pitch_um"])
    yc = (w + g) / 2
    s, R = _sb(run, pitch / 2 - yc)
    X = run + L / 2
    polys = []
    for sgn in (1, -1):
        left = (s * np.array([1, -sgn])) + np.array([-X, sgn * pitch / 2])
        right = (s * np.array([-1, -sgn]))[::-1] + np.array([X, sgn * pitch / 2])
        line = np.vstack([left[:-1], [[-L / 2, sgn * yc], [L / 2, sgn * yc]], right[1:]])
        polys.append(path_polygon(line, w))
    c = gf.Component()
    add_region(c, region(polys), "WG")
    _opt(c, "o1", (-X, -pitch / 2), 180)
    _opt(c, "o2", (-X, pitch / 2), 180)
    _opt(c, "o3", (X, pitch / 2), 0)
    _opt(c, "o4", (X, -pitch / 2), 0)
    c.info["min_bend_radius"] = round(R, 3)
    return c


@gf.cell
def loop_heater() -> gf.Component:
    """Comb heater on the widened waveguide of a de-interleaver loop: centre bar with fingers crossing it (HEATER_C),
    the two leads continuing the two middle fingers (VIA1 to an M2 tab, VIA2 to the M3 lead)."""
    p = params("loop_heater")
    w = _w()
    Lh, bh, ww = float(p["length_um"]), float(p["bar_h_um"]), float(p["wide_wg_um"])
    Lw, lt = float(p["wide_len_um"]), float(p["taper_um"])
    nf, fp, fh, fw = int(p["fingers"]), float(p["finger_pitch_um"]), float(p["finger_h_um"]), float(p["finger_w_um"])
    dx, lw, ll, v = float(p["lead_dx_um"]) / 2, float(p["lead_w_um"]), float(p["lead_len_um"]), float(p["via_um"])
    Lt = Lw + 2 * lt
    cx = Lt / 2
    c = gf.Component()
    add_region(
        c,
        region(
            [
                [(0, -w / 2), (lt, -ww / 2), (lt, ww / 2), (0, w / 2)],
                box(lt, -ww / 2, lt + Lw, ww / 2),
                [(lt + Lw, -ww / 2), (Lt, -w / 2), (Lt, w / 2), (lt + Lw, ww / 2)],
            ]
        ),
        "WG",
    )
    comb = [box(cx - Lh / 2, -bh / 2, cx + Lh / 2, bh / 2)]
    for k in range(nf):
        xf = cx + (k - (nf - 1) / 2) * fp
        comb.append(box(xf - fw / 2, -fh / 2, xf + fw / 2, fh / 2))
    add_region(c, region(comb), "HEATER_C")
    yb = -fh / 2 - ll
    for sgn, name in ((-1, "e1"), (1, "e2")):
        xl = cx + sgn * dx
        add_region(c, region([box(xl - v / 2, -fh / 2 + 0.3, xl + v / 2, -fh / 2 + 0.3 + v)]), "VIA1")
        add_region(c, region([box(xl - lw / 2, -fh / 2 - 1.2, xl + lw / 2, -fh / 2 + 1.0)]), "M2")
        add_region(c, region([box(xl - v / 2, -fh / 2 - 0.9, xl + v / 2, -fh / 2 - 0.9 + v)]), "VIA2")
        add_region(c, region([box(xl - lw / 2, yb, xl + lw / 2, -fh / 2 - 0.2)]), "M3")
        _el(c, name, (xl, yb), 270, lw)
    _opt(c, "o1", (0.0, 0.0), 180)
    _opt(c, "o2", (Lt, 0.0), 0)
    c.info["length_um"] = round(Lt, 3)
    return c


@gf.cell
def splitter() -> gf.Component:
    p = params("splitter")
    w = _w()
    L, W, tw, gap = float(p["length_um"]), float(p["width_um"]), float(p["taper_w_um"]), float(p["gap_um"])
    ti, to = float(p["taper_in_um"]), float(p["taper_out_um"])
    yo = gap / 2 + tw / 2
    polys = [[(-ti, -w / 2), (0, -tw / 2), (0, tw / 2), (-ti, w / 2)], box(0, -W / 2, L, W / 2)]
    for sg in (1, -1):
        y = sg * yo
        polys.append([(L, y - tw / 2), (L + to, y - w / 2), (L + to, y + w / 2), (L, y + tw / 2)])
    c = gf.Component()
    add_region(c, region(polys), "WG")
    _opt(c, "o1", (-ti, 0.0), 180)
    _opt(c, "o2", (L + to, yo), 0)
    _opt(c, "o3", (L + to, -yo), 0)
    return c


@gf.cell
def mon_pd() -> gf.Component:
    p = params("monitor")
    bw, (b0, b1) = float(p["bar_w_um"]), (float(v) for v in p["bar_y_um"])
    g0, g1 = (float(v) for v in p["ge_x_um"])
    cw, stub = float(p["contact_w_um"]), float(p["stub_um"])
    R, drop, below = float(p["entry_r_um"]), float(p["entry_drop_um"]), float(p["entry_below_top_um"])
    th = math.acos(1.0 - drop / R)
    c = gf.Component()
    segs = [(float(lo), float(hi)) for lo, hi in p["segments_y_um"]]
    polys = [box(0, b0, bw, b1)]
    starts = []
    for _, hi in sorted(segs, key=lambda t: -t[1]):
        ex, ey = 0.2, hi - below
        sx, sy = ex - R * math.sin(th), ey + drop
        phi = np.linspace(math.pi / 2, math.pi / 2 - th, 48)
        polys.append(path_polygon(np.c_[sx + R * np.cos(phi), sy - R + R * np.sin(phi)], _w()))
        starts.append((sx, sy))
    add_region(c, region(polys), "WG")
    add_region(c, region([box(g0, lo, g1, hi) for lo, hi in segs]), "GE")
    for j, xc in enumerate(p["contact_x_um"], start=1):
        xc = float(xc)
        add_region(c, region([box(xc - cw / 2, b0 + 0.5, xc + cw / 2, b1 + stub)]), "M3")
        _el(c, f"e{j}", (xc, b1 + stub), 90, cw)
    for j, st in enumerate(starts, start=1):
        _opt(c, f"o{j}", st, 180)
    c.info["min_bend_radius"] = R
    return c
