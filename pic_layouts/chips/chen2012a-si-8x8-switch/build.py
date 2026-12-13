"""Top assembly of the Chen et al. 8 x 8 switch-and-select silicon switch (Opt. Express 20, 18977 (2012)) ->
outputs/layout.gds.

Hierarchy = netlist blocks: top `chen2012a_si_8x8_switch` > blocks inputs, in1..in8, network, out1..out8, outputs,
metal_in, metal_out (blocks/assemble.py) > unit cells (cells/devices.py) and route cells (cells/wg.py). Instance names
= netlist ids. Geometry: blocks/plan.py from config/placement.yaml and config/cells.yaml. The die box (DIE) is drawn
in the top from scale.yaml die_px. Each build checks the per-path crossing counts against the paper (I1-O1: 0,
I1-O8: 49 = (N - 1)^2, p.5-6) and stops on a mismatch.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/chen2012a-si-8x8-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "chen2012a_si_8x8_switch"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import BLOCKS, build_blocks
    from .blocks.plan import crossings_per_path, plan
    from .cells.common import add_region, region

    cp = crossings_per_path()
    if cp[(1, 1)] != 0 or cp[(1, 8)] != 49 or max(cp.values()) != 49:
        raise SystemExit(f"crossing counts differ from the paper: I1-O1 {cp[(1, 1)]}, I1-O8 {cp[(1, 8)]}")
    p = plan()
    print(f"plan: {len(p.devs)} devices, {len(p.wires)} waveguide pieces, {len(p.metal)} metal lines; joints "
          f"{p.misc['joints']}; crossings per path {min(cp.values())}-{max(cp.values())}")
    blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    for b in BLOCKS:
        top.add_ref(blocks[b], name=b)
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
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
