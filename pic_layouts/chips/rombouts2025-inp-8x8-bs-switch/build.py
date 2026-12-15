"""Top assembly of the Rombouts et al. 8 x 8 InP broadcast-and-select switch -> outputs/layout.gds.

Hierarchy = netlist blocks: top `rombouts2025_inp_8x8_bs_switch` > split1-8, comb1-8, fabric, metal, marks
(blocks/assemble.py, blocks/marks.py) > unit cells (cells/devices.py) and route cells (cells/wg.py). Instance names =
netlist ids. Geometry: blocks/plan.py from config/placement.yaml and config/cells.yaml. The die outline (DIE) is drawn
in the top from scale.yaml die_px.

Guards (the build stops when one fails):
  - the merged WG has as many separate pieces as the plan has optical networks (links joined by shared devices); one more
    means a gap, one fewer a short between guides;
  - two different guides keep config/cells.yaml xsection.min_guide_gap edge to edge, except inside a crossing cell and where
    the two arms of one MMI leave it (guide_gaps);
  - every lead of placement.yaml joins its pad to its SOA contact on one metal island, and the pads without a lead are
    the ones listed there (lead_islands);
  - a bend under the 100 um platform minimum belongs to a route piece named in cells.yaml tight_bends (blocks/plan.py).

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/rombouts2025-inp-8x8-bs-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "rombouts2025_inp_8x8_bs_switch"
ORDER = (*(f"split{k}" for k in range(1, 9)), *(f"comb{k}" for k in range(1, 9)), "fabric", "metal", "marks")


def networks(p) -> int:
    """Number of connected optical networks in the plan (devices and wire pieces joined at ports)."""
    parent: dict[str, str] = {}

    def find(a: str) -> str:
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for d in p.devs.values():
        if d.kind != "pad":
            find(d.id)
    for w in p.wires:
        for e in (w.a, w.b):
            if e:
                parent[find(w.id)] = find(e[0])
        find(w.id)
    return len({find(a) for a in parent})


def core_pieces(top: gf.Component) -> int:
    li = top.kcl.layout.find_layer(*chipcfg.layer("WG"))
    return kdb.Region(top.kdb_cell.begin_shapes_rec(li)).merged().count()


def guide_gaps(top: gf.Component, p, gap: float) -> tuple[list[str], float]:
    """Places where two route pieces come closer than `gap` um, outside the crossings and the first cells.yaml
    mmi1x2.arm_zone um of the arms of an MMI, and the largest spacing limit the drawing passes (0.2 um steps).
    Route pieces never touch each other: a device sits between any two of them."""
    from .cells.common import params, region

    dbu, ly = top.kcl.dbu, top.kcl.layout
    li = ly.find_layer(*chipcfg.layer("WG"))
    r = kdb.Region()
    r.merged_semantics = False
    for w in p.wires:  # route cells are drawn in chip coordinates; one polygon per piece
        for q in kdb.Region(ly.cell(f"{w.family}_{w.id}").begin_shapes_rec(li)).merged().each():
            r.insert(q)
    z = float(params("mmi1x2")["arm_zone"])
    m = 2.0  # um around a crossing cell: guides meeting at 60 deg are still close just outside it
    boxes = []
    for d in p.devs.values():
        if d.kind == "mmi":
            x0, y0, x1, y1 = d.bbox
            a, b = (x0 - z, x1) if d.rot == 180 else (x0, x1 + z)
            boxes.append([(a, y0 - 8), (b, y0 - 8), (b, y1 + 8), (a, y1 + 8)])
        elif d.kind == "crossing":
            x0, y0, x1, y1 = d.bbox
            boxes.append([(x0 - m, y0 - m), (x1 + m, y0 - m), (x1 + m, y1 + m), (x0 - m, y1 + m)])
    skip = region(boxes).merged()

    def closer_than(g: float) -> list[str]:
        hits = kdb.Region(
            [ep.polygon(0) for ep in r.isolated_check(round(g / dbu), False, kdb.Region.Euclidian).each()]
        )
        hits.merged_semantics = False
        px = [
            chipcfg.active().frame.um_to_px(q.bbox().center().x * dbu, q.bbox().center().y * dbu)
            for q in hits.not_inside(skip).each()
        ]
        return sorted({f"({x:.0f}, {y:.0f})" for x, y in px})

    near = closer_than(gap)
    low = gap
    while not near and low < 12.0:
        hit = closer_than(low + 0.2)
        if hit:
            print(f"closest guides at px {hit[:4]}")
            break
        low = round(low + 0.2, 1)
    return near, low


def lead_islands(top: gf.Component, p) -> list[str]:
    """Leads whose pad and SOA contact do not lie on one merged metal island."""
    dbu = top.kcl.dbu
    li = top.kcl.layout.find_layer(*chipcfg.layer("M3"))
    isl = list(kdb.Region(top.kdb_cell.begin_shapes_rec(li)).merged().each())

    def at(x: float, y: float) -> set[int]:
        pt = kdb.Point(round(x / dbu), round(y / dbu))
        return {k for k, q in enumerate(isl) if q.bbox().contains(pt) and q.inside(pt)}

    bad = [t.id for t in p.leads if not at(*p.devs[t.pad].xy) & at(*p.devs[t.soa].xy)]
    pads = {d.id: at(*d.xy) for d in p.devs.values() if d.kind == "pad"}
    soas = set().union(*(at(*d.xy) for d in p.devs.values() if d.kind == "soa"))
    used = {t.pad for t in p.leads}
    return bad + [f"{k} touches an SOA contact without a lead" for k, v in pads.items() if k not in used and v & soas]


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import build_blocks
    from .blocks.marks import build_marks
    from .blocks.plan import plan
    from .cells.common import add_region, params, region

    p = plan()
    blocks = build_blocks(p)
    blocks["marks"] = build_marks()
    if set(blocks) != set(ORDER):
        raise ValueError(f"blocks {sorted(blocks)} differ from {ORDER}")
    top = gf.Component(name=TOP)
    for b in ORDER:
        top.add_ref(blocks[b], name=b)
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    add_region(top, region([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]), "DIE")
    n, want = core_pieces(top), networks(p)
    print(f"merged WG core: {n} pieces, plan: {want} optical networks")
    if n != want:
        raise ValueError(f"merged WG core has {n} pieces, the plan {want} optical networks (gap or short)")
    g = float(params("xsection")["min_guide_gap"])
    near, low = guide_gaps(top, p, g)
    loose = lead_islands(top, p)
    print(
        f"guides at least {low:.1f} um apart edge to edge outside crossings and MMI arms (guard {g} um); leads off their pad or SOA: {len(loose)}"
    )
    if near or loose:
        raise ValueError(f"guides closer than {g} um at px {near[:8]}; leads: {loose[:8]}")
    return top


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote outputs/{out.name} top={c.name} cells={len(c.called_cells()) + 1}")


if __name__ == "__main__":
    main()
