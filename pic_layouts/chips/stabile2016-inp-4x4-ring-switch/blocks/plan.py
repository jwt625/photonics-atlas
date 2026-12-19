"""Block cells and the route plan.

  sw<i><j>  switch element (i, j): one cell per row kind (element_top for row 1, element_mid for rows 2-3,
            element_bot for row 4), placed at (col_x(j), bus_y(i)). Children: ring (third-order ring device), x
            (crossing of the output bus with the input bus), vn (output bus from the crossing to the drop guide),
            pm1..pm3 (coupler electrodes). Netlist ids: sw<i><j>_<child>.
  guides    every route between devices (routes() below), one cell each.
  io        input and output SOAs, monitor taps, photodiodes.
  metal     pads (pad_<net>), tracks (ld_<net>) and the net labels.
Block ports are the device ports named in routes(); build.py checks every seam.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cache

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks, chipcfg

from ..cells import devices as dv
from ..cells import route as rt
from ..cells.common import add_region, box, params, region
from . import geo

ROW_KIND = {1: "top", 2: "mid", 3: "mid", 4: "bot"}
FEED = {"top": ("top", "east", "east"), "mid": ("east", "east", "east"), "bot": ("east", "east", "bottom")}


@dataclass(frozen=True)
class Route:
    id: str
    a: str           # device.port at o1 ("" = open end at a withheld part)
    b: str           # device.port at o2
    pts: tuple       # corner points (um)
    kind: str        # wgm | euler | sbend
    r: float = 0.0   # asked radius (euler)


def _t(p) -> tuple:
    return tuple(float(v) for v in np.asarray(p, float))


@cache
def routes() -> tuple[Route, ...]:
    R = []
    soa_l = geo.soa_centre_x() - float(params("soa")["length_um"]) / 2
    soa_r = geo.soa_centre_x() + float(params("soa")["length_um"]) / 2
    xw = geo.die_west()
    for i in geo.IS:
        y = geo.bus_y(i)
        R.append(Route(f"f_in{i}", f"fin{i}.o1", f"soa_in{i}.o1", ((xw, y), (soa_l, y)), "wgm"))
        R.append(Route(f"w_in{i}", f"soa_in{i}.o2", f"sw{i}1_ring.o1", ((soa_r, y), _t(geo.ring_port(i, 1, "o1"))), "wgm"))
        for j in (1, 2, 3):
            R.append(Route(f"h{i}{j}", f"sw{i}{j}_x.o3", f"sw{i}{j + 1}_ring.o1",
                           (_t(geo.cross_port(i, j, "o3")), _t(geo.ring_port(i, j + 1, "o1"))), "wgm"))
    for i in (1, 2, 3):
        for j in geo.JS:
            R.append(Route(f"v{i}{j}", f"sw{i + 1}{j}_ring.o3", f"sw{i}{j}_x.o4",
                           (_t(geo.ring_port(i + 1, j, "o3")), _t(geo.cross_port(i, j, "o4"))), "wgm"))
    t = geo.raw()["taps"]
    xm0, xm1 = (geo.X(float(v)) for v in t["main"])
    for j in geo.JS:
        a, yo = geo.ring_port(1, j, "o3"), geo.out_y(j)
        R.append(Route(f"ob{j}", f"sw1{j}_ring.o3", f"tap{j}.o1", (_t(a), (float(a[0]), yo), (xm1, yo)), "wgm"))
        R.append(Route(f"so{j}", f"tap{j}.o2", f"soa_out{j}.o2", ((xm0, yo), (soa_r, yo)), "wgm"))
        R.append(Route(f"f_out{j}", f"soa_out{j}.o1", f"fout{j}.o1", ((soa_l, yo), (xw, yo)), "wgm"))
        x3, y3 = geo.X(float(t["tap_west"])), geo.tap_y(j)
        tip, _ = geo.pin_place(f"pin_tap{j}")
        if j == 4:
            # slanted riser: west along the tap guide, north-west up the riser, west into the photodiode
            rs = t["tap4_riser"]
            pts = ((x3, y3), (geo.X(float(rs["bottom_x"])), y3), (geo.X(float(rs["top_x"])), float(tip[1])), _t(tip))
            r = float(params("waveguide")["riser_radius_um"])
        else:
            # loop: the vertical leg between the two Euler corners is the west apex of the drawn loop
            xc = geo.X(float(t["loop_apex_x"][j - 1]))
            pts = ((x3, y3), (xc, y3), (xc, float(tip[1])), _t(tip))
            r = float(params("waveguide")["loop_radius_um"][j - 1])
        R.append(Route(f"tp{j}", f"tap{j}.o3", f"pin_tap{j}.o1", pts, "euler", r))
    for i in geo.IS:
        tip, _ = geo.pin_place(f"pin_row{i}")
        R.append(Route(f"pr{i}", f"sw{i}4_x.o3", f"pin_row{i}.o1", (_t(geo.cross_port(i, 4, "o3")), _t(tip)), "sbend"))
    cal = geo.raw()["cal"]
    for j in geo.JS:
        a = geo.cross_port(4, j, "o4")
        R.append(Route(f"cin{j}", f"sw4{j}_x.o4", f"cal{j}.o1", (_t(a), _t(geo.cal_port(j, "o1"))), "wgm"))
        for sd, port in (("a", "o2"), ("b", "o3")):
            A = cal["routes"][geo.CAL_ROUTE[f"pin_cal{j}{sd}"]]
            p0 = geo.cal_port(j, port)
            pts = (_t(p0), (float(p0[0]), geo.Y(float(A[1][1]))), *(_t(geo.P(*q)) for q in A[2:]))
            R.append(Route(f"ca{j}{sd}", f"cal{j}.{port}", f"pin_cal{j}{sd}.o1", pts, "wgm"))
    return tuple(R)


def centre(r: Route) -> tuple[np.ndarray, list[float]]:
    """Centre line and radii drawn of an Euler route."""
    if r.kind == "sbend":
        C, Rm = rt.sbend_points(np.array(r.pts[0]), np.array(r.pts[-1]), 0.0)
        return C, [Rm]
    return rt.euler_centre(np.array(r.pts, float), r.r)


@cache
def route_cells() -> dict[str, gf.Component]:
    out = {}
    for r in routes():
        if r.kind == "wgm":
            out[r.id] = rt.wgm_route(r.id, r.pts)
        else:
            C, used = centre(r)
            out[r.id] = rt.euler_route(r.id, C, min(used) if used else math.inf)
    return out


def guides_block() -> gf.Component:
    c = gf.Component(name="guides")
    for rid, cell in route_cells().items():
        r = c.add_ref(cell, name=rid)
        for pn in ("o1", "o2"):
            c.add_port(f"{rid}_{pn}", port=r.ports[pn])
    return c


@cache
def element_cell(kind: str) -> gf.Component:
    c = gf.Component(name=f"element_{kind}")
    ring = c.add_ref(dv.ring_element(kind == "top"), name="ring")
    xd = geo.ring()["drop_x_um"]
    x = c.add_ref(dv.crossing(), name="x").move((xd, 0.0))
    for ref, nm, pn in ((ring, "ring", "o1"), (ring, "ring", "o3"), (x, "x", "o3"), (x, "x", "o4")):
        c.add_port(f"{nm}_{pn}", port=ref.ports[pn])
    g = geo.ring_geom()
    a = geo.ring()["crossing_arm_um"]
    c.add_ref(vn_cell(), name="vn")
    for k, feed in zip(geo.KS, FEED[kind], strict=True):
        c.add_ref(dv.electrode(k, feed), name=f"pm{k}")
    assert g["yb"] - g["R"] > a
    return c


@cache
def vn_cell() -> gf.Component:
    """Output bus inside an element: crossing (north arm) to the south end of the drop guide's turn."""
    g, r = geo.ring_geom(), geo.ring()
    xd, a = r["drop_x_um"], r["crossing_arm_um"]
    return rt.wgm_route("vn", ((xd, a), (xd, g["yb"] - g["R"])))


def io_block() -> gf.Component:
    c = gf.Component(name="io")
    xs = geo.soa_centre_x()
    for i in geo.IS:
        c.add_ref(dv.soa(), name=f"soa_in{i}").move((xs, geo.bus_y(i)))
    t = geo.raw()["taps"]
    for j in geo.JS:
        c.add_ref(dv.soa(), name=f"soa_out{j}").move((xs, geo.out_y(j)))
        c.add_ref(dv.tap(), name=f"tap{j}").move((geo.X(float(t["tap_west"])), geo.out_y(j)))
    for nm in pin_names():
        tip, h = geo.pin_place(nm)
        r = c.add_ref(dv.photodiode(), name=nm)
        if h:
            r.rotate(h)
        r.move(_t(tip))
    for inst in list(c.insts):
        for p in inst.ports:
            if p.port_type == "optical":
                c.add_port(f"{inst.name}_{p.name}", port=p)
    return c


def pin_names() -> list[str]:
    return [f"pin_tap{j}" for j in geo.JS] + [f"pin_row{i}" for i in geo.IS] + [f"pin_cal{j}{s}" for j in geo.JS for s in "ab"]


@cache
def tracks() -> dict[str, np.ndarray]:
    """Centre line (um) of every track, by net."""
    L = geo.raw()["leads"]
    out = {}
    for p in geo.pads():
        net, nm = p["net"], p["name"]
        if geo.track(nm):
            out[net] = np.array([geo.P(*q) for q in geo.electrode_track_px(nm)])
        elif net.startswith("soa_"):
            out[net] = np.array([geo.P(*q) for q in L[net]])
        elif net.startswith("pin_tap"):
            pts = [geo.P(*q) for q in L[net]]
            pts[-1] = geo.pin_contact(net)
            out[net] = np.array(pts)
        elif net.startswith("pin_cal"):
            out[net] = np.array([geo.P(*p["start"]), geo.pin_contact(net)])
        elif net.startswith("pin_row"):
            # the arrow tip lies on the pad: a short track inside the pad joins the contact to it [assumed]
            c = geo.pin_contact(net)
            out[net] = np.array([geo.P(*p["start"]), (float(geo.P(*p["start"])[0]), float(c[1])), c])
    return out


@cache
def stubs() -> dict[str, list]:
    """Metal bar under the arrow of the tap 1-3 photodiodes (placement tap_stubs), on the photodiode net: a 30 um wide
    bar from the measured south end up to 2.5 um below the guide centre, joined to the photodiode contact by a strip
    below the guide (the guide into the photodiode keeps clear of the metal)."""
    w = float(params("electrode")["width_um"])
    hc = float(params("pin")["contact_um"][1]) / 2
    out = {}
    for net, (xs, ys) in geo.raw().get("tap_stubs", {}).items():
        c = geo.pin_contact(net)
        x, yb = (float(v) for v in geo.P(float(xs), float(ys)))
        top = float(c[1]) - 2.5
        out[net] = [box(x - w / 2, yb, x + w / 2, top), box(x - w / 2, float(c[1]) - hc, float(c[0]), top)]
    return out


def metal_block() -> gf.Component:
    c = gf.Component(name="metal")
    for p in geo.pads():
        c.add_ref(dv.pad(p.get("cell", p["row"])), name=f"pad_{p['net']}").move(_t(geo.P(*p["c"])))
        checks.net_label(c, p["net"], _t(geo.P(*p["c"])), layer_name="M3")
    st = stubs()
    for net, pts in tracks().items():
        c.add_ref(dv.lead(f"ld_{net}", pts, st.get(net, ())), name=f"ld_{net}")
    return c


def die(top: gf.Component) -> None:
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    add_region(top, region([box(x0, y0, x1, y1)]), "DIE")
