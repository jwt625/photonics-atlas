"""Rasterize a layout into the chip-picture px frame and compare it with the picture.

Rendering uses klayout: per render class (config/render.yaml) the shapes overlapping the window are collected
hierarchically (cell arrays such as dummy fill are never expanded in Python), mapped to output px with one integer
transform, optionally grown (render-only, `grow_px` in image px) and rasterized with exact area coverage
(Region.rasterize, anti-aliased by construction). Classes are alpha-composited in numpy.

Windows are in RAW image px of the picture. With scale.yaml rotation_deg != 0 (chipcfg.Frame) the layout raster is
the layout as seen in the raw picture: the klayout transform includes the rotation and the shape search box is the um
box of the rotated window plus a margin; rotation_deg 0 uses the plain (unrotated) transform.

Grow caveat: render classes with grow_px widen thin features so the default panels look like the picture; this also
hides narrow gaps (e.g. a 5 um electrode gap at 1 um/px closes in the grown layout and overlay panels). Judge gaps and
widths on `--no-grow` renders or `--roi` figures (true geometry).

Picture: scale.yaml image (tiles when configured; the tiles' overview_8x.png for scale <= 1/8), or an alternate
picture of the same size (`picture=` / `--picture`, e.g. an enhanced copy from enhance.py, a deskewed copy is NOT a
drop-in: it changes the frame). Every picture must have exactly scale.yaml image_px (tiles.check_size raises); a
picture above tiles.HUGE_PX without tiles raises instead of loading whole.

Python API (bbox_px = (x0, y0, x1, y1) in full-res raw image px; scale = output px per image px; active chip config):
    render(obj, bbox_px, scale, cell=None, grow=True) -> PIL.Image
    micrograph(bbox_px, scale, picture=None) -> PIL.Image                     (same size as render)
    compare(obj, bbox_px, scale, out_png, ..., overlay=True, picture=None) -> Path   (picture | layout | overlay)
    die_compare(gds, out_png, scale=None, overlay=True, picture=None) -> Path (full die, figure_bbox_px, plain words)
    roi_figure(obj, bbox_px, scale, out, cell=None, grow=False, picture=None) -> Path  (picture | layout, target zoom)
    preview(gds, out_png, width=1600, cell=None) -> Path           (layout only, die box, for the atlas Chips tab)
    place(cell, anchor_px, rotation=0, mirror=False, ref=None) -> gf.Component
    compare_cell(cell, anchor_px, ...) -> Path
obj: gdsfactory Component, klayout Cell, or a GDS path (then `cell` = cell name, default: largest top cell).

CLI (repository root):
    uv run python -m pic_layouts.harness.render --chip DIR GDS (--bbox x0 y0 x1 y1 | --die) [--pad PX]
        [--scale S] --out PNG [--compare | --roi] [--no-grow] [--cell NAME] [--picture PATH]
    uv run python -m pic_layouts.harness.render --chip DIR GDS --die-compare --out PNG [--two-panel] [--picture PATH]
    uv run python -m pic_layouts.harness.render --chip DIR GDS --preview --out PNG [--width 1600]
Region figures always render the GDS directly at the target zoom (never an upscaled native render).
"""

from __future__ import annotations

import argparse
import time
from functools import cache
from pathlib import Path
from typing import Any

import klayout.db as kdb
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import tiles
from .chipcfg import active, use
from .geom import bbox_um_to_px, pad_bbox, px_to_um, um_per_px, um_to_px

K = 64  # raster units per output px (vertex quantization 1/64 px)
CHUNK_PX = 1 << 20  # rasterize in row strips of ~1 Mpx to bound memory
EDGE_RGB = (0, 255, 255)
PANEL_BG = (24, 26, 30)
LABEL_H = 26
NO_EDGE_CLASSES = ("DIE", "DUMMY_FILL", "WG_HALO", "WG_TRENCH", "SLAB")  # default; render.yaml no_edge_classes overrides


def render_cfg() -> dict[str, Any]:
    d = active().load("render.yaml")
    if "classes" not in d or "background" not in d:
        raise KeyError(f"{active().config_dir / 'render.yaml'}: background and classes required")
    return d


# --- layout access ------------------------------------------------------------------------------------------
@cache
def _read_gds(path: str, mtime: float) -> kdb.Layout:
    ly = kdb.Layout()
    ly.read(path)
    return ly


def layout_cell(obj: Any, cell: str | None = None) -> tuple[kdb.Layout, kdb.Cell]:
    """(klayout Layout, Cell) for a gdsfactory Component, a klayout Cell or a GDS path (+ cell name)."""
    if isinstance(obj, str | Path):
        p = Path(obj).resolve()
        ly = _read_gds(str(p), p.stat().st_mtime)
        if cell:
            c = ly.cell(cell)
            if c is None:
                raise KeyError(f"cell {cell!r} not in {p}")
            return ly, c
        tops = sorted(ly.top_cells(), key=lambda t: -t.dbbox().area())
        return ly, tops[0]
    if isinstance(obj, kdb.Cell):
        return obj.layout(), obj
    return obj.kcl.layout, obj.kdb_cell  # gdsfactory / kfactory component


# --- rasterization --------------------------------------------------------------------------------------------
def _window(bbox_px: Any, scale: float) -> tuple[int, int, float, float, float]:
    """Output size (W, H), pixel size in um and the window's bottom-left corner in um."""
    x0, y0, x1, y1 = bbox_px
    w, h = max(1, round((x1 - x0) * scale)), max(1, round((y1 - y0) * scale))
    pix_um = um_per_px() / scale
    ox, top = px_to_um(x0, y0)
    return w, h, pix_um, ox, top - h * pix_um


def _rasterize(reg: kdb.Region, w: int, h: int) -> np.ndarray:
    """Coverage in [0, 1], rows top-down (image order), for a region already in raster units."""
    out = np.zeros((h, w), np.float32)
    if reg.is_empty():
        return out
    rows = max(1, CHUNK_PX // w)
    for r0 in range(0, h, rows):
        n = min(rows, h - r0)
        a = np.asarray(reg.rasterize(kdb.Point(0, r0 * K), kdb.Vector(K, K), w, n), np.float32)
        out[h - r0 - n:h - r0] = a[::-1]
    return np.clip(out / (K * K), 0.0, 1.0, out=out)


def class_masks(obj: Any, bbox_px: Any, scale: float, cell: str | None = None,
                grow: bool = True) -> dict[str, np.ndarray]:
    """Coverage mask (H x W float32) per render class, in draw order."""
    ly, c = layout_cell(obj, cell)
    cfg = render_cfg()
    w, h, pix_um, ox, oy = _window(bbox_px, scale)
    dbu = ly.dbu
    max_grow_um = max(float(k.get("grow_px", 0)) for k in cfg["classes"]) * um_per_px() if grow else 0.0
    m = 2 * pix_um + max_grow_um
    mag = K * dbu / pix_um
    fr = active().frame
    if not fr.rotation_deg:
        search = kdb.Box(int((ox - m) / dbu), int((oy - m) / dbu), int((ox + w * pix_um + m) / dbu),
                         int((oy + h * pix_um + m) / dbu))
        tr = kdb.ICplxTrans(mag, 0.0, False, kdb.Vector(round(-ox / pix_um * K), round(-oy / pix_um * K)))
    else:
        # raw window (x0, y0)-(x0 + w/scale, y0 + h/scale); um -> raster units = rotation by -rotation_deg (the
        # picture's raw frame is the layout turned CW on screen), magnification K / pix_um, raw bottom-left -> (0, 0)
        x0, y0 = float(bbox_px[0]), float(bbox_px[1])
        xe, ye = x0 + w / scale, y0 + h / scale
        bx0, by0, bx1, by1 = fr.bbox_px_to_um((x0, y0, xe, ye))
        search = kdb.Box(int((bx0 - m) / dbu), int((by0 - m) / dbu), int((bx1 + m) / dbu), int((by1 + m) / dbu))
        q = kdb.DCplxTrans(K / pix_um, -fr.rotation_deg, False, 0.0, 0.0) * kdb.DPoint(*fr.px_to_um(x0, ye))
        tr = kdb.ICplxTrans(mag, -fr.rotation_deg, False, kdb.Vector(round(-q.x), round(-q.y)))
    cache_reg: dict[tuple[int, int], kdb.Region] = {}

    def layer_region(ld: tuple[int, int]) -> kdb.Region:
        if ld not in cache_reg:
            li = ly.find_layer(ld[0], ld[1])
            reg = kdb.Region()
            if li is not None:
                reg = kdb.Region(c.begin_shapes_rec_overlapping(li, search)).transformed(tr)
            cache_reg[ld] = reg
        return cache_reg[ld]

    masks: dict[str, np.ndarray] = {}
    for k in cfg["classes"]:
        if not grow and k.get("appearance_only"):
            continue
        reg = kdb.Region()
        for ld in k["layers"]:
            reg += layer_region((int(ld[0]), int(ld[1])))
        g = float(k.get("grow_px", 0)) if grow else 0.0
        if g and not reg.is_empty():
            reg = reg.sized(round(g * scale * K))
        masks[k["name"]] = _rasterize(reg, w, h)
    return masks


def compose(masks: dict[str, np.ndarray]) -> Image.Image:
    cfg = render_cfg()
    first = next(iter(masks.values()))
    img = np.empty(first.shape + (3,), np.float32)
    img[:] = cfg["background"]
    for k in cfg["classes"]:
        if k["name"] not in masks:
            continue
        a = masks[k["name"]] * float(k.get("alpha", 1.0))
        if not a.any():
            continue
        img += a[..., None] * (np.asarray(k["color"], np.float32) - img)
    return Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8))


def render(obj: Any, bbox_px: Any, scale: float, cell: str | None = None, grow: bool = True) -> Image.Image:
    """Render `obj` over image window bbox_px at `scale` output px per image px."""
    return compose(class_masks(obj, bbox_px, scale, cell, grow))


# --- picture --------------------------------------------------------------------------------------------------
def micrograph(bbox_px: Any, scale: float, picture: str | Path | None = None) -> Image.Image:
    """Chip picture over bbox_px (raw image px) resized to the render size (tile-based for large pictures; the tiles'
    overview_8x.png for scale <= 1/8). picture: an alternate picture of the same size (image_px) instead of
    scale.yaml image (read directly; no overview). Outside the image: black. Raises on a size mismatch and on a
    picture above tiles.HUGE_PX without tiles."""
    cfg = active()
    x0, y0, x1, y1 = (int(round(v)) for v in bbox_px)
    w, h = max(1, round((bbox_px[2] - bbox_px[0]) * scale)), max(1, round((bbox_px[3] - bbox_px[1]) * scale))
    t = cfg.tiles_dir() if picture is None else None
    ovp = next((q / "overview_8x.png" for q in ((t, t.parent) if t else ()) if (q / "overview_8x.png").exists()), None)
    if scale <= 0.125 and ovp is not None and t is not None:
        if (t / "manifest.json").exists():
            tiles.check_size(cfg, t)
        fr = cfg.frame
        with Image.open(ovp) as ov:
            fx, fy = ov.width / fr.w, ov.height / fr.h
            return ov.convert("RGB").transform((w, h), Image.Transform.EXTENT, (x0 * fx, y0 * fy, x1 * fx, y1 * fy),
                                               Image.Resampling.BICUBIC)
    im = tiles.crop(x0, y0, x1, y1, 1.0, cfg, picture=picture)
    if im.size != (w, h):
        im = im.resize((w, h), Image.Resampling.LANCZOS if scale < 1 else Image.Resampling.BICUBIC)
    return im


# --- figures --------------------------------------------------------------------------------------------------
def _font(size: int = 15) -> Any:
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow < 10.1
        return ImageFont.load_default()


def panels(images: list[Image.Image], labels: list[str], header: str | None = None, gap: int = 8) -> Image.Image:
    """Side by side (stacked when the panels are wide), a label strip above each panel and an optional header."""
    w, h = images[0].size
    vertical = w > 1.5 * h
    n = len(images)
    top = LABEL_H if header else 0
    if vertical:
        fig = Image.new("RGB", (w, top + n * (h + LABEL_H) + (n - 1) * gap), PANEL_BG)
        pos = [(0, top + i * (h + LABEL_H + gap) + LABEL_H) for i in range(n)]
    else:
        fig = Image.new("RGB", (n * w + (n - 1) * gap, top + h + LABEL_H), PANEL_BG)
        pos = [(i * (w + gap), top + LABEL_H) for i in range(n)]
    f = _font()
    if header:
        ImageDraw.Draw(fig).text((6, 5), header, fill=(220, 222, 226), font=f)
    for im, (x, y), lab in zip(images, pos, labels, strict=True):
        fig.paste(im, (x, y))
        strip = Image.new("RGB", (w, LABEL_H), PANEL_BG)
        ImageDraw.Draw(strip).text((6, 5), lab, fill=(220, 222, 226), font=f)
        fig.paste(strip, (x, y - LABEL_H))
    return fig


def _edges(mask: np.ndarray) -> np.ndarray:
    b = mask > 0.5
    e = b.copy()
    e[1:] &= b[:-1]
    e[:-1] &= b[1:]
    e[:, 1:] &= b[:, :-1]
    e[:, :-1] &= b[:, 1:]
    return b & ~e


def _save(fig: Image.Image, out: str | Path, what: str, t0: float) -> Path:
    p = Path(out)
    p.parent.mkdir(parents=True, exist_ok=True)
    fig.save(p)
    print(f"{what} -> {p} ({fig.width}x{fig.height}, {time.time() - t0:.2f} s)")
    return p


def compare(obj: Any, bbox_px: Any, scale: float, out_png: str | Path, cell: str | None = None, alpha: float = 0.5,
            grow: bool = True, edges: bool = True, header: str | None = None, labels: list[str] | None = None,
            overlay: bool = True, picture: str | Path | None = None) -> Path:
    """Write picture | layout | overlay (alpha blend; cyan = layout outlines). overlay=False: picture | layout.
    grow=True widens thin classes (render.yaml grow_px) and hides narrow gaps; judge gaps with grow=False.
    picture: alternate picture of the same size (e.g. enhanced copy)."""
    t = time.time()
    masks = class_masks(obj, bbox_px, scale, cell, grow)
    lay = compose(masks)
    mic = micrograph(bbox_px, scale, picture=picture)
    ov = Image.blend(mic, lay, alpha)
    if edges:
        a = np.asarray(ov).copy()
        skip = tuple(active().load("render.yaml").get("no_edge_classes", NO_EDGE_CLASSES))
        for name, m in masks.items():
            if name in skip:
                continue
            a[_edges(m)] = EDGE_RGB
        ov = Image.fromarray(a)
    x0, y0, x1, y1 = bbox_px
    tag = header or f"px {x0:.0f},{y0:.0f}-{x1:.0f},{y1:.0f} x{scale:g}"
    imgs = [mic, lay, ov] if overlay else [mic, lay]
    labs = labels or ["picture", "layout", f"overlay a={alpha:g}"]
    return _save(panels(imgs, labs[: len(imgs)], header=tag), out_png, "compare", t)


def die_compare(gds: Any, out_png: str | Path, scale: float | None = None, overlay: bool = True,
                picture: str | Path | None = None) -> Path:
    """Full-die picture | layout | overlay over scale.yaml figure_bbox_px (default: die box), plain-word header.
    scale default: fit the window to ~2200 px on its long side (1:8 for a 17k px die). The layout panels are grown
    (render.yaml grow_px): narrow gaps are hidden there. picture: alternate picture of the same size."""
    x0, y0, x1, y1 = active().figure_bbox_px()
    if scale is None:
        scale = min(1.0, 2200.0 / max(x1 - x0, y1 - y0))
    header = f"Full die, scale {scale:.3g} of the picture; image px x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f}"
    labels = ["Picture", "gdsfactory layout", "Overlay: 50 % blend, cyan = layout outlines"]
    return compare(gds, (x0, y0, x1, y1), scale, out_png, header=header, labels=labels, overlay=overlay,
                   picture=picture)


def roi_figure(obj: Any, bbox_px: Any, scale: float, out: str | Path, cell: str | None = None,
               grow: bool = False, labels: tuple[str, str] = ("Picture", "gdsfactory layout"),
               picture: str | Path | None = None) -> Path:
    """Shareable region figure: picture | layout rendered from the GDS directly at the target zoom (true geometry,
    no render-only growth unless grow=True), so fine features and gaps stay resolved. picture: alternate picture of
    the same size."""
    t = time.time()
    lay = render(obj, bbox_px, scale, cell=cell, grow=grow)
    mic = micrograph(bbox_px, scale, picture=picture)
    return _save(panels([mic, lay], list(labels)), out, "roi figure", t)


def preview(gds: Any, out_png: str | Path, width: int = 1600, cell: str | None = None,
            bbox_px: Any = None) -> Path:
    """Layout-only preview (true geometry, render classes) of the die box (or bbox_px, raw image px), `width` px
    wide, as seen in the picture frame (tilted when rotation_deg != 0). Needs no picture. The published Chips-tab
    preview is pic_layouts/render_preview.py (KLayout, .lyp, fitted to the layout)."""
    t = time.time()
    b = bbox_px or active().die_bbox_px()
    scale = width / (b[2] - b[0])
    return _save(render(gds, b, scale, cell=cell, grow=False), out_png, "preview", t)


# --- unit-cell placement --------------------------------------------------------------------------------------
def place(cell: Any, anchor_px: Any, rotation: float = 0.0, mirror: bool = False, ref: str | None = None) -> Any:
    """New gf.Component with one instance of `cell` placed so that its reference point lands on image px
    `anchor_px`. ref: None = cell origin, a port name (e.g. 'o1'), or 'center' (bbox centre). rotation: degrees CCW
    as seen on screen. mirror: flip about the cell's x axis before rotation (vertical flip on screen at rotation 0;
    mirror=True, rotation=180 for a horizontal flip)."""
    import gdsfactory as gf

    if ref is None:
        p = kdb.DPoint(0, 0)
    elif ref == "center":
        p = cell.dbbox().center()
    else:
        cp = cell.ports[ref]
        p = kdb.DPoint(*cp.center) if hasattr(cp, "center") else cp.dcenter
    q = kdb.DCplxTrans(1.0, rotation, mirror, 0.0, 0.0) * p
    ax, ay = px_to_um(*anchor_px)
    top = gf.Component()
    inst = top << cell
    inst.dcplx_trans = kdb.DCplxTrans(1.0, rotation, mirror, ax - q.x, ay - q.y)
    top.add_ports(inst.ports)
    return top


def ports_px(component: Any) -> dict[str, tuple[float, float, float]]:
    """Port name -> (x_px, y_px, orientation deg, GDS convention: 0 = east, 90 = north on screen)."""
    out = {}
    for p in component.ports:
        x, y = um_to_px(*p.center)
        out[p.name] = (round(x, 1), round(y, 1), p.orientation)
    return out


def compare_cell(cell: Any, anchor_px: Any, rotation: float = 0.0, mirror: bool = False, bbox_px: Any = None,
                 scale: float = 1.0, out: str | Path | None = None, ref: str | None = None, pad_px: float = 40,
                 grow: bool = True, alpha: float = 0.5) -> Path:
    """Place one cell at a measured anchor and write picture | layout | overlay. Prints placed ports in px."""
    comp = place(cell, anchor_px, rotation, mirror, ref)
    if bbox_px is None:
        b = comp.dbbox()
        bbox_px = pad_bbox(bbox_um_to_px((b.left, b.bottom, b.right, b.top)), pad_px)
    out = Path(out) if out else active().chip_dir / ".scratch" / f"compare_{cell.name[:40]}.png"
    for n, v in ports_px(comp).items():
        print(f"  port {n:8s} px=({v[0]:8.1f},{v[1]:8.1f}) orient={v[2]:.0f}")
    return compare(comp, bbox_px, scale, out, grow=grow, alpha=alpha)


# --- CLI ------------------------------------------------------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chip", required=True, help="chip folder (config/scale.yaml, render.yaml)")
    ap.add_argument("gds")
    ap.add_argument("--cell")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--bbox", nargs=4, type=float)
    g.add_argument("--die", action="store_true", help="die box (scale.yaml die_px)")
    g.add_argument("--die-compare", action="store_true", help="full-die figure over scale.yaml figure_bbox_px")
    g.add_argument("--preview", action="store_true", help="layout-only preview of the die box")
    ap.add_argument("--pad", type=float, default=0.0)
    ap.add_argument("--scale", type=float, default=None, help="output px per image px (default 1; die-compare: fit)")
    ap.add_argument("--width", type=int, default=1600, help="--preview width in px")
    ap.add_argument("--out", required=True)
    ap.add_argument("--compare", action="store_true", help="picture | layout | overlay")
    ap.add_argument("--roi", action="store_true", help="picture | layout, true geometry (shareable region figure)")
    ap.add_argument("--two-panel", action="store_true", help="--die-compare without the overlay panel")
    ap.add_argument("--no-grow", action="store_true", help="true geometry (grown panels hide narrow gaps)")
    ap.add_argument("--picture", help="alternate picture of the same size as image_px (e.g. an enhanced copy)")
    a = ap.parse_args()
    use(a.chip)
    if a.die_compare:
        die_compare(a.gds, a.out, a.scale, overlay=not a.two_panel, picture=a.picture)
        return
    if a.preview:
        preview(a.gds, a.out, a.width, cell=a.cell)
        return
    box = pad_bbox(a.bbox or active().die_bbox_px(), a.pad)
    scale = a.scale or 1.0
    if a.compare:
        compare(a.gds, box, scale, a.out, cell=a.cell, grow=not a.no_grow, picture=a.picture)
    elif a.roi:
        roi_figure(a.gds, box, scale, a.out, cell=a.cell, picture=a.picture)
    else:
        t = time.time()
        _save(render(a.gds, box, scale, cell=a.cell, grow=not a.no_grow), a.out, "render", t)


if __name__ == "__main__":
    main()
