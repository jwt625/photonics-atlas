"""Measure the large dummy-fill squares on Fig. 3d -> config/fill.yaml (generated, do not edit).

The cream squares are bright in all three colour channels, the orange metal and the red fine-fill field are dark in
blue, so each square is one local maximum of the smoothed channel minimum. Kept when the maximum stands at least
CONTRAST above its 5 x 5 px surroundings. Maxima inside the pads (the openings show a checker pattern) are skipped: pad
centres from config/placement.yaml, moved by the measured slope of their row on the picture (`row_slope`), pad edge plus
one pixel; of two maxima closer than MIN_DIST the brighter one is kept. Squares over traces
are found too; bright spots of the traces themselves are removed (below SPOT_GB in green + blue and not between two
squares of a row or column). Position = centroid of the 3 x 3 px around the maximum, then the median line of the
squares of the same row and column nearby, then the even pitch of its run along the row and the column (the squares
stand on a regular grid; a single centroid scatters by about 0.3 px, up to 1 px where a trace passes beside it). Needs the local picture (scale.yaml image.path). Run from the repository root:
    uv run python -m pic_layouts.chips.rizzo2023-kerr-dwdm-tx.fill_scan
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import yaml
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree

from pic_layouts.harness.chipcfg import ChipConfig

CHIP = Path(__file__).resolve().parent
HALF_PAD_PX = 12.1  # [measured: pad edges 11.1 px from the centre] plus 1 px
PITCH_PX = 4.85  # [measured: runs of 100 squares on the picture, 13.2 um]
BRIGHT, CONTRAST, MIN_DIST = 128.0, 38.0, 3.4  # [measured on 8x overlays]
CLOSE_PX = 4.0  # [measured: the closest real squares are 3.9-4.3 px apart]
SPOT_GB = 352.0  # [measured: 6-8x crops of the 64 dimmest maxima]


def regular(Q: np.ndarray, reach: float = 25.0, tol: float = 1.0) -> np.ndarray:
    """y from the median of the squares of the same row within `reach` px, x from those of the same column."""
    tree, out = cKDTree(Q), Q.copy()
    for i, (x, y) in enumerate(Q):
        N = Q[tree.query_ball_point((x, y), reach)]
        row, col = N[np.abs(N[:, 1] - y) < tol], N[np.abs(N[:, 0] - x) < tol]
        if len(row) >= 3:
            out[i, 1] = np.median(row[:, 1])
        if len(col) >= 3:
            out[i, 0] = np.median(col[:, 0])
    return out


def even_pitch(Q: np.ndarray, n: int = 4, tol: float = 1.2) -> np.ndarray:
    """Each coordinate from the median of the PITCH_PX grid through the run of neighbours along it (up to n on each
    side, a run ends where a square is missing)."""
    tree, out = cKDTree(Q), Q.copy()
    for i, q in enumerate(Q):
        N = Q[tree.query_ball_point(q, (n + 0.5) * PITCH_PX)] - q
        for ax in (0, 1):
            v = np.sort(N[np.abs(N[:, 1 - ax]) < 1.0][:, ax])
            k = np.round(v / PITCH_PX)
            r = v - k * PITCH_PX
            run = [0.0]
            for sg in (1, -1):
                for m in range(1, n + 1):
                    hit = r[k == sg * m]
                    if not len(hit) or abs(hit[0] - np.median(run)) > tol:
                        break
                    run.append(float(hit[0]))
            if len(run) >= 3:
                out[i, ax] = q[ax] + np.median(run)
    return out


def _inline(d: np.ndarray) -> bool:
    """Neighbours on both sides in the same row, or in the same column (d = offsets of the neighbours, px)."""
    row, col = d[np.abs(d[:, 1]) < 1.0][:, 0], d[np.abs(d[:, 0]) < 1.0][:, 1]
    return any((v > 3.5).any() and (v < -3.5).any() for v in (row, col))


def main() -> None:
    cfg = ChipConfig(CHIP)
    pl = cfg.load("placement.yaml")
    a = np.asarray(Image.open(CHIP / cfg.scale["image"]["path"]).convert("RGB")).astype(float)
    m = a.min(2)
    g = nd.gaussian_filter(m, 0.6)
    low = nd.percentile_filter(g, 20, size=(5, 5))
    ys, xs = np.nonzero((g == nd.maximum_filter(g, size=3)) & (g > BRIGHT) & (g - low > CONTRAST))
    d, bk = pl["dc"], pl["banks"]
    tilt = pl["row_slope"]

    def row(name: str, xs_, y: float) -> list[tuple[float, float]]:
        return [(x, y + tilt[name] * 1e-3 * (x - tilt["x0"])) for x in xs_]

    rf_x = [bk["mod_x0"] + bk["mod_dx"] * k + s for k in range(8) for s in (-18.38, 18.38)]
    pads = row("top", d["top_x"], d["top_y"]) + row("bottom", d["bot_x"], d["bot_y"])
    pads += [(d["left_x"], y) for y in d["left_y"]]
    for b, y in bk["pad_rows"].items():
        pads += row(b, rf_x, y)
    pd = np.array(pads, float)
    yy, xx = np.mgrid[-1:2, -1:2]
    pts = []
    for y, x in zip(ys, xs, strict=True):
        if not (2 <= y < m.shape[0] - 2 and 2 <= x < m.shape[1] - 2):
            continue
        if (np.abs(pd - [x, y]).max(1) < HALF_PAD_PX).any():
            continue
        w = np.clip(m[y - 1 : y + 2, x - 1 : x + 2] - m[y - 2 : y + 3, x - 2 : x + 3].min(), 0, None)
        pts.append((x + (w * xx).sum() / w.sum(), y + (w * yy).sum() / w.sum(), g[y, x]))
    P = np.array(pts)
    P = P[np.argsort(-P[:, 2], kind="stable")]
    tree, drop = cKDTree(P[:, :2]), np.zeros(len(P), bool)
    for i in range(len(P)):
        if not drop[i]:
            for j in tree.query_ball_point(P[i, :2], MIN_DIST):
                if j > i:
                    drop[j] = True
    Q = P[~drop][:, :2]
    # bright spots of the metal traces: less green + blue than a square, and not between two squares of a row or column
    ix = np.floor(Q).astype(int)
    gb = np.max([a[np.clip(ix[:, 1] + j, 0, a.shape[0] - 1), ix[:, 0] + i, 1:].sum(1) for i in (0, 1) for j in (0, 1)], axis=0)
    t = cKDTree(Q)
    inline = np.array([_inline(Q[t.query_ball_point(q, 6.2)] - q) for q in Q])
    spot = (gb < SPOT_GB) & ~inline
    print(f"{int(spot.sum())} bright spots of traces removed")
    low_gb = np.sort(gb[~spot])[:5]
    print(f"lowest green + blue kept: {low_gb.astype(int).tolist()}")
    Q, gb = even_pitch(regular(Q[~spot])), gb[~spot]
    near = [(i if gb[i] < gb[j] else j) for i, j in cKDTree(Q).query_pairs(CLOSE_PX)]
    hl = [k for k in near if gb[k] < SPOT_GB]  # an extra maximum between two rows of the grid
    print(f"highlights closer than the grid removed: {[Q[k].round(1).tolist() for k in hl]}")
    Q = np.delete(Q, hl, axis=0)
    out = sorted(([round(float(x), 1), round(float(y), 1)] for x, y in Q), key=lambda p: (p[1], p[0]))
    rows: dict[float, list[float]] = {}
    for x, y in out:
        rows.setdefault(y, []).append(x)
    txt = [
        "# Large dummy-fill square centres (image px). Generated by fill_scan.py (do not edit).",
        "source: '[measured: cream fill squares on Fig. 3d, one intensity maximum per square, centroids on the median line and even pitch of their row and column]'",
        f"count: {len(out)}",
        "rows:   # y: [x, ...]",
    ]
    txt += [f"  {y}: [{', '.join(str(v) for v in xs_)}]" for y, xs_ in rows.items()]
    p = CHIP / "config" / "fill.yaml"
    p.write_text("\n".join(txt) + "\n")
    n = sum(len(v) for v in yaml.safe_load(p.read_text())["rows"].values())
    print(f"wrote config/fill.yaml: {n} squares ({len(pts)} maxima, {int(drop.sum())} doubles removed)")


if __name__ == "__main__":
    main()
