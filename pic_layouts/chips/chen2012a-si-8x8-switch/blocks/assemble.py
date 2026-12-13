"""Block cells of the 8 x 8 switch from the placement plan (blocks/plan.py).

Blocks (GDS cells and the netlist's top-level blocks; instance names = netlist ids; every block shares the chip
origin, so its children sit at absolute positions):
  inputs       input couplers ci1..ci8 and their routes ri1..ri8 to the unit inputs (in<u>_m4.o2)
  in1..in8     1x8 units: cells in<u>_m1..m7, heaters in<u>_m<j>_h1 / _h2, hairpins in<u>_lp*, S-bends in<u>_sb1..8
  network      row-start tapers p<u><k>_ta, row segments p<u><k>_r*, crossings x<u><k>_<u'><k'>, row-end tapers
               p<u><k>_tb, joints p<u><k>_j, vertical tapers p<u><k>_tc / _td and vertical segments p<u><k>_v*
  out1..out8   8x1 units (the 1x8 drawing rotated +90 deg), same member names with out<k>
  outputs      output routes ro1..ro8 and couplers co1..co8
  metal_in     top pads pt001..pt112, ground pad gpad_in, signal lines s_<heater>, ground network gnd_in
  metal_out    right pads pr001..pr112, ground pad gpad_out, signal lines s_<heater>, ground network gnd_out
Seams: the unit S-bends end on the network tapers (ta.o1 at the input units, td.o1 at the output units); the input
and output routes end on the units' m4.o2 ports; the signal and ground lines land on the heater contact tabs (e1, e2).
"""

from __future__ import annotations

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.common import add_region, path_polygon, region
from ..cells.wg import route
from .plan import Plan

BLOCKS = ["inputs", *[f"in{u}" for u in range(1, 9)], "network", *[f"out{k}" for k in range(1, 9)], "outputs",
          "metal_in", "metal_out"]


def _cell(d) -> gf.Component:
    if d.kind == "mzi":
        return dv.mzi_1x2()
    if d.kind == "heater":
        return dv.heater_tin(lower=bool(d.variant[0]))
    if d.kind == "crossing":
        return dv.crossing_ridge()
    if d.kind == "taper":
        return dv.taper_ridge_rib(length=float(d.variant[0]))
    if d.kind == "coupler":
        return dv.edge_coupler()
    if d.kind in ("pad", "gpad"):
        w, h, side = d.variant
        return dv.pad(w=round(float(w), 3), h=round(float(h), 3), side=side)
    raise ValueError(d.kind)


def _dedup(P: np.ndarray) -> np.ndarray:
    P = np.asarray(P, float)
    keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-6]
    return P[keep]


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    """Block cells with their children. Seam ports: every port that meets another block is exported by both
    blocks, o_<instance>_<port> (optical) and e_<instance>_<port> (heater contacts; the metal blocks export the
    matching e_<heater>_<port> at the start of each signal line and ground lead)."""
    blocks = {b: gf.Component(name=b) for b in BLOCKS}
    refs = {}
    for d in p.devs.values():
        r = blocks[d.block].add_ref(_cell(d), name=d.id)
        if d.rot:
            r.drotate(d.rot)
        r.dmove((float(d.xy[0]), float(d.xy[1])))
        refs[d.id] = r
    made: dict[str, tuple[gf.Component, np.ndarray]] = {}
    for w in p.wires:
        rel = np.asarray(w.pts, float) - w.pts[0]
        if w.cell in made:
            c, rel0 = made[w.cell]
            if rel.shape != rel0.shape or float(np.abs(rel - rel0).max()) > 1e-6:
                raise ValueError(f"route cell {w.cell}: {w.id} differs from its first use")
        else:
            c = route(w.cell, rel, w.h0, w.h1, w.rmin, width=w.width, slab=w.slab)
            made[w.cell] = (c, rel)
        r = blocks[w.block].add_ref(c, name=w.id)
        r.dmove((float(w.pts[0][0]), float(w.pts[0][1])))
        for dev, dp in (w.a, w.b):
            if p.devs[dev].block != w.block:
                dc = np.asarray(refs[dev].ports[dp].center, float)
                pn = min(("o1", "o2"), key=lambda n: float(np.hypot(*(np.asarray(r.ports[n].center, float) - dc))))
                blocks[w.block].add_port(f"o_{w.id}_{pn}", port=r.ports[pn])
                blocks[p.devs[dev].block].add_port(f"o_{dev}_{dp}", port=refs[dev].ports[dp])
    for m in p.metal:
        c = gf.Component(name=m.id)
        polys = [path_polygon([tuple(q) for q in _dedup(ln)], wd) for ln, wd in zip(m.lines, m.widths, strict=True)]
        add_region(c, region(polys), "M2")
        blocks[m.block].add_ref(c, name=m.id)
        for xy in m.labels:
            checks.net_label(blocks[m.block], m.net, xy)
    lw = float(p.misc["lead_width"])
    for e in p.econn:
        hid, hp = e["from"].split(".")
        hp_ref = refs[hid].ports[hp]
        hb, mb = p.devs[hid].block, p.devs[e["to"].split(".")[0]].block
        blocks[hb].add_port(f"e_{hid}_{hp}", port=hp_ref)
        blocks[mb].add_port(f"e_{hid}_{hp}", center=(float(hp_ref.center[0]), float(hp_ref.center[1])), width=lw,
                            orientation=(float(hp_ref.orientation) + 180.0) % 360, layer=dv.layer("M2"),
                            port_type="electrical")
    return blocks
