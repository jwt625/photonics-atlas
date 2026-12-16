"""d.c. block: the 88 wirebond pads on the picture (40 top, 9 left, 39 bottom) and the 86 d.c. traces, with net labels at
both ends (pad and device).

Trace paths: alternating rows and lines in image px from config/placement.yaml `dc.traces` ([measured] intensity
peaks); each trace starts on its pad's port and ends on its device port (blocks/geo.py), extended into both. The last
segment is drawn at the width of the device lead it lands on. Three traces cross or overlap other traces on the
picture; they run on the lower metal (`dc.m2_nets`), with vias at the pad and at the device lead.

Pad use [measured: trace ends]: 62 pads for the heaters of 31 modulators (modulator C3 has no traces), 24 pads for the
two phase shifters of each of the six (de)interleaver cells, top pad 28 joined to pad 29 by a wide strap, bottom pad 27
without any metal leaving it.
Block ports: e_<net> at every device end (facing the device), matching the device ports (seams checked in build.py).
"""

from __future__ import annotations

from dataclasses import dataclass

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.common import add_region, box, params, path_polygon, region
from . import geo
from .plan import P, X, Y, raw


@dataclass
class Trace:
    name: str  # instance name of the trace cell
    net: str  # net label
    pad: str  # pad instance id
    device: str  # device instance id and port, e.g. modA1.e1
    pts: list  # um polyline from the pad port to the device port
    layer: str  # M3 or M2
    end_w: float  # width of the last segment


def net_name(dev: str) -> str:
    d, p = dev.split(".")
    return f"{d}_ht{p[1]}" if d.startswith("mod") else f"{d}_{p[1]}"


def pads() -> list[tuple[str, np.ndarray, str]]:
    """(pad id, centre, side of its port) of every d.c. pad."""
    d = raw()["dc"]
    side = {t["pad"]: t.get("side") for t in d["traces"].values()}
    out = []
    for row, dflt, cen in (
        ("t", "bottom", [(x, d["top_y"]) for x in d["top_x"]]),
        ("l", "right", [(d["left_x"], y) for y in d["left_y"]]),
        ("b", "top", [(x, d["bot_y"]) for x in d["bot_x"]]),
    ):
        for i, q in enumerate(cen, start=1):
            k = f"{row}{i}"
            s = side.get(k) or dflt
            if k in d["no_lead"]:
                s = "right" if k in d["strap_pads"] else "none"
            out.append((f"dcpad_{k}", P(*q), s))
    return out


def pad_port(pid: str) -> np.ndarray:
    h = float(params("dc_pad")["size_um"]) / 2
    for i, c, side in pads():
        if i == pid:
            return c + {"bottom": [0.0, -h], "top": [0.0, h], "right": [h, 0.0], "left": [-h, 0.0]}[side]
    raise KeyError(pid)


def traces() -> list[Trace]:
    d = raw()["dc"]
    side = {i: s for i, _, s in pads()}
    out = []
    for dev, t in d["traces"].items():
        pid = f"dcpad_{t['pad']}"
        a = pad_port(pid)
        e, kind = geo.device_port(dev)
        seq = [(s[0], float(s[1:])) for s in str(t["path"]).split()]
        vert = side[pid] in ("top", "bottom")  # direction of the running segment
        if seq and (seq[0][0] == "y") != vert:
            raise ValueError(f"{dev}: first step {seq[0]} does not turn out of pad side {side[pid]}")
        pts, cur = [a], a.copy()
        for ax, v in seq:
            cur = np.array([X(v), cur[1]]) if ax == "x" else np.array([cur[0], Y(v)])
            pts.append(cur)
            vert = ax == "x"
        # now running vertically (vert) or along a row: modulator leads are met along a row, heater leads along a line
        if kind == "mod":
            if not vert:
                raise ValueError(f"{dev}: the path must end on a vertical line")
            pts.append(np.array([cur[0], e[1]]))
        else:
            if vert:
                raise ValueError(f"{dev}: the path must end on a row")
            pts.append(np.array([e[0], cur[1]]))
        pts.append(e)
        if len(pts) > 2 and np.allclose(pts[0], pts[1]):
            pts.pop(0)
        net = net_name(dev)
        w = dv.mod_lead_ports()[dev.split(".")[1]][2] if kind == "mod" else float(params("phase_shifter")["lead_w_um"])
        out.append(Trace(f"tr_{net}", net, pid, dev, pts, "M2" if net in d["m2_nets"] else "M3", w))
    return out


def _unit(p, q) -> np.ndarray:
    d = np.asarray(q, float) - np.asarray(p, float)
    return d / np.hypot(*d)


def _check_manhattan(name: str, pts: list[np.ndarray]) -> None:
    for a, b in zip(pts[:-1], pts[1:], strict=True):
        if abs(a[0] - b[0]) > 1e-6 and abs(a[1] - b[1]) > 1e-6:
            raise ValueError(f"{name}: segment {a.round(2)} -> {b.round(2)} is not Manhattan")
        if np.hypot(*(b - a)) < 1e-6:
            raise ValueError(f"{name}: zero-length segment at {a.round(2)}")


def trace_cell(t: Trace, width: float) -> gf.Component:
    c = gf.Component(name=t.name)
    p = t.pts
    m2 = t.layer == "M2"
    back, fwd = (2.8, 2.2) if m2 else (1.0, 0.3)
    u0, u1 = _unit(p[0], p[1]), _unit(p[-2], p[-1])
    uk = _unit(p[-3], p[-2]) if len(p) > 2 else u0
    wide = [p[0] - u0 * back, *p[1:-2], p[-2] + uk * t.end_w / 2]
    polys = [path_polygon(wide, width), path_polygon([p[-2], p[-1] + u1 * fwd], t.end_w)]
    add_region(c, region(polys), t.layer)
    if m2:
        h = float(params("trace")["via2_um"]) / 2
        n = np.array([-u0[1], u0[0]])
        at = [p[0] - u0 * 1.5 + n * 1.5, p[0] - u0 * 1.5 - n * 1.5, p[-1] + u1 * 1.2]
        add_region(c, region([box(q[0] - h, q[1] - h, q[0] + h, q[1] + h) for q in at]), "VIA2")
    return c


def _label_at(pts: list[np.ndarray], from_end: bool) -> tuple[float, float]:
    p = pts[::-1] if from_end else pts
    q = p[0] + _unit(p[0], p[1]) * min(2.0, 0.4 * float(np.hypot(*(p[1] - p[0]))))
    return float(q[0]), float(q[1])


def strap_cell() -> gf.Component:
    x0, y0, x1, y1 = (float(v) for v in raw()["dc"]["strap_px"])
    c = gf.Component(name="strap")
    add_region(c, region([box(X(x0), Y(y1), X(x1), Y(y0))]), "M3")
    return c


def strap_net() -> str:
    d = raw()["dc"]
    return next(net_name(k) for k, t in d["traces"].items() if t["pad"] in d["strap_pads"])


def _face(pts: list[np.ndarray]) -> float:
    u = _unit(pts[-2], pts[-1])
    return float(np.degrees(np.arctan2(u[1], u[0])) % 360)


def dc_block() -> gf.Component:
    w = float(params("trace")["width_um"])
    d = raw()["dc"]
    c = gf.Component(name="dc")
    cen = {}
    for pid, at, side in pads():
        cen[pid] = at
        c.add_ref(dv.dc_pad(side), name=pid).move(tuple(at))
    for t in traces():
        _check_manhattan(t.name, t.pts)
        c.add_ref(trace_cell(t, w), name=t.name)
        for end in (False, True):
            checks.net_label(c, t.net, _label_at(t.pts, end))
        c.add_port(
            f"e_{t.net}",
            center=tuple(t.pts[-1]),
            width=2 * round(t.end_w / 0.002) * 0.001,
            orientation=_face(t.pts),
            layer=dv.layer("M3"),
            port_type="electrical",
        )
    c.add_ref(strap_cell(), name="strap")
    for k in d["strap_pads"]:
        if k in d["no_lead"]:
            checks.net_label(c, strap_net(), tuple(cen[f"dcpad_{k}"]))
    return c
