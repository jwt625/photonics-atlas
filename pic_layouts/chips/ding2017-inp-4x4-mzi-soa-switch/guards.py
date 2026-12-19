"""Build guards (called by build.py on every build, tested by negtests.py): what the layout checks do not see.

core_guard: the merged guide core is one piece with the expected number of closed loops and no gap under MIN_GAP_NM.
Finds a guide that is cut, a route joined to its neighbour, an arm cut open or a crossing replaced by two bends.
device_guard (on the GDS): every contact window (VIA1) lies inside both the metal under it (M1) and the gold over it
(M2) with VIA_ENCLOSURE_UM all round (the metal checks pass a window that only touches the edge of a pad), every SOA
active section lies under the gold foot of its L pad over at least SOA_GOLD_COVER of its area (the foot is 203-245 um
on the photograph, shorter than the stated 230 / 250 um section), and the transition markers are exactly the 64 drawn
pieces (two per SOA; a stray marker on a passive guide adds one, which the etch check accepts by its over_core reason).
"""

from __future__ import annotations

import klayout.db as kdb

from pic_layouts.harness import chipcfg

# one piece: the facets, the 16 interferometers, the routes and the 12 crossings are all joined (every 2 x 2 coupler
# joins its two inputs, every crossing its two guides)
CORE_PIECES = 1
# closed loops = faces of the guide graph (Euler: E - V + pieces). Nodes: 32 couplers, 12 crossings (4 in the blocks,
# 8 in the shuffle), 16 facet ends = 60. Edges: 32 arms, 8 input-facet routes, 8 output-facet routes, 8 direct routes
# between the stages of a block (r1, r4), 16 route pieces through the block crossings (r2, r3), 8 shuffle routes
# plus one more piece for each of their 16 crossing passages = 24; total 96. 96 - 60 + 1 = 37.
CORE_LOOPS = 37
MIN_GAP_NM = 1500  # the closest guides: the two ports of a 2 x 2 coupler, 4 um apart centre to centre (2 um gap)
VIA_ENCLOSURE_UM = 1.0
SOA_GOLD_COVER = 0.85  # drawn: 208 / 230 = 0.90 and 241 / 250 = 0.96
N_SOA = 32  # [paper: p.3 Fig. 2 caption] four blocks x eight SOAs
N_TRANS = 64  # two transitions per SOA [paper: p.3 Sec. III]


def core_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    reg = kdb.Region(top.begin_shapes_rec(ly.find_layer(*chipcfg.layer("WG")))).merged()
    out = []
    n, h = reg.count(), sum(p.holes() for p in reg.each())
    if n != CORE_PIECES:
        out.append(f"merged core has {n} pieces, expected {CORE_PIECES}")
    if h != CORE_LOOPS:
        out.append(f"merged core has {h} closed loops, expected {CORE_LOOPS}")
    # edge pairs meeting at 45 deg or more are ignored: the right-angle corners where a guide meets a coupler face
    gaps = reg.space_check(round(MIN_GAP_NM / 1000 / ly.dbu), False, kdb.Region.Projection, 45)
    if gaps.count():
        c = next(gaps.each()).bbox().center()
        out.append(f"{gaps.count()} core gaps under {MIN_GAP_NM} nm, first at ({c.x * ly.dbu:.2f}, {c.y * ly.dbu:.2f}) um")
    return out


def device_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    dbu = ly.dbu

    def reg(name: str) -> kdb.Region:
        return kdb.Region(top.begin_shapes_rec(ly.find_layer(*chipcfg.layer(name)))).merged()

    m1, m2, via, soa = reg("M1"), reg("M2"), reg("VIA1"), reg("SOA")
    out = []
    grown = via.sized(round(VIA_ENCLOSURE_UM / dbu))
    for name, metal in (("M1", m1), ("M2", m2)):
        bad = grown - metal
        if not bad.is_empty():
            q = next(bad.each()).bbox().center()
            out.append(f"{bad.count()} contact windows not inside {name} with {VIA_ENCLOSURE_UM} um margin, first near "
                       f"({q.x * dbu:.1f}, {q.y * dbu:.1f}) um")
    bare = [p for p in soa.each() if (kdb.Region(p) & m2).area() < SOA_GOLD_COVER * p.area()]
    if bare:
        q = bare[0].bbox().center()
        out.append(f"{len(bare)} SOA sections not under their gold contact (cover under {SOA_GOLD_COVER:.0%}), first near "
                   f"({q.x * dbu:.1f}, {q.y * dbu:.1f}) um")
    if (n := soa.count()) != N_SOA:
        out.append(f"{n} SOA sections drawn, expected {N_SOA}")
    if (n := reg("TRANS").count()) != N_TRANS:
        out.append(f"{n} transition pieces drawn, expected {N_TRANS}")
    return out
