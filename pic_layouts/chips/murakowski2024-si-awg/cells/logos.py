"""The four logos on the die (NASA, Phase Sensitive Innovations, Sandia National Laboratories, JPL), rebuilt shape by
shape from config/logos.yaml (image px of Fig. 8): circles, rounded rectangles, block letters, a tapered vector and a
smooth wave, composed with shapely and converted to um by the picture frame. No pixel or edge tracing.
Cells are drawn in absolute die coordinates (instance at the origin)."""

from __future__ import annotations

from collections.abc import Callable

import gdsfactory as gf
import klayout.db as kdb
import numpy as np
from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import unary_union

PxToUm = Callable[[float, float], tuple[float, float]]


def _rrect(x: list[float], y: list[float], corner: float) -> Polygon:
    b = box(x[0], y[0], x[1], y[1])
    return b.buffer(-corner, join_style="round").buffer(corner, join_style="round") if corner > 0 else b


def _letters(spec: dict) -> Polygon:
    y0, y1 = spec["y"]                      # image y down: y0 top, y1 baseline
    st = spec["stroke"]
    shapes = []
    for i, (x0, x1) in enumerate(spec["boxes"]):
        xm = 0.5 * (x0 + x1)
        if i == 0:                          # N
            shapes += [box(x0, y0, x0 + st, y1), box(x1 - st, y0, x1, y1),
                       Polygon([(x0, y0), (x0 + st * 1.4, y0), (x1, y1), (x1 - st * 1.4, y1)])]
        elif i == 2:                        # S: one stroke along two stacked elliptical arcs (insignia lettering)
            # Upper bowl from the upper-right terminal over the top to the middle, lower bowl from the middle round
            # the right side to the lower-left terminal. The earlier block S (three bars and two half-height
            # verticals) closed its 4.75 px lower-left gap at preview scale and read as G.
            rx, ry = (x1 - x0 - st) / 2, (y1 - y0 - st) / 4
            cu, cl = y0 + st / 2 + ry, y1 - st / 2 - ry
            up = [(xm + rx * np.cos(t), cu - ry * np.sin(t)) for t in np.radians(np.linspace(25, 270, 50))]
            lo = [(xm + rx * np.cos(t), cl - ry * np.sin(t)) for t in np.radians(np.linspace(90, -155, 50))]
            shapes += [LineString(up + lo[1:]).buffer(st / 2, cap_style="flat", join_style="round")]
        else:                               # A with crossbar
            leg = LineString([(x0 + st / 2, y1), (xm, y0 + st / 2), (x1 - st / 2, y1)]).buffer(
                st / 2, cap_style="flat", join_style="mitre")
            shapes += [leg, box(x0 + 0.3 * (x1 - x0), y0 + 0.62 * (y1 - y0) - st / 3,
                                x1 - 0.3 * (x1 - x0), y0 + 0.62 * (y1 - y0) + st / 3)]
    return unary_union(shapes)


def _bezier_wedge(p0, c, p2, wmax: float, peak: float, n: int = 80) -> Polygon:
    p0, c, p2 = (np.asarray(v, float) for v in (p0, c, p2))
    t = np.linspace(0, 1, n)[:, None]
    pts = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * c + t ** 2 * p2
    d = 2 * (1 - t) * (c - p0) + 2 * t * (p2 - c)
    nrm = np.column_stack([-d[:, 1], d[:, 0]]) / np.hypot(d[:, 0], d[:, 1])[:, None]
    tt = t[:, 0]
    w = wmax * np.minimum(tt / peak, (1 - tt) / (1 - peak)) ** 0.7
    left, right = pts + nrm * (w / 2)[:, None], pts - nrm * (w / 2)[:, None]
    return Polygon(np.vstack([left, right[::-1]])).buffer(0)


def _catmull_rom(pts: list[list[float]], n: int = 12) -> np.ndarray:
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(p[-2])
    return np.array(out)


def shapes(cfg: dict) -> dict[str, dict[str, Polygon]]:
    """{logo: {layer name: geometry}} in image px; LOGO = cyan shapes, LOGO_ACCENT = green shapes (as pictured)."""
    n, ps, sa, jp = cfg["nasa"], cfg["psi"], cfg["sandia"], cfg["jpl"]
    disc = Point(*n["disc"]["centre"]).buffer(n["disc"]["radius"], 128)
    o = n["orbit"]
    ell = affinity.rotate(affinity.scale(Point(*o["centre"]).buffer(1.0, 128), o["semi_axes"][0], o["semi_axes"][1]),
                          -o["angle_deg"], origin=tuple(o["centre"]))
    ring = ell.exterior.buffer(o["stroke"] / 2)
    nasa_body = disc.difference(unary_union([_letters(n["letters"]), ring]))
    v = n["vector"]
    nasa_vec = _bezier_wedge(v["p0"], v["control"], v["p2"], v["max_width"], v["peak_at"])
    sq = ps["square"]
    psi_body = _rrect(sq["x"], sq["y"], sq["corner"])
    psi_wave = LineString(_catmull_rom(ps["wave"]["points"])).buffer(ps["wave"]["width"] / 2, cap_style="round")
    fo, fi = sa["frame"]["outer"], sa["frame"]["inner"]
    frame = _rrect(fo["x"], fo["y"], fo["corner"]).difference(_rrect(fi["x"], fi["y"], fi["corner"]))
    sandia = unary_union([frame] + [box(e["x"][0], e["y"][0], e["x"][1], e["y"][1]) for e in sa["emblem"]])
    pb = jp["P_bowl"]
    bowl = unary_union([_rrect(pb["x"], pb["y"], pb["corner"]),
                        box(pb["x"][0], pb["y"][0], 0.5 * (pb["x"][0] + pb["x"][1]), pb["y"][1])])
    bowl = bowl.difference(box(pb["hole"]["x"][0], pb["hole"]["y"][0], pb["hole"]["x"][1], pb["hole"]["y"][1]))
    jpl = unary_union([Polygon(jp["J"]), box(jp["P_stem"]["x"][0], jp["P_stem"]["y"][0], jp["P_stem"]["x"][1],
                                             jp["P_stem"]["y"][1]), bowl, Polygon(jp["L"])])
    return {"logo_nasa": {"LOGO": nasa_body, "LOGO_ACCENT": nasa_vec},
            "logo_psi": {"LOGO": psi_body, "LOGO_ACCENT": psi_wave},
            "logo_sandia": {"LOGO_ACCENT": sandia},
            "logo_jpl": {"LOGO_ACCENT": jpl}}


def _add(c: gf.Component, geom, layer: tuple[int, int], px_to_um: PxToUm) -> None:
    polys = list(geom.geoms) if isinstance(geom, MultiPolygon) else [geom]
    for p in polys:
        if p.is_empty:
            continue
        ext = [kdb.DPoint(*px_to_um(x, y)) for x, y in list(p.exterior.coords)[:-1]]
        dp = kdb.DPolygon(ext)
        for h in p.interiors:
            dp.insert_hole([kdb.DPoint(*px_to_um(x, y)) for x, y in list(h.coords)[:-1]])
        c.add_polygon(dp, layer=layer)


def logo_cells(cfg: dict, layers: dict[str, tuple[int, int]], px_to_um: PxToUm) -> dict[str, gf.Component]:
    out = {}
    for name, parts in shapes(cfg).items():
        c = gf.Component(name=name)
        for lname, geom in parts.items():
            _add(c, geom, layers[lname], px_to_um)
        b = unary_union(list(parts.values())).bounds
        c.info["bbox_px"] = [round(v, 1) for v in b]
        c.info["width_um"] = round((b[2] - b[0]) * abs(px_to_um(1, 0)[0] - px_to_um(0, 0)[0]), 1)
        out[name] = c
    return out
