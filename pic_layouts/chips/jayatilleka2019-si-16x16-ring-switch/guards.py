"""Build guards: what the layout checks do not see.

Where they run: build.py on every build (the build stops on a finding) and negtests.py (case g0 on the GDS under test,
`--gds PATH` for a published or edited file, then the broken copies). They are not part of `checks` or `lvs_export`:
a GDS edited after the build is guarded only by a negtests.py run on it.

core_guard: the merged guide core is one grid of 16 column and 16 row guides joined at the 256 crossings plus 256
separate rings: CORE_PIECES pieces and CORE_LOOPS closed loops (the 256 rings and the 15 x 15 meshes of the grid), no
gap under MIN_GAP_NM (the ring-bus gap), and every ring within COUPLE_NM of both its buses (2 x 256 coupling regions:
the add-drop function the routes of the paper need). Finds a ring cut open, a ring moved onto or away from its bus, a
cut guide.
heater_guard: every n-doped heater piece touches two highly doped contact regions (the disc inside its ring and the
region outside it) and every highly doped region carries a contact; a heater off its contacts conducts nothing. The
doped part of each ring is centred on the ring's north axis (within HEATER_TOL_UM), reaches the ring's north edge and
spans the stated 12.55 um arc (chord within HEATER_TOL_UM). Every highly doped region and contact lies on silicon
(slab or core): a contact needs silicon under it.
via_guard: every via lies inside both the lower metal and the pad metal (four under each pad, sixteen strip joints).
pad_metal_guard: pad metal over the guide core only inside the ground bus box (the cross-output guides run under it).
"""

from __future__ import annotations

import math

import klayout.db as kdb

from pic_layouts.harness import chipcfg

N = 16
CORE_PIECES = 1 + N * N
CORE_LOOPS = N * N + (N - 1) * (N - 1)
MIN_GAP_NM = 195  # the assumed 200 nm ring-bus gap, less the 1 nm grid and the polygon steps of the ring
COUPLE_NM = 205  # the assumed 200 nm ring-bus gap, plus the 1 nm grid and the polygon steps of the ring
HEATER_TOL_UM = 0.5
VIAS = 4 * N * N + N


def _reg(top: kdb.Cell, name: str) -> kdb.Region:
    ly = top.layout()
    li = ly.find_layer(*chipcfg.layer(name))
    if li is None:
        return kdb.Region()
    return kdb.Region(top.begin_shapes_rec(li)).merged()


def core_guard(top: kdb.Cell) -> list[str]:
    reg = _reg(top, "WG")
    out = []
    n, h = reg.count(), sum(p.holes() for p in reg.each())
    if n != CORE_PIECES:
        out.append(f"merged core has {n} pieces, expected {CORE_PIECES}")
    if h != CORE_LOOPS:
        out.append(f"merged core has {h} closed loops, expected {CORE_LOOPS}")
    dbu = top.layout().dbu
    gaps = reg.space_check(round(MIN_GAP_NM / 1000 / dbu), False, kdb.Region.Projection)
    if gaps.count():
        c = next(gaps.each()).bbox().center()
        out.append(f"{gaps.count()} core gaps under {MIN_GAP_NM} nm, first at ({c.x * dbu:.2f}, {c.y * dbu:.2f}) um")
    grid, rings = _grid_rings(reg)
    near = (rings.sized(round(COUPLE_NM / 1000 / dbu)) & grid).merged()
    if near.count() != 2 * N * N:
        out.append(f"{near.count()} ring-bus coupling regions within {COUPLE_NM} nm, expected {2 * N * N}")
    return out


def _grid_rings(core: kdb.Region) -> tuple[kdb.Region, kdb.Region]:
    """(grid, rings) of the merged core: the largest piece is the guide grid, the others are the rings."""
    pieces = sorted(core.each(), key=lambda p: p.area(), reverse=True)
    grid, rings = kdb.Region(), kdb.Region()
    if pieces:
        grid.insert(pieces[0])
    for p in pieces[1:]:
        rings.insert(p)
    return grid, rings


def heater_guard(top: kdb.Cell) -> list[str]:
    dope, npp, cont = _reg(top, "DOPE_N"), _reg(top, "NPP"), _reg(top, "CONT")
    dbu = top.layout().dbu
    out = []
    if dope.count() != N * N:
        out.append(f"{dope.count()} n-doped heater pieces, expected {N * N}")
    bad = [p for p in dope.each() if npp.interacting(kdb.Region(p)).count() != 2]
    if bad:
        c = bad[0].bbox().center()
        out.append(f"{len(bad)} heaters not between two contact regions, first at ({c.x * top.layout().dbu:.1f}, "
                   f"{c.y * top.layout().dbu:.1f}) um")
    nc = npp.count() - npp.interacting(cont).count()
    if nc:
        out.append(f"{nc} highly doped regions without a contact")
    si = _reg(top, "SLAB90") + _reg(top, "WG")
    for name, reg in (("highly doped region", npp), ("contact", cont)):
        off = (reg - si).merged()
        if not off.is_empty():
            c = next(off.each()).bbox().center()
            out.append(f"{off.count()} pieces of {name} off silicon, first at ({c.x * dbu:.1f}, {c.y * dbu:.1f}) um")
    out += _heater_position(top, dope)
    return out


def _heater_position(top: kdb.Cell, dope: kdb.Region) -> list[str]:
    """The doped part of each ring: centred on the ring's north axis, up to its north edge, the stated arc's chord."""
    from .cells.common import params

    dbu = top.layout().dbu
    h, r, w = params("heater"), float(params("ring")["radius"]), float(params("xsection")["wg_width"])
    chord = 2 * (r + w / 2) * math.sin(float(h["arc_length"]) / r / 2)
    _, rings = _grid_rings(_reg(top, "WG"))
    bad, first = 0, None
    for ring in rings.each():
        rb = ring.bbox()
        on = (dope & kdb.Region(ring)).bbox()
        if on.empty():
            dx, top_gap, dw = float("inf"), float("inf"), float("inf")
        else:
            dx = abs(on.center().x - rb.center().x) * dbu
            top_gap = abs(on.top - rb.top) * dbu
            dw = abs(on.width() * dbu - chord)
        if dx > HEATER_TOL_UM or top_gap > 0.01 or dw > HEATER_TOL_UM:
            bad += 1
            first = first or (rb.center().x * dbu, rb.center().y * dbu, dx, dw)
    if bad:
        x, y, dx, dw = first
        return [f"{bad} heaters off the ring's north axis or not the stated arc, first ring at ({x:.1f}, {y:.1f}) um: "
                f"centre off by {dx:.2f} um, chord off by {dw:.2f} um"]
    return []


def via_guard(top: kdb.Cell) -> list[str]:
    via, m1, m2 = _reg(top, "VIA1"), _reg(top, "M1"), _reg(top, "M2")
    out = []
    if via.count() != VIAS:
        out.append(f"{via.count()} vias, expected {VIAS}")
    for name, m in (("lower metal", m1), ("pad metal", m2)):
        loose = via - m
        if not loose.is_empty():
            c = next(loose.each()).bbox().center()
            out.append(f"via outside the {name} at ({c.x * top.layout().dbu:.1f}, {c.y * top.layout().dbu:.1f}) um")
    return out


def pad_metal_guard(top: kdb.Cell) -> list[str]:
    from .blocks.plan import plan

    dbu = top.layout().dbu
    over = _reg(top, "M2") & _reg(top, "WG")
    bus = kdb.Region(kdb.DBox(*plan().bus).to_itype(dbu))
    stray = (over - bus).merged()
    if stray.is_empty():
        return []
    c = next(stray.each()).bbox().center()
    return [f"{stray.count()} pieces of pad metal over the guide core outside the ground bus, first at "
            f"({c.x * dbu:.1f}, {c.y * dbu:.1f}) um"]


def all_guards(top: kdb.Cell) -> list[str]:
    return core_guard(top) + heater_guard(top) + via_guard(top) + pad_metal_guard(top)
