"""Arm plan shared by build.py and gen_netlist.py: which disc, lane, track and star-coupler port each arm uses.

Arm index k = 0 (shortest) .. 126 (longest) [measured order: disc size grows left to right within a row and from the
bottom row 11 to the top row 1]. Netlist ids / GDS instance names (unique per arm):
  spiral_kNNN   delay spiral of arm k (block rowRR)          wg_in_kNNN / wg_out_kNNN   its two routes (block rowRR)
Lanes (side bundles, one lane per arm, lane 0 = outer edge): lane = 126 - k on both sides, so the longest arm runs
outermost and the bundles never cross. Tracks (bus line r, bottom = 0): inputs of row r on tracks 0..n_r - 1
(disc j on track j), outputs of row r - 1 above them (disc j on track n_r + j).
Star couplers: input slab array ports left to right carry k = 126 .. 0 (port o2 + (126 - k), o1 is the input);
output slab array ports left to right carry k = 0 .. 126 (port o1 + k, outputs o128 .. o178).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

HERE = Path(__file__).resolve().parent
N_ARMS = 127
N_OUT = 51


def load_discs() -> dict[str, Any]:
    return yaml.safe_load((HERE / "config" / "discs.yaml").read_text(encoding="utf-8"))


def arms() -> list[dict[str, Any]]:
    d = load_discs()
    counts = d["counts"]
    out: list[dict[str, Any]] = []
    for r in range(11, 0, -1):
        row = sorted((x for x in d["discs"] if x["row"] == r), key=lambda x: x["j"])
        for x in row:
            k = len(out)
            n_r = counts[r - 1]
            n_below = counts[r] if r < 11 else 0          # inputs of row r + 1 share line r + 1
            out.append({
                "k": k, "row": r, "j": x["j"], "x_px": x["x"], "y_px": x["y"], "r_px": x["r_fit"],
                "lane": N_ARMS - 1 - k,
                "in_line": r, "in_track": x["j"], "in_tracks": n_r + (counts[r - 2] if r > 1 else 0),
                "out_line": r + 1, "out_track": n_below + x["j"],
                "out_tracks": n_below + n_r,
                "sc_in_port": f"o{2 + (N_ARMS - 1 - k)}", "sc_out_port": f"o{1 + k}",
                "spiral": f"spiral_k{k:03d}", "wg_in": f"wg_in_k{k:03d}", "wg_out": f"wg_out_k{k:03d}",
                "block": f"row{r:02d}",
            })
    assert len(out) == N_ARMS
    return out
