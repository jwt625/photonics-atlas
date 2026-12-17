"""Field blocks: trench columns, the band along the upper die edge, two classes of dummy fill, picture outline.

Fill: both classes sit on one square lattice [measured: tunable-coupler close-up and die], drawn as cell arrays. A site
is kept when its pair of squares stays `fill.margin_um` away from guides, metal and trench openings; around the grating couplers
the picture shows stepped windows, drawn as boxes. Most separate blocks have a lattice position of their own on the picture
[measured]: `fill.runs` single columns, `fill.blocks` rectangles, `fill.stepped` small stepped blocks, `fill.shifted` larger ones
(own position and margin, same rule), `fill.tc_pairs` pairs read one by one on the tunable-coupler close-up. They replace the pairs of the large lattice there.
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
from .plan import L, X, Y, raw


def outline(c: gf.Component) -> None:
    """Picture extent up to the right die edge on FLOORPLAN."""
    add_region(c, region([box(*geom.bbox_px_to_um(chipcfg.active().die_bbox_px()))]), "FLOORPLAN")


def iso_block() -> gf.Component:
    c = gf.Component(name="iso")
    h = float(params("trench")["width_um"]) / 2
    for i, col in enumerate(raw()["trenches"]["columns"], start=1):
        x = X(col["x"])
        k = gf.Component(name=f"trench_column_{i}")
        dv.trench(k, [box(x - h, a, x + h, b) for a, b in geo.column_spans(col)], [box(x, a, x, b) for a, b in geo.column_short(col)])
        c.add_ref(k, name=f"col{i}")
    b = raw()["edge_band_px"]
    k = gf.Component(name="die_edge_band")
    add_region(k, region([box(X(b[0]), Y(b[3]), X(b[2]), Y(b[1]))]), "EDGEBAND")
    c.add_ref(k, name="edge_band")
    return c


def _rec(top: gf.Component, names: list[str]) -> kdb.Region:
    r = kdb.Region()
    for n in names:
        r.insert(kdb.Region(top.kdb_cell.begin_shapes_rec(top.kcl.layer(*layer(n)))))
    return r.merged()


def _place_arrays(c: gf.Component, unit: gf.Component, ok: set[tuple[int, int]], ox: float, oy: float, p: float) -> tuple[int, int]:
    """Insert the kept lattice sites (column, row) as 2D cell arrays, row runs merged down the columns; returns
    (sites, arrays)."""
    rows: dict[int, list[int]] = {}
    for i, j in ok:
        rows.setdefault(j, []).append(i)
    rects: list[list[int]] = []
    open_: dict[tuple[int, int], list[int]] = {}
    for j in sorted(rows):
        xs = sorted(rows[j])
        runs, s0 = [], xs[0]
        for a, b in zip(xs, xs[1:] + [None], strict=True):
            if b is None or b != a + 1:
                runs.append((s0, a - s0 + 1))
                s0 = b
        nxt = {}
        for r in runs:
            prev = open_.get(r)
            if prev is not None and prev[2] + prev[3] == j:
                prev[3] += 1
                nxt[r] = prev
            else:
                rects.append([r[0], r[1], j, 1])
                nxt[r] = rects[-1]
        open_ = nxt
    for i0, n, j0, m in rects:
        c.kdb_cell.insert(
            kdb.DCellInstArray(unit.kdb_cell.cell_index(), kdb.DTrans(ox + i0 * p, oy + j0 * p), kdb.DVector(p, 0), kdb.DVector(0, p), n, m)
        )
    return len(ok), len(rects)


def _clear_sites(ox: float, oy: float, p: float, size: float, bx, keep: kdb.Region, dbu: float) -> set[tuple[int, int]]:
    """Lattice sites (column, row) whose square lies in the field box and clear of the keep-out region."""
    h, r = size / 2, kdb.Region()
    for j in range(math.ceil((bx[1] + h - oy) / p), math.floor((bx[3] - h - oy) / p) + 1):
        for i in range(math.ceil((bx[0] + h - ox) / p), math.floor((bx[2] - h - ox) / p) + 1):
            cx, cy = ox + i * p, oy + j * p
            r.insert(kdb.Box(*(round(v / dbu) for v in (cx - h, cy - h, cx + h, cy + h))))
    out = set()
    for q in r.not_interacting(keep).each():  # the squares of one class never touch
        k = q.bbox().center()
        out.add((round((k.x * dbu - ox) / p), round((k.y * dbu - oy) / p)))
    return out


def _keep_out(top: gf.Component, margin: float) -> kdb.Region:
    """Area without squares: guides, metal and trench openings grown by the margin, and the windows of the picture."""
    f, dbu = params("fill"), top.kcl.dbu
    m = round(margin / dbu)
    # between two arm steps the squares come closer to the guides: boxes of one step width there
    half = float(params("waveguide")["arm_radius_um"]) * 1.05
    ys = [geo.level(0, 4) - 10.0, geo.level(3, 1) + 10.0]
    steps = kdb.Region([kdb.DBox(X(x) - half, ys[0], X(x) + half, ys[1]).to_itype(dbu) for x in raw()["arms"]["step_x"]])
    arms = _rec(top, ["WG"]) & steps
    bodies = _rec(top, ["WG"]) - steps + _rec(top, ["M2", "M1", "TRENCH"])
    keep = bodies.smoothed(round(0.02 / dbu)).sized(m, 2)  # 20 nm: fewer arc points, the same squares
    keep += arms.sized(round(float(f["step_margin_um"]) / dbu), 2)
    for k in range(1, 13):
        q = geo.gc_neck(k)
        for n, (x0, x1, y) in enumerate(f["gc_window_px"]):
            y = f["gc_window_low_px"].get(k, y) if n == 0 else y
            keep.insert(kdb.DBox(q[0] + L(x0), q[1] - L(y), q[0] + L(x1), q[1] + L(y)).to_itype(dbu))
    for b in f["other_window_px"]:
        keep.insert(kdb.DBox(X(b[0]), Y(b[3]), X(b[2]), Y(b[1])).to_itype(dbu))
    return keep.merged()


def _connected(ok: set[tuple[int, int]]) -> set[tuple[int, int]]:
    """Sites joined to site (0, 0) over edges or corners."""
    out, todo = {(0, 0)} & ok, [(0, 0)]
    if not out:
        raise ValueError("no pair of squares at the given point of a shifted fill block")
    while todo:
        i, j = todo.pop()
        new = {(i + u, j + v) for u in (-1, 0, 1) for v in (-1, 0, 1)} & ok - out
        out |= new
        todo += new
    return out


def _own_lattices(pair_sites) -> list[tuple[np.ndarray, set[tuple[int, int]]]]:
    """Blocks with a lattice of their own: (centre of pair (0, 0), sites as (column, row upwards))."""
    f, out = params("fill"), []
    p, (_, y0, _, y1) = float(f["pitch_um"]), f["field_px"]
    for r in f["runs"]:  # measured from the first to the last row: centred between them
        m = int(r["rows"])
        out.append((np.array([X(r["x"]), (Y(r["y"][0]) + Y(r["y"][1])) / 2 - (m - 1) * p / 2]), {(0, j) for j in range(m)}))
    for r in f["blocks"]:
        out.append((np.array([X(r["at"][0]), Y(r["at"][1])]), {(i, -j) for i in range(int(r["cols"])) for j in range(int(r["rows"]))}))
    for r in f["stepped"]:
        out.append((np.array([X(r["at"][0]), Y(r["at"][1])]), {(i, -j) for j, (u, v) in enumerate(r["rows"]) for i in range(u, v + 1)}))
    for r in f["shifted"]:
        o = np.array([X(r["at"][0]), Y(r["at"][1])])
        s = _connected(pair_sites(o, float(r["margin_um"])))
        hi, lo = Y(r.get("y_min", y0)), Y(r.get("y_max", y1))  # y down in px
        out.append((o, {(i, j) for i, j in s if lo < o[1] + j * p < hi}))
    u, org = float(params("scales")["tc"]), np.array(params("phase_shifter")["origin_px"], float)
    for r in f["tc_pairs"]:
        s = {(i, -j) for j, a, b in r["rows"] for i in range(a, b + 1)}
        for k in r["units"]:
            out.append((geo.tc_centre(k) + (np.array(r["at"], float) - org) * (u, -u), s))
    return out


def fill_blocks(top: gf.Component) -> tuple[gf.Component, gf.Component]:
    f, dbu = params("fill"), top.kcl.dbu
    x0, y0, x1, y1 = f["field_px"]
    bx = (X(x0), Y(y1), X(x1), Y(y0))
    p, off = float(f["pitch_um"]), np.array(f["offset_b_um"], float)
    classes = (("fill_a", "A", float(f["size_a_um"]), -off / 2), ("fill_b", "B", float(f["size_b_um"]), off / 2))

    keeps: dict[float, kdb.Region] = {}

    def pair_sites(mid: np.ndarray, margin: float, whole: bool = False) -> set[tuple[int, int]]:
        # a cream square and its dark-edged neighbour come as a pair: both are kept or both left out
        if margin not in keeps:
            keeps[margin] = _keep_out(top, margin)
        keep, b = keeps[margin], bx
        if not whole:  # only the free area around the given point
            free = kdb.Region(kdb.DBox(*bx).to_itype(dbu)) - keep
            at = free.interacting(kdb.Region(kdb.DBox(mid[0] - 1, mid[1] - 1, mid[0] + 1, mid[1] + 1).to_itype(dbu))).bbox().to_dtype(dbu)
            b = (at.left, at.bottom, at.right, at.top)
        return set.intersection(*(_clear_sites(*(float(v) for v in mid + o), p, s, b, keep, dbu) for _, _, s, o in classes))

    mid = np.array(f["anchor_um"], float) + geo.tc_centre(3) + off / 2
    ok = pair_sites(mid, float(f["margin_um"]), whole=True)
    gone = [(X(b[0]), Y(b[3]), X(b[2]), Y(b[1])) for b in f["drop_px"]]  # pairs the picture does not have
    ok = {(i, j) for i, j in ok if not any(b[0] < mid[0] + i * p < b[2] and b[1] < mid[1] + j * p < b[3] for b in gone)}
    own = _own_lattices(pair_sites)
    for o, sites in own:
        sites -= {(i, j) for i, j in sites if any(b[0] < o[0] + i * p < b[2] and b[1] < o[1] + j * p < b[3] for b in gone)}
    for o, sites in own:  # replaces the pairs of the large lattice up to 1.5 pitches around it
        q = (o - mid) / p
        for a, b in sites:
            cols = range(math.ceil(q[0] + a - 1.5), math.floor(q[0] + a + 1.5) + 1)
            ok -= {(i, j) for i in cols for j in range(math.ceil(q[1] + b - 1.5), math.floor(q[1] + b + 1.5) + 1)}
    out = []
    for n, cls, s, d in classes:
        c, u = gf.Component(name=n), gf.Component(name=f"{n}_sq")
        add_region(u, region([box(-s / 2, -s / 2, s / 2, s / 2)]), f"FILL_{cls}")
        count = [_place_arrays(c, u, v, *(round(float(w), 3) for w in o + d), p) for o, v in [(mid, ok), *own]]
        c.info["squares"], c.info["arrays"] = (sum(v[k] for v in count) for k in (0, 1))
        out.append(c)
    return out[0], out[1]
