"""Switchback delay section: 17 straight passes joined by 16 circular 180 deg turns (Gehl et al. 2017, p.4 and
Fig. 1(d), 1(e) p.3).

Measured bend shape (an exception to the Euler default, drawn as measured): circular turns of radius 6 um [paper:
p.4, Fig. 1(e) p.3; measured: inset (e) bend outer-to-outer 12.46 um, inset (d) pass pitch], so the pass pitch is 12 um. The guide is
1 um wide on the straights and tapers linearly to 0.4 um over 30 um before and after each turn [paper: p.4; measured:
inset (e)]; the turns are 0.4 um wide.

Right switchback (local frame, origin at the inner end = column edge, on the bottom pass):
  o1 (0, 0) facing west: entry from the slab taper; a 6.2 um lead-in, pass 1 eastwards, turn up, pass 2 westwards, ...
  pass 17 (top, y = 192) eastwards, o2 (6.2 + W, 192) facing east: exit to the run.
Left switchback = the mirror image (x -> -x) with the ports renamed: o1 at (-(6.2 + W), 192) facing west (entry from
the run), o2 at (0, 0) facing east (exit to the slab taper). Path length: 6.2 + 17 W + 16 pi r.
"""

from __future__ import annotations

import math

import gdsfactory as gf
import numpy as np

from .common import add_region, layer, params, region


def _arc(cx: float, cy: float, r: float, w: float, a0: float, a1: float, step_deg: float) -> list[tuple[float, float]]:
    n = max(2, int(math.ceil(abs(a1 - a0) / step_deg)) + 1)
    t = np.radians(np.linspace(a0, a1, n))
    outer = [(cx + (r + w / 2) * math.cos(v), cy + (r + w / 2) * math.sin(v)) for v in t]
    inner = [(cx + (r - w / 2) * math.cos(v), cy + (r - w / 2) * math.sin(v)) for v in t[::-1]]
    return outer + inner


def _pass(x0: float, x1: float, y: float, w0: float, w1: float, taper: float, wide: float) -> list[tuple[float, float]]:
    """Straight from x0 to x1 (x0 < x1) at height y; end widths w0 (at x0) and w1 (at x1), `wide` in between after a
    linear taper of length `taper` at each end whose width differs from `wide`."""
    xs = [x0]
    ws = [w0]
    if abs(w0 - wide) > 1e-9:
        xs.append(x0 + taper)
        ws.append(wide)
    if abs(w1 - wide) > 1e-9:
        xs.append(x1 - taper)
        ws.append(wide)
    xs.append(x1)
    ws.append(w1)
    top = [(x, y + v / 2) for x, v in zip(xs, ws, strict=True)]
    bot = [(x, y - v / 2) for x, v in zip(xs, ws, strict=True)][::-1]
    return top + bot


def centreline(W: float) -> np.ndarray:
    """Centre line of the right switchback (local frame), for lengths and checks."""
    p = params("switchback")
    r = float(p["radius_um"])
    wb = float(params("waveguide")["bend_width_um"])
    e = r + wb / 2
    pts = [np.array([0.0, 0.0])]
    xa, xb = e, e + W
    step = float(p["step_deg"])
    for i in range(int(p["turns"]) + 1):
        y = 2 * r * i
        east = i % 2 == 0
        pts.append(np.array([xa if east else xb, y]))
        pts.append(np.array([xb if east else xa, y]))
        if i == int(p["turns"]):
            break
        cx = xb if east else xa
        n = int(math.ceil(180 / step))
        for t in np.linspace(-90, 90, n + 1)[1:-1] if east else np.linspace(270, 90, n + 1)[1:-1]:
            pts.append(np.array([cx + r * math.cos(math.radians(t)), y + r + r * math.sin(math.radians(t))]))
    return np.array(pts)


def switchback(name: str, W: float, side: str) -> gf.Component:
    """Switchback cell with straight-pass length W (um); side 'r' (right of the column) or 'l' (mirror)."""
    p, wg = params("switchback"), params("waveguide")
    r, n_t, taper, step = float(p["radius_um"]), int(p["turns"]), float(p["taper_um"]), float(p["step_deg"])
    w, wb = float(wg["width_um"]), float(wg["bend_width_um"])
    if W < 2 * taper - 1e-9:
        raise ValueError(f"{name}: pass length {W:.2f} um under the two {taper} um width tapers")
    e = r + wb / 2
    xa, xb = e, e + W
    polys = [_pass(0.0, xa, 0.0, w, w, taper, w)]                      # lead-in from the column edge
    for i in range(n_t + 1):
        y = 2 * r * i
        east = i % 2 == 0
        w_start = w if i == 0 else wb                                  # width where the pass starts (after a turn)
        w_end = w if i == n_t else wb                                  # width where it ends (before a turn)
        if east:
            polys.append(_pass(xa, xb, y, w_start, w_end, taper, w))
        else:
            polys.append(_pass(xa, xb, y, w_end, w_start, taper, w))
        if i < n_t:
            if east:
                polys.append(_arc(xb, y + r, r, wb, -90, 90, step))
            else:
                polys.append(_arc(xa, y + r, r, wb, 90, 270, step))
    if side == "l":
        polys = [[(-x, y) for x, y in pg] for pg in polys]
    c = gf.Component(name=name)
    add_region(c, region(polys), "WG")
    top = 2 * r * n_t
    if side == "r":
        c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
        c.add_port("o2", center=(xb, top), width=w, orientation=0, layer=layer("WG"))
    else:
        c.add_port("o1", center=(-xb, top), width=w, orientation=180, layer=layer("WG"))
        c.add_port("o2", center=(0.0, 0.0), width=w, orientation=0, layer=layer("WG"))
    c.info["min_bend_radius"] = r
    c.info["pass_length_um"] = round(float(W), 4)
    c.info["length_um"] = round(e + (n_t + 1) * W + n_t * math.pi * r, 4)
    return c
