"""Make the working picture of the die from Fig. 4 of Doerr and Taunay, IEEE Photon. Technol. Lett. 23(9), 597 (2011).

The photograph is the embedded image of Fig. 4 on p.2 (1025 x 464 px). It is turned 0.25 deg counter-clockwise about its
centre, same size, bicubic, corners filled white (the page background), so that the pad rows, the capacitor bar and the
left die edge run level and upright. Not mirrored. The published web copy is made from the original, not from this one.

    uv run python -m pic_layouts.chips.doerr2011b-si-mcf-diversity-rx.picture <img_p02_1.png> <out.png>
"""

import sys

from pic_layouts.harness import tiles

ROTATE_DEG = 0.25  # CCW on screen [measured: line fits of the pad tops, the bar edges and the die edges tilt 0.19-0.30 deg clockwise]


def main() -> None:
    tiles.deskew(sys.argv[1], sys.argv[2], ROTATE_DEG, fill=(255, 255, 255))


if __name__ == "__main__":
    main()
