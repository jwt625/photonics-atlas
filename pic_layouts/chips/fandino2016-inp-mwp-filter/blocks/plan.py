"""Geometry plan in chip um from config/placement.yaml (image px) and config/cells.yaml: device cells with their
placement, route centre lines, metal leads. Read by blocks/assemble.py (layout) and netlist_gen.py (picture boxes).

Device placement: the cell is rotated by `rot` about its origin and moved to `at` (snapped to the 1 nm grid). Port
positions are read from a placed reference (so the routes start and end exactly on the grid points the layout uses).
Crossings are drawn in chip axes (no instance rotation; cells/devices.py crossing). Routes: see the header of
config/placement.yaml for the waypoint grammar; waypoints and facet points are snapped to the 1 nm grid; a route that
ends on a device port takes its end orientation from that port (the end face is built on the port axis). Every corner
whose bend does not fit between its measured neighbours is reduced to fit; the route records the radii requested and
used, and the build logs every reduction. Metal leads: the polyline of pad centre, waypoints and device port with
every corner rounded (cells.yaml trace.corner_radius, reduced to fit, never under 0.525 x the lead width); a jog
shorter than the lead width at the pad centre is inside the pad and left out of the drawn line.
"""

from __future__ import annotations

import functools
import math
from dataclasses import dataclass, field
from typing import Any

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

from ..cells import devices, wg
from ..cells.common import params


@dataclass
class Dev:
    id: str
    block: str
    kind: str
    cell: gf.Component
    rot: float
    at: tuple[float, float]
    ports: dict[str, tuple[float, float, float]] = field(default_factory=dict)
    bbox: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)  # um
    meta: dict[str, Any] = field(default_factory=dict)


@dataclass
class Wire:
    id: str
    block: str
    pts: np.ndarray
    rmin: float
    radii: list[float]  # corner radii used
    nominal: float
    req: list[float] = field(default_factory=list)  # corner radii requested
    sbends: list[float] = field(default_factory=list)  # S-bend minimum radii
    h0: float | None = None  # port orientations of the route ends (None: from the end chords)
    h1: float | None = None


@dataclass
class Trace:
    id: str
    pad: str
    to: str
    pts: list[tuple[float, float]]  # pad centre, waypoints, device port (labels, picture boxes)
    width: float
    rf: bool
    line: np.ndarray = field(default_factory=lambda: np.zeros((0, 2)))  # drawn centre line, corners rounded


@dataclass
class Plan:
    devs: dict[str, Dev]
    wires: list[Wire]
    traces: list[Trace]


def _s() -> float:
    return float(chipcfg.active().scale["um_per_px"])


def _px(x: float, y: float) -> tuple[float, float]:
    """px -> um (frame of scale.yaml)."""
    return chipcfg.active().frame.px_to_um(float(x), float(y))


def _len(px: float) -> float:
    return float(px) * _s()


def _snap(v: float) -> float:
    return round(float(v), 3)


def _place(cell: gf.Component, rot: float, at: tuple[float, float]) -> gf.ComponentReference:
    tmp = gf.Component()
    r = tmp.add_ref(cell)
    if rot:
        r.rotate(rot)
    r.move((at[0], at[1]))
    return r


class _Builder:
    def __init__(self) -> None:
        self.cfg = chipcfg.active().load("placement.yaml")
        self.cells = chipcfg.active().load("cells.yaml")
        self.devs: dict[str, Dev] = {}

    # ---- coordinates -------------------------------------------------------------------------------------------
    def port(self, ref: str) -> tuple[float, float, float]:
        d, p = ref.split(".")
        return self.devs[d].ports[p]

    def coord_px(self, v: Any, axis: int) -> float:
        """A placement coordinate: a number (px) or 'dev.port.x|y' (the port's value, in px)."""
        if isinstance(v, int | float):
            return float(v)
        d, p, a = str(v).split(".")
        x, y, _ = self.devs[d].ports[p]
        fr = chipcfg.active().frame
        X, Y = fr.um_to_px(x, y)
        return X if a == "x" else Y

    def port_ori(self, v: Any) -> float | None:
        """Orientation of the route end at endpoint v: the mated device port's orientation + 180; None for a facet
        point."""
        if isinstance(v, str):
            return (self.port(v)[2] + 180.0) % 360.0
        return None

    def at_um(self, at: list[Any]) -> tuple[float, float]:
        x, y = _px(self.coord_px(at[0], 0), self.coord_px(at[1], 1))
        return _snap(x), _snap(y)

    # ---- devices -----------------------------------------------------------------------------------------------
    def add(self, did: str, block: str, kind: str, cell: gf.Component, rot: float, at: tuple[float, float],
            **meta: Any) -> None:
        r = _place(cell, rot, at)
        ports = {p.name: (float(p.dcenter[0]), float(p.dcenter[1]), float(p.orientation)) for p in r.ports}
        b = r.dbbox()
        self.devs[did] = Dev(did, block, kind, cell, rot, at, ports, (b.left, b.bottom, b.right, b.top), meta)

    def mmi_cell(self, name: str, nw: int, ne: int) -> gf.Component:
        m = self.cells[name]
        return devices.mmi(length=round(_len(m["length_px"]), 3), width=float(m["width"]),
                           port_offset=float(m["port_offset"]), nw=nw, ne=ne)

    def device(self, did: str, d: dict[str, Any]) -> None:
        k, blk = d["kind"], d["block"]
        if k == "mmi":
            self.add(did, blk, k, self.mmi_cell(d["cell"], d["nw"], d["ne"]), float(d.get("rot", 0)),
                     self.at_um(d["at"]))
        elif k == "cpl_ring":
            c = self.cells["cpl_ring"]
            cell = devices.cpl_ring(length=round(_len(c["length_px"]), 3), taper=round(_len(c["taper_px"]), 3),
                                    end_width=float(c["end_width"]), mid_width=float(c["mid_width"]),
                                    port_offset=float(c["port_offset"]))
            self.add(did, blk, k, cell, 0.0, self.at_um(d["at"]), ring=d["ring"])
        elif k == "heater":
            xa, xb = d["x"]
            cell = devices.heater(span=round(_len(xb - xa), 3), side=d["side"])
            self.add(did, blk, k, cell, 0.0, self.at_um([(xa + xb) / 2, d["y"]]))
        elif k == "phase":
            y0, y1 = d["y"]
            cell = devices.phase(length=round(_len(y1 - y0), 3))
            self.add(did, blk, k, cell, -90.0, self.at_um([d["x"], y0]))
        elif k == "laser":
            x0, x1 = d["x"]
            yw = float(d["y_wg"])
            top, bot = d["el_y"]
            btop, bbot = d["bar_y"]
            cell = devices.laser(
                rear=round(-_len(x1 - x0), 3),
                el_y=(round(_len(yw - bot), 3), round(_len(yw - top), 3)),
                sections=tuple((round(_len(a - x1), 3), round(_len(b - x1), 3)) for a, b in d["sections"]),
                land=tuple(round(_len(v - x1), 3) for v in d["land"]),
                bar=(round(_len(yw - bbot), 3), round(_len(yw - btop), 3)),
                strips=tuple((round(_len(a - x1), 3), round(_len(b - x1), 3)) for a, b in d["strips"]),
                links=tuple((round(_len(a - x1), 3), round(_len(b - x1), 3), round(_len(yw - t), 3))
                            for a, b, t in d.get("links", [])),
            )
            self.add(did, blk, k, cell, 0.0, self.at_um([x1, yw]))
        elif k == "pd":
            p = self.cells["pd"]
            cell = devices.pd(length=round(_len(p["length_px"]), 3), contact=round(_len(p["contact_px"]), 3),
                              contact_at=round(_len(d["contact_at"]), 3), e_side=int(d["e_side"]))
            self.add(did, blk, k, cell, float(d.get("rot", 0)), self.at_um(d["at"]))
        elif k == "crossing":
            th = float(d["angle"])
            arm = float(self.cells["crossing"]["arm_length"])
            if abs(th - 90.0) < 1e-9:
                self.add(did, blk, k, devices.crossing(arm=arm, angle=90.0), 0.0, self.at_um(d["at"]))
            else:  # arm A (o1-o3) at th, arm B (o2-o4) at 90 deg, drawn unrotated
                self.add(did, blk, k, devices.crossing(arm=arm, angle=90.0 - th, rot=th), 0.0, self.at_um(d["at"]))
        else:
            raise ValueError(f"{did}: kind {k}")

    def pads(self) -> None:
        pc = self.cells["pad_dc"]
        sx, sy = (round(_len(v), 3) for v in pc["size_px"])
        cell = devices.pad_rect(sx=sx, sy=sy, inset=float(pc["opening_inset"]))
        pr = self.cells["pad_rf"]
        rcell = devices.pad_round(diameter=round(_len(pr["diameter_px"]), 3), inset=float(pr["opening_inset"]))
        P = self.cfg["pads"]
        for row, key in (("top", "t"), ("bottom", "b")):
            for k, x in enumerate(P[row]["x"], start=1):
                self.add(f"pad_{key}{k:02d}", "metal", "pad", cell, 0.0, self.at_um([x, P[row]["y"]]))
        for k, y in enumerate(P["rf"]["y"], start=1):
            self.add(f"pad_rf{k}", "metal", "pad_rf", rcell, 0.0, self.at_um([P["rf"]["x"], y]))

    # ---- routes ------------------------------------------------------------------------------------------------
    def endpoint(self, v: Any) -> np.ndarray:
        if isinstance(v, str):
            x, y, _ = self.port(v)
            return np.array([x, y])
        x, y = _px(float(v[0]), float(v[1]))
        return np.array([_snap(x), _snap(y)])

    def _num(self, v: Any, axis: int) -> float | None:
        if v in ("=", ">"):
            return None
        return _px(float(v), 0.0)[0] if axis == 0 else _px(0.0, float(v))[1]

    def resolve(self, start: np.ndarray, end: np.ndarray, pts: list[Any]) -> list[tuple[str, Any]]:
        """Waypoints -> [(op, data)]: ('pt', ([x, y], arc radius or None)) or ('s', (axis, [x, y])); snapped to 1 nm."""
        items: list[list[Any]] = []
        arcs: list[float | None] = []
        for it in pts:
            arcs.append(float(it[2]) if isinstance(it, list) and len(it) == 3 and it[0] not in ("sh", "sv", "ray_y")
                        else None)
            if arcs[-1] is not None:
                it = it[:2]
            if isinstance(it, list) and it and it[0] in ("sh", "sv"):
                ax = it[0][1]
                if len(it) == 1:
                    items.append(["s", ax, ">", ">", True])
                else:
                    items.append(["s", ax, it[1], it[2], False])
            elif isinstance(it, list) and it and it[0] == "ray_y":
                items.append(["ray", it[1], it[2]])
            else:
                items.append(["pt", it[0], it[1]])
        # numeric conversion; None = to resolve
        vals: list[list[float | None]] = []
        for it in items:
            if it[0] == "ray":
                vals.append([None, self._num(it[2], 1)])
            else:
                vals.append([self._num(it[-3] if it[0] == "s" else it[1], 0),
                             self._num(it[-2] if it[0] == "s" else it[2], 1)])
        raw = [(it[-3], it[-2]) if it[0] == "s" else ((None, it[2]) if it[0] == "ray" else (it[1], it[2]))
               for it in items]
        prev = start.copy()
        for i, it in enumerate(items):  # forward: "=" and rays
            for a in (0, 1):
                if raw[i][a] == "=":
                    vals[i][a] = float(prev[a])
            if it[0] == "ray":
                x, y, ori = self.port(it[1])
                yy = vals[i][1]
                t = (yy - y) / math.sin(math.radians(ori))
                vals[i][0] = x + t * math.cos(math.radians(ori))
            if vals[i][0] is not None and vals[i][1] is not None:
                prev = np.array(vals[i], float)
            else:
                prev = np.array([vals[i][0] if vals[i][0] is not None else prev[0],
                                 vals[i][1] if vals[i][1] is not None else prev[1]])
        nxt = end.copy()
        for i in range(len(items) - 1, -1, -1):  # backward: ">"
            for a in (0, 1):
                if raw[i][a] == ">":
                    vals[i][a] = float(nxt[a])
            nxt = np.array(vals[i], float)
        out: list[tuple[str, Any]] = []
        for it, v, ra in zip(items, vals, arcs, strict=True):
            q = np.array([_snap(v[0]), _snap(v[1])], float)
            if it[0] == "s":
                out.append(("s", (it[1], q)))
            else:
                out.append(("pt", (q, ra)))
        return out

    def route(self, rid: str, r: dict[str, Any]) -> Wire:
        R0 = float(r.get("r", self.cells["xsection"]["bend_radius"]))
        start, end = self.endpoint(r["from"]), self.endpoint(r["to"])
        if "ring" in r:
            return self.ring(rid, r, start, end)
        ops = self.resolve(start, end, r.get("pts") or [])
        pe = float(self.cells["xsection"]["euler_p"])
        pieces: list[np.ndarray] = []
        radii: list[float] = []
        req: list[float] = []
        sb: list[float] = []
        rmin = math.inf
        poly: list[np.ndarray] = [start]
        prad: list[float] = [R0]  # corner radius per point (ends unused)
        pp: list[float] = [pe]  # bend p per point: 0 = circular arc (measured), else the Euler fraction

        def flush() -> None:
            nonlocal rmin
            if len(poly) >= 2:
                P, rq, used = wg.corners(poly, prad, pp)
                pieces.append(P)
                radii.extend(used)
                req.extend(rq)
                if used:
                    rmin = min(rmin, min(used))

        for op, v in ops:
            if op == "pt":
                q, ra = v
                poly.append(q)
                prad.append(R0 if ra is None else ra)
                pp.append(pe if ra is None else 0.0)
            else:
                ax, tgt = v
                flush()
                Q, rq = wg.sbend(poly[-1], tgt, ax)
                pieces.append(Q)
                rmin = min(rmin, rq)
                if math.isfinite(rq):
                    sb.append(rq)
                poly[:], prad[:], pp[:] = [tgt], [R0], [pe]
        if np.hypot(*(poly[-1] - end)) > 1e-9:
            poly.append(end)
            prad.append(R0)
            pp.append(pe)
        flush()
        if not pieces:
            pieces = [np.vstack([start, end])]
        P = wg.join(pieces)
        return Wire(rid, r["block"], P, rmin, radii, R0, req, sb, self.port_ori(r["from"]), self.port_ori(r["to"]))

    def ring(self, rid: str, r: dict[str, Any], A: np.ndarray, B: np.ndarray) -> Wire:
        D2 = abs(B[1] - A[1]) / 2  # vertex offset = half the turn's diameter
        R = D2 - 0.01  # arc radius 10 nm under it: a 10 nm straight stub at each end keeps the end faces on the port axis
        if r["ring"] == "east":
            pts = [A, A + [D2, 0], np.array([A[0] + D2, B[1]]), B]
        else:
            pts = [A, np.array([B[0] - D2, A[1]]), np.array([B[0] - D2, B[1]]), B]
        P, rq, used = wg.corners(pts, R, p=0.0)
        if any(abs(u - R) > 1e-9 * R for u in used):
            raise ValueError(f"{rid}: racetrack turn does not fit")
        return Wire(rid, r["block"], P, R, used, R, rq, [], self.port_ori(r["from"]), self.port_ori(r["to"]))

    # ---- traces ------------------------------------------------------------------------------------------------
    def trace(self, tid: str, t: dict[str, Any]) -> Trace:
        pad = self.devs[t["pad"]].ports["e1"]
        start = np.array(pad[:2])
        end = self.endpoint(t["to"])
        ops = self.resolve(start, end, t.get("pts") or [])
        pts = [tuple(start)] + [tuple(v[0]) for _, v in ops] + [tuple(end)]
        tr = self.cells["trace"]
        w = float(tr["rf_width"] if t.get("rf") else tr["lead_width"])
        drawn = list(pts)
        while len(drawn) > 2 and math.dist(drawn[0], drawn[1]) < w:  # a jog inside the pad: start the line after it
            drawn.pop(0)
        try:
            line, _, _ = wg.corners(drawn, float(tr["corner_radius"]), p=0.0, min_radius=0.525 * w,
                                    step_deg=float(tr["step_deg"]))
        except ValueError as e:
            raise ValueError(f"{tid}: {e}") from None
        return Trace(tid, t["pad"], t["to"], [(float(x), float(y)) for x, y in pts], w, bool(t.get("rf")),
                     np.asarray(line, float))


@functools.lru_cache(maxsize=1)
def _plan_cached(key: str) -> Plan:
    b = _Builder()
    for did, d in b.cfg["devices"].items():
        b.device(did, d)
    b.pads()
    wires = [b.route(rid, r) for rid, r in b.cfg["routes"].items()]
    traces = [b.trace(tid, t) for tid, t in b.cfg["traces"].items()]
    return Plan(b.devs, wires, traces)


def plan() -> Plan:
    return _plan_cached(str(chipcfg.active().chip_dir))


def facets() -> dict[str, tuple[float, float]]:
    return {k: tuple(v) for k, v in chipcfg.active().load("placement.yaml")["facets"].items()}


def xsection() -> dict[str, Any]:
    return params("xsection")
