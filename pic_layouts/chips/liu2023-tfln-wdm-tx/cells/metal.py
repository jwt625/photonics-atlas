"""Electrodes (Ti/Au, also the probe pads) and the small gold-coloured squares.

Electrode [paper: p.5 G-S electrodes beside the cavity, d = 5 um; p.8 Methods GS pads, Ti/Au 10/150 nm]: a rectangle
on M3 with its outer edges and x extent measured on the picture (config/placement.yaml) and its inner edge at d/2 from
the cavity axis. The chamfered inner corners drawn in Fig. 1(b) are withheld (not resolved, not dimensioned).
Port e1 at the rectangle centre.
Square: the picture shows a gold-coloured square with a darker cross dividing it into four bright quadrants; the
material (Au) is inferred from the colour, the cross width is not resolved. Drawn as the outline of the measured outer
size only (a thin frame on AU_MARK marks the extent; the interior is withheld).
"""

from __future__ import annotations

import gdsfactory as gf

from .common import add_region, layer, params, region


@gf.cell
def electrode(width: float, height: float) -> gf.Component:
    c = gf.Component()
    add_region(c, region([[(0, 0), (width, 0), (width, height), (0, height)]]), "M3")
    c.add_port("e1", center=(width / 2, height / 2), width=min(width, height) / 2, orientation=90, layer=layer("M3"),
               port_type="electrical")
    return c


@gf.cell
def gold_square() -> gf.Component:
    p = params("mark")
    s, t = float(p["size"]), float(p["outline_width"])
    c = gf.Component()
    outer = region([[(-s / 2, -s / 2), (s / 2, -s / 2), (s / 2, s / 2), (-s / 2, s / 2)]])
    a = s / 2 - t
    inner = region([[(-a, -a), (a, -a), (a, a), (-a, a)]])
    add_region(c, outer - inner, "AU_MARK")
    return c
