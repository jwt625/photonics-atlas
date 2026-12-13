"""Slab star coupler (free-propagation region) with tapered array ports and tapered I/O ports plus curved I/O guides
(Gehl et al. 2017, p.3 Fig. 1(c): eleven input waveguides at the bottom, 35 output waveguides at the top).

Dimensions from inset (c) (config/cells.yaml star): slab length, array and I/O pitches, taper band; Rowland
geometry and taper width [assumed]. Local frame: centre of the array face at the origin, array side facing north.
  array face   arc of radius L centred on the focal point F = (0, -L); array port m at angle
               alpha_m = (m - (n - 1) / 2) d_a / L from north, ports facing radially outward, left to right
  I/O face     ports on the Rowland circle (radius L / 2, through F), each aimed at the array-face centre,
               taper, then an Euler-bent guide that flares outwards and turns parallel (south) at the measured pitch
               [measured: inset (c)] (plan.star_geometry); the guide ends are open ports (routes to the facets withheld)
Ports: oa01 .. oa35 array (left to right), oi01 .. oi11 I/O (left to right).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from ..plan import star_geometry
from .common import add_region, layer, params, path_polygon, region


def _taper(p0: np.ndarray, u: np.ndarray, length: float, w0: float, w1: float, back: float = 0.1) -> list:
    """Trapezoid from p0 (width w0) along u for `length` (width w1); starts `back` um inside the slab."""
    n = np.array([-u[1], u[0]])
    a = p0 - back * u
    b = p0 + length * u
    return [tuple(a + n * w0 / 2), tuple(b + n * w1 / 2), tuple(b - n * w1 / 2), tuple(a - n * w0 / 2)]


@gf.cell
def star_coupler() -> gf.Component:
    p, wg = params("star"), params("waveguide")
    n_array, n_io = int(p["n_array"]), int(p["n_io"])
    L, d_a, d_io = float(p["slab_length_um"]), float(p["array_pitch_um"]), float(p["io_pitch_um"])
    tl, tw, w = float(p["taper_length_um"]), float(p["taper_width_um"]), float(wg["width_um"])
    c = gf.Component()
    F = np.array([0.0, -L])
    alphas = [(m - (n_array - 1) / 2) * d_a / L for m in range(n_array)]
    rc = F + np.array([0.0, L / 2])
    gammas = [(q - (n_io - 1) / 2) * d_io / (L / 2) for q in range(n_io)]
    am = max(abs(a) for a in alphas) + tw / L
    gm = max(abs(g) for g in gammas) + 2 * tw / (L / 2)
    top = [tuple(F + L * np.array([math.sin(a), math.cos(a)])) for a in np.linspace(-am, am, 121)]
    bot = [tuple(rc + (L / 2) * np.array([math.sin(g), -math.cos(g)])) for g in np.linspace(gm, -gm, 61)]
    polys = [top + bot]
    ports = []
    for m, a in enumerate(alphas, start=1):
        u = np.array([math.sin(a), math.cos(a)])
        p0 = F + L * u
        polys.append(_taper(p0, u, tl, tw, w))
        ports.append((f"oa{m:02d}", p0 + tl * u, math.degrees(math.atan2(u[1], u[0]))))
    _arr, io = star_geometry(p, wg)
    r_io = min(r for _C, r in io)
    for q, g in enumerate(gammas, start=1):
        p0 = rc + (L / 2) * np.array([math.sin(g), -math.cos(g)])
        u = p0 / np.hypot(*p0)
        polys.append(_taper(p0, u, tl, tw, w))
        C = np.asarray(io[q - 1][0], float)
        C = np.vstack([C[0] - 0.005 * u, C[1:]])        # 5 nm into the taper end: the angled seam merges
        polys.append(path_polygon(C, w))
        ports.append((f"oi{q:02d}", C[-1], 270.0))
    add_region(c, region(polys), "WG")
    for nm, xy, ang in ports:
        c.add_port(nm, center=(float(xy[0]), float(xy[1])), width=w, orientation=ang % 360, layer=layer("WG"))
    c.info["slab_length_um"] = L
    if math.isfinite(r_io):
        c.info["min_bend_radius"] = round(float(r_io), 3)
    return c
