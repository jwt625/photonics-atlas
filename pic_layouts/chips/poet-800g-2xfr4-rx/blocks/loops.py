"""Loopback block `loops`: two waveguides side by side from the right die edge around a U-turn back to the right edge.

Members: loop1_ec_a, loop1_ec_b (edge coupler kind 1, bright stubs at both ends), loop1_wg (outer route);
loop2_ec_a, loop2_ec_b (kind 2: dashed stub at the top end; the bottom end is drawn the same, see netlist),
loop2_wg (inner route). Route (config/placement.yaml loops): straight from the top coupler, one Euler S-bend up to
the top run (sbend_x), straight, two 90 deg Euler corners at (x_c, top run) and (x_c, bottom) whose radii put the
joint of the two bends (the leftmost point) at y_left, straight to the bottom coupler. No ports leave the block.
"""

from __future__ import annotations

import gdsfactory as gf
import numpy as np

from ..cells import edge, euler
from ..cells.route import join, route_cell, sbend_points
from .plan import L, X, Y, raw


def loops_block() -> gf.Component:
    pl = raw()
    lp = pl["loops"]
    c = gf.Component(name="loops")
    x_ec = X(pl["ec_solid_x0"])
    length = X(pl["edge_x"]) - x_ec
    k90 = euler.enclosure(1.0, 90.0)
    s0, s1 = X(lp["sbend_x"][1]), X(lp["sbend_x"][0])
    for n, key, kind in ((1, "outer", "solid"), (2, "inner", "segmented")):
        g = lp[key]
        yt, yr, yb = Y(g["y_top_end"]), Y(g["y_top_run"]), Y(g["y_bottom"])
        xc, yl = X(g["x_c"]), Y(g["y_left"])
        if kind == "solid":
            ec = edge.ec_solid(round(length, 3), round(L(pl["ec_solid_width_px"]), 3))
        else:
            sx = pl["ec_segmented_x"]
            ec = edge.ec_segmented(round(length, 3), round(X(sx[0]) - x_ec, 3), round(X(sx[1]) - x_ec, 3),
                                   round(L(pl["ec_solid_width_px"]), 3))
        c.add_ref(ec, name=f"loop{n}_ec_a").move((x_ec, yt))
        c.add_ref(ec, name=f"loop{n}_ec_b").move((x_ec, yb))
        a = np.array([[x_ec, yt], [s0, yt]])
        sb, r_s = sbend_points(np.array([s0, yt]), np.array([s1, yr]), 180.0)
        r_top, r_bot = (yr - yl) / k90 * (1 - 1e-6), (yl - yb) / k90 * (1 - 1e-6)
        u = euler.smooth(np.array([[s1, yr], [xc, yr], [xc, yb], [x_ec, yb]]), [r_top, r_bot])
        C = join(a, sb, u)
        c.add_ref(route_cell(f"loop{n}_route", C, min(r_s, r_top, r_bot)), name=f"loop{n}_wg")
    return c
