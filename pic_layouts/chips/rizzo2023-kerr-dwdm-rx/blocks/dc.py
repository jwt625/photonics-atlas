"""d.c. block: the 50 wirebond pads (25 per row) and every d.c. trace traced on the picture, on M3, with net labels at
both ends (pad and device).

Trace polylines: waypoints in image px from config/placement.yaml `dc` ([measured] on 3-6x enhanced crops); each
trace starts on its pad's inner-edge port and ends on its device port (geometry from blocks/geo.py), extended 1 um
into the pad and 0.5 um past the device port so the metal lands on both ports. Filter-heater columns 2-8 reuse the
column-1 offsets from the filter centre (measured on columns 2 and 8 within 2 px).

Pad use [measured: trace endpoints]:
  top 1-2   coupler-2 monitor photodiode         bottom 1-2   stage-1 de-interleaver heater
  top 3-4   stage-2a de-interleaver heater        bottom 3-4   stage-2b de-interleaver heater
  top 5     common heater return (spine)         bottom 5     common heater return (spine)
  top 6-21  filter heaters of banks A and B      bottom 6-21  filter heaters of banks D and C
  top 22-23 bank A bus monitor photodiode        bottom 22-23 bank D bus monitor photodiode
  top 24-25 bank B bus monitor photodiode        bottom 24-25 bank C bus monitor photodiode
Block ports: e_<net> at every device end (facing the device), matching the device ports (seams checked in build.py).
"""

from __future__ import annotations

from dataclasses import dataclass

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks

from ..cells import devices as dv
from ..cells.common import add_region, params, path_polygon, region
from . import geo
from .plan import L, P, X, Y, raw


@dataclass
class Trace:
    name: str  # instance name of the trace cell
    net: str  # net label
    pad: str  # pad instance id
    device: str  # device instance id and port, e.g. ringA1.e1
    pts: list  # um polyline from the pad port to the device port


def _pad_ids() -> list[tuple[str, np.ndarray, str]]:
    d = raw()["dc"]
    xs = {"t": list(d["top_x"]), "b": list(d["bot_x"])}
    spine = (xs["t"][4] + xs["b"][4]) / 2  # pad 5 of both rows on the spine line (centroids 574.5 / 574.3)
    xs["t"][4] = xs["b"][4] = spine
    out = []
    for row, y, side in (("t", d["top_y"], "bottom"), ("b", d["bot_y"], "top")):
        for i, x in enumerate(xs[row], start=1):
            out.append((f"dcpad_{row}{i}", P(x, y), side))
    return out


def pad_port(pid: str) -> np.ndarray:
    s = float(params("dc_pad")["size_um"])
    for i, c, side in _pad_ids():
        if i == pid:
            return c + [0.0, -s / 2 if side == "bottom" else s / 2]
    raise KeyError(pid)


def _ring_off(px: float, k_ref: int = 1) -> float:
    return X(px) - X(geo.ring_x_px(k_ref))


def traces() -> list[Trace]:
    d = raw()["dc"]
    out: list[Trace] = []

    def tr(name, net, pad, device, end, *mid):
        a = pad_port(pad)
        out.append(Trace(name, net, pad, device, [a, *[np.asarray(m, float) for m in mid], np.asarray(end, float)]))

    # filter heaters
    for b in geo.BANKS:
        sig, _ = geo.heater_roles(b)
        for k in range(1, geo.N_COL + 1):
            rx = geo.ring_centre(b, k)[0]
            e = geo.ring_ports(b, k)[sig]
            if b == "A":
                pad = f"dcpad_t{6 + 2 * (k - 1)}"
                xp, ys = pad_port(pad)[0], Y(d["sigA"]["stub_y"])
                xa = rx + _ring_off(d["sigA"]["x0"])
                tr(f"tr_{b}{k}", f"heater_{b}{k}", pad, f"ring{b}{k}.{sig}", e, (xp, ys), (xa, ys), (xa, e[1]))
            elif b == "B":
                pad = f"dcpad_t{7 + 2 * (k - 1)}"
                xp, ys, yj = pad_port(pad)[0], Y(d["sigB"]["stub_y"]), Y(d["sigB"]["jog_y"])
                x0, x1 = rx + _ring_off(d["sigB"]["x0"]), rx + _ring_off(d["sigB"]["x1"])
                tr(
                    f"tr_{b}{k}",
                    f"heater_{b}{k}",
                    pad,
                    f"ring{b}{k}.{sig}",
                    e,
                    (xp, ys),
                    (x0, ys),
                    (x0, yj),
                    (x1, yj),
                    (x1, e[1]),
                )
            elif b == "C":
                pad = f"dcpad_b{7 + 2 * (k - 1)}"
                xp, ys, yj = pad_port(pad)[0], Y(d["sigC"]["stub_y"]), Y(d["sigC"]["jog_y"])
                x0, x1 = rx + _ring_off(d["sigC"]["x0"]), rx + _ring_off(d["sigC"]["x1"])
                tr(
                    f"tr_{b}{k}",
                    f"heater_{b}{k}",
                    pad,
                    f"ring{b}{k}.{sig}",
                    e,
                    (xp, ys),
                    (x0, ys),
                    (x0, yj),
                    (x1, yj),
                    (x1, e[1]),
                )
            else:
                pad = f"dcpad_b{6 + 2 * (k - 1)}"
                xp, ys = pad_port(pad)[0], Y(d["sigD"]["stub_y"])
                xd = rx + _ring_off(d["sigD"]["x0"])
                tr(f"tr_{b}{k}", f"heater_{b}{k}", pad, f"ring{b}{k}.{sig}", e, (xp, ys), (xd, ys), (xd, e[1]))
    # de-interleaver heaters and the coupler-2 monitor
    for st, row, pads, stubs in (
        ("s1", "b", (1, 2), d["s1"]["stub_y"]),
        ("s2b", "b", (3, 4), d["s2b"]["stub_y"]),
        ("s2a", "t", (3, 4), [d["s2a"]["stub_y"]] * 2),
    ):
        hp = geo.heater_ports(st)
        for j, (pn, sy) in enumerate(zip(pads, stubs, strict=True), start=1):
            pad = f"dcpad_{row}{pn}"
            e = hp[f"e{j}"]
            xp = pad_port(pad)[0]
            tr(f"tr_{st}_{j}", f"{st}_heater_{j}", pad, f"{st}_heater.e{j}", e, (xp, Y(sy)), (e[0], Y(sy)))
    ap = geo.mon_ports("mon2")
    for j in (1, 2):
        pad = f"dcpad_t{j}"
        e = ap[f"e{j}"]
        xp, ys = pad_port(pad)[0], Y(d["mon2"]["stub_y"])
        tr(f"tr_mon2_{j}", f"monitor_coupler2_{j}", pad, f"mon2_pd.e{j}", e, (xp, ys), (e[0], ys))
    # bus monitor photodiodes
    for b, spec in (
        ("A", {"e1": ("t22", d["monA"]["p22"]), "e2": ("t23", d["monA"]["p23"])}),
        ("B", {"e1": ("t25", d["monB"]["p25"]), "e2": ("t24", d["monB"]["p24"])}),
        ("C", {"e1": ("b24", d["monC"]["p24"]), "e2": ("b25", d["monC"]["p25"])}),
        ("D", {"e1": ("b22", d["monD"]["p22"]), "e2": ("b23", d["monD"]["p23"])}),
    ):
        mp = geo.mon_ports(f"mon{b}")
        for pe, (pid, corners) in spec.items():
            pad = f"dcpad_{pid}"
            e = mp[pe]
            xp = pad_port(pad)[0]
            mids = [P(*c) for c in corners]
            mids[0] = np.array([xp, mids[0][1]])  # first corner on the pad's vertical
            last = mids[-1]
            snap = L(2.0)  # measured corners within 2 px of the contact snap onto it
            if abs(last[0] - e[0]) < snap:
                last[0] = e[0]
            if abs(last[1] - e[1]) < snap:
                last[1] = e[1]
            if abs(last[0] - e[0]) > 1e-6 and abs(last[1] - e[1]) > 1e-6:
                mids.append(np.array([e[0], last[1]]))  # then straight into the contact
            tr(f"tr_mon{b}_{pe[1]}", f"monitor_bank{b}_{pe[1]}", pad, f"mon{b}_pd.{pe}", e, *mids)
    return out


def gnd_polylines() -> tuple[list[list[np.ndarray]], list[tuple[str, np.ndarray]]]:
    """Common heater return: spine from top pad 5 to bottom pad 5, column-1 branches, the middle line and the column
    2-8 verticals with their branches. Returns polylines and the device ends (ringXk.eN, port position)."""
    d = raw()["dc"]
    a, z = pad_port("dcpad_t5"), pad_port("dcpad_b5")
    lines = [[a, z]]
    ends = []
    xs = a[0]
    for k in range(1, geo.N_COL + 1):
        rx = geo.ring_centre("A", k)[0]
        xg = xs if k == 1 else rx + (X(d["gnd_x0"]) - X(geo.ring_x_px(2)))
        yy = []
        for b in geo.BANKS:
            g = geo.heater_roles(b)[1]
            e = geo.ring_ports(b, k)[g]
            lines.append([np.array([xg, e[1]]), e])
            ends.append((f"ring{b}{k}.{g}", e))
            yy.append(e[1])
        if k > 1:
            lines.append([np.array([xg, max(yy)]), np.array([xg, min(yy)])])
            if k == geo.N_COL:
                lines.append([np.array([xs, Y(d["mid_y"])]), np.array([xg, Y(d["mid_y"])])])
    return lines, ends


def _extend(pts: list[np.ndarray], back: float, fwd: float) -> list[np.ndarray]:
    p = [np.asarray(q, float) for q in pts]
    u0 = (p[1] - p[0]) / np.hypot(*(p[1] - p[0]))
    u1 = (p[-1] - p[-2]) / np.hypot(*(p[-1] - p[-2]))
    return [p[0] - u0 * back, *p[1:-1], p[-1] + u1 * fwd]


def _check_manhattan(name: str, pts: list[np.ndarray]) -> None:
    for a, b in zip(pts[:-1], pts[1:], strict=True):
        if abs(a[0] - b[0]) > 1e-6 and abs(a[1] - b[1]) > 1e-6:
            raise ValueError(f"{name}: segment {a.round(2)} -> {b.round(2)} is not Manhattan")
        if np.hypot(*(b - a)) < 1e-6:
            raise ValueError(f"{name}: zero-length segment at {a.round(2)}")


def trace_cell(name: str, lines: list[list[np.ndarray]], width: float) -> gf.Component:
    c = gf.Component(name=name)
    add_region(c, region([path_polygon(ln, width) for ln in lines]), "M3")
    return c


def _label_at(pts: list[np.ndarray], from_end: bool, d: float = 3.0) -> tuple[float, float]:
    p = pts[::-1] if from_end else pts
    u = (p[1] - p[0]) / np.hypot(*(p[1] - p[0]))
    q = p[0] + u * min(d, 0.5 * float(np.hypot(*(p[1] - p[0]))))
    return float(q[0]), float(q[1])


def dc_block() -> gf.Component:
    w = float(params("trace")["width_um"])
    c = gf.Component(name="dc")
    for pid, cen, side in _pad_ids():
        c.add_ref(dv.dc_pad(side), name=pid).move(tuple(cen))
    for t in traces():
        _check_manhattan(t.name, t.pts)
        pts = _extend(t.pts, 1.0, 0.5)
        c.add_ref(trace_cell(t.name, [pts], w), name=t.name)
        checks.net_label(c, t.net, _label_at(t.pts, False))
        checks.net_label(c, t.net, _label_at(t.pts, True))
        c.add_port(
            f"e_{t.net}",
            center=tuple(t.pts[-1]),
            width=w,
            orientation=_face(t.pts),
            layer=dv.layer("M3"),
            port_type="electrical",
        )
    lines, ends = gnd_polylines()
    gl = []
    for ln in lines:
        if any(np.allclose(ln[-1], e) for _, e in ends):
            gl.append(_extend(ln, 0.0, 0.5))
        else:
            gl.append(ln)
    c.add_ref(trace_cell("tr_gnd", gl, w), name="tr_gnd")
    checks.net_label(c, "heater_gnd", _label_at(lines[0], False))
    checks.net_label(c, "heater_gnd", _label_at(lines[0], True))
    for dev, e in ends:
        checks.net_label(c, "heater_gnd", (float(e[0]) - 2.0, float(e[1])))
        c.add_port(
            f"e_gnd_{dev.replace('.', '_')}",
            center=tuple(e),
            width=w,
            orientation=0,
            layer=dv.layer("M3"),
            port_type="electrical",
        )
    return c


def _face(pts: list[np.ndarray]) -> float:
    """Orientation of a trace-end port: along the last segment, i.e. facing the device port it lands on."""
    u = pts[-1] - pts[-2]
    return float(np.degrees(np.arctan2(u[1], u[0])) % 360)
