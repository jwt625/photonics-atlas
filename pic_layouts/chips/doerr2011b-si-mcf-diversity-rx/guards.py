"""Build guards (called by build.py on every build, tested by negtests.py): what the layout checks do not see.

core_guard: the merged guide core has the expected pieces and closed loops and no gap under MIN_GAP_NM. Finds a guide
that is cut or joined to its neighbour, an arm that is cut open and a lane that does not reach its photodiode.
radius_guard: no corner is drawn under 0.99 of the radius it asks for (cells/euler.py reduces a radius without notice
until the corner fits).
heater_guard: every heater-end via lies inside the metal over it (the return bar or the round lead tip) with at least
VIA_MARGIN_UM to its edge; the metal checks pass a via that only touches the edge of the bar.
device_guard (on the GDS): each heater runs centred on its arm (the active check passes a curved heater moved a few um
off its arm, because it still crosses the sloped parts), each heater-end via lies on its heater with VIA_ENCLOSURE_UM all
round, and the germanium of the photodiode lies on the silicon body with GE_MARGIN_UM all round.
"""

from __future__ import annotations

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg

# seven pieces: each core's grating guide with its two demultiplexers, four lane guides and two photodiodes (the 11 um
# grating guides are 1.4 um apart, so the cores stay separate pieces)
CORE_PIECES = 7
# per core: the two arms of each demultiplexer (2), the loop grating -> left demultiplexer -> photodiode 2k - 1 -> right
# demultiplexer -> grating (1), and the loop through photodiode 2k (1)
CORE_LOOPS = 7 * 4
MIN_GAP_NM = 1000  # the closest guides: the stated 1.4 um gap of the grating stack, and the two coupler outputs, 1.7 um apart at their taper ends
RADIUS_TOL = 0.99
VIA_MARGIN_UM = 2.0
CENTRE_UM = 1.0  # heater centre line within this of the arm centre line
CENTRE_FRAC = 0.95  # over at least this share of the heater span
VIA_ENCLOSURE_UM = 1.0
GE_MARGIN_UM = 1.0


def core_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    reg = kdb.Region(top.begin_shapes_rec(ly.find_layer(*chipcfg.layer("WG")))).merged()
    out = []
    n, h = reg.count(), sum(p.holes() for p in reg.each())
    if n != CORE_PIECES:
        out.append(f"merged core has {n} pieces, expected {CORE_PIECES}")
    if h != CORE_LOOPS:
        out.append(f"merged core has {h} closed loops, expected {CORE_LOOPS}")
    # edge pairs meeting at 45 deg or more are ignored: the near-right-angle corners where a taper meets its coupler face
    gaps = reg.space_check(round(MIN_GAP_NM / 1000 / ly.dbu), False, kdb.Region.Projection, 45)
    if gaps.count():
        c = next(gaps.each()).bbox().center()
        out.append(f"{gaps.count()} core gaps under {MIN_GAP_NM} nm, first at ({c.x * ly.dbu:.2f}, {c.y * ly.dbu:.2f}) um")
    return out


def corner_table() -> list[tuple[str, list[float], list[float]]]:
    """(route, radius asked for, radius drawn) per corner of every route with corners."""
    from .blocks import optics

    rows = []
    for r in optics.routes():
        _, used, _ = optics.centre(r)
        rows.append((r.id, list(r.r), list(used)))
    return rows


def radius_guard(table: list[tuple[str, list[float], list[float]]]) -> list[str]:
    out = []
    for name, req, used in table:
        for k, (r, u) in enumerate(zip(req, used, strict=True), start=1):
            if u < RADIUS_TOL * r:
                out.append(f"{name}: corner {k} drawn at {u:.2f} um, asked for {r:.2f}")
    return out


def heater_guard(ends: dict[str, np.ndarray] | None = None) -> list[str]:
    """ends: {"<pol><k>_e1" / "_e2": point} to test (default: the drawn heater ends)."""
    from .blocks import elec, geo
    from .cells.common import params

    lp, hp = params("lead"), params("heater")
    v = float(hp["via_um"]) / 2 * np.sqrt(2)  # half diagonal of the via
    out = []
    for pol in geo.POLS:
        for k in geo.KS:
            e1 = ends[f"{pol}{k}_e1"] if ends else elec.heater_end(pol, k, "e1")
            e2 = ends[f"{pol}{k}_e2"] if ends else elec.heater_end(pol, k, "e2")
            room = float(lp["bar_um"]) / 2 - geo.bar_distance(pol, e1) - v
            if room < VIA_MARGIN_UM:
                out.append(f"{pol}{k}: return-side heater via {room:.1f} um inside the bar edge (needs {VIA_MARGIN_UM})")
            room = float(lp["width_um"]) / 2 - float(np.hypot(*(e2 - elec.heater_end(pol, k, "e2")))) - v
            if room < VIA_MARGIN_UM:
                out.append(f"{pol}{k}: lead-side heater via {room:.1f} um inside the lead tip (needs {VIA_MARGIN_UM})")
    return out


def centre_share(heat: kdb.Region, core: kdb.Region, vias: kdb.Region, hw: float, wg: float, dbu: float) -> float:
    """Share of the heater span (between its two end vias, less a heater half-width at each end) on which the heater
    centre line lies within CENTRE_UM of the arm centre line. Read without the contact tabs: a heater of half-width hw
    centred within CENTRE_UM covers the arm centre line +-(hw - CENTRE_UM), so the arm core of that span is grown by
    (hw - CENTRE_UM - wg / 2) and every part of it the heater leaves uncovered marks the columns where the centre is off;
    the share is 1 - (x extent of those parts) / (x extent of the span)."""
    xs = sorted(p.bbox().center().x for p in vias.each())
    if len(xs) != 2:
        return 0.0
    x0, x1 = xs[0] + round(hw / dbu), xs[1] - round(hw / dbu)
    big = 10**9
    win = kdb.Region(kdb.Box(x0, -big, x1, big))
    band = (core & win).sized(round((hw - CENTRE_UM - wg / 2) / dbu)) & win
    miss = (band - heat).sized(-10).sized(10)  # 10 nm opening: grid slivers along the heater edge are not misses
    spans = sorted((p.bbox().left, p.bbox().right) for p in miss.each())
    off, end = 0, x0
    for a, b in spans:
        a = max(a, end)
        if b > a:
            off, end = off + b - a, b
    return 1.0 - off / (x1 - x0)


def device_guard(top: kdb.Cell) -> list[str]:
    """Heater centring, heater-end via enclosure and germanium-on-body, read from the drawn cells of the layout."""
    from .cells.common import params

    ly = top.layout()
    dbu = ly.dbu
    li = {n: ly.find_layer(*chipcfg.layer(n)) for n in ("WG", "HEATER", "VIA1", "GE")}
    hp, wg = params("heater"), float(params("waveguide")["width_um"])
    hw = float(hp["width_um"]) / 2
    out = []
    for pol in ("te", "tm"):
        name = f"phase_shifter_{pol}"
        c = ly.cell(name)
        if c is None:
            out.append(f"{name}: cell missing")
            continue
        heat = kdb.Region(c.begin_shapes_rec(li["HEATER"])).merged()
        core = kdb.Region(c.begin_shapes_rec(li["WG"])).merged()
        share = centre_share(heat, core, kdb.Region(c.begin_shapes_rec(li["VIA1"])).merged(), hw, wg, dbu)
        if share < CENTRE_FRAC:
            out.append(f"{name}: heater centre within {CENTRE_UM} um of the arm on {share:.0%} of its span "
                       f"(needs {CENTRE_FRAC:.0%})")
        vias = kdb.Region(c.begin_shapes_rec(li["VIA1"])).merged()
        if (nv := sum(1 for _ in vias.each())) != 2:
            out.append(f"{name}: {nv} heater-end vias, expected 2")
        bad = vias.sized(round(VIA_ENCLOSURE_UM / dbu)) - heat
        if not bad.is_empty():
            q = bad.bbox().center()
            out.append(f"{name}: heater-end via not on its heater with {VIA_ENCLOSURE_UM} um margin near "
                       f"({q.x * dbu:.1f}, {q.y * dbu:.1f}) um in the cell")
    c = ly.cell("photodiode")
    if c is None:
        return [*out, "photodiode: cell missing"]
    bx, by = (float(v) / 2 for v in params("photodiode")["body_um"])
    body = kdb.Region(kdb.DBox(-bx, -by, bx, by).to_itype(dbu))
    ge = kdb.Region(c.begin_shapes_rec(li["GE"])).merged()
    if ge.is_empty():
        out.append("photodiode: no germanium")
    elif not (ge.sized(round(GE_MARGIN_UM / dbu)) - body).is_empty():
        b = ge.bbox()
        out.append(f"photodiode: germanium ({b.left * dbu:.1f}, {b.bottom * dbu:.1f}, {b.right * dbu:.1f}, "
                   f"{b.top * dbu:.1f}) um not on the silicon body with {GE_MARGIN_UM} um margin")
    return out
