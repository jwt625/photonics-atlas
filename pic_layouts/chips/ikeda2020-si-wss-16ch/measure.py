"""Picture measurements of Fig. 2 (img_p03_2.png, references/fig2.png) and the unit-cell micrograph of Fig. 1
(img_p02_1.png, references/fig1.png): prints the anchors copied into config/placement.yaml and config/cells.yaml, and
writes config/fill.yaml (generated, do not edit) with the dummy-fill grid and every square found on it.

Positions are image px (pixel i spans [i, i + 1], so a pixel centre is i + 0.5), minima refined by a parabola through
three samples. Waveguides on Fig. 2 read as dark bands about 2.5 px wide (the G channel is the clearest; the picture
is blue-saturated).

Rows: the four guide minima of each row (upper bus, upper inner guide, lower inner guide, lower bus; the drop guide is
one band with its bus) on 3 px wide G columns at x = cell centre + 33 to + 45 px (east of the switch, off the strips,
the leads and the dark band beside the upper C-DC); the row centre is the mean of the four (the cell is symmetric).

Leads: the x of each traced heater lead (and of the line above strip 2) is the centroid of its G contrast across x
(background less the line, above half its peak) over y bands free of guides.

Fill (one class): squares of one size on a staggered grid (odd grid columns offset in y against even ones). The grid is
fitted by least squares to the centres of isolated squares (half-level edges of 7 px wide G profiles through the node,
background brighter by 20 or more on all four sides); the side is the mean of their widths and heights. A node holds a
square when its 15 x 15 px core is darker than the 85th percentile of its 61 px neighbourhood by 28 or more (22 when all
four sides are light) with a core spread under 9 (12), and the background 16 px away is light on 3 or more sides (a
strip or a lead, dark above and below, fails); pixels of the white channel labels (G above 175, grown by 1 px) are left out. A node
whose square crosses the photograph edge holds a cut square when its visible part (5 px or more each way) is darker
than the 85th percentile of its neighbourhood inside the photograph by 20 or more with a spread of 6 or less (3 px in
from its blurred edges), 2 or more of its probes 16 px out that fall inside the photograph are light, and it lies
off the column strips. The colour of
the squares changes from violet on the left to magenta on the right with x (a gradient of the micrograph, not a second
class).

Run from the repository root (needs the local pictures):
    uv run python -m pic_layouts.chips.ikeda2020-si-wss-16ch.measure
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import yaml
from PIL import Image

CHIP = Path(__file__).resolve().parent
FIG2 = CHIP / "references" / "fig2.png"
FIG1 = CHIP / "references" / "fig1.png"
PHOTO = (109.0, 43.0, 1113.0, 419.0)  # [measured] photo window of Fig. 2 (white margins and labels outside)
COLS = (358.55, 487.64, 616.47, 746.46, 875.19, 1004.74)  # cell centres x px (config/placement.yaml cells.col_x)
STRIPS = ((355.5, 372.9), (486.0, 502.7), (613.2, 631.0), (743.3, 760.9), (830.8, 849.1), (960.3, 978.2))
GRID0 = (222.0, 35.54, 135.46, 147.5, 35.68)  # starting grid (x0, pitch x, y0 even, y0 odd, pitch y) before the fit
LABEL_G = 175.0  # white channel labels of the figure (the light field reads under 160), mask grown by 1 px
# lead: (start x px, y bands free of guides) -> measured centre x
LEADS = {
    "ch01_hu": (305.9, [(46, 74)]), "ch01_hl": (280.0, [(46, 74), (90, 104)]),
    "ch07_hu": (254.2, [(125, 180)]), "ch07_hl": (228.3, [(125, 180)]),
    "ch13_hu": (202.5, [(125, 180), (232, 288)]), "ch13_hl": (176.7, [(125, 180), (232, 288)]),
    "ch02_hu": (460.7, [(46, 72)]), "ch08_hu": (434.9, [(46, 72), (125, 180)]),
    "ch08_hl": (409.2, [(46, 72), (125, 180)]), "ch03_hu": (589.6, [(46, 72)]),
    "ch15_hu": (563.8, [(232, 288)]), "ch15_hl": (538.2, [(46, 72), (125, 180), (232, 288)]),
    "ch06_hu": (1003.7, [(46, 72)]), "ch06_hl": (1029.5, [(46, 72)]), "ch12_hu": (1055.3, [(46, 72), (125, 180)]),
    "strip_c2_top": (486.6, [(46, 72)]),
}


def _rgb(p: Path) -> np.ndarray:
    return np.asarray(Image.open(p).convert("RGB"), float)


def minima(v: np.ndarray, off: float, thr: float) -> list[float]:
    out = []
    for i in range(1, len(v) - 1):
        if v[i] <= v[i - 1] and v[i] < v[i + 1] and v[i] < thr:
            d = v[i - 1] - 2 * v[i] + v[i + 1]
            o = 0.5 * (v[i - 1] - v[i + 1]) / d if d > 0 else 0.0
            out.append(round(off + i + 0.5 + o, 2))
    return out


def minima_n(v: np.ndarray, off: float, n: int) -> list[float]:
    """Positions of the n deepest local minima of v, sorted."""
    out = []
    for i in range(1, len(v) - 1):
        if v[i] <= v[i - 1] and v[i] < v[i + 1]:
            d = v[i - 1] - 2 * v[i] + v[i + 1]
            o = 0.5 * (v[i - 1] - v[i + 1]) / d if d > 0 else 0.0
            out.append((v[i], off + i + 0.5 + o))
    out.sort()
    return sorted(q for _, q in out[:n])


def rows_fig2(G: np.ndarray) -> dict[str, dict]:
    """Four guide minima and the row centre of each row (G channel)."""
    out = {}
    for ri, (name, (y0, y1)) in enumerate({"row1": (70, 130), "row2": (178, 238), "row3": (286, 346)}.items()):
        sets = []
        for c in COLS[: 6 if ri < 2 else 4]:
            for dx in (33, 36, 39, 42, 45):
                x = int(round(c + dx))
                m = minima_n(G[y0:y1, x - 1:x + 2].mean(axis=1), y0, 4)
                if len(m) == 4:
                    sets.append(m)
        a = np.array(sets)
        out[name] = {"guides": [round(float(v), 2) for v in a.mean(axis=0)], "centre": round(float(a.mean()), 2),
                     "samples": len(a)}
    return out


def leads_fig2(G: np.ndarray) -> dict[str, float]:
    """Centre x of each traced lead: G contrast centroid across x over guide-free y bands."""
    out = {}
    for name, (x, bands) in LEADS.items():
        xs = np.arange(int(x) - 6, int(x) + 7)
        prof = np.mean([G[a:b, xs[0]:xs[-1] + 1].mean(axis=0) for a, b in bands], axis=0)
        c = np.clip(max(prof[0], prof[-1]) - prof, 0, None)
        w = c * (c > 0.5 * c.max())
        out[name] = round(float((w * (xs + 0.5)).sum() / w.sum()), 2)
    return out


def uturns_fig2(L: np.ndarray, rows: dict[str, list[float]]) -> dict[str, list[float]]:
    """Leftmost and rightmost U-turn centre x of each cell: minima on two lines between bus and inner guide."""
    out = {}
    for name, (yu, yl) in rows.items():
        xs = []
        for y in (yu + 4.5, yl - 4.5):
            xs.append(minima(L[int(y) - 1:int(y) + 2, 280:1090].mean(axis=0), 280, 120))
        out[name] = xs
    return out


def _edges(p: np.ndarray, off: int) -> tuple[float, float] | None:
    """Half-level crossings on both sides of the dark plateau at the middle of profile p."""
    n = len(p)
    c = n // 2
    lo = p[c - 5:c + 6].mean()
    hl, hr = (lo + p[:3].mean()) / 2, (lo + p[-3:].mean()) / 2
    il = next((i for i in range(c, 0, -1) if p[i - 1] >= hl > p[i] or p[i - 1] > hl >= p[i]), None)
    ir = next((i for i in range(c, n - 1) if p[i + 1] >= hr > p[i] or p[i + 1] > hr >= p[i]), None)
    if il is None or ir is None:
        return None
    return (off + il - 0.5 + (p[il - 1] - hl) / (p[il - 1] - p[il]),
            off + ir + 0.5 + (p[ir] - hr) / (p[ir] - p[ir + 1]))


def _node(g: tuple[float, ...], k: int, j: int) -> tuple[float, float]:
    x0, px, ye, yo, py = g
    return x0 + k * px, (yo if k % 2 else ye) + j * py


def fill_grid(G: np.ndarray) -> dict:
    """Grid fit, square side, and the nodes holding a whole or an edge-cut square (module docstring)."""
    X0, Y0, X1, Y1 = PHOTO
    Gm = np.where(np.pad(G > LABEL_G, 1)[2:, 1:-1] | np.pad(G > LABEL_G, 1)[:-2, 1:-1] | (G > LABEL_G)
                  | np.pad(G > LABEL_G, 1)[1:-1, 2:] | np.pad(G > LABEL_G, 1)[1:-1, :-2], np.nan, G)
    nodes = [(k, j) for k in range(-4, 28) for j in range(-6, 12)]
    # 1. isolated squares: centre and size from half-level edges
    iso = []
    for k, j in nodes:
        x, y = _node(GRID0, k, j)
        if not (x - 18 >= X0 and x + 18 <= X1 and y - 18 >= Y0 and y + 18 <= Y1):
            continue
        xi, yi = int(x), int(y)
        core = G[yi - 7:yi + 8, xi - 7:xi + 8]
        hp = G[yi - 3:yi + 4, xi - 18:xi + 19].mean(axis=0)
        vp = G[yi - 18:yi + 19, xi - 3:xi + 4].mean(axis=1)
        if core.std() > 9 or min(hp[:3].mean(), hp[-3:].mean(), vp[:3].mean(), vp[-3:].mean()) - core.mean() < 20:
            continue
        ex, ey = _edges(hp, xi - 18), _edges(vp, yi - 18)
        if ex and ey and 20 < ex[1] - ex[0] < 28 and 20 < ey[1] - ey[0] < 28:
            iso.append((k, j, (ex[0] + ex[1]) / 2, (ey[0] + ey[1]) / 2, ex[1] - ex[0], ey[1] - ey[0]))
    A = np.array(iso)
    k, j, cx, cy = A[:, 0], A[:, 1], A[:, 2], A[:, 3]
    sx = np.linalg.lstsq(np.vstack([np.ones_like(k), k]).T, cx, rcond=None)[0]
    par = k % 2
    sy = np.linalg.lstsq(np.vstack([1 - par, par, j]).T, cy, rcond=None)[0]
    g = (float(sx[0]), float(sx[1]), float(sy[0]), float(sy[1]), float(sy[2]))
    res = np.hypot(cx - (g[0] + g[1] * k), cy - (np.where(par, g[3], g[2]) + g[4] * j))
    side = float(np.mean(np.concatenate([A[:, 4], A[:, 5]])))
    # 2. presence per node
    h = side / 2
    whole, cut = [], []
    for k, j in nodes:
        x, y = _node(g, k, j)
        if x + h < X0 or x - h > X1 or y + h < Y0 or y - h > Y1:
            continue
        xi, yi = int(x), int(y)
        if x - h >= X0 and x + h <= X1 and y - h >= Y0 and y + h <= Y1:
            core = Gm[yi - 7:yi + 8, xi - 7:xi + 8]
            win = Gm[max(int(Y0), yi - 30):min(int(Y1), yi + 31), max(int(X0), xi - 30):min(int(X1), xi + 31)]
            c = float(np.nanpercentile(win, 85) - np.nanmean(core))
            sd = float(np.nanstd(core))
            light = 0
            for dx, dy in ((0, -16), (0, 16), (-16, 0), (16, 0)):
                yy, xx = yi + dy, xi + dx
                if Y0 + 1 <= yy < Y1 - 1 and X0 + 1 <= xx < X1 - 1:
                    v = Gm[yy - 1:yy + 2, xx - 6:xx + 7] if dy else Gm[yy - 6:yy + 7, xx - 1:xx + 2]
                    light += np.nanmean(v) - np.nanmean(core) > 0.55 * c
            if (c >= 28 and sd < 9 and light >= 3) or (c >= 22 and sd < 12 and light >= 4):
                whole.append([k, j])
            continue
        vx0, vx1, vy0, vy1 = max(X0, x - h), min(X1, x + h), max(Y0, y - h), min(Y1, y + h)
        if vx1 - vx0 < 5 or vy1 - vy0 < 5 or any(a - 2 < x < b + 2 or abs(x - a) < h or abs(x - b) < h
                                                 for a, b in STRIPS):
            continue
        core = G[int(vy0) + 3:int(vy1) - 2, int(vx0) + 3:int(vx1) - 2]  # 3 px in from the blurred edges
        win = G[max(int(Y0), yi - 30):min(int(Y1), yi + 31), max(int(X0), xi - 30):min(int(X1), xi + 31)]
        c = float(np.percentile(win, 85) - core.mean())
        xm, ym = int((vx0 + vx1) / 2), int((vy0 + vy1) / 2)
        probes = [G[yy - 1:yy + 2, xx - 1:xx + 2].mean() for xx, yy in ((xi - 16, ym), (xi + 16, ym), (xm, yi - 16),
                                                                         (xm, yi + 16))
                  if X0 + 2 <= xx < X1 - 2 and Y0 + 2 <= yy < Y1 - 2]
        if c >= 20 and float(core.std()) <= 6 and sum(v - core.mean() > 0.55 * c for v in probes) >= 2:
            cut.append([k, j])
    return {"grid": g, "side": side, "isolated": len(iso), "fit_rms": float(np.sqrt((res ** 2).mean())),
            "whole": whole, "cut": cut}


STRIP_GUESS = {1: (346, 382), 2: (476, 510), 3: (604, 640), 4: (733, 769), 5: (822, 856), 6: (952, 986)}
STRIP_BANDS = ((44, 70), (135, 175), (245, 285), (350, 398))


def strips_fig2(G: np.ndarray) -> dict[int, list[float]]:
    """Half-level edges of the wide vertical strip of each MZ column (G channel, median over each band free of
    waveguides; strip level = band minimum inside the guess window, background = median of the 4 px outside it)."""
    out = {}
    for k, (x0, x1) in STRIP_GUESS.items():
        lefts, rights = [], []
        for y0, y1 in STRIP_BANDS:
            v = np.median(G[y0:y1], axis=0)
            seg = v[x0:x1]
            lo = float(np.percentile(seg, 15))
            bg_l, bg_r = float(np.median(v[x0 - 4:x0])), float(np.median(v[x1:x1 + 4]))
            half_l, half_r = (lo + bg_l) / 2, (lo + bg_r) / 2
            il = next((i for i in range(len(seg) - 1) if seg[i] > half_l >= seg[i + 1]), None)
            ir = next((i for i in range(len(seg) - 1, 0, -1) if seg[i] > half_r >= seg[i - 1]), None)
            if il is None or ir is None or min(bg_l, bg_r) - lo < 12:
                continue  # no clear strip in this band
            fl = (seg[il] - half_l) / (seg[il] - seg[il + 1])
            fr = (seg[ir] - half_r) / (seg[ir] - seg[ir - 1])
            lefts.append(x0 + il + 0.5 + fl)
            rights.append(x0 + ir + 0.5 - fr)
        out[k] = [round(float(np.median(lefts)), 2), round(float(np.median(rights)), 2),
                  round(float(np.ptp(lefts)), 2), round(float(np.ptp(rights)), 2)]
    return out


def main() -> None:
    a2 = _rgb(FIG2)
    G = a2[..., 1]
    L2 = a2.mean(axis=2)
    rows = rows_fig2(G)
    print("rows (four guide minima, centre) px:", rows)
    print("strips (left, right, spread left, spread right) px:", strips_fig2(G))
    print("leads (centre x) px:", leads_fig2(G))
    buses = {k: [v["guides"][0], v["guides"][3]] for k, v in rows.items()}
    for k, v in uturns_fig2(L2, buses).items():
        print(k, "U-turn minima upper line:", v[0])
        print(k, "U-turn minima lower line:", v[1])
    f = fill_grid(G)
    x0, px, ye, yo, py = (round(v, 3) for v in f["grid"])
    print(f"fill grid: x0 {x0} pitch {px} | y0 even {ye} odd {yo} pitch {py} | {f['isolated']} isolated squares, "
          f"fit rms {f['fit_rms']:.2f} px, side {f['side']:.2f} px; {len(f['whole'])} whole + {len(f['cut'])} cut")
    doc = {
        "generated_by": "measure.py (do not edit)",
        "source": ("[measured: Fig. 2 p.3, one class of squares on a staggered grid; grid and side fitted to "
                   f"{f['isolated']} isolated squares (half-level edges, fit rms {f['fit_rms']:.2f} px); presence "
                   "per node, measure.py docstring]"),
        "side_px": round(f["side"], 2),
        "grid": {"x0": x0, "pitch_x": px, "y0_even": ye, "y0_odd": yo, "pitch_y": py},
        "squares": f["whole"],
        "edge_squares": f["cut"],
    }
    path = CHIP / "config" / "fill.yaml"
    with path.open("w") as fh:
        fh.write("# Dummy-fill grid and occupied nodes [k, j] on Fig. 2 (image px): centre x = x0 + k pitch_x, y = y0_even "
                 "(k even)\n# or y0_odd (k odd) + j pitch_y. squares: whole squares; edge_squares: cut by the photograph "
                 "edge, drawn\n# clipped to it. Generated by measure.py: do not edit.\n")
        yaml.safe_dump(doc, fh, sort_keys=False, default_flow_style=None, width=118)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
