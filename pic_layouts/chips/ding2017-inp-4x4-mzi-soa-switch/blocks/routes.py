"""Routes between the stages, the facets and the crossings, computed from blocks/geo.py (no GDS needed, so that the
netlist generator reads the same geometry).

Per block (cell <block>_wg): the facets and their routes, the four routes between the first and the second stages and
the 45 deg crossing between them:
  r1  a.soa1 -> c.mmi1.o1 (one S-bend)          r4  b.soa2 -> d.mmi1.o2 (one S-bend)
  r2a a.soa2 -> crossing,  r2b crossing -> d.mmi1.o1 (45 deg diagonals with circular corners)
  r3a b.soa1 -> crossing,  r3b crossing -> c.mmi1.o2
Shuffle (cell shuffle): eight routes from the SOAs of the second input stages east to their vertical, down, west to the
first output stages, with circular corners [paper: p.4 Fig. 5, circular bends], split into pieces at the eight
90 deg crossings; the topology (which output feeds which input, the nesting of the verticals) follows the layout
drawing Fig. 3(a), positions the photograph.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache

import numpy as np

from ..cells import devices as dv
from ..cells import route
from . import geo


@dataclass
class R:
    id: str
    cell: str                       # holding block cell
    a: str                          # "<device id>.<port>"
    b: str
    C: np.ndarray = field(repr=False)
    radius: float = float("inf")
    kind: str = ""                  # facet | sbend | diag | shuffle
    note: str = ""


@dataclass
class Dev:
    id: str
    cell: str
    kind: str                       # facet | xdiag | xhv
    at: tuple[float, float]


def mport(sid: str, k: int) -> np.ndarray:
    st = geo.stage(sid)
    return np.array([st.m1_in, st.port_y(k)])


def sport(sid: str, k: int) -> np.ndarray:
    st = geo.stage(sid)
    return np.array([st.soa_out, st.soa_y[k - 1]])


def _c() -> dict:
    return geo.cells()


def stub() -> float:
    return float(_c()["facet"]["stub_um"])


def arm() -> float:
    return float(_c()["crossing"]["arm_um"])


def lane_in(sid: str) -> int:
    b, k = sid.split("_")
    return geo.LANE[b][0 if k in ("a", "c") else 1]


def facets() -> list[tuple[str, str, str, int, float]]:
    """(facet id, block, stage, k, y): input facets feed mmi1 o1 / o2 of the first input stages; output facets take
    soa1 / soa2 of the last output stages."""
    out = []
    for b in ("in12", "in34"):
        for s in ("a", "b"):
            sid = f"{b}_{s}"
            n = lane_in(sid)
            for k, u in ((1, "u"), (2, "l")):
                out.append((f"fin{n}{u}", b, sid, k, geo.facet_y(sid, k)))
    for b in ("out12", "out34"):
        for s in ("c", "d"):
            sid = f"{b}_{s}"
            n = lane_in(sid)
            for k, u in ((1, "u"), (2, "l")):
                out.append((f"fout{n}{u}", b, sid, k, geo.stage(sid).soa_y[k - 1]))
    return out


@cache
def plan() -> tuple[list[R], list[Dev]]:
    rs: list[R] = []
    ds: list[Dev] = []
    x0 = geo.west_edge()
    rdi = float(_c()["waveguide"]["diag_in_radius_um"])   # SOA row into the diagonal
    rdo = float(_c()["waveguide"]["diag_out_radius_um"])  # diagonal into the coupler input
    rc = float(_c()["waveguide"]["corner_radius_um"])
    a = arm()
    d = dv.diag_d()
    # facets
    for fid, b, sid, k, y in facets():
        cell = f"{b}_wg"
        ds.append(Dev(fid, cell, "facet", (x0, y)))
        p = np.array([x0 + stub(), y])
        if b.startswith("in"):
            C, Rr = route.sbend(p, mport(sid, k))
            rs.append(R(f"r_{fid}", cell, f"{fid}.o2", f"{sid}_mmi1.o{k}", C, Rr, "facet"))
        else:
            C, Rr = route.sbend(sport(sid, k), p)
            rs.append(R(f"r_{fid}", cell, f"{sid}_soa{k}.o2", f"{fid}.o2", C, Rr, "facet"))
    # in-block routes and crossings
    for b in geo.BLOCKS:
        cell = f"{b}_wg"
        f = geo.flow(f"{b}_a")
        xc = geo.crossing(b)
        xid = f"{b}_x"
        ds.append(Dev(xid, cell, "xdiag", (float(xc[0]), float(xc[1]))))
        sa, sb, sc, sd = (f"{b}_{k}" for k in geo.LETTERS)
        C, Rr = route.sbend(sport(sa, 1), mport(sc, 1))
        rs.append(R(f"{b}_r1", cell, f"{sa}_soa1.o2", f"{sc}_mmi1.o1", C, Rr, "sbend"))
        C, Rr = route.sbend(sport(sb, 2), mport(sd, 2))
        rs.append(R(f"{b}_r4", cell, f"{sb}_soa2.o2", f"{sd}_mmi1.o2", C, Rr, "sbend"))
        P = {"o1": xc + [-d, d], "o2": xc + [d, d], "o3": xc + [d, -d], "o4": xc + [-d, -d]}
        # r2: upper lane lower SOA, down through the crossing to the lower lane upper input
        s = sport(sa, 2)
        ent, ext = ("o1", "o3") if f > 0 else ("o2", "o4")
        c1 = np.array([xc[0] - f * (s[1] - xc[1]), s[1]])
        A, ra = route.corners([s, c1, P[ent]], rdi, circular=True)
        t = mport(sd, 1)
        c2 = np.array([xc[0] + f * (xc[1] - t[1]), t[1]])
        B, rb = route.corners([P[ext], c2, t], rdo, circular=True)
        rs.append(R(f"{b}_r2a", cell, f"{sa}_soa2.o2", f"{xid}.{ent}", A, ra, "diag"))
        rs.append(R(f"{b}_r2b", cell, f"{xid}.{ext}", f"{sd}_mmi1.o1", B, rb, "diag"))
        # r3: lower lane upper SOA, up through the crossing to the upper lane lower input
        s = sport(sb, 1)
        ent, ext = ("o4", "o2") if f > 0 else ("o3", "o1")
        c1 = np.array([xc[0] - f * (xc[1] - s[1]), s[1]])
        A, ra = route.corners([s, c1, P[ent]], rdi, circular=True)
        t = mport(sc, 2)
        c2 = np.array([xc[0] + f * (t[1] - xc[1]), t[1]])
        B, rb = route.corners([P[ext], c2, t], rdo, circular=True)
        rs.append(R(f"{b}_r3a", cell, f"{sb}_soa1.o2", f"{xid}.{ent}", A, ra, "diag"))
        rs.append(R(f"{b}_r3b", cell, f"{xid}.{ext}", f"{sc}_mmi1.o2", B, rb, "diag"))
    # shuffle
    sh = []
    for src, k, dst, j in geo.SHUFFLE:
        sh.append({"id": f"sh_{src}{k}", "src": (src, k), "dst": (dst, j), "S": sport(src, k), "xv": geo.vertical(f"{src}{k}"),
                   "yh": geo.level(f"{dst}{j}"), "T": mport(dst, j)})
    # crossings: vertical of A x horizontal of B
    xs = []
    for A in sh:
        for B in sh:
            if A is B:
                continue
            ylo, yhi = sorted((A["yh"], A["S"][1]))
            if ylo < B["yh"] < yhi and B["T"][0] < A["xv"] < B["xv"]:
                for what, gap in (("corner of the vertical", min(abs(B["yh"] - A["yh"]), abs(B["yh"] - A["S"][1]))),
                                  ("corner of the horizontal", B["xv"] - A["xv"])):
                    if gap < rc + a:
                        raise ValueError(f"shuffle crossing {A['id']} x {B['id']} {gap:.1f} um from the {what}")
                xs.append((A["id"], B["id"], np.array([A["xv"], B["yh"]])))
            if A["S"][0] < B["xv"] < A["xv"] and min(B["yh"], B["S"][1]) < A["S"][1] < max(B["yh"], B["S"][1]):
                raise ValueError(f"shuffle: top run of {A['id']} crosses the vertical of {B['id']}")
    xs.sort(key=lambda t: (-t[2][1], t[2][0]))
    xid = {}
    for n, (va, hb, p) in enumerate(xs, start=1):
        xid[(va, hb)] = f"sh_x{n}"
        ds.append(Dev(f"sh_x{n}", "shuffle", "xhv", (float(p[0]), float(p[1]))))
    for A in sh:
        vx = sorted([(p, xid[(va, hb)]) for va, hb, p in xs if va == A["id"]], key=lambda t: -t[0][1])
        hx = sorted([(p, xid[(va, hb)]) for va, hb, p in xs if hb == A["id"]], key=lambda t: -t[0][0])
        S, xv, yh, T = A["S"], A["xv"], A["yh"], A["T"]
        pts = [S, np.array([xv, S[1]])]
        start = f"{A['src'][0]}_soa{A['src'][1]}.o2"
        pieces = []
        for p, x in vx:
            pts.append(p + [0, a])
            pieces.append((pts, start, f"{x}.o2"))
            pts, start = [p - [0, a]], f"{x}.o4"
        pts.append(np.array([xv, yh]))
        for p, x in hx:
            pts.append(p + [a, 0])
            pieces.append((pts, start, f"{x}.o3"))
            pts, start = [p - [a, 0]], f"{x}.o1"
        if not hx:
            pts.append(np.array([xv - rc - 10.0, yh]))  # 10 um of straight after the corner
        pieces.append((pts, start, f"{A['dst'][0]}_mmi1.o{A['dst'][1]}"))
        for n, (q, fa, fb) in enumerate(pieces, start=1):
            C, Rr = route.corners(q, rc, circular=True)
            if n == len(pieces):
                Sb, Rs = route.sbend(C[-1], T)
                C = route.join(C, Sb) if len(Sb) > 1 and np.hypot(*(Sb[-1] - Sb[0])) > 1e-6 else C
                Rr = min(Rr, Rs)
            rid = A["id"] if len(pieces) == 1 else f"{A['id']}_p{n}"
            rs.append(R(rid, "shuffle", fa, fb, C, Rr, "shuffle"))
    return rs, ds


def route_cells() -> dict[str, object]:
    return {r.id: route.route_cell(f"wg_{r.id}", r.C, r.radius) for r in plan()[0]}
