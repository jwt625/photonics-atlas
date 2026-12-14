"""Top assembly of the Ikeda et al. 2 x 2 16-ch silicon wavelength-selective switch (Opt. Express 28, 26861 (2020)) ->
outputs/layout.gds.

Hierarchy = netlist blocks: top `ikeda2020_si_wss_16ch` > blocks io, row1, row2, row3, turns, metal (blocks/assemble.py)
and the fill cell > unit cells (cells/devices.py) and route cells (cells/wg.py). Instance names = netlist ids.
Geometry: blocks/plan.py from config/placement.yaml and config/cells.yaml. The photograph window (DIE) is drawn in the
top from scale.yaml die_px. Fill: one class of squares on the grid of config/fill.yaml; squares cut by the photograph
edge are drawn clipped to it. The build stops if a fill square comes within FILL_MARGIN_UM of a waveguide core or
touches the metal (the picture shows the fill clear of guides, strips and leads) and prints the smallest clearances.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/ikeda2020-si-wss-16ch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "ikeda2020_si_wss_16ch"
FILL_MARGIN_UM = 5.0  # [assumed] keep-out between a fill square and a waveguide core (the picture shows 8-10 um)


def _rec(top: gf.Component, names: list[str]) -> kdb.Region:
    from .cells.common import layer

    r = kdb.Region()
    for n in names:
        r.insert(kdb.Region(top.kdb_cell.begin_shapes_rec(top.kcl.layer(*layer(n)))))
    return r.merged()


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import BLOCKS, build_blocks
    from .blocks.plan import plan
    from .cells.common import add_region, region

    p = plan()
    print(f"plan: {len(p.devs)} devices, {len(p.wires)} waveguide pieces, {len(p.held)} withheld parts, "
          f"{len(p.econn)} electrical connections")
    blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    for b in BLOCKS:
        top.add_ref(blocks[b], name=b)
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    dbu = top.kcl.dbu
    win = kdb.Region(kdb.DBox(x0, y0, x1, y1).to_itype(dbu))
    h = float(p.misc["fill_side"]) / 2
    r = kdb.Region()
    for x, y in p.fill["whole"]:
        r.insert(kdb.DBox(x - h, y - h, x + h, y + h).to_itype(dbu))
    n_whole = r.count()
    cut = kdb.Region()
    for x, y in p.fill["edge"]:
        cut.insert(kdb.DBox(x - h, y - h, x + h, y + h).to_itype(dbu))
    cut = cut & win
    if cut.count() != len(p.fill["edge"]):
        raise SystemExit(f"fill: {len(p.fill['edge'])} edge squares, {cut.count()} pieces inside the window")
    r = r + cut
    wg, m2 = _rec(top, ["WG"]), _rec(top, ["M2"])
    bad = r.interacting(wg.sized(round(FILL_MARGIN_UM / dbu)))
    if not bad.is_empty():
        raise SystemExit(f"fill: {bad.count()} squares within {FILL_MARGIN_UM} um of a waveguide, e.g. "
                         f"{bad.bbox().to_dtype(dbu)}")
    bad = r.interacting(m2)
    if not bad.is_empty():
        raise SystemExit(f"fill: {bad.count()} squares touch the metal, e.g. {bad.bbox().to_dtype(dbu)}")

    def gap(a: kdb.Region, b: kdb.Region) -> float:
        """Smallest clearance in 0.5 um steps up to 30 um (sizing the fill until it touches b)."""
        b = b & a.bbox().enlarged(round(31.0 / dbu))
        for k in range(1, 61):
            if not a.sized(round(0.5 * k / dbu)).interacting(b).is_empty():
                return 0.5 * k
        return 30.0

    print(f"fill: {n_whole} whole + {cut.count()} edge squares of {2 * h:.2f} um; smallest clearance to a core "
          f"{gap(r, wg):.1f} um, to the metal {gap(r, m2):.1f} um (0.5 um steps)")
    c = gf.Component(name="fill")
    add_region(c, r, "FILL")
    top.add_ref(c, name="fill")
    add_region(top, region([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]), "DIE")
    return top


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote {out} top={c.name} cells={len(c.called_cells()) + 1}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
