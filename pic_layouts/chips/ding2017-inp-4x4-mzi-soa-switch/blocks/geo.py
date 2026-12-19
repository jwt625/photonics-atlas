"""Geometry of the switch in GDS um, from the picture anchors (config/placement.yaml, image px) and the unit-cell values
(config/cells.yaml) through the chip frame (config/scale.yaml). Readers: cells, blocks, build.py, netlist_gen.py, guards.

Frame: x right, y up; light runs from west to east in the input blocks (flow +1) and from east to west in the output
blocks (flow -1). Stage = one Mach-Zehnder switch with its two SOAs: 2 x 2 MMI (mmi1), two modulator arms (pm1 upper,
pm2 lower), 2 x 2 MMI (mmi2), two SOAs (soa1 upper, soa2 lower). The modulator of a stage is centred on its four round
pads, the SOAs on their L pads; the couplers sit at fixed distances from the modulator ends (cells.yaml mmi).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from typing import Any

import numpy as np

from pic_layouts.harness import chipcfg, geom

BLOCKS = ("in12", "in34", "out12", "out34")
LETTERS = ("a", "b", "c", "d")
STAGES = tuple(f"{b}_{k}" for b in BLOCKS for k in LETTERS)
LANE = {"in12": (1, 2), "in34": (3, 4), "out12": (1, 2), "out34": (3, 4)}  # lanes of a block (upper, lower) as labelled in Fig. 3


def raw() -> dict[str, Any]:
    return chipcfg.active().load("placement.yaml")


def cells() -> dict[str, Any]:
    return chipcfg.active().load("cells.yaml")


def s() -> float:
    return geom.um_per_px()


def P(x: float, y: float) -> np.ndarray:
    """Picture px -> GDS um (snapped to the 1 nm grid)."""
    return np.round(np.array(geom.px_to_um(float(x), float(y)), float), 3)


def X(x: float) -> float:
    return float(P(x, 0.0)[0])


def Y(y: float) -> float:
    return float(P(0.0, y)[1])


def L(px: float) -> float:
    return round(geom.len_px_to_um(float(px)), 3)


def snap(v: float) -> float:
    return round(float(v), 3)


def flow(stage: str) -> int:
    return 1 if stage.startswith("in") else -1


def block(stage: str) -> str:
    return stage.split("_")[0]


def wg_w() -> float:
    return float(cells()["waveguide"]["width_um"])


@dataclass(frozen=True)
class Stage:
    id: str
    f: int                     # +1 east, -1 west
    yc: float                  # lane centre (um)
    xc: float                  # modulator centre (um)
    lpm: float                 # modulator length (um)
    pitch: float               # arm pitch
    x_in: float                # modulator input end
    x_out: float               # modulator output end
    m1_in: float               # input face of mmi1 (flow side)
    m1_out: float              # output face of mmi1
    m2_in: float
    m2_out: float
    soa_len: float
    soa_x: float               # SOA (active) centre
    soa_in: float              # SOA cell input end (with transition)
    soa_out: float             # SOA cell output end
    soa_y: tuple[float, float]  # upper, lower
    pads: tuple[tuple[float, float], ...]  # upper-west, lower-west, upper-east, lower-east (um)

    def arm_y(self, k: int) -> float:
        return snap(self.yc + (self.pitch / 2 if k == 1 else -self.pitch / 2))

    def port_y(self, k: int) -> float:
        """y of MMI port k (1 upper, 2 lower)."""
        off = float(cells()["mmi"]["port_offset_um"])
        return snap(self.yc + (off if k == 1 else -off))


@cache
def stage(sid: str) -> Stage:
    st = raw()["stages"][sid]
    c = cells()
    f = flow(sid)
    pads = [P(*p) for p in st["pads"]]
    yc = snap(np.mean([p[1] for p in pads]))
    xc = snap(np.mean([p[0] for p in pads]))
    lpm = float(c["pm"][f"length_{int(st['pm'])}_um"])
    pitch = float(c["pm"]["arm_pitch_um"])
    m = c["mmi"]
    fan, lm = float(m["fan_um"]), float(m["length_um"])
    x_in, x_out = snap(xc - f * lpm / 2), snap(xc + f * lpm / 2)
    m1_out = snap(x_in - f * fan)
    m1_in = snap(m1_out - f * lm)
    m2_in = snap(x_out + f * fan)
    m2_out = snap(m2_in + f * lm)
    sl = float(c["soa"][f"length_{int(st['soa'])}_um"])
    tr = float(c["soa"]["transition_um"])
    sx = X(st["lpad_x"])
    soa_in, soa_out = snap(sx - f * (sl / 2 + tr)), snap(sx + f * (sl / 2 + tr))
    return Stage(sid, f, yc, xc, lpm, pitch, x_in, x_out, m1_in, m1_out, m2_in, m2_out, sl, sx, soa_in, soa_out,
                 (Y(st["soa_y"][0]), Y(st["soa_y"][1])), tuple((float(p[0]), float(p[1])) for p in pads))


def die_um() -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = chipcfg.active().die_bbox_px()
    a, b = P(x0, y1), P(x1, y0)
    return float(a[0]), float(a[1]), float(b[0]), float(b[1])


def west_edge() -> float:
    return die_um()[0]


def facet_y(sid: str, k: int) -> float:
    """Input facet guides of the first stages of the input blocks (k = 1 upper, 2 lower)."""
    st = stage(sid)
    h = L(float(raw()["facet_pitch_px"])) / 2
    return snap(st.yc + (h if k == 1 else -h))


def crossing(blk: str) -> np.ndarray:
    return P(*raw()["crossings"][blk])


def vertical(src: str) -> float:
    return X(raw()["shuffle"]["verticals"][src])


def level(dst: str) -> float:
    return Y(raw()["shuffle"]["levels"][dst])


# shuffle: IN-block output (stage + SOA) -> OUT-block input (stage + MMI port), from the layout drawing Fig. 3(a)
SHUFFLE = (
    ("in12_c", 1, "out34_b", 2),
    ("in12_c", 2, "out12_b", 2),
    ("in12_d", 1, "out34_a", 2),
    ("in12_d", 2, "out12_a", 2),
    ("in34_c", 1, "out34_b", 1),
    ("in34_c", 2, "out12_b", 1),
    ("in34_d", 1, "out34_a", 1),
    ("in34_d", 2, "out12_a", 1),
)


def mark_box(name: str) -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = raw()["marks"][name]
    return x0, y0, x1, y1
