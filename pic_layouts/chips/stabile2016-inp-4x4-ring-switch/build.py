"""Top assembly of the 4 x 4 InP switch matrix of third-order ring resonators -> outputs/layout.gds.

Hierarchy = netlist blocks: top `stabile2016-inp-4x4-ring-switch` > sw11..sw44 (switch elements: ring device, crossing,
output-bus stub, three coupler electrodes), guides (every route between devices), io (SOAs, monitor taps,
photodiodes), metal (pads, tracks, net labels) > unit cells. Instance names = netlist ids (element children: the
joined ids sw<i><j>_<child>). Geometry: blocks/geo.py from config/placement.yaml and config/cells.yaml. The cell outline
(DIE) is drawn in the top from scale.yaml die_px.

Seams checked here: both ends of every route against the device port it joins, every track end against its pad and its
device metal. guards.py stops the build when the core is not whole, a ring is not closed or not 1305 um around, a
corner was reduced to fit, an electrode leaves its couplers, a whispering-gallery bend is not on its radius, a coupler
gap is not a stated one, an active or pad-opening shape lies outside its cells, or a track runs along a guide where the
drawing does not put it.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/stabile2016-inp-4x4-ring-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "stabile2016-inp-4x4-ring-switch"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from . import guards
    from .blocks import geo, plan

    if errors := guards.radius_guard(guards.corner_table()):
        raise ValueError("radius guard: " + "; ".join(errors))
    if errors := guards.ring_guard():
        raise ValueError("ring guard: " + "; ".join(errors))

    top = gf.Component(name=TOP)
    plan.die(top)
    ref = {}
    for i in geo.IS:
        for j in geo.JS:
            r = top.add_ref(plan.element_cell(plan.ROW_KIND[i]), name=f"sw{i}{j}")
            r.move((geo.col_x(j), geo.bus_y(i)))
            ref[f"sw{i}{j}"] = r
    from .cells import devices as dv

    for j in geo.JS:
        ref[f"cal{j}"] = top.add_ref(dv.cal_circuit(), name=f"cal{j}").move(tuple(float(v) for v in geo.cal_origin(j)))
    ref["guides"] = top.add_ref(plan.guides_block(), name="guides")
    ref["io"] = top.add_ref(plan.io_block(), name="io")
    ref["metal"] = top.add_ref(plan.metal_block(), name="metal")

    def at(p) -> np.ndarray:
        return np.array(p.center, float)

    def seam(a, b, what: str) -> None:
        if np.hypot(*(at(a) - at(b))) > 1.5e-3:
            raise ValueError(f"seam {what}: {at(a)} != {at(b)}")

    def dev_port(spec: str):
        d, p = spec.split(".")
        if d.startswith("sw"):
            el, child = d.split("_")
            e = ref[el]
            inst = e.cell.insts[child]
            q = inst.ports[p]
            return gf.Port(name=p, center=(q.center[0] + e.dcplx_trans.disp.x, q.center[1] + e.dcplx_trans.disp.y),
                           width=q.width, orientation=q.orientation, layer=q.layer)
        if d.startswith("cal"):
            return ref[d].ports[p]
        return ref["io"].cell.insts[d].ports[p]

    cells = plan.route_cells()
    n = 0
    for r in plan.routes():
        for end, spec in (("o1", r.a), ("o2", r.b)):
            if spec.split(".")[0].startswith(("fin", "fout")):
                continue  # withheld facets
            seam(cells[r.id].ports[end], dev_port(spec), f"{r.id}.{end} - {spec}")
            n += 1
    if errors := guards.core_guard(top.kdb_cell):
        raise ValueError("core guard: " + "; ".join(errors))
    if errors := guards.electrode_guard(top.kdb_cell):
        raise ValueError("electrode guard: " + "; ".join(errors))
    for g in (guards.ring_length_guard, guards.wgm_guard, guards.gap_guard, guards.layer_guard, guards.track_guard):
        if errors := g(top.kdb_cell):
            raise ValueError(f"{g.__name__.replace('_', ' ')}: " + "; ".join(errors))
    print(f"{n} seams; guards: core {guards.CORE_PIECES} pieces, {guards.CORE_LOOPS} closed loops, no gap under "
          f"{guards.MIN_GAP_NM} nm; rings {guards.ring_summary()}, {guards.RINGS} drawn at it; "
          f"{sum(len(r[1]) for r in guards.corner_table())} Euler corners at their radius; whispering-gallery bends on "
          f"their radius; couplers {', '.join(f'{n} at {g} um' for g, n in guards.GAPS.items())}; ACTIVE and PADOPEN in "
          f"their cells, SOA metal over its own guide only; tracks over guides only as crossings or as listed; 48 electrodes over their couplers")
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


if __name__ == "__main__":
    main()
