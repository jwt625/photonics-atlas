"""Deskewed local copy of the vendor picture: references/spx_800g_2xfr4_rx_deskewed.png.

The die in the picture is turned 0.17 deg counter-clockwise on screen (die edge line fits; config/scale.yaml
image.deskew_deg). The copy is rotated back about the image centre (bicubic, same size, corners filled with
image.fill) so the layout's axis-aligned frame matches it. Run from the repository root:
    uv run python -m pic_layouts.chips.poet-800g-2xfr4-rx.picture
"""

from __future__ import annotations

from pathlib import Path

from pic_layouts.harness import tiles
from pic_layouts.harness.chipcfg import ChipConfig

CHIP = Path(__file__).resolve().parent


def main() -> None:
    cfg = ChipConfig(CHIP)
    im = cfg.load("scale.yaml")["image"]
    out = tiles.deskew(cfg.resolve(im["source"]), cfg.resolve(im["path"]), float(im["deskew_deg"]),
                       tuple(int(v) for v in im["fill"]))
    print(f"wrote {out.relative_to(CHIP)}")


if __name__ == "__main__":
    main()
