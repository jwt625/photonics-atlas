"""Block `marks`: text seen on the die photograph (config/marks.yaml), one child cell per netlist id, on layer MARK.

Not part of the circuit. The glyphs are the gdsfactory default font stretched to the measured box and mirrored top to
bottom, as the text appears on the published photograph. Glyph openings are cut by a thin slit (no polygon with a hole).
"""

from __future__ import annotations

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg, geom

from ..cells.common import add_region, layer


def _no_holes(reg: kdb.Region) -> kdb.Region:
    out = kdb.Region()
    todo = list(reg.each())
    while todo:
        poly = todo.pop()
        if poly.holes() == 0:
            out.insert(poly)
            continue
        bb = poly.bbox()
        cuts = kdb.Region()
        for h in range(poly.holes()):
            yc = kdb.Polygon(list(poly.each_point_hole(h))).bbox().center().y
            cuts.insert(kdb.Box(bb.left - 1, yc - 50, bb.right + 1, yc + 50))
        todo.extend((kdb.Region(poly) - cuts).each())
    return out


def _text_cell(cid: str, text: str, box_px, lay: str) -> gf.Component:
    src = gf.components.text(text=text, size=100.0, layer=layer(lay))
    r = kdb.Region(src.begin_shapes_rec(src.kcl.layer(*layer(lay)))).merged()
    bb = r.bbox()
    x0, y0, x1, y1 = geom.bbox_px_to_um(tuple(float(v) for v in box_px))
    x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
    sx, sy = (x1 - x0) / bb.width(), (y1 - y0) / bb.height()

    def m(p) -> kdb.DPoint:
        return kdb.DPoint(x0 + (p.x - bb.left) * sx, y1 - (p.y - bb.bottom) * sy)

    out = kdb.Region()
    for poly in r.each():
        dp = kdb.DPolygon([m(p) for p in poly.each_point_hull()])
        for h in range(poly.holes()):
            dp.insert_hole([m(p) for p in poly.each_point_hole(h)])
        out.insert(dp.to_itype(gf.kcl.dbu))
    c = gf.Component(name=cid)
    add_region(c, _no_holes(out.merged()), lay)
    return c


def build_marks() -> gf.Component:
    blk = gf.Component(name="marks")
    for cid, t in chipcfg.active().load("marks.yaml")["text"].items():
        blk.add_ref(_text_cell(cid, t["text"], t["box"], t["layer"]), name=cid)
    return blk
