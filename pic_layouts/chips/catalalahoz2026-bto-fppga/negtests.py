"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a   unit cell 25 moved 0.5 um north                            -> ports (its four guide ends and contacts unmated)
    b   guide of optical port 1 deleted                            -> optical (a cell end of the mesh ends in no core;
        the block cell still exports the lost port, so the port-mating class does not see it)
    b2  first guide between two cells deleted                      -> optical (two cell ends end in no core)
    b3  arm bend sb_nw deleted from the shared unit cell           -> ports (the arm breaks between coupler and shifter)
    c   core box across port guide 1 and its neighbour             -> wg (overlap)
    d   checks with a 13 um bend minimum                           -> bends (the 12 um turns reported)
    e   2 deg kink in the longest straight of port guide 1         -> bends (tangent break)
    h   M2 bridge between two neighbour leads of one bundle        -> metal (SHORT between two phase-shifter nets)
    h2  M1 bridge across the slot between side and centre electrode of the shared phase shifter
                                                                   -> metal (SHORT between every drive net and ground)
    i   drive label n of the unit cell moved off its contact       -> metal (label not on metal)
    n   labels n and s swapped in the unit cell                    -> nets (consistent net swap)
    m   1 um slice cut across a lead that ends on a drawn pad      -> nets (the pad end loses its net)
    g   1 um slice cut across ground strip 8                       -> nets (cells on one side lose the ground net)
    v   VIA1 removed from the shared phase shifter                 -> nets (the lead no longer reaches the electrode)
    v2  VIA2 removed under the strips (centre electrode cell)      -> nets (no cell reaches its ground strip)
    p2  names of two guides between cells swapped, geometry kept   -> conn
    p4  coupler mmi_w of the shared cell redrawn as two separate guides, ports kept -> conn (kind rule: one core piece)
    p5  WG bridge between the two arms of the shared unit cell     -> wg (both arms already
        share their couplers, so only the overlap class can see it)
    active   side electrodes (M1) of the phase shifter shifted 40 um off their guide -> active
    active2  centre electrode (M1) shifted 60 um                   -> active

Run from the repository root:
    uv run python -m pic_layouts.chips.catalalahoz2026-bto-fppga.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import importlib
import math
import sys
from functools import lru_cache
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
PKG = "pic_layouts.chips.catalalahoz2026-bto-fppga"
KINK_DEG = 2.0
PORT = "pg_01"


@lru_cache(maxsize=1)
def _plan():
    chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.blocks.plan").plan()


def _wire(wid: str):
    return next(w for w in _plan().wires if w.id == wid)


def _longest(pts) -> tuple[int, np.ndarray, np.ndarray]:
    C = np.asarray(pts, float)
    k = int(np.argmax(np.hypot(*np.diff(C, axis=0).T)))
    return k, C[k], C[k + 1]


def kink(v: Variant) -> None:
    """Redraw the core of port guide 1 with a 2 deg tent in its longest straight."""
    common = importlib.import_module(f"{PKG}.cells.common")
    w = _wire(PORT)
    k, a, b = _longest(w.pts)
    seg = float(np.hypot(*(b - a)))
    t = (b - a) / seg
    m = 0.5 * (a + b) + np.array([-t[1], t[0]]) * 0.5 * seg * math.tan(math.radians(KINK_DEG / 2))
    C = np.asarray(w.pts, float)
    inst = v.inst("ports", PORT)
    inv = inst.dcplx_trans.inverted()
    pts = [inv * kdb.DPoint(float(x), float(y)) for x, y in np.vstack([C[: k + 1], m, C[k + 1 :]])]
    li = v.layer("WG")
    c = inst.cell
    c.shapes(li).clear()
    poly = common.path_polygon([(p.x, p.y) for p in pts], float(common.params("xsection")["width"]))
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def _port_xy(wid: str) -> tuple[float, float]:
    x, y = np.asarray(_wire(wid).pts, float)[-1]
    return (float(x), float(y)) if y < 5 else tuple(float(q) for q in np.asarray(_wire(wid).pts, float)[0])


def wg_bridge(v: Variant) -> None:
    """Core box across port guide 1 and the port guide nearest to it at the bottom edge of the picture."""
    x0, _ = _port_xy(PORT)
    x1 = min(
        (_port_xy(w.id)[0] for w in _plan().wires if w.block == "ports" and w.id != PORT), key=lambda x: abs(x - x0)
    )
    v.add_box("ports", "WG", (min(x0, x1), 8.0, max(x0, x1), 8.5))


def _vertical(ld) -> tuple[float, float, float]:
    """x, y0, y1 of the longest vertical segment of a lead."""
    best = max(
        ((a, b) for a, b in zip(ld.pts, ld.pts[1:], strict=False) if abs(a[0] - b[0]) < 1e-6),
        key=lambda s: abs(s[0][1] - s[1][1]),
    )
    return best[0][0], min(best[0][1], best[1][1]), max(best[0][1], best[1][1])


def lead_bridge(v: Variant) -> None:
    """M2 box between the two closest vertical leads that run side by side."""
    segs = []
    for ld in _plan().leads:
        try:
            segs.append(_vertical(ld))
        except ValueError:
            continue
    cand = []
    for i, (xa, a0, a1) in enumerate(segs):
        for xb, b0, b1 in segs[i + 1 :]:
            lo, hi = max(a0, b0), min(a1, b1)
            if hi - lo > 30 and abs(xa - xb) > 1:
                cand.append((abs(xa - xb), min(xa, xb), max(xa, xb), (lo + hi) / 2))
    _, x0, x1, y = min(cand)
    v.add_box("metal", "M2", (x0, y - 2.0, x1, y + 2.0))


def slot_bridge(v: Variant) -> None:
    """M1 box over the guide of the shared phase shifter, from the side electrode to the centre electrode."""
    v.add_box("ps", "M1", (-2.0, -6.0, 2.0, 6.0))


def cut_pad_lead(v: Variant) -> None:
    """1 um slice across the longest segment of a lead that ends on a drawn pad."""
    p = _plan()
    ld = next(x for x in p.leads if x.id == "ld_u51_n")
    _, a, b = _longest(ld.pts)
    m = (a + b) / 2
    box = (
        (m[0] - 0.5, m[1] - 8, m[0] + 0.5, m[1] + 8)
        if abs(a[1] - b[1]) < 1e-6
        else (m[0] - 8, m[1] - 0.5, m[0] + 8, m[1] + 0.5)
    )
    v.cut_metal(ld.id, "M2", box)


def cut_strip(v: Variant) -> None:
    s = next(x for x in _plan().strips if x.id == "strip_8")
    x0, y0, x1, y1 = s.box
    y = (y0 + y1) / 2
    v.cut_metal("strip_8", "M3", (x0 - 1, y - 0.5, x1 + 1, y + 0.5))


def clear(cell: str, layer: str):
    def edit(v: Variant) -> None:
        v.cell(cell).shapes(v.layer(layer)).clear()

    return edit


def _links() -> list[str]:
    return [w.id for w in _plan().wires if w.block == "links"]


def two_bars(v: Variant) -> None:
    v.rewire("puc", "mmi_w", [("o2", "o3"), ("o1", "o4")], width=0.5)


def arm_bridge(v: Variant) -> None:
    """WG box between the two arm guides at the middle of the unit cell."""
    chipcfg.use(CHIP)
    y = float(importlib.import_module(f"{PKG}.cells.common").params("arm")["y"])
    v.add_box("puc", "WG", (-0.25, -y, 0.25, y))


CASES = [
    Case("a", "ports", "unit cell 25 moved 0.5 um", lambda v: v.move("top", "u25", 0.0, 0.5)),
    Case("b", "optical", "guide of optical port 1 deleted", lambda v: v.delete_instance("ports", PORT)),
    Case("b2", "optical", "guide between two cells deleted", lambda v: v.delete_instance("links", _links()[0])),
    Case("b3", "ports", "arm bend sb_nw deleted from the unit cell", lambda v: v.delete_instance("puc", "sb_nw")),
    Case("c", "wg", "core box across two port guides", wg_bridge),
    Case("d", "bends", "13 um bend minimum", None, extra=["--min-radius", "13"]),
    Case("e", "bends", f"{KINK_DEG:g} deg kink in the guide of port 1", kink),
    Case("h", "metal", "M2 bridge between two leads of one bundle", lead_bridge),
    Case("h2", "metal", "M1 bridge across the electrode slot", slot_bridge),
    Case("i", "metal", "drive label n moved off its contact", lambda v: v.move_label("puc", "^n$", 0.0, 300.0)),
    Case("n", "nets", "labels n and s swapped in the unit cell", lambda v: v.swap_labels("puc", "n", "s")),
    Case("m", "nets", "1 um slice cut across the lead of cell 51, upper arm", cut_pad_lead),
    Case("g", "nets", "1 um slice cut across ground strip 8", cut_strip),
    Case("v", "nets", "VIA1 removed from the phase shifter", clear("ps", "VIA1")),
    Case("v2", "nets", "VIA2 removed from the centre electrode tail", clear("com", "VIA2")),
    Case(
        "p2",
        "conn",
        "names of two guides between cells swapped",
        lambda v: v.swap_names("links", _links()[0], _links()[30]),
    ),
    Case("p4", "conn", "coupler mmi_w redrawn as two separate guides", two_bars),
    Case("p5", "wg", "core bridge between the two arms of the unit cell", arm_bridge),
    Case("active", "active", "side electrodes shifted 40 um", lambda v: v.shift_layer("ps", "M1", 0.0, 40.0)),
    Case("active2", "active", "centre electrode shifted 60 um", lambda v: v.shift_layer("com", "M1", 0.0, 60.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
