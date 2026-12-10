"""Measurements on Fig. 8 of Murakowski et al. 2024 (embedded image img_p05_2.png, 1700 x 2006 px), image px, every
value [measured]. Run from the repository root:
    uv run python pic_layouts/chips/murakowski2024-si-awg/measure.py [discs | bands | strip | logos | enhance ...]
  discs    the 127 delay-spiral discs -> config/discs.yaml (default step)
  bands    thickness of the horizontal waveguide bands at both ends of every bus line -> config/bands.yaml
  strip    bottom strip: photodiode-site row, output bus edges, die bottom -> config/strip.yaml
  logos    colour-segmented extents of the four logos (printed; values copied into config/logos.yaml)
  enhance  [x0 y0 x1 y1 scale out [strong]]: enhanced crop for inspection (recipe below); no arguments: the whole
           picture at 1x -> .scratch/enhanced_full.png (used for the compare figures)
Enhancement recipe: per-channel linear stretch between the 2nd and 99th percentile of the die area (white figure
margin excluded), gamma 0.7, unsharp mask (sigma 1.5 px, amount 0.6), Lanczos upscale; `strong` adds CLAHE
(clip 0.015, tile 96 px) before the gamma. The stretch uses whole-die percentiles so crops share one colour scale.

Disc method:
  rows      11 bands between the 12 bus lines (y of the bright line edge, 20th-percentile brightness across x 200-1500)
  rows 1-10 initial centres INIT_X (below), then a local Hough pass and a rim fit: 90 rays, outermost bright->dark half-intensity crossing of the rim,
            Kasa circle fit with 2-sigma rejection (r_sd = rim residual)
  row 11    discs too dim and blurred for the rim fit: centres read at 3x, radius = half the mean spacing to the
            neighbours minus 1 px (gap between touching discs in rows 9-10: 1-3 px)
  r_fit     per-row robust straight line of radius against position in the row (2-sigma rejection), used by the build
  rejected  a rim fit more than 3 px off its row line keeps the initial centre (rim_fit: rejected)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image
from scipy.ndimage import map_coordinates
from skimage import exposure, feature, filters, transform

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
PIC = REPO / "references/murakowski2024/figures/img_p05_2.png"
LINES = [144, 293, 443, 588, 729, 865, 997, 1124, 1247, 1364, 1473, 1573]   # bus-line y (bright edge), image px
COUNTS = [8, 9, 9, 10, 10, 11, 11, 12, 13, 15, 19]                          # discs per row, counted at 2-3x
ROW11_X = [175, 230, 292, 357, 422, 490, 558, 630, 702, 775, 843, 927, 1007, 1083, 1163, 1247, 1327, 1410, 1497]
# Row 11 is too blurred for the rim fit: the discs are bounded by the two bands, read in the dark gaps between discs
# (teal half-crossings on the enhanced picture), and sit on the lower band (bottoms tangent, as pictured at 3x).
ROW11_BAND_WIN = {"upper": (1465, 1545), "lower": (1540, 1592)}


# Initial disc centres x (image px), rows 1-10: a per-row Hough circle search (Canny edges, radius window from the band
# height) checked on an overlay at 2x, mis-fits replaced by the midpoint of their neighbours (row 1 discs 1 and 5,
# row 3 disc 8, row 7 discs 5 and 10); row 10 read at 3x. The rim fit below refines centre and radius.
INIT_X = {
    1: [326, 476, 625, 773, 921, 1069, 1217, 1366],
    2: [264, 411, 557, 702, 847, 990, 1134, 1279, 1425],
    3: [282, 425, 565, 706, 846, 986, 1125, 1266, 1408],
    4: [230, 368, 505, 640, 777, 912, 1048, 1183, 1320, 1458],
    5: [253, 386, 517, 648, 779, 909, 1040, 1171, 1303, 1436],
    6: [214, 341, 466, 591, 716, 842, 967, 1093, 1219, 1346, 1474],
    7: [245, 365, 484, 603, 722, 841, 960, 1080, 1201, 1323, 1445],
    8: [222, 334, 446, 558, 669, 782, 894, 1006, 1120, 1234, 1349, 1465],
    9: [215, 318, 421, 523, 626, 729, 833, 937, 1042, 1148, 1254, 1362, 1470],
    10: [188, 277, 366, 456, 547, 638, 730, 822, 915, 1009, 1104, 1200, 1297, 1395, 1493],
}


def rim_fit(g: np.ndarray, x0: float, yc: float, rp: float, band: float) -> tuple[float, float, float, float]:
    w = int(rp * 1.6)
    X0, Y0 = max(0, int(x0 - w)), max(0, int(yc - w))
    sub = g[Y0:int(yc + w), X0:int(x0 + w)]
    ed = feature.canny(sub, sigma=1.2, low_threshold=5, high_threshold=12)
    radii = np.arange(max(8, int(0.75 * rp)), int(1.12 * rp) + 1)
    acc, cx, cy, rr = transform.hough_circle_peaks(transform.hough_circle(ed, radii), radii, total_num_peaks=5)
    c1 = next(((float(a + X0), float(b + Y0), float(r)) for a, b, r in zip(cx, cy, rr, strict=False)
               if abs(a + X0 - x0) < 0.45 * rp and abs(b + Y0 - yc) < 0.25 * band), (x0, yc, 0.95 * rp))
    cx1, cy1, r1 = c1
    rs = np.linspace(0.55 * r1, 1.3 * r1, 80)
    pts = []
    for t in np.linspace(0, 2 * np.pi, 90, endpoint=False):
        v = map_coordinates(g, [cy1 + rs * np.sin(t), cx1 + rs * np.cos(t)], order=1)
        inner = np.percentile(v[(rs > 0.6 * r1) & (rs < 0.95 * r1)], 80)
        outer = v[rs > 1.08 * r1].min()
        if inner - outer < 6:
            continue
        half = (inner + outer) / 2
        idx = np.where((v[:-1] >= half) & (v[1:] < half) & (rs[:-1] > 0.8 * r1) & (rs[:-1] < 1.2 * r1))[0]
        if len(idx) == 0:
            continue
        k = idx[np.argmin(np.abs(rs[idx] - r1))]
        rr_ = rs[k] + (v[k] - half) / (v[k] - v[k + 1]) * (rs[k + 1] - rs[k])
        pts.append((cx1 + rr_ * np.cos(t), cy1 + rr_ * np.sin(t)))
    P = np.array(pts)
    fit = (cx1, cy1, r1, 0.0)
    for _ in range(3):
        if len(P) < 12:
            break
        A = np.column_stack([2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))])
        (a1, a2, a3), *_ = np.linalg.lstsq(A, (P ** 2).sum(1), rcond=None)
        R = float(np.sqrt(a3 + a1 ** 2 + a2 ** 2))
        res = np.hypot(P[:, 0] - a1, P[:, 1] - a2) - R
        fit = (float(a1), float(a2), R, float(res.std()))
        P = P[np.abs(res) < max(2 * res.std(), 1.0)]
    return fit


def robust_line(j: np.ndarray, r: np.ndarray) -> np.ndarray:
    keep = np.ones(len(j), bool)
    for _ in range(4):
        c = np.polyfit(j[keep], r[keep], 1)
        res = r - np.polyval(c, j)
        sd = res[keep].std()
        keep = np.abs(res) < max(2 * sd, 0.5)
    return np.polyval(c, j)


def _robust_polyfit(x: np.ndarray, y: np.ndarray, deg: int) -> tuple[np.ndarray, np.ndarray]:
    keep = np.ones(len(x), bool)
    for _ in range(5):
        c = np.polyfit(x[keep], y[keep], deg)
        res = y - np.polyval(c, x)
        keep = np.abs(res) < max(2 * res[keep].std(), 1.5)
    return np.polyfit(x[keep], y[keep], deg), keep


def row11_items() -> list[tuple[float, float, float, None]]:
    """Row 11 discs: (x, lower-band top y, r, None). r = min(half the gap between the bands, half the spacing - 1 px)."""
    from scipy.ndimage import uniform_filter1d
    e = enhanced()
    teal = (e[..., 1] + e[..., 2]) / 2 - e[..., 0]
    xs = np.array(ROW11_X, float)
    gx, top, bot = [], [], []
    for a, b in zip(xs[:-1], xs[1:], strict=False):
        c = int(round((a + b) / 2))
        col = uniform_filter1d(teal[:, c - 2:c + 3].mean(1), 3)
        ua, ub = ROW11_BAND_WIN["upper"]
        la, lb = ROW11_BAND_WIN["lower"]
        u, lo = col[ua:ub], col[la:lb]
        floor = float(np.median(col[1525:1550]))
        ku = int(np.argmax(u))
        hu = (u[ku] + floor) / 2
        iu = next((i for i in range(len(u) - 2, ku - 1, -1) if u[i] >= hu > u[i + 1]), None)   # lowest crossing
        kl = int(np.argmax(lo))
        hl = (lo[kl] + floor) / 2
        il = next((i for i in range(1, kl + 1) if lo[i] >= hl > lo[i - 1]), None)            # highest crossing
        if iu is None or il is None or u[ku] - floor < 0.06 or lo[kl] - floor < 0.06:
            continue                                    # weak band contrast (left end): skipped, the line fit covers it
        gx.append(c)
        top.append(ua + iu + (u[iu] - hu) / (u[iu] - u[iu + 1]))
        bot.append(la + il - (lo[il] - hl) / (lo[il] - lo[il - 1]))
    cu, ku = _robust_polyfit(np.array(gx, float), np.array(top), 2)
    cl, kl = _robust_polyfit(np.array(gx, float), np.array(bot), 1)
    print("row 11 band edges at", len(gx), "gaps; upper-band bottom", np.round(top, 1).tolist(), "kept", int(ku.sum()))
    print("  lower-band top", np.round(bot, 1).tolist(), "kept", int(kl.sum()))
    sp = np.diff(xs)
    out = []
    for j, x in enumerate(xs):
        half_sp = min(sp[max(j - 1, 0)], sp[min(j, len(sp) - 1)]) / 2 - 1.0
        yb = float(np.polyval(cl, x))
        r = min((yb - float(np.polyval(cu, x))) / 2, half_sp)
        out.append((float(x), yb, float(r), None))
    return out


def discs_step() -> int:
    src = Image.open(PIC).convert("L")
    g = filters.gaussian(np.asarray(src).astype(float), 1.0, preserve_range=True)
    discs = []
    for r in range(1, 12):
        ya, yb = LINES[r - 1], LINES[r]
        if r == 11:
            xs = ROW11_X
            items = row11_items()
        else:
            xs = INIT_X[r]
            assert len(xs) == COUNTS[r - 1], (r, len(xs))
            items = []
            for x0 in xs:
                nb = [abs(x0 - x) for x in xs if x != x0]
                rp = min(0.5 * min(nb), 0.5 * (yb - ya))
                cx, cy, rad, sd = rim_fit(g, x0, (ya + yb) / 2, rp, yb - ya)
                items.append((cx, cy, rad, sd))
        rr = np.array([it[2] for it in items])
        rf = robust_line(np.arange(len(items), dtype=float), rr)
        for j, (it, f) in enumerate(zip(items, rf, strict=False)):
            ok = it[3] is None or abs(it[2] - f) < 3.0     # rim fit rejected by the row line: keep the initial centre
            x, y = (it[0], it[1]) if ok else (float(xs[j]), float(np.median([q[1] for q in items])))
            if r == 11:                                     # it[1] holds the lower-band top: bottom tangent with r_fit
                y = it[1] - float(f)
            discs.append({"row": r, "j": j, "x": round(x, 1), "y": round(y, 1), "r": round(it[2], 1),
                          "r_fit": round(float(f), 2), "r_sd": None if it[3] is None else round(it[3], 2),
                          "rim_fit": "used" if ok else "rejected"})
    assert len(discs) == 127, len(discs)
    out = {
        "source": "[measured] measure.py on img_p05_2.png (Fig. 8, p.5), image px",
        "lines_y_px": LINES,
        "counts": COUNTS,
        "discs": discs,
    }
    (HERE / "config" / "discs.yaml").write_text(
        "# Delay-spiral discs on Fig. 8 (image px). Written by measure.py; do not edit by hand.\n"
        "# x, y: centre; r: rim radius (rows 1-10: rim fit, r_sd = rim residual px; row 11: half the gap between the\n"
        "# bands above and below, at most half the spacing minus 1 px, bottoms on the lower band); r_fit: per-row\n"
        "# robust line of r against position j (used by the build).\n"
        + yaml.safe_dump(out, sort_keys=False, width=120, default_flow_style=None), encoding="utf-8")
    for r in range(1, 12):
        d = [x for x in discs if x["row"] == r]
        print(r, len(d), "r", d[0]["r_fit"], "->", d[-1]["r_fit"], "y", round(np.mean([x["y"] for x in d]), 1))
    return 0


def _rgb() -> np.ndarray:
    return np.asarray(Image.open(PIC).convert("RGB")).astype(float)


def enhanced(strong: bool = False) -> np.ndarray:
    """Whole picture after the enhancement recipe (float RGB 0..1)."""
    a = _rgb() / 255
    die = a[15:1992, 13:1689]
    m = die.max(-1) < 0.85
    for c in range(3):
        lo, hi = np.percentile(die[..., c][m], [2, 99])
        a[..., c] = np.clip((a[..., c] - lo) / (hi - lo), 0, 1)
    if strong:
        a = exposure.equalize_adapthist(a, clip_limit=0.015, kernel_size=96)
    a = a ** 0.7
    return np.clip(a + 0.6 * (a - filters.gaussian(a, sigma=1.5, channel_axis=-1)), 0, 1)


def enhance_step(args: list[str]) -> int:
    strong = "strong" in args
    args = [x for x in args if x != "strong"]
    e = enhanced(strong)
    if not args:
        out = HERE / ".scratch" / "enhanced_full.png"
        out.parent.mkdir(exist_ok=True)
        Image.fromarray((e * 255).astype(np.uint8)).save(out)
        print("wrote", out.relative_to(REPO))
        return 0
    x0, y0, x1, y1, sc = map(int, args[:5])
    im = Image.fromarray((e[y0:y1, x0:x1] * 255).astype(np.uint8))
    im.resize(((x1 - x0) * sc, (y1 - y0) * sc), Image.LANCZOS).save(args[5])
    return 0


def _half_edges(col: np.ndarray) -> tuple[float, float]:
    """Half-maximum edges (sub-px) of the brightest run in a profile; each side against its own minimum."""
    m = int(np.argmax(col))
    pk = col[m]
    ha = (col[:m].min() if m else pk) * 0.5 + pk * 0.5
    hb = col[m:].min() * 0.5 + pk * 0.5
    lo, hi = m, m
    while lo > 0 and col[lo - 1] > ha:
        lo -= 1
    while hi < len(col) - 1 and col[hi + 1] > hb:
        hi += 1
    flo = lo - (col[lo] - ha) / (col[lo] - col[lo - 1] + 1e-9) if lo > 0 else float(lo)
    fhi = hi + (col[hi] - hb) / (col[hi] - col[hi + 1] + 1e-9) if hi < len(col) - 1 else float(hi)
    return float(flo), float(fhi)


def bands_step() -> int:
    """Band thickness (half-maximum, px) of every bus line at its left end (only the inputs of the row below are in
    the band: between the left side bundle and the first disc) and its right end (only the outputs of the row above:
    between the last disc and the right side bundle). Pitch = (W - W0) / N with W0 = 2.0 px, the intercept of the
    side-bundle width fit (band width 9.5-104 px for 8-108 waveguides, 0.945 px per waveguide)."""
    from scipy.ndimage import gaussian_filter
    g = gaussian_filter(_rgb().mean(-1), [0.5, 2])
    d = yaml.safe_load((HERE / "config" / "discs.yaml").read_text(encoding="utf-8"))
    rows: dict[int, list] = {}
    for q in d["discs"]:
        rows.setdefault(q["row"], []).append(q)
    cum = np.cumsum([0] + COUNTS)
    w0 = 2.0
    out = []
    for li, y0 in enumerate(LINES, start=1):
        x_left0 = 17.5 + 0.945 * cum[min(li, 11)] + 8
        x_right1 = 1672 - 0.945 * cum[max(li - 1, 0)] - 8
        ends = {}
        for side, n in (("left", COUNTS[li - 1] if li <= 11 else 0), ("right", COUNTS[li - 2] if li >= 2 else 0)):
            ws = []
            for x in range(int(x_left0), int(x_right1), 3):
                near = [q for rr in (li - 1, li) for q in rows.get(rr, []) if abs(x - q["x"]) < 0.85 * q["r"]]
                if near:
                    continue
                n_in = sum(1 for q in rows.get(li, []) if q["x"] > x)
                n_out = sum(1 for q in rows.get(li - 1, []) if q["x"] < x)
                if (side == "left" and (n_out or n_in != n)) or (side == "right" and (n_in or n_out != n)):
                    continue
                t, b = _half_edges(g[y0 - 24:y0 + 18, x])
                ws.append((x, y0 - 24 + t, y0 - 24 + b))
            if n and len(ws) >= 5:
                w = float(np.median([b - t for _, t, b in ws]))
                ends[side] = {"n": n, "samples": len(ws), "x_px": [ws[0][0], ws[-1][0]], "W_px": round(w, 1),
                              "top_px": round(float(np.median([t for _, t, _ in ws])), 1),
                              "bottom_px": round(float(np.median([b for _, _, b in ws])), 1),
                              "pitch_px": round((w - w0) / n, 2)}
            elif n:
                ends[side] = {"n": n, "samples": len(ws), "note": "not resolved (fewer than 5 clear samples)"}
        out.append({"line": li, "y_px": y0, **ends})
        print(li, {k: (v.get("W_px"), v.get("pitch_px"), v.get("samples")) for k, v in ends.items()})
    (HERE / "config" / "bands.yaml").write_text(
        "# Horizontal waveguide bands (bus lines), image px. Written by measure.py bands; do not edit by hand.\n"
        "# left: inputs of row `line` only (n = disc count of that row); right: outputs of row `line - 1` only.\n"
        "# W_px: median half-maximum thickness; pitch_px = (W_px - 2.0) / n (2.0 px: side-bundle fit intercept).\n"
        + yaml.safe_dump({"source": "[measured] measure.py bands on img_p05_2.png (Fig. 8, p.5)", "w0_px": w0,
                          "lines": out}, sort_keys=False, width=120, default_flow_style=None), encoding="utf-8")
    return 0


def strip_step() -> int:
    """Bottom strip below the logos: the row of bright sites, the output bus above it and the die bottom."""
    from scipy.ndimage import gaussian_filter, gaussian_filter1d, uniform_filter1d
    from scipy.signal import find_peaks
    rgb = _rgb()
    gray = rgb.mean(-1)
    # site row: high-pass profile along the brightest row band, peaks at least 18 px apart
    p = gaussian_filter(gray, 0.5)[1870:1880].mean(0)
    hp = gaussian_filter1d(p - uniform_filter1d(p, 41), 1.5)
    pk, _ = find_peaks(hp[100:1600], distance=18, prominence=3)
    xs = (pk + 100).astype(float)
    k = np.arange(len(xs))
    pitch, x0 = np.polyfit(k, xs, 1)
    resid = xs - (x0 + pitch * k)
    # mean site profile (x and y half-maximum sizes)
    sites = [int(round(x0 + pitch * i)) for i in range(len(xs))]
    g5 = gaussian_filter(gray, 0.5)
    px_ = np.mean([g5[1866:1876, x - 12:x + 13].mean(0) for x in sites], 0)
    py_ = np.mean([g5[1850:1915, x - 2:x + 3].mean(1) for x in sites], 0)
    lx, hx = _half_edges(px_)
    ly, hy = _half_edges(py_)
    # output bus: top and bottom half-max edges between sites (y 1785-1866); thickness against waveguides present
    gb = gaussian_filter(gray, [0.7, 3])
    bus = []
    for i in range(len(xs) - 1):
        x = int(round(x0 + (i + 0.5) * pitch))
        t, b = _half_edges(gb[1785:1866, x])
        bus.append((i + 1, x, 1785 + t, 1785 + b))
    good = [q for q in bus if 8 <= q[0] <= 35]                 # clean range (left end faint, right end blends)
    slope, icpt = np.polyfit([q[0] for q in good], [q[3] - q[2] for q in good], 1)
    top = float(np.median([q[2] for q in bus if q[0] >= 8]))
    # die bottom: light band below the site row (column mean over x 200-1500)
    col = gaussian_filter(gray, 1)[1900:2000, 200:1500].mean(1)
    lb = int(np.argmax(col[:70])) + 1900
    out = {
        "source": "[measured] measure.py strip on img_p05_2.png (Fig. 8, p.5)",
        "sites": {"count": int(len(xs)), "x0_px": round(float(x0), 2), "pitch_px": round(float(pitch), 3),
                  "max_residual_px": round(float(np.abs(resid).max()), 1), "y_px": round(1850 + (ly + hy) / 2, 1),
                  "size_px": [round(hx - lx, 1), round(hy - ly, 1)],
                  "note": "bright site with a faint vertical streak below it to about y 1905"},
        "bus": {"top_px": round(top, 1), "thickness_px": {"slope_per_waveguide": round(float(slope), 3),
                                                          "intercept": round(float(icpt), 2),
                                                          "fit_range_waveguides": [8, 35]},
                "x_extent_px": [int(bus[0][1]), int(bus[-1][1])]},
        "die_bottom": {"light_band_peak_px": lb, "picture_end_px": 1992,
                       "note": "light band about y 1935-1960 read as the die edge; dark again 1965-1990"},
    }
    (HERE / "config" / "strip.yaml").write_text(
        "# Bottom strip of Fig. 8 (image px). Written by measure.py strip; do not edit by hand.\n"
        + yaml.safe_dump(out, sort_keys=False, width=120, default_flow_style=None), encoding="utf-8")
    print(yaml.safe_dump(out, sort_keys=False, default_flow_style=None))
    return 0


def logos_step() -> int:
    """Extents of the logo colour regions (cyan: G, B > 120 and R < 110; green: G > R + 50 and G > B + 40)."""
    from scipy import ndimage as ndi
    a = _rgb()
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    win = (slice(1590, 1800), slice(150, 1600))
    for name, m in (("cyan", (G > 120) & (B > 120) & (R < 110)), ("green", (G > 110) & (G > R + 50) & (G > B + 40))):
        mm = np.zeros_like(m)
        mm[win] = m[win]
        lab, _ = ndi.label(ndi.binary_closing(mm, iterations=2))
        for i, _sl in enumerate(ndi.find_objects(lab), 1):
            ys, xs = np.nonzero(lab == i)
            if len(xs) >= 150:
                print(name, "x", xs.min(), xs.max(), "y", ys.min(), ys.max(), "area", len(xs),
                      "centroid", round(xs.mean(), 1), round(ys.mean(), 1))
    return 0


def main(argv: list[str]) -> int:
    step = argv[0] if argv else "discs"
    if step == "discs":
        return discs_step()
    if step == "bands":
        return bands_step()
    if step == "strip":
        return strip_step()
    if step == "logos":
        return logos_step()
    if step == "enhance":
        return enhance_step(argv[1:])
    raise SystemExit(f"unknown step {step!r}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
