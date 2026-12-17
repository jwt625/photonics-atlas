"""Block cells of the InGaAsP / silicon programmable mesh from the placement plan (blocks/plan.py). Instance names =
netlist ids.

Top-level children:
  c<col>_m<n>  24 modules: c1_m1-m4 mzi_in, the others mzi_pair or mzi_side (cells/devices.py); children ps_u, ps_l, ps, com,
               dc, dc_in, dc_out, stub, ... have the joined ids c1_m1_ps_u, ...
  io           edge couplers ec_<row> and filter couplers flt_<row>_1 / _2
  guides       every guide between them: lk_<col><col + 1>_<mode>, eg_<row>_<part>, lp_<row>, lp_align
  metal        pads pad_t01-t34 / pad_b01-b34, gate leads ld_<pad>, common lines bus_1-bus_9 with their net labels
  marks        circuit name and the two marks at the left edge
Seams: guides mate with the exported optical ports of the modules, the io block; leads end on the gate electrodes, the tabs
of the common electrodes on the common lines.
"""

from __future__ import annotations

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.common import add_region, params, region
from ..cells.wg import route
from .plan import Plan, g

BLOCKS = ["io", "guides", "metal", "marks"]


def module(p: Plan, kind: str) -> gf.Component:
    return getattr(dv, kind)(**p.cellargs[kind])


def build_blocks(p: Plan) -> dict[str, gf.Component]:
    blocks = {b: gf.Component(name=b) for b in BLOCKS}
    w = float(params("xsection")["width"])
    io = blocks["io"]
    for k, xy in p.edges.items():
        r = io.add_ref(dv.edge_coupler(), name=f"ec_{k:02d}")
        r.dmove(xy)
        io.add_port(f"o_ec_{k:02d}", port=r.ports["o2"])
    for n, xy in p.filters.items():
        r = io.add_ref(dv.filter_dc(), name=n)
        r.dmove(xy)
        io.add_port(f"o_{n}_w", port=r.ports["o1"])
        io.add_port(f"o_{n}_e", port=r.ports["o2"])
    gd = blocks["guides"]
    for wi in p.wires:
        P = np.asarray(wi.pts, float)
        if len(P) == 2 and abs(P[0][1] - P[1][1]) < 1e-9 and P[1][0] > P[0][0]:
            c = dv.straight(g(P[1][0] - P[0][0]))
        else:
            c = route(f"wg_{wi.id}", P - P[0], wi.h0, wi.h1, wi.rmin, width=w)
        r = gd.add_ref(c, name=wi.id)
        r.dmove((float(P[0][0]), float(P[0][1])))
        gd.add_port(f"o_{wi.id}_o1", port=r.ports["o1"])
        gd.add_port(f"o_{wi.id}_o2", port=r.ports["o2"])
    m = blocks["metal"]
    for n, xy in p.pads.items():
        r = m.add_ref(dv.pad(), name=n)
        if n.startswith("pad_b"):
            r.dmirror_y(0.0)
        r.dmove(xy)
        if n not in p.pad_use:
            checks.net_label(m, f"spare_{n[4:]}", xy)
    for ld in p.leads:
        m.add_ref(dv.lead_m1(ld.id, ld.pts, ld.end_width), name=ld.id)
    for c, pts in p.buses.items():
        b = dv.lead_m1(f"bus_{c}", pts)
        x = p.misc["bus_x"][c]
        dv.eport(b, "e3", x, p.misc["mesh_mid"], float(params("lead")["width"]), 180)
        m.add_ref(b, name=f"bus_{c}")
        checks.net_label(m, f"common_{c}", (x, g(p.misc["mesh_mid"] + 10.0)))
    mk = blocks["marks"]
    s, x, y = p.misc["text"]
    t = gf.Component(name="circuit_name")
    add_region(t, dv.die_text(s).moved(round(x / t.kcl.dbu), round(y / t.kcl.dbu)), "TEXT")
    mk.add_ref(t, name="text")
    for n in ("top", "bottom"):
        boxes = p.misc["marks"][n]
        c = gf.Component(name=f"edge_mark_{n}")
        add_region(c, region([dv.box(*b) for b in boxes]), "TEXT")
        mk.add_ref(c, name=f"mark_{n}")
    return blocks


def clear_band(core: kdb.Region, p: Plan, dbu: float) -> kdb.Region:
    """Outline of the band without fill: silicon and letters grown by the margin, wider along the edge couplers."""
    c = params("clear")
    m, h, xl = (float(c[k]) for k in ("margin", "edge_half", "edge_length"))
    s, x, y = p.misc["text"]
    letters = dv.die_text(s).moved(round(x / dbu), round(y / dbu))
    r = (core + letters).merged().sized(round(m / dbu), 2).merged()
    r += region([dv.box(*b) for b in p.misc["marks"]["clear"]])
    r += region([dv.box(0.0, y - h, xl, y + h) for _, y in p.edges.values()])
    x0, y0, x1, y1 = p.misc["window"]
    r = r.merged().sized(500).sized(-500).merged() & region([dv.box(x0, y0, x1, y1)])
    r.smooth(60)
    return r.merged()
