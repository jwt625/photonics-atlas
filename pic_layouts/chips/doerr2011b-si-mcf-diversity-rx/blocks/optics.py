"""Optical blocks: the grating stack and the routes of both halves.

  gc       gc1..gc7, the seven guides of the grating stack (cells/devices.py `grating`)
  te_wg    per row k of the left half: te<k>_in (stack -> fan -> 1 x 2 input), te<k>_n and te<k>_s (2 x 2 outputs ->
           U-turn at the left die edge -> lane -> west end of photodiode 2k - 1 and 2k)
  tm_wg    the same for the right half (east ends of the photodiodes)
Block ports (the seams to the other blocks): gc<k>_o1 / gc<k>_o2, and <route id>_o1 / _o2 of every route.
The demultiplexers themselves (te1..te7, tm1..tm7) are instances of cells/devices.py `mzi` in the top.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache

import gdsfactory as gf
import numpy as np

from ..cells import devices as dv
from ..cells import route
from ..cells.common import params
from . import geo


@dataclass(frozen=True)
class Route:
    id: str
    block: str
    a: str  # netlist port at the start (o1)
    b: str  # netlist port at the end (o2)
    pts: tuple  # corner polyline (after the S-bend for the outputs)
    r: tuple  # radius asked for at each corner
    lead_in: tuple  # S-bend centre line before pts, or ()


@cache
def routes() -> tuple[Route, ...]:
    wp, m = params("waveguide"), params("mmi")
    rf, rt = float(wp["fan_radius_um"]), float(wp["turn_radius_um"])
    out = []
    for pol in geo.POLS:
        f, blk = geo.flow(pol), f"{pol}_wg"
        for k in geo.KS:
            pts = (geo.gc_port(k, pol), geo.fan_q(pol, k), geo.fan_p(pol, k), geo.split_in(pol, k))
            out.append(Route(f"{pol}{k}_in", blk, f"gc{k}.{'o1' if pol == 'te' else 'o2'}", f"{pol}{k}_split.o1",
                             tuple(map(tuple, pts)), (rf, rf), ()))
            for side, sgn in (("n", 1), ("s", -1)):
                j = geo.out_lane(k, side)
                p = geo.comb_out(pol, k, side)
                q = geo.snap(p + [f * float(m["out_sbend_um"]), sgn * (float(m["out_pitch_um"]) / 2 - float(m["port_offset_um"]))])
                S, _ = route.sbend_points(p, q, 0.0 if f > 0 else 180.0)
                pts = (q, (geo.turn_x(pol, j), q[1]), (geo.turn_x(pol, j), geo.lane_y(j)), geo.pd_port(j, pol))
                out.append(Route(f"{pol}{k}_{side}", blk, f"{pol}{k}_comb.{'o3' if side == 'n' else 'o4'}",
                                 f"pd{j}.{'o1' if pol == 'te' else 'o2'}", tuple(tuple(map(float, x)) for x in pts), (rt, rt),
                                 tuple(map(tuple, S))))
    return tuple(out)


def centre(r: Route) -> tuple[np.ndarray, list[float], float]:
    """Centre line, drawn corner radii and the smallest radius of a route."""
    C, used = route.centreline(np.array(r.pts, float), list(r.r))
    rmin = min(used) if used else np.inf
    if r.lead_in:
        S = np.array(r.lead_in, float)
        C = route.join(S, C)
        rmin = min(rmin, route.sbend_points(S[0], S[-1], 0.0 if S[-1][0] > S[0][0] else 180.0)[1])
    return C, used, float(rmin)


@cache
def route_cells() -> dict[str, gf.Component]:
    out = {}
    for r in routes():
        C, _, rmin = centre(r)
        out[r.id] = route.route_cell(r.id, C, rmin)
    return out


def gc_block() -> gf.Component:
    c = gf.Component(name="gc")
    for k in geo.KS:
        r = c.add_ref(dv.grating(k), name=f"gc{k}")
        r.move((geo.stack_x(), geo.stack_y(k)))
        for pn in ("o1", "o2"):
            c.add_port(f"gc{k}_{pn}", port=r.ports[pn])
    return c


def wg_block(pol: str) -> gf.Component:
    c = gf.Component(name=f"{pol}_wg")
    cells = route_cells()
    for r in routes():
        if r.block == c.name:
            ref = c.add_ref(cells[r.id], name=r.id)
            for pn in ("o1", "o2"):
                c.add_port(f"{r.id}_{pn}", port=ref.ports[pn])
    return c
