"""Make the working picture of the die from Fig. 18 of Doerr, Front. Phys. 3:37 (2015).

The photograph is the lower part of the embedded figure image. It is cropped, stretched in height and turned by a small
angle in one resampling step, so that the grating arms (drawn at 45 degrees in Fig. 2 of Doerr and Chen, ECOC 2010)
run at 45 degrees and the rows run level. Not mirrored: the picture frame is the frame of the figure as published.

    uv run python pic_layouts/chips/doerr2015-si-dqpsk-rx/picture.py <figure image> <out.png>
"""

import math
import sys

from PIL import Image

CROP = (30, 600, 2556, 1731)  # px in the embedded figure image (2835 x 1837)
STRETCH_Y = 1.01503  # [measured: mean angle of 12 grating-arm guides 44.57 deg before, 45.0 after]
ROTATE_DEG = 0.045  # CCW on screen [measured: coupler row y 584.1 at x 329, 585.7 at x 2385 before]
SIZE = (2526, 1148)


def main() -> None:
    src, out = sys.argv[1], sys.argv[2]
    im = Image.open(src).convert("RGB")
    cx, cy = SIZE[0] / 2, SIZE[1] / 2
    t = math.radians(ROTATE_DEG)
    c, s = math.cos(t), math.sin(t)
    # output px -> input px (inverse map): undo the rotation about the centre, then the stretch, then the crop
    a = (c, -s, CROP[0] + cx - c * cx + s * cy, s / STRETCH_Y, c / STRETCH_Y, CROP[1] + (cy - s * cx - c * cy) / STRETCH_Y)
    im.transform(SIZE, Image.AFFINE, a, resample=Image.BICUBIC).save(out)


if __name__ == "__main__":
    main()
