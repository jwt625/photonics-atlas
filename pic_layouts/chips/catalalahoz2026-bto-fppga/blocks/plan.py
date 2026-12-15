"""Placement plan of the barium titanate programmable mesh: every unit cell, waveguide, lead, pad, strip, test
structure and withheld part in GDS um (shared by build.py and netlist_gen.py, so the netlist and the layout come from
one geometry).

Topology: 58 unit cells in nine columns of 8, 5, 8, 4, 8, 5, 8, 4, 8 [paper: p.4, 58 unit cells; p.19 Fig. S3, the
routing graph, cells numbered down each column from left to right] [measured: Fig. 1(e), the same nine columns].
Every cell is a Mach-Zehnder interferometer between two 2 x 2 couplers with a phase shifter on each arm [paper: p.3],
so each cell end has an upper and a lower port. Ends meet at the corridors between the columns [measured: Fig. 1(e)]:
  three ends (two of one column above and below, one of the next column between them): upper.upper - middle.upper,
      upper.lower - lower.upper, middle.lower - lower.lower
  two ends at the top or bottom edge of the mesh: their facing ports are joined, the outer two are optical ports
  left and right edge: neighbouring ends of the first and last column are joined in pairs (cells 1-2, 3-4, 5-6, 7-8
      on the left, 2-3, 4-5, 6-7 on the right), the remaining ports are optical ports
which gives 99 links and 34 optical ports [paper: p.4, 34 optical ports].

A cell end turns into the corridor in one of two ways [measured: Fig. 1(e)]: "inner" (the port on the side it turns to)
is one 90 degree Euler turn; "outer" (the other port) first moves to the far level by one S-bend, then turns over the
inner one. Port guides that leave sideways use the S-bend and run straight to their bundle.
"""

from __future__ import annotations

import functools
from dataclasses import dataclass, field

import numpy as np

from pic_layouts.harness import chipcfg

from ..cells import euler
from ..cells.common import params
from ..cells.devices import mmi_dy, mmi_half

COLS = "abcdefghi"


@dataclass
class Wire:
    id: str
    block: str  # GDS block: links | ports | tests
    pts: np.ndarray
    h0: float
    h1: float
    rmin: float
    a: tuple[str, str]  # netlist end (instance, port)
    b: tuple[str, str]
    name: str
    src: str
    cell: str
    col: str = ""


@dataclass
class Lead:
    id: str
    unit: str
    arm: str  # n | s
    pts: list[tuple[float, float]]
    end: str  # pad id, "top" or "bottom"
    src: str


@dataclass
class Pad:
    id: str
    xy: tuple[float, float]
    side: str  # side its lead lands on: w | n | e | s
    cut: float | None  # y above the pad centre where the picture's top edge cuts it
    lead: str | None  # the lead that ends on it on the picture
    net: str  # unit/arm


@dataclass
class Strip:
    id: str
    cols: list[int]
    box: tuple[float, float, float, float]
    group: str


@dataclass
class Plan:
    units: dict[str, dict] = field(default_factory=dict)  # id -> {col, row, xy, n (paper number)}
    wires: list[Wire] = field(default_factory=list)
    leads: list[Lead] = field(default_factory=list)
    pads: dict[str, Pad] = field(default_factory=dict)
    strips: list[Strip] = field(default_factory=list)
    links: list[tuple[str, str]] = field(default_factory=list)
    ports: dict[str, dict] = field(default_factory=dict)
    gcs: list[dict] = field(default_factory=list)
    misc: dict = field(default_factory=dict)


@functools.lru_cache(maxsize=1)
def raw() -> dict:
    return chipcfg.active().load("placement.yaml")


def g(v: float) -> float:
    """Snap to the 1 nm grid."""
    return round(float(v), 3)


def X(px: float) -> float:
    return g(float(px) * chipcfg.active().um_per_px())


def Y(py: float) -> float:
    return g((chipcfg.active().image_size()[1] - float(py)) * chipcfg.active().um_per_px())


def uid(n: int) -> str:
    return f"u{n:02d}"


def columns() -> list[list[int]]:
    out, n = [], 0
    for k, _, _ in raw()["cells"]["columns"]:
        out.append(list(range(n, n + int(k))))
        n += int(k)
    return out


def row_of(col: int, i: int) -> float:
    """Row (in units of the row pitch) of the i-th cell of a column."""
    _, first, step = raw()["cells"]["columns"][col]
    return float(first) + i * float(step)


def mesh_links() -> tuple[list[tuple[str, str]], list[str]]:
    """The links between cell-end ports ("u00.se", ...) and the ports left over, from the column rule alone (no picture
    position enters)."""
    c = columns()
    links = []
    first, last = c[0], c[-1]  # left edge: cells 1-2, 3-4, 5-6, 7-8 of the column; right edge: 2-3, 4-5, 6-7
    links += [(f"{uid(first[i])}.sw", f"{uid(first[i + 1])}.nw") for i in (0, 2, 4, 6)]
    links += [(f"{uid(last[i])}.se", f"{uid(last[i + 1])}.ne") for i in (1, 3, 5)]
    for k in range(8):
        left, right = c[k], c[k + 1]
        # rows in half steps: position of each end along the corridor
        pos = [(round(2 * row_of(k, i)), "L", n) for i, n in enumerate(left)]
        pos += [(round(2 * row_of(k + 1, i)), "R", n) for i, n in enumerate(right)]
        pos.sort()
        short = "L" if len(left) < len(right) else "R"  # the column with fewer cells sits between pairs of the other
        tag = {"L": "e", "R": "w"}  # a cell of the left column shows its east end to the corridor
        groups: list[list[tuple[int, str, int]]] = []
        mids = [p for p in pos if p[1] == short]
        for m in mids:
            groups.append([p for p in pos if abs(p[0] - m[0]) <= 1])
        seen = [p for grp in groups for p in grp]
        if len(seen) != len(pos) or len(set(seen)) != len(pos):
            raise ValueError(f"corridor {k}: ends not partitioned")
        for grp in groups:
            e = [f"{uid(n)}.{{}}{tag[s]}" for _, s, n in grp]
            if len(grp) == 3:
                u, m, lo = e
                links += [
                    (u.format("n"), m.format("n")),
                    (u.format("s"), lo.format("n")),
                    (m.format("s"), lo.format("s")),
                ]
            elif len(grp) == 2:
                u, lo = e
                top = grp[0][0] < 2
                q = "s" if top else "n"  # top edge: the lower ports meet; bottom edge: the upper ports
                links.append((u.format(q), lo.format(q)))
            else:
                raise ValueError(f"corridor {k}: group of {len(grp)}")
    used = {p for ln in links for p in ln}
    free = [f"{uid(n)}.{q}" for cc in c for n in cc for q in ("nw", "sw", "ne", "se") if f"{uid(n)}.{q}" not in used]
    return links, free


PORT_OF = {"nw": ("mmi_w", "o2"), "sw": ("mmi_w", "o1"), "ne": ("mmi_e", "o3"), "se": ("mmi_e", "o4")}


def plan() -> Plan:
    p = Plan()
    pl, xs = raw(), params("xsection")
    ce, fo = pl["cells"], pl["fanout"]
    R_in, R_out, R_b, R_t = (float(xs[k]) for k in ("r_inner", "r_outer", "r_bundle", "r_tight"))
    s = chipcfg.active().um_per_px()
    W, H = chipcfg.active().image_size()
    ytop, ybot = Y(0), 0.0
    dx, dy = 2 * g(float(ce["dx"]) * s / 2), 2 * g(float(ce["dy"]) * s / 2)
    x0, y0 = X(ce["x0"]), Y(ce["y0"])
    c = columns()
    for k, ns in enumerate(c):
        for i, n in enumerate(ns):
            p.units[uid(n)] = {"n": n, "col": k, "row": i, "xy": (g(x0 + k * dx), g(y0 - row_of(k, i) * dy))}
    xend, pdy = g(float(params("mmi")["x"]) + mmi_half()), mmi_dy()
    xcor, xloop, band = (g(float(fo[k]) * s) for k in ("corridor_x", "loop_x", "band_dy"))
    run = float(fo["sbend_run_um"])

    def port(e: str) -> tuple[float, float, int, int]:
        """(x, y, side sign, up sign) of a cell-end port."""
        u, q = e.split(".")
        ux, uy = p.units[u]["xy"]
        sx, sy = (1 if q[1] == "e" else -1), (1 if q[0] == "n" else -1)
        return g(ux + sx * xend), g(uy + sy * pdy), sx, sy

    def netp(e: str) -> tuple[str, str]:
        u, q = e.split(".")
        m, o = PORT_OF[q]
        return f"{u}_{m}", o

    def lead_in(e: str, level: float | None) -> tuple[np.ndarray, tuple[float, float]]:
        """Points from the port to the start of the corner polyline: an S-bend to `level` (absolute y) or nothing."""
        x, y, sx, _ = port(e)
        if level is None:
            return np.array([[x, y]]), (x, y)
        pts, rr, _ = euler.sbend(run, g(level - y))
        rmins.append(rr)
        q = pts * np.array([sx, 1.0]) + np.array([x, y])
        q[-1] = (g(x + sx * run), g(level))
        return q, (float(q[-1][0]), float(q[-1][1]))

    def turn(e: str, up: bool) -> tuple[np.ndarray, tuple[float, float], float]:
        """End of a cell turning up or down into the corridor: (lead-in points, first corner-polyline point, radius)."""
        _, _, _, sy = port(e)
        u = p.units[e.split(".")[0]]
        if (sy > 0) == up:
            pts, q = lead_in(e, None)
            return pts, q, R_in
        pts, q = lead_in(e, g(u["xy"][1] + sy * band))
        return pts, q, R_out

    def join(a: np.ndarray, corners: list[tuple[float, float]], radii: list[float], b: np.ndarray | None) -> np.ndarray:
        mid = euler.smooth(np.array(corners, float), radii)
        mid[0], mid[-1] = corners[0], corners[-1]
        parts = [a[:-1], mid] + ([b[::-1][1:]] if b is not None else [])
        P = np.vstack([q for q in parts if len(q)])
        keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-9]
        return P[keep]

    # ---- links -----------------------------------------------------------------------------------------------------
    links, free = mesh_links()
    p.links = links
    S3 = "[paper: p.19 Fig. S3, routing graph; p.8 Fig. 4(b), routed paths] [measured: Fig. 1(e), guides at this corridor]"
    for ea, eb in links:
        rmins: list[float] = []
        (xa, ya, sxa, _), (xb, _, sxb, _) = port(ea), port(eb)
        ua, ub = ea.split(".")[0], eb.split(".")[0]
        up = p.units[ub]["xy"][1] > p.units[ua]["xy"][1]
        a, qa, ra = turn(ea, up)
        b, qb, rb = turn(eb, not up)
        same = p.units[ua]["col"] == p.units[ub]["col"]
        if same:
            edge = p.units[ua]["col"] in (0, 8) and (sxa < 0) == (p.units[ua]["col"] == 0)
            xv = g(p.units[ua]["xy"][0] + sxa * (xloop if edge else xcor))
        else:  # the guide turns tight ("inner") at one of its two ends and runs on that cell's side of the corridor
            near = ua if ra == R_in else ub
            sn = sxa if near == ua else sxb
            if (ra == R_in) == (rb == R_in):
                raise ValueError(f"link {ea} - {eb}: needs one inner and one outer end")
            xv = g(p.units[near]["xy"][0] + sn * xcor)
        P = join(a, [qa, (xv, qa[1]), (xv, qb[1]), qb], [ra, rb], b)
        rmins += [ra, rb]
        ka, kb = p.units[ua]["col"], p.units[ub]["col"]
        ida, idb = ea.replace(".", ""), eb.replace(".", "")
        kind = f"{ea.split('.')[1]}_{eb.split('.')[1]}" + ("_loop" if same and edge else "")
        p.wires.append(
            Wire(
                f"lk_{ida}_{idb}",
                "links",
                P,
                0.0 if sxa > 0 else 180.0,
                180.0 if sxb > 0 else 0.0,
                min(rmins),
                netp(ea),
                netp(eb),
                f"Link, cell {p.units[ua]['n']} {NAMES[ea.split('.')[1]]} to cell {p.units[ub]['n']} "
                f"{NAMES[eb.split('.')[1]]}",
                S3,
                f"lk_{kind}_{'u' if up else 'd'}",
                COLS[min(ka, kb)],
            )
        )

    # ---- optical ports ---------------------------------------------------------------------------------------------
    pts_used = []
    for pid, d in pl["ports"].items():
        rmins = []
        e, how = d["end"], d["how"]
        xa, ya, sx, sy = port(e)
        u = p.units[e.split(".")[0]]
        xv = g(u["xy"][0] + sx * xcor)
        if how == "down":
            if sy > 0:
                raise ValueError(f"{pid}: only a lower port turns straight down")
            a, qa = lead_in(e, None)
            P = join(a, [qa, (xv, qa[1]), (xv, ybot)], [R_in], None)
            rmins.append(R_in)
        elif how == "out":
            lev = Y(d["y"]) if "y" in d else g(u["xy"][1] + sy * band)
            a, qa = lead_in(e, lev)
            xb = X(d["x"])
            room = abs(xb - qa[0]) / float(euler.points(1.0, 90.0)[-1][0])
            rr = min(R_b, np.floor(room * 10) / 10)
            P = join(a, [qa, (xb, lev), (xb, ybot)], [rr], None)
            rmins.append(rr)
        else:  # back, up: up the corridor, then level to the bundle (back: over its own column)
            a, qa = lead_in(e, None)
            lev, xb = Y(d["y"]), X(d["x"])
            r1, r2 = (R_in, R_t) if how == "back" else (R_in, R_b)
            P = join(a, [qa, (xv, qa[1]), (xv, lev), (xb, lev), (xb, ybot)], [r1, r2, R_b], None)
            rmins += [r1, r2, R_b]
        pts_used.append(e)
        k = int(pid[1:])
        p.ports[pid] = {"end": e, "xy": (float(P[-1][0]), float(P[-1][1]))}
        p.wires.append(
            Wire(
                f"pg_{k:02d}",
                "ports",
                P,
                0.0 if sx > 0 else 180.0,
                270.0,
                min(rmins),
                netp(e),
                (f"gc_{k:02d}", "o1"),
                f"Guide of optical port {k}",
                "[paper: p.8 Fig. 4(b), port numbers] [measured: Fig. 1(e), guide from the cell end to the "
                "bottom edge of the picture]",
                f"pg_{k:02d}",
            )
        )
    if sorted(pts_used) != sorted(free):
        raise ValueError(f"optical ports {sorted(set(pts_used) ^ set(free))} do not match the free ends of the mesh")

    # ---- pads, leads -------------------------------------------------------------------------------------------------
    pw, ph = float(params("pad")["w"]) / 2, float(params("pad")["h"]) / 2
    centre: dict[str, tuple[float, float]] = {}
    for side, t in (("left", "l"), ("right", "r")):
        q = pl["pads"][side]
        for i in range(int(q["count"])):
            centre[f"pad_{t}{i:02d}"] = (X(q["x"]), Y(float(q["y1"]) + (i - 1) * float(q["dy"])))
    lq, psq = params("lead"), params("ps")
    cy = float(params("arm")["y"]) + float(psq["gap"]) / 2 + float(psq["side_w"]) / 2 + float(psq["pad_h"]) / 2
    land: dict[str, tuple[str, str, str]] = {}
    for u, arms in pl["leads"].items():
        for arm, spec in arms.items():
            sy = 1 if arm == "n" else -1
            ux, uy = p.units[u]["xy"]
            sx = g(ux + float(psq["contact_x"]))
            lid = f"ld_{u}_{arm}"
            q = [(sx, g(uy + sy * cy)), (sx, g(uy + sy * float(lq[f"dy_{arm}"])))]
            end = str(spec[-1])
            for i, v in enumerate(spec[:-1]):
                q.append((X(v), q[-1][1]) if i % 2 == 0 else (q[-1][0], Y(v)))
            vert = len(spec) % 2 == 0  # last listed value was an x: the lead ends on a vertical run
            if end in ("top", "bottom"):
                if not vert:
                    raise ValueError(f"{lid}: a horizontal run cannot end at the {end} edge")
                q.append((q[-1][0], ytop if end == "top" else ybot))
            else:
                px, py = centre[end]
                if vert:
                    sd = "s" if q[-1][1] < py else "n"
                    off = g(q[-1][0] - px)
                    q.append((q[-1][0], g(py + (-ph if sd == "s" else ph))))
                else:
                    sd = "e" if q[-1][0] > px else "w"
                    off = g(q[-1][1] - py)
                    q.append((g(px + (pw if sd == "e" else -pw)), q[-1][1]))
                if end in land:
                    raise ValueError(f"{end}: two leads")
                if abs(off) > (pw if sd in "ns" else ph) - float(lq["width"]) / 2:
                    raise ValueError(f"{lid}: misses {end} by its offset {off}")
                land[end] = (sd, lid, f"{u}/{arm}")
            for a, b in zip(q[:-1], q[1:], strict=True):
                if np.hypot(a[0] - b[0], a[1] - b[1]) < 1.0:
                    raise ValueError(f"{lid}: run shorter than 1 um at {a}")
            p.leads.append(
                Lead(
                    lid,
                    u,
                    arm,
                    q,
                    end,
                    "[measured: Fig. 1(e), dark line followed from the contact to "
                    + (f"the {end} edge of the picture]" if end in ("top", "bottom") else "its bond pad]"),
                )
            )
    for pid, (px, py) in centre.items():
        cut = g(ytop - py) if py + ph > ytop else None
        if pid in land:
            sd, lid, net = land[pid]
        else:  # joined beyond the picture: the pad is named in placement.yaml
            sd, lid, net = "e" if "_l" in pid else "w", None, str(pl["pads"]["joined_outside"][pid])
        p.pads[pid] = Pad(pid, (px, py), sd, cut, lid, net)

    # ---- ground strips -------------------------------------------------------------------------------------------------
    hw = float(params("strip")["width"]) / 2
    grp = {k: gn for gn, ks in pl["strips"]["groups"].items() for k in ks}
    for k, (a, b) in enumerate(pl["strips"]["ends"], start=1):
        xc = g(x0 + (k - 1) * dx + float(params("com")["strip_x"]))
        p.strips.append(
            Strip(
                f"strip_{k}",
                [k],
                (g(xc - hw), ybot if b is None else Y(b), g(xc + hw), ytop if a is None else Y(a)),
                grp[k],
            )
        )
    bar = pl["strips"]["bar"]
    p.strips.append(
        Strip(
            "strip_bar",
            list(bar["columns"]),
            (X(bar["x"][0]), Y(bar["y"][1]), X(bar["x"][1]), Y(bar["y"][0])),
            grp[bar["columns"][0]],
        )
    )

    # ---- test structures ----------------------------------------------------------------------------------------------
    gq = params("gc")
    tip = float(gq["taper_length"]) + 7.0  # tip of the taper to the middle of the grating bar
    for gname, d in pl["tests"].items():
        for i, (cx, cyb, xt) in enumerate(d["couplers"], start=1):
            tid = f"tc_{gname}_{i:02d}" if len(d["couplers"]) > 1 else f"tc_{gname}"
            xg, yg, xe = X(cx), g(Y(cyb) + tip), X(xt)
            p.gcs.append({"id": tid, "group": gname, "xy": (xg, yg)})
            if "level" in d:
                lev = Y(d["level"])
                f = float(euler.points(1.0, 90.0)[-1][0])
                r1 = np.floor(min((lev - yg) / f, 0.5 * abs(xe - xg) / f) * 10) / 10
                P = euler.smooth(np.array([(xg, yg), (xg, lev), (xe, lev), (xe, ytop)]), [r1, r1])
                P[0], P[-1] = (xg, yg), (xe, ytop)
                rm = r1
            elif abs(xe - xg) < 0.002:
                P, rm = np.array([(xg, yg), (xg, ytop)]), np.inf
            else:
                S, rm, _ = euler.sbend(200.0, g(xe - xg))
                P = np.column_stack([xg + S[:, 1], yg + S[:, 0]])
                P[-1] = (xe, g(yg + 200.0))
                P = np.vstack([P, (xe, ytop)])
            wid = tid.replace("tc_", "tw_")
            p.wires.append(
                Wire(
                    wid,
                    "tests",
                    P,
                    90.0,
                    90.0,
                    float(rm),
                    (tid, "o1"),
                    (f"rest_{gname}", f"o{i}"),
                    f"Test guide, {d['name']}" + (f", {i}" if len(d["couplers"]) > 1 else ""),
                    "[paper: p.11, test structures on the same chip] [measured: Fig. 1(e), top edge]",
                    wid,
                )
            )
    tm = pl["test_metal"]
    pxy = (X(tm["pad"]["x"]), Y(tm["pad"]["y"]))
    ll, lu = tm["lead_l"], tm["lead_u"]
    p.misc["test_pad"] = {"xy": pxy}
    p.misc["test_leads"] = {
        "tl_1": [
            (X(ll["x"]), g(pxy[1] - ph)),
            (X(ll["x"]), Y(ll["y"])),
            (X(ll["up_x"]), Y(ll["y"])),
            (X(ll["up_x"]), ytop),
        ],
        "tl_2": [
            (X(lu["x"][0]), ytop),
            (X(lu["x"][0]), Y(lu["y"])),
            (X(lu["x"][1]), Y(lu["y"])),
            (X(lu["x"][1]), ytop),
        ],
    }
    p.misc["edge_lines"] = [X(v) for k in ("left", "right") for v in pl["edge_lines"][k]]
    p.misc["window"] = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    return p


NAMES = {"nw": "upper left", "sw": "lower left", "ne": "upper right", "se": "lower right"}
