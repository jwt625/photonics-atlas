"""Top assembly of the Jayatilleka et al. 16 x 16 silicon ring switch (Optica 6, 84 (2019)) -> outputs/layout.gds.

Hierarchy = netlist blocks: top `jayatilleka2019-si-16x16-ring-switch` > 256 unit cells u01_01 - u16_16 (one shared
cell: ring, crossing, photoconductive heater, lead, pad, ground tap, dot row), guides (544 bus guides), ground (16 row
strips and the ground bus), marks (16 dark rectangles) > unit cells (cells/devices.py). Instance names = netlist ids.
The die box (FLOORPLAN) is the photograph extent from scale.yaml die_px. Net labels sit in the top: one per pad
(u<row>_<col>_sig) and one on the ground bus (gnd). guards.py stops the build when the guide core, the ring-bus
coupling, the heaters (position, contacts on silicon), the vias or the pad metal over the core are not as drawn on
purpose; negtests.py reruns the guards on a GDS given with --gds.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/jayatilleka2019-si-16x16-ring-switch build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks, chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "jayatilleka2019-si-16x16-ring-switch"


def _ij(u: str) -> tuple[int, int]:
    """Lattice indices of unit cell `uRR_CC`."""
    return int(u[1:3]) - 1, int(u[4:6]) - 1


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from . import guards
    from .blocks.assemble import build_blocks, unit_ids
    from .blocks.plan import plan
    from .cells.common import add_region, box, params, region

    p = plan()
    uc, blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    refs = {}
    for i, j, u in unit_ids():
        r = top.add_ref(uc, name=u)
        r.dmove(p.cell(i, j))
        refs[u] = r
    for name, b in blocks.items():
        refs[name] = top.add_ref(b, name=name)
    add_region(top, region([box(*p.die)]), "FLOORPLAN")
    pc = [float(v) for v in params("pad")["centre"]]
    for i, j, u in unit_ids():
        x, y = p.cell(i, j)
        checks.net_label(top, f"{u}_sig", (round(x + pc[0], 3), round(y + pc[1], 3)))
    bx0, by0, bx1, by1 = p.bus
    checks.net_label(top, "gnd", (round((bx0 + bx1) / 2, 3), round((by0 + by1) / 2, 3)))

    # seams: every guide end on its unit-cell port
    gd = blocks["guides"]
    n = 0
    for gu in p.guides:
        for end, pn in ((gu.a, "o1"), (gu.b, "o2")):
            if end is None or not end.startswith("u"):
                continue
            inst, port = end.split(".")
            u, child = inst[:6], inst[7:]
            pp = np.array(uc.insts[child].ports[port].dcenter, float) + np.array(p.cell(*_ij(u)), float)
            gp = np.array(gd.insts[gu.id].ports[pn].dcenter, float)
            if np.hypot(*(pp - gp)) > 1.5e-3:
                raise ValueError(f"seam {gu.id}.{pn} -> {end}: {gp} != {pp}")
            n += 1
    if errors := guards.all_guards(top.kdb_cell):
        raise ValueError("guards: " + "; ".join(errors))
    print(f"{n} seams; {len(p.guides)} guides; lattice origin {p.origin} um, pitch {p.px} x {p.py} um; guards clean")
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
