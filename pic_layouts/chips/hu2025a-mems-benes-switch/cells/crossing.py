"""Varied-width MMI waveguide crossing of the connection shuffles (Supplementary Section 12, Fig. S16f-g, p.43).

Four identical arms, four-fold rotationally symmetric about the centre. Each arm is axisymmetric, defined by its
length L and the widths w1..w13 at 13 equidistant positions along it (w1 at the outer end, w13 at the centre), the
edges interpolated with cubic splines (paper). The arms point at 45, 135, 225 and 315 deg, as the crossings sit in
the lattice (the shuffle waveguides meet them at 45 deg, Fig. 4c / S16c).

Ports (gdsfactory numbering, counter-clockwise from the west-bottom): o1 south-west, o2 north-west, o3 north-east,
o4 south-east; light passes o2 <-> o4 and o1 <-> o3. The arm length is rounded so that each port centre sits on the
1 nm grid (5.740 -> 5.7403 um).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np
from scipy.interpolate import CubicSpline

from .common import add_band, add_region, band_margins, layer, params, region


@gf.cell(check_ports=False)
def crossing_varied_width() -> gf.Component:
    p = params("crossing")
    L = float(p["arm_length"])
    w = [float(v) for v in p["widths"]]
    if len(w) != 13:
        raise ValueError("crossing.widths: 13 values expected")
    d = round(L * math.cos(math.pi / 4), 3)  # port offset along x and y (grid)
    L = d / math.cos(math.pi / 4)
    z = np.linspace(L, 0.0, 13)  # w1 at the outer end (z = L), w13 at the centre (z = 0)
    cs = CubicSpline(z[::-1], np.array(w)[::-1])
    zz = np.linspace(0.0, L, 121)
    hw = cs(zz) / 2
    arm = np.vstack([np.column_stack([zz, hw]), np.column_stack([zz[::-1], -hw[::-1]])])
    polys = []
    for ang in (45, 135, 225, 315):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        R = np.array([[c, -s], [s, c]])
        polys.append([tuple(q) for q in arm @ R.T])
    comp = gf.Component()
    core = region(polys)
    add_region(comp, core, "WG")
    # shallow-etched trenches around the crossing, as beside the rib routing (Fig. 4c, 4d; Fig. S16c), flat at the
    # four port planes like the route cells' trenches: the isotropic sizing reaches tw past each port, where it
    # would etch the first tw of the abutting route cores (the guides then end short of the crossing in any viewer
    # that draws the etch over the core); the routes draw their own trenches from the port planes on.
    tw = round(float(params("xsection")["ridge_trench_width"]) / gf.kcl.dbu)
    a = d * 2  # port planes x +- y = +- 2d (each port centre (+-d, +-d) lies on one); the cell keeps the diamond
    inside = region([[(a, 0.0), (0.0, a), (-a, 0.0), (0.0, -a)]])
    add_region(comp, (core.sized(tw) - core) & inside, "SHALLOW_ETCH")
    m_in, m_out = (round(m / gf.kcl.dbu) for m in band_margins())  # unetched band up to the gold, same planes
    add_band(comp, (core.sized(m_out) - core.sized(m_in)) & inside)
    w1 = float(w[0])
    for name, (sx, sy) in (("o1", (-1, -1)), ("o2", (-1, 1)), ("o3", (1, 1)), ("o4", (1, -1))):
        ori = math.degrees(math.atan2(sy, sx)) % 360
        comp.add_port(name, center=(sx * d, sy * d), width=w1, orientation=ori, layer=layer("WG"))
    comp.info["arm_length_um"] = round(L, 4)
    return comp
