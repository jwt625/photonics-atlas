"""Slab star coupler (free-propagation region) with tapered array ports and tapered I/O ports plus straight stubs.

The paper names two star couplers (p.2 Fig. 2); the picture shows only the two funnel necks where the arm bundles
converge, so the slab geometry is assumed (config/awg.yaml star_couplers, all [assumed] except the array pitch, an
[estimate] from the neck width). Local frame: centre of the array face at the origin, array side facing north.
  array face   arc of radius L centred on the focal point F = (0, -L); array port m at angle
               alpha_m = (m - (n - 1) / 2) d_a / L from north, ports facing radially outward, left to right
  I/O face     ports on the Rowland circle (radius L / 2, through F), each aimed at the array-face centre,
               taper then straight stub; the stub ends are open ports (route to the facet / photodiodes withheld)
Ports: io_first=True -> o1..o<n_io> I/O, then the array ports; io_first=False -> array ports first.
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np


def _taper(p0: np.ndarray, u: np.ndarray, length: float, w0: float, w1: float, back: float = 0.1) -> np.ndarray:
    """Trapezoid from p0 (width w0) along u for `length` (width w1); starts `back` um inside the slab."""
    n = np.array([-u[1], u[0]])
    a = p0 - back * u
    b = p0 + length * u
    return np.array([a + n * w0 / 2, b + n * w1 / 2, b - n * w1 / 2, a - n * w0 / 2])


def star_coupler(name: str, n_array: int, n_io: int, array_pitch: float, io_pitch: float, slab_length: float,
                 taper_length: float, taper_width: float, wg_width: float, io_stub: float,
                 layer: tuple[int, int], io_first: bool) -> gf.Component:
    c = gf.Component(name=name)
    L = slab_length
    F = np.array([0.0, -L])
    alphas = [(m - (n_array - 1) / 2) * array_pitch / L for m in range(n_array)]
    rc = F + np.array([0.0, L / 2])
    gammas = [(q - (n_io - 1) / 2) * io_pitch / (L / 2) for q in range(n_io)]
    # slab outline: array arc (left -> right), then Rowland arc (right -> left)
    am = max(abs(a) for a in alphas) + taper_width / L
    gm = (max(abs(g) for g in gammas) if gammas else 0.0) + 2 * taper_width / (L / 2)
    top = [F + L * np.array([math.sin(a), math.cos(a)]) for a in np.linspace(-am, am, 181)]
    bot = [rc + (L / 2) * np.array([math.sin(g), -math.cos(g)]) for g in np.linspace(gm, -gm, 61)]
    c.add_polygon(np.round(np.array(top + bot), 4), layer=layer)
    array_ports, io_ports = [], []
    for a in alphas:
        u = np.array([math.sin(a), math.cos(a)])
        p0 = F + L * u
        c.add_polygon(np.round(_taper(p0, u, taper_length, taper_width, wg_width), 4), layer=layer)
        array_ports.append((p0 + taper_length * u, math.degrees(math.atan2(u[1], u[0]))))
    for g in gammas:
        p0 = rc + (L / 2) * np.array([math.sin(g), -math.cos(g)])
        u = p0 / np.hypot(*p0)                      # away from the array-face centre
        c.add_polygon(np.round(_taper(p0, u, taper_length, taper_width, wg_width), 4), layer=layer)
        s0 = p0 + taper_length * u
        c.add_polygon(np.round(_taper(s0, u, io_stub, wg_width, wg_width, back=0.0), 4), layer=layer)
        io_ports.append((s0 + io_stub * u, math.degrees(math.atan2(u[1], u[0]))))
    order = io_ports + array_ports if io_first else array_ports + io_ports
    for i, (xy, ang) in enumerate(order, start=1):
        c.add_port(f"o{i}", center=(round(float(xy[0]), 4), round(float(xy[1]), 4)), width=wg_width,
                   orientation=ang % 360, layer=layer, port_type="optical")
    c.info["slab_length_um"] = L
    c.info["array_pitch_um"] = array_pitch
    c.info["n_array"] = n_array
    c.info["n_io"] = n_io
    return c
