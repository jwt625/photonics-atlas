"""Optical blocks of the transmitter: edge couplers, six (de)interleaver cells, the lines between their stages with the
10 % taps, the loops around the left side, the four modulator banks.

Block ports (seams; positions from config/placement.yaml through plan / geo):
  edge        o_ec1..o_ec8      Si side of each edge coupler, facing west
  rmzi_<u>    o_in (east, three-port splitter), o_up / o_dn (west, four-port splitter, in the cell frame), e_arm1, e_arm2, e_ring1, e_ring2
  deint       stage 1 to stage 2 (lower group) with its tap and the input line from coupler 7, tap line to coupler 8
  intl        stage 2 to stage 1 (upper group) with its tap and the output line to coupler 3, tap line to coupler 4
  loops       feeds stage 2 -> bus east ends, bus-tap outputs around the left side to the interleavers and to couplers
              1, 2, 5 and 6, with the two waveguide crossings
  bank<b>     o_in (east bus end), o_t1 (upper) / o_t2 (lower) west ports of the bus-tap splitter, modulator lead ports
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


def _sb(a, b) -> tuple[np.ndarray, float]:
    """One horizontal S-bend from a to b (either direction along x); a straight when there is no offset."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if abs(a[1] - b[1]) < 1e-6:
        return np.array([a, b]), math.inf
    return route.sbend_points(a, b, 0.0 if b[0] > a[0] else 180.0)


def _poly(pts, r_max: float | None = None) -> tuple[np.ndarray, float]:
    return route.centreline(np.asarray(pts, float), r_max=r_max)


def _place(c: gf.Component, name: str, *parts: tuple[np.ndarray, float]) -> gf.ComponentReference:
    """Route cell from centre-line pieces (points, minimum radius) that share end points."""
    C = route.join(*[p for p, _ in parts])
    return c.add_ref(route.route_cell(name, C, min(r for _, r in parts)), name=name)


def _term(c: gf.Component, name: str, port) -> None:
    r = c.add_ref(dv.termination(), name=name)
    r.rotate(float(port.orientation))
    r.move(tuple(_xy(port)))


# --------------------------------------------------------------------------------------------------------------------
def edge_block() -> gf.Component:
    e = raw()["edge"]
    c = gf.Component(name="edge")
    length = L(float(e["x_facet"]) - float(e["x_si"]))
    for k, y in enumerate(e["y"], start=1):
        r = c.add_ref(dv.edge_coupler(round(length, 3)), name=f"ec{k}")
        r.rotate(180)
        r.move(tuple(P(e["x_facet"], y)))
        c.add_port(f"o_ec{k}", port=r.ports["o1"])
    return c


# --------------------------------------------------------------------------------------------------------------------
def rmzi_block(u: str) -> gf.Component:
    """One (de)interleaver cell in its own frame (origin = four-port splitter, not mirrored)."""
    p, q = params("rmzi"), geo.rmzi_px()
    rc = float(params("waveguide")["cell_radius_um"])
    c = gf.Component(name=f"rmzi_{u}")
    s4 = c.add_ref(dv.split4(), name=f"{u}_split4")
    s3 = c.add_ref(dv.split3(), name=f"{u}_split3")
    s3.move((geo.rmzi_split3_x(), 0.0))
    t, b, r = p["top"], p["bottom"], p["ring"]
    ha = c.add_ref(dv.phase_shifter(), name=f"{u}_arm")  # leads up: mirrored cell
    ha.mirror_y()
    ha.move((q.x(t["heater_x"]), geo.rmzi_heater_y("arm")))
    hr = c.add_ref(dv.phase_shifter(), name=f"{u}_ring")
    hr.move((q.x(r["heater_x"]), geo.rmzi_heater_y("ring")))
    rcpl = c.add_ref(dv.ring_coupler(), name=f"{u}_cpl")
    xc = (q.x(b["coupler"][0]) + q.x(b["coupler"][1])) / 2
    rcpl.move((xc, q.y(b["coupler_y"])))
    # delay arm
    o3, e1 = _xy(s4.ports["o3"]), q.p(t["s1_end"])
    _place(c, f"{u}_top_a", _sb(o3, e1), _poly([e1, *[q.p(v) for v in t["a"]], _xy(ha.ports["o1"])], rc))
    sx, ex = q.p(t["s2"][0]), q.x(t["s2"][1][0])
    o2 = _xy(s3.ports["o2"])
    _place(
        c,
        f"{u}_top_b",
        _poly([_xy(ha.ports["o2"]), *[q.p(v) for v in t["b"]], sx], rc),
        _sb(sx, (ex, o2[1])),
        _poly([(ex, o2[1]), o2]),
    )
    # lower arm through the ring coupler
    o4, e1 = _xy(s4.ports["o4"]), q.p(b["s1_end"])
    ci, co = _xy(rcpl.ports["o2"]), _xy(rcpl.ports["o3"])
    a = np.array([q.x(b["c_in"]), e1[1]])
    _place(c, f"{u}_bot_a", _sb(o4, e1), _poly([e1, a]), _sb(a, ci))
    d, sx = np.array([q.x(b["c_out"]), q.p(b["s2"][0])[1]]), q.p(b["s2"][0])
    ex, o1 = q.x(b["s2"][1][0]), _xy(s3.ports["o1"])
    _place(c, f"{u}_bot_b", _sb(co, d), _poly([d, sx]), _sb(sx, (ex, o1[1])), _poly([(ex, o1[1]), o1]))
    # ring: coupler -> right hook -> phase shifter -> left hook -> coupler
    run = float(r["s"]) * q.s
    for nm, port, side, sg, hp in (("ring_a", "o4", "right", 1.0, "o2"), ("ring_b", "o1", "left", -1.0, "o1")):
        st = _xy(rcpl.ports[port])
        pts = [q.p(v) for v in r[side]]
        m = np.array([st[0] + sg * run, pts[0][1]])
        _place(c, f"{u}_{nm}", _sb(st, m), _poly([m, *pts, _xy(hr.ports[hp])], rc))
    c.add_port("o_in", port=s3.ports["o3"])
    for which, h in (("arm", ha), ("ring", hr)):
        for j in (1, 2):
            c.add_port(f"e_{which}{j}", port=h.ports[f"e{j}"])
    c.add_port("o_up", port=s4.ports["o2"])
    c.add_port("o_dn", port=s4.ports["o1"])
    return c


# --------------------------------------------------------------------------------------------------------------------
def _stage_lines(c: gf.Component, pre: str, s1: str, up: str, lo: str, tap_ec: int) -> None:
    """Lines between the stage-1 cell s1 and the two stage-2 cells, with the 10 % tap on the lower arm and its line to
    coupler tap_ec. West of the tap the arm goes to the lower cell; the tap line leaves west (deint) or east (intl)."""
    a = raw()["arms"]
    g = a["deint" if pre == "de" else "intl"]
    cy = float(raw()["rmzi"][s1]["y"])
    dy = float(a["split_dy"])
    yu, yl = Y(cy - dy), Y(cy + dy)
    xs = X(g["s_end_x"])
    # upper arm
    q = geo.rmzi_split(s1, "n")
    iu = geo.rmzi_in(up)
    cx = [X(v) for v in g["up_corners_x"]]
    r = _place(
        c, f"{pre}_arm_u", _sb(q, (xs, yu)), _poly([(xs, yu), (cx[0], yu), (cx[1], iu[1]), iu])
    )
    c.add_port("o_s1n", port=r.ports["o1"])
    c.add_port("o_u", port=r.ports["o2"])
    # lower arm with the tap
    tp = c.add_ref(dv.tap_coupler(), name=f"{pre}_tap")
    tp.move((X(g["tap_x"]), yl))
    q = geo.rmzi_split(s1, "s")
    r = _place(c, f"{pre}_arm_l1", _sb(q, (xs, yl)), _poly([(xs, yl), _xy(tp.ports["o3"])]))
    c.add_port("o_s1s", port=r.ports["o1"])
    il = geo.rmzi_in(lo)
    cx = [X(v) for v in g["lo_corners_x"]]
    r = _place(c, f"{pre}_arm_l2", _poly([_xy(tp.ports["o2"]), (cx[0], yl), (cx[1], il[1]), il]))
    c.add_port("o_l", port=r.ports["o2"])
    out, dead = ("o1", "o4") if pre == "de" else ("o4", "o1")
    _term(c, f"{pre}_tap_term", tp.ports[dead])
    t0, ec = _xy(tp.ports[out]), geo.ec_si(tap_ec)
    xt = X(g["tap_line_x"])
    r = _place(c, f"{pre}_tap_out", _poly([t0, (xt, t0[1]), (xt, ec[1]), ec]))
    c.add_port("o_tap", port=r.ports["o2"])


def deint_block() -> gf.Component:
    c = gf.Component(name="deint")
    _stage_lines(c, "de", "L1", "L2U", "L2L", 8)
    r = _place(c, "de_in", _sb(geo.ec_si(7), geo.rmzi_in("L1")))
    c.add_port("o_ec", port=r.ports["o1"])
    c.add_port("o_s1", port=r.ports["o2"])
    return c


def intl_block() -> gf.Component:
    c = gf.Component(name="intl")
    _stage_lines(c, "in", "U1", "U2U", "U2L", 4)
    r = _place(c, "in_out", _sb(geo.rmzi_in("U1"), geo.ec_si(3)))
    c.add_port("o_s1", port=r.ports["o1"])
    c.add_port("o_ec", port=r.ports["o2"])
    return c


# --------------------------------------------------------------------------------------------------------------------
FEED = {"A": ("L2U", "n"), "B": ("L2U", "s"), "C": ("L2L", "n"), "D": ("L2L", "s")}
MERGE = {"D": ("U2U", "n"), "C": ("U2U", "s"), "B": ("U2L", "n"), "A": ("U2L", "s")}


def loops_block() -> gf.Component:
    lp = raw()["loops"]
    c = gf.Component(name="loops")
    xs = X(lp["s_end_x"])
    for b, (u, w) in FEED.items():
        f = lp["feed"][b]
        a, e = geo.rmzi_split(u, w), geo.bus_end(b, geo.N_MOD, "e")
        y, xv = Y(f["y"]), X(f["x"])
        r = _place(c, f"lp_feed{b}", _sb(a, (xs, y)), _poly([(xs, y), (xv, y), (xv, e[1]), e]))
        c.add_port(f"o_feed{b}_in", port=r.ports["o1"])
        c.add_port(f"o_feed{b}", port=r.ports["o2"])
    x = {}
    for k, at in raw()["crossings"].items():
        x[k] = c.add_ref(dv.crossing(), name=f"cross_{k}")
        x[k].move(tuple(P(*at)))
    rx = {k: X(v) for k, v in lp["right_x"].items()}
    se = {b: X(v) for b, v in lp["tap_s_end_x"].items()}

    def head(b: str, which: str) -> tuple[list, tuple[np.ndarray, float]]:
        """S-bend from the bus-tap splitter and the corners up the left side to the top run."""
        h = lp[which][b]
        a = geo.tap_split_port(b, "sw" if which == "outer" else "nw")
        s = (se[b], Y(h["y0"]))
        return [s, (X(h["x"]), Y(h["y0"])), (X(h["x"]), Y(h["y1"]))], _sb(a, s)

    def add(nm: str, *parts) -> gf.ComponentReference:
        r = _place(c, nm, *parts)
        if not nm.endswith("2"):  # parts after a crossing start inside this block
            c.add_port(f"o_{nm[3:]}", port=r.ports["o1"])
        return r

    def tail(nm: str, pts, u: str, w: str) -> None:
        """Last part into a stage-2 interleaver: row, then one S-bend onto the splitter port."""
        z = geo.rmzi_split(u, w)
        m = (z[0] - 45.0, pts[-1][1])
        r = add(nm, _poly([*pts, m]), _sb(m, z))
        c.add_port(f"o_{nm[3:]}_out", port=r.ports["o2"])

    # bank D: outer -> coupler 1, inner -> crossing x1 -> upper input of U2U
    p, s = head("D", "outer")
    e = geo.ec_si(1)
    r = add("lp_Do", s, _poly([*p, (rx["Do"], p[-1][1]), (rx["Do"], e[1]), e]))
    c.add_port("o_ec1", port=r.ports["o2"])
    p, s = head("D", "inner")
    add("lp_Di", s, _poly([*p, (rx["Di"], p[-1][1]), _xy(x["x1"].ports["o2"])]))
    tail("lp_Di2", [_xy(x["x1"].ports["o4"]), (rx["Di"], Y(lp["rows_y"]["Di"]))], "U2U", "n")
    # bank C: outer -> crossing x1 -> coupler 2, inner -> lower input of U2U
    p, s = head("C", "outer")
    n = _xy(x["x1"].ports["o1"])
    add("lp_Co", s, _poly([*p, (rx["Co"], p[-1][1]), (rx["Co"], n[1]), n]))
    e, n = geo.ec_si(2), _xy(x["x1"].ports["o3"])
    r = add("lp_Co2", _poly([n, (X(lp["Co_x2"]), n[1]), (X(lp["Co_x2"]), e[1]), e]))
    c.add_port("o_ec2", port=r.ports["o2"])
    p, s = head("C", "inner")
    yr = Y(lp["rows_y"]["Ci"])
    z = geo.rmzi_split("U2U", "s")
    m = (z[0] - 45.0, yr)
    r = add("lp_Ci", s, _poly([*p, (rx["Ci"], p[-1][1]), (rx["Ci"], yr), m]), _sb(m, z))
    c.add_port("o_Ci_out", port=r.ports["o2"])
    # bank B: outer -> upper input of U2L, inner -> crossing x2 -> coupler 5
    p, s = head("B", "outer")
    yr = Y(lp["rows_y"]["Bo"])
    z = geo.rmzi_split("U2L", "n")
    m = (z[0] - 45.0, yr)
    r = add("lp_Bo", s, _poly([*p, (rx["Bo"], p[-1][1]), (rx["Bo"], yr), m]), _sb(m, z))
    c.add_port("o_Bo_out", port=r.ports["o2"])
    p, s = head("B", "inner")
    add("lp_Bi", s, _poly([*p, (rx["Bi"], p[-1][1]), _xy(x["x2"].ports["o2"])]))
    e, n = geo.ec_si(5), _xy(x["x2"].ports["o4"])
    r = add("lp_Bi2", _poly([n, (n[0], e[1]), e]))
    c.add_port("o_ec5", port=r.ports["o2"])
    # bank A: outer -> crossing x2 -> lower input of U2L, inner -> coupler 6
    p, s = head("A", "outer")
    n = _xy(x["x2"].ports["o1"])
    add("lp_Ao", s, _poly([*p, (rx["Ao"], p[-1][1]), (rx["Ao"], n[1]), n]))
    n = _xy(x["x2"].ports["o3"])
    tail("lp_Ao2", [n], "U2L", "s")
    p, s = head("A", "inner")
    e = geo.ec_si(6)
    r = add("lp_Ai", s, _poly([*p, (rx["Ai"], p[-1][1]), (rx["Ai"], e[1]), e]))
    c.add_port("o_ec6", port=r.ports["o2"])
    return c


# --------------------------------------------------------------------------------------------------------------------
def bank_block(b: str) -> gf.Component:
    c = gf.Component(name=f"bank{b}")
    rot = geo.rotated(b)
    west, east = ("o2", "o1") if rot else ("o1", "o2")
    mods = {}
    for k in range(1, geo.N_MOD + 1):
        o = geo.mod_centre(b, k)
        m = c.add_ref(dv.modulator(geo.has_leads(b, k)), name=f"mod{b}{k}")
        if rot:
            m.rotate(180)
        m.move(tuple(o))
        mods[k] = m
        for side, _pe, tag in (("left", "e3", "rf1"), ("right", "e4", "rf2")):
            rp = c.add_ref(dv.rf_pad(side), name=f"rf{b}{k}_{tag[2]}")
            if rot:
                rp.rotate(180)
            rp.move(tuple(o))
            f = params("rf_pad")
            sx = -1.0 if side == "left" else 1.0
            checks.net_label(c, f"mod{b}{k}_{tag}", tuple(geo.mod_to_die(b, k, (sx * f["dx_um"], f["dy_um"]))))
            f0 = params("modulator")[f"{tag}_px"][0]  # first box of the RF finger
            t = (dv.mod_px().x((f0[0] + f0[2]) / 2), dv._tip(f"tip_{side}_px")[1] - 0.6)
            checks.net_label(c, f"mod{b}{k}_{tag}", tuple(geo.mod_to_die(b, k, t)))
        if geo.has_leads(b, k):
            for j in (1, 2):
                c.add_port(f"e_{k}_{j}", port=m.ports[f"e{j}"])
        else:  # the two heater nets end on the lead stubs: named here, so that their vias are checked
            for j in (1, 2):
                b0 = params("modulator")[f"lead{j}_px"][2]
                q = dv.mod_px().p(((b0[0] + b0[2]) / 2, (b0[1] + b0[3]) / 2))
                checks.net_label(c, f"mod{b}{k}_ht{j}", tuple(geo.mod_to_die(b, k, q)))
        if k > 1:
            _place(c, f"bus{b}{k - 1}", _poly([_xy(mods[k - 1].ports[east]), _xy(m.ports[west])]))
    c.add_port("o_in", port=mods[geo.N_MOD].ports[east])
    s4 = c.add_ref(dv.split4(), name=f"tap{b}")
    s4.move(tuple(P(*raw()["loops"]["tap_split"][b])))
    a, z = _xy(s4.ports["o3"]), _xy(mods[1].ports[west])
    m = (z[0] - L(raw()["loops"]["bus_s_px"]), z[1])
    _place(c, f"bus{b}0", _sb(a, m), _poly([m, z]))
    _term(c, f"tap{b}_term", s4.ports["o4"])
    c.add_port("o_t1", port=s4.ports["o2"])
    c.add_port("o_t2", port=s4.ports["o1"])
    return c


__all__ = ["edge_block", "rmzi_block", "deint_block", "intl_block", "loops_block", "bank_block"]
