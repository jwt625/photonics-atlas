"""Unit cells of the Chen et al. 8 x 8 switch-and-select switch (Opt. Express 20, 18977 (2012)).

  mzi_1x2           1x2 switch cell (Fig. 2(c)): symmetric MZI between two adiabatic 50/50 splitters, drawn as two
                    rib guides that converge from a port fork into a coupled section with a shallow-etch slab, two
                    arms through the trench region, and the mirror image on the east. Ports (gdsfactory order,
                    counter-clockwise from the west-bottom): o1 west-bottom, o2 west-top, o3 east-top, o4 east-bottom;
                    with the coupled guides drawn apart by the gap, o2-o3 and o1-o4 are each one core piece. Also
                    the substrate-removal outline (two rounded lobes) and the 6 x 4 trench windows.
  heater_tin        TiN heater over one arm (Fig. 2(c) pink bar) with a contact tab, VIA1 and an M2 landing at each
                    end; e1 west end, e2 east end. `lower` mirrors it onto the lower arm.
  crossing_ridge    crossing of two 6 um shallow-etched ridges (Fig. 3(a)): core plus, slab corners; o1 west, o2 north,
                    o3 east, o4 south.
  taper_ridge_rib   ridge-rib transition (Fig. 3(c)): core 0.5 -> 6 um and outer slab edge 0.5 -> 10.6 um over `length`,
                    concave profile w1 - (w1 - w0) (exp(-d / L) - exp(-T / L)) / (1 - exp(-T / L)) with L fitted on
                    Fig. 2(e)-(f) (cells.yaml taper.profile_l); o1 rib end (west), o2 ridge end (east).
  edge_coupler      silicon inverse taper from the facet (x = 0) to the rib at x = length, with the measured
                    cantilever opening; o1 at the chip end (east). No port at the facet (fiber side).
  pad               probe pad, M2 with an opening; e1 at the middle of its feed edge.
Dimensions: config/cells.yaml (tags there).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from .common import add_region, layer, params, path_polygon, region
from .wg import Pen, var_width_polygon


def _box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _rounded_box(x0: float, y0: float, x1: float, y1: float, r: float, n: int = 8) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def mzi_guide(top: bool) -> tuple[np.ndarray, float]:
    """Centre line of the upper (top) or lower guide of the 1x2 cell, west port to east port, and its minimum bend
    radius."""
    p = params("mzi")
    x = params("xsection")
    w = float(x["rib_width"])
    px, dy, fl = float(p["port_x"]), float(p["port_dy"]), float(p["fork_len"])
    ce, ax, ady = float(p["couple_end"]), float(p["arm_x"]), float(p["arm_dy"])
    c = float(p["gap"]) / 2 + w / 2  # coupled-guide centre offset
    s = 1.0 if top else -1.0
    pen = Pen(-px, s * dy, 0.0)
    pen.sbend(fl, s * (c - dy))
    pen.straight((px - fl) - ce)
    pen.sbend(ce - ax, s * (ady - c))
    pen.straight(2 * ax)
    pen.sbend(ce - ax, s * (c - ady))
    pen.straight((px - fl) - ce)
    pen.sbend(fl, s * (dy - c))
    P = pen.array()
    P[-1] = (px, s * dy)
    return P, pen.rmin


@gf.cell(check_ports=False)
def mzi_1x2() -> gf.Component:
    p = params("mzi")
    x = params("xsection")
    t = params("trench")
    wn = params("windows")
    w = float(x["rib_width"])
    c = gf.Component()
    polys, rmin = [], math.inf
    for top in (True, False):
        P, r = mzi_guide(top)
        rmin = min(rmin, r)
        polys.append(path_polygon([tuple(q) for q in P], w))
    core = region(polys)
    add_region(c, core, "WG")
    # shallow-etch slab around each coupled section (both guides and the gap between them), clipped at its ends
    px, fl, ce = float(p["port_x"]), float(p["fork_len"]), float(p["couple_end"])
    yo = float(p["gap"]) / 2 + w + float(x["slab_margin"])
    slab = region([_box(-(px - fl), -yo, -ce, yo), _box(ce, -yo, px - fl, yo)])
    add_region(c, slab - core, "SHALLOW_ETCH")
    # substrate-removal outline: two rounded lobes meeting on the centre line
    hl, lh, cr = float(t["half_length"]), float(t["lobe_height"]), float(t["corner_radius"])
    add_region(c, region([_rounded_box(-hl, 0.0, hl, lh, cr), _rounded_box(-hl, -lh, hl, 0.0, cr)]), "UNDERCUT")
    # trench windows: cols x rows in each lobe
    n, pit, ww, wh = int(wn["cols"]), float(wn["pitch_x"]), float(wn["width"]), float(wn["height"])
    win = []
    for i in range(n):
        xc = (i - (n - 1) / 2) * pit
        for yc in wn["rows_y"]:
            for sgn in (1, -1):
                win.append(_box(xc - ww / 2, sgn * float(yc) - wh / 2, xc + ww / 2, sgn * float(yc) + wh / 2))
    add_region(c, region(win), "DEEP_TRENCH")
    dy = float(p["port_dy"])
    for name, (sx, sy) in (("o1", (-1, -1)), ("o2", (-1, 1)), ("o3", (1, 1)), ("o4", (1, -1))):
        c.add_port(name, center=(sx * px, sy * dy), width=w, orientation=0 if sx > 0 else 180, layer=layer("WG"))
    c.info["min_bend_radius"] = round(float(rmin), 4)
    return c


@gf.cell(check_ports=False)
def heater_tin(lower: bool = False) -> gf.Component:
    h = params("heater")
    s = -1.0 if lower else 1.0
    y0, y1 = (float(v) for v in h["bar_y"])
    bl, cx, cy = float(h["bar_half_length"]), float(h["contact_x"]), float(h["contact_y"])
    th, v, m = float(h["tab_half"]), float(h["via"]), float(h["m2_tab"])
    ytop = cy + v / 2 + 0.5
    shapes = [_box(-bl, y0, bl, y1), _box(-cx - th, y0, -cx + th, ytop), _box(cx - th, y0, cx + th, ytop)]
    shapes = [[(px_, s * py) for px_, py in sh] for sh in shapes]
    c = gf.Component()
    add_region(c, region(shapes), "HEATER")
    add_region(c, region([_box(sx * cx - v / 2, s * cy - v / 2, sx * cx + v / 2, s * cy + v / 2) for sx in (-1, 1)]),
               "VIA1")
    add_region(c, region([_box(sx * cx - m / 2, s * cy - m / 2, sx * cx + m / 2, s * cy + m / 2) for sx in (-1, 1)]),
               "M2")
    for name, sx in (("e1", -1), ("e2", 1)):
        c.add_port(name, center=(sx * cx, s * cy), width=m, orientation=180 if sx < 0 else 0, layer=layer("M2"),
                   port_type="electrical")
    return c


@gf.cell(check_ports=False)
def crossing_ridge() -> gf.Component:
    x = params("xsection")
    hw = float(x["ridge_width"]) / 2
    a = float(params("crossing")["half"])
    c = gf.Component()
    core = region([_box(-a, -hw, a, hw), _box(-hw, -a, hw, a)])
    add_region(c, core, "WG")
    add_region(c, region([_box(-a, -a, a, a)]) - core, "SHALLOW_ETCH")
    for name, (px_, py), ori in (("o1", (-a, 0), 180), ("o2", (0, a), 90), ("o3", (a, 0), 0), ("o4", (0, -a), 270)):
        c.add_port(name, center=(px_, py), width=2 * hw, orientation=ori, layer=layer("WG"))
    return c


def _profile(w0: float, w1: float, d: np.ndarray, T: float, L: float) -> np.ndarray:
    """Width at distance d from the narrow end of a transition of length T: w0 at d = 0, w1 at d = T, fastest widening
    at the narrow end (decay length L) [measured: cells.yaml taper.profile_l]."""
    e = (np.exp(-d / L) - math.exp(-T / L)) / (1.0 - math.exp(-T / L))
    return w1 - (w1 - w0) * e


@gf.cell(check_ports=False)
def taper_ridge_rib(length: float) -> gf.Component:
    x = params("xsection")
    tp = params("taper")
    n, L = int(tp["samples"]), float(tp["profile_l"])
    wr, wd, m = float(x["rib_width"]), float(x["ridge_width"]), float(x["slab_margin"])
    d = np.linspace(0.0, 1.0, n + 1) * length
    P = np.column_stack([d, np.zeros_like(d)])
    core = region([var_width_polygon(P, _profile(wr, wd, d, length, L))])
    outer = region([var_width_polygon(P, _profile(wr, wd + 2 * m, d, length, L))])
    c = gf.Component()
    add_region(c, core, "WG")
    add_region(c, outer - core, "SHALLOW_ETCH")
    c.add_port("o1", center=(0.0, 0.0), width=wr, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(round(length, 3), 0.0), width=wd, orientation=0, layer=layer("WG"))
    return c


@gf.cell(check_ports=False)
def edge_coupler() -> gf.Component:
    p = params("coupler")
    w = float(params("xsection")["rib_width"])
    L, wt, lt = float(p["length"]), float(p["tip_width"]), float(p["tip_length"])
    c = gf.Component()
    core = [(0.0, -wt / 2), (lt, -w / 2), (L, -w / 2), (L, w / 2), (lt, w / 2), (0.0, wt / 2)]
    add_region(c, region([core]), "WG")
    x0, x1 = (float(v) for v in p["open_x"])
    hw = float(p["open_half_width"])
    add_region(c, region([_box(x0, -hw, x1, hw)]), "CANTILEVER")
    c.add_port("o1", center=(L, 0.0), width=w, orientation=0, layer=layer("WG"))
    return c


@gf.cell(check_ports=False)
def pad(w: float, h: float, side: str) -> gf.Component:
    """Probe pad w x h um centred at the origin; e1 at the middle of the `side` edge (s: south, w: west), facing out."""
    ins = float(params("pads")["open_inset"])
    c = gf.Component()
    add_region(c, region([_box(-w / 2, -h / 2, w / 2, h / 2)]), "M2")
    add_region(c, region([_box(-w / 2 + ins, -h / 2 + ins, w / 2 - ins, h / 2 - ins)]), "PADOPEN")
    if side == "s":
        c.add_port("e1", center=(0.0, -h / 2), width=2.0, orientation=270, layer=layer("M2"), port_type="electrical")
    elif side == "w":
        c.add_port("e1", center=(-w / 2, 0.0), width=2.0, orientation=180, layer=layer("M2"), port_type="electrical")
    else:
        raise ValueError(side)
    return c
