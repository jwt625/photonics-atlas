"""Placement plan: pure geometry from config/placement.yaml (image px, measured) and config/cells.yaml (um), shared by
build.py and netlist_gen.py. No gdsfactory cells here; everything is in GDS um through the chip frame (geom).

Broadcast and select (paper p.2 Sec. II, Fig. 1 and Fig. 2). Per input, right to left on the die: facet, booster SOA,
a tree of 1 x 2 MMIs, the gate SOAs, the shuffle (guides that cross each other), and per output a full 8 x 1 tree of
1 x 2 MMIs and the facet. Every guide is a `link` between two device ports with measured waypoints:
  - a slanted segment between two parallel straights is one S-bend of two arcs (unless both its waypoints carry a radius),
    every other corner a circular arc;
  - gate SOAs sit on a horizontal run of their link;
  - where two links intersect a crossing device is placed (both must be straight over its arms), and each link is cut
    at its devices into pieces (one GDS route cell each), so every piece ends at a device port.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from functools import lru_cache

import numpy as np

from pic_layouts.harness import chipcfg, geom

from ..cells import wg
from ..cells.common import params

INPUTS = tuple(f"i{k}" for k in range(1, 9))
OUTPUTS = tuple(f"o{k}" for k in range(1, 9))
Pt = tuple[float, float]


@dataclass
class Dev:
    id: str
    kind: str  # mmi | soa | crossing | pad
    block: str  # top-level block cell
    xy: Pt
    rot: int = 0
    length: float = 0.0
    angles: Pt = (0.0, 90.0)  # crossing
    land: tuple[str, float] = ("w", 0.0)  # soa: where the lead arrives
    metal_w: float = 0.0  # soa: contact metal beyond the west end of the section, um
    ports: dict[str, tuple[Pt, float]] = field(default_factory=dict)  # name -> (um, outward orientation deg)
    bbox: tuple[float, float, float, float] = (0, 0, 0, 0)
    role: str = ""  # netlist wording: split | comb | boost | gate | idle | cross | pad
    link: str = ""


@dataclass
class Wire:
    id: str
    block: str
    link: str
    pts: np.ndarray
    rmin: float
    a: tuple[str, str] | None  # device port at the start, None = facet or open end
    b: tuple[str, str] | None
    h0: float  # port orientations (outward)
    h1: float
    family: str = "wg"  # wg (radii at or above the platform minimum) | tight (named in cells.yaml tight_bends)


@dataclass
class Lead:
    id: str
    net: str
    pts: list[Pt]
    pad: str
    soa: str


@dataclass
class Link:
    id: str
    a: tuple[str, str] | None
    b: tuple[str, str] | None
    P: np.ndarray
    ranges: list[tuple[float, float, float]]  # (s0, s1, radius) of every bend
    h0: float
    h1: float
    soa: str | None = None
    crossings: list[str] = field(default_factory=list)
    pieces: list[str] = field(default_factory=list)


@dataclass
class Plan:
    devs: dict[str, Dev]
    wires: list[Wire]
    leads: list[Lead]
    links: dict[str, Link]


def X(px: float) -> float:
    return round(float(geom.px_to_um(px, 0.0)[0]), 3)


def Y(py: float) -> float:
    return round(float(geom.px_to_um(0.0, py)[1]), 3)


def block_of(link: str) -> str:
    """Top-level block of a link: splitter tree links b_i3 / in_i3 / s3_*, combiner fans c5_*, all else the fabric."""
    if link[:2] in ("b_", "in"):
        return f"split{link[-1]}"
    if link[0] == "s":
        return f"split{link[1]}"
    if link[0] == "c":
        return f"comb{link[1]}"
    return "fabric"


def _mmi(id_: str, block: str, x: float, y: float, west: bool, role: str) -> Dev:
    """west: the port pair faces west (splitter, light runs west); else east (combiner)."""
    m = params("mmi1x2")
    L, W, d = float(m["length"]), float(m["width"]), float(m["port_offset"])
    s = -1 if west else 1
    o = {True: 0.0, False: 180.0}
    ports = {
        "o1": ((x - s * L / 2, y), o[west]),
        "o2": ((x + s * L / 2, y + s * d), o[not west]),
        "o3": ((x + s * L / 2, y - s * d), o[not west]),
    }
    return Dev(
        id_,
        "mmi",
        block,
        (x, y),
        180 if west else 0,
        ports=ports,
        role=role,
        bbox=(x - L / 2, y - W / 2, x + L / 2, y + W / 2),
    )


def _soa(id_: str, block: str, x: float, y: float, length: float, role: str) -> Dev:
    we = float(params("soa")["electrode_width"])
    return Dev(
        id_,
        "soa",
        block,
        (x, y),
        length=length,
        role=role,
        ports={"o1": ((x - length / 2, y), 180.0), "o2": ((x + length / 2, y), 0.0)},
        bbox=(x - length / 2, y - we / 2, x + length / 2, y + we / 2),
    )


class PathBuilder:
    def __init__(self) -> None:
        self.parts: list[np.ndarray] = []
        self.ranges: list[tuple[float, float, float]] = []
        self.s = 0.0

    def add(self, Q: np.ndarray, radius: float | None) -> None:
        """radius: of the whole part; None = read the bends off a corner polyline (caller records them)."""
        n = float(wg.arclength(Q)[-1])
        if radius is not None and math.isfinite(radius):
            self.ranges.append((self.s, self.s + n, radius))
        self.parts.append(Q)
        self.s += n


def _parallel(a: np.ndarray, b: np.ndarray) -> bool:
    return float(np.dot(a, b)) > 1 - 1e-9


def _axis(v: np.ndarray) -> str | None:
    return "h" if abs(v[1]) < 1e-9 else "v" if abs(v[0]) < 1e-9 else None


def centre_line(
    pts: list[Pt], radii: list[float | None], h0: float | None, h1: float | None
) -> tuple[np.ndarray, list[tuple[float, float, float]]]:
    """Waypoints (um) -> centre line and bend ranges. h0: heading at the start, h1: heading at the end (deg), None =
    free end. See the module docstring for the segment rules."""
    xs = params("xsection")
    R0, pc = float(xs["bend_radius"]), float(xs["corner_p"])
    if pc:
        raise ValueError("cells.yaml xsection.corner_p: only circular corners (0) are supported here")
    P = [np.array(p, float) for p in pts]
    u = []
    for a, b in zip(P[:-1], P[1:], strict=True):
        d = b - a
        n = float(np.hypot(*d))
        if n < 1e-9:
            raise ValueError(f"repeated waypoint {a}")
        u.append(d / n)

    def unit(h: float | None) -> np.ndarray | None:
        return (
            None
            if h is None
            else np.array([round(math.cos(math.radians(h)), 12), round(math.sin(math.radians(h)), 12)])
        )

    prev = [unit(h0)] + u[:-1]
    nxt = u[1:] + [unit(h1)]
    pb = PathBuilder()
    chunk: list[int] = [0]

    def flush() -> None:
        """Corner polyline of the open chunk: circular arcs, with the arc-length range and radius of each."""
        nonlocal chunk
        if len(chunk) >= 2:
            Q, _req, used = wg.corners(
                [tuple(P[i]) for i in chunk], [radii[i] or R0 for i in chunk], pc, float(xs["min_fit_radius"])
            )
            s, it, prev_t = pb.s, iter(used), 0.0
            for i0, i1 in zip(chunk[:-1], chunk[1:], strict=True):
                th = 0.0
                if i1 != chunk[-1]:
                    th = math.acos(max(-1.0, min(1.0, float(np.dot(u[i0], u[i1])))))
                r = next(it) if th > 1e-9 else 0.0
                t = r * math.tan(th / 2)
                s += float(np.hypot(*(P[i1] - P[i0]))) - prev_t - t
                if r:
                    pb.ranges.append((s, s + r * th, r))
                    s += r * th
                prev_t = t
            pb.add(Q, None)
        chunk = []

    for k in range(len(u)):
        a, b = prev[k], nxt[k]
        slant = _axis(u[k]) is None
        keep = radii[k] is not None and radii[k + 1] is not None
        if slant and not keep and a is not None and b is not None and _axis(a) and _parallel(a, b):
            flush()
            Q, r = wg.sbend(tuple(P[k]), tuple(P[k + 1]), _axis(a) or "h")
            pb.add(np.asarray(Q), r)
            chunk = [k + 1]
        else:
            if not chunk:
                chunk = [k]
            chunk.append(k + 1)
    flush()
    return wg.join(pb.parts), sorted(pb.ranges)


def _rmin(ln: Link, s0: float, s1: float) -> float:
    r = [rad for a, b, rad in ln.ranges if a < s1 - 1e-3 and b > s0 + 1e-3]
    return min(r) if r else math.inf


def s_of(P: np.ndarray, xy: Pt, tol: float = 2e-3) -> float:
    a, b = P[:-1], P[1:]
    ab = b - a
    q = np.asarray(xy, float)
    t = np.clip(((q - a) * ab).sum(1) / np.maximum((ab * ab).sum(1), 1e-18), 0, 1)
    dd = np.hypot(*(a + t[:, None] * ab - q).T)
    k = int(np.argmin(dd))
    if dd[k] > tol:
        raise ValueError(f"point {xy} is {dd[k]:.4f} um off the centre line")
    return float(wg.arclength(P)[k] + t[k] * np.hypot(*ab[k]))


def _intersections(A: np.ndarray, B: np.ndarray) -> list[tuple[Pt, float, float]]:
    """Intersection points of two polylines with the arc length on each."""
    if (
        A[:, 0].max() < B[:, 0].min()
        or B[:, 0].max() < A[:, 0].min()
        or A[:, 1].max() < B[:, 1].min()
        or B[:, 1].max() < A[:, 1].min()
    ):
        return []

    def near(U: np.ndarray, V: np.ndarray) -> np.ndarray:
        """Segments of U whose box meets the box around V."""
        lo, hi = np.minimum(U[:-1], U[1:]), np.maximum(U[:-1], U[1:])
        return np.nonzero(((hi >= V.min(axis=0) - 1e-3) & (lo <= V.max(axis=0) + 1e-3)).all(axis=1))[0]

    ka, kb = near(A, B), near(B, A)
    p, r = A[:-1][ka], np.diff(A, axis=0)[ka]
    q, s = B[:-1][kb], np.diff(B, axis=0)[kb]
    rxs = r[:, None, 0] * s[None, :, 1] - r[:, None, 1] * s[None, :, 0]
    qp = q[None, :, :] - p[:, None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (qp[..., 0] * s[None, :, 1] - qp[..., 1] * s[None, :, 0]) / rxs
        v = (qp[..., 0] * r[:, None, 1] - qp[..., 1] * r[:, None, 0]) / rxs
    ok = (np.abs(rxs) > 1e-12) & (t >= 0) & (t < 1) & (v >= 0) & (v < 1)
    sa, sb = wg.arclength(A)[:-1][ka], wg.arclength(B)[:-1][kb]
    out = []
    for i, j in zip(*np.nonzero(ok), strict=True):
        out.append(
            (
                tuple(p[i] + t[i, j] * r[i]),
                float(sa[i] + t[i, j] * np.hypot(*r[i])),
                float(sb[j] + v[i, j] * np.hypot(*s[j])),
            )
        )
    return out


def _straight_heading(P: np.ndarray, s: float, half: float) -> float | None:
    """Heading (deg) of the path around arc length s if it is straight over +-half, else None."""
    sl = wg.arclength(P)
    k = np.nonzero((sl[:-1] < s + half) & (sl[1:] > s - half) & (np.diff(sl) > 1e-6))[0]
    d = np.diff(P, axis=0)[k]
    a = np.degrees(np.arctan2(d[:, 1], d[:, 0]))
    w = np.hypot(*d.T)
    big = a[w > 0.05]
    if len(big) == 0 or np.ptp(big) > 0.02:
        return None
    h = float(big[0]) % 360
    return round(h / 90) * 90 % 360 if abs(h - round(h / 90) * 90) < 0.02 else round(h, 6)


@lru_cache(maxsize=1)
def _plan_cached(key: str) -> Plan:
    return _build_plan()


def plan() -> Plan:
    return _plan_cached(f"{chipcfg.active().chip_dir}:{id(chipcfg.active())}")


def _build_plan() -> Plan:
    pl = chipcfg.active().load("placement.yaml")
    devs: dict[str, Dev] = {}
    links: dict[str, Link] = {}
    errors: list[str] = []

    def add(dv: Dev) -> Dev:
        if dv.id in devs:
            raise ValueError(f"duplicate device {dv.id}")
        devs[dv.id] = dv
        return dv

    def port(ref: str) -> tuple[str, str]:
        d, p = ref.split(".")
        if p in ("u", "l"):
            ys = {k: devs[d].ports[k][0][1] for k in ("o2", "o3")}
            p = max(ys, key=ys.get) if p == "u" else min(ys, key=ys.get)
        return d, p

    # ---- devices -------------------------------------------------------------------------------------------------
    for sp, m in pl["splitters"].items():
        for k, (x, y) in m.items():
            # a last-stage MMI that sits west of the gate column, in the middle of the shuffle, belongs to the fabric
            add(
                _mmi(f"{sp}_{k}", "fabric" if x < float(pl["facet"]["shuffle_east"]) else sp, X(x), Y(y), True, "split")
            )
    for i, b in pl["boosters"].items():
        dv = add(_soa(f"split{i[1]}_boost", f"split{i[1]}", X(sum(b["x"]) / 2), Y(b["y"]), float(b["um"]), "boost"))
        if "metal_w" in b:
            dv.metal_w = round(dv.bbox[0] - X(b["metal_w"]), 3)
            dv.bbox = (X(b["metal_w"]), *dv.bbox[1:])
    cp = pl["combiner_pitch"]
    for o, c in pl["combiners"].items():
        blk = f"comb{o[1]}"
        r, (x1, x2, x3) = float(c["row"]), c["mmi_x"]
        add(_mmi(f"{blk}_m1", blk, X(x1), Y(r), False, "comb"))
        for t, s in (("a", -1), ("b", 1)):
            add(_mmi(f"{blk}_m2{t}", blk, X(x2), Y(r + s * cp["stage2"]), False, "comb"))
        for t, s in (("a", -3), ("b", -1), ("c", 1), ("d", 3)):
            add(_mmi(f"{blk}_m3{t}", blk, X(x3), Y(r + s * cp["stage3"]), False, "comb"))

    # ---- links ---------------------------------------------------------------------------------------------------
    def make(lid: str, a: str | Pt, via: list, b: str | Pt) -> Link:
        pa = port(a) if isinstance(a, str) else None
        pb = port(b) if isinstance(b, str) else None
        p0 = devs[pa[0]].ports[pa[1]][0] if pa else (X(a[0]), Y(a[1]))
        p1 = devs[pb[0]].ports[pb[1]][0] if pb else (X(b[0]), Y(b[1]))
        pts = [p0] + [(X(v[0]), Y(v[1])) for v in via] + [p1]
        rad: list[float | None] = [None] + [float(v[2]) if len(v) > 2 else None for v in via] + [None]
        near = geom.len_px_to_um(1.2)
        if len(pts) > 2:  # a corner right after / before a port takes the port's row
            if pa and abs(pts[1][0] - pts[2][0]) < 1e-9 and abs(pts[1][1] - p0[1]) < near:
                pts[1] = (pts[1][0], p0[1])
            if pb and abs(pts[-2][0] - pts[-3][0]) < 1e-9 and abs(pts[-2][1] - p1[1]) < near:
                pts[-2] = (pts[-2][0], p1[1])
        h0 = devs[pa[0]].ports[pa[1]][1] if pa else None
        h1 = (devs[pb[0]].ports[pb[1]][1] + 180) % 360 if pb else None
        try:
            P, rng = centre_line(pts, rad, h0, h1)
        except ValueError as e:
            raise ValueError(f"link {lid}: {e}") from None

        def hd(q0: np.ndarray, q1: np.ndarray) -> float:
            h = math.degrees(math.atan2(q1[1] - q0[1], q1[0] - q0[0])) % 360
            return round(h / 90) * 90 % 360 if abs(h - round(h / 90) * 90) < 0.5 else h

        ln = Link(lid, pa, pb, P, rng, hd(P[0], P[1]) if h0 is None else h0, hd(P[-2], P[-1]) if h1 is None else h1)
        links[lid] = ln
        return ln

    fx = pl["facet"]
    for i, b in pl["boosters"].items():
        dv = devs[f"split{i[1]}_boost"]
        xe = b["x"][1] + geom.len_um_to_px(dv.length) * 0.5 - (b["x"][1] - b["x"][0]) * 0.5
        make(f"in_{i}", (fx["east"], b["facet_y"]), [[xe + 8, b["y"]]], f"{dv.id}.o2").h0 = 180.0  # end face = die edge
    for o, c in pl["combiners"].items():
        n, r = o[1], float(c["row"])
        make(
            f"c{n}_out",
            f"comb{n}_m1.o1",
            [[fx["step"][0], r], [fx["step"][1], c["facet"]]] if abs(c["facet"] - r) > 0.05 else [],
            (fx["west"], c["facet"]),
        )
        for t, p in (("a", "u"), ("b", "l")):
            make(f"c{n}_f{t}", f"comb{n}_m2{t}.o1", [], f"comb{n}_m1.{p}")
        for t, u, p in (("a", "a", "u"), ("b", "a", "l"), ("c", "b", "u"), ("d", "b", "l")):
            make(f"c{n}_g{t}", f"comb{n}_m3{t}.o1", [], f"comb{n}_m2{u}.{p}")
    soa_on: dict[str, str] = {}
    for lid, q in pl["links"].items():
        ln = make(lid, q["from"], q["via"], q["to"])
        if "soa" in q:
            s = q["soa"]
            soa_on[lid] = add(_soa(f"{lid}_soa", "fabric", X(s["cx"]), Y(s["y"]), float(s["um"]), "gate")).id
            ln.soa = soa_on[lid]
    for gid, g in pl["idle_gates"].items():
        dv = add(_soa(f"{gid}_soa", "fabric", X(g["cx"]), Y(g["y"]), float(g["um"]), "idle"))
        make(f"{gid}_stub", f"{dv.id}.o2", [], (float(g["stub"]), float(g["y"])))
        make(f"{gid}_weststub", f"{dv.id}.o1", [], (float(g["west_stub"]), float(g["y"])))

    # ---- crossings -----------------------------------------------------------------------------------------------
    arm = float(params("crossing")["arm_length"])
    items: dict[str, list[tuple[float, float, str, str, str]]] = {k: [] for k in links}
    ids = list(links)
    for lid, sid in soa_on.items():
        dv = devs[sid]
        try:
            s = s_of(links[lid].P, dv.xy)
        except ValueError as e:
            errors.append(f"{sid}: {e}")
            continue
        if _straight_heading(links[lid].P, s, dv.length / 2) is None:
            errors.append(f"{sid}: the guide bends inside the {dv.length:g} um of the SOA section")
        items[lid].append((s - dv.length / 2, s + dv.length / 2, sid, "o2", "o1"))  # gates are entered from the east
    for ia, la in enumerate(ids):
        for lb in ids[ia + 1 :]:
            for n, (xy, sa, sb) in enumerate(_intersections(links[la].P, links[lb].P)):
                xy = (round(xy[0], 3), round(xy[1], 3))
                ha = _straight_heading(links[la].P, sa, arm / 2)
                hb = _straight_heading(links[lb].P, sb, arm / 2)
                px = tuple(round(float(v), 1) for v in geom.um_to_px(*xy))
                if ha is None or hb is None:
                    errors.append(
                        f"{la} x {lb} at px {px}: "
                        + " and ".join(t for t, h in ((la, ha), (lb, hb)) if h is None)
                        + " not straight"
                    )
                    continue
                cut = abs(math.sin(math.radians(ha - hb)))
                if cut < math.sin(math.radians(float(params("crossing")["min_angle"]))) - 1e-9:
                    errors.append(f"{la} x {lb} at px {px}: angle {math.degrees(math.asin(cut)):.0f} deg")
                    continue
                xid = f"x_{la}_{lb}" + (f"_{n + 1}" if n else "")
                # one cell per angle pair: both angles in 0-180 deg, the flatter guide on o1-o3; a guide that runs
                # against its angle enters at the far port
                na, nb = (0.0 if abs(h % 180 - 180) < 1e-6 else h % 180 for h in (ha, hb))
                pa, pb = (("o1", "o3"), ("o2", "o4")) if na <= nb else (("o2", "o4"), ("o1", "o3"))
                d = add(Dev(xid, "crossing", "fabric", xy, angles=(min(na, nb), max(na, nb)), role="cross"))
                for (pi, po), h in ((pa, na), (pb, nb)):
                    t = math.radians(h)
                    e = (arm / 2 * math.cos(t), arm / 2 * math.sin(t))
                    d.ports[pi] = ((xy[0] - e[0], xy[1] - e[1]), (h + 180) % 360)
                    d.ports[po] = ((xy[0] + e[0], xy[1] + e[1]), h % 360)
                xsv, ysv = [p[0][0] for p in d.ports.values()], [p[0][1] for p in d.ports.values()]
                d.bbox = (min(xsv), min(ysv), max(xsv), max(ysv))
                for lk, s, pp, h in ((la, sa, pa, ha), (lb, sb, pb, hb)):
                    fwd = h % 360 < 180 - 1e-6 or h % 360 > 360 - 1e-6
                    items[lk].append((s - arm / 2, s + arm / 2, xid, *(pp if fwd else pp[::-1])))
                links[la].crossings.append(xid)
                links[lb].crossings.append(xid)

    # ---- pieces --------------------------------------------------------------------------------------------------
    wires: list[Wire] = []
    R0 = float(params("xsection")["bend_radius"])
    tight = {k: float(v["radius"]) for k, v in params("tight_bends").items()}
    for lid, ln in links.items():
        blk = block_of(lid)
        s_end = float(wg.arclength(ln.P)[-1])
        cur, cur_p = 0.0, ln.a
        seq = sorted(items[lid]) + [(s_end, s_end, "", "", "")]
        for s0, s1, dev, pin, pout in seq:
            end_p = (dev, pin) if dev else ln.b
            if s0 - cur < 0.5 and not (not dev and cur >= s_end - 1e-6):
                errors.append(f"{lid}: {dev or 'end'} starts {s0 - cur:.2f} um after {cur_p}")
                cur, cur_p = s1, ((dev, pout) if dev else None)
                continue
            Q = wg.cut(ln.P, cur, s0)
            if cur_p:
                Q[0] = devs[cur_p[0]].ports[cur_p[1]][0]
            if end_p:
                Q[-1] = devs[end_p[0]].ports[end_p[1]][0]
            h0 = devs[cur_p[0]].ports[cur_p[1]][1] + 180 if cur_p else ln.h0 + 180
            h1 = devs[end_p[0]].ports[end_p[1]][1] + 180 if end_p else ln.h1
            r = _rmin(ln, cur, s0)
            ends = [devs[e[0]].block for e in (cur_p, end_p) if e]  # a piece between two crossings sits with them
            wb = blk if blk in ends or not ends else ends[0]
            wid = f"{lid}_w{len(ln.pieces) + 1}"
            fam = "tight" if wid in tight else "wg"
            if r < tight.get(wid, R0) * (1 - 1e-6):
                errors.append(f"{wid}: bend of {r:.1f} um, below the {tight.get(wid, R0):.1f} um allowed for it")
            if wid in tight and r >= R0 * (1 - 1e-6):
                errors.append(f"{wid}: listed in tight_bends but no bend under {R0:.0f} um")
            wires.append(Wire(wid, wb, lid, Q, r, cur_p, end_p, h0 % 360, h1 % 360, fam))
            ln.pieces.append(wires[-1].id)
            cur, cur_p = s1, ((dev, pout) if dev else None)
    if errors:
        raise ValueError(f"{len(errors)} placement errors:\n  " + "\n  ".join(errors))

    gone = set(tight) - {w.id for w in wires}
    if gone:
        raise ValueError(f"tight_bends names unknown route pieces: {sorted(gone)}")

    # ---- pads and leads ------------------------------------------------------------------------------------------
    size = float(params("pad")["size"])
    for row, q in pl["pads"].items():
        for x in q["x"]:
            pid = f"pad_{row[0]}{int(x)}"
            xy = (X(x), Y(q["y"]))
            add(
                Dev(
                    pid,
                    "pad",
                    "metal",
                    xy,
                    role="pad",
                    ports={"e1": (xy, 90.0)},
                    bbox=(xy[0] - size / 2, xy[1] - size / 2, xy[0] + size / 2, xy[1] + size / 2),
                )
            )
    free = {f"pad_{k}" for k in pl["pads_without_lead"]}
    leads: list[Lead] = []
    we = float(params("soa")["electrode_width"])
    for name, q in pl["leads"].items():
        sid = f"split{name[1]}_boost" if name[0] == "b" else f"{name}_soa"
        sv, pd = devs[sid], devs[f"pad_{q['pad']}"]
        pts = [pd.xy] + [(X(a), Y(b)) for a, b in q["via"]]
        if len(pts) > 1 and abs(pts[1][0] - pts[0][0]) > 1e-9 and abs(pts[1][1] - pts[0][1]) > 1e-9:
            pts.insert(1, (pts[1][0], pts[0][1]))  # a lead that leaves the pad a little off its centre
        y, e = sv.xy[1], q["end"]
        if e in ("w", "e"):
            end = sv.ports["o1" if e == "w" else "o2"][0]
            sv.land = (e, 0.0)
            sv.ports["e1"] = (end, 180.0 if e == "w" else 0.0)
            tip = (X(q["beyond"]), y) if "beyond" in q else (end[0] + (we / 2 if e == "w" else -we / 2), y)
        else:
            tip = (pts[-1][0], y)
            sv.land = (e, round(tip[0] - sv.xy[0], 3))
            sv.ports["e1"] = ((tip[0], y + (we / 2 if e == "n" else -we / 2)), 90.0 if e == "n" else 270.0)
        pts.append(tip)
        clean = [pts[0]]
        for p in pts[1:]:
            if math.hypot(p[0] - clean[-1][0], p[1] - clean[-1][1]) > 1e-6:
                clean.append(p)
        leads.append(Lead(f"lead_{name}", name, clean, pd.id, sid))
    bare = {d.id for d in devs.values() if d.kind == "pad"} - {t.pad for t in leads}
    if bare != free:
        raise ValueError(f"pads without a lead {sorted(bare)}, placement.yaml pads_without_lead says {sorted(free)}")
    if {t.soa for t in leads} != {d.id for d in devs.values() if d.kind == "soa"}:
        raise ValueError("an SOA has no lead")
    return Plan(devs, wires, leads, links)
