"""Top assembly of the barium titanate programmable mesh of Catala-Lahoz et al. (2026) -> outputs/layout.gds.

Hierarchy: top `catalalahoz2026_bto_fppga` > 58 unit cells u00-u57, blocks links, ports, metal, tests, edge
(blocks/assemble.py) and fill > devices (cells/devices.py) and route cells (cells/wg.py). Geometry: blocks/plan.py from
config/placement.yaml and config/cells.yaml.

The two outlines around the guides (CLEAR, CLEAR_OUT) are all cores grown by the measured offsets, drawn in the top as
pieces without holes; the cuts that open the holes lie under the ground strips where one passes. The dummy fill is the
measured list of config/fill.yaml. The build stops if
  - the merged core has another number of pieces than the plan implies (no gap at any seam)
  - the metal on one of the 116 phase-shifter contacts does not run on to its pad or picture edge (drive_leads)
  - one of the 116 arms lacks its broad guide section at its place and length (broad_sections)
  - a fill square touches a guide's clear band, an electrode, a gold strip or a pad (squares do lie under the leads, as
    on the picture)

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/catalalahoz2026-bto-fppga build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import checks, chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "catalalahoz2026_bto_fppga"


def rec(top: gf.Component, names: list[str]) -> kdb.Region:
    from .cells.common import layer

    r = kdb.Region()
    for n in names:
        r.insert(kdb.Region(top.kdb_cell.begin_shapes_rec(top.kcl.layer(*layer(n)))))
    return r.merged()


def drive_leads(top: gf.Component, p) -> str:
    """Guard for the leads: the drawn metal of every phase-shifter contact must run on to a bond pad or to the top or
    bottom edge of the picture, where the plan ends it, and must hold no second contact. Raises otherwise (a deleted or
    cut lead to the picture edge is not seen by the metal checks, whose allowlist names those contacts)."""
    from .cells.common import params

    dbu = top.kcl.dbu
    q = params("ps")
    cy = float(params("arm")["y"]) + float(q["gap"]) / 2 + float(q["side_w"]) / 2
    _, y0, _, y1 = (round(v / dbu) for v in p.misc["window"])
    m2 = rec(top, ["M2"])
    n = {"pad": 0, "top": 0, "bottom": 0}
    seen: dict[str, str] = {}
    bad = []

    def probe(x: float, y: float) -> kdb.Region:
        a, b = round(x / dbu), round(y / dbu)
        return kdb.Region(kdb.Box(a - 100, b - 100, a + 100, b + 100))

    ends = {f"{ld.unit}/{ld.arm}": ld.end for ld in p.leads}
    for u, d in p.units.items():
        for arm, sy in (("n", 1), ("s", -1)):
            net = f"{u}/{arm}"
            piece = m2.interacting(probe(d["xy"][0] + float(q["contact_x"]), d["xy"][1] + sy * cy))
            end = ends.get(net, "")
            if piece.count() != 1:
                bad.append(f"{net}: {piece.count()} metal pieces on the contact")
                continue
            b, key = piece.bbox(), str(piece.bbox())
            if key in seen:
                bad.append(f"{net}: shares its metal with {seen[key]}")
            seen[key] = net
            if end in p.pads:
                ok, kind = not (piece & probe(*p.pads[end].xy)).is_empty(), "pad"
            else:
                ok, kind = (b.top >= y1 if end == "top" else end == "bottom" and b.bottom <= y0), end
            if not ok:
                bad.append(f"{net}: the metal stops before {end or 'any end'}")
            else:
                n[kind] += 1
    if bad or sum(n.values()) != 2 * len(p.units):
        raise SystemExit(f"leads: {len(bad)} of {2 * len(p.units)} drive nets not led out: " + "; ".join(bad[:6]))
    return (
        f"leads: all {sum(n.values())} phase-shifter contacts led out: {n['pad']} to a pad, {n['top']} to the top edge, "
        f"{n['bottom']} to the bottom edge"
    )


def broad_sections(top: gf.Component, p) -> str:
    """Guard for the broad guide sections (GUIDE_WIDE), which no check class covers: one piece per arm, at the length,
    width and place of config/cells.yaml in its cell, inside one barium titanate window, with one core along its middle
    over the whole length. Raises otherwise."""
    from .cells.common import params

    dbu = top.kcl.dbu
    b, ya, w = params("bto"), float(params("arm")["y"]), float(params("xsection")["width"])
    q, hw = float(b["wide_half"]), float(b["wide_width"]) / 2
    wide, bto, wg = (rec(top, [n]) for n in ("GUIDE_WIDE", "BTO", "WG"))
    n_arms = 2 * len(p.units)
    bad = [] if wide.count() == n_arms else [f"{wide.count()} pieces drawn"]

    def area(x: float, y: float, h: float) -> kdb.Region:
        return kdb.Region(kdb.DBox(x - q, y - h, x + q, y + h).to_itype(dbu))

    for u, d in p.units.items():
        x, y = d["xy"]
        for arm, sy in (("n", 1), ("s", -1)):
            want = area(x, y + sy * ya, hw)
            if not (wide.interacting(want) ^ want).is_empty():
                bad.append(f"{u}/{arm}: section missing or off its place")
            elif not (want - bto).is_empty():
                bad.append(f"{u}/{arm}: section leaves its window")
            elif not ((wg & want) ^ area(x, y + sy * ya, w / 2)).is_empty():
                bad.append(f"{u}/{arm}: no single core along the middle of the section")
    if bad:
        raise SystemExit(f"broad guide sections: {len(bad)} findings for {n_arms} arms: " + "; ".join(bad[:6]))
    return f"broad guide sections: all {n_arms} arms, {2 * q:g} um long, inside their windows, core along the middle"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import BLOCKS, build_blocks
    from .blocks.plan import plan
    from .cells import devices as dv
    from .cells.common import add_region, cut_at, hole_free, layer, params, region
    from .cells.wg import clear_cache

    clear_cache()
    p = plan()
    print(
        f"plan: {len(p.units)} unit cells, {len(p.links)} links, {len(p.ports)} optical ports, {len(p.leads)} leads, "
        f"{len(p.pads)} pads, {len(p.gcs)} test couplers"
    )
    blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    cell = dv.puc()
    for u, d in p.units.items():
        top.add_ref(cell, name=u).dmove(d["xy"])
    for b in BLOCKS:
        top.add_ref(blocks[b], name=b)
    for text, xy, lay in p.misc["top_labels"]:
        checks.net_label(top, text, xy, lay)
    dbu = top.kcl.dbu
    print(drive_leads(top, p))
    print(broad_sections(top, p))
    x0, y0, x1, y1 = p.misc["window"]
    win = region([dv.box(x0, y0, x1, y1)])

    wg = rec(top, ["WG"])
    # mesh: every 2 x 2 coupler joins four guides, so links, couplers and arms form one piece with all port guides;
    # each test coupler adds its guide with the taper, and its free teeth
    teeth = kdb.Region(dv.gc_test().kdb_cell.begin_shapes_rec(top.kcl.layer(1, 0))).merged().count() - 1
    want = 1 + len(p.gcs) * (1 + teeth)
    print(
        f"merged core: {wg.count()} pieces, expected {want} (mesh 1, test couplers {len(p.gcs)} x (guide + {teeth} teeth))"
    )
    if wg.count() != want:
        raise SystemExit(f"core pieces {wg.count()}, expected {want}")

    c = params("clear")
    gold = sorted(round((s.box[0] + s.box[2]) / 2 / dbu) for s in p.strips if s.id != "strip_bar")
    bands = {}
    for name, key in (("CLEAR", "inner"), ("CLEAR_OUT", "outer")):
        r = wg.sized(round((float(c[key]) - 0.25) / dbu), 2).merged()
        r = r.sized(1000).sized(-1000).merged() & win  # slots under 2 um between two bands close
        r.smooth(150)  # 0.15 um: the outlines are read to about 1 um
        r = r.merged() & win
        bands[name] = r
        pieces = cut_at(r, gold)  # the cuts that open the holes lie under the ground strips
        pieces.merged_semantics = False
        for q in pieces.each():
            top.shapes(top.kcl.layer(*layer(name))).insert(hole_free(kdb.Region(q)))

    f = params("fill")
    fy = chipcfg.active().load("fill.yaml")
    fr = chipcfg.active().frame
    cf = gf.Component(name="fill")
    pale, inner, shows = [], [], []
    hs, iw, ih = float(f["size"]) / 2, float(f["inner_w"]) / 2, float(f["inner_h"]) / 2
    n_sq = n_dot = 0
    for y, xs in fy["squares"]:
        for x in xs:
            ux, uy = (round(v, 3) for v in fr.px_to_um(float(x), float(y)))
            pale.append(dv.box(ux - hs, uy - hs, ux + hs, uy + hs))
            inner.append(dv.box(ux - iw, uy - ih, ux + iw, uy + ih))
            n_sq += 1
    for y, xs in fy["strip_dots"]:
        for x in xs:
            ux, uy = (round(v, 3) for v in fr.px_to_um(float(x), float(y)))
            inner.append(dv.box(ux - iw, uy - iw, ux + iw, uy + iw))
            n_dot += 1
    for a, b, c1, d in fy["partial"]:
        (ux0, uy0), (ux1, uy1) = fr.px_to_um(float(a), float(d)), fr.px_to_um(float(c1), float(b))
        shows.append(dv.box(round(ux0, 3), round(uy0, 3), round(ux1, 3), round(uy1, 3)))
    rp, ri = region(pale) & win, region(inner) & win
    part = region(shows) - bands["CLEAR"].sized(100)  # read to about 0.5 px: cut back where the drawn band reaches in
    if part.count() != len(shows):
        raise SystemExit(f"fill: {part.count()} pieces from {len(shows)} partly hidden patches")
    print("fill: partly hidden patches drawn, um^2: " + ", ".join(f"{q.area() * dbu * dbu:.0f}" for q in part.each()))
    ri += part
    bad = rp.interacting(bands["CLEAR"]) + ri.interacting(bands["CLEAR"])
    if not bad.is_empty():
        raise SystemExit(f"fill: {bad.count()} shapes inside the clear band, e.g. {bad.bbox().to_dtype(dbu)}")
    bad = rp.interacting(rec(top, ["M1", "M3"]))
    if not bad.is_empty():
        raise SystemExit(
            f"fill: {bad.count()} squares on an electrode, strip or pad, e.g. "
            f"{[b.bbox().to_dtype(dbu).center() for b in list(bad.each())[:4]]}"
        )
    add_region(cf, rp, "FILL")
    add_region(cf, ri, "FILL_IN")
    top.add_ref(cf, name="fill")
    print(
        f"fill: {n_sq} squares, {n_dot} patches in the strips between guides, {len(fy['partial'])} "
        "partly hidden patches"
    )
    add_region(top, win, "DIE")
    return top


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote {out.name} top={c.name} cells={len(c.called_cells()) + 1}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
