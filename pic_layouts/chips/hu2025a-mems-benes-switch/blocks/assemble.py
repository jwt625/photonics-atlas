"""Block cells of the Benes array from the placement plan (blocks/plan.py).

Blocks (GDS cells, also the netlist's top-level blocks; instance names = netlist ids):
  io_in        64 input grating couplers gci_NN and their fan waveguides fi_NN to the stage-1 west ports; the two
               outer couplers gci_top / gci_bottom (channels 0 and 65) and the alignment loop waveguide loop_in
  stage01..11  32 switch cells swSS_CC each (switch_cell_swx; the last stage has its probe ground landing on the west)
  shuffle01..10  crossings xSS_LL_TT and waveguide pieces wSS_TT_P of each connection shuffle
  io_out       64 fan waveguides fo_NN from the stage-11 east ports and output grating couplers gco_NN; gco_top /
               gco_bottom and loop_out as on the input side
Seams: stage SS west ports o1 / o2 meet shuffle SS-1 (or io_in), east ports o3 / o4 meet shuffle SS (or io_out); all
blocks share the chip origin, so their children sit at absolute positions.
"""

from __future__ import annotations

import gdsfactory as gf

from ..cells.crossing import crossing_varied_width
from ..cells.gc import grating_coupler_focusing
from ..cells.switch import switch_cell_swx
from ..cells.wg import route
from .plan import Plan

BLOCKS = ["io_in", *[f"stage{k:02d}" for k in range(1, 12)], *[f"shuffle{k:02d}" for k in range(1, 11)], "io_out"]


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    """Block cells with their children; every child port that meets another block is exported as a block port
    o_in_TT (west seam) or o_out_TT (east seam), TT = track 01..64 from the top."""
    cells = {
        ("switch", "e"): switch_cell_swx(landing="e"),
        ("switch", "w"): switch_cell_swx(landing="w"),
        ("crossing", ""): crossing_varied_width(),
        ("gc", ""): grating_coupler_focusing(),
    }
    blocks = {b: gf.Component(name=b) for b in BLOCKS}
    track = {round(y, 3): k + 1 for k, y in enumerate(p.track_y)}
    for d in p.devs.values():
        r = blocks[d.block].add_ref(cells[(d.kind, d.variant)], name=d.id)
        if d.rot:
            r.drotate(d.rot)
        r.dmove((float(d.xy[0]), float(d.xy[1])))
        if d.kind == "switch":
            for pn, side in (("o1", "in"), ("o2", "in"), ("o3", "out"), ("o4", "out")):
                q = r.ports[pn]
                blocks[d.block].add_port(f"o_{side}_{track[round(float(q.center[1]), 3)]:02d}", port=q)
    for w in p.wires:
        c = route(w.cell, w.pts, w.h0, w.h1, w.rmin, width=w.width, profile=w.profile or None)
        r = blocks[w.block].add_ref(c, name=w.id)
        r.dmove((float(w.origin[0]), float(w.origin[1])))
        for pn, (dev, _), side in (("o1", w.a, "in"), ("o2", w.b, "out")):
            if p.devs[dev].block != w.block:  # seam ports only; the loop wires stay inside their io block
                q = r.ports[pn]
                blocks[w.block].add_port(f"o_{side}_{track[round(float(q.center[1]), 3)]:02d}", port=q)
    return blocks
