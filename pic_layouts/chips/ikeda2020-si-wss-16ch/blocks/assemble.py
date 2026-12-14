"""Block cells of the 2 x 2 16-ch WSS from the placement plan (blocks/plan.py).

Blocks (GDS cells and the netlist's top-level blocks; instance names = netlist ids; every block shares the chip
origin, so its children sit at absolute positions):
  io          polarizers pol_ref, pol_i1, pol_i2, pol_o1, pol_o2 and their routes wg_ref, wg_i1, wg_i2 (to the row-1
              buses), wg_o1, wg_o2 (from the row-3 buses)
  row1-row3   unit cells: chNN_cdc_u / chNN_cdc_l (the lower one mirrored about its bus), chNN_mz, heaters chNN_hu /
              chNN_hl, U-turns chNN_r_uw, chNN_r_ue, chNN_r_lw, chNN_r_le; bus links chAA_chBB_bu / _bl; heater leads
              lead_chNN_hX (a traced run from the photograph top edge, or the segment on the inner guide) and
              lead_chNN_hX_rest (the rest of a segment's lead, followed up a band from the top edge; a lead may
              cross other rows on its way down); net labels of the heater ends that are not
              under a strip
  turns       row-to-row routes t12_o, t12_i (right ends of rows 1-2), t23_i, t23_o (left ends of rows 2-3)
  metal       column strips strip_c1..strip_c6, the line above strip 2 (lead_c2_top), the wide line beside its top
              end (lead_c2_east), the block beside the top of strip 1 (lead_c1_west) and their net labels
  fill        dummy-fill squares, one class (a direct child of the top)
Seams: every route that ends on a device of another block exports o_<route>_<port> from its block and o_<device>_<port>
from the device's block. A heater end under a strip has no exported port: the strip's metal lands on the heater's own
contact pad (the strip covers the pad), which joins them.
"""

from __future__ import annotations

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.wg import route
from .plan import Plan

BLOCKS = ["io", "row1", "row2", "row3", "turns", "metal"]


def cell_of(d) -> gf.Component:
    if d.kind == "cdc":
        return dv.cdc(period_nm=int(d.variant[0]))
    if d.kind == "mz":
        return dv.mz_switch()
    if d.kind == "heater":
        return dv.heater_mz()
    if d.kind == "pol":
        return dv.polarizer_dc()
    if d.kind == "lead":
        rects, ports = d.variant
        return dv.lead_m2(f"lead_m2_{d.id.removeprefix('lead_')}", rects, ports)
    if d.kind == "strip":
        x0, y0, x1, y1 = (round(float(v), 3) for v in d.variant)
        return dv.strip_m2(f"strip_m2_{d.id.split('_')[-1]}", x0, y0, x1, y1)
    raise ValueError(d.kind)


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    blocks = {b: gf.Component(name=b) for b in BLOCKS}
    refs = {}
    for d in p.devs.values():
        r = blocks[d.block].add_ref(cell_of(d), name=d.id)
        if d.mirror:
            r.dmirror_y(0.0)
        r.dmove((float(d.xy[0]), float(d.xy[1])))
        refs[d.id] = r
    made: dict[str, tuple[gf.Component, np.ndarray]] = {}
    w = float(dv.params("xsection")["width"])
    for wi in p.wires:
        rel = np.asarray(wi.pts, float) - wi.pts[0]
        if wi.cell in made:
            c, rel0 = made[wi.cell]
            if rel.shape != rel0.shape or float(np.abs(rel - rel0).max()) > 1e-6:
                raise ValueError(f"route cell {wi.cell}: {wi.id} differs from its first use")
        else:
            c = route(wi.cell, rel, wi.h0, wi.h1, wi.rmin, width=w)
            made[wi.cell] = (c, rel)
        r = blocks[wi.block].add_ref(c, name=wi.id)
        r.dmove((float(wi.pts[0][0]), float(wi.pts[0][1])))
        for (dev, dp), pn in ((wi.a, "o1"), (wi.b, "o2")):
            if dev not in p.devs:
                continue  # withheld end
            if p.devs[dev].block != wi.block:
                blocks[wi.block].add_port(f"o_{wi.id}_{pn}", port=r.ports[pn])
                blocks[p.devs[dev].block].add_port(f"o_{dev}_{dp}", port=refs[dev].ports[dp])
    for blk, name, xy in p.labels:
        checks.net_label(blocks[blk], name, (float(xy[0]), float(xy[1])))
    return blocks
