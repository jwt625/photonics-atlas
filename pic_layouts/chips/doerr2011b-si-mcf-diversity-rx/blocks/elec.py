"""Electrical blocks.

  rx    the receiver row: photodiodes pd1..pd14 on their lanes; the lower GSG pads (signal pad_s<j> under photodiode j,
        ground pad_g0..pad_g14 between them); signal tapers sig<j> (pad -> south contact), ground leads gl<i> (pad -> bar),
        bias lines pdb<j> (north contact -> tab of the bias plate); cap = the bias-tee capacitor (M2 ground bar over the
        M1 bias plate, with the plate's end frames, vias and tabs). Labels rx/sig<j>, rx/gnd.
  heat  upper row: heater pads htpad_te<k> / htpad_tm<k>, heater leads lead_te<k> / lead_tm<k> (pad -> heater end on the
        1 x 2 side), corner pads bias_te / bias_tm (labelled PD Bias on the photograph), the diagonal return bars bar_te /
        bar_tm over the other heater ends, and the vertical bias lines vbias_te / vbias_tm down to the plate's via squares.
        Labels heat/ht_te<k>, heat/ht_tm<k>, heat/pd_bias (the return bars, the bias lines and the plate are one net).
Every line cell has an electrical port at each end; the bars have e0 at the corner pad and e1..e7 at the heater ends.
Block ports: pd<j>_o1 / pd<j>_o2 of block rx (the lane ends).
"""

from __future__ import annotations

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import checks, chipcfg

from ..cells import devices as dv
from ..cells.common import add_region, box, circle, params, path_polygon, region
from . import geo


def heater_end(pol: str, k: int, e: str) -> np.ndarray:
    """Absolute heater end of row k: e1 on the 2 x 2 side (return bar), e2 on the 1 x 2 side (lead)."""
    e1, e2 = dv.heater_ends(pol)
    return geo.snap(geo.row(pol, k) + (e1 if e == "e1" else e2))


def _bar(pt) -> tuple[float, float]:
    return float(pt[0]), float(pt[1])


def rx_block() -> gf.Component:
    c = gf.Component(name="rx")
    pp, pdp, cp = params("pad"), params("photodiode"), geo.raw()["capacitor"]
    pw, ph = (float(v) for v in pp["gsg_size_um"])
    top, yc = geo.pad_top(), geo.pad_y()
    le, reach = float(pdp["line_end_um"]), float(pdp["contact_reach_um"])
    for j in geo.JS:
        r = c.add_ref(dv.photodiode(), name=f"pd{j}")
        r.move(tuple(geo.pd(j)))
        for pn in ("o1", "o2"):
            c.add_port(f"pd{j}_{pn}", port=r.ports[pn])
    for i in range(29):
        nm = f"pad_s{(i + 1) // 2}" if i % 2 else f"pad_g{i // 2}"
        c.add_ref(dv.pad("gsg"), name=nm).move((geo.pad_x(i), yc))
    bx0, by0, bx1, by1 = geo.box_px(cp["bar"])
    tab_top = geo.Y(cp["tab_bottom"])
    tip, sl, gw = float(pp["signal_tip_um"]) / 2, float(pp["bias_line_um"]) / 2, float(pp["ground_lead_um"]) / 2
    inside = 5.0  # [assumed] lines start this far inside the pad / bar they leave
    for j in geo.JS:
        x, y = geo.pd(j)
        t = y - le  # tip of the signal taper
        poly = [(x - pw / 2, top), (x - tip, t), (x + tip, t), (x + pw / 2, top)]
        c.add_ref(dv.boxes(f"sig{j}", {"M2": [poly, box(x - pw / 2, top - inside, x + pw / 2, top)]},
                           [("e1", (x, top - inside), 270, pw, "M2"), ("e2", (x, t), 90, 2 * tip, "M2")]), name=f"sig{j}")
        b = y + le  # bottom of the bias line
        c.add_ref(dv.boxes(f"pdb{j}", {"M2": [box(x - sl, b, x + sl, tab_top)]},
                           [("e1", (x, b), 270, 2 * sl, "M2"), ("e2", (x, tab_top), 90, 2 * sl, "M2")]), name=f"pdb{j}")
        assert b < y + reach, "bias line must end over the north contact"
    for g in range(15):
        x = geo.pad_x(2 * g)
        c.add_ref(dv.boxes(f"gl{g}", {"M2": [box(x - gw, top - inside, x + gw, by0 + inside)]},
                           [("e1", (x, top - inside), 270, 2 * gw, "M2"), ("e2", (x, by0 + inside), 90, 2 * gw, "M2")]), name=f"gl{g}")
    # capacitor: M2 ground bar over the M1 bias plate; plate frames and via squares at both ends; a tab with a via under
    # the top of every bias line
    capp = params("capacitor")
    fl, fr = geo.box_px(cp["frame_l"]), geo.box_px(cp["frame_r"])
    vl, vr = geo.box_px(cp["via_l"]), geo.box_px(cp["via_r"])
    ov, vi = float(capp["tab_overlap_um"]), float(capp["via_inset_um"])
    # plate = the bar outline [assumed] plus the measured end frames; outside the bar the lower metal stops at the frame
    # bottoms (293.5 / 294.5 px); the left frame meets the bar end (80.5 px), on the right a strip at the frame height joins
    # the bar end (957.4 px) to the frame (961.0 px)
    m1 = [box(bx0, by0, bx1, by1), box(*fl), box(*fr), box(bx1, fr[1], fr[0], fr[3])]
    vias = [box(*vl), box(*vr)]
    for j in geo.JS:
        x = geo.pd(j)[0]
        m1.append(box(x - sl - 4.0, tab_top - ov, x + sl + 4.0, by0))
        vias.append(box(x - sl + vi, tab_top - ov + vi, x + sl - vi, tab_top - vi))
    xm = (bx0 + bx1) / 2
    vcl = ((vl[0] + vl[2]) / 2, (vl[1] + vl[3]) / 2)
    cap = dv.boxes("cap", {"M2": [box(bx0, by0, bx1, by1)], "M1": m1, "VIA1": vias},
                   [("e1", (xm, by0), 270, 40.0, "M2"), ("e2", vcl, 90, vl[2] - vl[0], "M1")])
    c.add_ref(cap, name="cap")
    for j in geo.JS:
        checks.net_label(c, f"sig{j}", (geo.pad_x(2 * j - 1), yc), layer_name="M2")
    checks.net_label(c, "gnd", (xm, (by0 + by1) / 2), layer_name="M2")
    return c


def heat_block() -> gf.Component:
    c = gf.Component(name="heat")
    lp = params("lead")
    lw, bw = float(lp["width_um"]), float(lp["bar_um"])  # the vertical bias lines take their measured edges (placement.yaml)
    for pol in geo.POLS:
        for k in geo.KS:
            c.add_ref(dv.pad("dc"), name=f"htpad_{pol}{k}").move(tuple(geo.heater_pad(pol, k)))
            S, E = geo.lead_start(pol, k), heater_end(pol, k, "e2")
            d = (E - S) / np.hypot(*(E - S))
            c.add_ref(dv.boxes(f"lead_{pol}{k}", {"M2": [path_polygon([S, E], lw), circle(*E, lw / 2)]},
                               [("e1", _bar(S), 90, lw, "M2"), ("e2", _bar(E), float(np.degrees(np.arctan2(d[1], d[0]))), lw, "M2")]),
                      name=f"lead_{pol}{k}")
            checks.net_label(c, f"ht_{pol}{k}", tuple(geo.heater_pad(pol, k)), layer_name="M2")
        c.add_ref(dv.pad("dc"), name=f"bias_{pol}").move(tuple(geo.bias_pad(pol)))
        S, E = geo.bar_ends(pol)
        ports = [("e0", _bar(S), 90, bw, "M2")] + [(f"e{k}", _bar(heater_end(pol, k, "e1")), 270, bw / 3, "M2") for k in geo.KS]
        c.add_ref(dv.boxes(f"bar_{pol}", {"M2": [path_polygon([S, E], bw), circle(*E, bw / 2)]}, ports), name=f"bar_{pol}")
        side = "l" if pol == "te" else "r"
        x0, x1 = (geo.X(v) for v in geo.raw()["bias_lines"][side])
        yt, yb = geo.bias_pad(pol)[1], geo.Y(geo.raw()["bias_lines"][f"bottom_{side}"])
        xm = (x0 + x1) / 2
        c.add_ref(dv.boxes(f"vbias_{pol}", {"M2": [box(x0, yb, x1, yt)]},
                           [("e1", (xm, yt), 90, x1 - x0, "M2"), ("e2", (xm, yb), 270, x1 - x0, "M2")]), name=f"vbias_{pol}")
    checks.net_label(c, "pd_bias", tuple(geo.bias_pad("te")), layer_name="M2")
    return c


def die(top: gf.Component) -> None:
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    add_region(top, region([box(x0, y0, x1, y1)]), "DIE")
