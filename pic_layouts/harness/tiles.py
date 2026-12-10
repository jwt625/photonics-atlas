"""Chip picture access: tiles for large pictures, ROI crops, deskewed copies and the web copy for the atlas Chips tab.

Paper figures (0.3-3.4k px on a side) are read directly; pictures above ~8k px (die micrographs) are
split once into 2048 px PNG tiles so that agents crop regions without loading the full image.

Rules (no silent fallbacks):
- Picture size: every picture read for the chip (scale.yaml image.path, EXIF-transposed size; the tiles manifest
  width/height; an alternate picture passed as `picture=` / `render --picture`) must equal scale.yaml image_px, else
  ValueError with both sizes (header only, checked once per path and mtime).
- Huge pictures: a picture above HUGE_PX (100 Mpx) is never loaded whole: without tiles `crop` raises (make tiles).
- Pillow's decompression-bomb guard stays on for the process; it is lifted only inside `no_pixel_limit()` around the
  explicit open of the chip picture (make_tiles, deskew, web_copy, the size check and small-picture reads).
- Deskew: a picture rotated relative to the layout is handled either by scale.yaml rotation_deg (measure on the raw
  picture; chipcfg.Frame rotates) or by a deskewed copy (`deskew`: rotate once about the centre, then measure on the
  copy with rotation_deg 0). The `deskew` angle has the rotation_deg sign: degrees CCW on screen (PIL Image.rotate).

CLI (from the repository root):
    uv run python -m pic_layouts.harness.tiles make SRC OUT_DIR [--tile 2048]      # tiles + manifest.json + overview_8x.png
    uv run python -m pic_layouts.harness.tiles crop --chip DIR x0 y0 x1 y1 --out PNG [--scale 1.0] [--picture PATH]
    uv run python -m pic_layouts.harness.tiles deskew SRC OUT --deg D [--fill R G B]   # rotated copy, same size
    uv run python -m pic_layouts.harness.tiles web SRC OUT [--max-side 4096] [--quality 80]
API: crop(x0, y0, x1, y1, scale=1.0, cfg=None, picture=None) -> PIL.Image (raw image px, display orientation, active
chip config); deskew(src, out, deg, fill) -> Path; check_size(cfg, path) / picture_size(path).
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterator
from contextlib import contextmanager
from functools import cache
from pathlib import Path

from PIL import Image, ImageOps

from .chipcfg import ChipConfig, active, use

TILE = 2048
HUGE_PX = 100_000_000  # pictures above this are read through tiles only
_EXIF_SWAP = (5, 6, 7, 8)  # EXIF orientations that swap width and height


@contextmanager
def no_pixel_limit() -> Iterator[None]:
    """Lift Pillow's decompression-bomb guard (Image.MAX_IMAGE_PIXELS) for the explicit open of a chip picture only."""
    old = Image.MAX_IMAGE_PIXELS
    Image.MAX_IMAGE_PIXELS = None
    try:
        yield
    finally:
        Image.MAX_IMAGE_PIXELS = old


def _open_rgb(src: str | Path) -> Image.Image:
    with no_pixel_limit(), Image.open(src) as f:
        return ImageOps.exif_transpose(f).convert("RGB")


@cache
def _header_size(path: str, mtime: float) -> tuple[int, int]:
    with no_pixel_limit(), Image.open(path) as f:
        w, h = f.size
        o = f.getexif().get(0x0112)
    return (h, w) if o in _EXIF_SWAP else (w, h)


def picture_size(path: str | Path) -> tuple[int, int]:
    """(width, height) of a picture in display orientation (EXIF transposed), from the header only; cached."""
    p = Path(path).resolve()
    return _header_size(str(p), p.stat().st_mtime)


@cache
def _manifest(path: str, mtime: float) -> dict[str, int]:
    m: dict[str, int] = json.loads(Path(path).read_text())
    return m


def check_size(cfg: ChipConfig, path: str | Path, what: str = "picture") -> tuple[int, int]:
    """Raise ValueError unless the picture (or a tiles folder / manifest.json) has exactly scale.yaml image_px."""
    p = Path(path).resolve()
    if p.is_dir() or p.name == "manifest.json":
        mf = p / "manifest.json" if p.is_dir() else p
        m = _manifest(str(mf), mf.stat().st_mtime)
        size, src = (int(m["width"]), int(m["height"])), f"tiles manifest {mf}"
    else:
        size, src = picture_size(p), f"{what} {p}"
    want = cfg.image_size()
    if size != want:
        raise ValueError(f"{src} is {size[0]} x {size[1]} px but {cfg.config_dir / 'scale.yaml'} image_px is "
                         f"{want[0]} x {want[1]} px: image px would not match the frame (use the embedded image, "
                         "not a page render, or fix image_px)")
    return size


def make_tiles(src: str | Path, out: str | Path, tile: int = TILE) -> dict[str, int]:
    """Split `src` (EXIF orientation applied) into `<tx>_<ty>.png` tiles; skips tiles that already exist. Writes
    manifest.json {width, height, tile} and overview_8x.png (1/8 size) next to the tiles."""
    src, out = Path(src), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    im = _open_rgb(src)
    w, h = im.size
    for ty in range(0, h, tile):
        for tx in range(0, w, tile):
            p = out / f"{tx // tile}_{ty // tile}.png"
            if not p.exists():
                im.crop((tx, ty, min(w, tx + tile), min(h, ty + tile))).save(p, compress_level=1)
    m = {"width": w, "height": h, "tile": tile}
    (out / "manifest.json").write_text(json.dumps(m))
    im.resize((max(1, w // 8), max(1, h // 8)), Image.Resampling.LANCZOS).save(out / "overview_8x.png")
    return m


@cache
def _full_image(path: str, mtime: float) -> Image.Image:
    return _open_rgb(path)


def _source(cfg: ChipConfig, picture: str | Path | None = None) -> tuple[str, Path]:
    """("tiles", dir) or ("image", path) after the size check; picture = an alternate picture (no tiles)."""
    if picture is not None:
        p = Path(picture).resolve()
        if not p.exists():
            raise FileNotFoundError(f"picture {p} not found")
    else:
        t = cfg.tiles_dir()
        if t is not None and (t / "manifest.json").exists():
            check_size(cfg, t)
            return "tiles", t
        q = cfg.image_path()
        if q is None:
            raise FileNotFoundError(f"{cfg.config_dir / 'scale.yaml'}: image.path (or image.tiles) not set")
        if not q.exists():
            raise FileNotFoundError(f"chip picture {q} not found (local-only file: cache the paper first)")
        p = q
    w, h = check_size(cfg, p)
    if w * h > HUGE_PX:
        raise ValueError(f"picture {p} is {w} x {h} px ({w * h / 1e6:.0f} Mpx) with no tiles: never loaded whole; "
                         "make tiles (tiles make SRC OUT_DIR) and set scale.yaml image.tiles")
    return "image", p


def crop(x0: float, y0: float, x1: float, y1: float, scale: float = 1.0, cfg: ChipConfig | None = None,
         picture: str | Path | None = None) -> Image.Image:
    """Region of the chip picture in raw image px (display orientation); outside the image: black. picture: read this
    alternate picture (same size as image_px, e.g. an enhanced copy) instead of scale.yaml image."""
    cfg = cfg or active()
    kind, p = _source(cfg, picture)
    ix0, iy0, ix1, iy1 = int(x0), int(y0), int(x1), int(y1)
    canvas = Image.new("RGB", (max(1, ix1 - ix0), max(1, iy1 - iy0)))
    if kind == "image":
        im = _full_image(str(p), p.stat().st_mtime)
        canvas.paste(im.crop((ix0, iy0, ix1, iy1)), (0, 0))
    else:
        mf = p / "manifest.json"
        m = _manifest(str(mf), mf.stat().st_mtime)
        t = m["tile"]
        cx0, cy0 = max(0, ix0), max(0, iy0)
        cx1, cy1 = min(m["width"], ix1), min(m["height"], iy1)
        for ty in range(cy0 // t, (cy1 - 1) // t + 1):
            for tx in range(cx0 // t, (cx1 - 1) // t + 1):
                with Image.open(p / f"{tx}_{ty}.png") as tl:
                    ox, oy = tx * t, ty * t
                    box = (max(cx0, ox) - ox, max(cy0, oy) - oy, min(cx1, ox + t) - ox, min(cy1, oy + t) - oy)
                    if box[2] > box[0] and box[3] > box[1]:
                        canvas.paste(tl.crop(box), (box[0] + ox - ix0, box[1] + oy - iy0))
    if scale != 1.0:
        canvas = canvas.resize((max(1, round(canvas.width * scale)), max(1, round(canvas.height * scale))),
                               Image.Resampling.LANCZOS if scale < 1 else Image.Resampling.BICUBIC)
    return canvas


def deskew(src: str | Path, out: str | Path, deg: float, fill: tuple[int, int, int] = (0, 0, 0)) -> Path:
    """Copy of `src` (EXIF orientation applied) rotated by `deg` degrees CCW on screen about the image centre
    (W/2, H/2), same size, bicubic, corners filled with `fill` (e.g. the measured background colour). Measure on the
    copy with scale.yaml rotation_deg 0 (the alternative to measuring on the raw picture with rotation_deg = deg)."""
    out = Path(out)
    im = _open_rgb(src)
    rot = im.rotate(float(deg), resample=Image.Resampling.BICUBIC, center=(im.width / 2, im.height / 2),
                    fillcolor=tuple(int(v) for v in fill))
    out.parent.mkdir(parents=True, exist_ok=True)
    rot.save(out)
    return out


def web_copy(src: str | Path, out: str | Path, max_side: int = 4096, quality: int = 80) -> tuple[int, int]:
    """Web-sized copy of the chip picture for the atlas Chips tab (pic_layouts/SCHEMA.md: at most 4096 px on the long
    side, JPEG quality about 80-85, under about 2.5 MB, EXIF orientation applied); JPEG for .jpg/.jpeg, else PNG; never
    upscales; returns the output size in px."""
    src, out = Path(src), Path(out)
    im = _open_rgb(src)
    k = min(1.0, max_side / max(im.size))
    if k < 1.0:
        im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.Resampling.LANCZOS)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() in (".jpg", ".jpeg"):
        im.save(out, quality=quality, optimize=True, progressive=True)
    else:
        im.save(out, optimize=True)
    return im.size


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a1 = sub.add_parser("make")
    a1.add_argument("src")
    a1.add_argument("out")
    a1.add_argument("--tile", type=int, default=TILE)
    a2 = sub.add_parser("crop")
    a2.add_argument("--chip", required=True, help="chip folder (with config/scale.yaml)")
    for k in ("x0", "y0", "x1", "y1"):
        a2.add_argument(k, type=float)
    a2.add_argument("--scale", type=float, default=1.0)
    a2.add_argument("--out", required=True)
    a2.add_argument("--picture", help="alternate picture of the same size (e.g. an enhanced copy)")
    a4 = sub.add_parser("deskew", help="rotated copy about the centre (deg CCW on screen, PIL sign)")
    a4.add_argument("src")
    a4.add_argument("out")
    a4.add_argument("--deg", type=float, required=True)
    a4.add_argument("--fill", type=int, nargs=3, default=(0, 0, 0), metavar=("R", "G", "B"))
    a3 = sub.add_parser("web")
    a3.add_argument("src")
    a3.add_argument("out")
    a3.add_argument("--max-side", type=int, default=4096)
    a3.add_argument("--quality", type=int, default=80)
    a = ap.parse_args()
    if a.cmd == "make":
        print(make_tiles(a.src, a.out, a.tile))
    elif a.cmd == "crop":
        use(a.chip)
        crop(a.x0, a.y0, a.x1, a.y1, a.scale, picture=a.picture).save(a.out)
    elif a.cmd == "deskew":
        print(deskew(a.src, a.out, a.deg, tuple(a.fill)))
    else:
        print(web_copy(a.src, a.out, a.max_side, a.quality))


if __name__ == "__main__":
    main()
