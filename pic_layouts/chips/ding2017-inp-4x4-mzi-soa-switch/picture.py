"""Make the working picture of the die from Fig. 3(b) of Ding et al., IEEE J. Sel. Top. Quantum Electron. 24(1), 3600108
(2018).

The photograph is panel (b) of the embedded image of Fig. 3 on p.3 (img_p03_1.png, 2000 x 2314 px). Its die outline is
1739.9 x 1067.9 px (half-intensity edges), a 1.629 aspect, while the dimension arrows printed on it read 6 mm x 4 mm (1.5)
and the text states a 4 mm x 6 mm sector (p.3). The horizontal axis agrees with the stated phase-modulator lengths (pad
columns 287.5 px and 259.7 px apart for the stated 1000 um and 900 um modulators: 3.48 and 3.47 um/px, against 3.448 from
the 6 mm arrow), so the panel reads squeezed vertically. The eight 45 deg in-block diagonals support the stretch
(printed slopes 0.896-0.930); the round pads argue against it (round on the printed panel, x/y 1.02); the vertical scale
is right to about +-4 percent (config/scale.yaml evidence). This script crops the panel
(x 150-2000, y 1180-2314 of the embedded image) and stretches it vertically by Y_STRETCH (bicubic) so that one scale holds
on both axes. Not rotated (the die edges are level within 0.5 px over 1700 px), not mirrored. The published web copy is
made from the original panel crop, not from this one.

    uv run python -m pic_layouts.chips.ding2017-inp-4x4-mzi-soa-switch.picture <img_p03_1.png> <out.png> [--web <web.png>]
"""

import argparse

from PIL import Image

CROP = (150, 1180, 2000, 2314)  # panel (b) with its arrows, in px of the embedded image
# [measured: die edges x 200.0-1939.9, y 1240.1-2308.0 px (half-intensity, 5 rows / 4 columns, spread under 0.5 px);
# 6000 / 1739.9 = 3.4485 um/px across, 4000 / 1067.9 = 3.7457 um/px down; ratio 1.0862]
Y_STRETCH = 1.0862


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--web", help="also write the unstretched panel crop (the published picture)")
    a = ap.parse_args()
    im = Image.open(a.src).convert("RGB").crop(CROP)
    if a.web:
        im.save(a.web)
    w, h = im.size
    im.resize((w, round(h * Y_STRETCH)), Image.BICUBIC).save(a.out)
    print(f"wrote {a.out} {w} x {round(h * Y_STRETCH)}")


if __name__ == "__main__":
    main()
