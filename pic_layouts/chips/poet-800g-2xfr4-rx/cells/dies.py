"""Flip-chip die footprints, the features around them, pads, the white squares, the trench, logo box and die outline.

All sizes come from the picture (config/placement.yaml, converted to um by blocks/plan.py); nothing inside a
flip-chip die is drawn (the dies are mounted back side up, so the photodiodes, TIA circuits and their pads face the
interposer and are hidden).

  pd_array_die   photodiode-array die footprint (filled box on DIE_FLIP); optical ports o1..o8 on its right edge at
                 the measured lane y, facing east (where the interposer waveguides meet the die), with a short WG
                 stub under the die edge per lane ([assumed] length)
  tia_die        TIA die footprint (filled box on DIE_FLIP); the laser marking on its back side is not drawn
  teardrop       disc plus a neck narrowing toward the photodiode die, on TEARDROP (material and purpose not
                 resolved; owner reading: possibly photodiode bias)
  pad_set        square pads on M3 with a round bump on BUMP, or bumps only, or rectangles only (aggregates)
  box_set        boxes on one layer (gold pads and bars around the TIA die, on AU_PAD)
  align_cross    "+" alignment cross on ALIGN
  text_mark      legible text of the picture on TEXT_MARK, font scaled to the measured glyph box
  squares        white hollow squares (rings on SQUARE), identity not stated
  trench         straight trench of measured width between two end points, on TRENCH
  frame_box      thin outline of a box on a given layer (die outline, logo extent; interior withheld)
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from .common import add_region, box, circle, frame, layer, path_polygon, region


@gf.cell
def pd_array_die(w: float, h: float, lanes: tuple[float, ...]) -> gf.Component:
    """Footprint with its lower-left corner at the origin; lanes: port y relative to the bottom edge. Each lane
    waveguide continues under the die edge for cells.yaml pd_die.wg_under_edge_um ([assumed], hidden on the picture)."""
    from .common import params
    from .route import wg

    c = gf.Component()
    add_region(c, region([box(0, 0, w, h)]), "DIE_FLIP")
    hw, d = float(wg()["width_um"]) / 2, float(params("pd_die")["wg_under_edge_um"])
    add_region(c, region([box(w - d, y - hw, w, y + hw) for y in lanes]), "WG")
    for k, y in enumerate(lanes, start=1):
        c.add_port(f"o{k}", center=(w, y), width=float(wg()["width_um"]), orientation=0, layer=layer("WG"))
    return c


@gf.cell
def tia_die(w: float, h: float) -> gf.Component:
    c = gf.Component()
    add_region(c, region([box(0, 0, w, h)]), "DIE_FLIP")
    return c


@gf.cell
def teardrop(r: float, neck_len: float, tip_w: float) -> gf.Component:
    """Disc of radius r at the origin, neck toward -x ending neck_len from the centre with width tip_w."""
    c = gf.Component()
    half = 0.6 * r
    x_join = -math.sqrt(r * r - half * half)
    add_region(c, region([circle(0, 0, r, 96), [(-neck_len, -tip_w / 2), (x_join, -half), (x_join, half),
                                                (-neck_len, tip_w / 2)]]), "TEARDROP")
    return c


def pad_set(name: str, pts: Sequence[tuple[float, float]], pad: float | None, bump: float | None,
            rect: tuple[float, float] | None = None, rect_layer: str = "M3") -> gf.Component:
    """Aggregate of pads at absolute points (um): square pad on M3 (side `pad`), round bump on BUMP (diameter `bump`),
    or a rectangle (rect = (w, h)) on rect_layer."""
    c = gf.Component(name=name)
    if pad:
        add_region(c, region([box(x - pad / 2, y - pad / 2, x + pad / 2, y + pad / 2) for x, y in pts]), "M3")
    if rect:
        w, h = rect
        add_region(c, region([box(x - w / 2, y - h / 2, x + w / 2, y + h / 2) for x, y in pts]), rect_layer)
    if bump:
        add_region(c, region([circle(x, y, bump / 2, 48) for x, y in pts]), "BUMP")
    c.info["count"] = len(pts)
    return c


def box_set(name: str, boxes: Sequence[tuple[float, float, float, float]], layer_name: str) -> gf.Component:
    """Aggregate of axis-aligned boxes (x0, y0, x1, y1 um) on one layer (gold pads and bars)."""
    c = gf.Component(name=name)
    add_region(c, region([box(*b) for b in boxes]), layer_name)
    c.info["count"] = len(boxes)
    return c


def line_set(name: str, lines: Sequence[Sequence[tuple[float, float]]], width: float, layer_name: str) -> gf.Component:
    """Electrical lines: centre-line polylines (absolute um) of constant width on one layer (flat ends)."""
    c = gf.Component(name=name)
    add_region(c, region([path_polygon(pts, width) for pts in lines]), layer_name)
    c.info["count"] = len(lines)
    return c


@gf.cell
def align_cross(length: float, arm: float) -> gf.Component:
    """Alignment cross ("+") centred at the origin: two bars of `length` by `arm` on ALIGN."""
    c = gf.Component()
    add_region(c, region([box(-length / 2, -arm / 2, length / 2, arm / 2), box(-arm / 2, -length / 2, arm / 2, length / 2)]),
               "ALIGN")
    return c


def text_mark(name: str, text: str, box_um: tuple[float, float, float, float]) -> gf.Component:
    """Legible text on the picture, drawn on TEXT_MARK with the gdsfactory font: each glyph scaled (uniformly) to the
    measured glyph height and centred in an equal share of the measured glyph box (x0, y0, x1, y1 um), so the glyph
    positions follow the picture although the vendor font is not reproduced."""
    x0, y0, x1, y1 = box_um
    cell_w = (x1 - x0) / len(text)
    out = kdb.Region()
    dbu = None
    for i, ch in enumerate(text):
        t = gf.components.text(ch, size=100.0, layer=layer("TEXT_MARK"), justify="left")
        r = kdb.Region(t.begin_shapes_rec(t.kcl.layer(*layer("TEXT_MARK"))))
        b = r.bbox()
        dbu = t.kcl.dbu
        mag = (y1 - y0) / (b.height() * dbu)
        cx = x0 + (i + 0.5) * cell_w
        r.transform(kdb.ICplxTrans(mag, 0, False, round(cx / dbu - (b.left + b.width() / 2) * mag),
                                   round(y0 / dbu - b.bottom * mag)))
        out += r
    c = gf.Component(name=name)
    add_region(c, out, "TEXT_MARK")
    return c


def squares(name: str, pts: Sequence[tuple[float, float]], outer: float, inner: float) -> gf.Component:
    c = gf.Component(name=name)
    o = region([box(x - outer / 2, y - outer / 2, x + outer / 2, y + outer / 2) for x, y in pts])
    i = region([box(x - inner / 2, y - inner / 2, x + inner / 2, y + inner / 2) for x, y in pts])
    add_region(c, o - i, "SQUARE")
    c.info["count"] = len(pts)
    return c


def trench(name: str, p0: tuple[float, float], p1: tuple[float, float], width: float) -> gf.Component:
    c = gf.Component(name=name)
    a, b = np.asarray(p0, float), np.asarray(p1, float)
    u = (b - a) / np.hypot(*(b - a))
    n = np.array([-u[1], u[0]]) * width / 2
    add_region(c, region([[tuple(a - n), tuple(b - n), tuple(b + n), tuple(a + n)]]), "TRENCH")
    return c


def frame_box(name: str, bbox: tuple[float, float, float, float], t: float, layer_name: str) -> gf.Component:
    c = gf.Component(name=name)
    add_region(c, frame(*bbox, t), layer_name)
    return c
