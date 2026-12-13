"""Wire-bond pad: metal rectangle with an opening (Gehl et al. 2017, Fig. 1(a) p.3 pad rows; size [measured] on the
die picture, opening inset [assumed]). Local frame: pad centre at the origin. Port e1 on the edge facing the column
(top row: south edge, bottom row: north edge)."""

from __future__ import annotations

import gdsfactory as gf

from .common import add_region, box, layer, params, region


@gf.cell
def pad(width: float, height: float, side: str) -> gf.Component:
    ins = float(params("pad")["open_inset_um"])
    w = float(params("trace")["width_um"])
    c = gf.Component()
    add_region(c, region([box(-width / 2, -height / 2, width / 2, height / 2)]), "M2")
    add_region(c, region([box(-width / 2 + ins, -height / 2 + ins, width / 2 - ins, height / 2 - ins)]), "PADOPEN")
    y, ori = (-height / 2, 270) if side == "top" else (height / 2, 90)
    c.add_port("e1", center=(0.0, y), width=w, orientation=ori, layer=layer("M2"), port_type="electrical")
    return c
