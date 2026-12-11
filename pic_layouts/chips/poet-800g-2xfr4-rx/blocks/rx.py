"""Receiver block `rx`: the flip-chip photodiode-array die and TIA die footprints and the features beside them.

Members: pd_die (photodiode-array die footprint with optical ports o1..o8 at the lanes), tia (TIA die footprint),
tear1..tear9 (teardrop shapes), pd_bumps (16 small pads at the die's right edge, aggregate). The eight photodiodes
(pd1..pd8) are on the die face, which faces the interposer: not drawn (netlist `withheld`).
Block ports: o_lane1..o_lane8 = pd_die o1..o8 (right edge of the die at the measured lane y, facing east).
"""

from __future__ import annotations

import gdsfactory as gf

from ..cells import dies
from .plan import L, P, Y, raw


def rx_block() -> gf.Component:
    pl = raw()
    c = gf.Component(name="rx")
    x0, y0, x1, y1 = pl["pd_die"]
    lo = P(x0, y1)                                          # lower-left corner (um)
    w, h = L(x1 - x0), L(y1 - y0)
    lanes = tuple(round(Y(y) - lo[1], 4) for y in pl["lanes_y"])
    pd = c.add_ref(dies.pd_array_die(round(w, 4), round(h, 4), lanes), name="pd_die").move(tuple(lo))
    for k in range(1, 9):
        c.add_port(f"o_lane{k}", port=pd.ports[f"o{k}"])
    t0, t_y0, t1, t_y1 = pl["tia_die"]
    c.add_ref(dies.tia_die(round(L(t1 - t0), 4), round(L(t_y1 - t_y0), 4)), name="tia").move(tuple(P(t0, t_y1)))
    td = pl["teardrops"]
    tear = dies.teardrop(round(L(td["r"]), 4), round(L(td["cx"] - td["tip_x"]), 4), round(L(td["tip_w"]), 4))
    for k, y in enumerate(td["y"], start=1):
        c.add_ref(tear, name=f"tear{k}").move(tuple(P(td["cx"], y)))
    bw, bh = pl["pd_bump_px"]
    pts = [tuple(P(pl["pd_bumps_x"], y)) for y in pl["pd_bumps_y"]]
    c.add_ref(dies.pad_set("pd_bump_pads", pts, None, None, rect=(L(bw), L(bh)), rect_layer="BUMP"), name="pd_bumps")
    return c
