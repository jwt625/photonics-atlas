"""d.c. block: the 22 wirebond pads and every d.c. lead of the picture, with one net label per lead end.

Lead courses: config/placement.yaml `dc` ([measured] centre lines and widths from intensity profiles). A lead starts on
its pad and ends on a device pad (blocks/geo.py el_port). Four leads of the first and third photodetector change to
the lower metal where they pass other leads; vias at both ends of each link. Pad use [measured: lead ends]: six pads
feed more than one device (2, 8, 11, 14, 17, 21), so there are 22 nets, named after the pads (dc01 to dc22).
Block ports: <device>_<port> at every device end (checked against the devices in build.py).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.common import add_region, box, circle, params, path_polygon, region
from . import geo
from .plan import L, P, X, Y, raw


@dataclass
class Trace:
    name: str  # instance name
    net: str
    pad: int
    devices: list[str]  # e.g. ["mrm1.e1"]
    pts: list = field(default_factory=list)  # um polyline from the pad to the device (single leads)
    width: float = 0.0
    jumper: list | None = None  # ends of the lower-metal link: [window centre px, end of the upper metal px, window length key]


def pad_id(k: int) -> str:
    return f"dcpad_{k}"


def net_name(k: int) -> str:
    return f"dc{k:02d}"


def pad_centre(k: int) -> np.ndarray:
    d = raw()["dc"]
    return P(d["pad_x"][k - 1], d["pad_y"])


def pad_side(k: int) -> str:
    return "right" if any(t["pad"] == k and t.get("side") == "right" for t in raw()["dc"]["traces"].values()) else "top"


def traces() -> list[Trace]:
    d = raw()["dc"]
    h = float(params("dc_pad")["size_um"]) / 2
    w = params("trace")
    out = []
    for key, t in d["traces"].items():
        dev, p = key.rsplit("_", 1)
        e = geo.el_port(f"{dev}.{p}")
        c = pad_centre(t["pad"])
        seq = [(s[0], float(s[1:])) for s in str(t["path"]).split()]
        x0 = X(t["x0"]) if seq else float(e[0])
        if t.get("side") == "right":
            cur = np.array([c[0] + h - float(w["pad_overlap_um"]), Y(seq[0][1])])
            pts, seq = [cur], seq[1:]
        else:
            cur = np.array([x0, c[1] + h - float(w["pad_overlap_um"])])
            pts = [cur]
        for ax, v in seq:
            cur = np.array([X(v), cur[1]]) if ax == "x" else np.array([cur[0], Y(v)])
            pts.append(cur)
        if abs(cur[0] - e[0]) > 1e-6:
            pts.append(np.array([e[0], cur[1]]))
        pts.append(e + [0.0, float(w["pd_overlap_um" if t["w"] == "pd" else "overlap_um"])])
        out.append(Trace(f"tr_{key}", net_name(t["pad"]), t["pad"], [f"{dev}.{p}"], pts, float(w[f"{t['w']}_um"]), t.get("jumper")))
    out.append(Trace("tr_ps_common", net_name(2), 2, ["ps5.e2", "ps1.e1", "ps2.e1", "ps3.e1", "ps4.e1"]))
    out.append(Trace("tr_tc_common", net_name(21), 21, ["tc1.e2", "tc2.e2", "tc3.e1"]))
    return out


def rounded(pts: list[np.ndarray], r: float) -> np.ndarray:
    """Polyline with circular corners of radius r (less where a leg is short)."""
    P_ = [np.asarray(p, float) for p in pts]
    out = [P_[0]]
    for a, b, c in zip(P_, P_[1:], P_[2:], strict=False):
        u, v = b - a, c - b
        lu, lv = np.hypot(*u), np.hypot(*v)
        u, v = u / lu, v / lv
        if abs(u @ v) > 1e-6:
            raise ValueError(f"lead corner at {b.round(1)} is not a right angle")
        k = min(r, 0.49 * lu, 0.49 * lv)
        o = b - u * k + v * k
        out += [o + k * (u * np.sin(t) - v * np.cos(t)) for t in np.linspace(0, np.pi / 2, 10)]
    return np.array([*out, P_[-1]])


def split_at(t: Trace) -> tuple[list, list, list, list[tuple]]:
    """Upper metal from the pad, lower-metal link, upper metal to the device, contact windows as boxes."""
    pts, w = t.pts, params("trace")
    for i, (a, b) in enumerate(zip(pts, pts[1:], strict=False)):
        ax = 0 if abs(a[1] - b[1]) < 1e-6 else 1
        um = X if ax == 0 else Y
        v = [(um(q), um(m), float(w["window_um"][k]) / 2) for q, m, k in t.jumper]
        lo, hi = sorted((a[ax], b[ax]))
        if all(lo < q < hi for q, _, _ in v):
            v.sort(key=lambda q: abs(q[0] - a[ax]))
            s = np.sign(b[ax] - a[ax])
            unit = np.eye(2)[ax]
            at = {q: a + unit * (q - a[ax]) for q in (v[0][0], v[0][1], v[1][0], v[1][1])}
            (q0, m0, h0), (q1, m1, h1) = v
            e, n = float(w["link_end_um"]), float(w["window_across_um"]) / 2
            half = {h: unit * h + (1 - unit) * n for h in (h0, h1)}
            win = [box(*(at[q] - half[h]), *(at[q] + half[h])) for q, _, h in v]
            link = [at[q0] - unit * s * (h0 + e), at[q1] + unit * s * (h1 + e)]
            return [*pts[: i + 1], at[m0]], link, [at[m1], *pts[i + 1 :]], win
    raise ValueError(f"{t.name}: no straight part holds the link {t.jumper}")


def trace_cell(t: Trace) -> gf.Component:
    c = gf.Component(name=t.name)
    k = float(params("trace")["corner"])

    def draw(pts, layer_name):
        add_region(c, region([path_polygon(rounded(pts, k * t.width), t.width)]), layer_name)

    if t.jumper is None:
        draw(t.pts, "M2")
        return c
    a, j, b, windows = split_at(t)
    draw(a, "M2")
    draw(b, "M2")
    jw = float(params("trace")["jumper_um"])
    ends = region([path_polygon(rounded(q, k * t.width), t.width) for q in (a, b)])
    gap = region([path_polygon([a[-1], b[0]], jw)])
    add_region(c, (region([path_polygon(j, jw)]) & ends) + gap, "M1")  # the hidden ends follow the upper metal
    add_region(c, region(windows), "VIA1")
    return c


def _px_box(b) -> list[tuple[float, float]]:
    return box(X(b[0]), Y(b[3]), X(b[2]), Y(b[1]))


def _corner(x: float, y: float, r: float, sx: int, sy: int):
    """What a round corner of radius r takes off a square one at (x, y); the metal lies toward (sx, sy)."""
    return region([box(*sorted_box(x, y, x + sx * r, y + sy * r))]) - region([circle(x + sx * r, y + sy * r, r, 96)])


def sorted_box(x0: float, y0: float, x1: float, y1: float) -> tuple[float, float, float, float]:
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def common_cell(t: Trace) -> gf.Component:
    """The two common leads: measured boxes plus a lead to every device."""
    d, w, lap = raw()["dc"], float(params("trace")["phase_um"]), float(params("trace")["overlap_um"])
    c = gf.Component(name=t.name)
    k = float(params("trace")["corner"]) * w
    e = {r: geo.el_port(r) for r in t.devices}
    if t.pad == 2:
        q = d["common_left"]
        polys = [_px_box(b) for b in q["trunk"]]
        x = X(sum(q["trunk"][-1][::2]) / 2)
        for i, y in enumerate(q["tap_y"], start=1):
            p = e[f"ps{i}.e1"]
            polys.append(path_polygon(rounded([np.array([x, Y(y)]), np.array([p[0], Y(y)]), p + [0.0, lap]], k), w))
        p = e["ps5.e2"]
        polys.append(box(p[0] - w / 2, Y(q["trunk"][1][3]), p[0] + w / 2, p[1] + lap))
    else:
        q = d["common_right"]
        rows = q["rows"]
        right = {r: float(e[r][0]) + w / 2 for r in ("tc2.e2", "tc3.e1")} | {"tc1.e2": X(q["tc1_x"]) + w / 2}
        wide = region([_px_box(q["riser"]), *[box(X(x0_), Y(y1_), right[r], Y(y0_)) for x0_, y0_, r, y1_ in rows]])
        x0_, y0_, _, _ = rows[0]
        _, _, r_, y1_ = rows[-1]
        cut = {k_: L(v) for k_, v in q["corner_px"].items()}
        wide -= _corner(X(x0_), Y(y0_), cut["west"], 1, -1) + _corner(right[r_], Y(y1_), cut["east"], -1, 1)
        add_region(c, wide, "M2")
        polys = []
        y0 = Y((max(q_[1] for q_ in rows) + min(q_[3] for q_ in rows)) / 2)  # inside every row
        for r in ("tc2.e2", "tc3.e1"):
            polys.append(path_polygon([(e[r][0], y0), (e[r][0], e[r][1] + lap)], w))
        p, xl, yl = e["tc1.e2"], X(q["tc1_x"]), Y(q["tc1_y"])
        polys.append(path_polygon(rounded([np.array([xl, y0]), np.array([xl, yl]), np.array([p[0], yl]), p + [0.0, lap]], k), w))
    metal = region(polys)
    if t.pad == 2:
        b = d["common_left"]["trunk"][-1]
        metal -= _corner(X(b[0]), Y(b[1]), L(d["common_left"]["corner_px"]), 1, -1)
    add_region(c, metal, "M2")
    return c


def dc_block() -> gf.Component:
    c = gf.Component(name="dc")
    for k in range(1, len(raw()["dc"]["pad_x"]) + 1):
        c.add_ref(dv.dc_pad(side=pad_side(k)), name=pad_id(k)).move(tuple(pad_centre(k)))
        checks.net_label(c, net_name(k), tuple(float(v) for v in pad_centre(k)))
    for t in traces():
        c.add_ref(trace_cell(t) if t.pts else common_cell(t), name=t.name)
        for r in t.devices:
            at = geo.el_port(r)
            checks.net_label(c, t.net, (float(at[0]), float(at[1]) - 1.0))  # 1 um below the lead end, on its metal
            dv.el(c, r.replace(".", "_"), at[0], at[1], 90, float(params("trace")["heater_um"]))  # width of the narrowest lead
    b = gf.Component(name="pad_cut_metal")
    add_region(b, region([_px_box(raw()["neighbour"]["pad_px"])]), "M2")
    c.add_ref(b, name="pad_cut")
    return c
