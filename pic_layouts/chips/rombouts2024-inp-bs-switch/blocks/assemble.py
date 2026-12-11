"""Block cells from the plan (blocks/plan.py): one cell per netlist block, children named by their netlist ids.

Blocks (cell name = instance name in the top):
  split1..split4   input splitters: MMI split1, two MMIs split2, the input waveguide and the two fans
  comb1..comb4     output combiners: two MMIs comb2, MMI comb1, the two fans and the output waveguide
  fabric           the 16 switch paths: route pieces, 14 gate SOAs, 36 shuffle crossings
  metal            17 bond pads and 17 traces, one net label per SOA net
  t_mmi, t_mmi2, t_wg, t_wg2, t_wgc5, t_1x8   test circuits
All children are placed in chip coordinates (block cells at the origin of the top).

Block ports (the seams between blocks): every child port that mates with a child port of another block is exported
as `<child id>_<port>` (fabric route ends at the split2 / comb2 MMI ports, and those MMI ports). Ports that mate
nowhere stay unexported and are allowlisted in config/checks.yaml with their reason (facet ends, MMI ports with
termination stubs).
"""

from __future__ import annotations

from collections import defaultdict

import gdsfactory as gf

from pic_layouts.harness import checks

from ..cells import devices, wg
from .plan import Plan

TOL = 1e-3


def _dev_cell(d) -> gf.Component:
    if d.kind == "mmi":
        return devices.mmi2x2()
    if d.kind == "soa":
        return devices.soa(length=round(d.length, 4), land=d.land[0], dx=d.land[1])
    if d.kind == "crossing":
        return devices.crossing()
    if d.kind == "pad":
        return devices.pad(sx=d.size[0], sy=d.size[1])
    raise ValueError(d.kind)


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    members: dict[str, list] = defaultdict(list)
    for d in p.devs.values():
        members[d.block].append(("dev", d))
    for w in p.wires:
        members[w.block].append(("wire", w))
    for t in p.traces:
        members["metal"].append(("trace", t))
    refs: dict[str, dict[str, gf.ComponentReference]] = {}
    cells: dict[str, gf.Component] = {}
    for blk, items in members.items():
        c = gf.Component(name=blk)
        rr = {}
        for kind, it in items:
            if kind == "dev":
                if it.kind == "comb":
                    lines, bar = it.pts
                    cell = wg.comb("comb_t_wgc5", lines, bar)
                    r = c.add_ref(cell, name=it.id)
                else:
                    r = c.add_ref(_dev_cell(it), name=it.id)
                    r.move(it.xy)
            elif kind == "wire":
                r = c.add_ref(wg.route(it.cell, it.pts, it.rmin), name=it.id)
            else:
                r = c.add_ref(devices.trace(f"trace_{it.id[3:]}", it.pts), name=it.id)
                # label at the middle of the longest segment after the first: on the trace's own metal (the metal block's own seed,
                # which the SOA port landing joins), away from the pad and the SOA electrode
                segs = list(zip(it.pts[:-1], it.pts[1:], strict=True))
                segs = segs[1:] or segs  # not the segment leaving the pad centre (the label would sit on the pad)
                a, b = max(segs, key=lambda ab: abs(ab[1][0] - ab[0][0]) + abs(ab[1][1] - ab[0][1]))
                checks.net_label(c, it.net, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
            rr[it.id] = r
        refs[blk] = rr
        cells[blk] = c
    # export ports that mate across blocks
    allp = []
    for blk, rr in refs.items():
        for iid, r in rr.items():
            for prt in r.ports:
                if prt.port_type != "optical":
                    continue
                allp.append((blk, iid, prt))
    for blk, iid, prt in allp:
        x, y = prt.center
        for blk2, _iid2, prt2 in allp:
            if blk2 == blk:
                continue
            x2, y2 = prt2.center
            if (
                abs(x - x2) < TOL
                and abs(y - y2) < TOL
                and abs(((prt.orientation - prt2.orientation) % 360) - 180) < 1e-3
            ):
                cells[blk].add_port(f"{iid}_{prt.name}", port=prt)
                break
    return cells
