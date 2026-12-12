"""Input / output grating coupler: a focusing (elliptical-trench) grating, gdsfactory
`grating_coupler_elliptical_trenches`.

The paper uses grating couplers at every input and output port with a 66-channel fiber array (spaced 80 um, angled
8 deg; p.12, p.17); Supplementary Fig. S18b shows focusing gratings (curved teeth) facing the fiber array. Fiber
angle and centre wavelength from the paper; first tooth, tooth count, period (through the tooth index), sector angle and taper length
read on Fig. S18b (p.48) [estimate]; tooth / trench split is the gdsfactory default ([assumed], not stated). The rib trenches
(xsection.ridge_trench_width) run along the taper and around the sector, as on Fig. S18b. The feed waveguide is 1.2 um, as the routing it joins (config/cells.yaml `gc`).

Ports: o1 feed waveguide (faces the routing), o2 the fiber position at the grating centre (vertical_te).
"""

from __future__ import annotations

import functools

import gdsfactory as gf
import klayout.db as kdb

from .common import add_band, add_region, band_margins, layer, params


@gf.cell(check_ports=False)
def grating_coupler_focusing() -> gf.Component:
    p = params("gc")
    xs = functools.partial(
        gf.cross_section.strip, width=float(p["feed_width"])
    )  # a factory, so the taper keeps its widths
    g = gf.components.grating_coupler_elliptical_trenches(
        fiber_angle=float(p["fiber_angle_deg"]),
        wavelength=float(p["wavelength_um"]),
        cross_section=xs,
        neff=float(p["neff"]),
        p_start=int(p["p_start"]),
        n_periods=int(p["n_periods"]),
        taper_angle=float(p["taper_angle_deg"]),
        taper_length=float(p["taper_length"]),
    )
    c = gf.Component()
    r = c.add_ref(g, name="grating")
    c.add_ports(r.ports)
    # rib trenches along the taper and around the grating sector, as beside the routing (Fig. S18b); cut at the feed
    # port, where the route cell's trenches continue
    dbu = gf.kcl.dbu
    core = kdb.Region(c.begin_shapes_rec(c.kcl.layer(*layer("WG"))))
    tw = round(float(params("xsection")["ridge_trench_width"]) / dbu)
    bb = core.bbox()
    x_feed = round(float(c.ports["o1"].dcenter[0]) / dbu)
    keep = kdb.Region(kdb.Box(x_feed, bb.bottom - 2 * tw, bb.right + 2 * tw, bb.top + 2 * tw))
    add_region(c, (core.sized(tw) - core) & keep, "SHALLOW_ETCH")
    m_in, m_out = (round(m / dbu) for m in band_margins())  # unetched band up to the gold, cut at the feed port
    add_band(c, (core.sized(m_out) - core.sized(m_in)) & keep)
    return c
