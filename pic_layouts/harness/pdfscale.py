"""PDF vector scale bars: straight lines drawn over an embedded figure image, measured in IMAGE px (PyMuPDF).

Many papers draw the scale bar as a PDF vector line on top of the embedded raster image, so the bar is absent from the
extracted image (references/<paper>/figures/img_pNN_k.png). This helper lists, for one embedded image on one page:
- the image placement: bbox and transform on the page (pt), native size (px), pt per image px;
- every straight horizontal / vertical line (`l` items, or a stroked or filled rectangle / quad whose short side is at
  most --thin-pt) of at least --min-len-pt within the image bbox plus --margin-pt, with endpoints and length in PDF pt
  and in image px (through the inverse of the placement transform, so a rotated or flipped placement is handled),
  stroke width, colour, fill, line cap (butt / round / square; round and square caps add half the width at each end:
  `vis_len_*`), and the text spans within --near-pt of the line (so "200 um" shows next to the bar).
Image px follow the harness frame (x right, y down, pixel i spans [i, i + 1]) of the extracted image file.
Evidence line for scale.yaml: "PDF page N vector line x0-x1 pt (<cap> caps) / <pt_per_px> pt per image px".

Image selection: --xref X, or --image-index K (1-based index in page.get_images(full=True), the k of the
extracted file name img_pNN_k.png), or --image-name img_pNN_k.png (page and index from the name). A page with a
single image needs no selection.

CLI (repository root):
    uv run python -m pic_layouts.harness.pdfscale PDF --page N [--xref X | --image-index K | --image-name NAME]
        [--min-len-pt 5] [--margin-pt 20] [--thin-pt 3] [--near-pt 30] [--json]
API: scale_lines(pdf, page, xref=None, image_index=None, ...) -> dict; page_to_image(transform, w, h, x, y).
"""

from __future__ import annotations

import argparse
import json
import math
import re
from collections.abc import Sequence
from pathlib import Path
from typing import Any

CAPS = {0: "butt", 1: "round", 2: "square"}


def _pymupdf() -> Any:
    try:
        import pymupdf
    except ImportError as e:  # pragma: no cover
        raise ImportError("pdfscale needs PyMuPDF (pymupdf; fetch extra: uv sync --extra fetch --inexact)") from e
    return pymupdf


def page_to_image(transform: Sequence[float], width: int, height: int, x: float, y: float) -> tuple[float, float]:
    """Page point (pt, PyMuPDF y-down page space) -> image px of the placed image. transform = (a, b, c, d, e, f),
    the PyMuPDF matrix mapping the unit square (image top-left (0, 0), bottom-right (1, 1)) to the page."""
    a, b, c, d, e, f = (float(v) for v in transform)
    det = a * d - b * c
    if abs(det) < 1e-12:
        raise ValueError(f"degenerate image transform {transform}")
    dx, dy = x - e, y - f
    u = (d * dx - c * dy) / det
    v = (-b * dx + a * dy) / det
    return u * width, v * height


def _select_image(page: Any, xref: int | None, image_index: int | None) -> tuple[int, int]:
    """(xref, 1-based index) of the selected image on the page."""
    imgs = page.get_images(full=True)
    if not imgs:
        raise ValueError(f"page {page.number + 1} has no images")
    if xref is not None:
        for k, im in enumerate(imgs, start=1):
            if int(im[0]) == xref:
                return xref, k
        raise ValueError(f"xref {xref} not on page {page.number + 1}; images: {[int(i[0]) for i in imgs]}")
    if image_index is not None:
        if not 1 <= image_index <= len(imgs):
            raise ValueError(f"image index {image_index} out of 1..{len(imgs)} on page {page.number + 1}")
        return int(imgs[image_index - 1][0]), image_index
    if len(imgs) == 1:
        return int(imgs[0][0]), 1
    raise ValueError(f"page {page.number + 1} has {len(imgs)} images: pass --xref or --image-index "
                     f"(1-based, xrefs {[int(i[0]) for i in imgs]})")


def _segments(path: dict[str, Any], thin_pt: float) -> list[tuple[str, tuple[float, float], tuple[float, float], float]]:
    """(kind, p0, p1, thickness) for the straight axis-aligned pieces of one drawing path; rectangles and quads become
    their long mid-line with the short side as thickness."""
    out: list[tuple[str, tuple[float, float], tuple[float, float], float]] = []
    for it in path.get("items", []):
        if it[0] == "l":
            out.append(("line", (it[1].x, it[1].y), (it[2].x, it[2].y), float(path.get("width") or 0.0)))
        elif it[0] in ("re", "qu"):
            r = it[1] if it[0] == "re" else it[1].rect
            if it[0] == "qu" and not it[1].is_rectangular:
                continue
            w, h = abs(r.x1 - r.x0), abs(r.y1 - r.y0)
            if min(w, h) > thin_pt:
                continue
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            if w >= h:
                out.append(("rect", (min(r.x0, r.x1), cy), (max(r.x0, r.x1), cy), h))
            else:
                out.append(("rect", (cx, min(r.y0, r.y1)), (cx, max(r.y0, r.y1)), w))
    return out


def scale_lines(pdf: str | Path, page: int, xref: int | None = None, image_index: int | None = None,
                min_len_pt: float = 5.0, margin_pt: float = 20.0, thin_pt: float = 3.0, near_pt: float = 30.0,
                axis_tol_pt: float = 0.05) -> dict[str, Any]:
    """Image placement and the axis-aligned vector lines over it (see module docstring). page: 1-based."""
    pymupdf = _pymupdf()
    doc = pymupdf.open(str(pdf))
    if not 1 <= page <= doc.page_count:
        raise ValueError(f"page {page} out of 1..{doc.page_count}")
    pg = doc[page - 1]
    xr, k = _select_image(pg, xref, image_index)
    info = [i for i in pg.get_image_info(xrefs=True) if int(i.get("xref", 0)) == xr]
    if not info:
        raise ValueError(f"image xref {xr} has no placement on page {page}")
    notes = []
    if len(info) > 1:
        notes.append(f"image placed {len(info)} times on the page; using the first placement")
    if pg.rotation:
        notes.append(f"page /Rotate {pg.rotation}: coordinates are unrotated page space")
    im = info[0]
    W, H = int(im["width"]), int(im["height"])
    tr = tuple(float(v) for v in im["transform"])
    bx0, by0, bx1, by1 = (float(v) for v in im["bbox"])
    sx = math.hypot(tr[0], tr[1]) / W  # pt per image px along image x
    sy = math.hypot(tr[2], tr[3]) / H
    spans = []
    for blk in pg.get_text("dict")["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln.get("spans", []):
                if sp["text"].strip():
                    spans.append((sp["text"].strip(), tuple(float(v) for v in sp["bbox"])))
    items = []
    for d in pg.get_drawings():
        for kind, p0, p1, thick in _segments(d, thin_pt):
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            if not (abs(dx) <= axis_tol_pt or abs(dy) <= axis_tol_pt):
                continue
            ln_pt = math.hypot(dx, dy)
            if ln_pt < min_len_pt:
                continue
            lx0, lx1, ly0, ly1 = min(p0[0], p1[0]), max(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[1], p1[1])
            if lx1 < bx0 - margin_pt or lx0 > bx1 + margin_pt or ly1 < by0 - margin_pt or ly0 > by1 + margin_pt:
                continue
            q0, q1 = page_to_image(tr, W, H, *p0), page_to_image(tr, W, H, *p1)
            ln_px = math.hypot(q1[0] - q0[0], q1[1] - q0[1])
            caps = d.get("lineCap") or (0, 0, 0)
            cap = CAPS.get(int(caps[0]), str(caps[0])) if kind == "line" else "none"
            ext = thick if kind == "line" and cap in ("round", "square") else 0.0  # half width at each end
            near = []
            for text, sb in spans:
                gx = max(sb[0] - lx1, lx0 - sb[2], 0.0)
                gy = max(sb[1] - ly1, ly0 - sb[3], 0.0)
                dist = math.hypot(gx, gy)
                if dist <= near_pt:
                    near.append({"text": text, "dist_pt": round(dist, 2), "bbox_pt": [round(v, 2) for v in sb]})
            near.sort(key=lambda t: t["dist_pt"])
            items.append({
                "kind": kind, "orient": "h" if abs(dy) <= axis_tol_pt else "v",
                "p0_pt": [round(p0[0], 4), round(p0[1], 4)], "p1_pt": [round(p1[0], 4), round(p1[1], 4)],
                "len_pt": round(ln_pt, 4), "p0_px": [round(q0[0], 2), round(q0[1], 2)],
                "p1_px": [round(q1[0], 2), round(q1[1], 2)], "len_px": round(ln_px, 3),
                "vis_len_pt": round(ln_pt + ext, 4), "vis_len_px": round((ln_pt + ext) * ln_px / ln_pt, 3),
                "width_pt": round(thick, 4), "cap": cap, "color": d.get("color"), "fill": d.get("fill"),
                "type": d.get("type"), "text_near": near[:4]})
    items.sort(key=lambda r: (r["p0_pt"][1], r["p0_pt"][0]))
    # duplicate segments (drawn twice, or reversed) are listed once
    uniq, seen = [], set()
    for r in items:
        key = (r["kind"], *sorted((tuple(r["p0_pt"]), tuple(r["p1_pt"]))), r["width_pt"], str(r["fill"]))
        if key not in seen:
            seen.add(key)
            uniq.append(r)
    return {"pdf": str(pdf), "page": page,
            "image": {"xref": xr, "index": k, "file": f"img_p{page:02d}_{k}.png", "width": W, "height": H,
                      "bbox_pt": [bx0, by0, bx1, by1], "transform": list(tr), "pt_per_px": sx,
                      "pt_per_px_y": sy},
            "notes": notes, "items": uniq}


def _report(res: dict[str, Any]) -> str:
    im = res["image"]
    out = [f"{res['pdf']} page {res['page']}: image xref {im['xref']} (index {im['index']}, {im['file']}) "
           f"{im['width']} x {im['height']} px, bbox pt {[round(v, 3) for v in im['bbox_pt']]}, "
           f"{im['pt_per_px']:.7g} pt per image px (x), {im['pt_per_px_y']:.7g} (y)"]
    out += [f"note: {n}" for n in res["notes"]]
    out.append(f"{len(res['items'])} axis-aligned vector line(s) over the image:")
    for r in res["items"]:
        out.append(f"  {r['kind']:4s} {r['orient']} pt {r['p0_pt']} -> {r['p1_pt']} len {r['len_pt']:.3f} pt = "
                   f"{r['len_px']:.2f} image px (px {r['p0_px']} -> {r['p1_px']}); width {r['width_pt']} pt, "
                   f"cap {r['cap']}, visible {r['vis_len_px']:.2f} px; color {r['color']} fill {r['fill']}")
        for t in r["text_near"]:
            out.append(f"       text {t['text']!r} at {t['dist_pt']} pt")
    return "\n".join(out)


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--page", type=int, help="1-based page (implied by --image-name)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--xref", type=int)
    g.add_argument("--image-index", type=int, help="1-based index in page.get_images(full=True)")
    g.add_argument("--image-name", help="extracted file name img_pNN_k.png")
    ap.add_argument("--min-len-pt", type=float, default=5.0)
    ap.add_argument("--margin-pt", type=float, default=20.0)
    ap.add_argument("--thin-pt", type=float, default=3.0, help="max short side of a rectangle bar")
    ap.add_argument("--near-pt", type=float, default=30.0, help="text search distance")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    page, index = a.page, a.image_index
    if a.image_name:
        m = re.fullmatch(r"img_p(\d+)_(\d+)(\.\w+)?", Path(a.image_name).name)
        if not m:
            raise SystemExit(f"--image-name {a.image_name!r} is not img_pNN_k.png")
        if page is not None and page != int(m.group(1)):
            raise SystemExit(f"--page {page} disagrees with {a.image_name}")
        page, index = int(m.group(1)), int(m.group(2))
    if page is None:
        raise SystemExit("--page (or --image-name) required")
    res = scale_lines(a.pdf, page, a.xref, index, a.min_len_pt, a.margin_pt, a.thin_pt, a.near_pt)
    print(json.dumps(res, indent=1) if a.json else _report(res))


if __name__ == "__main__":
    main()
