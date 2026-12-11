"""FR4 demultiplexer blocks `demux1` (upper AWG) and `demux2` (lower AWG), drawn in chip coordinates.

Members (instance names = netlist ids, prefix demux<k>_):
  awg             AWG cell (cells/awg.py); ports o1-o3 input star (top, middle, bottom), o4.. output star top-down
  ec              edge coupler kind 1 on the middle input; in: route awg.o2 -> ec.o1
  term1, term2    terminations of the top and bottom inputs; tr1, tr2: routes awg.o1 / awg.o3 -> term.o1
  out1..out4      routes from the four middle output-star ports to the photodiode lanes 4(k-1)+1 .. 4(k-1)+4
  dum1..dum<2m>   dummy output waveguides (m above and m below the real outputs; m = (bundle n_lines - 4) / 2:
                  one per side for demux1, two for demux2, as measured), ending in a taper
  xr, ec_x        demux2 only: the extra lowest output-star port routed around the loopbacks to the right die edge
Block ports (seam to block rx): o_lane1..o_lane4 = ends of out1..out4 on the photodiode-die edge, facing west.

Routes: polylines through measured anchors with partial Euler corners (cells/route.py):
  input   port lead, the point where the line reaches its horizontal run (run_x, measured) at the target y, target
  output  port lead (port_lead_um along the port heading), the bundle point at x = bundle_x (measured centre, pitch
          and heading), a point on the bundle line 20 px further, the measured lane track (lane_track_x / _y, x 620
          down to 460), the lane exit point (lane_exit_x at the die lane y), the die edge
  dummy   port lead, bundle point, straight along the bundle heading to dummy_end_x with a termination taper
  extra   port ray, vertical at x_c, corner at (x_c, y_bottom), horizontal to the facet cell
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from ..cells import awg as awg_cell
from ..cells import edge
from ..cells.common import params
from ..cells.route import centreline, route_cell
from .plan import L, P, X, Y, raw


def _u(h: float) -> np.ndarray:
    return np.array([math.cos(math.radians(h)), math.sin(math.radians(h))])


def _ray_hit_y(p: np.ndarray, h: float, y: float) -> np.ndarray:
    u = _u(h)
    if abs(u[1]) < 1e-9:
        raise ValueError("ray parallel to the target line")
    t = (y - p[1]) / u[1]
    if t <= 0:
        raise ValueError(f"target y {y:.1f} is behind the port at {p.round(1)} heading {h:.1f}")
    return p + t * u


def _ray_hit_x(p: np.ndarray, h: float, x: float) -> np.ndarray:
    u = _u(h)
    t = (x - p[0]) / u[0]
    if t <= 0:
        raise ValueError(f"target x {x:.1f} is behind the port at {p.round(1)} heading {h:.1f}")
    return p + t * u


def _ray_cross(p: np.ndarray, hp: float, q: np.ndarray, hq: float) -> np.ndarray:
    M = np.column_stack([_u(hp), -_u(hq)])
    t, _ = np.linalg.solve(M, q - p)
    if t <= 0:
        raise ValueError(f"bundle line is behind the port at {p.round(1)}")
    return p + t * _u(hp)


def _route(name: str, pts: list[np.ndarray], end_taper: tuple[float, float] | None = None) -> gf.Component:
    C, rmin = centreline(np.array(pts))
    return route_cell(name, C, rmin, end_taper=end_taper)


def demux_block(k: int) -> gf.Component:
    pl = raw()
    a = pl[f"awg{k}"]
    pre = f"demux{k}"
    cp = params("awg")
    bun = pl[f"awg{k}_bundle"]
    n_real = int(cp["n_out_real"])
    n_dum, rem = divmod(int(bun["n_lines"]) - n_real, 2)
    if rem or n_dum < 0:
        raise ValueError(f"awg{k}_bundle n_lines {bun['n_lines']}: not {n_real} lanes plus an even dummy count")
    n_out = n_real + 2 * n_dum + (1 if k == 2 else 0)
    c = gf.Component(name=pre)
    A = awg_cell.awg(f"awg{k}", {"centre": tuple(P(*a["in_star"])), "axis_deg": float(a["in_axis_deg"])},
                     {"centre": tuple(P(*a["out_star"])), "axis_deg": float(a["out_axis_deg"])},
                     Y(a["apex_inner_y"]), Y(a["apex_outer_y"]), n_out)
    c.add_ref(A, name=f"{pre}_awg")
    ports = {p.name: (np.array(p.center, float), float(p.orientation)) for p in A.ports}

    # input side
    inp = pl["input"][f"awg{k}"]
    x_ec = X(pl["ec_solid_x0"])
    ec = edge.ec_solid(round(X(pl["edge_x"]) - x_ec, 3), round(L(pl["ec_solid_width_px"]), 3))
    y_ec = Y(inp["ec_y"])
    c.add_ref(ec, name=f"{pre}_ec").move((x_ec, y_ec))
    lt = float(params("termination")["taper_length_um"])
    term = edge.termination(round(L(pl["term_blob_px"]), 3))
    for j, (bx, by) in enumerate(inp["term"], start=1):
        bt = P(bx, by)
        c.add_ref(term, name=f"{pre}_term{j}").move((bt[0] - lt, bt[1]))
    targets = {"o1": P(*inp["term"][0]) - np.array([lt, 0.0]), "o2": np.array([x_ec, y_ec]),
               "o3": P(*inp["term"][1]) - np.array([lt, 0.0])}
    names = {"o1": f"{pre}_tr1", "o2": f"{pre}_in", "o3": f"{pre}_tr2"}
    lead_in = float(params("awg")["port_lead_um"])
    for j, (pn, tgt) in enumerate(targets.items()):
        p0, h = ports[pn]
        k2 = np.array([X(inp["run_x"][j]), tgt[1]])
        c.add_ref(_route(names[pn], [p0, p0 + lead_in * _u(h), k2, tgt]), name=names[pn])

    # output side
    out = [f"o{i}" for i in range(4, 4 + n_out)]          # top-down
    real = out[n_dum:n_dum + n_real]
    dums = out[:n_dum] + out[n_dum + n_real:n_dum * 2 + n_real]
    hb = float(bun["heading_deg"])
    pitch = L(bun["pitch_px"])
    bx = X(pl["bundle_x"])
    order = out[:n_dum * 2 + n_real]                       # the bundle lines, top-down (the extra port is not in it)
    yc = Y(bun["y"])
    lanes = pl["lanes_y"][4 * (k - 1):4 * k]
    tx = pl["lane_track_x"]
    tracks = pl["lane_track_y"][4 * (k - 1):4 * k]
    x_exit = X(pl["lane_exit_x"])
    x_die = X(pl["pd_die"][2])
    lead = float(params("awg")["port_lead_um"])
    for j, pn in enumerate(order):
        p0, h = ports[pn]
        b = np.array([bx, yc - (j - (len(order) - 1) / 2) * pitch])
        k1 = p0 + lead * _u(h)
        if pn in real:
            i = real.index(pn)
            k2 = b + L(20.0) * _u(hb)
            track = [np.array([X(x), Y(y)]) for x, y in sorted(zip(tx, tracks[i], strict=True), reverse=True)]
            e = np.array([x_die, Y(lanes[i])])
            nm = f"{pre}_out{i + 1}"
            r = c.add_ref(_route(nm, [p0, k1, b, k2, *track, np.array([x_exit, e[1]]), e]), name=nm)
            c.add_port(f"o_lane{i + 1}", port=r.ports["o2"])
        else:
            i = dums.index(pn)
            dp = params("dummy")
            lt_d = float(dp["taper_length_um"])
            e = b + (bx - X(pl["dummy_end_x"])) / abs(_u(hb)[0]) * _u(hb)
            m = e - 1.2 * lt_d * _u(hb)
            C, rmin = centreline(np.array([p0, k1, b, m]))
            C = np.vstack([C, e])
            nm = f"{pre}_dum{i + 1}"
            c.add_ref(route_cell(nm, C, rmin, end_taper=(lt_d, float(dp["tip_um"]))), name=nm)

    if k == 2:                                             # extra port back to the right die edge
        ex = pl["extra"]
        p0, h = ports[out[-1]]
        k1 = _ray_hit_x(p0, h, X(ex["x_c"]))
        k2 = np.array([X(ex["x_c"]), Y(ex["y_bottom"])])
        fl = float(params("edge_coupler")["facet_length_um"])
        e = np.array([X(pl["edge_x"]) - fl, Y(ex["y_bottom"])])
        c.add_ref(_route(f"{pre}_xr", [p0, k1, k2, e]), name=f"{pre}_xr")
        c.add_ref(edge.ec_facet(round(fl, 3)), name=f"{pre}_ec_x").move(tuple(e))
    return c
