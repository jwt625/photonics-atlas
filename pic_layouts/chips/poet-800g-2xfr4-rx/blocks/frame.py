"""Frame block `frame`: die outline, pad rows and bumps, the white squares and the logo extent (all aggregates).

Members: outline (die outline on FLOORPLAN), pads_top, pads_bottom, pads_bottom_right (grey square pads with a round
bump), tia_bumps_top, tia_bumps_bottom, tia_bumps_side (bumps beside the TIA die), pads_left (gold pads along the left
edge; the high-speed output lines of block rfout land on them), gold_bars, gold_pads_top, gold_pads_bottom (gold pad
ring around the TIA die, AU_PAD), squares (white hollow squares), logo (extent of the vendor logo), align1, align2
(alignment crosses), text1 (legible text "2XFR4"). pads_left carries one electrical port e<n> at the centre of each
signal pad n (1-23 top-down), the pad end of a high-speed output line.
"""

from __future__ import annotations

import gdsfactory as gf

from ..cells import dies
from ..cells.common import layer, params
from .plan import L, P, die_box_um, raw


def frame_block() -> gf.Component:
    pl = raw()
    c = gf.Component(name="frame")
    t = float(params("outline")["width_um"])
    c.add_ref(dies.frame_box("die_outline", die_box_um(), t, "FLOORPLAN"), name="outline")
    pad, bump = L(pl["pad_px"]), L(pl["bump_px"])
    for key, nm in (("top", "pads_top"), ("bottom", "pads_bottom"), ("bottom_right", "pads_bottom_right")):
        row = pl["pad_rows"][key]
        pts = [tuple(P(x, row["y"])) for x in row["x"]]
        c.add_ref(dies.pad_set(nm, pts, pad, bump), name=nm)
    tb = L(pl["tia_bump_px"])
    for key in ("top", "bottom", "side"):
        pts = [tuple(P(x, y)) for x, y in pl["tia_bumps"][key]]
        c.add_ref(dies.pad_set(f"tia_bumps_{key}", pts, None, tb), name=f"tia_bumps_{key}")
    lp = pl["left_pads"]
    pts = [tuple(P(lp["x"], lp["y0"] + i * lp["pitch"])) for i in range(int(lp["n"]))]
    pads = dies.pad_set("pads_left", pts, None, None, rect=(L(lp["size_px"][0]), L(lp["size_px"][1])), rect_layer="AU_PAD")
    for n in sorted({int(q) for ch in pl["rf_out"]["channels"] for q in ch["pads"]}):  # signal pads: one port each
        x, y = pts[n - 1]
        pads.add_port(f"e{n}", center=(float(x), float(y)), width=float(L(lp["size_px"][1])), orientation=0,
                      layer=layer("AU_PAD"), port_type="electrical")
    c.add_ref(pads, name="pads_left")
    gp = pl["gold_pads"]

    def bx(x0: float, y0: float, x1: float, y1: float) -> tuple[float, float, float, float]:
        lo, hi = P(x0, y1), P(x1, y0)
        return (float(lo[0]), float(lo[1]), float(hi[0]), float(hi[1]))

    c.add_ref(dies.box_set("gold_bars", [bx(*b) for b in gp["bars"]], "AU_PAD"), name="gold_bars")
    h = gp["single_px"] / 2
    for key in ("top", "bottom"):
        row = gp[key]
        y0, y1 = row["y"]
        boxes = [bx(x - h, y0, x + h, y1) for x in row["single_x"]] + [bx(a, y0, b, y1) for a, b in row["double_x"]]
        c.add_ref(dies.box_set(f"gold_pads_{key}", sorted(boxes), "AU_PAD"), name=f"gold_pads_{key}")
    am = pl["align_marks"]
    cross = dies.align_cross(round(L(am["length_px"]), 3), round(L(am["arm_px"]), 3))
    for k, (x, y) in enumerate(am["centres"], start=1):
        c.add_ref(cross, name=f"align{k}").move(tuple(P(x, y)))
    for k, tx in enumerate(pl["text"], start=1):
        x0, y0, x1, y1 = tx["box"]
        c.add_ref(dies.text_mark(f"text_{tx['text'].lower()}", tx["text"], bx(x0, y0, x1, y1)), name=f"text{k}")
    pts = [tuple(P(x, y)) for x, y in pl["squares"]]
    c.add_ref(dies.squares("white_squares", pts, L(pl["square_outer_px"]), L(pl["square_inner_px"])), name="squares")
    x0, y0, x1, y1 = pl["logo_box"]
    lo, hi = P(x0, y1), P(x1, y0)
    c.add_ref(dies.frame_box("logo_box", (lo[0], lo[1], hi[0], hi[1]), t, "LOGO"), name="logo")
    return c
