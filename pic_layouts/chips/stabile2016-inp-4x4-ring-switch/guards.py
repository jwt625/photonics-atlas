"""Build guards (called by build.py on every build, tested by negtests.py): what the layout checks do not see.

core_guard: the merged guide core has the expected pieces and closed loops and no gap under MIN_GAP_NM. Finds a ring that
is cut open or joined to its bus, a cut bus or output line, and a tap or calibration guide that touches its neighbour.
ring_guard: every racetrack is 1305 um around [paper: p.1] within RING_TOL_UM, and no S-bend of a ring arm is drawn under
the 20 um bend floor (the coupler offsets are set from the stated gaps).
radius_guard: no Euler corner is drawn under 0.99 of the radius it asks for (cells/euler.py reduces a radius without
notice until the corner fits).
electrode_guard (on the GDS): each coupler electrode covers the guides of its own couplers over the whole 450 um coupler
length (electrode 1: third ring and drop guide; 2: the four inner arms; 3: input bus and first ring) [paper: p.2 Fig.
1(c)]. The active check passes an electrode moved onto a neighbouring coupler, because it still lies on a guide.
ring_length_guard (on the GDS): every ring of the merged core (a piece with one hole: 48 element rings, 4 calibration
rings) is drawn 1305 um around [paper: p.1]: outer wall minus pi w (the whispering-gallery bends widen inward only).
wgm_guard (on the GDS): every whispering-gallery bend (ring bends, drop-guide turns, calibration-circuit bends, route
corners), placed from the config and the route plan, not from the drawing code, has its centre line at R inside the core
and no core beyond the outer wall R + w / 2 within its sector. The bends check takes these cells' radius from their own
info, so a right-angle or 5 um corner would pass it.
gap_guard (on the GDS): every pair of core pieces closer than 2 um is a stated coupler: 1.1 um [paper: p.1-2, bus and
drop couplers; assumed for the taps] or 1.56 um [paper: p.2, ring-ring], each as many times as drawn.
layer_guard (on the GDS): ACTIVE only as the 8 SOA stripes and 16 photodiode boxes of their cells, PADOPEN only inside
the metal of a pad (the etch class takes both layers' over-core reasons as blanket permits), and the contact metal of each
SOA over no guide but its own (the tap loops pass beside the output SOA boxes; the M3 over-core reason would pass them).
track_guard (on the GDS): a track meets the core only as a crossing (at most CROSS_MAX_UM along the guide) unless the
place is listed in TRACK_OVER_GUIDE with the drawing that shows it.
"""

from __future__ import annotations

import math

import klayout.db as kdb
import numpy as np
from kfactory.conf import PROPID

from pic_layouts.harness import chipcfg

# one piece joined by the 16 crossings (inputs, buses, output buses, output lines, through ports, the input guides of
# the calibration circuits with their through ports), 48 element rings, four tap guides with their loops, four
# calibration rings, four calibration drop guides with their photodiode guides
CORE_PIECES = 1 + 48 + 4 + 4 + 4
# 48 element rings, the 3 x 3 cells of the grid of input buses and output buses, four calibration rings
CORE_LOOPS = 48 + 9 + 4
MIN_GAP_NM = 1000  # the closest guides: the stated 1.1 um bus-ring and ring-drop gaps (and the assumed tap gap)
RADIUS_TOL = 0.99
RING_TOL_UM = 0.5
COVER_TOL_UM = 0.05
RINGS = 48 + 4
GAP_TOL_UM = 0.01
# drawn couplers: 32 bus / drop couplers of the elements, 4 taps, 8 calibration couplers; 32 ring-ring couplers
GAPS = {1.1: 32 + 4 + 8, 1.56: 32}
ACTIVE_PIECES = {"soa": (8, 1000.0), "photodiode": (16, 240.0)}
CROSS_MAX_UM = 65.0  # length along the guide of the shallowest drawn crossing: a 30 um track at 28 deg
# (track name regex, guide owner regex, what the drawing shows); owners: element sw<i><j>, calibration circuit cal<j>,
# route or io device instance names
TRACK_OVER_GUIDE = [
    (r"^sw\d\d_e\d$", r"^sw\d\d$",
     "the electrode strips run east over the east ring bends and the drop guide to the lanes [paper: p.1 Fig. 1(c)]; "
     "the lane tracks run along the output-bus stub and its turns [measured: Fig. 2(a), the bus line inside the track]"),
    (r"^sw4\d_e[12]$", r"^(cal\d|cin\d|ca\d[ab])$",
     "the row 4 lane tracks run south over the east end of the calibration circuits and their guides [measured: Fig. "
     "2(a) 10x, guide line inside the track]"),
    (r"^sw32_e1$", r"^ca3a$", "the track crosses the west output guide of calibration circuit 3 along it [measured: Fig. "
     "2(a), pink on both sides of the guide, y 330-333 px]"),
    (r"^soa_in2$", r"^sw21$", "the input SOA track runs south over the west arm ends of element 2 x 1 [measured: Fig. 2(a)]"),
]


def core_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    reg = kdb.Region(top.begin_shapes_rec(ly.find_layer(*chipcfg.layer("WG")))).merged()
    out = []
    n, h = reg.count(), sum(p.holes() for p in reg.each())
    if n != CORE_PIECES:
        out.append(f"merged core has {n} pieces, expected {CORE_PIECES}")
    if h != CORE_LOOPS:
        out.append(f"merged core has {h} closed loops, expected {CORE_LOOPS}")
    gaps = reg.space_check(round(MIN_GAP_NM / 1000 / ly.dbu), False, kdb.Region.Projection, 45)
    if gaps.count():
        c = next(gaps.each()).bbox().center()
        out.append(f"{gaps.count()} core gaps under {MIN_GAP_NM} nm, first at ({c.x * ly.dbu:.2f}, {c.y * ly.dbu:.2f}) um")
    return out


def ring_guard(circ: float | None = None) -> list[str]:
    from .blocks import geo
    from .cells import devices as dv
    from .cells.common import params

    g = geo.ring_geom()
    c = g["circ"] if circ is None else circ
    want = float(params("ring")["circumference_um"])
    out = []
    if abs(c - want) > RING_TOL_UM:
        out.append(f"racetrack {c:.2f} um around, stated {want:.0f} um")
    floor = float(params("waveguide")["min_radius_um"])
    for k in range(3):
        for end, cpl in ((g["lo"][k], g["c_lo"][k]), (g["hi"][k], g["c_hi"][k])):
            if abs(cpl - end) > 1e-9 and (R := dv.sbend_radius(cpl - end)) < floor:
                out.append(f"ring {k + 1} arm S-bend at {R:.1f} um, under {floor} um")
    return out


def ring_summary() -> str:
    from .blocks import geo

    return f"{geo.ring_geom()['circ']:.2f} um around"


def corner_table() -> list[tuple[str, list[float], list[float]]]:
    """(route, radius asked for, radius drawn) per corner of every Euler route with corners."""
    from .blocks import plan

    rows = []
    for r in plan.routes():
        if r.kind == "euler":
            _, used = plan.centre(r)
            rows.append((r.id, [r.r] * len(used), list(used)))
    return rows


def radius_guard(table: list[tuple[str, list[float], list[float]]]) -> list[str]:
    out = []
    for name, req, used in table:
        for k, (r, u) in enumerate(zip(req, used, strict=True), start=1):
            if u < RADIUS_TOL * r:
                out.append(f"{name}: corner {k} drawn at {u:.2f} um, asked for {r:.2f}")
    return out


def electrode_guard(top: kdb.Cell) -> list[str]:
    """Each electrode pm<k> of every element covers the coupler stretch of its own guides."""
    from .blocks import geo
    from .cells.common import params

    ly = top.layout()
    dbu = ly.dbu
    m3 = ly.find_layer(*chipcfg.layer("M3"))
    g = geo.ring_geom()
    hc = float(params("ring")["coupler_um"]) / 2
    w = float(params("waveguide")["width_um"])
    lines = {3: [0.0, g["c_lo"][0]], 2: [g["c_hi"][0], g["c_lo"][1], g["c_hi"][1], g["c_lo"][2]], 1: [g["c_hi"][2], g["yb"]]}
    out = []
    for inst in top.each_inst():
        el = inst.cell
        if not el.name.startswith("element_"):
            continue
        t = inst.dcplx_trans
        nm = _inst_name(inst) or el.name
        for sub in el.each_inst():
            sn = _inst_name(sub)
            if not sn or not sn.startswith("pm"):
                continue
            k = int(sn[2])
            met = kdb.Region(sub.cell.begin_shapes_rec(m3)).transformed(sub.cplx_trans).transformed(inst.cplx_trans)
            for y in lines[k]:
                band = kdb.DBox(-hc, y - w / 2 + COVER_TOL_UM, hc, y + w / 2 - COVER_TOL_UM)
                want = kdb.Region(band.to_itype(dbu)).transformed(inst.cplx_trans)
                if not (want - met).is_empty():
                    p = t * kdb.DPoint(0.0, y)
                    out.append(f"{nm}/{sn}: coupler guide at y {y:+.2f} um of the element not covered "
                               f"(near ({p.x:.1f}, {p.y:.1f}) um)")
    return out


def _inst_name(inst: kdb.Instance) -> str | None:
    """Instance name as gdsfactory / kfactory store it (the instance property), else None."""
    v = inst.property(PROPID.NAME)
    return str(v) if v is not None else None


# ------------------------------------------------------------------ geometry guards on the GDS


def _core(top: kdb.Cell) -> kdb.Region:
    ly = top.layout()
    return kdb.Region(top.begin_shapes_rec(ly.find_layer(*chipcfg.layer("WG")))).merged()


def _walk(cell: kdb.Cell, t: kdb.ICplxTrans | None = None, path: str = ""):
    """(path, cell, transformation to the top in database units) of every instance under `cell`."""
    t = t or kdb.ICplxTrans()
    for inst in cell.each_inst():
        tt = t * inst.cplx_trans
        p = f"{path}/{_inst_name(inst) or inst.cell.name}".lstrip("/")
        yield p, inst.cell, tt
        yield from _walk(inst.cell, tt, p)


def ring_length_guard(top: kdb.Cell) -> list[str]:
    from .cells.common import params

    ly = top.layout()
    w = float(params("waveguide")["width_um"])
    want = float(params("ring")["circumference_um"])
    out, n = [], 0
    for p in _core(top).each():
        if p.holes() != 1:
            continue
        n += 1
        L = kdb.Polygon(list(p.each_point_hull())).perimeter() * ly.dbu - math.pi * w
        if abs(L - want) > RING_TOL_UM:
            c = p.bbox().center()
            out.append(f"ring at ({c.x * ly.dbu:.0f}, {c.y * ly.dbu:.0f}) um drawn {L:.2f} um around, stated {want:.0f}")
    if n != RINGS:
        out.append(f"{n} rings in the core, expected {RINGS}")
    return out


def wgm_bends() -> dict[str, list[tuple[float, float, float, float]]]:
    """Whispering-gallery bends (centre x, y, start angle, sweep in degrees) of each ring cell, in cell coordinates, from
    the config (geo) alone."""
    from .blocks import geo

    g, r, c = geo.ring_geom(), geo.ring(), geo.cal()
    R, half = g["R"], g["half"]
    xd, xo, yb, ya = r["drop_x_um"], r["out_x_um"], g["yb"], g["ya"]
    ring = [b for lo in g["lo"] for b in ((half, lo + R, -90.0, 180.0), (-half, lo + R, 90.0, 180.0))]
    drop = [(xd - R, yb - R, 90.0, -90.0)]
    yl, y1, yu = 4.0, 4.0 + 4 * R + 4.0, 4.0 + 2 * R + 4.0
    return {
        "ring3_top": ring + drop + [(xo + R, yb + R, 270.0, -90.0)],
        "ring3": ring + drop + [(-half, yb + R, 270.0, -180.0), (xd - R, ya + R, 270.0, 90.0)],
        "cal_circuit": [(half, yl + R, -90.0, 180.0), (-half, yl + R, 90.0, 180.0),
                        (xd - R, y1 + R, 0.0, -90.0), (-half, y1 - R, 90.0, 180.0), (c["xe"] - R, yu - R, 90.0, -90.0),
                        (c["xw"] + R, -R, 90.0, 90.0), (c["xh"] - R, -R, 90.0, -90.0), (c["xh"] - R, c["yk"] + R, 0.0, -90.0)],
    }


def _route_bends(R: float) -> list[tuple[str, tuple[float, float, float, float]]]:
    """Bends at the corners of the whispering-gallery routes (chip coordinates) from their corner polylines."""
    from .blocks import plan

    out = []
    for r in plan.routes():
        if r.kind != "wgm" or len(r.pts) < 3:
            continue
        P = np.array(r.pts, float)
        for k in range(1, len(P) - 1):
            u = (P[k] - P[k - 1]) / np.linalg.norm(P[k] - P[k - 1])
            v = (P[k + 1] - P[k]) / np.linalg.norm(P[k + 1] - P[k])
            th = math.acos(max(-1.0, min(1.0, float(u @ v))))
            if th < 1e-6:
                continue
            s = 1.0 if u[0] * v[1] - u[1] * v[0] > 0 else -1.0
            q = P[k] - R * math.tan(th / 2) * u + R * s * np.array([-u[1], u[0]])
            a = P[k] - R * math.tan(th / 2) * u - q
            out.append((f"{r.id} corner {k}", (float(q[0]), float(q[1]), math.degrees(math.atan2(a[1], a[0])), s * math.degrees(th))))
    return out


def _sector(q, r0: float, r1: float, a0: float, sw: float, t0: float, t1: float, dbu: float,
            t: kdb.ICplxTrans | None = None) -> kdb.Region:
    """Annular sector r0-r1 about q over the fraction t0-t1 of the bend (um, cell coordinates), as a region of the top."""
    a = np.radians(a0 + sw * np.linspace(t0, t1, 64))
    pts = [kdb.DPoint(q[0] + r1 * math.cos(v), q[1] + r1 * math.sin(v)) for v in a]
    pts += [kdb.DPoint(q[0] + r0 * math.cos(v), q[1] + r0 * math.sin(v)) for v in a[::-1]]
    return kdb.Region(kdb.DPolygon(pts).to_itype(dbu)).transformed(t or kdb.ICplxTrans())


def wgm_guard(top: kdb.Cell) -> list[str]:
    from .cells.common import params

    ly = top.layout()
    dbu = ly.dbu
    core = _core(top)
    w, R = float(params("waveguide")["width_um"]), float(params("wgm")["radius_um"])
    bends: list[tuple[str, tuple[float, float, float, float], kdb.ICplxTrans]] = []
    table = wgm_bends()
    for path, cell, t in _walk(top):
        bends += [(f"{path} bend {k}", b, t) for k, b in enumerate(table.get(cell.name, []), start=1)]
    bends += [(n, b, kdb.ICplxTrans()) for n, b in _route_bends(R)]
    regs = [(name, _sector((x, y), R - 0.05, R + 0.05, a0, sw, 0.05, 0.95, dbu, t),
             _sector((x, y), R + w / 2 + 0.05, R + w / 2 + 1.0, a0, sw, 0.02, 0.98, dbu, t))
            for name, (x, y, a0, sw), t in bends]
    lines, walls = kdb.Region(), kdb.Region()
    for _, a, b in regs:
        lines += a
        walls += b
    off, over = lines - core, walls & core  # one boolean each; the bends at fault are found below
    if off.is_empty() and over.is_empty():
        return []
    out = []
    for name, line, wall in regs:
        miss, beyond = not line.interacting(off).is_empty(), not wall.interacting(over).is_empty()
        if miss or beyond:
            c = line.bbox().center()
            out.append(f"{name} near ({c.x * dbu:.1f}, {c.y * dbu:.1f}) um: " + ", ".join(
                m for m, f in (("centre line at R off the core", miss), ("core beyond the outer wall", beyond)) if f))
    return out


def gap_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    dbu = ly.dbu
    pieces = [kdb.Region(p) for p in _core(top).each()]
    d = round(2.0 / dbu)
    boxes = [p.bbox().enlarged(d, d) for p in pieces]
    found: dict[float, int] = {}
    out = []
    for i in range(len(pieces)):
        for j in range(i + 1, len(pieces)):
            if not boxes[i].overlaps(boxes[j]):
                continue
            eps = pieces[i].separation_check(pieces[j], d)
            if eps.is_empty():
                continue
            gmin = min(ep.distance() for ep in eps.each()) * dbu
            hit = next((g for g in GAPS if abs(gmin - g) <= GAP_TOL_UM), None)
            if hit is None:
                c = pieces[i].bbox().center()
                out.append(f"gap {gmin:.3f} um between core pieces near ({c.x * dbu:.0f}, {c.y * dbu:.0f}) um, not a stated gap")
            else:
                found[hit] = found.get(hit, 0) + 1
    for g, n in GAPS.items():
        if found.get(g, 0) != n:
            out.append(f"{found.get(g, 0)} couplers at {g} um, expected {n}")
    return out


def layer_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    dbu = ly.dbu
    act, po, m3 = (ly.find_layer(*chipcfg.layer(n)) for n in ("ACTIVE", "PADOPEN", "M3"))
    out = []
    allowed = kdb.Region()
    for name, (n, area) in ACTIVE_PIECES.items():
        own = kdb.Region()
        for _, cell, t in _walk(top):
            if cell.name == name:
                own += kdb.Region(cell.begin_shapes_rec(act)).transformed(t)
        k = sum(1 for p in own.merged().each() if abs(p.area() * dbu * dbu - area) <= 1.0)
        if k != n:
            out.append(f"{k} ACTIVE pieces of {area:.0f} um2 in the {name} cells, expected {n}")
        allowed += own
    stray = kdb.Region(top.begin_shapes_rec(act)).merged() - allowed.merged()
    if not stray.is_empty():
        c = stray.bbox().center()
        out.append(f"ACTIVE outside the SOA and photodiode cells near ({c.x * dbu:.0f}, {c.y * dbu:.0f}) um")
    pads = kdb.Region()
    for _, cell, t in _walk(top):
        if cell.name.startswith("pad_"):
            pads += kdb.Region(cell.begin_shapes_rec(m3)).transformed(t)
    stray = kdb.Region(top.begin_shapes_rec(po)).merged() - pads.merged()
    if not stray.is_empty():
        c = stray.bbox().center()
        out.append(f"PADOPEN outside the pad metal near ({c.x * dbu:.0f}, {c.y * dbu:.0f}) um")
    core, wg = _core(top), ly.find_layer(*chipcfg.layer("WG"))
    for path, cell, t in _walk(top):
        if cell.name != "soa":
            continue
        met = kdb.Region(cell.begin_shapes_rec(m3)).transformed(t)
        over = (met & core) - kdb.Region(cell.begin_shapes_rec(wg)).transformed(t)
        if not over.is_empty():
            c = over.bbox().center()
            out.append(f"SOA metal of {path} over another guide near ({c.x * dbu:.0f}, {c.y * dbu:.0f}) um, "
                       f"{over.area() * dbu * dbu:.0f} um2")
    return out


def track_guard(top: kdb.Cell) -> list[str]:
    import re

    from .cells.common import params

    ly = top.layout()
    dbu = ly.dbu
    w = float(params("waveguide")["width_um"])
    wg, m3 = ly.find_layer(*chipcfg.layer("WG")), ly.find_layer(*chipcfg.layer("M3"))
    owners: list[tuple[str, kdb.Region]] = []
    tracks: list[tuple[str, kdb.Region]] = []
    for inst in top.each_inst():
        nm = _inst_name(inst) or inst.cell.name
        if nm in ("guides", "io"):
            for sub in inst.cell.each_inst():
                r = kdb.Region(sub.cell.begin_shapes_rec(wg)).transformed(sub.cplx_trans).transformed(inst.cplx_trans)
                owners.append((_inst_name(sub) or sub.cell.name, r.merged()))
        elif nm == "metal":
            for sub in inst.cell.each_inst():
                sn = _inst_name(sub) or sub.cell.name
                if sn.startswith("ld_"):
                    r = kdb.Region(sub.cell.begin_shapes_rec(m3)).transformed(sub.cplx_trans).transformed(inst.cplx_trans)
                    tracks.append((sn[3:], r.merged()))
        else:
            r = kdb.Region(inst.cell.begin_shapes_rec(wg)).transformed(inst.cplx_trans)
            if not r.is_empty():
                owners.append((nm, r.merged()))
    out = []
    for tn, tr in tracks:
        for on, og in owners:
            if any(re.search(a, tn) and re.search(b, on) for a, b, _ in TRACK_OVER_GUIDE):
                continue
            for p in (tr & og).each():
                L = p.area() * dbu * dbu / w
                if L > CROSS_MAX_UM:
                    c = p.bbox().center()
                    out.append(f"track {tn} runs {L:.0f} um along {on} near ({c.x * dbu:.0f}, {c.y * dbu:.0f}) um")
    return out
