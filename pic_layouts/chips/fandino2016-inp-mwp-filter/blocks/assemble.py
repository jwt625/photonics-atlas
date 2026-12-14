"""Block cells from the plan (blocks/plan.py): one cell per netlist block, children named by their netlist ids.

Blocks (cell name = instance name in the top):
  laser1    tunable DBR laser tl1 (feeds the MZM)
  laser2    tunable DBR laser tl2 (feeds the phase modulator)
  mzm       dual-drive MZM: input splitter, two arm phase sections, output 2 x 2 MMI and the arm waveguides
  pmod      phase modulator pm on the second laser line
  ramzi     RAMZI filter: two 3 dB MMIs, four ring couplers, four racetracks (two route halves each), six heaters
  coupler   3 dB coupler joining the Input waveguide and the phase modulator line, with its terminated stub
  rx        photodiode 4 (filter output)
  mzi23     2 x 3 MZI: input 2 x 2 MMI, delay arm with its crossing x1, heated lower arm, 3 x 3 MMI, three tap
            couplers and photodiodes 1-3
  routes    the interconnect waveguides between the blocks and their seven crossings
  edge      the two waveguide bundles along the north and south die edges (four guides each, facet to facet, not part
            of the paper's circuit)
  metal     DC and RF pads, leads and RF lines, one net label per lead
All children are placed in chip coordinates (block cells at the origin of the top).

Block ports (the seams between blocks): every child port that mates with a child port of another block is exported
as `<child id>_<port>`. Ports that mate nowhere stay unexported and are allowlisted in config/checks.yaml with their
reason (facet ends at the withheld spot-size converters, the terminated stub, the edge bundle ends).
"""

from __future__ import annotations

from collections import defaultdict

import gdsfactory as gf

from pic_layouts.harness import checks

from ..cells import devices, wg
from .plan import Plan

TOL = 1e-3


def _label_point(pts: list[tuple[float, float]]) -> tuple[float, float]:
    """Middle of the longest segment that is not the first one (the first leaves the pad centre); a single stub: near
    its device end."""
    segs = list(zip(pts[:-1], pts[1:], strict=True))
    segs = [s for s in segs if abs(s[1][0] - s[0][0]) + abs(s[1][1] - s[0][1]) > 1e-6]
    if len(segs) == 1:  # a single stub from the pad centre: label near the device end, off the pad
        a, b = segs[0]
        return a[0] + 0.9 * (b[0] - a[0]), a[1] + 0.9 * (b[1] - a[1])
    a, b = max(segs[1:], key=lambda ab: abs(ab[1][0] - ab[0][0]) + abs(ab[1][1] - ab[0][1]))
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def net_name(tid: str, to: str) -> str:
    """Net label of a lead: the device port it feeds (`rz_h_ul_e1`)."""
    return to.replace(".", "_")


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    cells: dict[str, gf.Component] = {}
    refs: dict[str, dict[str, gf.ComponentReference]] = defaultdict(dict)

    def blk(name: str) -> gf.Component:
        if name not in cells:
            cells[name] = gf.Component(name=name)
        return cells[name]

    for d in p.devs.values():
        c = blk(d.block)
        r = c.add_ref(d.cell, name=d.id)
        if d.rot:
            r.rotate(d.rot)
        r.move(d.at)
        refs[d.block][d.id] = r
    for w in p.wires:
        c = blk(w.block)
        refs[w.block][w.id] = c.add_ref(wg.route(f"wg_{w.id}", w.pts, w.rmin, h0=w.h0, h1=w.h1), name=w.id)
    for t in p.traces:
        c = blk("metal")
        refs["metal"][t.id] = c.add_ref(devices.trace(f"lead_{t.id}", t.line, t.width), name=t.id)
        checks.net_label(c, net_name(t.id, t.to), _label_point(t.pts))
    # export ports that mate across blocks
    allp = []
    for b, rr in refs.items():
        for iid, r in rr.items():
            for prt in r.ports:
                if prt.port_type != "optical":
                    continue
                allp.append((b, iid, prt))
    for b, iid, prt in allp:
        x, y = prt.center
        for b2, _iid2, prt2 in allp:
            if b2 == b:
                continue
            x2, y2 = prt2.center
            if abs(x - x2) < TOL and abs(y - y2) < TOL and abs(((prt.orientation - prt2.orientation) % 360) - 180) < 1e-3:
                cells[b].add_port(f"{iid}_{prt.name}", port=prt)
                break
    return cells
