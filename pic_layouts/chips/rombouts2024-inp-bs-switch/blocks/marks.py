"""Block `marks`: text and marks seen on the die photograph (config/marks.yaml), one child cell per netlist id.

Not part of the circuit: drawn on ETCH_MARK (dark, etched-looking marks and text) and METAL_MARK (gold text), so the
waveguide and metal checks do not treat them as waveguides or nets. Text uses the gdsfactory default font stretched to
the measured glyph box; the chip's own font is not reproduced.
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg, geom

from ..cells.common import add_region, layer


def _px_box_um(b) -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = geom.bbox_px_to_um(tuple(float(v) for v in b))
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def _text_cell(cid: str, text: str, box_px, lay: str) -> gf.Component:
    src = gf.components.text(text=text, size=100.0, layer=layer(lay))
    li = src.kcl.layer(*layer(lay))
    r = kdb.Region(src.begin_shapes_rec(li)).merged()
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
    add_region(c, out.merged(), lay)
    return c


def _rects_cell(cid: str, rects, lay: str) -> gf.Component:
    r = kdb.Region()
    for x0, y0, x1, y1 in rects:
        r.insert(kdb.DBox(x0, y0, x1, y1).to_itype(gf.kcl.dbu))
    c = gf.Component(name=cid)
    add_region(c, r.merged(), lay)
    return c


def build_marks() -> gf.Component:
    cfg = chipcfg.active().load("marks.yaml")
    blk = gf.Component(name="marks")
    for cid, t in cfg["text"].items():
        blk.add_ref(_text_cell(cid, t["text"], t["box"], t["layer"]), name=cid)
    for cid, t in cfg["ticks"].items():
        rects = []
        for k in range(int(t["n"])):
            xc = float(t["x0"]) + k * float(t["pitch"])
            rects.append(_px_box_um((xc - t["width"] / 2, t["y"][0], xc + t["width"] / 2, t["y"][1])))
        blk.add_ref(_rects_cell(cid, rects, t["layer"]), name=cid)
    for cid, t in cfg["frame"].items():
        (x0, x1), (y0, y1), w = t["x"], t["y"], float(t["width"]) / 2
        rects = [
            _px_box_um(b)
            for b in (
                (x0 - w, y0 - w, x1 + w, y0 + w),
                (x0 - w, y1 - w, x1 + w, y1 + w),
                (x0 - w, y0 - w, x0 + w, y1 + w),
                (x1 - w, y0 - w, x1 + w, y1 + w),
            )
        ]
        blk.add_ref(_rects_cell(cid, rects, t["layer"]), name=cid)
    for cid, t in cfg["rings"].items():
        cx, cy = geom.px_to_um(*t["centre"])
        ro = geom.len_px_to_um(float(t["diameter"]) / 2)
        ri = ro - geom.len_px_to_um(float(t["width"]))
        n = 128
        ang = [2 * math.pi * k / n for k in range(n)]
        outer = [kdb.DPoint(cx + ro * math.cos(a), cy + ro * math.sin(a)) for a in ang]
        inner = [kdb.DPoint(cx + ri * math.cos(a), cy + ri * math.sin(a)) for a in ang]
        dp = kdb.DPolygon(outer)
        dp.insert_hole(inner)
        c = gf.Component(name=cid)
        add_region(c, kdb.Region(dp.to_itype(gf.kcl.dbu)), t["layer"])
        blk.add_ref(c, name=cid)
    return blk
