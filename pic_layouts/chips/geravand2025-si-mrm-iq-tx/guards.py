"""Build guards (called by build.py on every build, tested by negtests.py): what the layout checks do not see.

core_guard: the merged guide core has the expected pieces and closed loops, and no gap under MIN_GAP_NM. Finds a ring or a
loop that is cut open, a ring off its place (its stated gap is 200 nm on both sides) and a guide end that is cut.
radius_guard: no corner is drawn under 0.99 of the radius it asks for, except the ones listed with a reason in
config/cells.yaml `reduced_radii` (cells/euler.py reduces a radius without notice until the corner fits).
"""

from __future__ import annotations

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg

# 1 circuit (couplers, tunable couplers, arms, combiners, return guides, loop-free couplers) + 4 rings + 4 drop guides (spiral
# end, photodetector, loop) + 4 coupler loops (gratings 4-6, 9-10, 11-12, edge couplers 3-5) + 4 edge couplers with a free
# guide + 2 guides of the neighbouring circuit
CORE_PIECES = 1 + 4 + 4 + 4 + 4 + 2
# 4 rings + 4 loops behind the photodetectors + 3 tunable couplers (two guides between two couplers) + 2 interferometers
# (arms 1, 2 and arms 3, 4) + 1 around both
CORE_LOOPS = 4 + 4 + 3 + 2 + 1
MIN_GAP_NM = 195  # the smallest gap is the stated 200 nm beside the rings, less the 1 nm grid and the polygon steps
RADIUS_TOL = 0.99


def core_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    reg = kdb.Region(top.begin_shapes_rec(ly.find_layer(*chipcfg.layer("WG")))).merged()
    out = []
    n, h = reg.count(), sum(p.holes() for p in reg.each())
    if n != CORE_PIECES:
        out.append(f"merged core has {n} pieces, expected {CORE_PIECES}")
    if h != CORE_LOOPS:
        out.append(f"merged core has {h} closed loops, expected {CORE_LOOPS}")
    gaps = reg.space_check(round(MIN_GAP_NM / 1000 / ly.dbu), False, kdb.Region.Projection)
    if gaps.count():
        c = next(gaps.each()).bbox().center()
        out.append(f"{gaps.count()} core gaps under {MIN_GAP_NM} nm, first at ({c.x * ly.dbu:.2f}, {c.y * ly.dbu:.2f}) um")
    return out


def corner_table() -> list[tuple[str, list[float], list[float]]]:
    """(cell, radius asked for, radius drawn) per corner of every guide with corners, from the calls that draw them."""
    from .blocks import geo, optics
    from .cells import devices as dv
    from .cells import route
    from .cells.common import params

    rows = [(r.id, r.pts, r.r_max, r.ps) for r in optics.routes()]
    tc, drop = float(params("waveguide")["tc_radius_um"]), float(params("unit")["drop_radius_um"])
    rows += [(f"tc_{n}", p, [tc] * (len(p) - 2), [0.0] * (len(p) - 2)) for n, (_, _, p) in geo.tc_routes().items()]
    rows += [(f"mrm_{n}", p, [drop] * (len(p) - 2), None) for n, (_, _, p) in geo.mrm_routes().items()]
    rows += [(f"nb_{n}", *v) for n, v in optics.neighbour_lines().items()]
    p = dv.reflector_loop()
    rows.append(("refl_loop", p, [float(params("reflector")["radius_um"])] * (len(p) - 2), None))
    return [(n, list(r), route.drawn_radii(np.array(p), list(r), ps)) for n, p, r, ps in rows if len(p) > 2]


def radius_guard(table: list[tuple[str, list[float], list[float]]]) -> list[str]:
    from .cells.common import params

    listed, seen, out = params("reduced_radii"), set(), []
    for name, req, used in table:
        for k, (r, u) in enumerate(zip(req, used, strict=True), start=1):
            if u >= RADIUS_TOL * r:
                continue
            e = listed.get(name)
            seen.add(name)
            if e is None:
                out.append(f"{name}: corner {k} drawn at {u:.2f} um, asked for {r:.2f}, not listed in reduced_radii")
            elif u < float(e["min_um"]):
                out.append(f"{name}: corner {k} drawn at {u:.2f} um, under its listed {e['min_um']}")
    out += [f"{n}: listed in reduced_radii, but no corner is reduced" for n in listed if n not in seen]
    return out
