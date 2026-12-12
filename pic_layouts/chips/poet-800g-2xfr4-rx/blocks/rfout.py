"""High-speed output block `rfout`: the TIA's eight output channels between the left gold pad column and the TIA die.

Members: rf_out1..rf_out8 (each a pair of straight lines on AU_PAD from two adjacent left pads to the TIA die's left
edge; the lines continue under the die to its bumps, hidden), gnd_corner_top, gnd_middle, gnd_corner_bottom (the dark metal
regions beside the TIA's left edge: the two corner regions on the gold bars and the middle region on pad 12, AU_PAD). The pads themselves are frame/pads_left; the lines
overlap them, so pad and line are one conductor island.
Net labels (NET_LABEL, held by this block cell, so the nets are `rfout/<name>`): rf<k>_s1 (upper line of channel k)
and rf<k>_s2 (lower line), each placed twice, on the pad and on the line end at the TIA edge, so a cut line splits
the net; gnd1..gnd7 on the single pads between the pairs (the middle region joins gnd4 on pad 12); gnd_top and
gnd_bottom on the gold bars, the outer grounds, which carry the corner regions.
Ports of each rf_out<k> cell (electrical, on AU_PAD, at the line ends): e1 / e2 the TIA ends of the upper / lower line
(facing east; the lines continue under the die to its bumps, hidden, so these ends are open by design,
config/checks.yaml ports.electrical_open_allow), e3 / e4 their pad ends (facing west, on the pad).
"""

from __future__ import annotations

from typing import Any

import gdsfactory as gf

from pic_layouts.harness import checks

from ..cells import dies
from ..cells.common import add_region, layer, params, region
from .plan import P, raw


def pad_y(pl: dict[str, Any], i: int) -> tuple[float, float, float]:
    """Centre and y extent (px) of left pad i (1-based, top-down)."""
    lp = pl["left_pads"]
    y = lp["y0"] + (i - 1) * lp["pitch"]
    h = lp["size_px"][1] / 2
    return y, y - h, y + h


def rf_lines_px(pl: dict[str, Any]) -> list[list[list[tuple[float, float]]]]:
    """Per channel, the two line centre lines in image px: pad end (on the pad), start of the measured straight part,
    TIA edge. The straight part is the measured line through (108, y_a) and (x_tia, y_b); a pad end the fit puts
    outside its pad is moved onto the pad (pad_inset_px inside its edge)."""
    rf = pl["rf_out"]
    x0, xm, xt = float(rf["x_pad_end"]), float(rf["x_measured"]), float(rf["x_tia"])
    ins = float(rf["pad_inset_px"])
    out = []
    for ch in rf["channels"]:
        pair = []
        for pad, (ya, yb) in zip(ch["pads"], ch["lines"], strict=True):
            k = (yb - ya) / (xt - 108.0)

            def y_at(x: float, ya: float = ya, k: float = k) -> float:
                return ya + k * (x - 108.0)

            _, lo, hi = pad_y(pl, int(pad))
            y0 = min(max(y_at(x0), lo + ins), hi - ins)
            pair.append([(x0, y0), (xm, y_at(xm)), (xt, y_at(xt))])
        out.append(pair)
    return out


def rfout_block() -> gf.Component:
    pl = raw()
    c = gf.Component(name="rfout")
    w = float(params("rf_line")["width_um"])
    for k, pair in enumerate(rf_lines_px(pl), start=1):
        lines = [[tuple(float(v) for v in P(x, y)) for x, y in line] for line in pair]
        g = dies.line_set(f"rf_out{k}_lines", lines, w, "AU_PAD")
        for s, line in enumerate(lines, start=1):
            for n, xy, ori in ((s, line[-1], 0), (2 + s, line[0], 180)):
                g.add_port(f"e{n}", center=xy, width=w, orientation=ori, layer=layer("AU_PAD"), port_type="electrical")
        c.add_ref(g, name=f"rf_out{k}")
        for s, line in enumerate(pair, start=1):
            (xa, ya), (xm, ym), (xb, yb) = line
            xe = xb - 0.5                                   # 0.5 px back from the end, on the line centre
            ye = ym + (yb - ym) * (xe - xm) / (xb - xm)
            checks.net_label(c, f"rf{k}_s{s}", tuple(float(v) for v in P(xa, ya)))
            checks.net_label(c, f"rf{k}_s{s}", tuple(float(v) for v in P(xe, ye)))
    for key, poly in pl["gnd_regions"].items():
        g = gf.Component(name=f"gnd_{key}")
        add_region(g, region([[tuple(float(v) for v in P(x, y)) for x, y in poly]]), "AU_PAD")
        c.add_ref(g, name=f"gnd_{key}")
    lp = pl["left_pads"]
    for j, i in enumerate(pl["rf_out"]["ground_pads"], start=1):
        y, _, _ = pad_y(pl, int(i))
        checks.net_label(c, f"gnd{j}", tuple(float(v) for v in P(lp["x"], y)))
    for name, bar in zip(("gnd_top", "gnd_bottom"), pl["gold_pads"]["bars"], strict=True):
        checks.net_label(c, name, tuple(float(v) for v in P((bar[0] + bar[2]) / 2, (bar[1] + bar[3]) / 2)))
    return c
