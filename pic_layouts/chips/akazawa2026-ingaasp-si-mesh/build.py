"""Top assembly of the InGaAsP / silicon programmable mesh of Akazawa et al. (2026) -> outputs/layout.gds.

Hierarchy: top `akazawa2026-ingaasp-si-mesh` > 24 modules c<column>_m<n> and the blocks io, guides, metal, marks
(blocks/assemble.py) > devices (cells/devices.py) and route cells (cells/wg.py). Geometry: blocks/plan.py from
config/placement.yaml and config/cells.yaml. The build stops if
  - the core has another number of pieces than the plan implies (a gap at a seam, or two guides that touch)
  - the metal has another number of pieces than nets and spare pads
  - membranes, contact openings, thin silicon, coupler gaps or pad contact areas are missing or off their place (guards.py; the
    checks read none of these in full)
  - netlist.yaml is not the output of netlist_gen.py
  - a lead or a common line does not join its pad with its electrode (metal_paths)

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/akazawa2026-ingaasp-si-mesh build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "akazawa2026-ingaasp-si-mesh"


def rec(top: gf.Component, name: str) -> kdb.Region:
    from .cells.common import layer

    return kdb.Region(top.kdb_cell.begin_shapes_rec(top.kcl.layer(*layer(name)))).merged()


def metal_paths(top: gf.Component, p) -> str:
    """Every gate lead joins one pad with its gate and nothing else; every common line two pads with the tabs of its column."""
    dbu = top.kcl.dbu
    m1 = rec(top, "M1")

    def piece(x: float, y: float) -> kdb.Region:
        a, b = round(x / dbu), round(y / dbu)
        return m1.interacting(kdb.Region(kdb.Box(a - 50, b - 50, a + 50, b + 50)))

    pads = {n: kdb.Region(kdb.DBox(x - 1, y - 1, x + 1, y + 1).to_itype(dbu)) for n, (x, y) in p.pads.items()}
    bad, seen = [], {}
    nets = {ld.id: [ld.pad] for ld in p.leads}
    nets |= {f"bus_{c}": sorted(n for n, u in p.pad_use.items() if u == f"bus_{c}") for c in p.buses}
    ends = {ld.id: ld.pts[-1] for ld in p.leads} | {f"bus_{c}": pts[len(pts) // 2] for c, pts in p.buses.items()}
    for n, want in nets.items():
        q = piece(*ends[n])
        got = sorted(k for k, b in pads.items() if not (q & b).is_empty())
        key = str(q.bbox())
        if q.count() != 1 or got != want or key in seen:
            bad.append(f"{n}: pads {got}, expected {want}" + (f", same metal as {seen[key]}" if key in seen else ""))
        seen[key] = n
    spare = len(p.pads) - len(p.pad_use)
    if bad or m1.count() != len(nets) + spare:
        raise SystemExit(f"metal: {m1.count()} pieces, expected {len(nets) + spare}; " + "; ".join(bad[:6]))
    return f"metal: {len(p.leads)} gate nets on one pad each, {len(p.buses)} common nets on two pads each, {spare} spare pads"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from . import guards, netlist_gen
    from .blocks.assemble import BLOCKS, build_blocks, clear_band, module
    from .blocks.plan import plan
    from .cells import devices as dv
    from .cells.common import add_region, region
    from .cells.wg import clear_cache

    clear_cache()
    p = plan()
    n_dc = sum({"mzi_in": 2}.get(m.kind, 1) for m in p.modules.values())
    n_ps = sum({"mzi_side": 1}.get(m.kind, 2) for m in p.modules.values())
    print(
        f"plan: {len(p.modules)} modules, {n_ps} phase shifters, {n_dc} couplers, {len(p.edges)} edge couplers, "
        f"{len(p.filters)} filter couplers, {len(p.wires)} guides, {len(p.leads)} gate leads, {len(p.pads)} pads"
    )
    print(netlist_gen.current((CHIP / "netlist.yaml").read_text()))
    blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    for u, m in p.modules.items():
        r = top.add_ref(module(p, m.kind), name=u)
        if m.flip:
            r.dmirror_y(0.0)
        r.dmove(m.xy)
    for b in BLOCKS:
        top.add_ref(blocks[b], name=b)
    print(metal_paths(top, p))
    print("\n".join(guards.run(top.kdb_cell, p)))
    wg = rec(top, "WG")
    # every guide is one piece from edge or stub to edge or stub: the alignment loop, two ends per coupler pair ...
    ends = len(p.edges) + sum({"mzi_in": 2, "mzi_side": 1}.get(m.kind, 0) for m in p.modules.values())
    want = ends // 2 + len(p.filters) + 2 * n_ps
    print(f"core: {wg.count()} pieces, expected {want} ({ends // 2} guides, {len(p.filters)} filter stubs, {2 * n_ps} contact strips)")
    if wg.count() != want:
        raise SystemExit(f"core pieces {wg.count()}, expected {want}")
    core = (wg + rec(top, "SLAB90")).merged()
    add_region(top, clear_band(core, p, top.kcl.dbu), "CLEAR")
    add_region(top, region([dv.box(*p.misc["window"])]), "DIE")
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
