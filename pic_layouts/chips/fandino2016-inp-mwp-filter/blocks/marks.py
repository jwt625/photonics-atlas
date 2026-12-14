"""Block `marks`: text and logo seen on the die photograph (config/marks.yaml), one child cell per netlist id.

Not part of the circuit: drawn on METAL_MARK, so the waveguide and metal checks do not treat them as waveguides or
nets. Text uses the gdsfactory default font stretched to the measured glyph box and turned by `rot` (-90: reads top to
bottom like the picture); the chip's own font is not reproduced. Entries with `outline_px` (the logo letters, hollow on
the picture) are drawn as outlines: the glyph minus its copy sized inward by that width, each ring cut across its
opening so no polygon has a hole.
"""

from __future__ import annotations

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg, geom

from ..cells.common import add_region, layer


def _px_box_um(b) -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = geom.bbox_px_to_um(tuple(float(v) for v in b))
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def _no_holes(reg: kdb.Region) -> kdb.Region:
    """Cut every polygon with holes by a 0.1 um horizontal slit through the centre of each hole (repeat until none)."""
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
            hb = kdb.Polygon(list(poly.each_point_hole(h))).bbox()
            yc = hb.center().y
            cuts.insert(kdb.Box(bb.left - 1, yc - 50, bb.right + 1, yc + 50))
        todo.extend((kdb.Region(poly) - cuts).each())
    return out


def _text_cell(cid: str, text: str, box_px, rot: float, lay: str, outline_px: float | None = None) -> gf.Component:
    src = gf.components.text(text=text, size=100.0, layer=layer(lay))
    li = src.kcl.layer(*layer(lay))
    r = kdb.Region(src.begin_shapes_rec(li)).merged()
    if rot:
        r = r.transformed(kdb.ICplxTrans(1.0, float(rot), False, 0, 0))
    bb = r.bbox()
    X0, Y0, X1, Y1 = _px_box_um(box_px)
    sx = (X1 - X0) / bb.width()
    sy = (Y1 - Y0) / bb.height()
    out = kdb.Region()
    dbu = gf.kcl.dbu
    for poly in r.each():

        def m(p):
            return kdb.DPoint(X0 + (p.x - bb.left) * sx, Y0 + (p.y - bb.bottom) * sy)

        dp = kdb.DPolygon([m(p) for p in poly.each_point_hull()])
        for h in range(poly.holes()):
            dp.insert_hole([m(p) for p in poly.each_point_hole(h)])
        out.insert(dp.to_itype(dbu))
    c = gf.Component(name=cid)
    out = out.merged()
    if outline_px:
        d = int(round(geom.len_px_to_um(float(outline_px)) / dbu))
        out = _no_holes(out - out.sized(-d))
    add_region(c, out, lay)
    return c


def _frame_cell(cid: str, box_px, width_px: float, lay: str) -> gf.Component:
    x0, y0, x1, y1 = (float(v) for v in box_px)
    w = width_px / 2
    r = kdb.Region()
    for b in ((x0 - w, y0 - w, x1 + w, y0 + w), (x0 - w, y1 - w, x1 + w, y1 + w), (x0 - w, y0 - w, x0 + w, y1 + w),
              (x1 - w, y0 - w, x1 + w, y1 + w)):
        X0, Y0, X1, Y1 = _px_box_um(b)
        r.insert(kdb.DBox(X0, Y0, X1, Y1).to_itype(gf.kcl.dbu))
    c = gf.Component(name=cid)
    # two L-shaped halves (no polygon with a hole)
    merged = r.merged()
    if any(p.holes() for p in merged.each()):
        cut = kdb.Region(kdb.DBox(*_px_box_um((x0 - w - 1, (y0 + y1) / 2 - 0.1, x1 + w + 1, (y0 + y1) / 2 + 0.1)))
                         .to_itype(gf.kcl.dbu))
        merged = merged - cut
    add_region(c, merged, lay)
    return c


def build_marks() -> gf.Component:
    cfg = chipcfg.active().load("marks.yaml")
    blk = gf.Component(name="marks")
    for cid, t in cfg["text"].items():
        blk.add_ref(_text_cell(cid, t["text"], t["box"], float(t.get("rot", 0)), t["layer"], t.get("outline_px")),
                    name=cid)
    for cid, f in (cfg.get("frames") or {}).items():
        blk.add_ref(_frame_cell(cid, f["box"], float(f["width"]), f["layer"]), name=cid)
    return blk
