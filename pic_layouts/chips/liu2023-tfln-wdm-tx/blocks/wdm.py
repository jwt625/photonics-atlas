"""Block `wdm`: the four-channel WDM filter on the bus row with the output and bus-end couplers, drawn in top-cell
coordinates (instanced at the origin).

Instances (names = netlist ids):
    wdm_mux1..4, wdm_mwg1..4  mode (de)multiplexers (ending at the measured end of L23) and filter MWGs (starting at the
                              measured grating gap after it) [paper: p.3 Fig. 1(c); p.4]; order lambda1 < ... < lambda4
                              from the output side [paper: p.5]
    wdm_link1..4              straight of width wa2 from the end of L23 to the MWG, length = measured grating gap
    wdm_bus1..3               MWG k -> stage k+1: asymmetric taper wa2 -> 1 um keeping the gap-side edge straight
                              [assumed], then straight
    wdm_out, wdm_gc_out       stage 1 A left -> west to the bend tangent, right turn north -> output coupler
                              [paper: p.3 Fig. 1(a)]
    wdm_end, wdm_gc_end       MWG 4 -> asymmetric taper, east, right turn south -> bus-end coupler [measured]
Block ports (seams to blocks mod1..mod4):
    o_ch1..o_ch4  wdm_mux<k>.o2 (B left, facing west, wb1) = mod<k> port o_loop
"""

from __future__ import annotations

import gdsfactory as gf

from ..cells.gc import grating_coupler
from ..cells.mux import mode_mux
from ..cells.mwg import mwg_filter
from ..cells.route import route
from .plan import plan


def wdm_block() -> gf.Component:
    p = plan()
    r, off = p.radius, p.gc_center_offset
    c = gf.Component(name="wdm")
    muxes = []
    y_axis = round(p.y_bus + p.a_shift, 3)
    for ch in p.ch:
        m = c.add_ref(mode_mux(), name=f"wdm_mux{ch.k}")
        m.move((ch.mux_x, p.y_bus))
        c.add_ref(route(start=(ch.mux_end, y_axis), heading=0.0, segs=(("s", round(ch.mwg_x0 - ch.mux_end, 3)),),
                        radius=r, width=p.wa2), name=f"wdm_link{ch.k}")
        g = c.add_ref(mwg_filter(channel=ch.k), name=f"wdm_mwg{ch.k}")
        g.move((ch.mwg_x0, y_axis))
        muxes.append(m)
    for i in range(len(p.ch) - 1):
        x0 = p.ch[i].mwg_x1
        c.add_ref(route(start=(x0, p.y_bus), heading=0.0, segs=(("s", round(p.ch[i + 1].mux_x - x0, 3)),),
                        radius=r, taper_start=(p.wa2, p.a_shift)), name=f"wdm_bus{i + 1}")
    gc = grating_coupler()
    c1 = p.ch[0]
    o = c.add_ref(route(start=(c1.mux_x, p.y_bus), heading=180.0,
                        segs=(("s", c1.lead), ("a", -90.0), ("s", round(p.gc_out[1] - off - (p.y_bus + r), 3))),
                        radius=r), name="wdm_out")
    g = c.add_ref(gc, name="wdm_gc_out")
    g.connect("o1", o.ports["o2"])
    c4 = p.ch[-1]
    gx, gy = p.gc_end
    e = c.add_ref(route(start=(c4.mwg_x1, p.y_bus), heading=0.0,
                        segs=(("s", round(gx - r - c4.mwg_x1, 3)), ("a", -90.0), ("s", round(p.y_bus - r - (gy + off), 3))),
                        radius=r, taper_start=(p.wa2, p.a_shift)), name="wdm_end")
    g = c.add_ref(gc, name="wdm_gc_end")
    g.connect("o1", e.ports["o2"])
    for ch, mx in zip(p.ch, muxes, strict=True):
        c.add_port(f"o_ch{ch.k}", port=mx.ports["o2"])
    return c
