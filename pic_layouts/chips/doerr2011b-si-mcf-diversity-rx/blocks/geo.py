"""Chip geometry in GDS um from the picture anchors (config/placement.yaml, px) and the cell sizes (config/cells.yaml, um).

Frame: x_um = x_px s, y_um = (H - y_px) s (scale.yaml). Every point is snapped to the 1 nm grid. Read by the block cells,
guards.py and netlist_gen.py (picture boxes), so the netlist and the layout share one source.

Indices: k = 1..7 core / grating / demultiplexer row (1 at the top), j = 1..14 lane and photodiode (1 at the bottom left),
i = 0..28 lower pad (pad 2j - 1 is the signal pad of photodiode j, the even pads are ground). pol "te" = left half, light
flows west; "tm" = right half, light flows east.
"""

from __future__ import annotations

import math
from functools import cache
from typing import Any

import numpy as np

from pic_layouts.harness import chipcfg

KS = range(1, 8)
JS = range(1, 15)
POLS = ("te", "tm")


@cache
def raw() -> dict[str, Any]:
    return chipcfg.active().load("placement.yaml")


@cache
def cells() -> dict[str, Any]:
    return chipcfg.active().load("cells.yaml")


def cp(section: str) -> dict[str, Any]:
    return dict(cells()[section])


def s() -> float:
    return float(chipcfg.active().um_per_px())


def snap(p) -> np.ndarray:
    return np.round(np.asarray(p, float), 3)


def P(x: float, y: float) -> np.ndarray:
    """Picture px -> GDS um (snapped)."""
    return snap(chipcfg.active().frame.px_to_um(float(x), float(y)))


def X(x: float) -> float:
    return float(P(x, 0.0)[0])


def Y(y: float) -> float:
    return float(P(0.0, y)[1])


def box_px(b) -> tuple[float, float, float, float]:
    """[x0, y0, x1, y1] px -> (x0, y0, x1, y1) um, y0 < y1."""
    a, c = P(b[0], b[3]), P(b[2], b[1])
    return float(a[0]), float(a[1]), float(c[0]), float(c[1])


def flow(pol: str) -> int:
    """Direction of the light through the demultiplexers: -1 west (TE), +1 east (TM)."""
    return -1 if pol == "te" else 1


# ------------------------------------------------------------------ grating stack and fans
def stack_pitch() -> float:
    g = cp("grating")
    return float(g["wide_width_um"]) + float(g["gap_um"])


def stack_x() -> float:
    return X(raw()["stack"]["x"])


def stack_y(k: int) -> float:
    return float(np.round(Y(raw()["stack"]["y"]) - (k - 4) * stack_pitch(), 3))


def gc_half() -> float:
    g = cp("grating")
    return float(g["wide_length_um"]) / 2 + float(g["taper_length_um"])


def gc_port(k: int, pol: str) -> np.ndarray:
    """End of the stack guide k on the TE (west) or TM (east) side."""
    return snap((stack_x() + flow(pol) * gc_half(), stack_y(k)))


def fan_q(pol: str, k: int) -> np.ndarray:
    """Corner where guide k leaves the stack row for the fan (all guides turn at one column)."""
    return snap((X(raw()["fan"][pol]["x"]), stack_y(k)))


def fan_p(pol: str, k: int) -> np.ndarray:
    """Corner where guide k leaves the fan for its demultiplexer row."""
    f = raw()["fan"][pol]
    q, y = fan_q(pol, k), row(pol, k)[1]
    return snap((q[0] - float(f["dxdy"]) * (y - q[1]), y))


# ------------------------------------------------------------------ demultiplexer rows
def row(pol: str, k: int) -> np.ndarray:
    """Centre of the 2 x 2 coupler of row k (origin of the demultiplexer cell)."""
    r = raw()["rows"][pol]
    return P(r["x0"] + r["dx"] * (k - r["k0"]), r["y0"] + r["dy"] * (k - 1))


def mzi(pol: str) -> dict[str, float]:
    """Demultiplexer dimensions (um) with the coupler and the shared MMI values."""
    m, w = cp(f"mzi_{pol}"), cp("mmi")
    return {**{k: float(v) for k, v in m.items()}, **{k: float(v) for k, v in w.items()}}


def split_in(pol: str, k: int) -> np.ndarray:
    """Input port of the 1 x 2 coupler of row k (absolute)."""
    m = mzi(pol)
    return snap(row(pol, k) + [-flow(pol) * (m["split_distance_um"] + m["split_length_um"] / 2 + m["in_taper_um"]), 0.0])


def comb_out(pol: str, k: int, side: str) -> np.ndarray:
    """Output port of the 2 x 2 coupler of row k, side n (north) or s (south)."""
    m = mzi(pol)
    dy = m["port_offset_um"] * (1 if side == "n" else -1)
    return snap(row(pol, k) + [flow(pol) * (m["comb_length_um"] / 2 + m["out_taper_um"]), dy])


# ------------------------------------------------------------------ lanes and photodiodes
def lane(j: int) -> int:
    return j


def out_lane(k: int, side: str) -> int:
    """Lane fed by output n (north, outer) or s (south) of row k: 2k - 1 or 2k, on both halves."""
    return 2 * k - 1 if side == "n" else 2 * k


def turn_x(pol: str, j: int) -> float:
    t = raw()["turns"][pol]
    return X(t["x0"] + t["dx"] * (j - 1))


def lane_y(j: int) -> float:
    ln = raw()["lanes"]
    return Y(ln["y0"] + ln["dy"] * (j - 7.5))


def pad_x(i: int) -> float:
    p = raw()["pads"]
    return X(p["x0"] + p["dx"] * i)


def pad_y() -> float:
    p = raw()["pads"]
    return Y((p["top"] + p["bottom"]) / 2)


def pad_top() -> float:
    return Y(raw()["pads"]["top"])


def pd(j: int) -> np.ndarray:
    """Centre of photodiode j: over its signal pad, on its lane."""
    return snap((pad_x(2 * j - 1), lane_y(j)))


def pd_half() -> float:
    p = cp("photodiode")
    return float(p["body_um"][0]) / 2 + float(p["taper_length_um"])


def pd_port(j: int, pol: str) -> np.ndarray:
    """Optical port of photodiode j: west (TE light) or east (TM light)."""
    return snap(pd(j) + [-pd_half() if pol == "te" else pd_half(), 0.0])


# ------------------------------------------------------------------ metal
def heater_pad(pol: str, k: int) -> np.ndarray:
    h = raw()["heater_pads"]
    return P(h[pol][k - 1], (h["top"] + h["bottom"]) / 2)


def bias_pad(pol: str) -> np.ndarray:
    h = raw()["heater_pads"]
    return P(h["bias_l" if pol == "te" else "bias_r"], (h["top"] + h["bottom"]) / 2)


def lead_start(pol: str, k: int) -> np.ndarray:
    """Start of the heater lead of row k: its fitted centre line at the height of the pad centre."""
    a, b = raw()["leads"][pol][k - 1]
    yc = (raw()["heater_pads"]["top"] + raw()["heater_pads"]["bottom"]) / 2
    return P(a * yc + b, yc)


def bar_line(pol: str) -> tuple[np.ndarray, np.ndarray]:
    """Point and unit direction (GDS axes, pointing away from the corner pad) of the heater-return bar centre line."""
    b = raw()["bars"][pol]
    t = math.radians(float(b["deg"]))
    u = np.array([math.cos(t), -math.sin(t)])  # picture y points down
    return P(b["x"], b["y"]), u


def bar_ends(pol: str) -> tuple[np.ndarray, np.ndarray]:
    """Start (under the corner pad, at its centre column) and end of the bar centre line."""
    p0, u = bar_line(pol)
    xs, xe = bias_pad(pol)[0], X(raw()["bars"][pol]["end_x"])
    return snap(p0 + u * (xs - p0[0]) / u[0]), snap(p0 + u * (xe - p0[0]) / u[0])


def bar_distance(pol: str, q) -> float:
    """Distance (um) of point q from the bar centre segment (the round end included)."""
    a, b = bar_ends(pol)
    d, q = b - a, np.asarray(q, float)
    t = float(np.clip((q - a) @ d / (d @ d), 0.0, 1.0))
    return float(np.hypot(*(q - a - t * d)))
