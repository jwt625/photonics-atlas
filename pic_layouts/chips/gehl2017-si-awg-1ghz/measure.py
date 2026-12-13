"""Reproducible picture measurements of Gehl et al., Opt. Express 25, 6320 (2017), Fig. 1 (p.3), embedded image
img_p03_1.png (1512 x 1156 px; panel (a) the die, panels (b)-(e) insets). Prints the values copied into
config/scale.yaml and config/placement.yaml (tag [measured: measure.py ...]).

Frames. The die content is turned about 0.47 deg clockwise on screen (tilt(): rib rows and column edges of the raw
picture). config/scale.yaml rotation_deg undoes it (degrees CCW on screen about the image centre, PIL sign; the
harness Frame applies it). Every value below except tilt(), the bars and the raw points is measured on the ALIGNED
copy: the picture rotated by rotation_deg about its centre (PIL Image.rotate, bicubic, same size), i.e. the frame in
which the layout is axis-aligned (chipcfg.Frame `_rot` of a raw point). Image px, x right, y down, pixel i spans
[i, i + 1] (index-based results get + 0.5 where a pixel centre is meant).

    uv run python -m pic_layouts.chips.gehl2017-si-awg-1ghz.measure
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import yaml
from PIL import Image

CHIP = Path(__file__).resolve().parent
REPO = CHIP.parents[2]
FIG = REPO / "references" / "gehl2017" / "figures" / "img_p03_1.png"


def rotation_deg() -> float:
    return float(yaml.safe_load((CHIP / "config" / "scale.yaml").read_text(encoding="utf-8"))["rotation_deg"])


def load(aligned: bool = True) -> np.ndarray:
    im = Image.open(FIG).convert("RGB")
    if aligned:
        im = im.rotate(rotation_deg(), resample=Image.Resampling.BICUBIC, center=(im.width / 2, im.height / 2))
    return np.asarray(im).astype(float)


def scale_bar(a: np.ndarray) -> tuple[int, int, int]:
    """Grey 2 mm bar of panel (a) (raw picture): rows with a 127-grey run; returns (x0, x1 exclusive, rows)."""
    m = np.all(np.abs(a[700:800, 0:300] - 127) < 3, axis=2)
    rows = np.where(m.sum(1) > 60)[0]
    xs = np.where(m[rows[0]])[0]
    return int(xs.min()), int(xs.max()) + 1, len(rows)


def inset_bars(a: np.ndarray) -> dict[str, int]:
    """Grey bars (127) inside the black boxes of the insets (raw picture): run length per box region."""
    out = {}
    boxes = {"b": (1060, 1500, 0, 120), "c": (1060, 1500, 300, 760), "e": (1060, 1512, 760, 1156),
             "d": (0, 1060, 860, 1156)}
    for k, (x0, x1, y0, y1) in boxes.items():
        m = np.all(np.abs(a[y0:y1, x0:x1] - 127) < 3, axis=2)
        r = m.sum(1)
        if r.max() < 10:
            continue
        row = int(np.argmax(r))
        xs = np.where(m[row])[0]
        out[k] = int(xs.max() - xs.min() + 1)
    return out


def _edge(prof: np.ndarray, x0: int, rising: bool) -> float:
    """Half-intensity crossing of the strongest rising (or falling) step of a 1-D profile starting at x0."""
    sm = np.convolve(np.pad(prof, 3, mode="edge"), np.ones(3) / 3, mode="same")[3:-3]
    g = np.gradient(sm)
    g[:4], g[-4:] = 0, 0
    i = int(np.argmax(g if rising else -g))
    lo = np.median(sm[max(0, i - 8):max(1, i - 2)])
    hi = np.median(sm[i + 3:i + 9])
    if not rising:
        lo, hi = hi, lo
    h = (lo + hi) / 2
    j = i
    if rising:
        while j > 0 and sm[j] > h:
            j -= 1
        return x0 + j + (h - sm[j]) / (sm[j + 1] - sm[j]) + 0.5
    while j < len(sm) - 1 and sm[j] > h:
        j += 1
    return x0 + j - 1 + (sm[j - 1] - h) / (sm[j - 1] - sm[j]) + 0.5


def tilt(L_raw: np.ndarray) -> dict[str, float]:
    """Tilt of the raw picture (deg, clockwise on screen positive): column edges per row (rows 1-33) and the rib-row
    slope across the column (x 504-612, rows 1-33)."""
    out = {}
    ys, xl, xr = [], [], []
    for k in range(1, 34):
        y = 202.81 + 9.2436 * k + 4.6
        ya, yb = int(round(y - 2)), int(round(y + 2)) + 1
        ys.append(y)
        xl.append(_edge(L_raw[ya:yb, 488:514].mean(0) * -1, 488, True))
        xr.append(_edge(L_raw[ya:yb, 602:628].mean(0) * -1, 602, False))
    out["column_left"] = -float(np.degrees(np.arctan(np.polyfit(ys, xl, 1)[0])))
    out["column_right"] = -float(np.degrees(np.arctan(np.polyfit(ys, xr, 1)[0])))
    sl = []
    for k in range(1, 34):
        y0 = int(203.331 + 9.22888 * k)
        yc, xc = [], []
        for x0 in range(504, 612, 6):
            prof = L_raw[y0 - 4:y0 + 6, x0:x0 + 6].mean(1)
            w = prof - prof.min()
            yc.append(y0 - 4 + (w * np.arange(len(w))).sum() / w.sum() + 0.5)
            xc.append(x0 + 3)
        sl.append(np.polyfit(xc, yc, 1)[0])
    out["rib_rows"] = float(np.degrees(np.arctan(np.median(sl))))
    return out


def column_rows(L: np.ndarray, y_first: float = 204.6) -> tuple[float, float, float]:
    """Bright stripes of the 35 rib rows in the central column (x 530-590, clear of the phase-shifter steps at the
    row ends): centroid of the stripe above its local minimum within +-3 px, linear fit."""
    prof = L[190:540, 530:590].mean(1)
    ys = []
    y = y_first
    for _ in range(35):
        c = int(round(y))
        seg = prof[c - 3 - 190:c + 4 - 190]
        w = seg - seg.min()
        ys.append(c - 3 + float((w * np.arange(len(seg))).sum() / w.sum()) + 0.5)
        y += 9.2289
    k = np.arange(35)
    c = np.polyfit(k, ys, 1)
    return float(c[1]), float(c[0]), float(np.std(np.array(ys) - np.polyval(c, k)))


def stairs(L: np.ndarray, y0: float, p: float) -> tuple[np.ndarray, np.ndarray]:
    """Outer edge of the pink switchback triangles per row (left: dark -> pink rising; right: pink -> dark falling),
    searched within +-12 px of a linear guess. Arm k's switchbacks fill the band ABOVE its rib row (the rib is the
    bottom pass, the stack is 192 um, about 8.6 px, tall): rows y_rib - 7 .. y_rib - 1 px."""
    xl, xr = [], []
    for k in range(35):
        y = y0 + k * p
        ya, yb = int(round(y - 7.0)), int(round(y - 1.0))
        gl, gr = 297.0 + 5.9 * k, 820.5 - 6.07 * k
        a0, b0 = int(gl - 12), int(gr - 12)
        xl.append(_edge(L[ya:yb, a0:a0 + 24].mean(0), a0, True))
        xr.append(_edge(L[ya:yb, b0:b0 + 24].mean(0), b0, False))
    return np.array(xl), np.array(xr)


def robust_fit(k: np.ndarray, x: np.ndarray, deg: int, cut: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    c1 = np.polyfit(k, x, 1)
    ok = np.abs(x - np.polyval(c1, k)) < cut
    return np.polyfit(k[ok], x[ok], deg), ok


def column_edges(L: np.ndarray, y0: float, p: float) -> dict[str, tuple[np.ndarray, float, np.ndarray]]:
    """Left and right edge of the dark column per row (in the gap band below rib row k, k = 1-32; x 486-512 /
    598-624), linear fit in k (inner end of every switchback: the per-row inner edge)."""
    k = np.arange(1, 33)
    xl, xr = [], []
    for kk in k:
        y = y0 + p * kk + p / 2
        ya, yb = int(round(y - 2)), int(round(y + 2)) + 1
        xl.append(_edge(L[ya:yb, 486:512].mean(0) * -1, 486, True))
        xr.append(_edge(L[ya:yb, 598:624].mean(0) * -1, 598, False))
    out = {}
    for nm, x in (("left", np.array(xl)), ("right", np.array(xr))):
        c, ok = robust_fit(k, x, 1, 1.0)
        out[nm] = (c, float(np.std((x - np.polyval(c, k))[ok])), k[~ok])
    return out


def ps_steps(G: np.ndarray, y0: float, p: float) -> dict[int, float]:
    """Phase-shifter step per column row: top rows (0-17) brighten to the right of the step (up-step), bottom rows
    (18-34) to the left (down-step). Mean-step window 5 px, searched within +-7 px of the staircase guess
    599 - 5.63 j (j = k for the top rows, k - 18 for the bottom rows); returns the step x (px, continuous)."""
    out = {}
    for k in range(35):
        yi = int(round(y0 + k * p - 0.5))
        prof = G[yi - 1:yi + 2, :].max(0)
        g = 599.0 - 5.63 * (k if k <= 17 else k - 18)
        W = 5
        best, bx = -np.inf, None
        for i in range(int(g) - 7, int(g) + 8):
            d = prof[i:i + W].mean() - prof[i - W:i].mean()
            d = d if k <= 17 else -d
            if d > best:
                best, bx = d, i
        out[k] = float(bx)
    return out


def pad_centres(L: np.ndarray, y0: int, y1: int, x0: int, x1: int) -> list[float]:
    """Pad centres along a pad row: the row-mean profile minus its running minimum, split at the dark gaps."""
    prof = L[y0:y1, x0:x1].mean(0)
    base = np.array([prof[max(0, i - 7):i + 8].min() for i in range(len(prof))])
    v = prof - base
    on = v > 0.35 * np.percentile(v, 95)
    cs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]:
                j += 1
            if j - i >= 4:
                w = v[i:j]
                cs.append(x0 + i + float((w * np.arange(j - i)).sum() / w.sum()) + 0.5)
            i = j
        else:
            i += 1
    return cs


def pad_row_edges(L: np.ndarray, xs: list[float], ya: int, yb: int) -> tuple[float, float]:
    """Median top and bottom half-intensity edges of the pads of one row (2 px wide columns at the pad centres)."""
    top, bot = [], []
    for x in xs:
        prof = L[ya:yb, int(x) - 1:int(x) + 2].mean(1)
        top.append(_edge(prof, ya, True))
        bot.append(_edge(prof, ya, False))
    return float(np.median(top)), float(np.median(bot))


def _cross(col: np.ndarray, y0: int, i_peak: int, d: int, lo: float) -> float:
    pk = col[i_peak]
    h = (pk + lo) / 2
    i = i_peak
    while 0 < i < len(col) - 1 and col[i + d] > h:
        i += d
    j = i + d
    return y0 + i + 0.5 + d * (col[i] - h) / (col[i] - col[j])


def wedge_edges(L: np.ndarray) -> dict[str, tuple[np.ndarray, float, np.ndarray, float]]:
    """Outer (pad-side) and inner (dark-triangle side) edges of the three clean metal wedges: half-intensity
    crossings of 3-px column profiles, line fits y = c0 + c1 x. The bottom-right wedge is crossed by the callout
    lines of insets (c) and (d) and is not fitted."""
    spec = {"top_left": (183, 212, range(470, 547, 2), range(511, 545, 2)),
            "top_right": (183, 212, range(571, 640, 2), range(571, 603, 2)),
            "bottom_left": (510, 540, range(463, 538, 2), range(511, 537, 2))}
    out = {}
    for nm, (ya, yb, xs_o, xs_i) in spec.items():
        top = nm.startswith("top")
        U, D = [], []
        for x in xs_o:
            col = L[ya:yb, x - 1:x + 2].mean(1)
            ip = int(np.argmax(col))
            U.append(_cross(col, ya, ip, -1 if top else 1, float(np.median(col[:4] if top else col[-4:]))))
        for x in xs_i:
            col = L[ya:yb, x - 1:x + 2].mean(1)
            ip = int(np.argmax(col))
            d = 1 if top else -1
            seg = col[ip + 2:ip + 8] if d > 0 else col[max(0, ip - 8):ip - 1]
            D.append(_cross(col, ya, ip, d, float(np.min(seg))))
        cu = np.polyfit(list(xs_o), U, 1)
        cd = np.polyfit(list(xs_i), D, 1)
        out[nm] = (cu[::-1], float(np.std(np.array(U) - np.polyval(cu, list(xs_o)))),
                   cd[::-1], float(np.std(np.array(D) - np.polyval(cd, list(xs_i)))))
    return out


def lane_band(L: np.ndarray, x0: int, x1: int, ya: int, yb: int) -> tuple[float, float]:
    """Centre and FWHM of the faint vertical band of a lane bundle: column mean over y ya-yb minus a linear
    background through the 5 px at each end of the window."""
    prof = L[ya:yb, x0:x1].mean(0)
    xs = np.arange(x0, x1) + 0.5
    bg = np.polyval(np.polyfit(np.r_[xs[:5], xs[-5:]], np.r_[prof[:5], prof[-5:]], 1), xs)
    v = prof - bg
    i = int(np.argmax(v))
    h = v[i] / 2
    a = i
    while a > 0 and v[a] > h:
        a -= 1
    b = i
    while b < len(v) - 1 and v[b] > h:
        b += 1
    w = np.clip(v[a:b + 1], 0, None)
    return float((w * xs[a:b + 1]).sum() / w.sum()), float(b - a)


def main() -> None:
    raw = load(aligned=False)
    rot = rotation_deg()
    t = tilt(raw.sum(2))
    print(f"tilt of the raw picture (deg, clockwise): column left {t['column_left']:.3f}, right {t['column_right']:.3f}, "
          f"rib rows {t['rib_rows']:.3f}; rotation_deg {rot}")
    x0, x1, nrows = scale_bar(raw)
    print(f"scale bar (2 mm): x {x0}-{x1} ({x1 - x0} px, {nrows} rows) -> {2000 / (x1 - x0):.3f} um/px "
          f"[{2000 / (x1 - x0 + 1):.3f}, {2000 / (x1 - x0 - 1):.3f}]")
    print("inset bars (px):", inset_bars(raw))
    a = load()
    L = a.sum(2)
    G = a[..., 1]
    print(f"ALIGNED frame (rotation_deg {rot}):")
    y0, p, rms = column_rows(L)
    print(f"column rows: y = {y0:.3f} + {p:.5f} k (rms {rms:.3f} px)")
    k = np.arange(35)
    xl, xr = stairs(L, y0, p)
    for nm, x in (("left", xl), ("right", xr)):
        c, ok = robust_fit(k, x, 2)
        res = x - np.polyval(c, k)
        print(f"stairs {nm}: quadratic {c.round(6).tolist()} rows used {int(ok.sum())} rms {res[ok].std():.2f} px; "
              f"excluded {k[~ok].tolist()}")
        print("   raw", " ".join(f"{v:.2f}" for v in x))
    for nm, (c, r, bad) in column_edges(L, y0, p).items():
        print(f"column edge {nm}: x = {c[1]:.3f} + {c[0]:.5f} k (rows 1-32, rms {r:.2f} px, excluded {bad.tolist()})")
    st = ps_steps(G, y0, p)
    print("phase-shifter steps:", {kk: round(v, 1) for kk, v in st.items()})
    for grp, rows in (("top", range(2, 18)), ("bottom", range(19, 34))):  # row 0 under the wedge, 1 weak, 18 / 34 at the wedge
        kk = np.array(list(rows))
        xx = np.array([st[i] for i in kk])
        c = np.polyfit(kk - (0 if grp == "top" else 18), xx, 1)
        print(f"   {grp} rows {kk[0]}-{kk[-1]}: x = {c[1]:.2f} + {c[0]:.4f} j (rms {np.std(xx - np.polyval(c, kk - (0 if grp == 'top' else 18))):.2f})")
    for nm, (ya, yb, xa, xb, ea, eb) in {"top": (177, 186, 400, 690, 168, 196),
                                          "bottom": (535, 546, 430, 712, 526, 556)}.items():
        cs = pad_centres(L, ya, yb, xa, xb)
        d = np.diff(cs)
        e0, e1 = pad_row_edges(L, cs, ea, eb)
        print(f"pads {nm}: n {len(cs)} pitch {np.polyfit(np.arange(len(cs)), cs, 1)[0]:.3f} px; y {e0:.2f}-{e1:.2f}; "
              "centres " + " ".join(f"{c:.1f}" for c in cs) + f" (gaps {d.min():.1f}-{d.max():.1f})")
    for nm, (cu, su, cd, sd) in wedge_edges(L).items():
        print(f"wedge {nm}: outer edge y = {cu[0]:.3f} + {cu[1]:.5f} x (rms {su:.2f}); inner edge y = {cd[0]:.3f} + "
              f"{cd[1]:.5f} x (rms {sd:.2f})")
    for nm, (xa, xb, ys) in {"input": (279, 297, ((232, 380), (380, 450), (450, 510))),
                             "output": (817, 834, ((232, 380), (380, 450), (450, 510)))}.items():
        for ya, yb in ys:
            c, w = lane_band(L, xa, xb, ya, yb)
            print(f"lane band {nm} y {ya}-{yb}: centre x {c:.2f}, FWHM {w:.1f} px")


if __name__ == "__main__":
    main()
