"""Picture enhancement for reading features (edges, gaps, faint waveguides) on a chip picture.

Recipe (generalized from the murakowski2024 measurement script), in order:
1. per-channel percentile stretch: the `lo` / `hi` percentiles (default 2 / 99 %) of each channel over a stats region
   (default: the scale.yaml die box; the whole picture when die_px is not set) map to 0 / 1, clipped; optional mask
   that drops near-white px (figure margin) from the statistics (`white`: max channel >= white is ignored);
2. optional CLAHE (scikit-image equalize_adapthist, clip 0.015, kernel 96 px);
3. gamma (default 0.7, brightens dark detail);
4. unsharp mask: a + amount * (a - gaussian(a, sigma)), amount 0.6, sigma 1.5 px, clipped to [0, 1].
The output is for reading only: measure positions on it, never intensities.

API: enhance(img, region=None, lo=2, hi=99, white=None, gamma=0.7, amount=0.6, sigma=1.5, clahe=False, ...) ->
float array in [0, 1], same shape as img (uint8 / uint16 / float 0..1, H x W or H x W x C); stretch_limits(...).

CLI (repository root):
    uv run python -m pic_layouts.harness.enhance --chip DIR --out PNG [--bbox x0 y0 x1 y1 --scale S]
        [--region x0 y0 x1 y1] [--lo 2] [--hi 99] [--mask-white 0.85] [--gamma 0.7] [--amount 0.6] [--sigma 1.5]
        [--clahe] [--clahe-clip 0.015] [--clahe-kernel 96]
Without --bbox: a full enhanced copy, same size as the picture (image_px), usable as `render --picture PNG`
(pictures up to tiles.HUGE_PX). With --bbox: the enhanced crop (raw image px; statistics still from the stats
region), upscaled by --scale (Lanczos). CLAHE on a crop differs slightly from CLAHE on the full picture (local tiles).
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from . import tiles
from .chipcfg import ChipConfig

MAX_STATS_PX = 64_000_000  # largest stats region read at full resolution


def _skimage() -> tuple[Any, Any]:
    try:
        from skimage import exposure, filters
    except ImportError as e:  # pragma: no cover
        raise ImportError("enhance needs scikit-image (layout extra: uv sync --extra layout --extra dev --inexact)") from e
    return exposure, filters


def as_float(img: np.ndarray) -> np.ndarray:
    """uint8 / uint16 / bool -> float64 in [0, 1]; float input is taken as already in [0, 1]."""
    a = np.asarray(img)
    if a.dtype == bool:
        return a.astype(float)
    if np.issubdtype(a.dtype, np.integer):
        return a.astype(float) / float(np.iinfo(a.dtype).max)
    return a.astype(float)


def stretch_limits(img: np.ndarray, region: Sequence[float] | None = None, lo: float = 2.0, hi: float = 99.0,
                   white: float | None = None) -> np.ndarray:
    """(2, C) per-channel values at the lo / hi percentiles over region (x0, y0, x1, y1) px of img (default: all),
    ignoring px whose max channel is >= white (when given)."""
    a = as_float(img)
    a = a[..., None] if a.ndim == 2 else a
    if region is not None:
        x0, y0, x1, y1 = (int(round(v)) for v in region)
        a = a[max(0, y0):max(0, y1), max(0, x0):max(0, x1)]
    keep = np.ones(a.shape[:2], bool) if white is None else a.max(-1) < white
    if not keep.any():
        raise ValueError("stretch_limits: no px left in the stats region (region empty or all near-white)")
    out = np.empty((2, a.shape[-1]))
    for c in range(a.shape[-1]):
        out[:, c] = np.percentile(a[..., c][keep], [lo, hi])
    return out


def enhance(img: np.ndarray, region: Sequence[float] | None = None, lo: float = 2.0, hi: float = 99.0,
            white: float | None = None, gamma: float = 0.7, amount: float = 0.6, sigma: float = 1.5,
            clahe: bool = False, clahe_clip: float = 0.015, clahe_kernel: int = 96,
            limits: np.ndarray | None = None) -> np.ndarray:
    """Enhanced copy of img (float in [0, 1], same shape). limits: precomputed stretch_limits (e.g. from the die box
    when img is a crop); otherwise computed over `region` of img."""
    a = as_float(img)
    gray = a.ndim == 2
    a = a[..., None].copy() if gray else a.copy()
    lim = stretch_limits(a, region, lo, hi, white) if limits is None else np.asarray(limits, float)
    for c in range(a.shape[-1]):
        lo_v, hi_v = lim[0, c], lim[1, c]
        a[..., c] = np.clip((a[..., c] - lo_v) / max(hi_v - lo_v, 1e-12), 0, 1)
    if clahe or amount:
        exposure, filters = _skimage()
    if clahe:
        a = exposure.equalize_adapthist(a[..., 0] if gray else a, clip_limit=clahe_clip, kernel_size=clahe_kernel)
        a = a[..., None] if gray else a
    if gamma != 1.0:
        a = a ** gamma
    if amount:
        a = np.clip(a + amount * (a - filters.gaussian(a, sigma=sigma, channel_axis=-1)), 0, 1)
    out: np.ndarray = a[..., 0] if gray else a
    return out


def to_uint8(a: np.ndarray) -> np.ndarray:
    return np.asarray(np.clip(np.round(a * 255), 0, 255), np.uint8)


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chip", required=True, help="chip folder (config/scale.yaml: image, image_px, die_px)")
    ap.add_argument("--out", required=True, help="output PNG")
    ap.add_argument("--bbox", nargs=4, type=float, metavar=("X0", "Y0", "X1", "Y1"), help="crop (raw image px)")
    ap.add_argument("--scale", type=float, default=1.0, help="--bbox crop upscale factor (Lanczos)")
    ap.add_argument("--region", nargs=4, type=float, metavar=("X0", "Y0", "X1", "Y1"),
                    help="stats region (default: die box, else the whole picture)")
    ap.add_argument("--lo", type=float, default=2.0, help="low percentile -> 0")
    ap.add_argument("--hi", type=float, default=99.0, help="high percentile -> 1")
    ap.add_argument("--mask-white", type=float, default=None, help="ignore px with max channel >= this (0..1)")
    ap.add_argument("--gamma", type=float, default=0.7)
    ap.add_argument("--amount", type=float, default=0.6, help="unsharp-mask amount (0 = off)")
    ap.add_argument("--sigma", type=float, default=1.5, help="unsharp-mask gaussian sigma (px)")
    ap.add_argument("--clahe", action="store_true", help="CLAHE (scikit-image equalize_adapthist)")
    ap.add_argument("--clahe-clip", type=float, default=0.015)
    ap.add_argument("--clahe-kernel", type=int, default=96)
    a = ap.parse_args(argv)
    cfg = ChipConfig(a.chip)
    w, h = cfg.image_size()
    if a.region is not None:
        region = tuple(a.region)
    elif "die_px" in cfg.scale:
        region = cfg.die_bbox_px()
    else:
        region = (0.0, 0.0, float(w), float(h))
        print("stats region: whole picture (scale.yaml die_px not set)")
    kw: dict[str, Any] = dict(gamma=a.gamma, amount=a.amount, sigma=a.sigma, clahe=a.clahe, clahe_clip=a.clahe_clip,
                              clahe_kernel=a.clahe_kernel)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if a.bbox is None:
        if w * h > tiles.HUGE_PX:
            raise ValueError(f"picture is {w} x {h} px: a full enhanced copy above {tiles.HUGE_PX / 1e6:.0f} Mpx is "
                             "not written; use --bbox")
        img = np.asarray(tiles.crop(0, 0, w, h, cfg=cfg))
        e = enhance(img, region=region, lo=a.lo, hi=a.hi, white=a.mask_white, **kw)
        Image.fromarray(to_uint8(e)).save(out)
        print(f"enhanced copy -> {out} ({w} x {h})")
        return
    rx0, ry0, rx1, ry1 = region
    if (rx1 - rx0) * (ry1 - ry0) > MAX_STATS_PX:
        raise ValueError(f"stats region {region} is above {MAX_STATS_PX / 1e6:.0f} Mpx: pass a smaller --region")
    lim = stretch_limits(np.asarray(tiles.crop(rx0, ry0, rx1, ry1, cfg=cfg)), None, a.lo, a.hi, a.mask_white)
    x0, y0, x1, y1 = (int(round(v)) for v in a.bbox)
    pad = int(np.ceil(4 * a.sigma)) + 1  # unsharp-mask context outside the crop
    img = np.asarray(tiles.crop(x0 - pad, y0 - pad, x1 + pad, y1 + pad, cfg=cfg))
    e = enhance(img, limits=lim, **kw)[pad:pad + (y1 - y0), pad:pad + (x1 - x0)]
    im = Image.fromarray(to_uint8(e))
    if a.scale != 1.0:
        im = im.resize((max(1, round(im.width * a.scale)), max(1, round(im.height * a.scale))),
                       Image.Resampling.LANCZOS)
    im.save(out)
    print(f"enhanced crop -> {out} ({im.width} x {im.height})")


if __name__ == "__main__":
    main()
