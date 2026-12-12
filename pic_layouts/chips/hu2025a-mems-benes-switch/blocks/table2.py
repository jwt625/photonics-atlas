"""Comparison of the drawn layout with Supplementary Table 2 of Hu et al. (config/table2.yaml), run by build.py.

Per all-OFF path i -> i the plan gives: N1 / N2 (switch cells passed on the upper (stationary) / lower (movable)
track), Nc (crossings), and the routing lengths L1 (600 nm fan sections), L2 (1.2 um shuffle straights) and L3 (3 um
shuffle straights, tapers counted inside). Lattice segments, entry / exit bends and the fans outside their 600 nm
sections are not counted by the table (they are its S-bends or are calibrated out with the grating couplers).
N1, N2 and Nc must match exactly; lengths within the tolerances of table2.yaml (paths in L3_unlocated_path_range are
reported, not checked).
"""

from __future__ import annotations

import numpy as np

from pic_layouts.harness import chipcfg

from ..cells.common import params
from .plan import SHUFFLE_B, SHUFFLE_KIND, STAGES, N, Plan, shuffle_map


def _straight(w, where: str) -> float:
    """Length of the horizontal straight at the start ("in"), end ("out") or the whole piece ("thru")."""
    d = np.diff(np.asarray(w.pts, float), axis=0)
    L = np.hypot(*d.T)
    if where == "in":
        return float(L[0])
    if where == "out":
        return float(L[-1])
    return float(L.sum())


def drawn(p: Plan) -> list[dict[str, float]]:
    xs = params("xsection")
    wide_min = float(xs["wide_min_straight"])
    by_line: dict[tuple[int, int], list] = {}
    for w in p.wires:
        if w.id.startswith("w") and w.id[1:3].isdigit():
            by_line.setdefault((int(w.id[1:3]), int(w.id[4:6]) - 1), []).append(w)
    fans = {w.id: w for w in p.wires if w.id[:3] in ("fi_", "fo_")}
    nc = p.crossings_per_path()
    out = []
    for i in range(N):
        g, n1, n2, l2, l3 = i, 0, 0, 0.0, 0.0
        for st in range(STAGES):
            n1 += g % 2 == 0
            n2 += g % 2 == 1
            if st == STAGES - 1:
                break
            sh = st + 1
            for w in by_line[(sh, g)]:
                kind = (
                    "thru"
                    if w.cell.startswith("wg_thru")
                    else "in"
                    if w.cell.startswith("wg_in")
                    else "out"
                    if w.cell.startswith("wg_out")
                    else None
                )
                if kind is None:
                    continue
                L = _straight(w, kind)
                if L > wide_min:
                    l3 += L
                else:
                    l2 += L
            g = shuffle_map(SHUFFLE_B[st], SHUFFLE_KIND[st], g)
        if g != i:
            raise AssertionError(f"path {i + 1} ends on track {g + 1}")
        l1 = 0.0
        for f in (fans[f"fi_{i + 1:02d}"], fans[f"fo_{i + 1:02d}"]):
            k = [q for q in f.profile if q[1] < float(xs["wg_width"]) - 1e-9]
            if k:
                l1 += k[-1][0] - k[0][0]
        out.append({"N1": n1, "N2": n2, "Nc": nc[i], "L1": l1, "L2": l2, "L3": l3})
    return out


def compare(p: Plan) -> list[str]:
    """Summary lines; raises AssertionError on a count mismatch or a length residual above tolerance."""
    t = chipcfg.active().load("table2.yaml")
    cols = t["columns"]
    rows = [dict(zip(cols, r, strict=True)) for r in t["rows"]]
    tol = t["tolerance_um"]
    lo, hi = (int(v) for v in tol["L3_unlocated_path_range"])
    d = drawn(p)
    bad: list[str] = []
    res: dict[str, list[float]] = {"L1": [], "L2": [], "L3": [], "L3_unlocated": []}
    for r, q in zip(rows, d, strict=True):
        k = int(r["path"])
        for c in ("N1", "N2", "Nc"):
            if int(r[c]) != int(q[c]):
                bad.append(f"path {k}: {c} drawn {q[c]}, table {r[c]}")
        if int(r["Nb"]) != int(r["Nc"]):
            bad.append(f"path {k}: table Nb {r['Nb']} != Nc {r['Nc']} (one S-bend per crossing assumed)")
        for c in ("L1", "L2", "L3"):
            e = q[c] - float(r[c])
            if c == "L3" and lo <= k <= hi:
                res["L3_unlocated"].append(e)
                continue
            res[c].append(e)
            if abs(e) > float(tol[c]):
                bad.append(f"path {k}: {c} drawn {q[c]:.1f}, table {r[c]} (residual {e:+.1f} um)")
    if bad:
        raise AssertionError("Supplementary Table 2 mismatch:\n  " + "\n  ".join(bad[:20]))

    def st(v: list[float]) -> str:
        a = np.asarray(v, float)
        return f"mean {a.mean():+.1f}, rms {np.sqrt((a * a).mean()):.1f}, range {a.min():+.1f}..{a.max():+.1f} um"

    return [
        f"Table 2: N1, N2, Nc equal for all {len(rows)} paths (crossings sum {sum(q['Nc'] for q in d)})",
        f"Table 2 L1 (600 nm, paths with sections): {st([e for e, r in zip(res['L1'], rows, strict=True) if float(r['L1']) > 0])}",
        f"Table 2 L2 (1.2 um straights): {st(res['L2'])}",
        f"Table 2 L3 (3 um straights), {len(res['L3'])} paths: {st(res['L3'])}",
        f"Table 2 L3, paths {lo}-{hi} (about 1182 um per path not located): {st(res['L3_unlocated'])}",
    ]
