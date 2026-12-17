"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in .scratch/negtests/,
removed when every case is caught; logs stay).

    a        module 2 of column 5 moved 0.5 um north               -> ports (its guide ends unmated)
    b        guide from the filter to input interferometer 1 deleted -> optical
    b2       guide of mode 1 between columns 2 and 3 deleted       -> optical
    b3       arm guide deleted from the shared pair module         -> ports
    c        core box across two neighbouring output loops         -> wg (overlap)
    d        checks with a 22 um bend minimum                      -> bends (the 20 um arcs reported)
    e        2 deg kink in the longest straight of an output loop  -> bends (tangent break)
    h        metal bridge between two neighbouring gate leads      -> metal (short)
    h2       metal bridge across the slot of the shared phase shifter -> metal (short of every gate with its common line)
    i        gate label moved off its electrode                    -> metal (label not on metal)
    n        labels of the two gates swapped in the pair module    -> nets
    m        1 um slice cut across a gate lead                     -> nets (the pad loses its net)
    g        1 um slice cut across the common line of column 5     -> nets
    t        tab of a common electrode cut                         -> nets
    p2       names of two guides between columns swapped, geometry kept -> conn
    p3       names of two gate pads swapped, geometry kept         -> nets
    p4       coupler of the pair module redrawn as two crossing guides -> conn (kind rule)
    p5       core box across the gap of the shared coupler         -> conn (kind rule: two guides, no joined core)
    k        full-height silicon letter layer drawn over a guide   -> etch (undeclared layer over the core)
    active   membrane shifted 12 um off its silicon                -> active (a smaller shift still covers one of the two contact
             strips, which this class cannot tell from the rib; the build stops on it, case u1)
    active2  contact openings shifted 2 um                         -> active
    active3  gate electrodes shifted 2 um outwards                 -> active
    active4  common electrode of the outer arms shifted 60 um      -> active
    h3       common electrodes shifted 6 um                        -> metal (they close the slot)
    f        second filter guide with a sharp 45 deg corner        -> bends

Breaks that no check class reads; the build stops on them (guards.py, netlist_gen.current), run here on the same broken copies:
    u1 / u2  membrane shifted 2 um / its end tapers removed        -> membrane
    u3 / u4  gate-side / common-side contact openings deleted      -> contacts
    u5 / u6  thin silicon deleted / moved 5 um                     -> slab
    u13      thin silicon moved 1 um, less than its rim            -> slab
    u7 / u8  coupler gap 1.2 um / second filter guide 2 um away    -> gaps
    u9 / u10 pad contact areas moved 100 um / labels of two spare pads swapped -> pads
    u11 / u12 netlist.yaml: a pad-to-gate connection deleted / the names of outputs 1 and 2 exchanged -> netlist

Run from the repository root:
    uv run python -m pic_layouts.chips.akazawa2026-ingaasp-si-mesh.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import argparse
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
PKG = "pic_layouts.chips.akazawa2026-ingaasp-si-mesh"
KINK_DEG = 2.0
LOOP = "lp_03"


@lru_cache(maxsize=1)
def _plan():
    chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.blocks.plan").plan()


def _params(section: str) -> dict:
    chipcfg.use(CHIP)
    return importlib.import_module(f"{PKG}.cells.common").params(section)


def cells(v: Variant, prefix: str) -> list[str]:
    names = sorted(c.name for c in v.layout.each_cell() if c.name.startswith(prefix))
    if not names:
        raise KeyError(f"no cell {prefix}*")
    return names


def cell(v: Variant, prefix: str) -> str:
    """The cell of a family that is used most often."""
    return max(cells(v, prefix), key=lambda n: sum(1 for _ in v.cell(n).each_parent_inst()) + v.cell(n).parent_cells())


def kink(v: Variant) -> None:
    common = importlib.import_module(f"{PKG}.cells.common")
    w = next(x for x in _plan().wires if x.id == LOOP)
    C = np.asarray(w.pts, float)
    k = int(np.argmax(np.hypot(*np.diff(C, axis=0).T)))
    a, b = C[k], C[k + 1]
    seg = float(np.hypot(*(b - a)))
    t = (b - a) / seg
    m = 0.5 * (a + b) + np.array([-t[1], t[0]]) * 0.5 * seg * math.tan(math.radians(KINK_DEG / 2))
    inst = v.inst("guides", LOOP)
    inv = inst.dcplx_trans.inverted()
    pts = [inv * kdb.DPoint(float(x), float(y)) for x, y in np.vstack([C[: k + 1], m, C[k + 1 :]])]
    li, c = v.layer("WG"), inst.cell
    c.shapes(li).clear()
    poly = common.path_polygon([(p.x, p.y) for p in pts], float(_params("xsection")["width"]))
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def wg_bridge(v: Variant) -> None:
    """Core box across the vertical runs of two neighbouring output loops."""
    xs = [max(float(x) for x, _ in next(w for w in _plan().wires if w.id == n).pts) for n in ("lp_03", "lp_02")]
    y = _plan().misc["mode_y"][0] + 100.0
    v.add_box("guides", "WG", (min(xs), y, max(xs), y + 0.5))


def _lead(lid: str):
    return next(x for x in _plan().leads if x.id == lid)


def lead_bridge(v: Variant) -> None:
    (xa, y0), (_, y1) = _lead("ld_t07").pts[:2]
    xb = _lead("ld_t08").pts[0][0]
    y = (y0 + y1) / 2
    v.add_box("metal", "M1", (xa, y - 2.0, xb, y + 2.0))


def slot_bridge(v: Variant) -> None:
    v.add_box(cell(v, "ps_"), "M1", (-2.0, -6.0, 2.0, 6.0))


def cut_lead(v: Variant) -> None:
    (x, y0), (_, y1) = _lead("ld_t07").pts[:2]
    y = (y0 + y1) / 2
    v.cut_metal("ld_t07", "M1", (x - 20, y - 0.5, x + 20, y + 0.5))


def cut_bus(v: Variant) -> None:
    x, y = _plan().misc["bus_x"][5], _plan().misc["mesh_mid"] + 60.0
    v.cut_metal("bus_5", "M1", (x - 20, y - 0.5, x + 20, y + 0.5))


def cut_tab(v: Variant) -> None:
    for n in cells(v, "com_"):
        v.cut_metal(n, "M1", (340.0, -200.0, 341.0, 200.0))


def crossing(v: Variant) -> None:
    v.rewire(cell(v, "mzi_pair"), "dc", [("o1", "o3"), ("o2", "o4")], width=0.52)


def dc_joined(v: Variant) -> None:
    for n in cells(v, "dc_"):
        v.add_box(n, "WG", (-1.0, -0.3, 1.0, 0.3))


def shift(prefix: str, layer: str, dy: float):
    def edit(v: Variant) -> None:
        for n in cells(v, prefix):
            v.shift_layer(n, layer, 0.0, dy)

    return edit


def text_over_guide(v: Variant) -> None:
    y = _plan().misc["row_y"][3]
    v.add_box("marks", "TEXT", (2000.0, y - 2.0, 2010.0, y + 2.0))


def sharp_stub(v: Variant) -> None:
    """The second filter guide redrawn with one corner instead of each 45 deg arc."""
    common, c, li = importlib.import_module(f"{PKG}.cells.common"), v.cell("wg_flt_stub"), v.layer("WG")
    b = c.dbbox_per_layer(li)
    w, top = float(_params("xsection")["width"]), b.top - 0.26
    k = b.right - (top - b.bottom)
    c.shapes(li).clear()
    poly = common.path_polygon([(b.left, b.bottom), (-k, top), (k, top), (b.right, b.bottom)], w)
    c.shapes(li).insert(kdb.DPolygon([kdb.DPoint(float(x), float(y)) for x, y in poly]))


def cut_all(prefix: str, layer: str, *boxes):
    def edit(v: Variant) -> None:
        for n in cells(v, prefix):
            for b in boxes:
                v.cut_metal(n, layer, b)

    return edit


def spare_swapped(v: Variant) -> None:
    v.swap_labels("metal", "spare_t01", "spare_b34")


def drop_gate_link(t: str) -> str:
    return "".join(x for x in t.splitlines(True) if not ("pad_t07.e1" in x and "ld_t07" in x))


def swap_outputs(t: str) -> str:
    return t.replace("Edge coupler, output 1", "@").replace("Edge coupler, output 2", "Edge coupler, output 1").replace("@", "Edge coupler, output 2")


CASES = [
    Case("a", "ports", "module 2 of column 5 moved 0.5 um", lambda v: v.move("top", "c5_m2", 0.0, 0.5)),
    Case("b", "optical", "guide to input interferometer 1 deleted", lambda v: v.delete_instance("guides", "eg_06_3")),
    Case("b2", "optical", "guide of mode 1 between columns 2 and 3 deleted", lambda v: v.delete_instance("guides", "lk_23_1")),
    Case("b3", "ports", "arm guide deleted from the pair module", lambda v: v.delete_instance(cell(v, "mzi_pair"), "w_u")),
    Case("c", "wg", "core box across two output loops", wg_bridge),
    Case("d", "bends", "22 um bend minimum", None, extra=["--min-radius", "22"]),
    Case("e", "bends", f"{KINK_DEG:g} deg kink in an output loop", kink),
    Case("h", "metal", "metal bridge between two gate leads", lead_bridge),
    Case("h2", "metal", "metal bridge across the electrode slot", slot_bridge),
    Case("i", "metal", "gate label moved off its electrode", lambda v: v.move_label(cell(v, "mzi_pair"), "^gate_u$", 0.0, 400.0)),
    Case("n", "nets", "gate labels swapped in the pair module", lambda v: v.swap_labels(cell(v, "mzi_pair"), "gate_u", "gate_l")),
    Case("m", "nets", "1 um slice cut across a gate lead", cut_lead),
    Case("g", "nets", "1 um slice cut across the common line of column 5", cut_bus),
    Case("t", "nets", "tabs of the common electrodes cut", cut_tab),
    Case("p2", "conn", "names of two guides between columns swapped", lambda v: v.swap_names("guides", "lk_23_1", "lk_23_2")),
    Case("p3", "nets", "names of two gate pads swapped", lambda v: v.swap_names("metal", "pad_t07", "pad_t08")),
    Case("p4", "conn", "coupler redrawn as two crossing guides", crossing),
    Case("p5", "conn", "core box across the gap of the couplers", dc_joined),
    Case("k", "etch", "letter layer drawn over a guide", text_over_guide),
    Case("active", "active", "membrane shifted 12 um", shift("ps_", "INGAASP", -12.0)),
    Case("active2", "active", "contact openings shifted 2 um", shift("ps_", "CONTACT", -2.0)),
    Case("active3", "active", "gate electrodes shifted 2 um", shift("ps_", "M1", 2.0)),
    Case("active4", "active", "common electrode of the outer arms shifted 60 um", shift("com_Ym43", "M1", -60.0)),
    Case("h3", "metal", "common electrodes shifted 6 um", shift("com_", "M1", 6.0)),
    Case("f", "bends", "second filter guide with a sharp corner", sharp_stub),
]

# tag, guard that must stop the build, note, edit of the GDS copy (or of the netlist text)
GUARDED = [
    ("u1", "membrane", "membrane shifted 2 um", shift("ps_", "INGAASP", -2.0)),
    ("u2", "membrane", "end tapers of the membrane removed", cut_all("ps_", "INGAASP", (-400, -20, -300, 20), (300, -20, 400, 20))),
    ("u3", "contacts", "contact openings on the gate side deleted", cut_all("ps_", "CONTACT", (-400, 0, 400, 20))),
    ("u4", "contacts", "contact openings on the common side deleted", cut_all("ps_", "CONTACT", (-400, -20, 400, 0))),
    ("u5", "slab", "thin silicon deleted", cut_all("ps_", "SLAB90", (-400, -20, 400, 20))),
    ("u6", "slab", "thin silicon moved 5 um", shift("ps_", "SLAB90", 5.0)),
    ("u13", "slab", "thin silicon moved 1 um", shift("ps_", "SLAB90", 1.0)),
    ("u7", "gaps", "coupler gap 1.2 um", shift("wg_dc_arm", "WG", 0.5)),
    ("u8", "gaps", "second filter guide 2 um away", shift("wg_flt_stub", "WG", -2.0)),
    ("u9", "pads", "contact areas 100 um off the pads", shift("pad", "PADOPEN", 100.0)),
    ("u10", "pads", "labels of two spare pads swapped", spare_swapped),
    ("u11", "netlist", "a pad-to-gate connection deleted", drop_gate_link),
    ("u12", "netlist", "names of outputs 1 and 2 exchanged", swap_outputs),
]


def run_guarded(gds: Path, tags: list[str] | None) -> int:
    """Each broken copy must stop its own guard; the unbroken GDS and netlist must pass all of them."""
    chipcfg.use(CHIP)
    guards, gen = (importlib.import_module(f"{PKG}.{m}") for m in ("guards", "netlist_gen"))
    net, bad = (CHIP / "netlist.yaml").read_text(), 0
    whole = Variant(gds)  # kept in a name: the cell dies with its layout
    guards.run(whole.layout.top_cell(), _plan())
    gen.current(net)
    for tag, guard, note, edit in GUARDED:
        if tags and tag not in tags:
            continue
        try:
            if guard == "netlist":
                t = edit(net)
                said = "edit changed nothing" if t == net else gen.current(t)
            else:
                v = Variant(gds)
                edit(v)
                said = getattr(guards, guard)(v.layout.top_cell(), _plan())
            ok = False
        except SystemExit as e:
            said, ok = str(e), str(e).startswith(guard)
        bad += not ok
        print(f"{tag} expect build stop ({guard}) -> {'ok' if ok else 'NOT CAUGHT'}: {note} | {said[:110]}", flush=True)
    print("BUILD GUARDS", "PASS" if not bad else f"FAIL ({bad})")
    return int(bool(bad))


def main() -> int:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--tags")
    ap.add_argument("--gds", type=Path, default=CHIP / "outputs" / "layout.gds")
    a, _ = ap.parse_known_args()
    tags = a.tags.split(",") if a.tags else None
    rc = cli(CHIP, CASES, __doc__) if not tags or {c.tag for c in CASES} & set(tags) else 0
    return max(rc, run_guarded(a.gds, tags) if not tags or {u[0] for u in GUARDED} & set(tags) else 0)


if __name__ == "__main__":
    sys.exit(main())
