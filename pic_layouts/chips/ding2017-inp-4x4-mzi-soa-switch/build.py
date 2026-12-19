"""Top assembly of the Ding et al. 2018 4 x 4 dilated Benes hybrid MZI-SOA InP switch -> outputs/layout.gds.

Hierarchy = netlist blocks: top `ding2017-inp-4x4-mzi-soa-switch` > 16 stage cells (stage_<block>_<a..d>: one
Mach-Zehnder switch with its two SOAs, pads and leads; blocks/stage.py), four block route cells (<block>_wg: facets,
routes between the stages, the 45 deg crossing; blocks/routes.py) and the shuffle cell (eight routes in pieces, eight
crossings) > unit cells (cells/devices.py, cells/route.py). Instance names = netlist ids; the stage leaves have the
joined ids <stage>_<leaf>. Stage and block cells are drawn in top coordinates (instances at the origin). The die
outline (DIE) is drawn in the top from scale.yaml die_px.

Seams checked here: both ends of every route against the device port it joins. guards.py stops the build when the
core is not whole (pieces, loops, gaps) or a lead, contact or pad leaves its place.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/ding2017-inp-4x4-mzi-soa-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "ding2017-inp-4x4-mzi-soa-switch"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from . import guards
    from .blocks import geo, routes, stage
    from .cells import devices as dv
    from .cells.common import add_region, box, region

    top = gf.Component(name=TOP)
    x0, y0, x1, y1 = geo.die_um()
    add_region(top, region([box(x0, y0, x1, y1)]), "DIE")
    ref = {}
    for sid in geo.STAGES:
        ref[sid] = top.add_ref(stage.stage_cell(sid), name=sid)
    rs, ds = routes.plan()
    rc = routes.route_cells()
    holders: dict[str, gf.Component] = {}
    for name in [f"{b}_wg" for b in geo.BLOCKS] + ["shuffle"]:
        holders[name] = gf.Component(name=name)
    dev_ref = {}
    for d in ds:
        cell = {"facet": dv.facet, "xdiag": dv.crossing_diag, "xhv": dv.crossing_hv}[d.kind]()
        r = holders[d.cell].add_ref(cell, name=d.id)
        r.move((round(d.at[0], 3), round(d.at[1], 3)))
        dev_ref[d.id] = r
    for r in rs:
        rr = holders[r.cell].add_ref(rc[r.id], name=r.id)
        for end, dp in (("o1", r.a), ("o2", r.b)):
            if dp.split(".")[0] not in dev_ref:  # a stage port: the holder exports the route end
                holders[r.cell].add_port(f"{r.id}_{end}", port=rr.ports[end])
    for name, h in holders.items():
        top.add_ref(h, name=name)

    def at(dev_port: str) -> np.ndarray:
        dev, p = dev_port.split(".")
        if dev in dev_ref:
            return np.array(dev_ref[dev].ports[p].center, float)
        sid, leaf = dev.rsplit("_", 1)
        return np.array(ref[sid].cell.insts[leaf].ports[p].center, float)

    n = 0
    for r in rs:
        for end, dp in (("o1", r.a), ("o2", r.b)):
            q = np.array(rc[r.id].ports[end].center, float)
            if np.hypot(*(q - at(dp))) > 1.5e-3:
                raise ValueError(f"seam {r.id}.{end} - {dp}: {q} != {at(dp)}")
            n += 1
    if errors := guards.core_guard(top.kdb_cell):
        raise ValueError("core guard: " + "; ".join(errors))
    if errors := guards.device_guard(top.kdb_cell):
        raise ValueError("device guard: " + "; ".join(errors))
    print(f"{n} seams; guards: core {guards.CORE_PIECES} pieces, {guards.CORE_LOOPS} closed loops, no gap under "
          f"{guards.MIN_GAP_NM} nm; leads, contacts and pads in place")
    return top


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote {out} top={c.name} cells={len(c.called_cells()) + 1}")
    from .blocks import routes

    rs, _ = routes.plan()
    for kind in ("facet", "sbend", "diag", "shuffle"):
        rr = [r.radius for r in rs if r.kind == kind]
        print(f"{kind}: {len(rr)} routes, smallest radius {min(rr):.1f} um")


if __name__ == "__main__":
    main()
