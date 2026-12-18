"""Unit cells of the Jayatilleka et al. 16 x 16 ring switch (Optica 6, 84 (2019)). Every cell is drawn in the unit-cell
frame: origin at the centre of the waveguide crossing, x east, y north; dimensions from config/cells.yaml (tags there).

  ring_adddrop    8 um radius ring between the column bus (x = 0, west of the ring) and the row bus (y = 0, south of
                  it), with the bus sections next to it and the slab field round it, including the slab under the
                  outer heater contact box (the box has the silicon edge line on the close-up). Ports: o1 column bus north end,
                  o2 column bus south end (at the crossing), o3 row bus west end (at the crossing), o4 row bus east end.
  crossing        crossing of the column and row guides, two tapered cores and the slab cross. o1 west, o2 north,
                  o3 east, o4 south. The core design is not stated (p.4): each arm is a linear taper from the guide
                  width to the centre width [assumed], so its edges turn by a few degrees at both ends by design.
                  The slab cross is measured on the close-up.
  pc_heater       photoconductive heater: the n-doped quarter of the ring, the highly doped disc at the ring centre and
                  the box north of the ring (continued over the box width to just outside the ring core, as p.4
                  Fig. 4(a) draws it), their contacts and lower-metal landings. e1 inner contact (signal),
                  e2 outer contact (ground). No core: the ring is drawn by ring_adddrop.
  lead_sig        lower-metal lead from the inner contact east to under the pad (two widths). e1 west end, e2 east end.
  pad80           80 um pad (pad metal, opening) with the four vias to the lead under its lower-left part; centred at
                  the origin of its own cell; e1 at the vias.
  ground_tap      lower-metal line from the outer contact north to the row ground strip. e1 south end, e2 north end.
  dot_row         dark bar with eight light squares west of the pad (nature not identified; drawn on mark layers).
  guide           straight rib guide with its slab band; horizontal (o1 west, o2 east) or vertical (o1 north, o2 south).
"""

from __future__ import annotations

import math

import gdsfactory as gf

from .common import add_region, box, circle, layer, params, path_polygon, region


def _ring_centre() -> float:
    r, x = params("ring"), params("xsection")
    return round(float(r["radius"]) + float(x["wg_width"]) + float(r["gap"]), 3)


def _eport(c: gf.Component, name: str, xy: tuple[float, float], ori: float, lay: str = "M1", w: float = 2.0) -> None:
    c.add_port(name, center=(round(xy[0], 3), round(xy[1], 3)), width=w, orientation=ori, layer=layer(lay),
               port_type="electrical")


@gf.cell(check_ports=False)
def ring_adddrop() -> gf.Component:
    r, x, pf = params("ring"), params("xsection"), params("platform")
    w, rad, sb = float(x["wg_width"]), float(r["radius"]), float(x["slab_band"])
    a, bp, d = float(params("crossing")["arm"]), float(r["bus_port"]), _ring_centre()
    c = gf.Component()
    ring = region([circle(d, d, rad + w / 2, 512)]) - region([circle(d, d, rad - w / 2, 512)])
    buses = region([box(-w / 2, a, w / 2, bp), box(a, -w / 2, bp, w / 2)])
    add_region(c, ring + buses, "WG")
    nb, eb, rb, sq = (pf[k] for k in ("north_band", "east_band", "ring_box", "square"))
    nt, et = float(pf["north_taper_end"]), float(pf["east_taper_end"])
    slab = [box(*nb), box(*eb), box(*rb), box(*sq), box(*params("heater")["outer_npp"]),
            [(nb[0], nb[3]), (nb[2], nb[3]), (sb / 2, nt), (-sb / 2, nt)],
            [(eb[2], eb[1]), (et, -sb / 2), (et, sb / 2), (eb[2], eb[3])],
            box(-sb / 2, a, sb / 2, bp), box(a, -sb / 2, bp, sb / 2)]
    add_region(c, region(slab), "SLAB90")
    for name, xy, ori in (("o1", (0.0, bp), 90), ("o2", (0.0, a), 270), ("o3", (a, 0.0), 180), ("o4", (bp, 0.0), 0)):
        c.add_port(name, center=xy, width=w, orientation=ori, layer=layer("WG"))
    c.info["ring_centre"] = d
    return c


@gf.cell(check_ports=False)
def crossing() -> gf.Component:
    x, p = params("xsection"), params("crossing")
    w, a, wc = float(x["wg_width"]), float(p["arm"]), float(p["centre_width"])
    sh, sf, se, sb = float(p["slab_half"]), float(p["slab_full"]), float(p["slab_end"]), float(x["slab_band"]) / 2
    arm_h = [(-a, -w / 2), (0.0, -wc / 2), (a, -w / 2), (a, w / 2), (0.0, wc / 2), (-a, w / 2)]
    arm_v = [(yy, xx) for xx, yy in arm_h]
    c = gf.Component()
    add_region(c, region([arm_h, arm_v]), "WG")
    bar_h = [(-se, -sb), (-sf, -sh), (sf, -sh), (se, -sb), (se, sb), (sf, sh), (-sf, sh), (-se, sb)]
    bar_v = [(yy, xx) for xx, yy in bar_h]
    add_region(c, region([bar_h, bar_v]), "SLAB90")
    for name, xy, ori in (("o1", (-a, 0.0), 180), ("o2", (0.0, a), 90), ("o3", (a, 0.0), 0), ("o4", (0.0, -a), 270)):
        c.add_port(name, center=xy, width=w, orientation=ori, layer=layer("WG"))
    return c


@gf.cell(check_ports=False)
def pc_heater() -> gf.Component:
    h, rad = params("heater"), float(params("ring")["radius"])
    d = _ring_centre()
    half = math.degrees(float(h["arc_length"]) / rad) / 2
    a0, a1 = float(h["arc_centre_deg"]) - half, float(h["arc_centre_deg"]) + half
    r0, r1 = (float(v) for v in h["dope_r"])
    n = 64
    sector = [(d + r1 * math.cos(math.radians(a0 + (a1 - a0) * k / n)), d + r1 * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
              for k in range(n + 1)]
    sector += [(d + r0 * math.cos(math.radians(a1 - (a1 - a0) * k / n)), d + r0 * math.sin(math.radians(a1 - (a1 - a0) * k / n)))
               for k in range(n + 1)]
    c = gf.Component()
    add_region(c, region([sector]), "DOPE_N")
    ob, oc, m = h["outer_npp"], h["outer_contact"], float(h["landing_margin"])
    reach = region([box(ob[0], d, ob[2], ob[1])]) - region([circle(d, d, float(h["outer_npp_reach_r"]), 512)])
    add_region(c, region([circle(d, d, float(h["inner_npp_r"]), 128), box(*ob)]) + reach, "NPP")
    ri = float(h["inner_contact_r"])
    add_region(c, region([circle(d, d, ri, 64), box(*oc)]), "CONT")
    add_region(c, region([circle(d, d, ri + m, 64), box(oc[0] - m, oc[1] - m, oc[2] + m, oc[3] + m)]), "M1")
    _eport(c, "e1", (d, d), 0)
    _eport(c, "e2", ((oc[0] + oc[2]) / 2, (oc[1] + oc[3]) / 2), 90)
    return c


@gf.cell(check_ports=False)
def lead_sig() -> gf.Component:
    p = params("lead")
    d = _ring_centre()
    xn, xe = float(p["narrow_end_x"]), float(p["end_x"])
    c = gf.Component()
    add_region(c, region([path_polygon([(d, float(p["narrow_y"])), (xn, float(p["narrow_y"]))], float(p["narrow_w"])),
                          path_polygon([(xn, float(p["wide_y"])), (xe, float(p["wide_y"]))], float(p["wide_w"]))]), "M1")
    _eport(c, "e1", (d, float(p["narrow_y"])), 180)
    _eport(c, "e2", (xe, float(p["wide_y"])), 0)
    return c


@gf.cell(check_ports=False)
def pad80() -> gf.Component:
    p = params("pad")
    s, ins = float(p["size"]) / 2, float(p["open_inset"])
    cx, cy = (float(v) for v in p["centre"])
    vw, vh = (float(v) for v in p["via_size"])
    vy = float(p["via_y"]) - cy
    c = gf.Component()
    add_region(c, region([box(-s, -s, s, s)]), "M2")
    add_region(c, region([box(-s + ins, -s + ins, s - ins, s - ins)]), "PADOPEN")
    add_region(c, region([box(float(v) - cx - vw / 2, vy - vh / 2, float(v) - cx + vw / 2, vy + vh / 2) for v in p["via_x"]]),
               "VIA1")
    xs = [float(v) - cx for v in p["via_x"]]
    _eport(c, "e1", ((xs[0] + xs[-1]) / 2, vy), 270, "M2")
    return c


@gf.cell(check_ports=False)
def ground_tap() -> gf.Component:
    p = params("ground_tap")
    x0, x1 = (float(v) for v in p["x"])
    y0, y1 = (float(v) for v in p["y"])
    c = gf.Component()
    add_region(c, region([box(x0, y0, x1, y1)]), "M1")
    xm = round((x0 + x1) / 2, 3)
    _eport(c, "e1", (xm, y0), 270)
    _eport(c, "e2", (xm, y1), 90)
    return c


@gf.cell(check_ports=False)
def dot_row() -> gf.Component:
    p = params("dots")
    s, x0, y0, pit = float(p["square"]), float(p["x0"]), float(p["y_first"]), float(p["pitch"])
    c = gf.Component()
    add_region(c, region([box(*p["bar"])]), "MARK_BAR")
    add_region(c, region([box(x0, y0 - k * pit - s / 2, x0 + s, y0 - k * pit + s / 2) for k in range(int(p["count"]))]),
               "MARK_DOT")
    return c


@gf.cell(check_ports=False)
def guide(length: float, vertical: bool) -> gf.Component:
    """Straight rib guide of `length` um with its slab band: horizontal o1 (0, 0) west -> o2 (L, 0) east; vertical
    o1 (0, L) north -> o2 (0, 0) south."""
    x = params("xsection")
    w, sb, L = float(x["wg_width"]), float(x["slab_band"]), round(float(length), 3)
    c = gf.Component()
    if vertical:
        add_region(c, region([box(-w / 2, 0.0, w / 2, L)]), "WG")
        add_region(c, region([box(-sb / 2, 0.0, sb / 2, L)]), "SLAB90")
        c.add_port("o1", center=(0.0, L), width=w, orientation=90, layer=layer("WG"))
        c.add_port("o2", center=(0.0, 0.0), width=w, orientation=270, layer=layer("WG"))
    else:
        add_region(c, region([box(0.0, -w / 2, L, w / 2)]), "WG")
        add_region(c, region([box(0.0, -sb / 2, L, sb / 2)]), "SLAB90")
        c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
        c.add_port("o2", center=(L, 0.0), width=w, orientation=0, layer=layer("WG"))
    return c
