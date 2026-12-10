"""Top assembly of the Liu et al. 2023 four-channel TFLN WDM transmitter -> outputs/layout.gds.

Hierarchy = netlist blocks: top `liu2023_tfln_wdm_tx` > blocks `wdm` (cell wdm) and `mod1`..`mod4` (cells
mod_ch1..mod_ch4) > unit cells (couplers and routes included); top-level children also: gold-coloured squares. Instance names =
netlist ids. Placement plan: blocks/plan.py. Block seams: blocks/wdm.py, blocks/modulator.py docstrings.

Routes and couplers belong to the blocks (blocks/wdm.py, blocks/modulator.py); the top holds the five blocks and
the eight gold-coloured squares. The x of each vertical run comes from the bend geometry (loops, inputs, output) or from the
measured coupler centre (through ports, bus end); couplers sit on the route axis at their measured y.

Run from the repository root:
    uv run python -m pic_layouts.chips.liu2023-tfln-wdm-tx.build [--out PATH]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "liu2023_tfln_wdm_tx"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.modulator import modulator_block
    from .blocks.plan import plan
    from .blocks.wdm import wdm_block
    from .cells.metal import gold_square

    p = plan()
    top = gf.Component(name=TOP)
    top.add_ref(wdm_block(), name="wdm")
    for ch in p.ch:
        top.add_ref(modulator_block(ch.k), name=f"mod{ch.k}")
    sq = gold_square()
    for i, (x, y) in enumerate(p.marks, start=1):
        mk = top.add_ref(sq, name=f"mark{i}")
        mk.move((x, y))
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
