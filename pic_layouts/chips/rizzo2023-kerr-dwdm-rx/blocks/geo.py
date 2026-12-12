"""Shared geometry (GDS um) of the device ports that two blocks must meet: filter heater leads, photodiode contacts,
monitor photodiode contacts, de-interleaver heater leads. Used by the bank, de-interleaver, monitor and d.c. blocks and
by build.py's seam checks. Everything derives from config/placement.yaml (px) and config/cells.yaml (um).
"""

from __future__ import annotations

import numpy as np

from ..cells.common import params
from .plan import P, X, Y, raw

BANKS = ("A", "B", "C", "D")
N_COL = 8


def wg_w() -> float:
    return float(params("waveguide")["width_um"])


def ring_offset() -> float:
    """Ring centre above its bus line (um): the bus runs this far below the centre away from the ring."""
    return -float(params("ring")["bus_y_um"])


def bus_half() -> float:
    return float(params("ring")["bus_half_um"])


def bus_in(b: str) -> np.ndarray:
    """Bus input port (o1) of filter 1 of bank b: the seam between the de-interleaver feed and the bank."""
    return np.array([ring_centre(b, 1)[0] - bus_half(), bus_y(b)])


def bus_y(b: str) -> float:
    return Y(raw()["banks"]["bus_y"][b])


def col_x_px(k: int) -> float:
    return float(raw()["banks"]["col_x"][k - 1])


def ring_x_px(k: int) -> float:
    return col_x_px(k) + float(raw()["banks"]["ring_dx"])


def ring_centre(b: str, k: int) -> np.ndarray:
    return np.array([X(ring_x_px(k)), bus_y(b) + ring_offset()])


def ring_ports(b: str, k: int) -> dict[str, np.ndarray]:
    """Heater lead ports e1 (upper) / e2 (lower), facing west (centres of the wide lead stubs)."""
    p = params("ring")
    c = ring_centre(b, k)
    lx = float(p["lead_x_um"])
    l1, l2 = [float(t) for t in p["lead1"][0]], [float(t) for t in p["lead2"][0]]
    return {"e1": c + [lx, (l1[1] + l1[3]) / 2], "e2": c + [lx, (l2[1] + l2[3]) / 2]}


def heater_roles(b: str) -> tuple[str, str]:
    """(signal port, ground port) of the filter heaters of bank b: the signal trace comes from the top pad row for
    banks A and B and lands on the upper lead; from the bottom row for C and D, on the lower lead [measured]."""
    return ("e1", "e2") if b in ("A", "B") else ("e2", "e1")


def pd_origin(b: str, k: int) -> np.ndarray:
    """The photodiode cell is drawn in the ring frame: its origin is the ring centre."""
    return ring_centre(b, k)


def pd_ports(b: str, k: int) -> dict[str, np.ndarray]:
    from ..cells.devices import pd_entry

    p = params("pd")
    o = pd_origin(b, k)
    x1 = float(p["x_um"][1])
    return {
        "e1": o + [x1, float(p["e1_y_um"])],
        "e2": o + [x1, float(p["e2_y_um"])],
        "o1": o + pd_entry(p)[1],
    }


def rf_pad_centres(b: str, k: int) -> dict[str, np.ndarray]:
    rows = raw()["banks"]["pad_rows"][b]
    return {"top": P(col_x_px(k), rows[0]), "bot": P(col_x_px(k), rows[1])}


MONITORS = ("mon2", "monA", "monB", "monC", "monD")


def mon_frame(pre: str) -> tuple[np.ndarray, bool]:
    """Monitor frame of config/cells.yaml `monitor`: origin (um, the input splitter body centre) and whether the frame
    is mirrored (+y of the frame toward -y of the die: the bus monitors, whose contacts face the bottom pad rows)."""
    if pre == "mon2":
        m = raw()["mon2"]
        return np.array(P(m["splitter_x"], raw()["edge"]["y"][1]), float), False
    bk = raw()["banks"]
    return np.array(P(bk["mon_splitter_x"], bk["bus_y"][pre[-1]]), float), True


def mon_to_die(pre: str, xy) -> np.ndarray:
    o, mir = mon_frame(pre)
    return o + np.array([float(xy[0]), -float(xy[1]) if mir else float(xy[1])])


def mon_ports(pre: str) -> dict[str, np.ndarray]:
    """Contact ports e1, e2 of the monitor photodiode (um)."""
    p = params("monitor")
    top = float(p["bar_y_um"][1]) + float(p["stub_um"])
    return {
        f"e{j}": mon_to_die(pre, (float(p["bar_x_um"]) + float(x), top))
        for j, x in enumerate(p["contact_x_um"], start=1)
    }


def loop_heater_dims() -> dict[str, float]:
    p = params("loop_heater")
    return {
        "Lt": float(p["wide_len_um"]) + 2 * float(p["taper_um"]),
        "dx": float(p["lead_dx_um"]) / 2,
        "dy": float(p["finger_h_um"]) / 2 + float(p["lead_len_um"]),
    }


def stage_far_y(stage: str) -> float:
    return Y(raw()["deint"][stage]["far_y"])


def heater_origin(stage: str) -> np.ndarray:
    """o1 of the loop heater cell of a stage (west end of its widened waveguide) in um."""
    s = raw()["deint"][stage]
    cx = X((s["heater_x"][0] + s["heater_x"][1]) / 2)
    return np.array([cx - loop_heater_dims()["Lt"] / 2, stage_far_y(stage)])


def heater_ports(stage: str) -> dict[str, np.ndarray]:
    """Lead ports e1 (west) / e2 (east): below the loop for stages s1 and s2b, above for s2a (mirrored cell)."""
    d = loop_heater_dims()
    o = heater_origin(stage)
    cx = o[0] + d["Lt"] / 2
    sgn = 1.0 if stage == "s2a" else -1.0
    return {"e1": np.array([cx - d["dx"], o[1] + sgn * d["dy"]]), "e2": np.array([cx + d["dx"], o[1] + sgn * d["dy"]])}
