"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail. Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/, removed when every case is
caught; logs stay).

    a  block bankB shifted 0.5 um                 -> ports (feed, loop and heater-trace seams unmated)
    b  route L1_top_a deleted                     -> ports (delay arm of de-interleaver stage 1 open)
    c  second copy of busA3 0.3 um up             -> wg (overlap)
    d  2 um gap cut across busA3                  -> optical
    e  checks with a 600 um bend minimum          -> bends
    f  busA3 rebuilt with a 4 deg kink            -> bends
    g  busA3 rebuilt with a 2 deg kink            -> bends (just above the 1.2 deg limit)
    h  de_tap_out rebuilt with 2.5 um corners     -> bends (below the 3.4 um minimum)
    i  M3 box 0.3 um from pad t6                  -> metal (spacing)
    j  2 um gap across trace tr_modB1_ht1         -> metal (net split)
    k  M3 bridge between pads t6 and t7           -> metal (short)
    l  pad-end labels of two heater nets swapped  -> metal (each trace carries both names)
    m  trace tr_modD3_ht1 deleted                 -> metal (net split)
    n  VIA1 removed from the modulator cell       -> metal (heater without contacts)
    o  pad-end vias of a lower-metal trace removed -> metal (trace cut from its pad)
    p  strap between pads 28 and 29 deleted       -> metal (pad 28 left alone on its net)
    q  heater nets C5_ht1 / C6_ht1 swapped at both ends -> nets (consistent swap)
    r  names busA3 and busA4 swapped, geometry kept -> conn
    s  crossing 1 redrawn as a bar (o1 to o4, o2 to o3) -> conn
    t  phase-shifter heater shifted 20 um off its guide (all 12) -> active
    u  modulator heater shifted 20 um west (all modulators with traces) -> active
    v  modulator silicon contacts shifted 20 um up -> active
    w  one heater-lead via of modulator C3 (no d.c. traces) removed -> metal
    x  heater deleted from the modulator cell     -> active
    y  one large fill square joined by vias to the two traces under it -> metal (short)
    z  upper heater-lead via of modulator C3 removed -> metal
Ports for the rebuilt routes are read from the GDS given by --gds (default outputs/layout.gds).
Run from the repository root:
    uv run python -m pic_layouts.chips.rizzo2023-kerr-dwdm-tx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import argparse
import importlib
import math
import sys
from functools import cache
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import checks as ck
from pic_layouts.harness import chipcfg
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
GDS = CHIP / "outputs" / "layout.gds"
PKG = "pic_layouts.chips.rizzo2023-kerr-dwdm-tx"
W = 0.48


@cache
def _gds() -> Path:
    """The GDS under test: --gds from the command line, else the chip's built layout."""
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--gds", type=Path)
    a, _ = ap.parse_known_args()
    return a.gds or GDS


@cache
def _ports(cell: str) -> dict[str, np.ndarray]:
    chipcfg.use(CHIP)
    kc = ck.load(_gds()).kcl[cell]
    return {p.name: np.array(p.center, float) * kc.kcl.dbu for p in kc.ports}


def _set_wg(v: Variant, cell: str, C: np.ndarray) -> None:
    sh = v.cell(cell).shapes(v.layer("WG"))
    for s in [s for s in sh.each() if not s.is_text()]:
        s.delete()
    path = kdb.DPath([kdb.DPoint(*q) for q in C], W, 0, 0)
    sh.insert(kdb.Region(path.polygon().to_itype(v.dbu)))


def kinked_straight(cell: str, deg: float):
    """A straight route rebuilt from its ports with the part past 80 % turned by `deg`: one tangent break."""

    def f(v: Variant) -> None:
        P = _ports(cell)
        a, b = P["o1"], P["o2"]
        k = a + 0.8 * (b - a)
        n = float(np.hypot(*(b - k)))
        u = (b - a) / np.hypot(*(b - a))
        t = math.radians(deg)
        R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        _set_wg(v, cell, np.array([a, k, k + n * (R @ u)]))

    return f


def tight_line(v: Variant) -> None:
    """The tap line of the de-interleaver rebuilt with 2.5 um Euler corners."""
    eul = importlib.import_module(f"{PKG}.cells.euler")
    plan = importlib.import_module(f"{PKG}.blocks.plan")
    P = _ports("de_tap_out")
    a, b = P["o1"], P["o2"]
    x = plan.X(plan.raw()["arms"]["deint"]["tap_line_x"])
    _set_wg(v, "de_tap_out", eul.smooth(np.array([a, [x, a[1]], [x, b[1]], b]), [2.5, 2.5]))


def bus_copy(v: Variant) -> None:
    i = v.inst("bankA", "busA3")
    v.cell("bankA").insert(kdb.DCellInstArray(i.cell_index, kdb.DTrans(0.0, 0.3)))


def cut_bus(v: Variant) -> None:
    bb = kdb.Region(v.cell("busA3").shapes(v.layer("WG"))).bbox().to_dtype(v.dbu)
    x = (bb.left + bb.right) / 2
    v.cut_metal("busA3", "WG", (x - 1.0, bb.bottom - 1.0, x + 1.0, bb.top + 1.0))


def _trace(name: str):
    chipcfg.use(CHIP)
    dc = importlib.import_module(f"{PKG}.blocks.dc")
    return next(t for t in dc.traces() if t.name == name)


def trace_cut(name: str):
    """Cut a 2 um gap across the middle of the trace's longest segment."""

    def f(v: Variant) -> None:
        pts = [np.asarray(p, float) for p in _trace(name).pts]
        k = int(np.argmax([np.hypot(*(q - p)) for p, q in zip(pts, pts[1:], strict=False)]))
        m = (pts[k] + pts[k + 1]) / 2
        vert = abs(pts[k + 1][0] - pts[k][0]) < 1e-6
        box = (m[0] - 5, m[1] - 1, m[0] + 5, m[1] + 1) if vert else (m[0] - 1, m[1] - 5, m[0] + 1, m[1] + 5)
        v.cut_metal(name, "M3", box)

    return f


def _pad_box(v: Variant, pid: str) -> kdb.DBox:
    return v.inst("dc", pid).dbbox()


def pad_spacing(v: Variant) -> None:
    bb = _pad_box(v, "dcpad_t6")
    y = (bb.bottom + bb.top) / 2
    v.add_box("dc", "M3", (bb.left - 5.3, y - 2.0, bb.left - 0.3, y + 2.0))


def pad_short(v: Variant) -> None:
    a, b = _pad_box(v, "dcpad_t6"), _pad_box(v, "dcpad_t7")
    y = (a.bottom + a.top) / 2
    v.add_box("dc", "M3", (a.right - 1.0, y - 2.0, b.left + 1.0, y + 2.0))


def swap_pad_end(a: str, b: str):
    """Swap the names of the pad-end labels of two heater nets (the device-end labels keep theirs)."""

    def f(v: Variant) -> None:
        pa, pb = _trace(f"tr_{a}").pts[0], _trace(f"tr_{b}").pts[0]
        sa = min(v._texts("dc", rf"^{a}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pa))
        sb = min(v._texts("dc", rf"^{b}$", "NET_LABEL"), key=lambda t: math.dist((t.dtext.x, t.dtext.y), pb))
        ta, tb = sa.dtext, sb.dtext
        ta.string, tb.string = b, a
        sa.dtext, sb.dtext = ta, tb

    return f


def clear_layer(parent: str, name: str, layer: str):
    """Delete every shape of a layer from the cell placed as parent/name."""

    def f(v: Variant) -> None:
        sh = v.layout.cell(v.inst(parent, name).cell_index).shapes(v.layer(layer))
        if not sum(1 for _ in sh.each()):
            raise ValueError(f"{parent}/{name} has no {layer} shapes")
        sh.clear()

    return f


def shift_device(parent: str, name: str, layer: str, dx: float, dy: float):
    """Shift one layer of the cell placed as parent/name (every placement of that cell moves with it)."""

    def f(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)

    return f


def drop_via(parent: str, name: str, layer: str, at_px: tuple[float, float]):
    """Delete the one via of a modulator cell nearest to a close-up position."""

    def f(v: Variant) -> None:
        chipcfg.use(CHIP)
        q = importlib.import_module(f"{PKG}.cells.devices").mod_px().p(at_px)
        sh = v.layout.cell(v.inst(parent, name).cell_index).shapes(v.layer(layer))
        s = min(sh.each(), key=lambda s: math.dist((s.dbbox().center().x, s.dbbox().center().y), q))
        if math.dist((s.dbbox().center().x, s.dbbox().center().y), q) > 0.3:
            raise ValueError(f"no {layer} at {at_px} in {parent}/{name}")
        s.delete()

    return f


def fill_bridge(a: str, b: str):
    """Join a large fill square to the rows of two traces that run under it (one via on each)."""

    def f(v: Variant) -> None:
        row = []
        for n in (a, b):
            pts = [np.asarray(p, float) for p in _trace(n).pts]
            k = max((i for i in range(len(pts) - 1) if abs(pts[i][1] - pts[i + 1][1]) < 1e-6), key=lambda i: abs(pts[i + 1][0] - pts[i][0]))
            row.append((pts[k][1], *sorted((pts[k][0], pts[k + 1][0]))))
        plan, dev = (importlib.import_module(f"{PKG}.{m}") for m in ("blocks.plan", "cells.common"))
        h, reach = dev.params("fill")["size_um"] / 2 - 0.6, dev.params("trace")["width_um"] / 2 - 0.6
        x0, x1 = max(r[1] for r in row) + h, min(r[2] for r in row) - h
        for yp, xs in chipcfg.active().load("fill.yaml")["rows"].items():
            for xp in xs:
                x, y = plan.P(xp, yp)
                at = [min(max(r[0], y - h), y + h) for r in row]  # inside the square, as near the trace centre as it goes
                if x0 < x < x1 and all(abs(q - r[0]) < reach for q, r in zip(at, row, strict=True)):
                    for q in at:
                        v.add_box(v.top(), "VIA3", (x - 0.5, q - 0.5, x + 0.5, q + 0.5))
                    return
        raise ValueError(f"no large square over both {a} and {b}")

    return f


CASES = [
    Case("a", "ports", "block bankB shifted 0.5 um", lambda v: v.move("top", "bankB", 0.5)),
    Case("b", "ports", "route L1_top_a deleted", lambda v: v.delete_instance("rmzi_L1", "L1_top_a")),
    Case("c", "wg", "second copy of busA3 0.3 um up", bus_copy),
    Case("d", "optical", "2 um gap cut across busA3", cut_bus),
    Case("e", "bends", "600 um bend minimum", None, extra=["--min-radius", "600"]),
    Case("f", "bends", "busA3 rebuilt with a 4 deg kink", kinked_straight("busA3", 4.0)),
    Case("g", "bends", "busA3 rebuilt with a 2 deg kink", kinked_straight("busA3", 2.0)),
    Case("h", "bends", "de_tap_out rebuilt with 2.5 um corners", tight_line),
    Case("i", "metal", "M3 box 0.3 um from pad t6", pad_spacing),
    Case("j", "metal", "2 um gap across trace tr_modB1_ht1", trace_cut("tr_modB1_ht1")),
    Case("k", "metal", "M3 bridge between pads t6 and t7", pad_short),
    Case("l", "metal", "pad-end labels of modC5_ht1 and modC6_ht1 swapped", swap_pad_end("modC5_ht1", "modC6_ht1")),
    Case("m", "metal", "trace tr_modD3_ht1 deleted", lambda v: v.delete_instance("dc", "tr_modD3_ht1")),
    Case("n", "metal", "VIA1 removed from the modulator cell", clear_layer("bankA", "modA1", "VIA1")),
    Case("o", "metal", "vias of the lower-metal trace tr_L2L_ring_1 removed", clear_layer("dc", "tr_L2L_ring_1", "VIA2")),
    Case("p", "metal", "strap between pads t28 and t29 deleted", lambda v: v.delete_instance("dc", "strap")),
    Case("q", "nets", "labels modC5_ht1 and modC6_ht1 swapped at both ends", lambda v: v.swap_labels("dc", "modC5_ht1", "modC6_ht1")),
    Case("r", "conn", "names busA3 and busA4 swapped", lambda v: v.swap_names("bankA", "busA3", "busA4")),
    Case("s", "conn", "crossing 1 redrawn as a bar (o1 to o4, o2 to o3)",
         lambda v: v.rewire("loops", "cross_x1", [("o1", "o4"), ("o2", "o3")], width=W)),
    Case("t", "active", "phase-shifter heater shifted 20 um off its guide (all 12)", shift_device("rmzi_L1", "L1_arm", "HEATER", 0.0, 20.0)),
    Case("u", "active", "modulator heater shifted 20 um west (31 modulators share the cell)", shift_device("bankA", "modA1", "HEATER", -20.0, 0.0)),
    Case("v", "active", "modulator silicon contacts shifted 20 um up (31 modulators)", shift_device("bankA", "modA1", "VIA1", 0.0, 20.0)),
    Case("w", "metal", "lower heater-lead via of modC3 removed", drop_via("bankC", "modC3", "VIA2", (122.0, 148.0))),
    Case("x", "active", "heater deleted from the modulator cell (31 modulators)", clear_layer("bankA", "modA1", "HEATER")),
    Case("y", "metal", "large fill square joined to the two traces under it", fill_bridge("tr_modB8_ht1", "tr_modB8_ht2")),
    Case("z", "metal", "upper heater-lead via of modC3 removed", drop_via("bankC", "modC3", "VIA2", (112.0, 101.0))),
]


def main() -> int:
    return cli(CHIP, CASES, __doc__)


if __name__ == "__main__":
    sys.exit(main())
