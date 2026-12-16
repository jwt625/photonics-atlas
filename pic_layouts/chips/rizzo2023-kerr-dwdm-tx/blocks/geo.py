"""Shared geometry (GDS um) of the device ports that two blocks must meet: modulators, RF pads, phase-shifter leads,
splitter ports. Used by the optical and d.c. blocks, netlist_gen.py and build.py's seam checks. Everything derives from
config/placement.yaml (px) and config/cells.yaml (um).
"""

from __future__ import annotations

import numpy as np

from ..cells import devices as dv
from ..cells.common import params
from .plan import P, X, Y, raw

BANKS = ("A", "B", "C", "D")
N_MOD = 8
RMZI = ("L1", "L2U", "L2L", "U1", "U2U", "U2L")


def rotated(b: str) -> bool:
    return b in raw()["banks"]["rotated"]


def has_leads(b: str, k: int) -> bool:
    return f"{b}{k}" not in raw()["banks"]["no_leads"]


def mod_x_px(k: int) -> float:
    bk = raw()["banks"]
    return float(bk["mod_x0"]) + float(bk["mod_dx"]) * (k - 1)


def mod_centre(b: str, k: int) -> np.ndarray:
    return np.round(P(mod_x_px(k), raw()["banks"]["disk_y"][b]), 3)


def mod_to_die(b: str, k: int, xy) -> np.ndarray:
    s = -1.0 if rotated(b) else 1.0
    return mod_centre(b, k) + s * np.round(np.asarray(xy, float), 3)


def bus_y(b: str) -> float:
    q = dv.mod_px()
    return float(mod_to_die(b, 1, (0.0, q.y(params("modulator")["bus_y_px"])))[1])


def bus_end(b: str, k: int, side: str) -> np.ndarray:
    """West ('w') or east ('e') bus port of modulator k of bank b."""
    h = float(params("modulator")["bus_half_um"])
    return np.array([mod_centre(b, k)[0] + (h if side == "e" else -h), bus_y(b)])


def mod_port(b: str, k: int, port: str) -> np.ndarray:
    x, y, _ = dv.mod_lead_ports()[port]
    return mod_to_die(b, k, (x, y))


def tap_split_port(b: str, which: str) -> np.ndarray:
    """Port of the bus-tap splitter: sw, nw, ne, se."""
    c = P(*raw()["loops"]["tap_split"][b])
    return c + split4_off(which)


def split4_off(which: str) -> np.ndarray:
    h, d = dv.split4_half(), float(params("split4")["port_dy_um"])
    return np.array([h if which[1] == "e" else -h, d if which[0] == "n" else -d])


def rmzi_origin(u: str) -> np.ndarray:
    r = raw()["rmzi"][u]
    return np.round(P(r["x"], r["y"]), 3)


def rmzi_sign(u: str) -> float:
    return -1.0 if raw()["rmzi"][u]["mirror"] else 1.0


def rmzi_to_die(u: str, xy) -> np.ndarray:
    return rmzi_origin(u) + np.array([float(xy[0]), rmzi_sign(u) * float(xy[1])])


def rmzi_px() -> dv.Px:
    return dv.Px(params("rmzi")["origin_px"], dv.scale("interleaver"))


def rmzi_split3_x() -> float:
    return rmzi_px().x(params("rmzi")["split3_x_px"])


def rmzi_in(u: str) -> np.ndarray:
    """East port of the cell (three-port splitter input)."""
    return rmzi_to_die(u, (rmzi_split3_x() + dv.split3_in_x(), 0.0))


def rmzi_split(u: str, which: str) -> np.ndarray:
    """West port of the four-port splitter: 'n' or 's' on the die."""
    return rmzi_origin(u) + split4_off(which + "w")


def rmzi_heater_y(which: str) -> float:
    p = params("rmzi")
    return round(rmzi_px().y(p["top"]["a"][-1][1] if which == "arm" else p["ring"]["right"][-1][1]), 3)


def heater_port(u: str, which: str, port: str) -> np.ndarray:
    """Lead port e1 (west) / e2 (east) of the arm or ring phase shifter: leads away from the cell axis."""
    p = params("rmzi")
    xc = rmzi_px().x(p["top"]["heater_x"] if which == "arm" else p["ring"]["heater_x"])
    dx = dv.phase_shifter_lead_x()[0 if port == "e1" else 1]
    ye = float(params("phase_shifter")["lead_end_um"])
    y = rmzi_heater_y(which) + (-ye if which == "arm" else ye)
    return rmzi_to_die(u, (round(xc, 3) + round(dx, 3), y))  # on the 1 nm grid, as the placed cells


def device_port(ref: str) -> tuple[np.ndarray, str]:
    """Position and kind ('mod' or 'heater') of a d.c. trace target such as modA1.e2 or U2U_ring.e1."""
    dev, port = ref.split(".")
    if dev.startswith("mod"):
        return mod_port(dev[3], int(dev[4:]), port), "mod"
    u, which = dev.rsplit("_", 1)
    return heater_port(u, which, port), "heater"


def ec_si(k: int) -> np.ndarray:
    e = raw()["edge"]
    return P(e["x_si"], e["y"][k - 1])


__all__ = ["X", "Y"]
