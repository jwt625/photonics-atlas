"""Block cells of the programmable mesh from the placement plan (blocks/plan.py). Instance names = netlist ids.

Top-level children:
  u00-u57   the 58 unit cells (one shared cell `puc`, cells/devices.py); child uNN/ps_n has the id uNN_ps_n, ...
  links     the 99 guides between cell ends, lk_<cell end>_<cell end>
  ports     the guides of the 34 optical ports, pg_01 - pg_34, to the bottom edge of the picture
  metal     leads ld_uNN_n / _s, bond pads pad_lNN / pad_rNN, ground strips strip_1 - strip_9 and strip_bar, net labels
            of the ground nets
  tests     test couplers tc_*, their guides tw_*, the test pad tp_1 and the test leads tl_1, tl_2
  edge      the three lines along each sawn die edge
  fill      dummy fill (two layers)
Seams: every link and port guide exports o_<id>_o1 / _o2, mated with the exported ports of the unit cells; leads land
on the contact squares of the unit cells (ports e_n, e_s), the centre-electrode tails land under the ground strips.
"""

from __future__ import annotations

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.common import add_region, params, region
from ..cells.wg import route
from .plan import Plan, g

BLOCKS = ["links", "ports", "metal", "tests", "edge"]


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    blocks = {b: gf.Component(name=b) for b in BLOCKS}
    w = float(params("xsection")["width"])
    made: dict[str, np.ndarray] = {}
    gc_refs = {}
    for d in p.gcs:
        r = blocks["tests"].add_ref(dv.gc_test(), name=d["id"])
        r.dmove(d["xy"])
        gc_refs[d["id"]] = r
    for wi in p.wires:
        rel = np.asarray(wi.pts, float) - wi.pts[0]
        if wi.cell in made and (rel.shape != made[wi.cell].shape or float(np.abs(rel - made[wi.cell]).max()) > 1e-6):
            raise ValueError(f"route cell {wi.cell}: {wi.id} differs from its first use")
        made.setdefault(wi.cell, rel)
        c = route(wi.cell, rel, wi.h0, wi.h1, wi.rmin, width=w)
        r = blocks[wi.block].add_ref(c, name=wi.id)
        r.dmove((float(wi.pts[0][0]), float(wi.pts[0][1])))
        if wi.block in ("links", "ports"):
            blocks[wi.block].add_port(f"o_{wi.id}_o1", port=r.ports["o1"])
        if wi.block == "links":
            blocks[wi.block].add_port(f"o_{wi.id}_o2", port=r.ports["o2"])

    m = blocks["metal"]
    for ld in p.leads:
        m.add_ref(dv.lead_m2(ld.id, ld.pts), name=ld.id)
    for pd in p.pads.values():
        r = m.add_ref(dv.pad_m3(cut_above=pd.cut), name=pd.id)
        r.dmove(pd.xy)
    for st in p.strips:
        m.add_ref(dv.strip_m3(st.id, *st.box), name=st.id)
        if st.id != "strip_bar" and not (st.group == "b" and st.cols != [3]):
            x0, y0, x1, y1 = st.box
            checks.net_label(m, f"gnd_{st.group}", (g((x0 + x1) / 2), g(y0 + 20.0 if y0 > 1 else y1 - 60.0)), "M3")

    for pd in p.pads.values():  # a pad joined to its lead beyond the picture carries the net name itself
        if pd.lead is None:
            p.misc.setdefault("top_labels", []).append((pd.net, (pd.xy[0], g(pd.xy[1] - 40.0)), "M3"))

    t = blocks["tests"]
    tp = p.misc["test_pad"]
    t.add_ref(dv.pad_m3(), name="tp_1").dmove(tp["xy"])
    for lid, pts in p.misc["test_leads"].items():
        t.add_ref(dv.lead_m2(lid, pts), name=lid)
        checks.net_label(t, lid.replace("tl_", "test_"), (g((pts[1][0] + pts[2][0]) / 2), pts[1][1]), "M2")

    _, y0, _, y1 = p.misc["window"]
    h = float(params("edge")["width"]) / 2
    e = blocks["edge"]
    add_region(e, region([dv.box(x - h, y0, x + h, y1) for x in p.misc["edge_lines"]]), "EDGE")
    return blocks
