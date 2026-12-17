"""Optical blocks: `io` (grating and edge couplers with their loops), `tc` (tunable coupler, one cell placed three
times), `mrm` (ring modulator with RF pads, photodetector and loop reflector, one cell placed four times), `arms` (the
guides of the four arms), `comb` (phase shifters, combiners and their guides), `ret` (the four wide guides back to the
right edge).

ROUTES lists every guide between two parts on the die: id, block, from, to, corner points. The blocks draw them and
netlist_gen.py writes their connections. Block ports: see `_place`.
"""

from __future__ import annotations

from dataclasses import dataclass

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells import route
from ..cells.common import params
from ..cells.euler import P_EULER
from . import geo
from .plan import X, Y, raw


@dataclass
class Route:
    id: str
    block: str  # GDS block that draws it
    a: str  # netlist references of both ends
    b: str
    pts: list  # corner points, um
    r_max: list[float]  # largest radius per corner
    name: str
    ps: list[float]  # Euler fraction per corner, 0 = circular arc


def _ends(a: str, b: str) -> tuple[list, list]:
    """First and last corner points: the port alone, or the outer guide of a tunable coupler up to the arm height."""
    return tuple(geo.tc_lead(r) if r.startswith("tc") else [geo.port(r)] for r in (a, b))


def _clean(pts: list) -> list:
    return [v for i, v in enumerate(pts) if i == 0 or np.hypot(*(v - pts[i - 1])) > 1e-6]


def _line(a: str, b: str, mid: list) -> list:
    """Corner points from port a to port b through px steps: ("x", px) runs to a line, ("y", px) to a row; the last
    piece reaches b along x."""
    p, q = _ends(a, b)
    pts, cur = list(p), p[-1]
    for ax, v in mid:
        cur = np.array([X(v), cur[1]]) if ax == "x" else np.array([cur[0], Y(v)])
        pts.append(cur)
    return _clean([*pts, np.array([cur[0], q[-1][1]]), *q[::-1]])


def _steps(a: str, b: str, arm: int) -> list:
    """Corner points of an arm guide from right to left; each field change is a pair of arcs without a straight."""
    p, q = _ends(a, b)
    s = raw()["arms"]["step_x"]
    R = float(params("waveguide")["arm_radius_um"])
    pts = list(p)
    for i in (2, 1, 0):
        x = X(s[i])
        if q[0][0] < x < p[0][0]:
            y0, y1 = geo.level(i + 1, arm), geo.level(i, arm)
            d = (y0 - y1) / np.tan(np.arccos(1 - (y0 - y1) / (2 * R))) / 2
            pts += [np.round([x + d, y0], 3), np.round([x - d, y1], 3)]
    return _clean([*pts, *q[::-1]])


def _corners(a: str, b: str, pts: list, rad: float) -> tuple[list[float], list[float]]:
    """Largest radius and Euler fraction per corner: the two corners next to a tunable coupler are its round bends."""
    tc, n = float(params("waveguide")["tc_radius_um"]), len(pts) - 2
    near = [(a.startswith("tc") and k < 2) or (b.startswith("tc") and k >= n - 2) for k in range(n)]
    arm = rad == float(params("waveguide")["arm_radius_um"])  # the arm steps are arcs as well
    return [tc if q else rad for q in near], [0.0 if q or arm else P_EULER for q in near]


def routes() -> list[Route]:
    w = params("waveguide")
    io, lp, ar = float(w["io_radius_um"]), float(w["loop_radius_um"]), float(w["arm_radius_um"])
    r, g, e, c, t = raw()["routes"], raw()["gratings"], raw()["edge_couplers"], raw()["combiners"], raw()["returns"]
    out = []

    def add(id_, block, a, b, pts, rad, name):
        r, ps = _corners(a, b, pts, rad)
        if id_ in ("ra2", "ra3", "ra4"):  # the lower left corners are wide arcs
            r[-1], ps[-1] = float(w["return_radius_um"]), 0.0
        out.append(Route(id_, block, a, b, pts, r, name, ps))

    def line(id_, block, a, b, mid, rad, name):
        add(id_, block, a, b, _line(a, b, mid), rad, name)

    # right edge
    k = r["ec1"]
    line("in1", "io", "ec1.o1", "tc3_ce.o3", [("x", k["x1"]), ("y", k["y"]), ("x", k["x2"])], io, "edge coupler 1 to the first tunable coupler")
    k = r["gc3"]
    line("in2", "io", "gc3.o1", "tc3_ce.o4", [("x", k["x1"]), ("y", k["y1"]), ("x", k["x2"]), ("y", k["y2"]), ("x", k["x3"])], io, "grating coupler 3 to the first tunable coupler")
    line("tap2", "io", "gc2.o1", "tc2_ce.o4", [("x", r["gc2_x"])], io, "grating coupler 2 to tunable coupler 2")
    line("tap1", "io", "gc1.o1", "tc1_ce.o3", [("x", r["gc1_x"])], io, "grating coupler 1 to tunable coupler 1")
    line("loop46", "io", "gc4.o1", "gc6.o1", [("x", g["col1_loop_x"])], io, "loop between grating couplers 4 and 6")
    line("loop910", "io", "gc9.o1", "gc10.o1", [("x", g["col2_loop_x"][0])], io, "loop between grating couplers 9 and 10")
    line("loop1112", "io", "gc11.o1", "gc12.o1", [("x", g["col2_loop_x"][1])], io, "loop between grating couplers 11 and 12")
    line("loopec", "io", "ec3.o1", "ec5.o1", [("x", e["loop_x"])], io, "loop between edge couplers 3 and 5")
    # input tree and arms
    add("split1", "arms", "tc3_cw.o2", "tc1_ce.o4", _line("tc3_cw.o2", "tc1_ce.o4", []), io, "first tunable coupler to tunable coupler 1")
    add("split2", "arms", "tc3_cw.o1", "tc2_ce.o3", _line("tc3_cw.o1", "tc2_ce.o3", []), io, "first tunable coupler to tunable coupler 2")
    for n, src in ((1, "tc1_cw.o2"), (2, "tc1_cw.o1"), (3, "tc2_cw.o2"), (4, "tc2_cw.o1")):
        m = f"mrm{n}_mod"
        add(f"arm{n}_e", "arms", src, f"{m}.o2", _steps(src, f"{m}.o2", n), ar, f"arm {n}, tunable coupler to ring {n}")
        add(f"arm{n}_w", "arms", f"{m}.o1", f"ps{n}.o2", _steps(f"{m}.o1", f"ps{n}.o2", n), ar, f"arm {n}, ring {n} to its phase shifter")
    # combiners
    rx, lx = c["right_x"], c["left_x"]
    for n, u, p in ((1, "u", "o3"), (2, "u", "o4"), (3, "l", "o3"), (4, "l", "o4")):
        line(f"cb{n}", "comb", f"ps{n}.o1", f"comb_{u}.{p}", [("x", rx[u])], lp, f"phase shifter {n} to the {'upper' if u == 'u' else 'lower'} combiner")
    line("cb5", "comb", "comb_u.o1", "comb_f.o3", [("x", rx["f"])], lp, "upper combiner to the final combiner")
    line("cb6", "comb", "comb_l.o2", "ps5.o2", [], lp, "lower combiner to the fifth phase shifter")
    line("cb7", "comb", "ps5.o1", "comb_f.o4", [("x", rx["f"])], lp, "fifth phase shifter to the final combiner")
    # returns
    line("ra1", "comb", "comb_l.o1", "ret1.o1", [("x", lx["l"])], lp, "lower combiner, second output, to return guide 1")
    line("ra2", "comb", "comb_f.o1", "ret2.o1", [("x", lx["f_lower"])], lp, "final combiner, lower output, to return guide 2")
    line("ra3", "comb", "comb_f.o2", "ret3.o1", [("x", lx["f_upper"])], lp, "final combiner, upper output, to return guide 3")
    line("ra4", "comb", "comb_u.o2", "ret4.o1", [("x", lx["u"]), ("y", c["up_y"]), ("x", c["up_x"])], lp, "upper combiner, second output, to return guide 4")
    tx, k2, k3 = t["turn_x"], r["ret2"], r["ret3"]
    line("rb1", "ret", "ret1.o2", "gc7.o1", [("x", tx[0])], io, "return guide 1 to grating coupler 7")
    line("rb2", "ret", "ret2.o2", "gc5.o1", [("x", tx[1]), ("y", k2["y1"]), ("x", k2["x"]), ("y", k2["y2"]), ("x", k2["x2"])], io, "return guide 2 to grating coupler 5")
    line("rb3", "ret", "ret3.o2", "ec7.o1", [("x", tx[2]), ("y", k3["y"]), ("x", k3["x"])], io, "return guide 3 to edge coupler 7")
    line("rb4", "ret", "ret4.o2", "gc8.o1", [("x", tx[3])], io, "return guide 4 to grating coupler 8")
    return out


def draw_route(name: str, pts: list, r_max: float | list[float], ps: list[float] | None = None) -> gf.Component:
    C, r = route.centreline(np.array(pts), r_max, ps=ps)
    return route.route_cell(name, C, r)


def block_of(ref: str) -> str:
    """Block cell that holds a device."""
    d = ref.split(".")[0]
    return "io" if d[:2] in ("gc", "ec") else "comb" if d.startswith(("comb_", "ps")) else "ret" if d.startswith("ret") else d[:4].rstrip("_")


def _place(c: gf.Component, block: str, dev: dict) -> None:
    """Draw the routes of a block; export the route ends that leave it (o_<route>_a / _b) and the device ports that a
    route of another block reaches (o_<device>_<port>)."""
    for r in routes():
        ends = {"a": r.a, "b": r.b}
        if r.block == block:
            i = c.add_ref(draw_route(r.id, r.pts, r.r_max, r.ps), name=r.id)
            for e, o in (("a", "o1"), ("b", "o2")):
                if block_of(ends[e]) != block:
                    c.add_port(f"o_{r.id}_{e}", port=i.ports[o])
        else:
            for x in ends.values():
                if block_of(x) == block:
                    d, p = x.split(".")
                    c.add_port(f"o_{d}_{p}", port=dev[d].ports[p])


def io_block() -> gf.Component:
    """Ports: route ends and the couplers that the return guides reach."""
    c, dev = gf.Component(name="io"), {}
    for k in range(1, 13):
        dev[f"gc{k}"] = c.add_ref(dv.grating_coupler(), name=f"gc{k}")
        dev[f"gc{k}"].move(tuple(geo.gc_neck(k)))
    e = raw()["edge_couplers"]
    lead = round(geo.ec_x() - X(e["idle_x"]), 3)
    for k in range(1, 9):
        cell = dv.edge_coupler_idle(lead_um=lead) if k in IDLE else dv.edge_coupler()
        dev[f"ec{k}"] = c.add_ref(cell, name=f"ec{k}")
        dev[f"ec{k}"].move(tuple(geo.ec_port(k)))
    _place(c, "io", dev)
    return c


IDLE = (2, 4, 6, 8)


def arms_block() -> gf.Component:
    c = gf.Component(name="arms")
    _place(c, "arms", {})
    return c


def comb_block() -> gf.Component:
    """Ports: route ends, e_ps<k>_e1 / _e2."""
    c, dev = gf.Component(name="comb"), {}
    for u in ("u", "l", "f"):
        dev[f"comb_{u}"] = c.add_ref(dv.coupler4(), name=f"comb_{u}")
        dev[f"comb_{u}"].move(tuple(geo.split_centre(u)))
    for k in range(1, 6):
        i = dev[f"ps{k}"] = c.add_ref(dv.phase_shifter(), name=f"ps{k}")
        i.move(tuple(geo.ps_centre(k)))
        for e in ("e1", "e2"):
            c.add_port(f"e_ps{k}_{e}", port=i.ports[e])
    _place(c, "comb", dev)
    for id_, (pts, r, ps) in neighbour_lines().items():
        c.add_ref(draw_route(f"nb_{id_}", pts, r, ps), name=f"nb_{id_}")
    return c


def neighbour_lines() -> dict[str, tuple[list, list[float], list[float]]]:
    """Corner points, largest radius and Euler fraction per corner of the two guides of the neighbouring circuit."""
    n, w = raw()["neighbour"], params("waveguide")
    lp, big = float(w["loop_radius_um"]), float(w["return_radius_um"])
    return {
        i: ([np.array(v) for v in ([0.0, Y(q["y0"])], [X(q["x"]), Y(q["y0"])], [X(q["x"]), Y(q["y1"])], [0.0, Y(q["y1"])])], r, ps)
        for i, q, r, ps in (("outer", n["outer"], [lp, big], [P_EULER, 0.0]), ("inner", n["inner"], [lp, lp], [P_EULER, P_EULER]))
    }


def ret_block() -> gf.Component:
    c, dev = gf.Component(name="ret"), {}
    for k in range(1, 5):
        a, b = geo.ret_port(k, "w"), geo.ret_port(k, "e")
        dev[f"ret{k}"] = c.add_ref(dv.wide_guide(length_um=round(float(b[0] - a[0]), 3)), name=f"ret{k}")
        dev[f"ret{k}"].move(tuple(a))
    _place(c, "ret", dev)
    return c


def tc_block() -> gf.Component:
    """Tunable coupler. Ports o_cw1, o_cw2 (west coupler), o_ce3, o_ce4 (east coupler), e1, e2; origin = heater
    centre."""
    c = gf.Component(name="tunable_coupler")
    p = geo.tc_parts()
    for n, ks in (("cw", (1, 2)), ("ce", (3, 4))):
        i = c.add_ref(dv.coupler4(), name=n)
        i.move(tuple(p[n]))
        for k in ks:
            c.add_port(f"o_{n}{k}", port=i.ports[f"o{k}"])
    h = c.add_ref(dv.phase_shifter(), name="ht")
    c.add_ref(dv.side_trench(which="west"), name="trw")
    c.add_ref(dv.side_trench(which="east"), name="tre")
    rad = float(params("waveguide")["tc_radius_um"])
    for id_, (_, _, pts) in geo.tc_routes().items():
        c.add_ref(draw_route(f"tc_{id_}", pts, rad, [0.0] * (len(pts) - 2)), name=id_)
    for e in ("e1", "e2"):
        c.add_port(e, port=h.ports[e])
    return c


def mrm_block() -> gf.Component:
    """Ring modulator unit. Ports o_w, o_e (arm guide), e1, e2 (ring heater), e3, e4 (photodetector); origin = ring
    centre."""
    c = gf.Component(name="mrm_unit")
    p = geo.mrm_parts()
    top = dv.mod_top()
    kw = {"length_um": geo.pad_length(), "taper_um": round(geo.pad_dy() - top, 3)}
    cells = {
        "mod": dv.ring_modulator(), "term": dv.spiral_end(), "pd": dv.photodetector(), "refl": dv.loop_reflector(),
        "rf_g1": dv.rf_pad(role="ground_w", **kw), "rf_s": dv.rf_pad(role="signal", **kw), "rf_g2": dv.rf_pad(role="ground_e", **kw),
    }
    ref = {n: c.add_ref(k, name=n) for n, k in cells.items()}
    for n, i in ref.items():
        i.move(tuple(p[n]))
    for id_, (_, _, pts) in geo.mrm_routes().items():
        c.add_ref(draw_route(f"mrm_{id_}", pts, float(params("unit")["drop_radius_um"])), name=id_)
    c.add_port("o_w", port=ref["mod"].ports["o1"])
    c.add_port("o_e", port=ref["mod"].ports["o2"])
    for n, (i, e) in {"e1": ("mod", "e1"), "e2": ("mod", "e2"), "e3": ("pd", "e1"), "e4": ("pd", "e2")}.items():
        c.add_port(n, port=ref[i].ports[e])
    for net, n, e in (("rf_g", "rf_g1", "e3"), ("rf_s", "rf_s", "e4"), ("rf_g", "rf_g2", "e5")):
        checks.net_label(c, net, (float(p[n][0]), float(p[n][1]) + 60.0))
        x0, x1 = dv.rf_contacts()[e]
        checks.net_label(c, net, ((x0 + x1) / 2, top - 2.0))
    return c
