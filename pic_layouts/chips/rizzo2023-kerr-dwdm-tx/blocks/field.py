"""Field blocks: three classes of dummy fill and the university text.

Large squares (FILL): measured centroids (config/fill.yaml, fill_scan.py), drawn as references to one unit cell, in
arrays where neighbours sit on one row; a square closer than `fill.wg_margin_um` to a waveguide is dropped whole. They
also sit over d.c. traces, as on the picture. Fine squares (FILL_M): regular grid below the die picture's resolution,
kept out of windows around the waveguides, the metal, the pads, the text and the large squares. Smallest squares
(FILL_S): resolved on the modulator close-up only, drawn over the close-up field of each modulator where no fine square
covers them. Both fine classes are cell arrays (one array per block of equal row runs), never flat polygons.

Text: "COLUMBIA UNIVERSITY / IN THE CITY OF NEW YORK" in a plain font fitted into the measured boxes (the original
typeface is not reproduced); the crown emblem beside it is withheld (artwork, not a device).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg, geom

from ..cells import devices as dv
from ..cells.common import add_region, box, layer, params, region
from . import geo
from .plan import P, raw


def _unit(name: str, size: float, layer_name: str) -> gf.Component:
    c = gf.Component(name=name)
    add_region(c, region([box(-size / 2, -size / 2, size / 2, size / 2)]), layer_name)
    return c


def _rec(top: gf.Component, names: list[str]) -> kdb.Region:
    r = kdb.Region()
    for n in names:
        r.insert(kdb.Region(top.kdb_cell.begin_shapes_rec(top.kcl.layer(*layer(n)))))
    return r.merged()


def fill_block(top: gf.Component) -> gf.Component:
    """Large squares at their measured centres. A square that would reach past the die edge is moved inside it; one that
    comes too close to a guide is left out whole and listed."""
    f, fp = chipcfg.active().load("fill.yaml"), params("fill")
    s, dbu = float(fp["size_um"]), top.kcl.dbu
    c, unit = gf.Component(name="fill"), _unit("fill_sq", s, "FILL")
    keep = _rec(top, ["WG", "SIN"]).sized(round(float(fp["wg_margin_um"]) / dbu))
    # a port on the square makes each one a checked island (config/checks.yaml: open by design, never joined to a net)
    unit.add_port("e1", center=(0.0, 0.0), width=1.0, orientation=0, layer=layer("FILL"), port_type="electrical")
    h = round(s / 2 / dbu)
    die = _rec(top, ["FLOORPLAN"]).bbox()
    lo, hi = np.array([die.left + h, die.bottom + h]), np.array([die.right - h, die.top - h])
    boxes, pts, px, moved = kdb.Region(), [], [], 0.0
    for yp, xs in f["rows"].items():
        for xp in xs:
            q0 = np.round(P(float(xp), float(yp)) / dbu).astype(int)
            q = np.clip(q0, lo, hi)
            moved = max(moved, float(np.abs(q - q0).max()) * dbu)
            px.append((float(xp), float(yp)))
            pts.append(q)
            boxes.insert(kdb.Box(int(q[0]) - h, int(q[1]) - h, int(q[0]) + h, int(q[1]) + h))
    boxes.merged_semantics = False
    ok = {(b.bbox().center().x, b.bbox().center().y) for b in boxes.not_interacting(keep).each()}
    n, left_out = 0, []
    for q, at in zip(pts, px, strict=True):
        if (int(q[0]), int(q[1])) not in ok:
            left_out.append(at)
        else:
            c.kdb_cell.insert(kdb.CellInstArray(unit.kdb_cell.cell_index(), kdb.Trans(int(q[0]), int(q[1]))))
            n += 1
    if moved > 1.0:  # more than a third of a pixel: not a rounding of the measured position
        raise ValueError(f"a large square lies {moved:.2f} um past the die edge")
    c.info["squares"], c.info["dropped"] = n, len(left_out)
    print(f"large fill: {n} squares, largest shift at the die edge {moved:.3f} um; left out beside a guide (px): {left_out}")
    return c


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


def _sites(ox: float, oy: float, p: float, size: float, bx: tuple[float, float, float, float], dbu: float):
    h = size / 2
    um = lambda v: round(v / dbu)  # noqa: E731
    r = kdb.Region()
    r.merged_semantics = False
    for j in range(math.ceil((bx[1] + h - oy) / p), math.floor((bx[3] - h - oy) / p) + 1):
        cy = oy + j * p
        for i in range(math.ceil((bx[0] + h - ox) / p), math.floor((bx[2] - h - ox) / p) + 1):
            cx = ox + i * p
            r.insert(kdb.Box(um(cx - h), um(cy - h), um(cx + h), um(cy + h)))
    return r


def _windows() -> list[tuple[np.ndarray, np.ndarray]]:
    """Corner pairs (um) of the fine-fill windows measured on the die (config/placement.yaml `windows`)."""
    w, r, out = raw()["windows"], raw()["rmzi"], []
    for u in ("L1", "U1"):
        x, y, sg = float(r[u]["x"]), float(r[u]["y"]), -1.0 if r[u]["mirror"] else 1.0
        out += [(P(x + b[0], y + sg * b[1]), P(x + b[2], y + sg * b[3])) for b in w["stage1"]]
    b = params("fine_fill")["split4_window_um"]
    out += [(geo.rmzi_to_die(u, (b[0], b[1])), geo.rmzi_to_die(u, (b[2], b[3]))) for u in geo.RMZI if u not in ("L1", "U1")]
    d0, d1 = w["bus_tap_dx"]
    for b, (y0, y1) in w["bus_tap_dy"].items():
        x, y = raw()["loops"]["tap_split"][b]
        out.append((P(x + d0, y + y0), P(x + d1, y + y1)))
    out += [(P(b[0], b[1]), P(b[2], b[3])) for b in w["bus"]]
    x3 = geo.rmzi_split3_x()
    for u in geo.RMZI:
        out += [(geo.rmzi_to_die(u, (x3 + b[0], b[1])), geo.rmzi_to_die(u, (x3 + b[2], b[3]))) for b in params("fine_fill")["split3_window_um"]]
    e = raw()["edge"]
    for y in e["y"]:
        out += [(P(x0, y - h), P(e["x_facet"], y + h)) for x0, h in w["edge_half"]]
    return out


def fine_fill_blocks(top: gf.Component) -> tuple[gf.Component, gf.Component]:
    """FILL_M and FILL_S blocks for the assembled top (keep-out windows read from its shapes)."""
    f, t = params("fine_fill"), params("tiny_fill")
    dbu = top.kcl.dbu
    um = lambda v: round(float(v) / dbu)  # noqa: E731
    keep = _rec(top, ["WG", "SIN", "SLAB"]).sized(um(f["wg_window_um"]))
    keep += _rec(top, ["M3", "M2", "PADOPEN", "LOGO"]).sized(um(f["metal_margin_um"]))
    keep += _rec(top, ["FILL"]).sized(-um(f["fill_hidden_um"]))
    cw, (cx_cap, cx_lead) = float(f["comb_window_um"]), f["comb_window_x_um"]  # around the phase-shifter combs (their leads excluded)
    cx_far, dy_far = f["comb_window_lead_um"]
    q, ps, c_ = dv.Px(params("phase_shifter")["origin_px"], dv.scale("phaseshifter")), params("phase_shifter"), geo.rmzi_px()
    for u in geo.RMZI:
        for which, sg, hx in (("arm", -1.0, params("rmzi")["top"]["heater_x"]), ("ring", 1.0, params("rmzi")["ring"]["heater_x"])):
            xc, yc = c_.x(hx), geo.rmzi_heater_y(which)
            x0, x1 = xc + q.x(ps["body_px"][0]), xc + q.x(ps["body_px"][1])
            for cx, dy in ((cx_cap, q.y(ps["finger_y_px"][0]) + cw), (cx_lead, q.y(ps["finger_y_px"][1]) - cw), (cx_far, -dy_far)):
                a, z = geo.rmzi_to_die(u, (x0 - cx, yc)), geo.rmzi_to_die(u, (x1 + cx, yc + sg * dy))
                b = kdb.DBox(min(a[0], z[0]), min(a[1], z[1]), max(a[0], z[0]), max(a[1], z[1]))
                keep.insert(b.to_itype(dbu))
    keep += _rec(top, ["PADOPEN"]).sized(um(float(f["pad_margin_um"]) + float(params("dc_pad")["open_inset_um"])))
    for a, z in _windows():
        keep.insert(kdb.DBox(min(a[0], z[0]), min(a[1], z[1]), max(a[0], z[0]), max(a[1], z[1])).to_itype(dbu))
    keep.merge()
    die = _rec(top, ["FLOORPLAN"]).bbox().to_dtype(dbu)
    dm = float(f["die_margin_um"])
    bx = (die.left + dm, die.bottom + dm, die.right - dm, die.top - dm)
    p, s = float(f["pitch_um"]), float(f["size_um"])
    o = geo.mod_centre("D", 4) + np.array(f["anchor_um"], float)
    cm, um_ = gf.Component(name="fill_m"), _unit("fill_m_sq", s, "FILL_M")
    ok = _sites(o[0], o[1], p, s, bx, dbu).not_interacting(keep)
    cm.info["squares"], cm.info["arrays"] = _place_arrays(cm, um_, ok, o[0], o[1], p, dbu)
    # smallest squares around each modulator
    cs, us = gf.Component(name="fill_s"), _unit("fill_s_sq", float(t["size_um"]), "FILL_S")
    q = dv.mod_px()
    x0, y0, x1, y1 = (float(v) for v in t["field_px"])
    fine = ok.merged()
    n = m = 0
    for b in geo.BANKS:
        sg = -1.0 if geo.rotated(b) else 1.0
        for k in range(1, geo.N_MOD + 1):
            a, z = geo.mod_to_die(b, k, q.p((x0, y1))), geo.mod_to_die(b, k, q.p((x1, y0)))
            w = (min(a[0], z[0]), min(a[1], z[1]), max(a[0], z[0]), max(a[1], z[1]))
            o = geo.mod_centre(b, k) + sg * np.array(t["anchor_um"], float)
            win = kdb.Region(kdb.DBox(*w).to_itype(dbu))
            st = _sites(o[0], o[1], float(t["pitch_um"]), float(t["size_um"]), w, dbu)
            st = st.not_interacting(keep & win).not_interacting(fine & win)
            i, j = _place_arrays(cs, us, st, o[0], o[1], float(t["pitch_um"]), dbu)
            n, m = n + i, m + j
    cs.info["squares"], cs.info["arrays"] = n, m
    return cm, cs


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


def logos_block() -> gf.Component:
    g = raw()["logo"]
    c, art = gf.Component(name="logos"), gf.Component(name="logo_cu_art")
    add_region(art, _text_region(g["text1"]["text"], g["text1"]["box"]), "LOGO")
    add_region(art, _text_region(g["text2"]["text"], g["text2"]["box"]), "LOGO")
    c.add_ref(art, name="logo_cu")
    return c


def outline(c: gf.Component) -> None:
    """Picture extent up to the right die edge on FLOORPLAN."""
    add_region(c, region([box(*geom.bbox_px_to_um(chipcfg.active().die_bbox_px()))]), "FLOORPLAN")
