"""Block cells from the plan (blocks/plan.py): one cell per top-level netlist block, children named by netlist ids.

Blocks (cell name = instance name in the top):
  split1..split8   facet guide, booster SOA and 1 x 2 MMI tree of one input
  comb1..comb8     the 8 x 1 MMI tree and the facet guide of one output
  fabric           the switch paths: route pieces, gate SOAs, shuffle crossings
  metal            59 bond pads and 54 leads, one net label per lead
  marks            text and marks (blocks/marks.py)
All children are placed in chip coordinates (block cells at the origin of the top). A child port that mates with a
child port of another block is exported as `<child id>_<port>`; ports that mate nowhere stay unexported and are
allowlisted in config/checks.yaml with their reason.
"""

from __future__ import annotations

from collections import defaultdict

import gdsfactory as gf

from pic_layouts.harness import checks

from ..cells import devices, wg
from .plan import Dev, Plan

TOL = 1e-3


def _cell(d: Dev) -> gf.Component:
    if d.kind == "mmi":
        return devices.mmi1x2()
    if d.kind == "soa":
        return devices.soa(length=round(d.length, 4), land=d.land[0], dx=d.land[1], metal_w=d.metal_w)
    if d.kind == "crossing":
        return devices.crossing(a1=d.angles[0], a2=d.angles[1])
    if d.kind == "pad":
        return devices.pad()
    raise ValueError(d.kind)


def _label_point(pts: list[tuple[float, float]], last: float) -> tuple[float, float]:
    """On the lead's own metal, away from the pad and the contact bar: the middle of the longest segment that does not
    leave the pad; a lead of one segment: `last` um before its end."""
    segs = list(zip(pts[:-1], pts[1:], strict=True))
    if len(segs) == 1:
        (ax, ay), (bx, by) = segs[0]
        n = abs(bx - ax) + abs(by - ay)
        t = max(0.0, 1 - last / n)
        return ax + t * (bx - ax), ay + t * (by - ay)
    a, b = max(segs[1:], key=lambda s: abs(s[1][0] - s[0][0]) + abs(s[1][1] - s[0][1]))
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    cells: dict[str, gf.Component] = {}
    refs: dict[str, dict[str, gf.ComponentReference]] = defaultdict(dict)

    def blk(name: str) -> gf.Component:
        if name not in cells:
            cells[name] = gf.Component(name=name)
        return cells[name]

    for d in p.devs.values():
        r = blk(d.block).add_ref(_cell(d), name=d.id)
        if d.rot:
            r.rotate(d.rot)
        r.move(d.xy)
        refs[d.block][d.id] = r
    for w in p.wires:
        refs[w.block][w.id] = blk(w.block).add_ref(
            wg.route(f"{w.family}_{w.id}", w.pts, w.rmin, h0=w.h0, h1=w.h1), name=w.id
        )
    for t in p.leads:
        c = blk("metal")
        refs["metal"][t.id] = c.add_ref(devices.lead(t.id, t.pts), name=t.id)
        checks.net_label(c, t.net, _label_point(t.pts, 32.0))
    ports = [
        (b, iid, q) for b, rr in refs.items() for iid, r in rr.items() for q in r.ports if q.port_type == "optical"
    ]
    at: dict[tuple[int, int], list] = defaultdict(list)
    for b, iid, q in ports:
        at[(round(q.center[0] * 100), round(q.center[1] * 100))].append((b, iid, q))
    for b, iid, q in ports:
        x, y = q.center
        kx, ky = round(x * 100), round(y * 100)
        near = [t for dx in (-1, 0, 1) for dy in (-1, 0, 1) for t in at.get((kx + dx, ky + dy), [])]
        for b2, _i, q2 in near:
            if (
                b2 != b
                and abs(x - q2.center[0]) < TOL
                and abs(y - q2.center[1]) < TOL
                and abs(((q.orientation - q2.orientation) % 360) - 180) < 1e-3
            ):
                cells[b].add_port(f"{iid}_{q.name}", port=q)
                break
    return cells
