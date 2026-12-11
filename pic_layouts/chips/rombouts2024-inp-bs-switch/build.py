"""Top assembly of the Rombouts et al. 4 x 4 InP broadcast-and-select switch -> outputs/layout.gds.

Hierarchy = netlist blocks: top `rombouts2024_inp_bs_switch` > blocks split1-4, comb1-4, fabric, metal and the test
circuits t_mmi, t_mmi2, t_wg, t_wg2, t_wgc5, t_1x8 (blocks/assemble.py) and marks (text and marks seen on
the picture, blocks/marks.py) > unit cells (cells/devices.py, route cells
cells/wg.py). Instance names = netlist ids. Geometry: blocks/plan.py from config/placement.yaml and config/cells.yaml.
The die outline (DIE) is drawn in the top from scale.yaml die_px.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/rombouts2024-inp-bs-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "rombouts2024_inp_bs_switch"
ORDER = (
    "split1",
    "split2",
    "split3",
    "split4",
    "comb1",
    "comb2",
    "comb3",
    "comb4",
    "fabric",
    "metal",
    "t_mmi",
    "t_mmi2",
    "t_wg",
    "t_wg2",
    "t_wgc5",
    "t_1x8",
    "marks",
)


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import build_blocks
    from .blocks.marks import build_marks
    from .blocks.plan import plan
    from .cells.common import add_region, region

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
