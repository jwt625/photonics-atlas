"""Figure-crop helper for the 10k-components montage (DevLog-022).

grid  : copy a page render with a labelled 100 px grid, to read off a bbox by eye.
crop  : render every pick of a class from source.pdf at high resolution and trim white margins.

Picks (cache/showcase_video/montage10k/picks/<cls>.jsonl), one JSON object per line:
  {"cls": "resonator", "n": 1, "source_id": "lit:li2016", "ref_dir": "references/li2016", "page": 3,
   "bbox": [x0, y0, x1, y1], "fig": "Fig. 2b", "what": "SEM of the microring", "spare": false, "snap": true}
bbox is in pixels of the page render figures/page_NN.png (top-left origin). snap (optional): shrink the clip to the
frame of the embedded raster image that overlaps the bbox most (frame-to-frame crop of a photo / SEM panel).

    uv run python scripts/montage10k_crop.py grid references/li2016 3
    uv run python scripts/montage10k_crop.py crop resonator [--only N]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "cache/showcase_video/montage10k"
TARGET_LONG = 1800  # px on the long side of a rendered crop
MAX_DPI = 1200


def render_path(ref_dir: Path, page: int) -> Path:
    return ref_dir / "figures" / f"page_{page:02d}.png"


def cmd_grid(ref_dir: str, page: int) -> None:
    d = ROOT / ref_dir
    im = Image.open(render_path(d, page)).convert("RGB")
    dr = ImageDraw.Draw(im)
    w, h = im.size
    for x in range(0, w, 100):
        dr.line([(x, 0), (x, h)], fill=(255, 0, 0), width=1)
        dr.text((x + 2, 2), str(x), fill=(255, 0, 0))
    for y in range(0, h, 100):
        dr.line([(0, y), (w, y)], fill=(0, 0, 255), width=1)
        dr.text((2, y + 2), str(y), fill=(0, 0, 255))
    out = BASE / "grid" / f"{d.name}_p{page:02d}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    print(out.relative_to(ROOT), f"{w}x{h}")


def trim_white(a: np.ndarray, thr: int = 245, pad: int = 2) -> np.ndarray:
    g = a.mean(axis=2) if a.ndim == 3 else a
    ink = g < thr
    rows, cols = np.where(ink.any(1))[0], np.where(ink.any(0))[0]
    if len(rows) == 0:
        return a
    y0, y1 = max(rows[0] - pad, 0), min(rows[-1] + pad + 1, a.shape[0])
    x0, x1 = max(cols[0] - pad, 0), min(cols[-1] + pad + 1, a.shape[1])
    return a[y0:y1, x0:x1]


def cmd_crop(cls: str, only: int | None) -> None:
    picks = [json.loads(ln) for ln in open(BASE / "picks" / f"{cls}.jsonl") if ln.strip()]
    outdir = BASE / "crops" / cls
    outdir.mkdir(parents=True, exist_ok=True)
    for p in picks:
        if only is not None and p["n"] != only:
            continue
        d = ROOT / p["ref_dir"]
        rw, rh = Image.open(render_path(d, p["page"])).size
        doc = pymupdf.open(d / "source.pdf")
        pg = doc[p["page"] - 1]
        sx, sy = pg.rect.width / rw, pg.rect.height / rh  # render px -> PDF pt
        x0, y0, x1, y1 = p["bbox"]
        o = pg.rect.tl
        clip = pymupdf.Rect(o.x + x0 * sx, o.y + y0 * sy, o.x + x1 * sx, o.y + y1 * sy)
        if p.get("snap"):  # clip to the frame of the raster image that overlaps the bbox most
            best = max(
                (pymupdf.Rect(i["bbox"]) & clip for i in pg.get_image_info()),
                key=lambda r: r.get_area() if not r.is_empty else 0,
                default=None,
            )
            if best is not None and not best.is_empty:
                clip = best
        long_pt = max(clip.width, clip.height)
        dpi = int(min(MAX_DPI, max(150, TARGET_LONG / long_pt * 72)))
        pix = pg.get_pixmap(clip=clip, dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
        a = trim_white(a)
        # native raster resolution inside the clip: highest px-per-pt of any image overlapping it
        # (raster px inside the clip of the image that overlaps the clip most; was clip size x px-per-pt,
        # which overstated it when the clip extends past the raster)
        # Images are often stored as several strips: use the union of all raster parts inside the clip at the
        # highest raster density among them.
        nat = "vector/no raster"
        union, kx, ky = None, 0.0, 0.0
        for info in pg.get_image_info():
            ib = pymupdf.Rect(info["bbox"])
            inter = ib & clip
            if inter.is_empty or ib.width <= 0 or ib.height <= 0:
                continue
            union = inter if union is None else union | inter
            kx, ky = max(kx, info["width"] / ib.width), max(ky, info["height"] / ib.height)
        if union is not None:
            nat = f"native ~{int(union.width * kx)}x{int(union.height * ky)}"
        out = outdir / f"{p['n']:02d}.png"
        Image.fromarray(a).save(out)
        print(f"{out.relative_to(ROOT)} {a.shape[1]}x{a.shape[0]} dpi={dpi} {nat} {p['source_id']} p{p['page']}")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("grid")
    g.add_argument("ref_dir")
    g.add_argument("page", type=int)
    c = sub.add_parser("crop")
    c.add_argument("cls")
    c.add_argument("--only", type=int)
    a = ap.parse_args()
    if a.cmd == "grid":
        cmd_grid(a.ref_dir, a.page)
    else:
        cmd_crop(a.cls, a.only)


if __name__ == "__main__":
    main()
