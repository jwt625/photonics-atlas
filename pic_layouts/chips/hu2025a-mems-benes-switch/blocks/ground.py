"""Ground field of the switch array (cell `ground_field`, instance `ground_metal` in the top).

Fig. 4a shows Cr/Au over the whole die surface, to every edge of the panel; Fig. 4d resolves the opening along each
waveguide (gold-to-gold 9.6 um across a 1.2 um core), Fig. 4b the gold-free area around each switch cell and its
signal island, Fig. S18b (p.48) the openings of the gratings and of the alignment loop. Drawn here:
  M3        the field box minus (every WG / grating shape grown by xsection.ground_opening_margin, plus each switch
            cell's opening from cells/switch.py cell_opening);
  SI_FIELD  the silicon device layer under it as a conductor: the field box minus each switch cell's trench-ring
            box (the ridge guides keep their 70 nm slab, so the gold patches between waveguide openings are one ground
            through the silicon; p.8: all silicon except the stationary comb is grounded). It overlaps each cell's own
            grounded SI_FIELD (one layer, so they join); the signal island inside the ring is the cell's alone. The
            through-etched trenches inside the openings are not cut out of this field: only the island's isolation
            matters to the nets, and the cut-outs cost 190 k vertices;
  (the unetched silicon in the openings, SI_UNETCHED, is drawn by the cells that own the guides: each route,
            crossing and grating cell draws the band beside its trenches, each switch cell its opening, so repeated
            cells share one definition; a die-wide band here doubled the file);
  NET_LABEL `gnd` on the field. Each switch cell's ground terminal (port e2, no geometry of its own) sits on the
            field gold, so every cell's ground terminal is on this net (the field carries no ports of its own: 352 more terminals on the one
            die-wide island would multiply the metal-check time).
  PADOPEN   one box over the whole field: no passivation is stated, so every metal surface (the field and each
            signal pad) is open to the probes (p.12-13).
M3 and SI_FIELD are cut into tiles without holes (at most tile_max_vertices per polygon, under the GDSII limit of 8190).
The waveguide outlines are smoothed within ground.smooth_um before they are grown, which keeps the field small.
"""

from __future__ import annotations

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg
from pic_layouts.harness.checks import net_label

from ..cells.common import layer, params
from ..cells.switch import cell_opening, ring_box
from .plan import Plan


def _tiles(r: kdb.Region, box: kdb.Box, vmax: int, out: list[kdb.Polygon]) -> None:
    """Polygons of r inside box, the box split in four until every polygon has at most vmax points."""
    piece = (r & kdb.Region(box)).merged()
    big = [q for q in piece.each() if q.num_points() > vmax or q.holes() > 0]
    if not big or box.width() < 2000 or box.height() < 2000:
        out.extend(piece.each())
        return
    cx, cy = box.center().x, box.center().y
    for b in (
        kdb.Box(box.left, box.bottom, cx, cy),
        kdb.Box(cx, box.bottom, box.right, cy),
        kdb.Box(box.left, cy, cx, box.top),
        kdb.Box(cx, cy, box.right, box.top),
    ):
        _tiles(r, b, vmax, out)


def ground_box() -> tuple[float, float, float, float]:
    """Field box (um): the whole picture panel (scale.yaml image_px) grown by ground.field_margin; the gold surface
    of Fig. 4a reaches every panel edge and the die outline lies outside the panel."""
    cfg = chipcfg.active()
    w, h = cfg.image_size()
    x0, y0, x1, y1 = cfg.frame.bbox_px_to_um((0.0, 0.0, float(w), float(h)))
    m = float(params("ground")["field_margin"])
    return min(x0, x1) - m, min(y0, y1) - m, max(x0, x1) + m, max(y0, y1) + m


def build_ground(p: Plan, blocks: dict[str, gf.Component]) -> gf.Component:
    g = params("ground")
    dbu = gf.kcl.dbu
    fx0, fy0, fx1, fy1 = ground_box()
    field = kdb.Region(kdb.Box(round(fx0 / dbu), round(fy0 / dbu), round(fx1 / dbu), round(fy1 / dbu)))

    wg = kdb.Region()
    for b in blocks.values():
        ly = b.kcl.layout
        for name in ("WG",):  # the shallow band (2.9 um trenches) and the grating lines lie inside the 4.85 um margin
            li = ly.find_layer(*layer(name))
            if li is not None:
                wg += kdb.Region(b.begin_shapes_rec(li))
    # outlines smoothed within smooth_um and grown one by one before the merge (sizing the merged network is slow)
    margin = round(float(params("xsection")["ground_opening_margin"]) / dbu)
    sm = max(1, round(float(g["smooth_um"]) / dbu))
    wg.merged_semantics = False
    wg = wg.smoothed(sm, True)
    wg.merged_semantics = False
    opening = wg.sized(margin).merged().smoothed(sm, True)
    cells = kdb.Region()
    loc = {v: cell_opening(v) for v in ("e", "w")}
    for d in p.devs.values():
        if d.kind == "switch":
            cells += loc[d.variant].moved(round(d.xy[0] / dbu), round(d.xy[1] / dbu))
    cells.merge()
    gold = field - (opening + cells)
    # silicon field: everything but each cell's trench-ring box (the signal island inside it is the cell's own
    # SI_FIELD); it overlaps the cells' grounded silicon, which joins them (one layer), with few vertices
    rings = kdb.Region()
    for d in p.devs.values():
        if d.kind == "switch":
            rings += ring_box().moved(round(d.xy[0] / dbu), round(d.xy[1] / dbu))
    si = field - rings

    c = gf.Component(name="ground_field")
    vmax = int(g["tile_max_vertices"])
    tile = round(float(g["tile_um"]) / dbu)
    fb = field.bbox()
    for name, r in (("M3", gold), ("SI_FIELD", si)):
        polys: list[kdb.Polygon] = []
        for ix in range(fb.left, fb.right, tile):
            for iy in range(fb.bottom, fb.top, tile):
                _tiles(r, kdb.Box(ix, iy, min(ix + tile, fb.right), min(iy + tile, fb.top)), vmax, polys)
        sh = c.shapes(c.kcl.layer(*layer(name)))
        for q in polys:
            sh.insert(q)
    # probe contact: no passivation is stated, so every metal surface is open to the probes; one box over the field
    c.shapes(c.kcl.layer(*layer("PADOPEN"))).insert(fb)
    lx, ly_ = (float(v) for v in g["label_xy"])
    net_label(c, "gnd", (fx0 + lx, fy1 - ly_))
    return c
