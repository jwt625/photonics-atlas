"""Multimode waveguide gratings (MWG) and the FP cavity built from two of them.

MWG [paper: p.4-5; p.3 Fig. 1(c)]: body of width W, teeth protruding outward on both sides, depth
delta_i = delta0 exp(-b (i - N/2)^2 / N^2), i = 1..N, period P; top and bottom rows offset by offset_periods * P and
tooth fraction `duty` [measured: Fig. 3(c) SEM]. Teeth are clipped to the body length N * P. Local frame: o1 at (0, 0)
facing west, o2 at (N P, 0) facing east, width W; the whole grating is one merged polygon.
FP cavity [paper: p.5; p.3 Fig. 1(b)]: MWG (N) + straight Lwg + MWG (N); reflector period, W, apodization, duty and
offset not stated for the reflectors ([assumed] as the filter, config/cells.yaml mwg_fp).
"""

from __future__ import annotations

import math

import gdsfactory as gf

from .common import add_region, layer, params, region


def _grating_polys(x0: float, period: float, n: int, delta0: float, b: float, w: float, duty: float,
                   offset: float) -> list[list[tuple[float, float]]]:
    length = n * period
    polys = [[(x0, -w / 2), (x0 + length, -w / 2), (x0 + length, w / 2), (x0, w / 2)]]
    half = duty * period / 2
    for i in range(1, n + 1):
        d = delta0 * math.exp(-b * (i - n / 2) ** 2 / n**2)
        for sign, shift in ((1, -offset / 2), (-1, offset / 2)):
            xc = (i - 0.5 + shift) * period
            xa, xb = max(0.0, xc - half), min(length, xc + half)
            y0 = sign * w / 2
            y1 = sign * (w / 2 + d)
            polys.append([(x0 + xa, y0), (x0 + xb, y0), (x0 + xb, y1), (x0 + xa, y1)])
    return polys


def _ports(c: gf.Component, length: float, w: float) -> None:
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(length, 0.0), width=w, orientation=0, layer=layer("WG"))


@gf.cell
def mwg_filter(channel: int) -> gf.Component:
    """WDM filter MWG of channel 1-4 (period from config/cells.yaml mwg_filter.periods)."""
    p = params("mwg_filter")
    period = float(p["periods"][channel - 1])
    c = gf.Component()
    add_region(c, region(_grating_polys(0.0, period, int(p["N"]), p["delta0"], p["b"], p["W"], p["duty"],
                                        p["offset_periods"])), "WG")
    length = int(p["N"]) * period
    _ports(c, length, p["W"])
    c.info["length"] = length
    c.info["period"] = period
    return c


@gf.cell
def fp_cavity(channel: int) -> gf.Component:
    """2 x 2 FP cavity of modulator 1-4: reflector MWG, straight Lwg, reflector MWG (one merged polygon)."""
    p = params("mwg_fp")
    period = float(p["periods"][channel - 1])
    n = int(p["N"])
    lg = n * period
    w = p["W"]
    polys = _grating_polys(0.0, period, n, p["delta0"], p["b"], w, p["duty"], p["offset_periods"])
    polys.append([(lg, -w / 2), (lg + p["Lwg"], -w / 2), (lg + p["Lwg"], w / 2), (lg, w / 2)])
    polys += _grating_polys(lg + p["Lwg"], period, n, p["delta0"], p["b"], w, p["duty"], p["offset_periods"])
    c = gf.Component()
    add_region(c, region(polys), "WG")
    length = 2 * lg + p["Lwg"]
    _ports(c, length, w)
    c.info["length"] = length
    c.info["period"] = period
    return c
