"""Make the comparison copy references/fig3a_rect.png from Fig. 3(a) of Akazawa et al., arXiv:2609.24611 (2026), p.4.

The figure is a microscope picture stitched from exposures: its lower half sits about 5 px to the left of the upper half, with
a slanted transition at y = 780-1400 px, and all rows rise to the right by 0.017 deg. Each output px is read from the source at
a shifted position (cubic interpolation); the shift table, a few points by height, is config/picture.yaml. Not mirrored, not
scaled: the picture frame is that of the figure. The copy serves comparison only; the published micrograph is the figure itself.

    uv run python pic_layouts/chips/akazawa2026-ingaasp-si-mesh/picture.py <embedded figure image> <out.png>
"""

import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import map_coordinates


def main() -> None:
    src, out = sys.argv[1], sys.argv[2]
    t = yaml.safe_load((Path(__file__).resolve().parent / "config" / "picture.yaml").read_text())
    a = np.asarray(Image.open(src).convert("RGB"), float)
    h, w = a.shape[:2]
    f = RegularGridInterpolator(([r[0] for r in t["dx"]], t["x"]), np.array([r[1] for r in t["dx"]], float))
    y, x = np.mgrid[0:h, 0:w].astype(float)
    x += 0.5  # px centres
    y += 0.5
    u = x + f(np.stack([y, x], -1))
    v = y - float(t["tilt"]) * (x - float(t["x_mid"]))
    im = np.stack([map_coordinates(a[..., c], [v - 0.5, u - 0.5], order=3, mode="nearest") for c in range(3)], -1)
    Image.fromarray(np.clip(im, 0, 255).round().astype("uint8")).save(out)


if __name__ == "__main__":
    main()
