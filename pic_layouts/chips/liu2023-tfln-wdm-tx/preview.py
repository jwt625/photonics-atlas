"""Chips-tab preview at the layout's own aspect ratio: app/static/pic_layouts/liu2023-tfln-wdm-tx/layout.png.

Same rendering as pic_layouts/render_preview.py (KLayout, the chip .lyp, dark background, texts hidden), but the image
is sized to the top-cell bounding box plus a 2 % margin instead of a square. Run from the repository root:
    uv run python -m pic_layouts.chips.liu2023-tfln-wdm-tx.preview [--width 1600]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import klayout.db as db
import klayout.lay as lay

CHIP = Path(__file__).resolve().parent
REPO = CHIP.parents[2]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gds", type=Path, default=CHIP / "outputs" / "layout.gds")
    ap.add_argument("--lyp", type=Path, default=CHIP / "outputs" / "liu2023-tfln-wdm-tx.lyp")
    ap.add_argument("--out", type=Path, default=REPO / "app" / "static" / "pic_layouts" / CHIP.name / "layout.png")
    ap.add_argument("--width", type=int, default=1600)
    a = ap.parse_args()
    ly = db.Layout()
    ly.read(str(a.gds))
    bb = ly.top_cell().dbbox()
    m = 0.02 * max(bb.width(), bb.height())
    box = db.DBox(bb.left - m, bb.bottom - m, bb.right + m, bb.top + m)
    h = round(a.width * box.height() / box.width())
    view = lay.LayoutView()
    view.set_config("background-color", "#0d0d0d")
    view.set_config("grid-visible", "false")
    view.set_config("text-visible", "false")
    view.load_layout(str(a.gds), True)
    view.load_layer_props(str(a.lyp))
    view.max_hier()
    view.zoom_box(box)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    view.save_image_with_options(str(a.out), a.width, h, 0, 0, 0, db.DBox(), False)
    print(f"wrote {a.out.relative_to(REPO)} {a.width} x {h}")


if __name__ == "__main__":
    main()
