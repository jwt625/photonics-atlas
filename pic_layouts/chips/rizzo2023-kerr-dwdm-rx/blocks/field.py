"""Field blocks: dummy fill (config/fill.yaml, measured by fill_scan.py) and the logos.

Fine fill (the two fine classes of the insets, below the die picture's resolution; config/cells.yaml `fine_fill`): a
square grid of 1.8 um squares (FILL_M) and 0.9 um squares centred between them (FILL_S), on fixed lattices across the
picture, kept out of windows around the waveguides (Si, Si3N4, Ge), the metal, pad openings, logos and the large fill
squares and the two logo windows. The grid phase is the global estimate outside the zones of `fine_fill.zones` and the
phase fitted on an inset inside each zone. Drawn as cell arrays (one array per block of equal row runs), never as flat
polygons. Large squares: measured centroids; a square in a logo window or touching a waveguide window is dropped whole.

Logos (metal on the picture, not connected): drawn as on the pictured die with plain-font text fitted into each
measured text box (the original typefaces are not reproduced), the DARPA outline ellipse and the DARPA letters as
outlines (clear letters with pink edges on the picture). The two crown emblems
and the globe artwork inside the DARPA ellipse are withheld (artwork, not a device). FILL and LOGO are not conductors.
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg

from ..cells.common import add_region, box, layer, params, region
from . import geo
from .plan import P, raw


def logo_windows() -> list[tuple[float, float, float, float]]:
    """Fill-free rectangles around the Lightwave and Columbia logos (um, x0, y0, x1, y1)."""
    lg = raw()["logos"]
    out = []
    for k in ("lrl_window", "cu_window"):
        x0, y0, x1, y1 = (float(v) for v in lg[k])
        (ax, ay), (bx, by) = P(x0, y1), P(x1, y0)
        out.append((ax, ay, bx, by))
    return out


def fill_block(top: gf.Component) -> gf.Component:
    """Large squares at their measured centroids; a square inside a logo window or within `wg_margin_um` of a
    waveguide (Si, Si3N4, Ge) is dropped whole, never clipped."""
    f = chipcfg.active().load("fill.yaml")
    fp = params("fill")
    s = float(fp["size_um"])
    dbu = top.kcl.dbu
    c = gf.Component(name="fill")
    r = kdb.Region()
    for xp, yp in f["centres_px"]:
        cx, cy = P(float(xp), float(yp))
        r.insert(kdb.DBox(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2).to_itype(dbu))
    keep = _rec(top, ["WG", "SIN", "GE"]).sized(round(float(fp["wg_margin_um"]) / dbu))
    for w in logo_windows():
        keep.insert(kdb.DBox(*w).to_itype(dbu))
    n0 = r.count()
    r = r.not_interacting(keep)
    add_region(c, r, "FILL")
    c.info["squares"] = r.count()
    c.info["dropped"] = n0 - r.count()
    return c


def _unit(name: str, size: float, layer_name: str) -> gf.Component:
    c = gf.Component(name=name)
    add_region(c, region([box(-size / 2, -size / 2, size / 2, size / 2)]), layer_name)
    return c


def _rec(top: gf.Component, names: list[str]) -> kdb.Region:
    r = kdb.Region()
    for n in names:
        r.insert(kdb.Region(top.kdb_cell.begin_shapes_rec(top.kcl.layer(*layer(n)))))
    return r.merged()


def fine_fill_blocks(top: gf.Component) -> tuple[gf.Component, gf.Component]:
    """FILL_M and FILL_S blocks for the assembled top (keep-out windows read from its shapes)."""
    f = params("fine_fill")
    dbu = top.kcl.dbu
    p = float(f["pitch_um"])
    um = lambda v: round(float(v) / dbu)  # noqa: E731
    keep = _rec(top, ["WG", "SIN", "GE"]).sized(
        um(float(f["wg_window_um"]) - float(params("waveguide")["width_um"]) / 2)
    )
    keep += _rec(top, ["M3", "PADOPEN", "LOGO", "SLOT", "HEATER", "HEATER_C"]).sized(um(f["metal_margin_um"]))
    keep += _rec(top, ["FILL"]).sized(um(f["fill_margin_um"]))
    for w in logo_windows():
        keep.insert(kdb.DBox(*w).to_itype(dbu))
    # below each filter the window follows the straight bus line, not the bus's dip toward the ring (ring inset)
    rg = params("ring")
    ww, half, by = float(f["wg_window_um"]), float(rg["dip_half_um"]), float(rg["bus_y_um"])
    for b in "ABCD":
        for k in range(1, 9):
            cx, cy = (float(v) for v in geo.ring_centre(b, k))
            keep.insert(kdb.DBox(cx - half, cy + by - ww, cx + half, cy + by).to_itype(dbu))
    die = _rec(top, ["FLOORPLAN"]).bbox().to_dtype(dbu)
    dm = float(f["die_margin_um"])
    x0, y0, x1, y1 = die.left + dm, die.bottom + dm, die.right - dm, die.top - dm
    zones = []
    for z in f.get("zones", []):
        bx0, by0, bx1, by1 = (float(v) for v in z["box_px"])
        (ax, ay), (bx, by) = P(bx0, by1), P(bx1, by0)
        zones.append(((ax, ay, bx, by), tuple(float(v) for v in z["phase_um"])))
    zone_boxes = [zb for zb, _ in zones]
    out = []
    for nm, lay, size, off in (
        ("fill_m", "FILL_M", float(f["metal_um"]), (0.0, 0.0)),
        ("fill_s", "FILL_S", float(f["small_um"]), tuple(float(v) * p for v in f["small_offset"])),
    ):
        h = size / 2
        unit = _unit(f"{nm}_sq", size, lay)
        c = gf.Component(name=nm)
        n_sq = n_arr = 0
        # one lattice per phase: the global phase outside the zones, each zone's fitted phase inside its box
        for zb, ph in [(None, (float(f["phase_um"][0]), float(f["phase_um"][1])))] + zones:
            ox = die.left + ph[0] + off[0] + p / 2
            oy = die.bottom + ph[1] + off[1] + p / 2
            lx0, ly0, lx1, ly1 = (
                (x0, y0, x1, y1) if zb is None else (max(x0, zb[0]), max(y0, zb[1]), min(x1, zb[2]), min(y1, zb[3]))
            )
            i0_, i1_ = math.ceil((lx0 + h - ox) / p), math.floor((lx1 - h - ox) / p)
            j0_, j1_ = math.ceil((ly0 + h - oy) / p), math.floor((ly1 - h - oy) / p)
            sites = kdb.Region()
            for j in range(j0_, j1_ + 1):
                cy = oy + j * p
                for i in range(i0_, i1_ + 1):
                    cx = ox + i * p
                    if zb is None and any(b[0] - h < cx < b[2] + h and b[1] - h < cy < b[3] + h for b in zone_boxes):
                        continue
                    sites.insert(kdb.Box(um(cx - h), um(cy - h), um(cx + h), um(cy + h)))
            ok = sites.not_interacting(keep)
            sq, arr = _place_arrays(c, unit, ok, ox, oy, p, dbu)
            n_sq += sq
            n_arr += arr
        c.info["squares"] = n_sq
        c.info["arrays"] = n_arr
        out.append(c)
    return out[0], out[1]


def _place_arrays(c: gf.Component, unit: gf.Component, ok: kdb.Region, ox: float, oy: float, p: float, dbu: float):
    """Insert the kept lattice sites as 2D cell arrays (row runs merged down the columns); returns (sites, arrays)."""
    rows: dict[int, list[int]] = {}
    for poly in ok.each():
        c_ = poly.bbox().center()
        i, j = round((c_.x * dbu - ox) / p), round((c_.y * dbu - oy) / p)
        rows.setdefault(j, []).append(i)
    rects: list[list[int]] = []  # [i0, n, j0, m]
    open_: dict[tuple[int, int], list[int]] = {}
    for j in sorted(rows):
        xs = sorted(rows[j])
        runs, s0 = [], xs[0]
        for a_, b_ in zip(xs, xs[1:] + [None], strict=True):
            if b_ is None or b_ != a_ + 1:
                runs.append((s0, a_ - s0 + 1))
                s0 = b_
        nxt = {}
        for r in runs:
            prev = open_.get(r)
            if prev is not None and prev[2] + prev[3] == j:
                prev[3] += 1
                nxt[r] = prev
            else:
                rec = [r[0], r[1], j, 1]
                rects.append(rec)
                nxt[r] = rec
        open_ = nxt
    for i0, n, j0, m in rects:
        c.kdb_cell.insert(
            kdb.DCellInstArray(
                unit.kdb_cell.cell_index(),
                kdb.DTrans(ox + i0 * p, oy + j0 * p),
                kdb.DVector(p, 0),
                kdb.DVector(0, p),
                n,
                m,
            )
        )
    return sum(len(v) for v in rows.values()), len(rects)


def _text_region(text: str, bbox_px: list[float]) -> kdb.Region:
    """Plain-font text fitted (uniform scale) into the measured box, centred."""
    t = gf.components.text(text=text, size=10.0, justify="left", layer=layer("LOGO"))
    r = kdb.Region(t.begin_shapes_rec(t.kcl.layer(*layer("LOGO"))))
    bb = r.bbox()
    x0, y1 = P(bbox_px[0], bbox_px[1])
    x1, y0 = P(bbox_px[2], bbox_px[3])
    dbu = t.kcl.dbu
    w, h = bb.width() * dbu, bb.height() * dbu
    sc = min((x1 - x0) / w, (y1 - y0) / h)
    cx, cy = (bb.left + bb.right) / 2 * dbu, (bb.bottom + bb.top) / 2 * dbu
    tr = kdb.DCplxTrans(sc, 0, False, (x0 + x1) / 2 - cx * sc, (y0 + y1) / 2 - cy * sc)
    return r.transformed(kdb.ICplxTrans(tr, dbu))


def _ellipse_ring(bbox_px: list[float], t: float, n: int = 180) -> kdb.Region:
    x0, y1 = P(bbox_px[0], bbox_px[1])
    x1, y0 = P(bbox_px[2], bbox_px[3])
    cx, cy, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    ang = np.linspace(0, 2 * math.pi, n, endpoint=False)
    outer = [(cx + a * math.cos(q), cy + b * math.sin(q)) for q in ang]
    inner = [(cx + (a - t) * math.cos(q), cy + (b - t) * math.sin(q)) for q in ang]
    return region([outer]) - region([inner])


def _outlined(r: kdb.Region) -> kdb.Region:
    """Letters as outlines (the DARPA letters image as clear field inside pink outlines)."""
    t = round(float(params("logo")["letter_outline_um"]) * 1000)  # dbu 0.001 um
    return r - r.sized(-t)


def _logo(name: str, r: kdb.Region) -> gf.Component:
    c = gf.Component(name=name)
    add_region(c, r, "LOGO")
    return c


def logos_block() -> gf.Component:
    g = raw()["logos"]
    c = gf.Component(name="logos")
    c.add_ref(_logo("logo_lrl_art", _text_region("Lightwave Research Laboratory", g["lrl_text"])), name="logo_lrl")
    t = float(params("logo")["frame_um"])
    c.add_ref(
        _logo(
            "logo_darpa_art", _ellipse_ring(g["darpa_ellipse"], t) + _outlined(_text_region("DARPA", g["darpa_text"]))
        ),
        name="logo_darpa",
    )
    c.add_ref(
        _logo(
            "logo_cu_art",
            _text_region("COLUMBIA UNIVERSITY", g["cu_text1"]) + _text_region("IN THE CITY OF NEW YORK", g["cu_text2"]),
        ),
        name="logo_cu",
    )
    return c


def outline(c: gf.Component) -> None:
    """Picture extent on FLOORPLAN (the die edge is not on the picture)."""
    x0, y1 = P(0, 0)
    x1, y0 = P(
        *[float(v) for v in (chipcfg.active().scale["image_px"]["width"], chipcfg.active().scale["image_px"]["height"])]
    )
    add_region(c, region([box(x0, y0, x1, y1)]), "FLOORPLAN")
