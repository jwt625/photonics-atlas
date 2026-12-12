"""Top assembly of the Hu et al. 64 x 64 silicon photonic MEMS Benes switch array -> outputs/layout.gds.

Hierarchy = netlist blocks: top `hu2025a_mems_benes_switch` > blocks io_in, stage01..stage11, shuffle01..shuffle10,
io_out (blocks/assemble.py) > unit cells (cells/switch.py, cells/crossing.py, cells/gc.py, route cells cells/wg.py),
plus the ground field `ground_metal` (blocks/ground.py). Instance names = netlist ids. Geometry: blocks/plan.py from
config/placement.yaml and config/cells.yaml. The footprint box (DIE) is drawn in the top from scale.yaml die_px.
Each build compares the drawn paths with Supplementary Table 2 (blocks/table2.py, config/table2.yaml) and stops on a
mismatch beyond the stated tolerances, then runs the switch-cell checks of localchecks.py on the written GDS (SWX gap,
signal-island isolation) and returns 1 on an issue.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/hu2025a-mems-benes-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "hu2025a_mems_benes_switch"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import BLOCKS, build_blocks
    from .blocks.ground import build_ground
    from .blocks.plan import plan
    from .blocks.table2 import compare
    from .cells.common import add_region, region

    p = plan()
    for line in compare(p):
        print(line)
    blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    for b in BLOCKS:
        top.add_ref(blocks[b], name=b)
    top.add_ref(build_ground(p, blocks), name="ground_metal")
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
    # chip-level switch-cell checks the harness classes do not express (localchecks.py): SWX gap, island isolation
    import klayout.db as kdb

    from .localchecks import run as local_run

    ly = kdb.Layout()
    ly.read(str(out))
    issues, info = local_run(ly)
    for line in info + issues:
        print(line)
    if issues:
        print(f"LOCAL CHECKS FAIL ({len(issues)})")
        return 1
    print("LOCAL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
