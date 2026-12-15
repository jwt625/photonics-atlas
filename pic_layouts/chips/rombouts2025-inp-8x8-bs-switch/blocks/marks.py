"""Block `marks`: text and marks seen on the die photograph (config/marks.yaml), one child cell per netlist id.

Not part of the circuit: drawn on ETCH_MARK, so the waveguide and metal checks do not treat them as waveguides or nets.
Text uses the gdsfactory default font stretched to the measured glyph box; the chip's own font is not reproduced.
"""

from __future__ import annotations

from typing import Any

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg, geom

from ..cells.common import add_region, layer

LAY = "ETCH_MARK"
Box = tuple[float, float, float, float]


def mark_boxes(cfg: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Every mark: id -> {kind, boxes: [(text or None, px box)], box: px hull}. Shared with netlist_gen.py."""
    out: dict[str, dict[str, Any]] = {}
    for cid, t in cfg["text"].items():
        out[cid] = {"kind": "text", "boxes": [(t["text"], tuple(t["box"]))]}
    pn = cfg["pad_numbers"]
    for row, (y0, y1) in pn["rows"].items():
        bx = []
        for n, xc in enumerate(float(v) for v in pn["x"]):
            w = float(pn["digit_width"]) * len(str(n))
            bx.append((str(n), (xc - w / 2, float(y0), xc + w / 2, float(y1))))
        out[f"mark_numbers_{row}"] = {"kind": "numbers", "boxes": bx}
    for cid, t in cfg["frame"].items():
        (x0, x1), (y0, y1), w = t["x"], t["y"], float(t["width"]) / 2
        out[cid] = {
            "kind": "frame",
            "boxes": [
                (None, b)
                for b in (
                    (x0 - w, y0 - w, x1 + w, y0 + w),
                    (x0 - w, y1 - w, x1 + w, y1 + w),
                    (x0 - w, y0 + w, x0 + w, y1 - w),
                    (x1 - w, y0 + w, x1 + w, y1 - w),
                )
            ],
        }
    for m in out.values():
        bs = [b for _, b in m["boxes"]]
        m["box"] = (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))
    return out


def _um(b: Box) -> Box:
    x0, y0, x1, y1 = geom.bbox_px_to_um(tuple(float(v) for v in b))
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def _glyphs(text: str, box: Box) -> kdb.Region:
    src = gf.components.text(text=text, size=100.0, layer=layer(LAY))
    r = kdb.Region(src.begin_shapes_rec(src.kcl.layer(*layer(LAY)))).merged()
    bb = r.bbox()
    X0, Y0, X1, Y1 = _um(box)
    sx, sy = (X1 - X0) / bb.width(), (Y1 - Y0) / bb.height()

    def m(p: kdb.Point) -> kdb.DPoint:
        return kdb.DPoint(X0 + (p.x - bb.left) * sx, Y0 + (p.y - bb.bottom) * sy)

    out = kdb.Region()
    for poly in r.each():
        dp = kdb.DPolygon([m(p) for p in poly.each_point_hull()])
        for h in range(poly.holes()):
            dp.insert_hole([m(p) for p in poly.each_point_hole(h)])
        out.insert(dp.to_itype(gf.kcl.dbu))
    return out


def _no_holes(reg: kdb.Region) -> kdb.Region:
    """Split every polygon with holes into convex pieces (no keyhole polygons in the GDS)."""
    out = kdb.Region()
    for poly in reg.each():
        if poly.holes() == 0:
            out.insert(poly)
        else:
            for p in poly.decompose_convex():
                out.insert(p)
    return out


def build_marks() -> gf.Component:
    blk = gf.Component(name="marks")
    for cid, m in mark_boxes(chipcfg.active().load("marks.yaml")).items():
        r = kdb.Region()
        for text, b in m["boxes"]:
            if text is None:
                r.insert(kdb.DBox(*_um(b)).to_itype(gf.kcl.dbu))
            else:
                r += _glyphs(text, b)
        c = gf.Component(name=cid)
        add_region(c, _no_holes(r.merged()) if m["kind"] in ("text", "numbers") else r, LAY)
        blk.add_ref(c, name=cid)
    return blk
