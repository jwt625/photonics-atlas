"""Unit cells of the hybrid MZI-SOA switch (dimensions: config/cells.yaml, each value tagged there).

flow = +1: light enters at the west end (input blocks); flow = -1: at the east end (output blocks). Local origin = the
input end of the device on its axis, so the cells are placed by their input point.

- mmi(flow): 2 x 2 MMI coupler [paper: p.3 Fig. 1]; o1 / o2 input upper / lower, o3 / o4 output upper / lower.
- pm(flow, length): QCSE phase modulator on one arm [paper: p.3 Sec. III]: straight guide with its electrode (M1);
  o1 input, o2 output; e1 / e2 where the pad leads land near the input / output end.
- soa(flow, length): SOA [paper: p.3 Sec. III]: transition (TRANS), active section (SOA marker) under its contact (M1,
  VIA1 to the gold contact above), transition; o1 input, o2 output, e1 contact centre.
- crossing_hv / crossing_diag: 90 deg waveguide crossings; o1 W (NW), o2 N (NE), o3 E (SE), o4 S (SW); through o1-o3,
  o2-o4.
- facet: straight stub at the cleaved west facet; o1 at the facet, o2 inward.
- pad: round gold pad (M2) of the modulators with its opening (PADOPEN, assumed); e1 centre.
- lpad(kind, length): L-shaped gold pad (M2) of an SOA of that length; its foot (measured length, foot()) is the gold
  contact over the SOA, its bar the probe area;
  kind "up" (bar rising north at the west end) or "lo" (bar falling south at the east end); opening (PADOPEN,
  assumed) over the bar; e1 = foot centre.
- lead(name, pts): diagonal modulator lead (M1) with the contact window (VIA1) under its pad; e1 pad end, e2 electrode end.
"""

from __future__ import annotations

import math
from functools import cache

import gdsfactory as gf
import numpy as np

from .common import add_region, box, circle, layer, params, path_polygon, region

S2 = math.sqrt(0.5)


def _open_inset() -> float:
    return float(params("pad")["open_inset_um"])


def foot(ln: float) -> float:
    """Length of the gold foot (and of the contact strip under it) over an SOA of length ln (cells.yaml soa foot_*_um)."""
    return float(params("soa")[f"foot_{int(ln)}_um"])


def _w() -> float:
    return float(params("waveguide")["width_um"])


def _tag(f: int) -> str:
    return "e" if f > 0 else "w"


@cache
def mmi(f: int) -> gf.Component:
    m = params("mmi")
    ln, wd, off = float(m["length_um"]), float(m["width_um"]), float(m["port_offset_um"])
    c = gf.Component(name=f"mmi2x2_{_tag(f)}")
    x0, x1 = sorted((0.0, f * ln))
    add_region(c, region([box(x0, -wd / 2, x1, wd / 2)]), "WG")
    w = _w()
    ow, oe = (180, 0) if f > 0 else (0, 180)
    c.add_port("o1", center=(0.0, off), width=w, orientation=ow, layer=layer("WG"))
    c.add_port("o2", center=(0.0, -off), width=w, orientation=ow, layer=layer("WG"))
    c.add_port("o3", center=(f * ln, off), width=w, orientation=oe, layer=layer("WG"))
    c.add_port("o4", center=(f * ln, -off), width=w, orientation=oe, layer=layer("WG"))
    return c


@cache
def pm(f: int, ln: float) -> gf.Component:
    p = params("pm")
    we, land = float(p["electrode_width_um"]), float(p["lead_land_um"])
    w = _w()
    c = gf.Component(name=f"pm_{int(ln)}_{_tag(f)}")
    x0, x1 = sorted((0.0, f * ln))
    add_region(c, region([box(x0, -w / 2, x1, w / 2)]), "WG")
    add_region(c, region([box(x0, -we / 2, x1, we / 2)]), "M1")
    ow, oe = (180, 0) if f > 0 else (0, 180)
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=ow, layer=layer("WG"))
    c.add_port("o2", center=(f * ln, 0.0), width=w, orientation=oe, layer=layer("WG"))
    c.add_port("e1", center=(f * land, 0.0), width=we, orientation=90, layer=layer("M1"), port_type="electrical")
    c.add_port("e2", center=(f * (ln - land), 0.0), width=we, orientation=90, layer=layer("M1"), port_type="electrical")
    c.info["length_um"] = ln
    return c


@cache
def soa(f: int, ln: float) -> gf.Component:
    p = params("soa")
    tr, aw = float(p["transition_um"]), float(p["active_width_um"])
    cw, tw = float(p["strip_width_um"]), float(p["transition_width_um"]) / 2
    wi, ws = float(p["window_inset_um"]), float(p["window_side_inset_um"])
    fl = foot(ln)
    w = _w()
    tot = ln + 2 * tr
    c = gf.Component(name=f"soa_{int(ln)}_{_tag(f)}")
    x0, x1 = sorted((0.0, f * tot))
    add_region(c, region([box(x0, -w / 2, x1, w / 2)]), "WG")
    t0, t1 = sorted((0.0, f * tr))
    t2, t3 = sorted((f * (tr + ln), f * tot))
    add_region(c, region([box(t0, -tw, t1, tw), box(t2, -tw, t3, tw)]), "TRANS")
    a0, a1 = sorted((f * tr, f * (tr + ln)))
    add_region(c, region([box(a0, -aw / 2, a1, aw / 2)]), "SOA")
    xm = f * (tr + ln / 2)
    s0, s1 = xm - fl / 2, xm + fl / 2  # contact strip under the gold foot, centred on the SOA
    add_region(c, region([box(s0, -cw / 2, s1, cw / 2)]), "M1")
    add_region(c, region([box(s0 + wi, -cw / 2 + ws, s1 - wi, cw / 2 - ws)]), "VIA1")
    ow, oe = (180, 0) if f > 0 else (0, 180)
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=ow, layer=layer("WG"))
    c.add_port("o2", center=(f * tot, 0.0), width=w, orientation=oe, layer=layer("WG"))
    c.add_port("e1", center=(f * (tr + ln / 2), 0.0), width=cw, orientation=90, layer=layer("M1"), port_type="electrical")
    c.info["length_um"] = ln
    return c


@cache
def crossing_hv() -> gf.Component:
    a = float(params("crossing")["arm_um"])
    w = _w()
    c = gf.Component(name="crossing_hv")
    add_region(c, region([box(-a, -w / 2, a, w / 2), box(-w / 2, -a, w / 2, a)]), "WG")
    for n, (x, y, o) in {"o1": (-a, 0, 180), "o2": (0, a, 90), "o3": (a, 0, 0), "o4": (0, -a, 270)}.items():
        c.add_port(n, center=(x, y), width=w, orientation=o, layer=layer("WG"))
    return c


def diag_d() -> float:
    return round(float(params("crossing")["arm_um"]) * S2, 3)


@cache
def crossing_diag() -> gf.Component:
    d = diag_d()
    w = _w()
    c = gf.Component(name="crossing_diag")
    add_region(c, region([path_polygon([(-d, d), (d, -d)], w), path_polygon([(-d, -d), (d, d)], w)]), "WG")
    for n, (x, y, o) in {"o1": (-d, d, 135), "o2": (d, d, 45), "o3": (d, -d, 315), "o4": (-d, -d, 225)}.items():
        c.add_port(n, center=(x, y), width=w, orientation=o, layer=layer("WG"))
    return c


@cache
def facet() -> gf.Component:
    stub = float(params("facet")["stub_um"])
    w = _w()
    c = gf.Component(name="facet")
    add_region(c, region([box(0.0, -w / 2, stub, w / 2)]), "WG")
    c.add_port("o1", center=(0.0, 0.0), width=w, orientation=180, layer=layer("WG"))
    c.add_port("o2", center=(stub, 0.0), width=w, orientation=0, layer=layer("WG"))
    return c


@cache
def pad() -> gf.Component:
    r = float(params("pm")["pad_diameter_um"]) / 2
    c = gf.Component(name="pad_round")
    add_region(c, region([circle(0.0, 0.0, r, 64)]), "M2")
    add_region(c, region([circle(0.0, 0.0, r - _open_inset(), 64)]), "PADOPEN")
    c.add_port("e1", center=(0.0, 0.0), width=2 * r, orientation=90, layer=layer("M2"), port_type="electrical")
    return c


@cache
def lpad(kind: str, ln: float) -> gf.Component:
    lp, sp = params("lpad"), params("soa")
    bw, bh, fw = float(lp["bar_width_um"]), float(lp["bar_height_um"]), float(sp["contact_width_um"])
    c = gf.Component(name=f"lpad_{kind}_{int(ln)}")
    h = foot(ln) / 2
    sole = box(-h, -fw / 2, h, fw / 2)
    if kind == "up":
        bar = box(-h, fw / 2 - 1.0, -h + bw, fw / 2 + bh)
    else:
        bar = box(h - bw, -fw / 2 - bh, h, -fw / 2 + 1.0)
    add_region(c, region([sole, bar]), "M2")
    x0, y0, x1, y1 = (-h, fw / 2, -h + bw, fw / 2 + bh) if kind == "up" else (h - bw, -fw / 2 - bh, h, -fw / 2)
    oi = _open_inset()
    add_region(c, region([box(x0 + oi, y0 + oi, x1 - oi, y1 - oi)]), "PADOPEN")
    c.add_port("e1", center=(0.0, 0.0), width=fw, orientation=90, layer=layer("M2"), port_type="electrical")
    return c


def lead(name: str, pts) -> gf.Component:
    p = params("pm")
    w = float(p["lead_width_um"])
    pts = np.round(np.asarray(pts, float), 3)
    c = gf.Component(name=name)
    u = (pts[1] - pts[0]) / np.hypot(*(pts[1] - pts[0]))
    body = np.vstack([np.round(pts[0] - u * w / 2, 3), pts])  # the lead runs on under the pad by half its width
    add_region(c, region([path_polygon(body, w)]), "M1")
    v = float(p["pad_window_um"]) / 2
    add_region(c, region([box(pts[0][0] - v, pts[0][1] - v, pts[0][0] + v, pts[0][1] + v)]), "VIA1")
    c.add_port("e1", center=tuple(pts[0]), width=w, orientation=90, layer=layer("M1"), port_type="electrical")
    c.add_port("e2", center=tuple(pts[-1]), width=w, orientation=270, layer=layer("M1"), port_type="electrical")
    return c
