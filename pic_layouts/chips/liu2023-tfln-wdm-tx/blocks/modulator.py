"""Block `mod<k>` (cell mod_ch<k>): channel k = input coupler, FP-cavity modulator, through port and the loop to the
filter, drawn in top-cell coordinates (instanced at the origin).

Instances (names = netlist ids):
    mod<k>_gc_in, mod<k>_in      channel input grating coupler; route north, right turn east, straight to the mode
                                 (de)multiplexer, the last 10 um tapering 1 -> 0.6 um into B [paper: p.3 Fig. 1(a, b)]
    mod<k>_mux                   mode (de)multiplexer, ending at the measured end of L23 [paper: p.4]
    mod<k>_link                  straight of width wa2 from the end of L23 to the cavity, length = measured grating gap
    mod<k>_fp                    FP cavity, starting at the measured grating gap after the end of L23
    mod<k>_el_top, mod<k>_el_bot Ti/Au electrodes; outer edges measured, inner edges d/2 = 2.5 um from the cavity axis
                                 [paper: p.5]; net labels ch<k>_electrode_upper / _lower (which is ground: not stated)
    mod<k>_thru, mod<k>_gc_thru  through route (asymmetric taper wa2 -> 1 um, east, right turn south) and its coupler
                                 [measured: picture]
    mod<k>_loop                  A left -> west to the bend tangent, 180 deg right turn, east, last 10 um tapering
                                 1 -> 0.6 um into the filter stage B [paper: p.3 Fig. 1(a)] [measured: semicircle]
Block port (seam to block wdm):
    o_loop  mod<k>_loop.o2 (facing east, wb1) = wdm port o_ch<k> (wdm_mux<k>.o2, B left)
"""

from __future__ import annotations

import gdsfactory as gf

from pic_layouts.harness import checks

from ..cells.gc import grating_coupler
from ..cells.metal import electrode
from ..cells.mux import mode_mux
from ..cells.mwg import fp_cavity
from ..cells.route import route
from .plan import plan


def modulator_block(k: int) -> gf.Component:
    p = plan()
    ch = p.ch[k - 1]
    r, off, lead = p.radius, p.gc_center_offset, ch.lead
    c = gf.Component(name=f"mod_ch{k}")
    m = c.add_ref(mode_mux(), name=f"mod{k}_mux")
    m.move((ch.mux_x, p.y_mod))
    y_axis = p.y_mod + p.a_shift  # cavity axis = A right-end centre
    c.add_ref(route(start=(ch.mux_end, round(y_axis, 3)), heading=0.0, segs=(("s", round(ch.fp_x0 - ch.mux_end, 3)),),
                    radius=r, width=p.wa2), name=f"mod{k}_link")
    f = c.add_ref(fp_cavity(channel=k), name=f"mod{k}_fp")
    f.move((ch.fp_x0, y_axis))
    w = round(ch.el_x1 - ch.el_x0, 3)
    y_in_top = round(y_axis + p.gap_d / 2, 3)
    y_in_bot = round(y_axis - p.gap_d / 2, 3)
    top = c.add_ref(electrode(width=w, height=round(p.el_top - y_in_top, 3)), name=f"mod{k}_el_top")
    top.move((ch.el_x0, y_in_top))
    bot = c.add_ref(electrode(width=w, height=round(y_in_bot - p.el_bot, 3)), name=f"mod{k}_el_bot")
    bot.move((ch.el_x0, p.el_bot))
    checks.net_label(c, f"ch{k}_electrode_upper", tuple(top.ports["e1"].center))
    checks.net_label(c, f"ch{k}_electrode_lower", tuple(bot.ports["e1"].center))

    gc = grating_coupler()
    # input: from the coupler north, right turn east, taper into B
    y_b = p.y_mod - p.b_off
    y0 = ch.gc_in[1] + off
    inp = c.add_ref(route(start=(round(ch.tangent_x - r, 3), round(y0, 3)), heading=90.0,
                          segs=(("s", round(y_b - r - y0, 3)), ("a", -90.0), ("s", lead)),
                          radius=r, taper_end=(p.wb1, 0.0)), name=f"mod{k}_in")
    g = c.add_ref(gc, name=f"mod{k}_gc_in")
    g.connect("o1", inp.ports["o1"])
    # through: cavity end east, right turn south to the through coupler
    gx, gy = ch.gc_thru
    th = c.add_ref(route(start=(ch.fp_x1, p.y_mod), heading=0.0,
                         segs=(("s", round(gx - r - ch.fp_x1, 3)), ("a", -90.0), ("s", round(p.y_mod - r - (gy + off), 3))),
                         radius=r, taper_start=(p.wa2, p.a_shift)), name=f"mod{k}_thru")
    g = c.add_ref(gc, name=f"mod{k}_gc_thru")
    g.connect("o1", th.ports["o2"])
    # loop: A left west, 180 deg right turn, taper into the filter stage B
    lp = c.add_ref(route(start=(ch.mux_x, p.y_mod), heading=180.0, segs=(("s", lead), ("a", -180.0), ("s", lead)),
                         radius=r, taper_end=(p.wb1, 0.0)), name=f"mod{k}_loop")
    c.add_port("o_loop", port=lp.ports["o2"])
    return c
