"""Edge couplers at the right die edge and waveguide terminations.

Local frame: port o1 (the waveguide side) at the origin facing west; the die edge (facet) at x = length. The facet is
not a port (light leaves the die there), so each coupler is a one-port cell.

  ec_solid      kind 1: the picture shows a bright stub from x 1048 px to the die edge on the inputs of both AWGs and
                at both ends of the outer loopback [measured]; drawn as the stub extent on EC_MARK (measured length and
                width) over an inverse taper on WG (tip [assumed]; the stub's structure is not resolved)
  ec_segmented  kind 2: the inner loopback ends in a dark line with faint light dashes beside it over x 1053-1077 px
                [measured]; drawn as a straight lead, then a row of WG segments over the dashed extent (count and duty
                [assumed]; the dashes are not resolved) and the extent on EC_MARK
  ec_facet      a waveguide reaching the die edge whose coupler kind is not resolved (the awg2 extra port): a straight
                to the facet only
  termination   the terminated input waveguides end at small gold-coloured blobs [measured]: a linear taper to a tip
                ([assumed] length and tip) with the blob on AU_BLOB (measured diameter) centred on the tip
"""

from __future__ import annotations

import gdsfactory as gf

from .common import add_region, box, circle, layer, params, region
from .route import wg


def _port(c: gf.Component) -> None:
    c.add_port("o1", center=(0.0, 0.0), width=float(wg()["width_um"]), orientation=180, layer=layer("WG"))


@gf.cell
def ec_solid(length: float, stub_width: float) -> gf.Component:
    w, tip = float(wg()["width_um"]), float(params("edge_coupler")["solid_tip_um"])
    c = gf.Component()
    add_region(c, region([[(0, -w / 2), (length, -tip / 2), (length, tip / 2), (0, w / 2)]]), "WG")
    add_region(c, region([box(0, -stub_width / 2, length, stub_width / 2)]), "EC_MARK")
    _port(c)
    c.info["kind"] = "bright stub (kind 1)"
    return c


@gf.cell
def ec_segmented(length: float, seg_x0: float, seg_x1: float, mark_width: float) -> gf.Component:
    p = params("edge_coupler")
    w, n, duty = float(wg()["width_um"]), int(p["segmented_n"]), float(p["segmented_duty"])
    c = gf.Component()
    polys = [box(0, -w / 2, seg_x0, w / 2)]
    pitch = (length - seg_x0) / n
    for k in range(n):
        x0 = seg_x0 + k * pitch + (1 - duty) * pitch
        polys.append(box(x0, -w / 2, x0 + duty * pitch, w / 2))
    add_region(c, region(polys), "WG")
    add_region(c, region([box(seg_x0, -mark_width / 2, seg_x1, mark_width / 2)]), "EC_MARK")
    _port(c)
    c.info["kind"] = "dashed stub (kind 2)"
    return c


@gf.cell
def ec_facet(length: float) -> gf.Component:
    w = float(wg()["width_um"])
    c = gf.Component()
    add_region(c, region([box(0, -w / 2, length, w / 2)]), "WG")
    _port(c)
    c.info["kind"] = "not resolved"
    return c


@gf.cell
def termination(blob_d: float) -> gf.Component:
    p = params("termination")
    w, lt, tip = float(wg()["width_um"]), float(p["taper_length_um"]), float(p["tip_um"])
    c = gf.Component()
    add_region(c, region([[(0, -w / 2), (lt, -tip / 2), (lt, tip / 2), (0, w / 2)]]), "WG")
    add_region(c, region([circle(lt, 0.0, blob_d / 2)]), "AU_BLOB")
    _port(c)
    return c
