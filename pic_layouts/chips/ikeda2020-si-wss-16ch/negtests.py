"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a   shift block turns by 0.5 um                                -> ports (its seams to the rows no longer meet)
    b   delete bus link ch01_ch02_bu in row1                        -> ports (two C-DC bus ports unmated)
    c   move U-turn ch01_r_uw 1 um east                             -> wg (it overlaps the drop guide of ch01_cdc_u)
    d   checks with an 8 um bend minimum                            -> bends (every 7 um cell corner reported)
    e   2 deg kink in input route wg_i1                             -> bends (tangent break)
    h   M2 bridge between the own contact pads of ch01_hu and ch01_hl -> metal (SHORT between two heater nets)
    i   heater net label ch01_hu_w moved off its pad                -> metal (label not on metal)
    n   labels ch01_hu_w and ch01_hl_w swapped in row1              -> nets (consistent net swap)
    o   1 um slice cut across strip c1 between rows 1 and 2         -> nets (the row-2 and row-3 heater ends lose the
                                                                       strip's label)
    v   VIA1 removed from the shared heater cell                    -> metal (HEATER contact: no heater reaches M2)
    v1  VIA1 removed from the own (west) contact pad of ch01_hu only, through a copy of the heater cell for that one
        instance                                                    -> metal (HEATER contact: one end only)
    l   M2 bridge between the leads of ch08_hu and ch08_hl where they come down side by side above row 2
                                                                    -> metal (SHORT between two heater nets)
    m   1 um slice cut across the lead of ch01_hl between its turn and the top edge
                                                                    -> nets (the top part of the lead loses its net)
    m2  net label ch04_hu_w deleted (its island: the contact pad, the inner-guide segment and the rest of the lead
        followed through the column 3/4 gap and up the band beside strip 3)
                                                                    -> nets (the island carries no net name)
    p2  names wg_i1 and wg_i2 swapped in io, geometry kept          -> conn
    p4  MZ switch ch01_mz redrawn as two guides o2-o4, o1-o3 (ports kept) -> conn (kind rule: o2-o3 and o1-o4)
    p5  C-DC ch01_cdc_u redrawn as one guide o2-o3 plus o1-o4 joined by a bridge -> conn (kind rule: two separate cores)
    p6  FILL box over an arm of every MZ switch                     -> etch (COVER: a layer over the core undeclared)
    active  the shared MZ heater cell (HEATER) shifted 20 um south -> active (OFF-CORE: the 16 lower-arm heaters leave
            both arms; the 16 upper-arm ones still overlap a core, core: chip, and pass)

Run from the repository root:
    uv run python -m pic_layouts.chips.ikeda2020-si-wss-16ch.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import importlib
import math
import sys
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
PKG = "pic_layouts.chips.ikeda2020-si-wss-16ch"
KINK_DEG = 2.0


def _plan():
    chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.blocks.plan").plan()


def _tent(pts: np.ndarray, deg: float) -> np.ndarray:
    C = np.asarray(pts, float).copy()
    seg = np.hypot(*np.diff(C, axis=0).T)
    k = int(np.argmax(seg))
    a, b = C[k], C[k + 1]
    t = (b - a) / seg[k]
    m = 0.5 * (a + b) + np.array([-t[1], t[0]]) * 0.5 * seg[k] * math.tan(math.radians(deg / 2))
    return np.vstack([C[: k + 1], m, C[k + 1 :]])


def kink_i1(v: Variant) -> None:
    """Redraw the WG core of route cell rt_wg_i1 with a 2 deg tent in its longest straight."""
    common = importlib.import_module(f"{PKG}.cells.common")
    w = next(w for w in _plan().wires if w.id == "wg_i1")
    inv = v.inst("io", "wg_i1").dcplx_trans.inverted()
    pts = [inv * kdb.DPoint(float(x), float(y)) for x, y in _tent(w.pts, KINK_DEG)]
    c = v.cell("rt_wg_i1")
    li = v.layer("WG")
    c.shapes(li).clear()
    poly = common.path_polygon([(p.x, p.y) for p in pts], 0.45)
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def _own_pad(p, hid: str) -> tuple[float, float]:
    return next(xy for blk, name, xy in p.labels if name == f"{hid}_w")


def pad_bridge(v: Variant) -> None:
    p = _plan()
    (xa, ya), (_xb, yb) = _own_pad(p, "ch01_hu"), _own_pad(p, "ch01_hl")
    v.add_box("row1", "M2", (xa - 2.0, min(ya, yb), xa + 2.0, max(ya, yb)))


def cut_strip(v: Variant) -> None:
    p = _plan()
    d = p.devs["strip_c1"]
    x0, _, x1, _ = d.variant
    y = (chipcfg.active().image_size()[1] - 150.0) * chipcfg.active().um_per_px()  # between rows 1 and 2 (px 150)
    v.cut_metal("strip_m2_c1", "M2", (x0 - 1.0, y - 0.5, x1 + 1.0, y + 0.5))


def no_vias(v: Variant) -> None:
    v.cell("heater_mz").shapes(v.layer("VIA1")).clear()


def no_via_one_pad(v: Variant) -> None:
    """Give ch01_hu its own copy of the heater cell with the VIA1 bars of its west (own) contact pad removed."""
    inst = v.inst("row1", "ch01_hu")
    src = inst.cell
    new = v.layout.create_cell("heater_mz_negtest_ch01_hu")
    new.copy_tree(src)
    x0 = float(importlib.import_module(f"{PKG}.cells.common").params("heater")["pad_x"][0])
    sh = new.shapes(v.layer("VIA1"))
    for s in list(sh.each()):
        if abs(s.dbbox().center().x - x0) < 10.0:
            s.delete()
    inst.cell_index = new.cell_index()


def _lead_x(p, hid: str) -> float:
    return float(p.devs[f"lead_{hid}"].variant[1][1][0])  # x of the lead's top port e2


def lead_bridge(v: Variant) -> None:
    p = _plan()
    xa, xb = _lead_x(p, "ch08_hl"), _lead_x(p, "ch08_hu")
    y = (chipcfg.active().image_size()[1] - 150.0) * chipcfg.active().um_per_px()  # between rows 1 and 2 (px 150)
    v.add_box("row2", "M2", (xa, y - 2.0, xb, y + 2.0))


def cut_lead(v: Variant) -> None:
    p = _plan()
    x = _lead_x(p, "ch01_hl")
    y = (chipcfg.active().image_size()[1] - 60.0) * chipcfg.active().um_per_px()  # above row 1 (px 60)
    v.cut_metal("lead_m2_ch01_hl", "M2", (x - 15.0, y - 0.5, x + 15.0, y + 0.5))


def fill_over_arm(v: Variant) -> None:
    ce = importlib.import_module(f"{PKG}.cells.common").params("cell")
    xm = (float(ce["mz_west_x"]) + float(ce["mz_east_x"])) / 2
    y = float(ce["inner_dy"])
    v.add_box("mz_switch", "FILL", (xm - 2.0, y - 1.0, xm + 2.0, y + 1.0))


def cdc_bridge(v: Variant) -> None:
    """Join bus and drop guide of the shared C-DC cell of channel 1 with a WG box across the gap (one core)."""
    cell = v.inst("row1", "ch01_cdc_u").cell
    v.add_box(cell.name, "WG", (200.0, -0.6, 202.0, 0.0))


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift the contact / heater layer of the cell placed as parent/name by (dx, dy) um (every placement of that
    cell moves with it): the active check must report the metal off its guide."""
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "block turns shifted 0.5 um", lambda v: v.move("top", "turns", 0.5)),
    Case("b", "ports", "bus link ch01_ch02_bu deleted", lambda v: v.delete_instance("row1", "ch01_ch02_bu")),
    Case("c", "wg", "U-turn ch01_r_uw moved 1 um east", lambda v: v.move("row1", "ch01_r_uw", 1.0)),
    Case("d", "bends", "8 um bend minimum", None, extra=["--min-radius", "8"]),
    Case("e", "bends", f"{KINK_DEG:g} deg kink in wg_i1", kink_i1),
    Case("h", "metal", "M2 bridge between the own contact pads of ch01_hu and ch01_hl", pad_bridge),
    Case("i", "metal", "heater net label ch01_hu_w moved off its pad",
         lambda v: v.move_label("row1", "^ch01_hu_w$", 0.0, 0.0)),
    Case("n", "nets", "labels ch01_hu_w and ch01_hl_w swapped",
         lambda v: v.swap_labels("row1", "ch01_hu_w", "ch01_hl_w")),
    Case("o", "nets", "1 um slice cut across strip c1 between rows 1 and 2", cut_strip),
    Case("v", "metal", "VIA1 removed from the shared heater cell", no_vias),
    Case("v1", "metal", "VIA1 removed from the west contact pad of ch01_hu only", no_via_one_pad),
    Case("l", "metal", "M2 bridge between the leads of ch08_hu and ch08_hl above row 2", lead_bridge),
    Case("m", "nets", "1 um slice cut across the lead of ch01_hl above row 1", cut_lead),
    Case("m2", "nets", "net label ch04_hu_w deleted (lead rest beside strip 3)",
         lambda v: v.delete_label("row1", "^ch04_hu_w$")),
    Case("p2", "conn", "names wg_i1 and wg_i2 swapped, geometry kept", lambda v: v.swap_names("io", "wg_i1", "wg_i2")),
    Case("p4", "conn", "MZ switch ch01_mz redrawn as two guides o2-o4 and o1-o3, ports kept",
         lambda v: v.rewire("row1", "ch01_mz", [("o2", "o4"), ("o1", "o3")], width=0.45)),
    Case("p5", "conn", "bus and drop guide of the channel-1 C-DC cell joined by a WG bridge", cdc_bridge),
    Case("p6", "etch", "FILL box over the upper arm of every MZ switch", fill_over_arm),
    Case("active", "active", "MZ heater cell shifted 20 um south: the 16 lower-arm heaters leave both arms",
         shift_device("row1", "ch01_hl", "HEATER", 0.0, -20.0)),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
