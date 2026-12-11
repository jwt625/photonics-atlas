"""Placement plan: pure geometry from config/placement.yaml (image px, measured) and config/cells.yaml (um), shared
by build.py and netlist_gen.py. No gdsfactory cells here; everything is in GDS um through the chip frame (geom).

Switch fabric (broadcast and select, paper p.3 Sec. II, Fig. 2): per input a 2 x 2 MMI (split1) feeding two 2 x 2
MMIs (split2) whose four west ports start four split rows; each row runs west to its vertical lane (bundle per
input, outer lane = top row = output 4), down the lane, east along a combiner row into the combiner MMIs (comb2 ->
comb1) of its output. Shuffle crossings sit where a combiner row meets a lane of another input still running down.
Every lateral offset (MMI fan-outs, rows into the MMI ports) is one Euler S-bend; corners are circular arcs of the
measured radius (cells/wg.py). Devices sit inline on straight runs; the centre line of each path is cut at the
device faces into route pieces (one GDS instance each), so every piece ends at a device port.

Port use [measured: termination stubs above the unused port on the picture]: every switch MMI uses its lower east
port (o4) and leaves o3 open; split1 / comb1 are placed so that o4 sits on the facet row (the measured band centres
agree within 2-4 px, under the picture's resolution).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from functools import lru_cache

import numpy as np

from pic_layouts.harness import chipcfg, geom

from ..cells import wg
from ..cells.common import params

INPUTS = ("i1", "i2", "i3", "i4")
OUTPUTS = ("o1", "o2", "o3", "o4")


EC_REASON = (
    "edge couplers on the east facet are stated (p.3), plan view not described; on the picture each facet"
    " row widens from 6-8 px FWHM (x 714-744 px) to 12-13 px FWHM over the last 15-35 px before the facet"
    " (rows o2, o3, i3; two independent readings), i.e. about 35 um wide and 45-100 um long; the taper "
    "shape and tip are not resolved, so the coupler is withheld and the waveguide is drawn to the facet"
)


@dataclass
class Dev:
    id: str
    kind: str  # mmi | soa | crossing | pad | comb
    block: str
    xy: tuple[float, float]  # um, cell origin
    length: float = 0.0  # soa length (um)
    size: tuple[float, float] = (0.0, 0.0)  # pad size (um)
    ports: dict[str, tuple[float, float]] = field(default_factory=dict)  # um, absolute
    bbox: tuple[float, float, float, float] = (0, 0, 0, 0)  # um, absolute
    src: str = ""
    name: str = ""
    land: tuple[str, float] = ("w", 0.0)  # soa: where the pad trace lands (side, x offset from the centre, um)


@dataclass
class Wire:
    id: str
    block: str
    pts: np.ndarray  # um centre line
    rmin: float
    a: tuple[str, str] | None  # (device id, port) at the start, None = facet / open
    b: tuple[str, str] | None
    src: str = ""
    name: str = ""
    family: str = "route"  # route (corners at the bend radius only) | fan (S-bends / tight corners) | loop | comb

    @property
    def cell(self) -> str:
        return f"{self.family}_{self.id}"


@dataclass
class Trace:
    id: str
    net: str
    pts: list[tuple[float, float]]
    pad: str
    soa: str


@dataclass
class Plan:
    devs: dict[str, Dev]
    wires: list[Wire]
    traces: list[Trace]
    paths: dict[str, dict]  # switch path -> {soa, crossings: [...], pieces: [...]}
    withheld: list[dict]


def _pl() -> dict:
    return chipcfg.active().load("placement.yaml")


def X(px: float) -> float:
    return float(geom.px_to_um(px, 0.0)[0])


def Y(py: float) -> float:
    return float(geom.px_to_um(0.0, py)[1])


def lu(px: float) -> float:
    return float(geom.len_px_to_um(px))


def _mmi(id_: str, block: str, x: float, y: float, src: str, name: str) -> Dev:
    m = params("mmi2x2")
    L, W, d = float(m["length"]), float(m["width"]), float(m["port_offset"])
    ports = {"o1": (x - L / 2, y - d), "o2": (x - L / 2, y + d), "o3": (x + L / 2, y + d), "o4": (x + L / 2, y - d)}
    return Dev(
        id_, "mmi", block, (x, y), ports=ports, bbox=(x - L / 2, y - W / 2, x + L / 2, y + W / 2), src=src, name=name
    )


def _soa(id_: str, block: str, x: float, y: float, length: float, src: str, name: str) -> Dev:
    we = float(params("soa")["electrode_width"])
    ports = {"o1": (x - length / 2, y), "o2": (x + length / 2, y), "e1": (x, y)}
    return Dev(
        id_,
        "soa",
        block,
        (x, y),
        length=length,
        ports=ports,
        bbox=(x - length / 2, y - we / 2, x + length / 2, y + we / 2),
        src=src,
        name=name,
    )


def _xing(id_: str, block: str, x: float, y: float, src: str, name: str) -> Dev:
    a = float(params("crossing")["arm_length"])
    ports = {"o1": (x - a / 2, y), "o2": (x, y + a / 2), "o3": (x + a / 2, y), "o4": (x, y - a / 2)}
    return Dev(
        id_,
        "crossing",
        block,
        (x, y),
        ports=ports,
        bbox=(x - a / 2, y - a / 2, x + a / 2, y + a / 2),
        src=src,
        name=name,
    )


class _Path:
    """Centre line built piece by piece, remembering the bend radius over each arc-length range."""

    def __init__(self, start: tuple[float, float]):
        self.P = np.array([start], float)
        self.ranges: list[tuple[float, float, float]] = []  # (s0, s1, radius)

    def _add(self, Q: np.ndarray, radius: float) -> None:
        s0 = wg.arclength(self.P)[-1]
        self.P = wg.join([self.P, Q]) if len(self.P) > 1 else np.asarray(Q, float)
        s1 = wg.arclength(self.P)[-1]
        if math.isfinite(radius):
            self.ranges.append((s0, s1, radius))

    def line(self, *pts: tuple[float, float]) -> None:
        self._add(np.vstack([self.P[-1], np.asarray(pts, float)]), math.inf)

    def poly(self, pts: list[tuple[float, float]], radius: float) -> None:
        """Manhattan polyline from the current end through pts with circular corners of `radius`; the corner ranges
        are recorded as the stretches that are not straight (all of the corners)."""
        Q = wg.corners(np.vstack([self.P[-1], np.asarray(pts, float)]), radius)
        s0 = wg.arclength(self.P)[-1]
        self._add(Q, math.inf)
        d = np.diff(Q, axis=0)
        ang = np.arctan2(d[:, 1], d[:, 0])
        turn = np.abs((np.diff(ang) + np.pi) % (2 * np.pi) - np.pi)
        sq = wg.arclength(Q)
        for k in np.nonzero(turn > 1e-6)[0]:
            self.ranges.append((s0 + sq[k], s0 + sq[k + 2], radius))

    def sbend(self, to: tuple[float, float]) -> None:
        Q, r = wg.sbend(tuple(self.P[-1]), to)
        self._add(Q, r)

    def rmin(self, s0: float, s1: float) -> float:
        r = [rad for a, b, rad in self.ranges if a < s1 - 1e-6 and b > s0 + 1e-6]
        return min(r) if r else math.inf

    def s_of(self, xy: tuple[float, float]) -> float:
        s = wg.arclength(self.P)
        d = np.hypot(self.P[:, 0] - xy[0], self.P[:, 1] - xy[1])
        # nearest point on the polyline segments
        best, sb = math.inf, 0.0
        for k in range(len(self.P) - 1):
            a, b = self.P[k], self.P[k + 1]
            ab = b - a
            t = float(np.clip(np.dot(np.asarray(xy) - a, ab) / max(np.dot(ab, ab), 1e-18), 0, 1))
            q = a + t * ab
            dd = math.hypot(*(np.asarray(xy) - q))
            if dd < best:
                best, sb = dd, s[k] + t * math.hypot(*ab)
        if best > 1e-3:
            raise ValueError(f"device at {xy} is {best:.4f} um off the centre line (nearest vertex {d.min():.3f})")
        return sb


def _pieces(
    pid: str,
    path: _Path,
    devs: list[tuple[float, float, str, str, str]],
    start: tuple[str, str] | None,
    end: tuple[str, str] | None,
    block: str,
    bend_r: float,
    src: str,
    what: str,
) -> list[Wire]:
    """Cut the path at the device intervals (s0, s1, dev, port in, port out), sorted by s."""
    out: list[Wire] = []
    s_end = wg.arclength(path.P)[-1]
    cur_s, cur_a = 0.0, start
    devs = sorted(devs)
    for s0, s1, dev, pin, pout in devs + [(s_end, s_end, None, None, None)]:
        if s0 < cur_s - 1e-6:
            raise ValueError(f"{pid}: devices overlap near s = {s0:.1f} um")
        if s0 - cur_s > 1e-6:
            r = path.rmin(cur_s, s0)
            fam = "route" if r >= bend_r * (1 - 1e-6) else "fan"
            b = (dev, pin) if dev else end
            out.append(
                Wire(
                    f"{pid}_w{len(out) + 1}",
                    block,
                    wg.cut(path.P, cur_s, s0),
                    r,
                    cur_a,
                    b,
                    src=src,
                    name=f"Waveguide {len(out) + 1} of path {what}",
                    family=fam,
                )
            )
        elif dev is not None or end is not None:
            raise ValueError(f"{pid}: zero-length piece before {dev or end}")
        cur_s, cur_a = s1, ((dev, pout) if dev else None)
    return out


@lru_cache(maxsize=1)
def _plan_cached(key: str) -> Plan:
    return _build_plan()


def plan() -> Plan:
    return _plan_cached(f"{chipcfg.active().chip_dir}:{id(chipcfg.active())}")


def _build_plan() -> Plan:
    pl = _pl()
    xs = params("xsection")
    R = float(xs["bend_radius"])
    m = params("mmi2x2")
    d = float(m["port_offset"])
    fx = X(float(pl["facet_x"]))
    mx = {k: X(float(v)) for k, v in pl["mmi_x"].items()}
    devs: dict[str, Dev] = {}
    wires: list[Wire] = []
    withheld: list[dict] = []

    def add(dv: Dev) -> Dev:
        if dv.id in devs:
            raise ValueError(f"duplicate device {dv.id}")
        devs[dv.id] = dv
        return dv

    # ---- split and combiner blocks -------------------------------------------------------------------------------
    for k, i in enumerate(INPUTS, start=1):
        q = pl["inputs"][i]
        blk = f"split{k}"
        yf = Y(float(q["facet"]))
        m1 = add(
            _mmi(
                f"{blk}_mmi1",
                blk,
                mx["split1"],
                yf + d,
                "[paper: p.3 Sec. II, Fig. 2] [measured: band centre "
                f"{q['mmi1']} px, placed with its port o4 on the facet row {q['facet']} px]",
                f"Input {k} first splitter MMI",
            )
        )
        ma = add(
            _mmi(
                f"{blk}_mmi2a",
                blk,
                mx["split2"],
                Y(float(q["mmi2"][0])),
                f"[paper: p.3 Sec. II] [measured: band centre {q['mmi2'][0]} px]",
                f"Input {k} second splitter MMI, upper",
            )
        )
        mb = add(
            _mmi(
                f"{blk}_mmi2b",
                blk,
                mx["split2"],
                Y(float(q["mmi2"][1])),
                f"[paper: p.3 Sec. II] [measured: band centre {q['mmi2'][1]} px]",
                f"Input {k} second splitter MMI, lower",
            )
        )
        withheld.append({"id": f"{blk}_ec", "block": blk, "name": f"Input {k} edge coupler", "reason": EC_REASON})
        wires.append(
            Wire(
                f"{blk}_in",
                blk,
                np.array([(fx, yf), m1.ports["o4"]]),
                math.inf,
                None,
                (m1.id, "o4"),
                src=f"[measured: facet row {q['facet']} px]",
                name=f"Input {k} waveguide, facet to MMI",
            )
        )
        for tag, md, port in (("fa", ma, "o2"), ("fb", mb, "o1")):
            P, r = wg.sbend(m1.ports[port], md.ports["o4"])
            wires.append(
                Wire(
                    f"{blk}_{tag}",
                    blk,
                    P,
                    r,
                    (m1.id, port),
                    (md.id, "o4"),
                    family="fan",
                    src="[measured: fan between the MMI bands, 30-32 px run] one Euler S-bend",
                    name=f"Input {k} fan-out to the {'upper' if tag == 'fa' else 'lower'} second MMI",
                )
            )
    for k, o in enumerate(OUTPUTS, start=1):
        q = pl["outputs"][o]
        blk = f"comb{k}"
        yf = Y(float(q["facet"]))
        ma = add(
            _mmi(
                f"{blk}_mmi2a",
                blk,
                mx["comb2"],
                Y(float(q["mmi2"][0])),
                f"[paper: p.3 Sec. II] [measured: band centre {q['mmi2'][0]} px]",
                f"Output {k} first combiner MMI, upper",
            )
        )
        mb = add(
            _mmi(
                f"{blk}_mmi2b",
                blk,
                mx["comb2"],
                Y(float(q["mmi2"][1])),
                f"[paper: p.3 Sec. II] [measured: band centre {q['mmi2'][1]} px]",
                f"Output {k} first combiner MMI, lower",
            )
        )
        m1 = add(
            _mmi(
                f"{blk}_mmi1",
                blk,
                mx["comb1"],
                yf + d,
                "[paper: p.3 Sec. II] [measured: band centre "
                f"{q['mmi1']} px, placed with its port o4 on the facet row {q['facet']} px]",
                f"Output {k} last combiner MMI",
            )
        )
        withheld.append({"id": f"{blk}_ec", "block": blk, "name": f"Output {k} edge coupler", "reason": EC_REASON})
        for tag, md, port in (("fa", ma, "o2"), ("fb", mb, "o1")):
            P, r = wg.sbend(md.ports["o4"], m1.ports[port])
            wires.append(
                Wire(
                    f"{blk}_{tag}",
                    blk,
                    P,
                    r,
                    (md.id, "o4"),
                    (m1.id, port),
                    family="fan",
                    src="[measured: fan between the MMI bands, 33 px run] one Euler S-bend",
                    name=f"Output {k} fan-in from the {'upper' if tag == 'fa' else 'lower'} combiner MMI",
                )
            )
        wires.append(
            Wire(
                f"{blk}_out",
                blk,
                np.array([m1.ports["o4"], (fx, yf)]),
                math.inf,
                (m1.id, "o4"),
                None,
                src=f"[measured: facet row {q['facet']} px]",
                name=f"Output {k} waveguide, MMI to facet",
            )
        )

    # ---- switch fabric ------------------------------------------------------------------------------------------
    fan = pl["fan"]
    xr_s, xr_c = float(fan["split_row_x"]), float(fan["comb_row_x"])
    geo: dict[str, dict] = {}
    for a, i in enumerate(INPUTS):
        qi = pl["inputs"][i]
        for kk in range(4):
            o = OUTPUTS[3 - kk]
            qo = pl["outputs"][o]
            ci = 3 - a  # combiner row index: rows from i4, i3, i2, i1
            pid = f"{i}{o}"
            geo[pid] = {
                "row": float(qi["rows"][kk]),
                "lane": float(qi["lanes"][kk]),
                "crow": float(qo["rows"][ci]),
                "smmi": f"split{a + 1}_mmi2{'a' if kk < 2 else 'b'}",
                "sport": "o2" if kk % 2 == 0 else "o1",
                "cmmi": f"comb{3 - kk + 1}_mmi2{'a' if ci < 2 else 'b'}",
                "cport": "o2" if ci % 2 == 0 else "o1",
            }
    # crossings: a combiner row (path r) running east crosses the lane of path l when the lane is east of r's lane,
    # west of the fan start, and still running down at r's row
    a_px = geom.len_um_to_px(float(params("crossing")["arm_length"]))
    r_px = geom.len_um_to_px(R)
    xings: list[tuple[str, str]] = []
    for lp, gl in geo.items():
        for rp, gr in geo.items():
            if gr["lane"] < gl["lane"] < xr_c and gl["row"] < gr["crow"] < gl["crow"]:
                if gl["lane"] - gr["lane"] < r_px + a_px / 2 or gl["crow"] - gr["crow"] < r_px + a_px / 2:
                    raise ValueError(f"crossing {lp} x {rp} falls in a corner")
                xings.append((lp, rp))
    soas = pl["soas"]
    lengths = pl["soa_lengths"]
    paths: dict[str, dict] = {}
    for pid, g in geo.items():
        i, o = pid[:2], pid[2:]
        sm, cm = devs[g["smmi"]], devs[g["cmmi"]]
        p = _Path(sm.ports[g["sport"]])
        yr, yc, xl = Y(g["row"]), Y(g["crow"]), X(g["lane"])
        p.sbend((X(xr_s), yr))
        p.poly([(xl, yr), (xl, yc), (X(xr_c), yc)], R)
        p.sbend(cm.ports[g["cport"]])
        items = []
        info = {"soa": None, "crossings": [], "geo": g}
        if pid in soas:
            sq = soas[pid]
            ln = float(lengths[pid])
            y = yr if sq["side"] == "split" else yc
            dv = add(
                _soa(
                    f"{pid}_soa",
                    "fabric",
                    X(float(sq["cx"])),
                    y,
                    ln,
                    f"[paper: p.3 one SOA per path] [measured: bar centre x {sq['cx']} px] length {ln:g} um "
                    "(placement.yaml soa_lengths)",
                    f"Gate SOA, path {pid}",
                )
            )
            s = p.s_of(dv.xy)
            west = sq["side"] == "split"  # split rows run west: enter at o2, leave at o1
            items.append((s - ln / 2, s + ln / 2, dv.id, "o2" if west else "o1", "o1" if west else "o2"))
            info["soa"] = dv.id
        for lp, rp in xings:
            if pid not in (lp, rp):
                continue
            xid = f"x_{lp}_{rp}"
            if xid not in devs:
                add(
                    _xing(
                        xid,
                        "fabric",
                        X(geo[lp]["lane"]),
                        Y(geo[rp]["crow"]),
                        f"[paper: p.4 shallow-etched crossings in the shuffle] [measured: lane x {geo[lp]['lane']} px, "
                        f"row y {geo[rp]['crow']} px]",
                        f"Crossing, path {lp} lane over path {rp} row",
                    )
                )
            dv = devs[xid]
            s = p.s_of(dv.xy)
            ah = float(params("crossing")["arm_length"]) / 2
            if pid == lp:
                items.append((s - ah, s + ah, xid, "o2", "o4"))
            else:
                items.append((s - ah, s + ah, xid, "o1", "o3"))
            info["crossings"].append(xid)
        pcs = _pieces(
            pid,
            p,
            items,
            (sm.id, g["sport"]),
            (cm.id, g["cport"]),
            "fabric",
            R,
            "[paper: p.3 Fig. 2 path] [measured: rows, lane and combiner row on the picture]",
            pid,
        )
        info["pieces"] = [w.id for w in pcs]
        wires += pcs
        paths[pid] = info

    # ---- test circuits -------------------------------------------------------------------------------------------
    tests = pl["tests"]

    def loop_r(t: dict) -> float:
        return lu(float(t["radius_px"]))

    # MMI loops
    for blk, key, label in (
        ("t_mmi", "mmi_loop", "MMI test loop (MMI p1 / p2)"),
        ("t_mmi2", "mmi_loop2", "Second MMI test loop (unlabelled)"),
    ):
        t = tests[key]
        mm = add(
            _mmi(
                f"{blk}_mmi",
                blk,
                X(float(t["mmi"][0])),
                Y(float(t["mmi"][1])),
                f"[paper: p.3-4 MMI test loop] [measured: band centre ({t['mmi'][0]}, {t['mmi'][1]}) px]"
                if key == "mmi_loop"
                else f"[measured: band centre ({t['mmi'][0]}, {t['mmi'][1]}) px] not described in the paper",
                f"{label}: 2 x 2 MMI",
            )
        )
        for n, (row, port) in enumerate(zip(t["in"], ("o3", "o4"), strict=True), start=1):
            pp = _Path((fx, Y(float(row))))
            pp.line((X(float(t["fan_x"])), Y(float(row))))
            pp.sbend(mm.ports[port])
            wires.append(
                Wire(
                    f"{blk}_p{n}",
                    blk,
                    pp.P,
                    pp.rmin(0, 1e9),
                    None,
                    (mm.id, port),
                    family="loop",
                    src=f"[measured: facet row {row} px, fan from x {t['fan_x']} px]",
                    name=f"{label}: input {n} waveguide",
                )
            )
        r = loop_r(t)
        x0, y0 = mm.ports["o1"]
        pp = _Path((x0, y0))
        ret = t["return"]
        pp.poly(
            [
                (X(float(t["loop_x"])), y0),
                (X(float(t["loop_x"])), Y(float(t["bottom_y"]))),
                (X(float(ret[0])), Y(float(t["bottom_y"]))),
            ],
            r,
        )
        pp.sbend((X(float(ret[1])), Y(float(ret[2]))))
        pp.line((fx, Y(float(ret[2]))))
        wires.append(
            Wire(
                f"{blk}_out",
                blk,
                pp.P,
                pp.rmin(0, 1e9),
                (mm.id, "o1"),
                None,
                family="loop",
                src=f"[measured: loop x {t['loop_x']} px, return row {ret[2]} px]",
                name=f"{label}: loop back to the facet",
            )
        )
    # simple loops
    for blk, key, label in (
        ("t_wg", "wg_loop", "Waveguide test loop (wg c0)"),
        ("t_wg2", "wg_loop2", "Second waveguide test loop (unlabelled)"),
    ):
        t = tests[key]
        r = loop_r(t)
        y1, y2 = (Y(float(v)) for v in t["rows"])
        lx = X(float(t["loop_x"]))
        pp = _Path((fx, y1))
        if "return" in t:
            ret = t["return"]
            pp.poly([(lx, y1), (lx, y2), (X(float(ret[0])), y2)], r)
            pp.sbend((X(float(ret[1])), Y(float(ret[2]))))
            pp.line((fx, Y(float(ret[2]))))
        else:
            pp.poly([(lx, y1), (lx, y2), (fx, y2)], r)
        wires.append(
            Wire(
                f"{blk}_loop",
                blk,
                pp.P,
                pp.rmin(0, 1e9),
                None,
                None,
                family="loop",
                src=f"[paper: p.3 waveguide loops] [measured: facet rows {t['rows']} px, loop x {t['loop_x']} px]"
                if key == "wg_loop"
                else f"[measured: facet rows, loop x {t['loop_x']} px] second loop",
                name=f"{label}",
            )
        )
    # wg c5: loop with five crossings over five test lines joined by a bar at their west ends
    t = tests["wgc5_loop"]
    r = loop_r(t)
    y1, y2 = (Y(float(v)) for v in t["rows"])
    lx = X(float(t["loop_x"]))
    pp = _Path((fx, y1))
    pp.poly([(lx, y1), (lx, y2), (fx, y2)], r)
    items = []
    ah = float(params("crossing")["arm_length"]) / 2
    lines, east = [], []
    for j, ly in enumerate(t["lines"], start=1):
        xd = add(
            _xing(
                f"t_wgc5_x{j}",
                "t_wgc5",
                lx,
                Y(float(ly)),
                f"[paper: p.3-4 wg c5, five shallow crossings] [measured: line y {ly} px, loop x {t['loop_x']} px]",
                f"Test crossing {j} (wg c5)",
            )
        )
        s = pp.s_of(xd.xy)
        items.append((s - ah, s + ah, xd.id, "o2", "o4"))
        lines.append(np.array([(X(float(t["lines_x0"])), Y(float(ly))), xd.ports["o1"]]))
        east.append(
            Wire(
                f"t_wgc5_l{j}",
                "t_wgc5",
                np.array([xd.ports["o3"], (fx, Y(float(ly)))]),
                math.inf,
                (xd.id, "o3"),
                None,
                family="loop",
                src=f"[measured: line y {ly} px; under the white label "
                "between x 600 and 750 px the line is assumed continuous: seen on both sides]",
                name=f"Test line {j} (wg c5), crossing to facet",
            )
        )
    ys = [Y(float(v)) for v in t["lines"]]
    bar = np.array([(X(float(t["lines_x0"])), max(ys)), (X(float(t["lines_x0"])), min(ys))])
    devs["t_wgc5_comb"] = Dev(
        "t_wgc5_comb",
        "comb",
        "t_wgc5",
        (0.0, 0.0),
        ports={f"o{j}": tuple(ln[-1]) for j, ln in enumerate(lines, start=1)},
        bbox=(bar[0][0] - 1, min(ys) - 1, max(ln[-1][0] for ln in lines), max(ys) + 1),
        src=f"[measured: five lines from x {t['lines_x0']} px, joined by a bar at x 458-462 px]",
        name="Test lines (wg c5), west part with the joining bar",
    )
    devs["t_wgc5_comb"].pts = (lines, bar)  # type: ignore[attr-defined]
    wpcs = _pieces(
        "t_wgc5",
        pp,
        items,
        None,
        None,
        "t_wgc5",
        R,
        f"[paper: p.3-4 wg c5 loop] [measured: facet rows {t['rows']} px, loop x {t['loop_x']} px]",
        "wg c5",
    )
    for k2, w in enumerate(wpcs, start=1):
        w.family = "loop"
        w.name = f"Test loop (wg c5), waveguide {k2}"
    wires += wpcs + east

    # 1 x 8 test structure
    t = tests["t1x8"]
    blk = "t_1x8"
    s5 = add(
        _soa(
            f"{blk}_soa500",
            blk,
            X(float(t["soa500"][0])),
            Y(float(t["soa500"][1])),
            500.0,
            f"[paper: p.3 Sec. II, 500 um SOA] [measured: bar centre ({t['soa500'][0]}, {t['soa500'][1]}) px]",
            "1 x 8 test path: 500 um SOA",
        )
    )
    s4 = add(
        _soa(
            f"{blk}_soa450",
            blk,
            X(float(t["soa450"][0])),
            Y(float(t["soa450"][1])),
            450.0,
            f"[paper: p.3 Sec. II, 450 um SOA] [measured: bar centre ({t['soa450'][0]}, {t['soa450'][1]}) px]",
            "1 x 8 test path: 450 um SOA",
        )
    )
    s2 = add(
        _soa(
            f"{blk}_soa200",
            blk,
            X(float(t["soa200"][0])),
            Y(float(t["soa200"][1])),
            200.0,
            f"[paper: p.3 Sec. II, 200 um SOA] [measured: bar centre ({t['soa200'][0]}, {t['soa200'][1]}) px]",
            "1 x 8 test path: 200 um SOA",
        )
    )
    m3 = add(
        _mmi(
            f"{blk}_mmi3",
            blk,
            X(float(t["mmi_c"][0])),
            Y(float(t["mmi_c"][1])),
            f"[paper: p.3 three cascaded 2 x 2 MMIs; Fig. 2 schematic: MMI, MMI, SOA on the lower row] "
            f"[measured: band 416-497 px, FWHM 15-17 px, centre ({t['mmi_c'][0]}, {t['mmi_c'][1]}) px]",
            "1 x 8 test path: first MMI (after the 500 um SOA)",
        )
    )
    mA = add(
        _mmi(
            f"{blk}_mmia",
            blk,
            X(float(t["mmi_a"][0])),
            Y(float(t["mmi_a"][1])),
            f"[paper: p.3 three cascaded 2 x 2 MMIs] [measured: band centre ({t['mmi_a'][0]}, {t['mmi_a'][1]}) px]",
            "1 x 8 test path: second MMI",
        )
    )
    mB = add(
        _mmi(
            f"{blk}_mmib",
            blk,
            X(float(t["mmi_b"][0])),
            Y(float(t["mmi_b"][1])),
            f"[paper: p.3 three cascaded 2 x 2 MMIs] [measured: band centre ({t['mmi_b'][0]}, {t['mmi_b'][1]}) px]",
            "1 x 8 test path: third MMI",
        )
    )
    rr = lu(float(t["radius_px"]))

    def tw(id_: str, P: _Path, a, b, src: str, name: str) -> None:
        wires.append(Wire(id_, blk, P.P, P.rmin(0, 1e9), a, b, family="loop", src=src, name=name))

    pp = _Path(s5.ports["o1"])
    pp.sbend(m3.ports["o4"])
    tw(
        f"{blk}_w1",
        pp,
        (s5.id, "o1"),
        (m3.id, "o4"),
        "[measured: SOA west end at x 589 px to the MMI band at x 497 px; the band 500-575 px reads 12-14 px FWHM, "
        "wider than a single waveguide (6-7 px), shape not resolved: drawn as the waveguide]",
        "1 x 8 test path: waveguide, 500 um SOA to the first MMI",
    )
    pp = _Path(m3.ports["o2"])
    pp.sbend(mA.ports["o4"])
    tw(
        f"{blk}_w7",
        pp,
        (m3.id, "o2"),
        (mA.id, "o4"),
        "[measured: the guide steps up from the band at x 416 px to the MMI at x 393 px]",
        "1 x 8 test path: waveguide, first to second MMI",
    )
    pp = _Path(mA.ports["o1"])
    lxx = X(float(t["loop_x"]))
    pp.poly([(lxx, mA.ports["o1"][1]), (lxx, mB.ports["o1"][1]), mB.ports["o1"]], rr)
    tw(
        f"{blk}_w2",
        pp,
        (mA.id, "o1"),
        (mB.id, "o1"),
        f"[measured: loop x {t['loop_x']} px]",
        "1 x 8 test path: waveguide loop between the MMIs",
    )
    pp = _Path(mB.ports["o3"])
    pp.sbend(s4.ports["o1"])
    tw(
        f"{blk}_w3",
        pp,
        (mB.id, "o3"),
        (s4.id, "o1"),
        "[measured: rows on the picture]",
        "1 x 8 test path: waveguide to the 450 um SOA",
    )
    pp = _Path(mB.ports["o4"])
    pp.sbend(s2.ports["o1"])
    tw(
        f"{blk}_w4",
        pp,
        (mB.id, "o4"),
        (s2.id, "o1"),
        "[measured: rows on the picture]",
        "1 x 8 test path: waveguide to the 200 um SOA",
    )
    o1y, o2y = (Y(float(v)) for v in t["out"])
    pp = _Path(s4.ports["o2"])
    pp.sbend((fx, o1y))
    tw(
        f"{blk}_w5",
        pp,
        (s4.id, "o2"),
        None,
        f"[measured: facet row {t['out'][0]} px]",
        "1 x 8 test path: output waveguide of the 450 um SOA",
    )
    pp = _Path(s2.ports["o2"])
    pp.sbend((fx, o2y))
    tw(
        f"{blk}_w6",
        pp,
        (s2.id, "o2"),
        None,
        f"[measured: facet row {t['out'][1]} px]",
        "1 x 8 test path: output waveguide of the 200 um SOA",
    )

    # ---- pads and traces -----------------------------------------------------------------------------------------
    pc = params("pad")
    traces: list[Trace] = []
    pads = pl["pads"]
    order = pl["pad_order"]
    for row, ids in order.items():
        size = tuple(float(v) for v in (pc["top_size"] if row == "north" else pc["bottom_size"]))
        for pid_, x in zip(ids, pads[row]["x"], strict=True):
            cx, cy = X(float(x)), Y(float(pads[row]["y"]))
            add(
                Dev(
                    f"pad_{pid_}",
                    "pad",
                    "metal",
                    (cx, cy),
                    size=size,
                    ports={"e1": (cx, cy)},
                    bbox=(cx - size[0] / 2, cy - size[1] / 2, cx + size[0] / 2, cy + size[1] / 2),
                    src=f"[measured: pad centre ({x}, {pads[row]['y']}) px, edges on 2x crops]",
                    name=f"Bond pad {pid_.upper()}",
                )
            )
    inset = lu(3.0)
    for net, tq in pl["traces"].items():
        sid = f"{net}_soa" if not net.startswith("t1x8") else f"t_1x8_{net.split('_')[1]}"
        sv = devs[sid]
        pd = devs[f"pad_{tq['pad']}"]
        pts = [pd.xy] + [geom.px_to_um(float(a), float(b)) for a, b in tq["via"]]
        pts = [(float(a), float(b)) for a, b in pts]
        end = tq["end"]
        y = sv.xy[1]
        if end == "w":
            e = (sv.ports["o1"][0] + inset, y)
            sv.land = ("w", 0.0)
            sv.ports["e1"] = sv.ports["o1"]
        elif end == "e":
            e = (sv.ports["o2"][0] - inset, y)
            sv.land = ("e", 0.0)
            sv.ports["e1"] = sv.ports["o2"]
        else:
            e = (X(float(end)), y)
            side = "n" if pts[-1][1] > y else "s"
            sv.land = (side, round(e[0] - sv.xy[0], 4))
            we = float(params("soa")["electrode_width"])
            sv.ports["e1"] = (e[0], y + (we / 2 if side == "n" else -we / 2))
        if abs(pts[-1][0] - e[0]) > 1e-6 and abs(pts[-1][1] - e[1]) > 1e-6:
            raise ValueError(f"trace {net}: last via point {pts[-1]} not on the SOA row or landing x {e}")
        pts.append(e)
        clean = [pts[0]]
        for q in pts[1:]:
            if math.hypot(q[0] - clean[-1][0], q[1] - clean[-1][1]) > 1e-6:
                clean.append(q)
        traces.append(Trace(f"tr_{net}", f"soa_{net}", clean, pd.id, sid))
    return Plan(devs, wires, traces, paths, withheld)
