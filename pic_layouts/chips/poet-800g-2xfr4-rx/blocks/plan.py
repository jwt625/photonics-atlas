"""Placement plan: the picture anchors of config/placement.yaml (image px of the deskewed picture) in GDS um.

Conversions go through the active chip frame (scale.yaml um_per_px; x_um = x_px s, y_um = (H - y_px) s), so
headings flip sign: the yaml headings are already degrees counter-clockwise on screen, which is the GDS sense.
"""

from __future__ import annotations

from functools import cache
from typing import Any

import numpy as np

from pic_layouts.harness import chipcfg, geom


def P(x: float, y: float) -> np.ndarray:
    return np.array(geom.px_to_um(float(x), float(y)))


def L(d: float) -> float:
    return geom.len_px_to_um(float(d))


def Y(y: float) -> float:
    return float(geom.px_to_um(0.0, float(y))[1])


def X(x: float) -> float:
    return float(geom.px_to_um(float(x), 0.0)[0])


@cache
def raw() -> dict[str, Any]:
    return chipcfg.active().load("placement.yaml")


def die_box_um() -> tuple[float, float, float, float]:
    return geom.bbox_px_to_um(chipcfg.active().die_bbox_px())
