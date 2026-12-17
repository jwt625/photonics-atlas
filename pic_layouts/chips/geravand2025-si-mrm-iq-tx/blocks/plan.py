"""Placement plan: the picture anchors of config/placement.yaml in GDS um.

The yaml positions count from the picture corner (an integer is a pixel edge), as the chip frame does: x_um = x_px s,
y_um = (H - y_px) s (scale.yaml um_per_px). P snaps to the 1 nm grid.
"""

from __future__ import annotations

from functools import cache
from typing import Any

import numpy as np

from pic_layouts.harness import chipcfg, geom


def P(x: float, y: float) -> np.ndarray:
    return np.round(np.array(geom.px_to_um(float(x), float(y))), 3)


def L(d: float) -> float:
    return geom.len_px_to_um(float(d))


def Y(y: float) -> float:
    return float(P(0.0, y)[1])


def X(x: float) -> float:
    return float(P(x, 0.0)[0])


@cache
def raw() -> dict[str, Any]:
    return chipcfg.active().load("placement.yaml")
