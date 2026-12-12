"""Render a published GDS with its .lyp to the Chips tab preview PNG (KLayout; inputs are read only).

Default (--fit): the image has the aspect ratio of the layout's top-cell bounding box plus a margin (default 2 % of
the long side on every side); width = size, height derived. --square: the old size x size image with KLayout zoom-fit.
Top cell: the top cell with the largest bounding box. Rendering: background #0d0d0d, grid off, texts hidden, all
hierarchy levels.

Usage: uv run python -I pic_layouts/render_preview.py <gds> <lyp> <out.png> [size_px=1600] [--fit | --square]
    [--margin 0.02]
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

import klayout.db as db
import klayout.lay as lay


def fit_box(gds: str, margin: float = 0.02) -> db.DBox:
    """Bounding box (um) of the largest top cell, grown by margin x its long side on every side."""
    ly = db.Layout()
    ly.read(gds)
    tops = sorted(ly.top_cells(), key=lambda t: -t.dbbox().area())
    if not tops:
        raise ValueError(f"{gds}: no top cell")
    bb = tops[0].dbbox()
    m = margin * max(bb.width(), bb.height())
    return db.DBox(bb.left - m, bb.bottom - m, bb.right + m, bb.top + m)


def render(gds: str, lyp: str, out: str, size: int = 1600, fit: bool = True, margin: float = 0.02) -> tuple[int, int]:
    """Write the preview PNG; returns (width, height) in px."""
    box = fit_box(gds, margin) if fit else None
    w, h = (size, max(1, round(size * box.height() / box.width()))) if box is not None else (size, size)
    view = lay.LayoutView()
    view.set_config("background-color", "#0d0d0d")
    view.set_config("grid-visible", "false")
    view.set_config("text-visible", "false")
    view.load_layout(gds, True)
    view.load_layer_props(lyp)
    view.max_hier()
    if box is not None:
        view.zoom_box(box)
    else:
        view.zoom_fit()
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    view.save_image_with_options(out, w, h, 0, 0, 0, db.DBox(), False)
    return w, h


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("gds")
    ap.add_argument("lyp")
    ap.add_argument("out")
    ap.add_argument("size", nargs="?", type=int, default=1600, help="image width in px (square: side)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--fit", dest="fit", action="store_true", default=True,
                   help="aspect of the top-cell bbox plus margin (default)")
    g.add_argument("--square", dest="fit", action="store_false", help="size x size, KLayout zoom-fit")
    ap.add_argument("--margin", type=float, default=0.02, help="--fit margin as a fraction of the long side")
    a = ap.parse_args(argv)
    w, h = render(a.gds, a.lyp, a.out, a.size, a.fit, a.margin)
    print(f"{a.out} ({w} x {h})")


if __name__ == "__main__":
    main()
