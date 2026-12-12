"""2 x 2 MEMS switch cell based on a split waveguide crossing (SWX), as used 352 times in the Benes array.

Local frame: origin on the shuttle axis at the Fig. 4b reading frame (the SWX centre sits at y swx_y = -1.25 um,
the measured facet), x along the tracks (light travels +x), y up; dimensions in config/cells.yaml
section `switch_cell` (every value tagged there). Parts, from the paper's description and drawings (Fig. 1c-e p.22,
Fig. S6a p.34, Fig. S7a p.34, Fig. 4b p.25):

  WG (220 nm silicon, strip and ridge cores)
    SWX            an MMI crossing (multimode width 2.68 um, length 19.54 um, 6 um tapers to 0.4 um) at 45 deg, cut
                   along the horizontal reflecting facet into a stationary upper half and a movable lower half; both
                   facets carry triangular subwavelength teeth (period 0.29 um, depth 0.3 um); the halves are drawn
                   apart by the 0.9 um OFF-state gap (complementary tooth profiles, uniform gap). The 15 nm mechanical
                   stoppers (p.8-10) are withheld: no figure fixes their plan view (params.md).
    upper arms     0.4 um strips from the stationary half at 45 deg, a 45 deg arc (R1) to horizontal, the mode
                   converter, and a 1.2 um ridge guide to the upper ports o2 (west) / o3 (east).
    spring guides  the movable half's arms: 0.4 um strips, 45 deg arc R1 = 5 um, then two 180 deg arcs R2 = 3 um with
                   the straight L = 15 um between them (Fig. S6a), the mode converter, and a 1.2 um ridge guide down
                   to the lower ports o1 (west) / o4 (east): straight, 90 deg Euler bend, vertical run
                   at x 57.4 um, 90 deg Euler bend back, straight to the port at x 77.5 um (Fig. 4b).
                   Arms, springs and ridge guides are route sub-cells wg_swx_* (the SWX halves and converter tapers
                   are the cell's own WG), so the tangent-break check covers them.
  WG also carries the MEMS: the shuttle, aligners, springs, anchors and combs are the same 220 nm silicon as the
  waveguides, defined by the same through etch (p.16 Methods; Fig. 4b), so they are drawn on one layer with them
    shuttle        6 um wide, perforated (square cells with an X truss), from the movable half down through the combs
    aligners       a pair of flexible beams (Lb 7 um, wb 0.1 um, truss wt 1 um) bridging the two halves
    folded springs two (y -39.1 and -79.9 um); per side a parallel-guided pair of beams Lb1 30 um from the shuttle
                   to a 1 um truss and an outer pair Lb2 22 um back to two anchors (wb 0.2 um, gap 1.5 um), the
                   anchors joined to the unreleased silicon
    combs          40 comb units: movable fingers on a 3 um handle on the shuttle, stationary fingers hanging from the
                   signal island's strip (finger length 3.2 um, width 0.5 um, gap 0.3 um, overlap 0.2 um), the
                   stationary finger inboard; a row of 1 um square release holes along the handle (Fig. 4b)
    signal island  the stationary comb's silicon (box minus the comb cavity and the shuttle slot) down to the pad;
                   the comb cavity reaches one through-etch trench below the lower anchors (island_cavity_bottom), so
                   the grounded MEMS never touches the island (asserted here; localchecks.py checks the GDS)
  SI_UNETCHED      the unetched silicon of the cell opening: the opening minus both etches minus WG (Fig. 4b, light)
  SI_FIELD         the cell's silicon as a conductor: the opening minus the through etch and the movable comb
                   fingers, the pieces that reach the opening edge (grounded, joined to the field silicon there) and
                   the signal island, the only silicon not grounded (p.8)
  FULL_ETCH        the 220 nm through etch: a 2 um trench around the shuttle, aligners, springs, combs, split crossing
                   and strip guides (not on the anchors' outer sides), the shuttle perforations, the handle's release
                   holes, the comb cavity with the shuttle slot, and the isolation ring (1.8 um) around the island
                   (Fig. 4b); never over the WG silicon (kept 1 nm clear of it)
  SHALLOW_ETCH     the slab taper of each rib-to-strip transition over the mode converter (the rib guides' own
                   trenches are drawn by their route cells)
  M3               signal gold on the island strip, down both arms to the signal pad (e1 on its bottom edge,
                   NET_LABEL "sig").
  PADOPEN          the probe contact: the whole signal pad (no passivation is stated, so nothing covers it). The ground terminal e2 is a port on
                   the ground field beside the cell with no geometry of its own, east of the cell or west with
                   landing="w" (last stage).

Ports: o1 W lower, o2 W upper, o3 E upper, o4 E lower (1.2 um ridge); OFF state = bar: o2 <-> o3 (stationary half),
o1 <-> o4 (movable half). e1: signal pad, e2: ground terminal on the field (electrical). cell_opening(): the gold-free area of the
cell in its frame (strip guides and MEMS grown by the margin, the ring box, every through-etch shape), used by the
ground field (blocks/ground.py).
"""

from __future__ import annotations

import math

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness.checks import net_label

from . import euler
from .common import add_region, band_margins, layer, params, path_polygon, region
from .wg import Pen, route, snap


def _rot(P: np.ndarray, deg: float) -> np.ndarray:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.asarray(P, float) @ np.array([[c, s], [-s, c]])


def _box(x0: float, y0: float, x1: float, y1: float) -> list[tuple[float, float]]:
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _taper(x0: float, x1: float, y: float, w0: float, w1: float) -> list[tuple[float, float]]:
    """Linear taper from x0 (width w0) to x1 (width w1), overlapping its neighbours by OV at both ends."""
    sg = 1.0 if x1 > x0 else -1.0
    return [
        (x0 - sg * OV, y - w0 / 2),
        (x1 + sg * OV, y - w1 / 2),
        (x1 + sg * OV, y + w1 / 2),
        (x0 - sg * OV, y + w0 / 2),
    ]


OV = 0.01  # [assumed] overlap of abutting pieces inside the cell so they merge into one polygon on the 1 nm grid


def _ext(P: np.ndarray, start: float, end: float) -> list[tuple[float, float]]:
    """Polyline P with its first segment extended backwards by `start` and its last forwards by `end` (um)."""
    P = np.asarray(P, float).copy()
    u0 = (P[1] - P[0]) / np.hypot(*(P[1] - P[0]))
    u1 = (P[-1] - P[-2]) / np.hypot(*(P[-1] - P[-2]))
    P[0] = P[0] - u0 * start
    P[-1] = P[-1] + u1 * end
    return [tuple(q) for q in P]


def _largest(r: kdb.Region) -> kdb.Region:
    """The largest polygon of r: the cut through the tooth profile leaves sub-tooth slivers where the crossing
    outline meets the facet; they are dropped."""
    polys = sorted(r.merged().each(), key=lambda q: q.area(), reverse=True)
    return kdb.Region(polys[0]) if polys else kdb.Region()


def _swx(p: dict) -> tuple[kdb.Region, kdb.Region, np.ndarray]:
    """(upper half, lower half, arm end of the upper-left arm before the gap shift and swx_y); the full crossing
    centred at (0, swx_y)."""
    w2, l2, w1, l1 = (
        float(p["swx_mm_width"]),
        float(p["swx_mm_length"]),
        float(p["strip_width"]),
        float(p["swx_taper_length"]),
    )
    half = l2 / 2 + l1
    bar = [
        (-half, -w1 / 2),
        (-l2 / 2, -w2 / 2),
        (l2 / 2, -w2 / 2),
        (half, -w1 / 2),
        (half, w1 / 2),
        (l2 / 2, w2 / 2),
        (-l2 / 2, w2 / 2),
        (-half, w1 / 2),
    ]
    full = region([[tuple(q) for q in _rot(np.array(bar), 45)], [tuple(q) for q in _rot(np.array(bar), 135)]])
    # complementary triangular tooth profile y = d * tri(x / period), split there, halves moved apart by the gap
    per, dep, gap = float(p["tooth_period"]), float(p["tooth_depth"]), float(p["off_gap"])
    xs = np.arange(-(half + 2.0), half + 2.0 + per / 4, per / 2)
    ys = np.array([dep * (k % 2) for k in range(len(xs))])
    above = [(x, y) for x, y in zip(xs, ys, strict=True)] + [(xs[-1], half + 5), (xs[0], half + 5)]
    below = [(x, y) for x, y in zip(xs, ys, strict=True)] + [(xs[-1], -half - 5), (xs[0], -half - 5)]
    dbu = gf.kcl.dbu
    ys = round(float(p["swx_y"]) / dbu)  # SWX centre in the cell frame
    up = _largest(full & region([above])).moved(0, round(gap / 2 / dbu) + ys)
    lo = _largest(full & region([below])).moved(0, -round(gap / 2 / dbu) + ys)
    # the halves stay apart by the OFF gap (vertical, complementary teeth): on one layer with the MEMS they are joined
    # only through the aligners, so the port-group check no longer separates them
    if not (lo.moved(0, round(gap / dbu) - 2) & up).is_empty():
        raise AssertionError("SWX halves closer than the OFF-state gap")
    end = _rot(np.array([[-half, 0.0]]), -45)[0]  # upper-left arm tip of the unsplit crossing
    return up, lo, end


def _ridge_bends(p: dict, step: float, y_row2: float) -> tuple[float, float]:
    """Rmin of the lower ridge guide's two 90 deg Euler bends (p ridge_bend_p): the first turns down from the
    converter row and ends where the measured vertical run starts, the second starts where it ends and turns back to
    the lower track."""
    pr = float(p["ridge_bend_p"])
    yv0, yv1 = (float(v) for v in p["ridge_vertical_y"])
    _, e1 = (float(v) for v in euler.points(1.0, 90.0, pr, step)[-1])
    return (y_row2 - yv1) / e1, (yv0 - float(p["port_y_lower"])) / e1


def _mems(p: dict) -> tuple[kdb.Region, kdb.Region, kdb.Region, kdb.Region, kdb.Region]:
    """(MEMS silicon, signal island silicon, spring anchors, comb cavity with the shuttle slot, movable comb fingers)
    in the cell frame."""
    gap = float(p["off_gap"])
    m: list[list[tuple[float, float]]] = []
    sw = float(p["shuttle_width"]) / 2
    sy0, sy1 = float(p["shuttle_y"][0]), float(p["shuttle_y"][1])
    m.append(_box(-sw, sy1, sw, sy0))
    pitch, tr = float(p["shuttle_hole_pitch"]), float(p["shuttle_truss"])
    yc = sy0 - float(p["shuttle_solid_top"])
    cells_r = kdb.Region()
    diag_r = kdb.Region()
    while yc - pitch >= sy1 + 1.0:
        x0, x1, y0, y1 = -sw + tr, sw - tr, yc - pitch + tr / 2, yc - tr / 2
        cells_r += region([_box(x0, y0, x1, y1)])
        diag_r += region([path_polygon([(x0, y0), (x1, y1)], tr), path_polygon([(x0, y1), (x1, y0)], tr)])
        yc -= pitch
    hole_r = cells_r - diag_r
    # aligners: two flexible beams per side bridging the halves, joined by a truss
    Lb, wb, wt = float(p["aligner_beam_length"]), float(p["aligner_beam_width"]), float(p["aligner_truss_width"])
    xa, ya, ysw = float(p["aligner_inner_x"]), float(p["aligner_beam_y"]), float(p["swx_y"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            yb = ysw + sy * (gap / 2 + ya)
            m.append(_box(min(sx * xa, sx * (xa + Lb)), yb - wb / 2, max(sx * xa, sx * (xa + Lb)), yb + wb / 2))
        xt0, xt1 = sorted((sx * (xa + Lb), sx * (xa + Lb + wt)))
        m.append(_box(xt0, ysw - (gap / 2 + ya) - wb / 2, xt1, ysw + gap / 2 + ya + wb / 2))
    # folded springs (Fig. 4b, Fig. S7a): per side a parallel-guided pair of beams Lb1 from the shuttle edge to the
    # truss, and an outer pair of beams Lb2 from the truss back to two anchors (above and below), all beams wb wide
    # and gb apart; the anchors join the unreleased silicon (no trench on their outer sides, see FULL_ETCH)
    L1, L2, fw, fg, ft = (
        float(p[k]) for k in ("spring_lb1", "spring_lb2", "spring_beam_width", "spring_gap", "spring_truss_width")
    )
    ax0, ax1 = (float(v) for v in p["anchor_x"])
    ah = float(p["anchor_height"])
    pitch = fw + fg
    anchors: list[list[tuple[float, float]]] = []
    for yc in p["spring_y"]:
        yc = float(yc)
        for sx in (-1, 1):
            xo = sw + L1  # truss inner edge
            xi = xo + ft - L2  # outer beams' anchor end
            for sy in (-1, 1):
                yi, yo = yc + sy * pitch / 2, yc + sy * 1.5 * pitch  # inner and outer beam centre lines
                m.append(_box(min(sx * sw, sx * xo), yi - fw / 2, max(sx * sw, sx * xo), yi + fw / 2))
                m.append(_box(min(sx * xi, sx * (xo + ft)), yo - fw / 2, max(sx * xi, sx * (xo + ft)), yo + fw / 2))
                a0, a1 = sorted((yo - sy * fw / 2, yo + sy * (fw / 2 + ah)))
                anchors.append(_box(min(sx * ax0, sx * ax1), a0, max(sx * ax0, sx * ax1), a1))
            m.append(
                _box(
                    min(sx * xo, sx * (xo + ft)),
                    yc - 1.5 * pitch - fw / 2,
                    max(sx * xo, sx * (xo + ft)),
                    yc + 1.5 * pitch + fw / 2,
                )
            )
    m.extend(anchors)
    # combs: movable fingers up from the 3 um handle on the shuttle, stationary fingers down from the island strip
    n = int(p["comb_units"]) // 2
    lc, bc, dc, ov = (float(p[k]) for k in ("finger_length", "finger_width", "finger_gap", "finger_overlap"))
    hm = float(p["movable_handle_width"])
    ym = float(p["movable_handle_y"])  # handle centre
    ym_top = ym + hm / 2
    ys_bot = ym_top + lc - ov + lc  # island strip (stationary handle) bottom: movable tips at ym_top + lc, overlap ov
    x_in = float(p["comb_inner_x"])
    unit = 2 * (bc + dc)
    x_out = x_in + n * unit
    m.append(_box(-x_out - dc, ym - hm / 2, x_out + dc, ym + hm / 2))
    hp = p["comb_bar_holes"]
    hs, hpitch, hx = float(hp["size"]) / 2, float(hp["pitch"]), float(hp["inner_x"])
    for sx in (-1, 1):
        for i in range(int(hp["count"])):
            xh = sx * (hx + i * hpitch)
            hole_r += region([_box(xh - hs, ym - hs, xh + hs, ym + hs)])
    isl: list[list[tuple[float, float]]] = []
    mov: list[list[tuple[float, float]]] = []
    for sx in (-1, 1):
        for i in range(n):
            xs_ = sx * (x_in + bc / 2 + i * unit)  # stationary finger inboard of its movable partner (Fig. 4b)
            xm = sx * (x_in + bc / 2 + bc + dc + i * unit)
            mov.append(_box(xm - bc / 2, ym_top, xm + bc / 2, ym_top + lc))
            isl.append(_box(xs_ - bc / 2, ys_bot - lc, xs_ + bc / 2, ys_bot + 0.01))
    m.extend(mov)
    # signal island inside the trench ring: box minus the comb cavity and the shuttle slot
    ri, ro = (float(v) for v in p["island_ring_half_width"])
    rti = float(p["island_ring_top"][0])
    rbi = float(p["pad_y"][0]) - float(p["island_ring_bottom_gap"])
    cw, cb, sl = (
        float(p["island_cavity_half_width"]),
        float(p["island_cavity_bottom"]),
        float(p["island_slot_half_width"]),
    )
    cavity = region([_box(-cw, cb, cw, ys_bot), _box(-sl, ys_bot - 0.01, sl, rti + 1)])
    body = region([_box(-ri, rbi, ri, rti)]) - cavity
    island = (body + region(isl)).merged()
    grounded = region(m) - hole_r
    # the island is the only silicon not grounded (p.8): the grounded structures in the comb cavity (lower spring and
    # anchors, handle, fingers) keep at least one through-etch trench from the island body (island_cavity_bottom), and
    # no grounded piece touches the island
    t = round(float(p["full_etch_trench"]) / gf.kcl.dbu)
    if not (body.sized(t - 1) & grounded & region([_box(-cw, cb - 10.0, cw, ys_bot)])).is_empty():
        raise AssertionError("grounded MEMS silicon in the comb cavity within full_etch_trench of the signal island")
    if not (island.sized(1) & grounded).is_empty():
        raise AssertionError("grounded MEMS silicon joined to the signal island")
    return grounded + island, island, region(anchors), cavity, region(mov)


def _opening(wg: kdb.Region, fe: kdb.Region, p: dict) -> kdb.Region:
    """Gold-free area of one switch cell in its frame (Fig. 4b) from the cell's WG and FULL_ETCH: the released
    structures and strip guides grown by opening_margin after closing gaps under 2 x opening_closing, plus the trench
    ring with the signal island, plus every through-etch shape (the converter blade tips reach past the grown
    outline; the gold stops at the etch edge). The ridge guides' bands come from the chip-wide waveguide margin."""
    dbu = gf.kcl.dbu
    # strip guides and SWX only (y above the converter rows' ridge parts): drop the ridge guides of the WG layer
    mc1 = float(p["mode_converter_x"][1])
    r = wg & region([_box(-mc1, -200.0, mc1, 200.0)])
    ri, ro = (float(v) for v in p["island_ring_half_width"])
    rto = float(p["island_ring_top"][1])
    rbo = float(p["pad_y"][0]) - float(p["island_ring_bottom_gap"]) - (rto - float(p["island_ring_top"][0]))
    cl = round(float(p["opening_closing"]) / dbu)
    mg = round(float(p["opening_margin"]) / dbu)
    r = r.merged().sized(cl).sized(-cl).sized(mg)
    om = float(p["opening_margin"])  # gold-free margin outside the trench ring too (Fig. 4b)
    r += region([_box(-ro - om, rbo - om, ro + om, rto + om)])
    r += fe
    return r.merged()


def ring_box() -> kdb.Region:
    """Outer box of the trench ring around the signal island (cell frame): the ground field's silicon (blocks/ground.py)
    stops there, so the island inside stays its own conductor."""
    p = params("switch_cell")
    ro = float(p["island_ring_half_width"][1])
    rti, rto = (float(v) for v in p["island_ring_top"])
    rbo = float(p["pad_y"][0]) - float(p["island_ring_bottom_gap"]) - (rto - rti)
    return region([_box(-ro, rbo, ro, rto)])


def cell_opening(landing: str = "e") -> kdb.Region:
    """Gold-free area of one switch cell in its frame (see _opening), used by the ground field (blocks/ground.py)."""
    c = switch_cell_swx(landing=landing)
    ly = c.kcl.layout
    wg = kdb.Region(c.begin_shapes_rec(ly.find_layer(*layer("WG"))))
    fe = kdb.Region(c.begin_shapes_rec(ly.find_layer(*layer("FULL_ETCH"))))
    return _opening(wg, fe, params("switch_cell"))


@gf.cell(check_ports=False)
def switch_cell_swx(landing: str = "e") -> gf.Component:
    """landing: side of the probe ground landing, "e" (default) or "w" (last stage, whose east side is the fan-out)."""
    p = params("switch_cell")
    step = float(params("xsection")["step_deg"])
    w_s = float(p["strip_width"])
    w_r = float(params("xsection")["wg_width"])
    gap = float(p["off_gap"])
    R1, R2, Lm = float(p["r1"]), float(p["r2"]), float(p["meander_length"])
    y_up, y_lo = float(p["port_y_upper"]), float(p["port_y_lower"])
    pr, xv, x_port = float(p["ridge_bend_p"]), float(p["ridge_vertical_x"]), float(p["port_x"])
    mc0, mc1 = float(p["mode_converter_x"][0]), float(p["mode_converter_x"][1])
    c = gf.Component()
    up, lo, tip = _swx(p)
    ysw = float(p["swx_y"])
    tapers: list[list[tuple[float, float]]] = []
    subs: list[tuple[str, np.ndarray, float, float, float, float]] = []  # name, pts, h0, h1, rmin, width
    for sx in (-1, 1):  # west, east
        sd = "w" if sx < 0 else "e"
        # upper arm: 45 deg strip from the stationary half, arc R1 to horizontal at y_up, mode converter, ridge
        x0, y0 = sx * abs(tip[0]), abs(tip[1]) + gap / 2 + ysw
        h0 = 135.0 if sx < 0 else 45.0
        s = (y_up - y0 - R1 * (1 - math.cos(math.pi / 4))) / math.sin(math.pi / 4)
        pen = Pen(x0, y0, h0).straight(s).arc(45.0 if sx < 0 else -45.0, R1, step)
        pen.straight(abs(sx * mc0 - pen.xy[0]))
        Q = pen.array()
        Q[-1] = (sx * mc0, y_up)
        subs.append((f"wg_swx_arm_{sd}", Q, h0, 180.0 if sx < 0 else 0.0, R1, w_s))
        tapers.append(_taper(sx * mc0, sx * mc1, y_up, w_s, w_r))
        subs.append(
            (
                f"wg_swx_ridge_up_{sd}",
                np.array([(sx * mc1, y_up), (sx * x_port, y_up)]),
                180.0 if sx < 0 else 0.0,
                180.0 if sx < 0 else 0.0,
                math.inf,
                w_r,
            )
        )
        # spring waveguide of the movable half
        x0, y0 = sx * abs(tip[0]), -abs(tip[1]) - gap / 2 + ysw
        h0 = 225.0 if sx < 0 else 315.0
        row0 = float(p["meander_row0_y"])
        s = (y0 - row0 - R1 * (1 - math.cos(math.pi / 4))) / math.sin(math.pi / 4)
        pen = Pen(x0, y0, h0).straight(s).arc(45.0 * sx, R1, step)  # west 225 -> 180 deg is clockwise
        xl = float(p["meander_outer_x"]) - R2  # |x| of the outer 180 deg arc's start (its centre line)
        pen.straight(abs(sx * xl - pen.xy[0]))
        pen.arc(180.0 * (1 if sx < 0 else -1), R2, step)
        pen.straight(Lm)
        pen.arc(-180.0 * (1 if sx < 0 else -1), R2, step)
        pen.straight(abs(sx * mc0 - pen.xy[0]))
        P = pen.array()
        y_row2 = round(float(P[-1][1]), 4)
        P[-1] = (sx * mc0, y_row2)
        subs.append((f"wg_swx_spring_{sd}", P, h0, 180.0 if sx < 0 else 0.0, R2, w_s))
        tapers.append(_taper(sx * mc0, sx * mc1, y_row2, w_s, w_r))
        # ridge guide from the converter end down to the lower port row: straight, Euler 90, vertical at x = xv
        # (measured span), Euler 90, straight to the port
        Ra, Rb = _ridge_bends(p, step, y_row2)
        e1 = float(euler.points(1.0, 90.0, pr, step)[-1][0])
        yv0, yv1 = (float(v) for v in p["ridge_vertical_y"])
        if min(xv - Ra * e1 - mc1, x_port - xv - Rb * e1) < 0:
            raise ValueError("lower ridge guide bends do not fit between the converter and the port")
        hd = 180.0 if sx < 0 else 0.0
        tq = -90.0 * sx  # west: 180 -> 270 deg is a left turn (+90); east: 0 -> -90 deg (-90)
        pen = Pen(sx * mc1, y_row2, hd).straight(xv - Ra * e1 - mc1).euler(tq, Ra, pr, step).straight(yv1 - yv0)
        pen.euler(-tq, Rb, pr, step).straight(x_port - xv - Rb * e1)
        Q = snap(pen.array(), (sx * x_port, y_lo))
        subs.append((f"wg_swx_ridge_lo_{sd}", Q, hd, hd, min(Ra, Rb), w_r))
    for name, P, h0, h1, rmin, w in subs:
        rc = route(name, P, h0, h1, rmin, width=w, ridge=w >= w_r)
        c.add_ref(rc, name=name[3:])
    c.info["min_bend_radius"] = round(min(R1, R2), 4)
    c.info["ridge_bend_min_radius_um"] = round(min(_ridge_bends(p, step, y_row2)), 4)

    mems, island, anchors, cavity, fingers_m = _mems(p)
    add_region(c, up + lo + region(tapers) + mems, "WG")
    # etch types (Fig. 4b): the rib guides (150 nm partial etch, purple trenches) end in a slab taper over the mode
    # converter (slab from the rib band at mc1 down to the strip at mc0); inside, the strip guides, the split
    # crossing and the MEMS are defined by the through etch: a trench of full_etch_trench around every structure
    # except the anchors' outer sides, every enclosed gap (shuttle perforations) and the whole comb cavity with the
    # shuttle slot (dark on Fig. 4b)
    dbu = gf.kcl.dbu
    tw = float(params("xsection")["ridge_trench_width"])
    slab = []
    for sx in (-1, 1):
        for yr in (y_up, y_row2):
            slab.append(_taper(sx * mc0, sx * mc1, yr, w_s, w_r + 2 * tw))
    core_t = region(tapers)
    add_region(c, region(slab) - core_t, "SHALLOW_ETCH")
    wg_all = kdb.Region(c.begin_shapes_rec(c.kcl.layer(*layer("WG"))))
    strips = wg_all & region([_box(-mc1, -200.0, mc1, 200.0)])
    S = (mems + strips + region(slab)).merged()
    t = round(float(p["full_etch_trench"]) / dbu)
    fe = ((S - anchors).sized(t) + S.holes() + cavity) - S
    rib_keep = region(
        [
            _box(sx * mc1, yr - (w_r / 2 + tw) - 3.0, sx * (mc1 + 10.0), yr + (w_r / 2 + tw) + 3.0)
            for sx in (-1, 1)
            for yr in (y_up, y_row2)
        ]
    )
    # isolation ring around the signal island: the same through etch
    ri, ro = (float(v) for v in p["island_ring_half_width"])
    rti, rto = (float(v) for v in p["island_ring_top"])
    rbi = float(p["pad_y"][0]) - float(p["island_ring_bottom_gap"])
    rbo = rbi - (rto - rti)
    # the shuttle crosses the ring's top side: cut the ring by the shuttle's outline box (axis-parallel edges, so the
    # cut lands on the grid; the perforations inside it are etched through S.holes())
    sw, sy0, sy1 = float(p["shuttle_width"]) / 2, float(p["shuttle_y"][0]), float(p["shuttle_y"][1])
    ring = region([_box(-ro, rbo, ro, rto)]) - region([_box(-ri, rbi, ri, rti)]) - region([_box(-sw, sy1, sw, sy0)])
    # no etch over the device silicon (all WG of the cell, its guide sub-cells included)
    wg_all = kdb.Region(c.begin_shapes_rec(c.kcl.layer(*layer("WG"))))
    fe_r = (((fe - rib_keep) + ring) - wg_all).merged()
    # kept 1 nm clear of the silicon, so grid-rounded vertices of the cut pieces stay off it
    add_region(c, fe_r, "FULL_ETCH", minus=wg_all.sized(1))
    # silicon outside the etches inside the cell opening (Fig. 4b: everything gold-free and not dark-etched is light
    # unetched silicon). SI_UNETCHED: drawn for the viewer, the opening minus both etches minus the WG silicon (WG
    # stays the cores and MEMS, as the optical connectivity reads it). SI_FIELD: the same silicon as a conductor, the
    # opening minus the through etch: the grounded silicon (joined to the field silicon at the opening edge, which
    # grounds the shuttle through the upper anchors) and the signal island inside its trench ring. The movable comb
    # fingers are left out of the conductor: their 0.3 um gap to the stationary fingers (p.36) is the actuator gap,
    # below the metal spacing rule (metal.min_spacing_um, a gold rule), and the handle carries the shuttle's ground.
    # Silicon pieces enclosed by the through etch (inside the spring-guide loops, beside the aligners) touch neither the
    # field nor the island: drawn on SI_UNETCHED, left out of the conductor (they carry no terminal).
    opening = _opening(wg_all, fe_r, p)
    se_all = kdb.Region(c.begin_shapes_rec(c.kcl.layer(*layer("SHALLOW_ETCH"))))
    # the ground field's guide margin (xsection.ground_opening_margin around every WG, blocks/ground.py) reaches past
    # the cell opening around the strips and MEMS: the unetched silicon there is drawn by the cell too (the route
    # cells draw the bands of the rib guides)
    gm = round((band_margins()[1] + 0.5) / dbu)  # 0.5 um more: the field's outline is smoothed before it is grown
    near = ((wg_all & region([_box(-mc1, -200.0, mc1, 200.0)])) + mems).sized(gm)  # strips, SWX, MEMS and island
    add_region(c, (opening + near) - fe_r - se_all - wg_all, "SI_UNETCHED", minus=wg_all + fe_r)
    si = (opening - fe_r - fingers_m).merged()
    rim = opening - opening.sized(-1)
    add_region(c, si.interacting(rim) + si.interacting(island), "SI_FIELD")
    # signal metal: pad, gold on the island strip and down both arms
    px0, px1 = (float(v) for v in p["pad_x"])
    py0, py1 = (float(v) for v in p["pad_y"])
    gy0, gy1 = (float(v) for v in p["island_gold_y"])
    ga0, ga1 = (float(v) for v in p["island_gold_arm_x"])
    gi = float(p["island_gold_inner_x"])
    sig = [_box(px0, py0, px1, py1)]
    for sx in (-1, 1):
        a0, a1 = sorted((sx * gi, sx * ga1))
        sig.append(_box(a0, gy0, a1, gy1))  # island strip
        a0, a1 = sorted((sx * ga0, sx * ga1))
        sig.append(_box(a0, py1 - 0.01, a1, gy1))  # arm down to the pad
    add_region(c, region(sig), "M3")
    # ground terminal: a point on the ground field beside the cell, no own geometry (the probe lands on the field)
    gxc, gyc, gw = (float(v) for v in p["ground_terminal"])
    if landing == "w":
        gxc = -gxc
    elif landing != "e":
        raise ValueError(f"landing must be 'e' or 'w', got {landing!r}")

    wl = layer("WG")
    c.add_port("o1", center=(-x_port, y_lo), width=w_r, orientation=180, layer=wl)
    c.add_port("o2", center=(-x_port, y_up), width=w_r, orientation=180, layer=wl)
    c.add_port("o3", center=(x_port, y_up), width=w_r, orientation=0, layer=wl)
    c.add_port("o4", center=(x_port, y_lo), width=w_r, orientation=0, layer=wl)
    c.add_port(
        "e1",
        center=(0.5 * (px0 + px1), py0),
        width=px1 - px0,
        orientation=270,
        layer=layer("M3"),
        port_type="electrical",
    )
    c.add_port(
        "e2",
        center=(gxc, gyc),
        width=gw,
        orientation=270,
        layer=layer("M3"),
        port_type="electrical",
    )
    net_label(c, "sig", (0.5 * (px0 + px1), 0.5 * (py0 + py1)))
    return c
