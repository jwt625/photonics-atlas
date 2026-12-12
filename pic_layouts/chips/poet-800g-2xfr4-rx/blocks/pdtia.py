"""Photodiode-to-TIA block `pdtia`: the eight differential line pairs between the photodiode-array die and the TIA die.

Members: pd_pair1..pd_pair8 (each two wide strips on AU_PAD from the TIA die's right edge to the photodiode die's left
edge, plus the thin dark line between them; the strips continue under both flip-chip dies to their bumps, hidden),
pd_pads_left (16 pad marks beside the photodiode die's left edge, on BUMP, aggregate).
Pair k = strips 2k-1 (upper) and 2k (lower) = photodiode lane k = TIA input channel k (config/placement.yaml pd_tia).
Net labels (NET_LABEL, held by this block cell, so the nets are `pdtia/<name>`): pd<k>_s1 (upper strip of pair k) and
pd<k>_s2 (lower strip), each placed twice, at the photodiode end and at the TIA end, so a cut strip splits the net.
The thin line inside each pair is drawn but carries no label (its role, a shield or bias line, is not resolved).
Ports of each pd_pair<k> cell (electrical, on AU_PAD, at the strip ends, so each end is its own terminal): e1 / e2
the photodiode ends of the upper / lower strip (facing east), e3 / e4 their TIA ends (facing west). The strips
continue under both dies, hidden: these ends are open by design (config/checks.yaml ports.electrical_open_allow).
"""

from __future__ import annotations

from typing import Any

import gdsfactory as gf

from pic_layouts.harness import checks

from ..cells import dies
from ..cells.common import add_region, box, layer, params, region
from .plan import L, P, raw


def pair_boxes_px(pl: dict[str, Any]) -> list[dict[str, Any]]:
    """Per pair, in image px: x extent (TIA edge to photodiode-die edge), the two strips (y_top, y_bottom) and the
    centre line (y_top, y_bottom)."""
    x0, x1 = float(pl["tia_die"][2]), float(pl["pd_die"][0])
    st = pl["pd_tia"]["strips"]
    hw = 0.5 * float(params("pd_tia")["centre_line_um"]) / L(1.0)
    out = []
    for k, yc in enumerate(pl["pd_tia"]["centre_y"], start=1):
        a, b = st[2 * k - 2], st[2 * k - 1]
        if not (a[1] < yc - hw and yc + hw < b[0]):
            raise ValueError(f"pd_tia pair {k}: centre line {yc} not inside the gap {a[1]}-{b[0]}")
        out.append({"x": (x0, x1), "strips": [tuple(a), tuple(b)], "centre": (yc - hw, yc + hw)})
    return out


def _box_um(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    (ax, ay), (bx, by) = P(x0, y1), P(x1, y0)                      # px y down -> um y up
    return box(float(ax), float(ay), float(bx), float(by))


def pdtia_block() -> gf.Component:
    pl = raw()
    c = gf.Component(name="pdtia")
    for k, pr in enumerate(pair_boxes_px(pl), start=1):
        x0, x1 = pr["x"]
        g = gf.Component(name=f"pd_pair{k}_lines")
        bands = [*pr["strips"], pr["centre"]]
        add_region(g, region([_box_um(x0, y0, x1, y1) for y0, y1 in bands]), "AU_PAD")
        g.info["count"] = 3
        for s, (y0, y1) in enumerate(pr["strips"], start=1):
            w = float(L(y1 - y0))
            for n, x, ori in ((s, x1, 0), (2 + s, x0, 180)):
                g.add_port(f"e{n}", center=tuple(float(v) for v in P(x, (y0 + y1) / 2)), width=w, orientation=ori,
                           layer=layer("AU_PAD"), port_type="electrical")
        c.add_ref(g, name=f"pd_pair{k}")
        for s, (y0, y1) in enumerate(pr["strips"], start=1):
            ym = (y0 + y1) / 2
            checks.net_label(c, f"pd{k}_s{s}", tuple(float(v) for v in P(x1 - 0.5, ym)))   # photodiode end
            checks.net_label(c, f"pd{k}_s{s}", tuple(float(v) for v in P(x0 + 0.5, ym)))   # TIA end
    pp = pl["pd_tia"]["pd_pads"]
    xa, xb = (float(v) for v in pp["x"])
    pts = [tuple(float(v) for v in P((xa + xb) / 2, y)) for y in pp["y"]]
    c.add_ref(dies.pad_set("pd_pads_left_marks", pts, None, None, rect=(L(xb - xa), L(pp["h_px"])),
                           rect_layer="BUMP"), name="pd_pads_left")
    return c
