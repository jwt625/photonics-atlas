"""Unit cells of the Ikeda et al. 2 x 2 16-ch wavelength-selective switch (Opt. Express 28, 26861 (2020)).

  cdc_PN<period>  contra-directional coupler (Fig. 1 p.2, Table 1 p.3): bus guide W1 (y = 0) and drop guide W2 below
                  it (centre offset W1 / 2 + G + W2 / 2), both with sidewall gratings of period `period` nm on both
                  sidewalls, the two sidewalls of a guide pi out of phase (the guide's centre line steps by the depth,
                  its width stays constant) [paper: p.2], Gaussian-apodized depth; the grating spans the drop guide
                  x 0..L, whole periods centred in it. The bus runs on past both grating ends (bus_ext) and tapers to
                  the routing width. Ports (gdsfactory order): o1 drop west (x 0), o2 bus west, o3 bus east, o4 drop
                  east (x L); o2-o3 and o1-o4 are separate core pieces. The lower coupler of a cell is this cell
                  mirrored about its bus. The grating is inserted as polygons of `chunk_periods` periods each, not
                  merged (one merged outline of a 485 um grating exceeds the GDSII vertex limit).
  mz_switch       2 x 2 MZ switch of one cell (Fig. 1 p.2), in the cell frame (x from the C-DC west end, y = 0 on the
                  switch centre line): two guides, each from its west port down into the west directional coupler,
                  up into its arm, down into the east coupler and up to its east port; Euler corners. o1 west-bottom,
                  o2 west-top, o3 east-top, o4 east-bottom; o2-o3 and o1-o4 are separate core pieces.
  heater_mz       micro-heater of one arm (Fig. 1 p.2): HEATER bar along the arm between two contact pads (M2), two
                  VIA1 bars in each pad on a HEATER landing; e1 west pad, e2 east pad. Drawn in the cell frame along
                  x, centred on its arm (y = 0).
  polarizer_dc    directional-coupler polarizer (Fig. 2 p.3): straight through guide from the photograph edge (x 0)
                  to its east port, with two tap guides below it (stage 1 with a straight diagonal dump leg at both
                  ends, stage 2 with a leg at its west end and a tapered east end); each leg ends in a taper. o1 west,
                  o2 east.
  strip_m2_c<k>   wide M2 column strip over the shared heater contact pads, from the photograph bottom edge to the
                  top edge or to the north edge of the row-1 pads; e1 at its bottom end (all six leave the picture
                  there).
  lead_m2_<id>    one heater lead (or the line above strip 2) on M2, axis-aligned rectangles in absolute coordinates:
                  the vertical run from the photograph top edge, the turn along an inner guide and the part on the
                  guide; e1 at the contact pad, e2 at the far end (the top edge, or the end of an inner-guide segment).
Dimensions: config/cells.yaml and config/placement.yaml (tags there).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg

from . import euler
from .common import add_region, layer, params, path_polygon, region
from .wg import arc_length, var_width_polygon


def _box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _insert_raw(c: gf.Component, polys: list[list[tuple[float, float]]], layer_name: str) -> None:
    """Insert polygons as they are (no merge): abutting grating chunks stay separate GDS polygons."""
    li = c.kcl.layer(*layer(layer_name))
    for p in polys:
        c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in p]).to_itype(gf.kcl.dbu))


def _grating_chunks(z0: float, n: int, period: float, yc: float, w: float, depth: np.ndarray,
                    chunk: int) -> list[list[tuple[float, float]]]:
    """Polygons of a sidewall grating of n periods from z0: centre line yc, width w, step amplitude depth[k] / 2 in
    period k (first half up, second half down), both sidewalls in step (pi phase shift between them). Chunk
    boundaries fall a quarter period into a tooth, so no step lies on a boundary."""
    out = []
    edges = list(range(0, n, chunk)) + [n]
    for a, b in zip(edges[:-1], edges[1:], strict=True):
        za = z0 + a * period + (period / 4 if a > 0 else 0.0)
        zb = z0 + b * period + (period / 4 if b < n else 0.0)
        top: list[tuple[float, float]] = []
        for k in range(a, min(b + 1, n)):
            h = float(depth[k]) / 2
            zs, zm, ze = z0 + k * period, z0 + (k + 0.5) * period, z0 + (k + 1) * period
            segs = [(max(zs, za), min(zm, zb), +h), (max(zm, za), min(ze, zb), -h)]
            for s0, s1, dy in segs:
                if s1 - s0 > 1e-9:
                    top.append((s0, dy))
                    top.append((s1, dy))
        up = [(z, yc + w / 2 + dy) for z, dy in top]
        dn = [(z, yc - w / 2 + dy) for z, dy in top]
        out.append(up + dn[::-1])
    return out


@gf.cell(check_ports=False)
def cdc(period_nm: int) -> gf.Component:
    d = params("cdc")
    w = float(params("xsection")["width"])
    L = float(params("cell")["cdc_length"])
    w1, w2, gap = float(d["w_bus"]), float(d["w_drop"]), float(d["gap"])
    dw1, dw2, a_ap = float(d["dw_bus"]), float(d["dw_drop"]), float(d["apod_a"])
    tp, ext, chunk = float(d["taper"]), float(d["bus_ext"]), int(d["chunk_periods"])
    lam = period_nm / 1000.0
    n = int(math.floor(L / lam + 1e-9))
    g0 = (L - n * lam) / 2
    zc = g0 + (np.arange(n) + 0.5) * lam
    ap = np.exp(-a_ap * ((zc - L / 2) / (n * lam)) ** 2)
    yd = -(w1 / 2 + gap + w2 / 2)
    c = gf.Component()
    polys = _grating_chunks(g0, n, lam, 0.0, w1, dw1 * ap, chunk)
    polys += _grating_chunks(g0, n, lam, yd, w2, dw2 * ap, chunk)
    xo = ext + tp
    bus_w = [(-xo, -w / 2), (-ext, -w1 / 2), (g0, -w1 / 2), (g0, w1 / 2), (-ext, w1 / 2), (-xo, w / 2)]
    bus_e = [(L - g0, -w1 / 2), (L + ext, -w1 / 2), (L + xo, -w / 2), (L + xo, w / 2), (L + ext, w1 / 2),
             (L - g0, w1 / 2)]
    polys += [bus_w, bus_e]
    if g0 > 5e-4:
        polys += [_box(0.0, yd - w2 / 2, g0, yd + w2 / 2), _box(L - g0, yd - w2 / 2, L, yd + w2 / 2)]
    _insert_raw(c, polys, "WG")
    yd = round(yd, 3)
    for name, x, y, ori, wd in (("o1", 0.0, yd, 180, w2), ("o2", -xo, 0.0, 180, w), ("o3", L + xo, 0.0, 0, w),
                                ("o4", L, yd, 0, w2)):
        c.add_port(name, center=(round(x, 3), y), width=round(wd, 3), orientation=ori, layer=layer("WG"))
    c.info["periods"] = n
    c.info["grating_length_um"] = round(n * lam, 4)
    return c


def mz_guide(top: bool) -> tuple[np.ndarray, float]:
    """Centre line of the upper (top) or lower guide of the MZ switch, west port to east port, in the cell frame."""
    ce = params("cell")
    x = params("xsection")
    w, R = float(x["width"]), float(x["bend_rmin"])
    yi = float(ce["inner_dy"])
    yc = float(params("mz")["dc_gap"]) / 2 + w / 2
    s = 1.0 if top else -1.0
    xs = [float(ce[k]) for k in ("mz_port_west_x", "route_west_x", "mz_west_x", "mz_east_x", "route_east_x",
                                 "mz_port_east_x")]
    pts = [(xs[0], yi), (xs[1], yi), (xs[1], yc), (xs[2], yc), (xs[2], yi), (xs[3], yi), (xs[3], yc), (xs[4], yc),
           (xs[4], yi), (xs[5], yi)]
    P = euler.smooth(np.array([(px, s * py) for px, py in pts]), [R] * 8)
    P[0], P[-1] = (xs[0], s * yi), (xs[5], s * yi)
    return P, R


@gf.cell(check_ports=False)
def mz_switch() -> gf.Component:
    ce = params("cell")
    w = float(params("xsection")["width"])
    c = gf.Component()
    polys, rmin = [], math.inf
    for top in (True, False):
        P, r = mz_guide(top)
        rmin = min(rmin, r)
        polys.append(path_polygon([tuple(q) for q in P], w))
    add_region(c, region(polys), "WG")
    yi = float(ce["inner_dy"])
    xw, xe = float(ce["mz_port_west_x"]), float(ce["mz_port_east_x"])
    for name, x, y, ori in (("o1", xw, -yi, 180), ("o2", xw, yi, 180), ("o3", xe, yi, 0), ("o4", xe, -yi, 0)):
        c.add_port(name, center=(x, y), width=w, orientation=ori, layer=layer("WG"))
    c.info["min_bend_radius"] = round(float(rmin), 4)
    return c


@gf.cell(check_ports=False)
def heater_mz() -> gf.Component:
    h = params("heater")
    x0, x1 = (float(v) for v in h["pad_x"])
    hw, pw, ph = float(h["width"]) / 2, float(h["pad_w"]), float(h["pad_h"])
    vdx, vw, vh = float(h["via_dx"]), float(h["via_w"]), float(h["via_h"])
    land_x, land_y = vdx + vw / 2 + 1.0, vh / 2 + 1.0  # [assumed] HEATER landing 1 um around the two contact bars
    c = gf.Component()
    heat = [_box(x0, -hw, x1, hw)] + [_box(px - land_x, -land_y, px + land_x, land_y) for px in (x0, x1)]
    add_region(c, region(heat), "HEATER")
    vias = [_box(px + sx * vdx - vw / 2, -vh / 2, px + sx * vdx + vw / 2, vh / 2) for px in (x0, x1) for sx in (-1, 1)]
    add_region(c, region(vias), "VIA1")
    add_region(c, region([_box(px - pw / 2, -ph / 2, px + pw / 2, ph / 2) for px in (x0, x1)]), "M2")
    for name, px, ori in (("e1", x0, 180), ("e2", x1, 0)):
        c.add_port(name, center=(px, 0.0), width=round(ph, 3), orientation=ori, layer=layer("M2"),
                   port_type="electrical")
    return c


def _tap(pts: list[tuple[float, float]], R: float, w: float, tip: float, taper_start: float, taper_end: float,
         ) -> list[tuple[float, float]]:
    """Outline of a tap guide along the polyline pts (Euler corners of radius R), width w, tapering linearly to `tip`
    over `taper_start` um from its first point and `taper_end` um before its last (0: no taper)."""
    P = euler.smooth(np.array(pts, float), [R] * (len(pts) - 2))
    s = arc_length(P)
    S = float(s[-1])
    wd = np.full(len(P), w)
    if taper_start > 0:
        wd = np.minimum(wd, tip + (w - tip) * np.clip(s / taper_start, 0, 1))
    if taper_end > 0:
        wd = np.minimum(wd, tip + (w - tip) * np.clip((S - s) / taper_end, 0, 1))
    return var_width_polygon(P, wd)


@gf.cell(check_ports=False)
def polarizer_dc() -> gf.Component:
    pp = params("polarizer")
    pl = chipcfg.active().load("placement.yaml")["polarizer"]
    s = chipcfg.active().um_per_px()
    w = float(params("xsection")["width"])
    wt, gap, tip, R = float(pp["width"]), float(pp["gap"]), float(pp["tip"]), float(pp["leg_rmin"])
    lt, et = float(pp["leg_taper"]), float(pp["end_taper"])
    x0 = float(pl["west_x"])

    def X(px: float) -> float:
        return (float(px) - x0) * s

    yc = -(w / 2 + gap + wt / 2)

    def leg(top_x: float, end_x: float, end_dy: float) -> list[tuple[float, float]]:
        """Tip and top of one straight dump leg (from its tip up to the coupled line)."""
        return [(X(end_x), yc - float(end_dy) * s), (X(top_x), yc)]

    (l1, l2), l3 = pl["stage1_legs"], pl["stage2_leg"]
    t1 = leg(*l1) + leg(*l2)[::-1]
    t2 = leg(*l3) + [(X(float(pl["stage2_end_x"])), yc)]
    Lp = round(X(float(pl["port_x"])), 3)
    c = gf.Component()
    polys = [path_polygon([(0.0, 0.0), (Lp, 0.0)], w), _tap(t1, R, wt, tip, lt, lt), _tap(t2, R, wt, tip, lt, et)]
    add_region(c, region(polys), "WG")
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(Lp, 0.0), width=w, orientation=0, layer=layer("WG"))
    c.info["min_bend_radius"] = R
    return c


def strip_m2(name: str, x0: float, y0: float, x1: float, y1: float) -> gf.Component:
    """One strip at absolute coordinates (each strip is its own cell, named by its column); e1 at the bottom end."""
    c = gf.Component(name=name)
    add_region(c, region([_box(x0, y0, x1, y1)]), "M2")
    c.add_port("e1", center=(round((x0 + x1) / 2, 3), y0), width=2 * int((x1 - x0) * 500) / 1000, orientation=270,
               layer=layer("M2"), port_type="electrical")
    return c


def lead_m2(name: str, rects: tuple[tuple[float, float, float, float], ...],
            ports: tuple[tuple[float, float, float, float], ...]) -> gf.Component:
    """One lead at absolute coordinates: the union of axis-aligned rectangles (x0, y0, x1, y1) on M2; ports e1, e2, ...
    as (x, y, width, orientation)."""
    c = gf.Component(name=name)
    add_region(c, region([_box(*r) for r in rects]), "M2")
    for i, (x, y, w, ori) in enumerate(ports, start=1):
        c.add_port(f"e{i}", center=(x, y), width=w, orientation=ori, layer=layer("M2"), port_type="electrical")
    return c
