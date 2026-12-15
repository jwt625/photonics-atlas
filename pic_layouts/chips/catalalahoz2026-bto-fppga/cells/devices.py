"""Device cells of the barium titanate programmable mesh (dimensions: config/cells.yaml).

mmi_2x2       2 x 2 multimode coupler, gdsfactory mmi2x2 recentred on its bar: o1 / o2 west lower / upper,
              o3 / o4 east upper / lower
ps            one phase shifter (upper arm; the lower arm uses it mirrored): the straight guide (o1 west, o2 east), the
              signal electrode beside it, its contact and lead landing pad; e1 = landing pad, e2 = the edge of the
              shared centre electrode across the guide (drawn by com)
com           centre electrode shared by the two phase shifters of a cell, its contact and its tail onto the ground
              strip; e1 = the electrode (middle), e2 = the contact under the strip
bto           barium titanate window of one cell, with the broad section of its two guides (GUIDE_WIDE)
puc           one unit cell ("programmable unit cell"): mmi_w, mmi_e, ps_n, ps_s, com, bto and the four S-bends
              sb_nw, sb_ne, sb_sw, sb_se; ports o_nw, o_sw, o_ne, o_se, e_n, e_s, e_com; net labels n, s
gc_test       grating coupler of the test structures, gdsfactory grating_coupler_elliptical
pad_m3        bond pad, one port per side; lead_m2 one lead along a centre line with rounded corners; strip_m3
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import checks

from .common import add_region, layer, params, region
from .wg import Pen, route, snap


def box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def g(v: float) -> float:
    return round(float(v), 3)


def _eport(c: gf.Component, name: str, x: float, y: float, w: float, ori: float, lay: str) -> None:
    c.add_port(
        name,
        center=(g(x), g(y)),
        width=round(w * 500) * 2 / 1000,
        orientation=ori,
        layer=layer(lay),
        port_type="electrical",
    )


def mmi_half() -> float:
    """Half length of the coupler with its access tapers."""
    m = params("mmi")
    return g(float(m["length"]) / 2 + float(m["taper_length"]))


def mmi_dy() -> float:
    """Offset of the access guides from the coupler's centre line."""
    m = params("mmi")
    return g((float(m["gap"]) + float(m["taper_width"])) / 2)


@gf.cell(check_ports=False)
def mmi_2x2() -> gf.Component:
    m = params("mmi")
    w = float(params("xsection")["width"])
    src = gf.components.mmi2x2(
        width=w,
        width_taper=float(m["taper_width"]),
        length_taper=float(m["taper_length"]),
        length_mmi=float(m["length"]),
        width_mmi=float(m["width"]),
        gap_mmi=float(m["gap"]),
    )
    c = gf.Component()
    r = kdb.Region(src.kdb_cell.begin_shapes_rec(src.kcl.layer(*layer("WG"))))
    dx = -float(m["length"]) / 2
    add_region(c, r.merged().moved(round(dx / c.kcl.dbu), 0), "WG")
    h, dy = mmi_half(), mmi_dy()
    for n, x, y, ori in (("o1", -h, -dy, 180), ("o2", -h, dy, 180), ("o3", h, dy, 0), ("o4", h, -dy, 0)):
        c.add_port(n, center=(x, y), width=w, orientation=ori, layer=layer("WG"))
    return c


@gf.cell(check_ports=False)
def ps() -> gf.Component:
    p, a, w = params("ps"), params("arm"), float(params("xsection")["width"])
    L, y0 = float(p["length"]) / 2, float(a["y"])
    gap, sw = float(p["gap"]), float(p["side_w"])
    cx, pw, ph, v = float(p["contact_x"]), float(p["pad_w"]), float(p["pad_h"]), float(p["via"])
    cy = g(y0 + gap / 2 + sw / 2)  # middle of the signal electrode
    c = gf.Component()
    add_region(c, region([box(-L, y0 - w / 2, L, y0 + w / 2)]), "WG")
    add_region(c, region([box(-L, y0 + gap / 2, L, y0 + gap / 2 + sw)]), "M1")
    add_region(c, region([box(cx - v / 2, cy - v / 2, cx + v / 2, cy + v / 2)]), "VIA1")
    add_region(c, region([box(cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2)]), "M2")
    c.add_port("o1", center=(-L, y0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(L, y0), width=w, orientation=0, layer=layer("WG"))
    _eport(c, "e1", cx, cy + ph / 2, float(params("lead")["width"]), 90, "M2")
    _eport(c, "e2", 0.0, y0 - gap / 2, 4.0, 270, "M1")
    return c


@gf.cell(check_ports=False)
def com() -> gf.Component:
    p, k = params("ps"), params("com")
    L, h = float(p["length"]) / 2, float(k["width"]) / 2
    vx, tx, tw, sx, v = (float(k[n]) for n in ("via_x", "tail_x", "tail_w", "strip_x", "via"))
    c = gf.Component()
    add_region(c, region([box(-L, -h, L, h)]), "M1")
    add_region(c, region([box(vx - v / 2, -v / 2, vx + v / 2, v / 2)]), "VIA1")
    add_region(c, region([box(vx - v / 2 - 1.5, -tw / 2, tx, tw / 2)]), "M2")
    add_region(c, region([box(sx - v / 2, -v / 2, sx + v / 2, v / 2)]), "VIA2")
    _eport(c, "e1", 0.0, 0.0, 4.0, 90, "M1")
    _eport(c, "e2", tx, 0.0, tw, 0, "M2")
    return c


@gf.cell(check_ports=False)
def bto() -> gf.Component:
    b = params("bto")
    c = gf.Component()
    L, h = float(b["half_length"]), float(b["half_width"])
    add_region(c, region([box(-L, -h, L, h)]), "BTO")
    q, y = float(b["wide_half"]), float(params("arm")["y"])
    hw = float(b["wide_width"]) / 2
    add_region(c, region([box(-q, s * y - hw, q, s * y + hw) for s in (-1, 1)]), "GUIDE_WIDE")
    return c


def arm_sbend() -> gf.Component:
    """Coupler to phase shifter, upper arm, west side: an S-bend to the arm level, then straight to the electrodes."""
    a, w = params("arm"), float(params("xsection")["width"])
    x0 = g(-float(params("mmi")["x"]) + mmi_half())
    xe, xp = -float(a["bend_end_x"]), -float(params("ps")["length"]) / 2
    rise = g(float(a["y"]) - mmi_dy())
    pen = Pen(0.0, 0.0, 0.0).sbend(g(xe - x0), rise).straight(g(xp - xe))
    return route("arm_sbend", snap(pen.array(), (g(xp - x0), rise)), 0.0, 0.0, pen.rmin, width=w)


@gf.cell(check_ports=False)
def puc() -> gf.Component:
    """One unit cell about its centre (see the module text); children are named, so the copy u07 gives u07_ps_n etc."""
    c = gf.Component()
    xm = float(params("mmi")["x"])
    refs = {}
    for n, sx in (("mmi_w", -1), ("mmi_e", 1)):
        refs[n] = c.add_ref(mmi_2x2(), name=n)
        refs[n].dmove((sx * xm, 0.0))
    refs["ps_n"] = c.add_ref(ps(), name="ps_n")
    refs["ps_s"] = c.add_ref(ps(), name="ps_s")
    refs["ps_s"].dmirror_y(0.0)
    c.add_ref(com(), name="com")
    c.add_ref(bto(), name="bto")
    x0, dy = g(-xm + mmi_half()), mmi_dy()
    for n, mx, my in (("sb_nw", False, False), ("sb_sw", False, True), ("sb_ne", True, False), ("sb_se", True, True)):
        r = c.add_ref(arm_sbend(), name=n)
        r.dmove((x0, dy))
        if my:
            r.dmirror_y(0.0)
        if mx:
            r.dmirror_x(0.0)
    for pn, ref, q in (
        ("o_nw", "mmi_w", "o2"),
        ("o_sw", "mmi_w", "o1"),
        ("o_ne", "mmi_e", "o3"),
        ("o_se", "mmi_e", "o4"),
        ("e_n", "ps_n", "e1"),
        ("e_s", "ps_s", "e1"),
    ):
        c.add_port(pn, port=refs[ref].ports[q])
    p = params("ps")
    cy = g(float(params("arm")["y"]) + float(p["gap"]) / 2 + float(p["side_w"]) / 2)
    checks.net_label(c, "n", (60.0, cy))
    checks.net_label(c, "s", (60.0, -cy))
    return c


@gf.cell(check_ports=False)
def gc_test() -> gf.Component:
    """Focusing grating coupler, o1 at the tip of its taper facing up, teeth below."""
    q, w = params("gc"), float(params("xsection")["width"])
    src = gf.components.grating_coupler_elliptical(
        taper_length=float(q["taper_length"]),
        taper_angle=float(q["taper_angle"]),
        wavelength=float(q["wavelength"]),
        fiber_angle=float(q["fiber_angle"]),
        n_periods=int(q["n_periods"]),
        layer_slab=None,
        cross_section="strip",
    )
    c = gf.Component()
    r = kdb.Region(src.kdb_cell.begin_shapes_rec(src.kcl.layer(1, 0))).merged()
    add_region(c, r.transformed(kdb.Trans(3, False, 0, 0)), "WG")  # taper axis +x -> -y
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=90, layer=layer("WG"))
    return c


PAD_PORT = {"w": "e1", "n": "e2", "e": "e3", "s": "e4"}  # pad side -> port


@gf.cell(check_ports=False)
def pad_m3(cut_above: float | None = None) -> gf.Component:
    """Bond pad about its centre, one port in the middle of each side (PAD_PORT); a lead may land anywhere on a side.
    cut_above: y above which the pad lies outside the picture (not drawn, no port there)."""
    p = params("pad")
    w, h, i, v = float(p["w"]) / 2, float(p["h"]) / 2, float(p["open_inset"]), float(p["via"]) / 2
    c = gf.Component()
    win = region([box(-w, -h, w, h if cut_above is None else cut_above)])
    win_o = region([box(-w, -h, w, h if cut_above is None else cut_above - 0.001)])
    add_region(c, win, "M3")
    add_region(c, win, "M2")
    add_region(c, region([box(-v, -v, v, v)]) & win, "VIA2")
    add_region(c, region([box(-w + i, -h + i, w - i, h - i)]) & win_o, "PADOPEN")
    lw = float(params("lead")["width"])
    ym = 0.0 if cut_above is None else (cut_above - h) / 2  # middle of the drawn height
    for side, x, y, ori in (("w", -w, ym, 180), ("n", 0.0, h, 90), ("e", w, ym, 0), ("s", 0.0, -h, 270)):
        if side != "n" or cut_above is None:
            _eport(c, PAD_PORT[side], x, y, lw, ori, "M2")
    return c


def rounded(pts: list[tuple[float, float]], r: float) -> np.ndarray:
    """Polyline with circular corners of centre-line radius r (metal only), less where a segment is too short."""
    P = [np.array(p, float) for p in pts]
    out = [P[0]]
    for a, b, c in zip(P[:-2], P[1:-1], P[2:], strict=True):
        la, lc = float(np.hypot(*(b - a))), float(np.hypot(*(c - b)))
        ua, uc = (b - a) / la, (c - b) / lc
        rr = min(r, 0.49 * la, 0.49 * lc)
        cen = b - ua * rr + uc * rr
        t0 = b - ua * rr - cen
        turn = math.copysign(math.pi / 2, ua[0] * uc[1] - ua[1] * uc[0])
        for k in range(13):
            t = turn * k / 12
            out.append(
                cen + np.array([t0[0] * math.cos(t) - t0[1] * math.sin(t), t0[0] * math.sin(t) + t0[1] * math.cos(t)])
            )
    out.append(P[-1])
    return np.array(out)


def lead_m2(name: str, pts: list[tuple[float, float]]) -> gf.Component:
    """One lead at absolute positions along pts (right-angle polyline); e1 at its first, e2 at its last point."""
    q = params("lead")
    w = float(q["width"])
    from .common import path_polygon

    P = rounded(pts, float(q["corner_r"]))
    c = gf.Component(name=name)
    add_region(c, region([path_polygon([tuple(p) for p in P], w)]), "M2")
    for n, a, b in (("e1", pts[0], pts[1]), ("e2", pts[-1], pts[-2])):
        ori = round(math.degrees(math.atan2(a[1] - b[1], a[0] - b[0]))) % 360
        _eport(c, n, a[0], a[1], w, ori, "M2")
    return c


def strip_m3(name: str, x0: float, y0: float, x1: float, y1: float) -> gf.Component:
    """One ground strip (or the cross bar) at absolute positions; e1 in its middle, e2 at its bottom, e3 at its top end."""
    c = gf.Component(name=name)
    add_region(c, region([box(x0, y0, x1, y1)]), "M3")
    w = x1 - x0
    _eport(c, "e2", (x0 + x1) / 2, y0, w, 270, "M3")
    _eport(c, "e3", (x0 + x1) / 2, y1, w, 90, "M3")
    return c
