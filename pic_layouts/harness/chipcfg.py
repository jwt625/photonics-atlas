"""Per-chip configuration: the chip folder's `config/*.yaml`, loaded once and made active for the harness.

A chip folder (`pic_layouts/chips/<slug>/`) holds `config/` with assumptions only (no logic), every value tagged
(`[paper: ...]`, `[atlas: ...]`, `[measured: ...]`, `[estimate: ...]`, `[assumed]`; see CONVENTIONS.md):

    scale.yaml    um_per_px (the single px <-> um knob), image_px {width, height}, die_px (required:
                  {x: [x0, x1], y: [y0, y1]} or whole_image), optional rotation_deg (Frame), image, figure_bbox_px
    layers.yaml   layers {NAME: {layer: [L, D], desc}}, connectivity {conductors, vias}
    render.yaml   background + render classes (render.py, lyp.py)
    checks.yaml   containers regex, bends / metal / ports settings and allowlists (checks.py)
    lvs.yaml      LVS manifest export settings (lvs_export.py)
    lyp.yaml      KLayout layer properties choices (lyp.py)

Nothing falls back silently: a missing file or key raises when a module needs it. Every picture read for the chip
(image.path, tiles manifest, an alternate `render --picture`) must have exactly the image_px size (tiles.py raises).

Usage in chip code:
    from pic_layouts.harness import chipcfg
    cfg = chipcfg.use(Path(__file__).parent)        # chip folder or its config/ folder; becomes the active config
    cfg.layer("M3"); cfg.frame.px_to_um(x, y)
Harness modules read the active config through `chipcfg.active()` (one chip per process).
"""

from __future__ import annotations

from collections.abc import Iterable
from functools import cached_property
from pathlib import Path
from typing import Any

import numpy as np
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]


class Frame:
    """Image px <-> GDS um. Image px: full-resolution display-orientation px of the chip picture (x right, y down),
    continuous coordinates (pixel i spans [i, i + 1]). Picture measurements stay in these RAW image px.
    GDS um: origin at the image bottom-left corner, x right, y up. With rotation_deg = 0 (the default):
        x_um = x_px * s,   y_um = (H - y_px) * s,   s = um_per_px.
    rotation_deg (scale.yaml, optional): the angle in degrees, CCW on screen, by which the picture must be rotated
    about its centre (W/2, H/2) so its axes match the layout (same sign as PIL `Image.rotate(angle)`, i.e. the angle a
    deskewed copy made by `tiles deskew` uses). px -> um first rotates the raw point about the centre:
        x' = cx + dx cos(a) + dy sin(a),   y' = cy - dx sin(a) + dy cos(a),   (dx, dy) = (x - cx, y - cy)
    then applies the formula above to (x', y'); um -> px is the exact inverse. Lengths are unchanged by the rotation;
    bbox conversions return the axis-aligned box of the 4 converted corners. rotation_deg = 0 skips the rotation math
    (bit-identical to the plain formulas)."""

    def __init__(self, um_per_px: float, width_px: float, height_px: float, rotation_deg: float = 0.0):
        if not um_per_px > 0:
            raise ValueError(f"um_per_px must be positive, got {um_per_px!r}")
        self.s = float(um_per_px)
        self.w = float(width_px)
        self.h = float(height_px)
        self.rotation_deg = float(rotation_deg)
        self.cx, self.cy = self.w / 2, self.h / 2
        a = np.radians(self.rotation_deg)
        self._c, self._s = float(np.cos(a)), float(np.sin(a))

    # raw px <-> rotated (layout-aligned) px, about the image centre; only called when rotation_deg != 0
    def _rot(self, x: Any, y: Any) -> tuple[Any, Any]:
        dx, dy = x - self.cx, y - self.cy
        return self.cx + dx * self._c + dy * self._s, self.cy - dx * self._s + dy * self._c

    def _unrot(self, x: Any, y: Any) -> tuple[Any, Any]:
        dx, dy = x - self.cx, y - self.cy
        return self.cx + dx * self._c - dy * self._s, self.cy + dx * self._s + dy * self._c

    def px_to_um(self, x: float, y: float) -> tuple[float, float]:
        if self.rotation_deg:
            x, y = self._rot(x, y)
        return x * self.s, (self.h - y) * self.s

    def um_to_px(self, x: float, y: float) -> tuple[float, float]:
        if self.rotation_deg:
            return self._unrot(x / self.s, self.h - y / self.s)
        return x / self.s, self.h - y / self.s

    def pts_px_to_um(self, pts: Iterable[Iterable[float]]) -> np.ndarray:
        a = np.asarray(list(pts), dtype=float).reshape(-1, 2)
        if self.rotation_deg:
            x, y = self._rot(a[:, 0], a[:, 1])
            return np.column_stack([x * self.s, (self.h - y) * self.s])
        return np.column_stack([a[:, 0] * self.s, (self.h - a[:, 1]) * self.s])

    def pts_um_to_px(self, pts: Iterable[Iterable[float]]) -> np.ndarray:
        a = np.asarray(list(pts), dtype=float).reshape(-1, 2)
        if self.rotation_deg:
            return np.column_stack(self._unrot(a[:, 0] / self.s, self.h - a[:, 1] / self.s))
        return np.column_stack([a[:, 0] / self.s, self.h - a[:, 1] / self.s])

    def len_px_to_um(self, d: float) -> float:
        return d * self.s

    def len_um_to_px(self, d: float) -> float:
        return d / self.s

    def bbox_px_to_um(self, bbox_px: Iterable[float]) -> tuple[float, float, float, float]:
        """(x0, y0, x1, y1) image px (any corner order) -> (xmin, ymin, xmax, ymax) um (axis-aligned box of the 4
        converted corners when rotated)."""
        x0, y0, x1, y1 = bbox_px
        if self.rotation_deg:
            c = self.pts_px_to_um([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
            return float(c[:, 0].min()), float(c[:, 1].min()), float(c[:, 0].max()), float(c[:, 1].max())
        (ax, ay), (bx, by) = self.px_to_um(x0, y0), self.px_to_um(x1, y1)
        return min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)

    def bbox_um_to_px(self, bbox_um: Iterable[float]) -> tuple[float, float, float, float]:
        """(xmin, ymin, xmax, ymax) um -> (x0, y0, x1, y1) image px with y0 < y1 (axis-aligned box of the 4 converted
        corners when rotated)."""
        x0, y0, x1, y1 = bbox_um
        if self.rotation_deg:
            c = self.pts_um_to_px([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
            return float(c[:, 0].min()), float(c[:, 1].min()), float(c[:, 0].max()), float(c[:, 1].max())
        (ax, ay), (bx, by) = self.um_to_px(x0, y0), self.um_to_px(x1, y1)
        return min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)


def _num(v: Any, where: str) -> float:
    if isinstance(v, dict):
        v = v.get("value")
    if isinstance(v, bool) or not isinstance(v, int | float):
        raise ValueError(f"{where}: expected a number (or {{value: number}}), got {v!r}")
    return float(v)


class ChipConfig:
    """Loaded config of one chip folder. Files are read lazily, once."""

    def __init__(self, path: str | Path):
        p = Path(path).resolve()
        self.config_dir = p if p.name == "config" else p / "config"
        if not self.config_dir.is_dir():
            raise FileNotFoundError(f"{self.config_dir} is not a directory (expected <chip>/config)")
        self.chip_dir = self.config_dir.parent
        self._cache: dict[str, Any] = {}

    # --- files ---------------------------------------------------------------------------------------------------
    def load(self, name: str, required: bool = True) -> dict[str, Any]:
        """config/<name> as a dict ({} when optional and absent)."""
        if name not in self._cache:
            f = self.config_dir / name
            if not f.exists():
                if required:
                    raise FileNotFoundError(f"{f} missing")
                self._cache[name] = {}
            else:
                d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
                if not isinstance(d, dict):
                    raise ValueError(f"{f} is not a mapping")
                self._cache[name] = d
        return dict(self._cache[name])

    def resolve(self, rel: str | Path) -> Path:
        """A path from a config value: absolute stays; `repo:<path>` is relative to the repository root; anything
        else is relative to the chip folder."""
        s = str(rel)
        if s.startswith("repo:"):
            return (REPO_ROOT / s[5:]).resolve()
        q = Path(s)
        return q if q.is_absolute() else (self.chip_dir / q).resolve()

    # --- scale -----------------------------------------------------------------------------------------------------
    @cached_property
    def scale(self) -> dict[str, Any]:
        return self.load("scale.yaml")

    def um_per_px(self) -> float:
        if "um_per_px" not in self.scale:
            raise KeyError(f"{self.config_dir / 'scale.yaml'}: um_per_px missing (no fallback)")
        return _num(self.scale["um_per_px"], "scale.yaml um_per_px")

    @cached_property
    def frame(self) -> Frame:
        ip = self.scale.get("image_px")
        if not isinstance(ip, dict) or "width" not in ip or "height" not in ip:
            raise KeyError(f"{self.config_dir / 'scale.yaml'}: image_px {{width, height}} missing (no fallback)")
        rot = self.scale.get("rotation_deg", 0.0)
        return Frame(self.um_per_px(), _num(ip["width"], "image_px.width"), _num(ip["height"], "image_px.height"),
                     _num(rot, "scale.yaml rotation_deg"))

    def image_size(self) -> tuple[int, int]:
        """scale.yaml image_px (width, height) as ints: the size every picture of this chip must have."""
        return int(round(self.frame.w)), int(round(self.frame.h))

    def die_bbox_px(self) -> tuple[float, float, float, float]:
        """scale.yaml die_px {x: [x0, x1], y: [y0, y1]} in raw image px; `die_px: whole_image` = the full picture.
        Required (no fallback): a composite figure must not silently become the die."""
        f = self.config_dir / "scale.yaml"
        if "die_px" not in self.scale or self.scale["die_px"] is None:
            raise KeyError(f"{f}: die_px missing (no fallback): set die_px {{x: [x0, x1], y: [y0, y1]}} or "
                           "die_px: whole_image")
        d = self.scale["die_px"]
        if d == "whole_image":
            return 0.0, 0.0, self.frame.w, self.frame.h
        if not isinstance(d, dict) or "x" not in d or "y" not in d:
            raise ValueError(f"{f}: die_px must be {{x: [x0, x1], y: [y0, y1]}} or whole_image, got {d!r}")
        return float(d["x"][0]), float(d["y"][0]), float(d["x"][1]), float(d["y"][1])

    def figure_bbox_px(self) -> tuple[float, float, float, float]:
        """Window of the full-die comparison figure: scale.yaml figure_bbox_px, else the die box."""
        b = self.scale.get("figure_bbox_px")
        return tuple(float(v) for v in b) if b else self.die_bbox_px()  # type: ignore[return-value]

    def image_path(self) -> Path | None:
        """scale.yaml image.path (the chip picture, display orientation), resolved; None when not configured."""
        im = self.scale.get("image") or {}
        return self.resolve(im["path"]) if im.get("path") else None

    def tiles_dir(self) -> Path | None:
        im = self.scale.get("image") or {}
        return self.resolve(im["tiles"]) if im.get("tiles") else None

    # --- layers ----------------------------------------------------------------------------------------------------
    @cached_property
    def layers(self) -> dict[str, tuple[int, int]]:
        d = self.load("layers.yaml")
        return {k: (int(v["layer"][0]), int(v["layer"][1])) for k, v in d["layers"].items()}

    def layer(self, name: str) -> tuple[int, int]:
        """GDS (layer, datatype) by name from config/layers.yaml."""
        try:
            return self.layers[name]
        except KeyError:
            raise KeyError(f"layer {name!r} not in {self.config_dir / 'layers.yaml'}") from None

    def layer_name(self, ld: tuple[int, int]) -> str | None:
        inv = {v: k for k, v in self.layers.items()}
        return inv.get((int(ld[0]), int(ld[1])))

    @cached_property
    def connectivity(self) -> dict[str, Any]:
        d = self.load("layers.yaml")
        if "connectivity" not in d:
            raise KeyError(f"{self.config_dir / 'layers.yaml'}: connectivity {{conductors, vias}} missing")
        return dict(d["connectivity"])


_ACTIVE: ChipConfig | None = None


def use(path: str | Path | ChipConfig) -> ChipConfig:
    """Load a chip folder (or its config/ folder) and make it the active config."""
    global _ACTIVE
    _ACTIVE = path if isinstance(path, ChipConfig) else ChipConfig(path)
    return _ACTIVE


def active() -> ChipConfig:
    if _ACTIVE is None:
        raise RuntimeError("no chip config active: call pic_layouts.harness.chipcfg.use(<chip folder>) first "
                           "(CLIs: --chip <folder>)")
    return _ACTIVE


def clear() -> None:
    global _ACTIVE
    _ACTIVE = None


# shortcuts on the active config (the names the Infinera harness used)
def layer(name: str) -> tuple[int, int]:
    return active().layer(name)


def layer_map() -> dict[str, tuple[int, int]]:
    return dict(active().layers)


def connectivity() -> dict[str, Any]:
    return active().connectivity
