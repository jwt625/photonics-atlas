"""Top assembly of the Geravand 2025 microring I/Q transmitter -> outputs/layout.gds.

Hierarchy = netlist blocks: top `geravand2025-si-mrm-iq-tx` > io (12 grating couplers, eight edge couplers, their
loops), tc1-tc3 (one tunable-coupler cell), mrm1-mrm4 (one cell: ring modulator, RF pads, photodetector, loop
reflector), arms (guides of the four arms), comb (five phase shifters, three combiners), ret (four wide return guides),
iso (trench columns), dc (22 pads, every d.c. lead, net labels), fill_a, fill_b > unit cells. Instance names = netlist
ids (joined with the block name inside the repeated cells). Seams checked here: every guide end between two blocks and
every d.c. lead end. guards.py stops the build when the guide core is not whole or a bend was reduced without a listed reason.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/geravand2025-si-mrm-iq-tx build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "geravand2025-si-mrm-iq-tx"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from . import guards
    from .blocks import dc, field, geo, optics

    table = guards.corner_table()
    if errors := guards.radius_guard(table):
        raise ValueError("radius guard: " + "; ".join(errors))

    top = gf.Component(name=TOP)
    field.outline(top)
    ref = {n: top.add_ref(f(), name=n) for n, f in (("io", optics.io_block), ("arms", optics.arms_block), ("comb", optics.comb_block), ("ret", optics.ret_block))}
    tc, mrm = optics.tc_block(), optics.mrm_block()
    for i in geo.TCS:
        ref[f"tc{i}"] = top.add_ref(tc, name=f"tc{i}")
        ref[f"tc{i}"].move(tuple(geo.tc_centre(i)))
    for k in geo.RINGS:
        ref[f"mrm{k}"] = top.add_ref(mrm, name=f"mrm{k}")
        ref[f"mrm{k}"].move(tuple(geo.ring_centre(k)))
    top.add_ref(field.iso_block(), name="iso")
    ref["dc"] = top.add_ref(dc.dc_block(), name="dc")

    def at(p) -> np.ndarray:
        return np.array(p.center, float)

    def seam(a, b, what: str) -> None:
        if np.hypot(*(at(a) - at(b))) > 1.5e-3:
            raise ValueError(f"seam {what}: {at(a)} != {at(b)}")

    n = 0
    for r in optics.routes():
        for e, dev in (("a", r.a), ("b", r.b)):
            d, p = dev.split(".")
            if d.startswith("tc"):
                q = ref[d[:3]].ports[f"o_{d[4:]}{p[1]}"]
            elif d.startswith("mrm"):
                q = ref[d[:4]].ports["o_w" if p == "o1" else "o_e"]
            elif optics.block_of(dev) == r.block:
                continue  # inside one block: the optical and ports checks cover it
            else:
                q = ref[optics.block_of(dev)].ports[f"o_{d}_{p}"]
            seam(ref[r.block].ports[f"o_{r.id}_{e}"], q, f"{r.id} {dev}")
            n += 1
    for t in dc.traces():
        for dev in t.devices:
            d, p = dev.split(".")
            q = ref["comb"].ports[f"e_{d}_{p}"] if d.startswith("ps") else ref[d].ports[p]
            seam(ref["dc"].ports[f"{d}_{p}"], q, f"{t.name} {dev}")
            n += 1
    if errors := guards.core_guard(top.kdb_cell):
        raise ValueError("core guard: " + "; ".join(errors))
    fills = field.fill_blocks(top)
    for c in fills:
        top.add_ref(c, name=c.name)
    print(f"{n} seams; fill squares {[c.info['squares'] for c in fills]} in {[c.info['arrays'] for c in fills]} arrays")
    print(f"guards: core {guards.CORE_PIECES} pieces, {guards.CORE_LOOPS} closed loops, no gap under {guards.MIN_GAP_NM} nm; "
          f"{sum(len(r[1]) for r in table)} corners in {len(table)} guides")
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
