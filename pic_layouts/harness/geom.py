"""Image px <-> GDS um on the active chip config (one knob: scale.yaml um_per_px), plus small bbox helpers.

Frame: image px are full-resolution display-orientation px of the chip picture (x right, y down); picture measurements
stay in these raw px. GDS um: origin at the image bottom-left corner, x right, y up:
    x_um = x_px * s,   y_um = (H - y_px) * s,   s = um_per_px (config/scale.yaml), H = image_px.height,
after first rotating the raw point about the image centre (W/2, H/2) by scale.yaml rotation_deg (optional, default 0;
degrees CCW on screen by which the picture must be rotated to match the layout, the sign of PIL Image.rotate). bbox
conversions return the axis-aligned box of the 4 converted corners. Details: chipcfg.Frame.
Never hard-code s; convert only through these functions (or `chipcfg.active().frame`).
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Any

import numpy as np

from .chipcfg import active


def um_per_px() -> float:
    return active().um_per_px()


def px_to_um(x: float, y: float) -> tuple[float, float]:
    return active().frame.px_to_um(x, y)


def um_to_px(x: float, y: float) -> tuple[float, float]:
    return active().frame.um_to_px(x, y)


def pts_px_to_um(pts: Iterable[Iterable[float]]) -> np.ndarray:
    """(N, 2) image px -> (N, 2) GDS um."""
    return active().frame.pts_px_to_um(pts)


def pts_um_to_px(pts: Iterable[Iterable[float]]) -> np.ndarray:
    return active().frame.pts_um_to_px(pts)


def len_px_to_um(d: float) -> float:
    return active().frame.len_px_to_um(d)


def len_um_to_px(d: float) -> float:
    return active().frame.len_um_to_px(d)


def bbox_px_to_um(bbox_px: Iterable[float]) -> tuple[float, float, float, float]:
    return active().frame.bbox_px_to_um(bbox_px)


def bbox_um_to_px(bbox_um: Iterable[float]) -> tuple[float, float, float, float]:
    return active().frame.bbox_um_to_px(bbox_um)


def pad_bbox(bbox_px: Iterable[float], pad: float) -> tuple[int, int, int, int]:
    x0, y0, x1, y1 = bbox_px
    return int(np.floor(x0 - pad)), int(np.floor(y0 - pad)), int(np.ceil(x1 + pad)), int(np.ceil(y1 + pad))


def shape_bbox_px(sh: dict[str, Any]) -> tuple[float, float, float, float]:
    """One picture shape in image px: {t: r, d: [x0, y0, x1, y1]} | {t: l, d: [[x, y], ...], w} (polyline, half
    width added) | {t: p, d: [[x, y], ...]} (polygon). Same convention as the Infinera map registry."""
    if sh["t"] == "r":
        x0, y0, x1, y1 = sh["d"]
        return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)
    a = np.asarray(sh["d"], dtype=float)
    h = float(sh.get("w", 0)) / 2
    return (float(a[:, 0].min() - h), float(a[:, 1].min() - h), float(a[:, 0].max() + h),
            float(a[:, 1].max() + h))


def shapes_bbox_px(shapes: Sequence[dict[str, Any]]) -> tuple[float, float, float, float]:
    """Union bbox (image px) of picture shapes."""
    bbs = [shape_bbox_px(s) for s in shapes]
    if not bbs:
        raise ValueError("no shapes")
    return min(b[0] for b in bbs), min(b[1] for b in bbs), max(b[2] for b in bbs), max(b[3] for b in bbs)
