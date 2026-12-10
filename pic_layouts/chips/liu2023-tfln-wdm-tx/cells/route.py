"""Waveguide routes: straight segments and circular arcs of one radius, with optional end tapers, one polygon.

Routing width, taper length and arc step: config/cells.yaml routing ([assumed]); radius from the picture
(config/placement.yaml, [measured]). A route is described by a start point, a start heading and a list of segments
("s", length) or ("a", angle_deg; + = left / counter-clockwise). Tapers: `taper_start` / `taper_end` =
(width_at_end, shift) where the route end has that width and its centre is shifted by `shift` to the left of the
travel direction (an asymmetric taper keeps one edge straight). The taper occupies the first / last
`taper_length` of the route, which must be straight there.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf

from .common import add_region, layer, params, path_polygon, region


def centreline(start: tuple[float, float], heading: float, segs: Sequence[tuple[str, float]], radius: float,
               step_deg: float) -> tuple[list[tuple[float, float]], float]:
    x, y = start
    h = heading
    pts = [(x, y)]
    for kind, v in segs:
        if kind == "s":
            x += v * math.cos(math.radians(h))
            y += v * math.sin(math.radians(h))
            pts.append((x, y))
        elif kind == "a":
            sgn = 1.0 if v > 0 else -1.0
            cx = x + radius * math.cos(math.radians(h + 90 * sgn))
            cy = y + radius * math.sin(math.radians(h + 90 * sgn))
            n = max(2, int(math.ceil(abs(v) / step_deg)))
            a0 = math.radians(h - 90 * sgn)
            for k in range(1, n + 1):
                a = a0 + math.radians(v) * k / n
                pts.append((cx + radius * math.cos(a), cy + radius * math.sin(a)))
            h += v
            x, y = pts[-1]
        else:
            raise ValueError(f"segment kind {kind!r}")
    return pts, h


def _taper_poly(p0: tuple[float, float], p1: tuple[float, float], w0: float, s0: float, w1: float, s1: float):
    """Trapezoid from p0 (width w0, centre shifted s0 left) to p1 (width w1, shift s1)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(dx, dy)
    nx, ny = -dy / ln, dx / ln  # left normal
    def edge(p, w, s, side):
        return (p[0] + nx * (s + side * w / 2), p[1] + ny * (s + side * w / 2))
    return [edge(p0, w0, s0, -1), edge(p1, w1, s1, -1), edge(p1, w1, s1, 1), edge(p0, w0, s0, 1)]


def _cut(pts: list[tuple[float, float]], d: float, from_start: bool) -> tuple[list[tuple[float, float]], tuple]:
    """Split off a straight piece of length d at one end: (remaining polyline, (end point, inner point))."""
    if from_start:
        a, b = pts[0], pts[1]
    else:
        a, b = pts[-1], pts[-2]
    ln = math.hypot(b[0] - a[0], b[1] - a[1])
    if ln < d - 1e-6:
        raise ValueError("taper needs a straight end segment at least taper_length long")
    q = (a[0] + (b[0] - a[0]) * d / ln, a[1] + (b[1] - a[1]) * d / ln)
    rest = [q] + pts[1:] if from_start else pts[:-1] + [q]
    return rest, (a, q)


@gf.cell
def route(start: tuple[float, float], heading: float, segs: tuple[tuple[str, float], ...], radius: float,
          taper_start: tuple[float, float] | None = None, taper_end: tuple[float, float] | None = None,
          width: float | None = None) -> gf.Component:
    r = params("routing")
    w, lt = float(width if width is not None else r["width"]), float(r["taper_length"])
    pts, h_end = centreline(start, heading, segs, radius, float(r["angular_step_deg"]))
    polys = []
    p_start, w_start, s_start = pts[0], w, 0.0
    p_end, w_end, s_end = pts[-1], w, 0.0
    if taper_start:
        pts, (a, q) = _cut(pts, lt, True)
        w_start, s_start = taper_start
        polys.append(_taper_poly(a, q, w_start, s_start, w, 0.0))
    if taper_end:
        pts, (a, q) = _cut(pts, lt, False)
        w_end, s_end = taper_end
        polys.append(_taper_poly(q, a, w, 0.0, w_end, s_end))
    polys.append(path_polygon(pts, w))
    c = gf.Component()
    add_region(c, region(polys), "WG")
    h0 = math.radians(heading)
    h1 = math.radians(h_end)
    c0 = (p_start[0] - math.sin(h0) * s_start, p_start[1] + math.cos(h0) * s_start)
    c1 = (p_end[0] - math.sin(h1) * s_end, p_end[1] + math.cos(h1) * s_end)
    c.add_port("o1", center=c0, width=w_start, orientation=(heading + 180) % 360, layer=layer("WG"))
    c.add_port("o2", center=c1, width=w_end, orientation=h_end % 360, layer=layer("WG"))
    if any(k == "a" for k, _ in segs):
        c.info["radius"] = radius
    return c
