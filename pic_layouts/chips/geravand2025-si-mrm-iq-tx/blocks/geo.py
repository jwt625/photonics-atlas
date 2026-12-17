"""Device table of the top-level blocks and the port positions (GDS um) that blocks share. Used by the blocks,
build.py's seam checks and netlist_gen.py. Everything derives from config/placement.yaml (px) and config/cells.yaml (um).
"""

from __future__ import annotations

import math
from functools import cache

import numpy as np

from ..cells import devices as dv
from ..cells.common import params
from .plan import P, X, Y, raw

RINGS = (1, 2, 3, 4)
TCS = (1, 2, 3)


def level(field: int, arm: int) -> float:
    """GDS y of arm 1-4 in field 0-3 (between two steps). Right of the last step the couplers set the height."""
    if field == 3:
        return round(float(tc_centre(1 if arm < 3 else 2)[1]) + (2 * axis() if arm in (1, 3) else 0.0), 3)
    return Y(raw()["arms"]["levels"][field][arm - 1])


def axis() -> float:
    return float(params("tunable_coupler")["axis_um"])


def tc_centre(i: int) -> np.ndarray:
    t = raw()["tunable_couplers"]
    return np.round(P(t["x"][i - 1], t["base_y"]) + [0.0, 2 * axis() * t["step"][i - 1]], 3)


def tc_port(dev: str, p: str) -> np.ndarray:
    """Port of a four-port coupler inside a tunable coupler, e.g. ("tc1_cw", "o2")."""
    return tc_centre(int(dev[2])) + tc_parts()[dev[4:]] + dv.split4_off(SPLIT[p])


def tc_lead(ref: str) -> list[np.ndarray]:
    """Corner points of the outer guide of a tunable coupler: coupler port, vertical run, height of the arm."""
    dev, p = ref.split(".")
    q, c = tc_port(dev, p), tc_centre(int(dev[2]))
    sx = -1.0 if dev.endswith("cw") else 1.0
    x = round(float(c[0] + tc_parts()[dev[4:]][0] + sx * float(params("tunable_coupler")["vert_dx_um"])), 3)
    return [q, np.array([x, q[1]]), np.array([x, c[1] + (2 * axis() if SPLIT[p][0] == "n" else 0.0)])]


def ring_centre(k: int) -> np.ndarray:
    return np.round([X(raw()["rings"]["x"][k - 1]), level(k - 1, k) + dv.bus_dy()], 3)


def ring_port(k: int, port: str) -> np.ndarray:
    h = float(params("modulator")["bus_half_um"])
    return ring_centre(k) + [h if port == "o_e" else -h, -dv.bus_dy()]


def ps_centre(k: int) -> np.ndarray:
    p = raw()["phase_shifters"]
    if k <= 4:
        return np.array([X(p["arm_x"]), level(0, k)])
    return np.array([X(p["iq_x"]), split_port("l", "nw")[1]])


def split_centre(u: str) -> np.ndarray:
    c = raw()["combiners"]
    return P(c["x"][u], c["y"][u])


def split_port(u: str, which: str) -> np.ndarray:
    return split_centre(u) + dv.split4_off(which)


def gc_neck(k: int) -> np.ndarray:
    g = raw()["gratings"]
    return P(g["col1_x"], g["col1_y"][k - 1]) if k <= 8 else P(g["col2_x"], g["col2_y"][k - 9])


def ec_x() -> float:
    return round(X(raw()["edge_couplers"]["facet_x"]) - float(params("edge_coupler")["taper_um"]), 3)


def ec_port(k: int) -> np.ndarray:
    return np.array([ec_x(), Y(raw()["edge_couplers"]["y"][k - 1])])


def ret_port(k: int, end: str) -> np.ndarray:
    r = raw()["returns"]
    return P(r["wide_x"][0 if end == "w" else 1], r["y"][k - 1])


SPLIT = {"o1": "sw", "o2": "nw", "o3": "ne", "o4": "se"}


def port(ref: str) -> np.ndarray:
    """Die position of an optical port given as netlist reference, e.g. comb_u.o3, tc1_cw.o2, mrm2_mod.o1."""
    dev, p = ref.split(".")
    if dev.startswith("comb_"):
        return split_port(dev[5:], SPLIT[p])
    if dev.startswith("ps"):
        return ps_centre(int(dev[2:])) + [(-1 if p == "o1" else 1) * dv.ps_half(), 0.0]
    if dev.startswith("gc"):
        return gc_neck(int(dev[2:]))
    if dev.startswith("ec"):
        return ec_port(int(dev[2:]))
    if dev.startswith("ret"):
        return ret_port(int(dev[3:]), "w" if p == "o1" else "e")
    if dev.startswith("tc"):
        return tc_port(dev, p)
    if dev.startswith("mrm"):
        return ring_port(int(dev[3]), "o_w" if p == "o1" else "o_e")
    raise KeyError(ref)


def el_port(ref: str) -> np.ndarray:
    """Die position of a d.c. lead port: ps1.e1, tc2.e2, mrm3.e1 / e2 (heater), mrm3.e3 / e4 (photodetector)."""
    dev, p = ref.split(".")
    i = int(dev[-1])
    if dev.startswith("ps"):
        return ps_centre(i) + dv.ps_port(p)
    if dev.startswith("tc"):
        return tc_centre(i) + dv.ps_port(p)
    if p in ("e1", "e2"):
        return ring_centre(i) + dv.mod_heater_port(p)
    return ring_centre(i) + np.array(params("unit")["pd_um"]) + dv.pd_port({"e3": "e1", "e4": "e2"}[p])


# ---------------------------------------------------------------- parts inside the two repeated cells (local um)
@cache
def tc_parts() -> dict[str, np.ndarray]:
    x = float(params("tunable_coupler")["coupler_x_um"])
    return {"cw": np.array([-x, axis()]), "ce": np.array([x, axis()]), "ht": np.zeros(2)}


def tc_routes() -> dict[str, tuple[str, str, list]]:
    """id -> (from, to, corner points) of the two guides between the couplers; the outer guides are routes on the die."""
    v, a = float(params("tunable_coupler")["vert_dx_um"]), axis()
    p = tc_parts()
    cw, ce = (lambda w: p["cw"] + dv.split4_off(w)), (lambda w: p["ce"] + dv.split4_off(w))
    xl, xr = p["cw"][0], p["ce"][0]
    h = dv.ps_half()

    def z(q0, x, y1, q1):
        return [q0, np.array([x, q0[1]]), np.array([x, y1]), np.array(q1, float)]

    top = 2 * a
    return {
        "h1": ("cw.o4", "ht.o1", z(cw("se"), xl + v, 0.0, (-h, 0.0))),
        "h2": ("ce.o1", "ht.o2", z(ce("sw"), xr - v, 0.0, (h, 0.0))),
        "up": ("cw.o3", "ce.o2", [*z(cw("ne"), xl + v, top, (xr - v, top)), np.array([xr - v, ce("nw")[1]]), ce("nw")]),
    }


@cache
def mrm_parts() -> dict[str, np.ndarray]:
    u, m, r = params("unit"), params("modulator"), params("rf_pad")
    pd = np.array(u["pd_um"], float)
    y = pad_dy()
    return {
        "mod": np.zeros(2),
        "term": np.array([-float(m["bus_half_um"]), dv.bus_dy()]),
        "pd": pd,
        "refl": np.array([float(u["reflector_x_um"]), pd[1]]),
        "rf_g1": np.array([-float(r["pitch_um"]), y]),
        "rf_s": np.array([0.0, y]),
        "rf_g2": np.array([float(r["pitch_um"]), y]),
    }


def pad_dy() -> float:
    """Ring centre to the lower edge of the pad openings (mean of the four units; one cell for all)."""
    b = Y(params("rf_pad")["bottom_px"])
    return round(float(np.mean([b - ring_centre(k)[1] for k in RINGS])), 3)


def pad_length() -> float:
    from pic_layouts.harness import geom

    r = params("rf_pad")
    return round(geom.len_px_to_um(float(r["bottom_px"]) - float(r["top_px"])), 3)


def mrm_routes() -> dict[str, tuple[str, str, list]]:
    u, p = params("unit"), mrm_parts()
    h, x = float(params("modulator")["bus_half_um"]), float(u["drop_x_um"])
    yb, yp = dv.bus_dy(), p["pd"][1]
    a, b = np.array([h, yb]), p["pd"] - [dv.pd_half(), 0.0]
    return {
        "drop": ("mod.o4", "pd.o1", [a, np.array([x, yb]), np.array([x, yp]), b]),
        "pdo": ("pd.o2", "refl.o1", [p["pd"] + [dv.pd_half(), 0.0], p["refl"] - [float(params("reflector")["in_um"]), 0.0]]),
    }


def column_spans(c: dict) -> list[tuple[float, float]]:
    """Openings (y0, y1) of one trench column in um, cut at every arm it meets; without the short piece at its end."""
    return [s for s in _spans(c) if s[1] - s[0] >= float(params("trench")["short_below_um"])]


def column_short(c: dict) -> list[tuple[float, float]]:
    """Short piece below the lowest guide, where the sloped rims meet and no opening is left."""
    return [s for s in _spans(c) if s[1] - s[0] < float(params("trench")["short_below_um"])]


def _spans(c: dict) -> list[tuple[float, float]]:
    g = float(params("trench")["guide_gap_um"])
    top, bot = Y(c["top"]), Y(c["bottom"])
    out, hi = [], top
    for arm in (1, 2, 3, 4):
        y = level(c["field"], arm)
        if y - g > hi or y + g < bot:
            continue
        if y + g < hi:
            out.append((round(y + g, 3), round(hi, 3)))
        hi = y - g
    if hi > bot:
        out.append((round(bot, 3), round(hi, 3)))
    return out


__all__ = ["X", "Y", "math"]
