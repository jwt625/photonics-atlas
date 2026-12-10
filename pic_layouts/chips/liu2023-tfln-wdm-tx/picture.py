"""Deskewed local copy of the chip picture (Fig. 3(a), p.6): references/fig3a_deskewed.png.

The paper image is turned 0.063 deg clockwise on screen (straight bus and modulator rows fitted; config/scale.yaml
image.deskew_deg). The copy is rotated back about the image centre (bicubic, filled with the measured background colour
of config/render.yaml) so the layout's axis-aligned frame matches it. Run from the repository root:
    uv run python -m pic_layouts.chips.liu2023-tfln-wdm-tx.picture
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image

from pic_layouts.harness.chipcfg import ChipConfig

CHIP = Path(__file__).resolve().parent


def main() -> None:
    cfg = ChipConfig(CHIP)
    sc = cfg.load("scale.yaml")
    background = tuple(int(v) for v in cfg.load("render.yaml")["background"])
    src = cfg.resolve(sc["image"]["source"])
    out = cfg.resolve(sc["image"]["path"])
    im = Image.open(src).convert("RGB")
    rot = im.rotate(float(sc["image"]["deskew_deg"]), resample=Image.BICUBIC,
                    center=(im.width / 2, im.height / 2), fillcolor=background)
    out.parent.mkdir(parents=True, exist_ok=True)
    rot.save(out)
    print(f"wrote {out.relative_to(CHIP)} {rot.size}")


if __name__ == "__main__":
    main()
