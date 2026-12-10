"""Adiabatic dual-core taper mode (de)multiplexer (waveguides A and B).

Geometry [paper: p.4; p.3 Fig. 1(c)]: A from wa1 to wa2, B from wb1 to wb2, sections L01 / L12 / L23, gaps
wg1 (start of L01), wg2 (L01 / L12, held over L12), wg3 (end of L23). A widens on its outer edge over L12 and B narrows
on its outer edge, so the gap edges are straight over L12 (drawing). B converges over L01 and separates over L23
(drawn as curves without dimensions; linear here [assumed]); B ends at the end of L23 [paper: p.3 Fig. 1(b, c)].

Local frame: A left port o1 at (0, 0) facing west; B left port o2 at (0, -(wa1/2 + wg1 + wb1/2)) facing west;
A right port o3 at (L, (wa2 - wa1)/2) facing east (width wa2). B lies below A (-y).
"""

from __future__ import annotations

import gdsfactory as gf

from .common import add_region, layer, params, region


@gf.cell
def mode_mux() -> gf.Component:
    p = params("mux")
    wa1, wa2, wb1, wb2 = p["wa1"], p["wa2"], p["wb1"], p["wb2"]
    l1, l2, l3 = p["L01"], p["L12"], p["L23"]
    g1, g2, g3 = p["wg1"], p["wg2"], p["wg3"]
    x0, x1, x2, x3 = 0.0, l1, l1 + l2, l1 + l2 + l3
    ya = -wa1 / 2  # A gap-side (bottom) edge, straight over the whole length
    a = [(x0, ya), (x3, ya), (x3, ya + wa2), (x2, ya + wa2), (x1, ya + wa1), (x0, ya + wa1)]
    top = [(x0, ya - g1), (x1, ya - g2), (x2, ya - g2), (x3, ya - g3)]
    wid = [wb1, wb1, wb2, wb2]
    b = top + [(x, y - w) for (x, y), w in zip(reversed(top), reversed(wid), strict=True)]
    c = gf.Component()
    add_region(c, region([a]), "WG")
    add_region(c, region([b]), "WG")
    wg = layer("WG")
    c.add_port("o1", center=(x0, 0.0), width=wa1, orientation=180, layer=wg)
    c.add_port("o2", center=(x0, ya - g1 - wb1 / 2), width=wb1, orientation=180, layer=wg)
    c.add_port("o3", center=(x3, ya + wa2 / 2), width=wa2, orientation=0, layer=wg)
    c.info["length"] = x3
    return c
