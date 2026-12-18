"""Block cells of the 16 x 16 ring switch from the placement plan (blocks/plan.py). Instance names = netlist ids.

Top-level children:
  u01_01 - u16_16  the 256 unit cells (one shared cell `unit_cell`); child u01_01/ring has the id u01_01_ring, ...
                   children: ring, xing, pch (photoconductive heater), lead, pad, gtap (ground tap), dots
  guides           the bus guides: wv_<row>_<col> (column guide into the ring of that cell, from the crossing above
                   or the top edge), wh_<row>_<col> (row guide out of the ring of that cell, to the crossing east of it
                   or the right edge), wr_<row> (west end of each row) and wb_<col> (bar-output end of each column)
  ground           the row ground strips strip_01 - strip_16 and the ground bus gbus with its pad opening
  marks            dark rectangles mark_01 - mark_16 east of the last pad column (nature not identified)
Exported ports: the unit cell exports ring_o1, ring_o4, xing_o1 and xing_o4; the guides cell exports every guide
end that lands on a unit cell (<guide>_o1 / <guide>_o2), so the two mate as siblings in the top cell.
Seams: guides end on the ring and crossing ports of the unit cells (o1 / o4 of the ring, o1 / o4 of the crossing);
the ground taps end inside the strips; the strips end under the ground bus on their joints (VIA1).
"""

from __future__ import annotations

import gdsfactory as gf

from ..cells import devices as dv
from ..cells.common import add_region, box, params, region
from .plan import N, Plan, uid

UNIT_CHILDREN = ("ring", "xing", "pch", "lead", "pad", "gtap", "dots")


def unit_cell() -> gf.Component:
    c = gf.Component(name="unit_cell")
    c.add_ref(dv.ring_adddrop(), name="ring")
    c.add_ref(dv.crossing(), name="xing")
    c.add_ref(dv.pc_heater(), name="pch")
    c.add_ref(dv.lead_sig(), name="lead")
    r = c.add_ref(dv.pad80(), name="pad")
    r.dmove(tuple(float(v) for v in params("pad")["centre"]))
    c.add_ref(dv.ground_tap(), name="gtap")
    c.add_ref(dv.dot_row(), name="dots")
    for ch, ports in (("ring", ("o1", "o4")), ("xing", ("o1", "o4"))):
        for pn in ports:
            c.add_port(f"{ch}_{pn}", port=c.insts[ch].ports[pn])
    return c


def strip_cell(st: dict) -> gf.Component:
    c = gf.Component(name=st["id"])
    x0, y0, x1, y1 = st["box"]
    add_region(c, region([box(x0, y0, x1, y1)]), "M1")
    add_region(c, region([box(*st["joint"])]), "VIA1")
    ym = round(y0 + 0.5, 3)
    for k, x in enumerate(st["taps"], start=1):
        c.add_port(f"e{k}", center=(x, ym), width=2.0, orientation=270, layer=dv.layer("M1"), port_type="electrical")
    jx = round((st["joint"][0] + st["joint"][2]) / 2, 3)
    c.add_port(f"e{N + 1}", center=(jx, round((y0 + y1) / 2, 3)), width=2.0, orientation=0, layer=dv.layer("M1"),
               port_type="electrical")
    return c


def bus_cell(p: Plan) -> gf.Component:
    c = gf.Component(name="ground_bus")
    x0, y0, x1, y1 = p.bus
    ins = float(params("pad")["open_inset"])
    add_region(c, region([box(x0, y0, x1, y1)]), "M2")
    add_region(c, region([box(x0 + ins, y0 + ins, x1 - ins, y1 - ins)]), "PADOPEN")
    for k, st in enumerate(p.strips, start=1):
        jx = round((st["joint"][0] + st["joint"][2]) / 2, 3)
        c.add_port(f"e{k}", center=(jx, round((st["box"][1] + st["box"][3]) / 2, 3)), width=2.0, orientation=180,
                   layer=dv.layer("M2"), port_type="electrical")
    return c


def mark_cell(k: int, b: tuple[float, float, float, float]) -> gf.Component:
    c = gf.Component(name=f"mark_{k:02d}")
    add_region(c, region([box(*b)]), "MARK_RECT")
    return c


def build_blocks(p: Plan) -> tuple[gf.Component, dict[str, gf.Component]]:
    """(unit cell, {block name: block cell}); every block shares the chip origin."""
    uc = unit_cell()
    gd = gf.Component(name="guides")
    for gu in p.guides:
        r = gd.add_ref(dv.guide(gu.length, gu.vertical), name=gu.id)
        r.dmove(gu.xy)
        for end, pn in ((gu.a, "o1"), (gu.b, "o2")):
            if end is not None and end.startswith("u"):
                gd.add_port(f"{gu.id}_{pn}", port=r.ports[pn])
    grd = gf.Component(name="ground")
    for st in p.strips:
        grd.add_ref(strip_cell(st), name=st["id"])
    grd.add_ref(bus_cell(p), name="gbus")
    mk = gf.Component(name="marks")
    for k, b in enumerate(p.marks, start=1):
        mk.add_ref(mark_cell(k, b), name=f"mark_{k:02d}")
    return uc, {"guides": gd, "ground": grd, "marks": mk}


def unit_ids() -> list[tuple[int, int, str]]:
    return [(i, j, uid(i, j)) for i in range(N) for j in range(N)]
