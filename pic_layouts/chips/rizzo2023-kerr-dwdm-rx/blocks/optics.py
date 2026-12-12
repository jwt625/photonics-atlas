"""Optical blocks of the receiver: edge couplers, loopback, coupler-2 monitor, de-interleaver, filter banks.

Block ports (seams; positions from config/placement.yaml through plan / geo):
  edge       o_ec1..o_ec8      Si side of each edge coupler at x 245 px, facing east
  loopback   o_a, o_b          meet edge.o_ec1, edge.o_ec8
  mon2       o_in              meets edge.o_ec2; e_pd1, e_pd2 (photodiode contacts, facing north)
  deint      i_ec3..i_ec7      meet edge.o_ec3..o_ec7; o_bankA..o_bankD at the bus input of filter 1 of each bank;
             e_s1_1, e_s1_2, e_s2a_1, e_s2a_2, e_s2b_1, e_s2b_2 (loop heater leads)
  bank<b>    o_in              = filter 1's bus input (ring<b>1.o1), meets deint.o_bank<b>; e_r<k>_1, e_r<k>_2 (filter heater leads, facing west);
             e_mon1, e_mon2 (bus monitor photodiode contacts, facing south)
Waveguide routes: route cells with partial Euler corners (cells/euler.py, p = 0.5) and one Euler S-bend per lateral
offset; every route cell name is in checks.yaml bends.smooth.cells.
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells import route
from ..cells.common import params
from . import geo
from .plan import L, P, X, Y, raw


def _xy(port) -> np.ndarray:
    return np.array([float(port.center[0]), float(port.center[1])])


def _route(c: gf.Component, name: str, pts, r_max: float | None = None) -> gf.ComponentReference:
    C, R = route.centreline(np.asarray(pts, float), r_max=r_max)
    return c.add_ref(route.route_cell(name, C, R), name=name)


def _sbend(c: gf.Component, name: str, a, b, heading: float = 0.0) -> gf.ComponentReference:
    a, b = np.asarray(a, float), np.asarray(b, float)
    u = (math.cos(math.radians(heading)), math.sin(math.radians(heading)))
    if abs(float((b - a)[0] * u[1] - (b - a)[1] * u[0])) < 1e-6:
        return c.add_ref(route.route_cell(name, np.array([a, b]), math.inf), name=name)
    C, R = route.sbend_points(a, b, heading)
    return c.add_ref(route.route_cell(name, C, R), name=name)


def _route_sbend(c: gf.Component, name: str, pts, end, heading: float = 0.0) -> gf.ComponentReference:
    """Manhattan polyline with Euler corners, then one S-bend from its last point to `end` (heading at both ends)."""
    C1, R1 = route.centreline(np.asarray(pts, float))
    C2, R2 = route.sbend_points(np.asarray(pts[-1], float), np.asarray(end, float), heading)
    return c.add_ref(route.route_cell(name, route.join(C1, C2), min(R1, R2)), name=name)


def _term(c: gf.Component, name: str, port) -> None:
    """Termination taper on an unused port (any orientation)."""
    r = c.add_ref(dv.termination(), name=name)
    r.rotate(float(port.orientation))
    r.move(tuple(_xy(port)))


# --------------------------------------------------------------------------------------------------------------------
def edge_block() -> gf.Component:
    e = raw()["edge"]
    c = gf.Component(name="edge")
    length = L(float(e["x_escalator"]) - float(e["x_facet"]))
    for k, y in enumerate(e["y"], start=1):
        r = c.add_ref(dv.edge_coupler(round(length, 3)), name=f"ec{k}")
        r.move(tuple(P(e["x_facet"], y)))
        c.add_port(f"o_ec{k}", port=r.ports["o1"])
    return c


def ec_port(k: int) -> np.ndarray:
    e = raw()["edge"]
    return P(e["x_escalator"], e["y"][k - 1])


def loopback_block() -> gf.Component:
    lb = raw()["loopback"]
    c = gf.Component(name="loopback")
    a, b = ec_port(1), ec_port(8)
    xr = X(lb["right_x"])
    r = _route(c, "loopback_wg", [a, (xr, a[1]), (xr, b[1]), b], r_max=L(lb["corner_radius_px"]))
    c.add_port("o_a", port=r.ports["o1"])
    c.add_port("o_b", port=r.ports["o2"])
    return c


# --------------------------------------------------------------------------------------------------------------------
def _monitor(c: gf.Component, pre: str) -> tuple[gf.ComponentReference, gf.ComponentReference]:
    """Monitor tree, one design for all five monitors (config/cells.yaml `monitor`, monitor frame of geo.mon_frame):
    input three-port 3 dB splitter, one splitter on each arm, four waveguides into the four Ge segments of the
    photodiode bar. Returns (input splitter, photodiode)."""
    p, sp = params("monitor"), params("splitter")
    o, mir = geo.mon_frame(pre)
    body = float(sp["length_um"])
    ax, ay = float(p["arm_x_um"]), float(p["arm_y_um"])

    def fy(port) -> float:  # frame y of a port
        return (float(port.center[1]) - o[1]) * (-1.0 if mir else 1.0)

    def place(cell, name, frame_xy):
        r = c.add_ref(cell, name=name)
        if mir:
            r.mirror_y()
        r.move(tuple(geo.mon_to_die(pre, frame_xy)))
        return r

    s0 = place(dv.splitter(), f"{pre}_split", (-body / 2, 0.0))
    su = place(dv.splitter(), f"{pre}_split_u", (ax - body / 2, ay))
    sl = place(dv.splitter(), f"{pre}_split_l", (ax - body / 2, -ay))
    pd = place(dv.mon_pd(), f"{pre}_pd", (float(p["bar_x_um"]), 0.0))
    hi, lo = sorted(("o2", "o3"), key=lambda n: -fy(s0.ports[n]))
    run = float(p["arm_sbend_um"])
    for nm, a_, t_ in ((f"{pre}_arm_u", s0.ports[hi], su.ports["o1"]), (f"{pre}_arm_l", s0.ports[lo], sl.ports["o1"])):
        a, t = _xy(a_), _xy(t_)
        C, R = route.sbend_points(a, np.array([a[0] + run, t[1]]), 0.0)
        c.add_ref(route.route_cell(nm, route.join(C, np.array([C[-1], t])), R), name=nm)
    k = 1
    for arm in (su, sl):
        for pn in sorted(("o2", "o3"), key=lambda n, a=arm: -fy(a.ports[n])):
            _sbend(c, f"{pre}_out{k}", _xy(arm.ports[pn]), _xy(pd.ports[f"o{k}"]))
            k += 1
    return s0, pd


def mon2_block() -> gf.Component:
    """Monitor photodiode on coupler 2: the coupler-2 line straight into the monitor tree."""
    c = gf.Component(name="mon2")
    s0, pd = _monitor(c, "mon2")
    win = _route(c, "mon2_in", [ec_port(2), _xy(s0.ports["o1"])])
    c.add_port("o_in", port=win.ports["o1"])
    c.add_port("e_pd1", port=pd.ports["e1"])
    c.add_port("e_pd2", port=pd.ports["e2"])
    return c


# --------------------------------------------------------------------------------------------------------------------
def _stage(c: gf.Component, st: str, bus_y_um: float, above: bool) -> dict[str, gf.ComponentReference]:
    """One RMZI stage: two point couplers on the bus, the straight arm between them, the loop with its heater."""
    s = raw()["deint"][st]
    out = {}
    for nm, xk in (("cin", "cin_x"), ("cout", "cout_x")):
        r = c.add_ref(dv.coupler_point(), name=f"{st}_{nm}")
        if above:
            r.mirror_y()
        r.move((X(s[xk]), bus_y_um))
        out[nm] = r
    cin, cout = out["cin"], out["cout"]
    _route(c, f"{st}_arm", [_xy(cin.ports["o3"]), _xy(cout.ports["o2"])])
    _term(c, f"{st}_term", cin.ports["o1"])
    h = c.add_ref(dv.loop_heater(), name=f"{st}_heater")
    if above:
        h.mirror_y()
    h.move(tuple(geo.heater_origin(st)))
    y4, y1 = _xy(cin.ports["o4"])[1], _xy(cout.ports["o1"])[1]
    hl, hr, hy = X(s["hook_l_x"]), X(s["hook_r_x"]), Y(s["hook_y"])
    ol, orr, fy = X(s["outer_x"][0]), X(s["outer_x"][1]), Y(s["far_y"])
    _route(c, f"{st}_loop_a", [_xy(cin.ports["o4"]), (hl, y4), (hl, hy), (ol, hy), (ol, fy), _xy(h.ports["o1"])])
    _route(c, f"{st}_loop_b", [_xy(h.ports["o2"]), (orr, fy), (orr, hy), (hr, hy), (hr, y1), _xy(cout.ports["o1"])])
    out["heater"] = h
    return out


def deint_block() -> gf.Component:
    d, e = raw()["deint"], raw()["edge"]
    c = gf.Component(name="deint")
    y5 = Y(e["y"][4])
    s1 = _stage(c, "s1", y5, above=False)
    r = _route(c, "s1_in", [ec_port(5), _xy(s1["cin"].ports["o2"])])
    c.add_port("i_ec5", port=r.ports["o1"])
    tp = {}
    for nm, v in d["taps"].items():
        tp[nm] = c.add_ref(dv.coupler_x(), name=nm)
        tp[nm].move(tuple(P(v["x"], v["y"])))
    _sbend(c, "s1_out_a", _xy(s1["cout"].ports["o3"]), _xy(tp["x1a"].ports["o1"]))
    _sbend(c, "s1_out_b", _xy(s1["cout"].ports["o4"]), _xy(tp["x1b"].ports["o2"]))
    _term(c, "x1a_term", tp["x1a"].ports["o2"])
    _term(c, "x1b_term", tp["x1b"].ports["o1"])
    # coupler 4 and coupler 6 lines from the stage-1 taps
    a = _xy(tp["x1a"].ports["o3"])
    r = _route(c, "ec4_wg", [a, (X(d["ec4_x"]), a[1]), (X(d["ec4_x"]), Y(e["y"][3])), ec_port(4)])
    c.add_port("i_ec4", port=r.ports["o2"])
    a = _xy(tp["x1b"].ports["o4"])
    r = _route(c, "ec6_wg", [a, (X(d["ec6_x"]), a[1]), (X(d["ec6_x"]), Y(e["y"][5])), ec_port(6)])
    c.add_port("i_ec6", port=r.ports["o2"])
    # stage 2a above the upper line, stage 2b below the lower line
    s2a = _stage(c, "s2a", Y(d["hwy_u_y"]), above=True)
    s2b = _stage(c, "s2b", Y(d["hwy_l_y"]), above=False)
    a = _xy(tp["x1a"].ports["o4"])
    xu = X(d["hwy_u_x"])
    _route(c, "s2a_in", [a, (xu, a[1]), (xu, Y(d["hwy_u_y"])), _xy(s2a["cin"].ports["o2"])])
    _sbend(c, "s2b_in", _xy(tp["x1b"].ports["o3"]), _xy(s2b["cin"].ports["o2"]))
    _sbend(c, "s2a_out_a", _xy(s2a["cout"].ports["o3"]), _xy(tp["x2a_l"].ports["o2"]))
    _sbend(c, "s2a_out_b", _xy(s2a["cout"].ports["o4"]), _xy(tp["x2a_u"].ports["o1"]))
    _sbend(c, "s2b_out_a", _xy(s2b["cout"].ports["o3"]), _xy(tp["x2b_u"].ports["o1"]))
    _sbend(c, "s2b_out_b", _xy(s2b["cout"].ports["o4"]), _xy(tp["x2b_l"].ports["o2"]))
    _term(c, "x2a_u_term", tp["x2a_u"].ports["o2"])
    _term(c, "x2a_l_term", tp["x2a_l"].ports["o1"])
    _term(c, "x2b_u_term", tp["x2b_u"].ports["o2"])
    _term(c, "x2b_l_term", tp["x2b_l"].ports["o1"])
    _term(c, "x2a_l_out_term", tp["x2a_l"].ports["o4"])
    _term(c, "x2b_u_out_term", tp["x2b_u"].ports["o3"])
    # trunks: coupler 3 and coupler 7 lines, feeds to the four bank buses
    tx = {k: X(v) for k, v in d["trunk_x"].items()}
    a = _xy(tp["x2a_u"].ports["o3"])
    r = _route(c, "ec3_wg", [a, (tx["ec3"], a[1]), (tx["ec3"], Y(e["y"][2])), ec_port(3)])
    c.add_port("i_ec3", port=r.ports["o2"])
    a = _xy(tp["x2b_l"].ports["o4"])
    r = _route(c, "ec7_wg", [a, (tx["ec7"], a[1]), (tx["ec7"], Y(e["y"][6])), ec_port(7)])
    c.add_port("i_ec7", port=r.ports["o2"])
    for b, (tap, pn) in {
        "A": ("x2a_u", "o4"),
        "B": ("x2a_l", "o3"),
        "C": ("x2b_u", "o4"),
        "D": ("x2b_l", "o3"),
    }.items():
        a = _xy(tp[tap].ports[pn])
        xb = tx[f"bank{b}"]
        r = _route(c, f"feed{b}", [a, (xb, a[1]), (xb, geo.bus_y(b)), geo.bus_in(b)])
        c.add_port(f"o_bank{b}", port=r.ports["o2"])
    for st, s in (("s1", s1), ("s2a", s2a), ("s2b", s2b)):
        c.add_port(f"e_{st}_1", port=s["heater"].ports["e1"])
        c.add_port(f"e_{st}_2", port=s["heater"].ports["e2"])
    return c


# --------------------------------------------------------------------------------------------------------------------
def bank_block(b: str) -> gf.Component:
    dp, pdp = params("drop"), params("pd")
    c = gf.Component(name=f"bank{b}")
    prev = None
    for k in range(1, geo.N_COL + 1):
        cen = geo.ring_centre(b, k)
        f = c.add_ref(dv.ring_filter(geo.bus_half()), name=f"ring{b}{k}")
        f.move(tuple(cen))
        if prev is None:
            c.add_port("o_in", port=f.ports["o1"])
        else:
            _route(c, f"bus{b}{k - 1}", [prev, _xy(f.ports["o1"])])
        prev = _xy(f.ports["o2"])
        pd = c.add_ref(dv.pd_ge(), name=f"pd{b}{k}")
        pd.move(tuple(geo.pd_origin(b, k)))
        o3, pin = _xy(f.ports["o3"]), _xy(pd.ports["o1"])
        ux, ty = cen[0] + float(dp["u_x_um"]), cen[1] + float(dp["top_y_um"])
        _route(c, f"drop{b}{k}", [o3, (ux, o3[1]), (ux, ty), pin], r_max=float(dp["r_max_um"]))
        pads = geo.rf_pad_centres(b, k)
        pp = geo.pd_ports(b, k)
        for side, pe in (("top", "e1"), ("bot", "e2")):
            tip = pp[pe] - pads[side]
            tw = float(pdp[f"{pe}_w_um"])
            rp = c.add_ref(
                dv.rf_pad(round(float(tip[0]), 3), round(float(tip[1]), 3), tw, side), name=f"rf{b}{k}_{side}"
            )
            rp.move(tuple(pads[side]))
            checks.net_label(c, f"pd{b}{k}_{side}", tuple(pads[side]))
            checks.net_label(c, f"pd{b}{k}_{side}", tuple(pp[pe] + [-0.5, 0.0]))
        c.add_port(f"e_r{k}_1", port=f.ports["e1"])
        c.add_port(f"e_r{k}_2", port=f.ports["e2"])
    # bus monitor at the bus end: the monitor tree, mirrored (contacts toward the bottom)
    s0, pdm = _monitor(c, f"mon{b}")
    _route(c, f"bus{b}8", [prev, _xy(s0.ports["o1"])])
    c.add_port("e_mon1", port=pdm.ports["e1"])
    c.add_port("e_mon2", port=pdm.ports["e2"])
    return c
