"""Block cells from the plan (blocks/plan.py): one cell per functional block, children named by their netlist ids.

Blocks (instances in the top):
  frontend        grating coupler, four tapers, the four collecting arms with their crossing and heaters, the two 2 x 1
                  combiners and the two polarization clean-up filters
  polctl          polarization controller: four pairs of heated guides and four 2 x 2 couplers
  mzdi_u, mzdi_l  delay interferometer with its 2 x 4 coupler (90 deg hybrid); one cell, mirrored for the lower half
  pd_u, pd_l      photodiode bank: four photodiodes with their guides, eight pads, leads, capacitor plates; one cell, mirrored
  thermo          the 16 thermo-optic pads, 14 heater leads and the common return
  marks           text on the die (blocks/marks.py)
All children are placed in chip coordinates (block origins at the origin of the top; mirrored copies about the layout axis).

Block ports: every optical child port that mates with a child port of another block, and the two contacts of every heater
(fed by the leads of block thermo), exported as `<child id>_<port>`.
"""

from __future__ import annotations

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import checks

from .plan import BLOCK_COPIES, Plan, t_ori, t_pt

TOL = 2e-3


def block_instances(p: Plan) -> list[tuple[str, str, kdb.Trans]]:
    """(instance name, block cell, transformation) in the top."""
    out = []
    for b in p.items:
        if b in BLOCK_COPIES:
            u, low = BLOCK_COPIES[b]
            out += [(u, b, kdb.Trans()), (low, b, p.flip())]
        else:
            out.append((b, b, kdb.Trans()))
    return out


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    cells: dict[str, gf.Component] = {}
    refs = {}
    for b, items in p.items.items():
        c = cells[b] = gf.Component(name=b)
        for it in items.values():
            r = c.add_ref(it.cell, name=it.id)
            r.trans = it.trans
            refs[b, it.id] = r
        for net, xy, lay in p.labels.get(b, []):
            checks.net_label(c, net, xy, layer_name=lay)
    ports = []
    for inst, b, t in block_instances(p):
        for iid in p.items[b]:
            for prt in refs[b, iid].ports:
                if prt.port_type == "optical":
                    ports.append((inst, b, iid, prt.name, t_pt(t, prt.center), t_ori(t, prt.orientation)))
    done = set()
    for inst, b, iid, pn, (x, y), o in ports:
        for inst2, _, _, _, (x2, y2), o2 in ports:
            if inst2 != inst and abs(x - x2) < TOL and abs(y - y2) < TOL and abs((o - o2) % 360 - 180) < 0.1:
                if (b, iid, pn) not in done:
                    done.add((b, iid, pn))
                    cells[b].add_port(f"{iid}_{pn}", port=refs[b, iid].ports[pn])
    for (b, iid), r in refs.items():
        if iid.startswith("heat"):
            for pn in ("e1", "e2"):
                cells[b].add_port(f"{iid}_{pn}", port=r.ports[pn])
    return cells
