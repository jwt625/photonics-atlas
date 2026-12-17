"""Device and module cells of the InGaAsP / silicon programmable mesh (dimensions: config/cells.yaml).

dc(rise)        directional coupler of two guides, coupled in the middle; ports on rows +-rise: o1 / o2 west lower / upper,
                o3 / o4 east upper / lower; one guide joins o1 and o4 below the gap, the other o2 and o3 above it
ps(narrow)      phase shifter, guide on y = 0, gate side up: rib, contact strips, slab, membrane, contact openings and the
                gate electrode; o1 west, o2 east, e1 = west end of the gate, e2 = its outer edge, e3 = edge of the common
                electrode across the slot (drawn by com)
com(y0, y1)     common electrode with the tab to the common line; e1 = the electrode, e2 = the end of the tab
stub            unused coupler port: guide from o1 (east) to a tapered blind end in the west
filter_dc       one coupler of the TE-pass filter: the through guide (o1 west, o2 east) dips to a second guide whose two ends
                turn away at 45 deg and end blind
edge_coupler    guide end at the fibre array: narrow tip, taper; o1 at the picture edge, o2 east
pad             bond pad with its contact area; e1 = middle of its lower side
mzi_in          input interferometer: dc_in, ps_u, ps_l, com, dc_out, two stubs and four arm guides
mzi_pair        two phase shifters with their common electrode and the coupler after them
mzi_side        one phase shifter (outer guide of the mesh), its common electrode, the coupler after it and a stub
"""

from __future__ import annotations

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import checks

from .common import add_region, layer, params, region
from .wg import Pen, arc_length, route, snap, var_width_polygon


def box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def g(v: float) -> float:
    return round(float(v), 3)


def eport(c: gf.Component, name: str, x: float, y: float, w: float, ori: float) -> None:
    c.add_port(
        name,
        center=(g(x), g(y)),
        width=round(w * 500) * 2 / 1000,
        orientation=ori,
        layer=layer("M1"),
        port_type="electrical",
    )


def oport(c: gf.Component, name: str, x: float, y: float, ori: float, w: float | None = None) -> None:
    w = float(params("xsection")["width"]) if w is None else w
    c.add_port(name, center=(g(x), g(y)), width=w, orientation=ori, layer=layer("WG"))


def dc_half() -> float:
    """Half length of a coupler, port to port."""
    k, r = params("coupler"), float(params("bends")["radius"])
    return g(float(k["half_straight"]) + 2 * r)


def ps_half() -> float:
    """Half length of a phase shifter, port to port (end of the slab tapers)."""
    p = params("ps")
    return g(float(p["length"]) / 2 + float(p["si_over"]) + float(p["slab_taper"]))


def flt_half() -> float:
    f, r = params("filter"), float(params("bends")["radius"])
    return g(float(f["half_straight"]) + 2 * r * np.sin(np.pi / 4))


def flt_drop() -> float:
    """Depth of the dip of the through guide."""
    return 2 * float(params("bends")["radius"]) * (1 - np.cos(np.pi / 4))


def _rib(c: gf.Component, pts: np.ndarray, widths: np.ndarray) -> None:
    add_region(c, region([var_width_polygon(pts, widths)]), "WG")


def _taper(pts: np.ndarray, tips: tuple[float, float], length: float) -> tuple[np.ndarray, np.ndarray]:
    """Centre line with extra points where the width changes, and the width at each point: `tips` = width at the first and
    last point, full width beyond `length` from them."""
    w = float(params("xsection")["width"])
    s = arc_length(pts)
    extra = [v for v, t in ((length, tips[0]), (s[-1] - length, tips[1])) if t != w]
    q = np.unique(np.r_[s, extra])
    q = q[np.r_[True, np.diff(q) > 1e-6]]
    P = np.column_stack([np.interp(q, s, pts[:, k]) for k in (0, 1)])
    W = np.minimum(
        np.interp(q, [0.0, length], [tips[0], w]), np.interp(q, [s[-1] - length, s[-1]], [w, tips[1]])
    )
    return P, W


@gf.cell(check_ports=False)
def dc(rise: float) -> gf.Component:
    k, w, r = params("coupler"), float(params("xsection")["width"]), float(params("bends")["radius"])
    y0, h = (float(k["gap"]) + w) / 2, float(k["half_straight"])
    half, up = dc_half(), g(rise - y0 - 2 * r)
    if up < 0:
        raise ValueError(f"coupler of rise {rise}: the two bends do not fit")
    pen = Pen(-half, rise, 0.0).euler(-90, r, 0.0).straight(up).euler(90, r, 0.0).straight(2 * h)
    pen.euler(90, r, 0.0).straight(up).euler(-90, r, 0.0)
    pts = snap(pen.array(), (half, g(rise)))
    c = gf.Component()
    arm = route(f"wg_dc_arm_{round(rise * 1000)}", pts, 0.0, 0.0, r, width=w)
    u = c.add_ref(arm, name="upper")
    lo = c.add_ref(arm, name="lower")
    lo.dmirror_y(0.0)
    for n, ref, q in (("o1", lo, "o1"), ("o2", u, "o1"), ("o3", u, "o2"), ("o4", lo, "o2")):
        c.add_port(n, port=ref.ports[q])
    return c


@gf.cell(check_ports=False)
def ps(narrow: bool = False) -> gf.Component:
    p, w = params("ps"), float(params("xsection")["width"])
    v = {k: float(x) for k, x in p.items()}
    L, xs, xe = v["length"] / 2, g(v["length"] / 2 + v["si_over"]), ps_half()
    h, hi, xi = v["si_half"], g(v["si_half"] - v["rim"]), g(xs - v["rim"])
    c = gf.Component()
    add_region(
        c,
        region([box(-xe, -w / 2, xe, w / 2), box(-xi, v["strip_in"], xi, hi), box(-xi, -hi, xi, -v["strip_in"])]),
        "WG",
    )
    t = v["slab_taper_half"]
    slab = [box(-xs, -h, xs, h)]
    slab += [[(s * xe, -w / 2), (s * xe, w / 2), (s * xs, t), (s * xs, -t)] for s in (-1, 1)]
    add_region(c, region(slab), "SLAB90")
    x0, x1 = g(L + v["mem_over"]), g(L + v["mem_open"])
    ls = g(L + v["mem_step"])  # the wide part under the gate begins a little before the electrode
    mem = [box(-L, -v["mem_common"], L, v["mem_gate_in"]), box(-ls, 0.0, ls, v["mem_gate_in"])]
    for s in (-1, 1):
        mem.append([(s * x0, -v["mem_tip"] / 2), (s * x0, v["mem_tip"] / 2), (s * x1, v["mem_mid"] / 2)]
                   + [(s * L, v["mem_gate"]), (s * L, -v["mem_common"]), (s * x1, -v["mem_mid"] / 2)])
    add_region(c, region(mem), "INGAASP")
    lc, gi, go = g(L - v["contact_end"]), v["slot_gate"], v["gate_out_in" if narrow else "gate_out"]
    add_region(
        c, region([box(-lc, gi, lc, v["contact_gate"]), box(-lc, -v["contact_common"], lc, -v["slot_common"])]), "CONTACT"
    )
    add_region(c, region([box(-L, gi, L, go)]), "M1")
    oport(c, "o1", -xe, 0.0, 180)
    oport(c, "o2", xe, 0.0, 0)
    ew = float(params("lead")["width_in" if narrow else "width"])
    eport(c, "e1", -L, (gi + go) / 2, ew, 180)
    eport(c, "e2", 0.0, go, float(params("lead")["width"]), 90)
    eport(c, "e3", 0.0, -v["slot_common"], 4.0, 270)
    return c


@gf.cell(check_ports=False)
def com(y0: float, y1: float, tab_end: float) -> gf.Component:
    """Common electrode between y0 and y1, its tab at half height runs east to tab_end (the common line)."""
    L, w = float(params("ps")["length"]) / 2, float(params("lead")["width"]) / 2
    m = g((y0 + y1) / 2)
    c = gf.Component()
    add_region(c, region([box(-L, y0, L, y1), box(L - 1.0, m - w, tab_end, m + w)]), "M1")
    eport(c, "e1", 0.0, m, 4.0, 90)
    eport(c, "e2", tab_end, m, 2 * w, 0)
    return c


@gf.cell(check_ports=False)
def stub() -> gf.Component:
    q, x = params("stub"), params("xsection")
    L = float(q["length"])
    P, W = _taper(np.array([[-L, 0.0], [0.0, 0.0]]), (float(x["tip"]), float(x["width"])), float(q["taper"]))
    c = gf.Component()
    _rib(c, P, W)
    oport(c, "o1", 0.0, 0.0, 0)
    return c


@gf.cell(check_ports=False)
def filter_dc() -> gf.Component:
    f, x, r = params("filter"), params("xsection"), float(params("bends")["radius"])
    w, h = float(x["width"]), float(f["half_straight"])
    half, pitch = flt_half(), float(params("coupler")["gap"]) + w
    c = gf.Component()
    mid = 2 * half - 4 * r * np.sin(np.pi / 4)  # straight in the coupler, so that the ends lie on the 1 nm grid
    pen = Pen(-half, 0.0, 0.0).euler(-45, r, 0.0).euler(45, r, 0.0).straight(mid).euler(45, r, 0.0).euler(-45, r, 0.0)
    c.add_ref(route("wg_flt_through", snap(pen.array(), (half, 0.0)), 0.0, 0.0, r, width=w), name="through")
    # second guide: half of it from the middle of the coupler, mirrored
    run = (float(f["stub_end"]) - h - r * np.sin(np.pi / 4)) / np.cos(np.pi / 4)
    q = Pen(0.0, -flt_drop() - pitch, 0.0).straight(h).euler(-45, r, 0.0).straight(run).array()
    pts = np.vstack([(q * [-1, 1])[::-1], q[1:]])
    tip = float(x["tip"])
    P, W = _taper(pts, (tip, tip), float(f["stub_taper"]))
    s = gf.Component(name="wg_flt_stub")  # own cell: the check of the bends reads the cells wg_*
    _rib(s, P, W)
    oport(s, "o1", g(P[0][0]), g(P[0][1]), 225, tip)
    oport(s, "o2", g(P[-1][0]), g(P[-1][1]), 315, tip)
    s.info["min_bend_radius"] = r
    c.add_ref(s, name="stub")
    c.info["min_bend_radius"] = r
    oport(c, "o1", -half, 0.0, 180)
    oport(c, "o2", half, 0.0, 0)
    return c


@gf.cell(check_ports=False)
def edge_coupler() -> gf.Component:
    e, x = params("edge"), params("xsection")
    L, t, w, tip = float(e["length"]), float(e["tip_length"]), float(x["width"]), float(x["tip"])
    c = gf.Component()
    _rib(c, np.array([[0.0, 0.0], [t, 0.0], [L, 0.0]]), np.array([tip, tip, w]))
    oport(c, "o1", 0.0, 0.0, 180, tip)
    oport(c, "o2", L, 0.0, 0)
    return c


@gf.cell(check_ports=False)
def pad() -> gf.Component:
    p = params("pad")
    w, h = float(p["w"]) / 2, float(p["h"]) / 2
    c = gf.Component()
    i = float(p["inset"])
    add_region(c, region([box(-w, -h, w, h)]), "M1")
    add_region(c, region([box(-w + i, -h + i, w - i, h - i)]), "PADOPEN")
    eport(c, "e1", 0.0, -h, float(params("lead")["width"]), 270)
    return c


def straight(length: float) -> gf.Component:
    w = float(params("xsection")["width"])
    return route(f"wg_s{round(length * 1000)}", np.array([[0.0, 0.0], [g(length), 0.0]]), 0.0, 0.0, width=w)


def _wire(c: gf.Component, name: str, x0: float, x1: float, y: float) -> None:
    c.add_ref(straight(g(x1 - x0)), name=name).dmove((g(x0), g(y)))


def gate_mid(narrow: bool) -> float:
    """Distance of the middle of the gate electrode from the guide."""
    p = params("ps")
    return (float(p["slot_gate"]) + float(p["gate_out_in" if narrow else "gate_out"])) / 2


def _label(c: gf.Component, text: str, y: float) -> None:
    checks.net_label(c, text, (100.0, g(y)))


@gf.cell(check_ports=False)
def mzi_in(arm: float, x_in: float, x_out: float, tab_end: float) -> gf.Component:
    """Input interferometer about the middle of its electrodes; arms at +-arm, couplers at x_in and x_out."""
    c = gf.Component()
    d, p = dc_half(), ps_half()
    a = c.add_ref(dc(arm), name="dc_in")
    a.dmove((x_in, 0.0))
    b = c.add_ref(dc(arm), name="dc_out")
    b.dmove((x_out, 0.0))
    c.add_ref(ps(True), name="ps_u").dmove((0.0, arm))
    lo = c.add_ref(ps(True), name="ps_l")
    lo.dmirror_y(0.0)
    lo.dmove((0.0, -arm))
    e = g(arm - float(params("ps")["slot_common"]))
    cm = c.add_ref(com(-e, e, tab_end), name="com")
    for s, n in ((1, "u"), (-1, "l")):
        _wire(c, f"w_{n}1", x_in + d, -p, s * arm)
        _wire(c, f"w_{n}2", p, x_out - d, s * arm)
    c.add_ref(stub(), name="stub_in").dmove((g(x_in - d), -arm))
    t = c.add_ref(stub(), name="stub_out")
    t.dmirror_x(0.0)
    t.dmove((g(x_out + d), arm))
    c.add_port("o_in", port=a.ports["o2"])
    c.add_port("o_out", port=b.ports["o4"])
    c.add_port("e_com", port=cm.ports["e2"])
    _label(c, "gate_u", arm + gate_mid(True))
    _label(c, "gate_l", -arm - gate_mid(True))
    return c


@gf.cell(check_ports=False)
def mzi_pair(arm: float, x_dc: float, tab_end: float) -> gf.Component:
    """Two arms at +-arm about the middle of their electrodes and the coupler behind them at x_dc."""
    c = gf.Component()
    d, p = dc_half(), ps_half()
    b = c.add_ref(dc(arm), name="dc")
    b.dmove((x_dc, 0.0))
    u = c.add_ref(ps(), name="ps_u")
    u.dmove((0.0, arm))
    lo = c.add_ref(ps(), name="ps_l")
    lo.dmirror_y(0.0)
    lo.dmove((0.0, -arm))
    e = g(arm - float(params("ps")["slot_common"]))
    cm = c.add_ref(com(-e, e, tab_end), name="com")
    _wire(c, "w_u", p, x_dc - d, arm)
    _wire(c, "w_l", p, x_dc - d, -arm)
    for n, ref, q in (("o_u", u, "o1"), ("o_l", lo, "o1"), ("o_outu", b, "o3"), ("o_outl", b, "o4")):
        c.add_port(n, port=ref.ports[q])
    c.add_port("e_com", port=cm.ports["e2"])
    _label(c, "gate_u", arm + gate_mid(False))
    _label(c, "gate_l", -arm - gate_mid(False))
    return c


@gf.cell(check_ports=False)
def mzi_side(arm: float, x_dc: float, tab_end: float) -> gf.Component:
    """The outer guide of the mesh (y = 0, the mesh below it): phase shifter, and the coupler at x_dc that joins it with a
    blind guide 2 * arm above."""
    c = gf.Component()
    d, p = dc_half(), ps_half()
    b = c.add_ref(dc(arm), name="dc")
    b.dmove((x_dc, arm))
    u = c.add_ref(ps(), name="ps")
    s = float(params("ps")["slot_common"])
    cm = c.add_ref(com(-g(s + float(params("com")["side"])), -s, tab_end), name="com")
    _wire(c, "w", p, x_dc - d, 0.0)
    c.add_ref(stub(), name="stub").dmove((g(x_dc - d), 2 * arm))
    for n, ref, q in (("o_in", u, "o1"), ("o_outu", b, "o3"), ("o_outl", b, "o4")):
        c.add_port(n, port=ref.ports[q])
    c.add_port("e_com", port=cm.ports["e2"])
    _label(c, "gate", gate_mid(False))
    return c


def lead_m1(name: str, pts: list[tuple[float, float]], end_width: float | None = None) -> gf.Component:
    """One lead at absolute positions along pts (right-angle polyline, square corners); e1 at its first, e2 at its last
    point. end_width: another width of the last run."""
    from .common import path_polygon

    w = float(params("lead")["width"])
    c = gf.Component(name=name)
    if end_width is None:
        add_region(c, region([path_polygon(pts, w)]), "M1")
    else:
        (xa, ya), (xb, yb) = pts[-2:]  # the last run is horizontal and starts at the outer edge of the vertical one
        h = end_width / 2
        s = 1 if ya > pts[-3][1] else -1
        body = path_polygon([*pts[:-2], (xa, ya + s * h)], w)
        add_region(c, region([body, box(xa, yb - h, xb, yb + h)]), "M1")
    for n, a, b, wp in (("e1", pts[0], pts[1], w), ("e2", pts[-1], pts[-2], end_width or w)):
        ori = round(np.degrees(np.arctan2(a[1] - b[1], a[0] - b[0]))) % 360
        eport(c, n, a[0], a[1], wp, ori)
    return c


def die_text(string: str) -> kdb.Region:
    """Text of the circuit name in um about its lower left corner, as a region in dbu (default font of KLayout)."""
    t = params("text")
    gen = kdb.TextGenerator.default_generator()
    return gen.text(string, gf.kcl.dbu, float(t["mag"]))
