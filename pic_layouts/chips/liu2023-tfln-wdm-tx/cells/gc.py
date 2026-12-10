"""Grating coupler: straight grating at the end of a long linear taper.

Identity: "grating couplers" [paper: p.6, p.7]; straight (rectangular) teeth inferred from the picture: a long linear
taper ending in a rectangular dark region, 10 identical couplers [measured]. Grating width and taper length measured;
period, fill factor are gdsfactory grating_coupler_rectangular defaults [assumed] (not stated). Teeth are on the WG
layer: one EBL step and one 200 nm etch for all patterns [paper: p.8 Methods]; no slab layer.
Port o1: narrow taper end (routing width) facing west; the grating extends to +x.
"""

from __future__ import annotations

import gdsfactory as gf

from .common import add_region, layer, params, region


@gf.cell
def grating_coupler() -> gf.Component:
    """Linear taper (routing width -> width_grating) and n_periods straight teeth, as gdsfactory
    grating_coupler_rectangular draws them (teeth start at the taper end), without the slab layer."""
    p = params("grating_coupler")
    w = float(params("routing")["width"])
    wg_, lt = float(p["width_grating"]), float(p["length_taper"])
    n, per, ff = int(p["n_periods"]), float(p["period"]), float(p["fill_factor"])
    c = gf.Component()
    add_region(c, region([[(0, -w / 2), (lt, -wg_ / 2), (lt, wg_ / 2), (0, w / 2)]]), "WG")
    teeth = [[(lt + i * per, -wg_ / 2), (lt + i * per + ff * per, -wg_ / 2), (lt + i * per + ff * per, wg_ / 2),
              (lt + i * per, wg_ / 2)] for i in range(n)]
    add_region(c, region(teeth), "WG")
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.info["grating_center_x"] = grating_center_x()
    return c


def grating_center_x() -> float:
    """x of the grating region centre in the cell frame (taper end + half the tooth span)."""
    p = params("grating_coupler")
    n, per, ff = int(p["n_periods"]), p["period"], p["fill_factor"]
    return float(p["length_taper"] + ((n - 1) * per + ff * per) / 2)
