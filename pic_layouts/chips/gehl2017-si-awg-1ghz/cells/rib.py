"""Rib section between the two switchbacks and the thermo-optic phase shifter (Gehl et al. 2017, p.4, Fig. 1(b) and
1(d) p.3).

rib_section: core (WG, 1 um) from the switchback inner end to the phase-shifter face, with the slab (SLAB90): a slab
taper from a point at the switchback inner end widening to the full slab over `taper_um` [measured: inset (d)], then
the full slab band [measured: inset (b)]. `taper_at` 'start' (left section) or 'end' (right section).
phase_shifter: rib core and slab over the doped section, two n+ doped strips (HEATER) 1.8 um from the core [paper:
p.4] in series: left lead -> lower-left contact -> lower strip -> series bridge -> upper strip -> upper-left contact ->
U-shaped return trace over the core -> right lead [measured: inset (b)]. Local frame: origin at the left contact
column on the core, leads south (inset orientation). Ports: o1 west, o2 east (optical); e1 left lead, e2 right lead
(electrical, M2, facing south).
"""

from __future__ import annotations

import gdsfactory as gf

from .common import add_region, box, layer, params, region


def rib_section(name: str, length: float, taper_at: str) -> gf.Component:
    rb, wg = params("rib"), params("waveguide")
    wc, ws, lt = float(rb["core_width_um"]), float(rb["slab_width_um"]), float(rb["taper_um"])
    if length < lt - 1e-9:
        raise ValueError(f"{name}: section {length:.2f} um shorter than its slab taper {lt} um")
    c = gf.Component(name=name)
    add_region(c, region([box(0.0, -wc / 2, length, wc / 2)]), "WG")
    if taper_at == "start":
        slab = [(0.0, 0.0), (lt, ws / 2), (length, ws / 2), (length, -ws / 2), (lt, -ws / 2)]
    else:
        slab = [(0.0, ws / 2), (length - lt, ws / 2), (length, 0.0), (length - lt, -ws / 2), (0.0, -ws / 2)]
    add_region(c, region([slab]), "SLAB90")
    w = float(wg["width_um"])
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(length, 0.0), width=w, orientation=0, layer=layer("WG"))
    c.info["length_um"] = round(float(length), 4)
    return c


def _y(v: list) -> tuple[float, float]:
    return float(v[0]), float(v[1])


@gf.cell
def phase_shifter() -> gf.Component:
    """Phase shifter of inset (b), leads to cells.yaml port_y_um (33 um below the core, as inset (b) shows)."""
    return _phase_shifter(None)


@gf.cell
def phase_shifter_lead(lead_um: float) -> gf.Component:
    """Phase shifter of inset (b) with leads lead_um below the core: shorter only where a wedge base leaves no room
    (rows 0 and 34)."""
    return _phase_shifter(lead_um)


def _phase_shifter(lead_um: float | None) -> gf.Component:
    p, rb, wg = params("phase_shifter"), params("rib"), params("waveguide")
    x0, x1 = _y(p["extent_um"])
    wc, ws = float(rb["core_width_um"]), float(rb["slab_width_um"])
    c = gf.Component()
    add_region(c, region([box(x0, -wc / 2, x1, wc / 2)]), "WG")
    add_region(c, region([box(x0, -ws / 2, x1, ws / 2)]), "SLAB90")
    g, go = float(p["heater_gap_um"]), float(p["heater_outer_um"])
    hx0, hx1 = _y(p["heater_x_um"])
    add_region(c, region([box(hx0, g, hx1, go), box(hx0, -go, hx1, -g)]), "HEATER")
    cx, bx = float(p["contact_x_um"]), float(p["bridge_x_um"])
    cw, bw = float(p["contact_w_um"]), float(p["bridge_w_um"])
    cy0, cy1 = _y(p["contact_y_um"])
    ly0, ly1 = _y(p["contact_lo_y_um"])
    by0, by1 = _y(p["bridge_y_um"])
    vw = float(p["via_w_um"])
    vy0, vy1 = _y(p["via_y_um"])
    vias = []
    for xc in (cx, bx):
        vias += [box(xc - vw / 2, vy0, xc + vw / 2, vy1), box(xc - vw / 2, -vy1, xc + vw / 2, -vy0)]
    add_region(c, region(vias), "VIA1")
    uy, uw, ux = float(p["u_top_y_um"]), float(p["u_width_um"]), float(p["u_right_x_um"])
    lw, llx, lrx = float(p["lead_width_um"]), float(p["lead_left_x_um"]), float(p["lead_right_x_um"])
    lt, py = float(p["lead_top_um"]), (-float(lead_um) if lead_um is not None else float(p["port_y_um"]))
    nx0, nx1 = _y(p["neck_x_um"])
    metal = [
        # return path: upper-left contact, U over the core, right leg down to the right lead
        box(cx - cw / 2, cy0, cx + cw / 2, cy1),
        box(cx - cw / 2, cy1 - 0.5, cx - cw / 2 + uw, uy + uw / 2),
        box(cx - cw / 2, uy - uw / 2, ux + uw / 2, uy + uw / 2),
        box(ux - uw / 2, lt, ux + uw / 2, uy + uw / 2),
        box(lrx - lw / 2, py, lrx + lw / 2, lt),
    ]
    left = [
        box(cx - cw / 2, ly0, cx + cw / 2, ly1),         # lower-left contact
        box(nx0, lt - 0.5, nx1, ly0 + 0.5),              # neck
        box(llx - lw / 2, py, llx + lw / 2, lt),         # left lead
    ]
    bridge = [box(bx - bw / 2, by0, bx + bw / 2, by1)]
    add_region(c, region(metal + left + bridge), "M2")
    c.add_port("o1", center=(x0, 0.0), width=float(wg["width_um"]), orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(x1, 0.0), width=float(wg["width_um"]), orientation=0, layer=layer("WG"))
    for nm, x in (("e1", llx), ("e2", lrx)):
        c.add_port(nm, center=(x, py), width=lw, orientation=270, layer=layer("M2"), port_type="electrical")
    return c
