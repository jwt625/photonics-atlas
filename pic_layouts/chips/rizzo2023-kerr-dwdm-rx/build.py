"""Top assembly of the Rizzo 2023 32-channel Kerr-comb DWDM receiver -> outputs/layout.gds.

Hierarchy = netlist blocks: top `rizzo2023_kerr_dwdm_rx` > edge (eight edge couplers), loopback, mon2 (coupler-2 monitor
photodiode), deint (three RMZI stages, taps, trunks), bankA-bankD (eight disk filters with photodiodes and RF pads,
bus monitor), dc (50 pads, every d.c. trace, net labels), fill, logos > unit cells. Instance names = netlist ids.
Seams (checked here): edge.o_ec<k> meet loopback / mon2 / deint; deint.o_bank<b> meet bank<b>.o_in; every dc trace end
meets its device port.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/rizzo2023-kerr-dwdm-rx build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "rizzo2023_kerr_dwdm_rx"


def _seam(a, b, what: str) -> None:
    if np.hypot(a.center[0] - b.center[0], a.center[1] - b.center[1]) > 1e-3:
        raise ValueError(f"seam {what}: {a.center} != {b.center}")


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from .blocks import dc, field, optics

    top = gf.Component(name=TOP)
    field.outline(top)
    edge = top.add_ref(optics.edge_block(), name="edge")
    lb = top.add_ref(optics.loopback_block(), name="loopback")
    am = top.add_ref(optics.mon2_block(), name="mon2")
    di = top.add_ref(optics.deint_block(), name="deint")
    _seam(edge.ports["o_ec1"], lb.ports["o_a"], "ec1")
    _seam(edge.ports["o_ec8"], lb.ports["o_b"], "ec8")
    _seam(edge.ports["o_ec2"], am.ports["o_in"], "ec2")
    for k in (3, 4, 5, 6, 7):
        _seam(edge.ports[f"o_ec{k}"], di.ports[f"i_ec{k}"], f"ec{k}")
    banks = {}
    for b in ("A", "B", "C", "D"):
        banks[b] = top.add_ref(optics.bank_block(b), name=f"bank{b}")
        _seam(di.ports[f"o_bank{b}"], banks[b].ports["o_in"], f"bank{b}")
    d = top.add_ref(dc.dc_block(), name="dc")
    # every trace end on its device port
    dev = {}
    for b, r in banks.items():
        for k in range(1, 9):
            dev[f"ring{b}{k}.e1"] = r.ports[f"e_r{k}_1"]
            dev[f"ring{b}{k}.e2"] = r.ports[f"e_r{k}_2"]
        dev[f"mon{b}_pd.e1"] = r.ports["e_mon1"]
        dev[f"mon{b}_pd.e2"] = r.ports["e_mon2"]
    for st in ("s1", "s2a", "s2b"):
        dev[f"{st}_heater.e1"] = di.ports[f"e_{st}_1"]
        dev[f"{st}_heater.e2"] = di.ports[f"e_{st}_2"]
    dev["mon2_pd.e1"], dev["mon2_pd.e2"] = am.ports["e_pd1"], am.ports["e_pd2"]
    for t in dc.traces():
        _seam(d.ports[f"e_{t.net}"], dev[t.device], t.name)
    for dv_, _ in dc.gnd_polylines()[1]:
        _seam(d.ports[f"e_gnd_{dv_.replace('.', '_')}"], dev[dv_], f"gnd {dv_}")
    fl = field.fill_block(top)
    top.add_ref(fl, name="fill")
    print(f"large fill: {fl.info['squares']} squares ({fl.info['dropped']} dropped at windows)")
    top.add_ref(field.logos_block(), name="logos")
    fm, fs = field.fine_fill_blocks(top)
    top.add_ref(fm, name="fill_m")
    top.add_ref(fs, name="fill_s")
    print(
        f"fine fill: {fm.info['squares']} squares in {fm.info['arrays']} arrays, {fs.info['squares']} in {fs.info['arrays']}"
    )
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
