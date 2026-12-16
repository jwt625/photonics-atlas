"""Chip-specific negative tests of the layout checks: break a copy of the built GDS in known ways and expect the named
check class to fail (exit 1 with a non-zero count). Harness: pic_layouts/harness/negtest.py (copies in
.scratch/negtests/, removed when every case is caught; logs stay).

    a  upper delay interferometer shifted by 0.5 um          -> ports (bus and hybrid ports no longer meet)
    b  M2 bridge between thermo-optic pads 1 and 2           -> metal (SHORT between two heater leads)
    c  guide of controller pair 2 (upper) deleted            -> ports (two coupler ports unmated)
    d  crossing moved 2 um along one arm                     -> wg (it overlaps the guide it should abut)
    e  checks with a 43 um bend minimum                      -> bends (grating arm corners and bus corners reported)
    f  label of heater lead 2 moved onto pad 3               -> metal (two names on one conductor)
    g  2 deg kink in the long delay arm, ends kept           -> bends (tangent break)
    h  names of the north-west arm and the north-east arm after the crossing swapped, geometry kept -> conn
    i  crossing replaced by a bar (o1-o2, o3-o4), ports kept -> conn (unlike the built-in crossing rule)
    j  labels signal_outer and signal_inner of the photodiode bank swapped -> nets (consistent swap, names still present)
    k  bias lead to photodiode 3 cut in the lower metal under the lead of pad 5 -> metal
    l  etch box over the hybrid                              -> etch (outside the grating)
    active_heater   heater of the long delay arm shifted 18 um off its row -> active
    active_contact  first-metal contacts of photodiodes 2 and 4 shifted 40 um north -> active
    plates_short    first metal across the slot between the two bias plates -> metal (SHORT bias_west - bias_east)
    lead_to_ground  second metal from pad 4 (ground) to the bias lead below it -> metal (SHORT ground - bias_west)
    plate_contact   via between the ground plate and the east bias plate -> metal (SHORT ground - bias_east)
    core_*          build guard of the merged core (build.py core_guard): clean on the built layout, reports a 1 nm cut across
                    a guide, and reports a wrong number of pieces (bus of the delay interferometers deleted)
    drawing_*       build guard of the drawing netlist (build.py drawing_guard): clean on the file, reports photodiodes 1 and 2
                    of the upper bank swapped in all wires, and the lead of controller heater 1 moved from pad 3 to pad 1
    kind_*          build guard of the connection kinds (build.py kind_guard): clean on the two files, reports one heater
                    connection marked optical in the drawing netlist
    stroke_*        build guard of the drawn strokes (build.py stroke_guard): clean on the drawn views, reports them when that
                    heater connection is drawn solid, one dash is missing in the root view, or one guide is dashed
Run from the repository root:
    uv run python -m pic_layouts.chips.doerr2015-si-dqpsk-rx.negtests [--gds PATH] [--out DIR] [--keep] [--tags a,c]
"""

from __future__ import annotations

import copy
import importlib
import math
import re
import sys
from pathlib import Path

import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg, geom, schematic
from pic_layouts.harness.negtest import Case, Variant, cli

CHIP = Path(__file__).resolve().parent
PKG = "pic_layouts.chips.doerr2015-si-dqpsk-rx"
TOP = "doerr2015-si-dqpsk-rx"
WG_WIDTH = 0.5


def px(x: float, y: float) -> tuple[float, float]:
    """Pixel index of the picture (as in config/placement.yaml) -> um."""
    return geom.px_to_um(x + 0.5, y + 0.5)


def bridge(v: Variant) -> None:
    a, b = v.inst("thermo", "tpad1_u").dbbox(), v.inst("thermo", "tpad2_u").dbbox()
    y = a.center().y
    v.add_box("thermo", "M2", (a.right - 20.0, y - 5.0, b.left + 20.0, y + 5.0))  # past the lower-metal frames of both pads


def label_move(v: Variant) -> None:
    p = v.inst("thermo", "tpad3_u").dbbox().center()
    v.move_label("thermo", "^crossing_arm_heater_upper@M2$", p.x, p.y)


def kink(v: Variant) -> None:
    """Break the heated row of the long delay arm into two straights that meet at 2 deg."""
    common = importlib.import_module(f"{PKG}.cells.common")
    r = px(1700.0, 427.3)
    li = v.layer("WG")
    c = v.cell("wg_mzdi_long")
    x0, x1 = r[0] - 100.0, r[0] + 100.0
    box = kdb.DBox(x0, r[1] - 2.0, x1, r[1] + 2.0)
    reg = kdb.Region(c.shapes(li)) - kdb.Region(box.to_itype(v.layout.dbu))
    h = 100.0 * math.tan(math.radians(1.0))
    poly = common.path_polygon([tuple(q) for q in np.array([(x0, r[1]), (r[0], r[1] + h), (x1, r[1])])], WG_WIDTH)
    reg += kdb.Region(kdb.DPolygon([kdb.DPoint(float(a), float(b)) for a, b in poly]).to_itype(v.layout.dbu))
    c.shapes(li).clear()
    c.shapes(li).insert(reg.merged())


def cut_bias(v: Variant) -> None:
    x0, y0 = px(1290.0, 346.0)
    x1, y1 = px(1300.0, 329.0)
    v.cut_metal("lead_bias_pd3", "M1", (x0, y0, x1, y1))


def etch_box(v: Variant) -> None:
    x, y = px(2000.0, 344.9)
    v.add_box("mzdi", "HOLE_ETCH", (x, y - 5.0, x + 20.0, y + 5.0))


def metal_box(cell: str, layer: str, x0: float, y0: float, x1: float, y1: float):
    """Rectangle given in picture px (y down)."""
    def edit(v: Variant) -> None:
        (a, b), (c, d) = px(x0, y1), px(x1, y0)
        v.add_box(cell, layer, (a, b, c, d))
    return edit


def shift_layer(parent: str, name: str, layer: str, dx: float, dy: float):
    def edit(v: Variant) -> None:
        v.shift_layer(v.layout.cell(v.inst(parent, name).cell_index).name, layer, dx, dy)
    return edit


CASES = [
    Case("a", "ports", "upper delay interferometer shifted 0.5 um", lambda v: v.move(TOP, "mzdi_u", 0.5)),
    Case("b", "metal", "M2 bridge between thermo-optic pads 1 and 2", bridge),
    Case("c", "ports", "guide ps2_u deleted", lambda v: v.delete_instance("polctl", "ps2_u")),
    Case("d", "wg", "crossing moved 2 um along an arm", lambda v: v.move("frontend", "cross", -1.4, 1.4)),
    Case("e", "bends", "43 um bend minimum", None, extra=["--min-radius", "43"]),
    Case("f", "metal", "label of the crossing arm heater on pad 3", label_move),
    Case("g", "bends", "2 deg kink in the long delay arm", kink),
    Case("h", "conn", "names arm_nw and arm_ne2 swapped", lambda v: v.swap_names("frontend", "arm_nw", "arm_ne2")),
    Case("i", "conn", "crossing replaced by a bar",
         lambda v: v.rewire("frontend", "cross", [("o1", "o2"), ("o3", "o4")], width=WG_WIDTH, shared=True)),
    Case("j", "nets", "labels signal_outer and signal_inner swapped", lambda v: v.swap_labels("pdbank", "signal_outer", "signal_inner")),
    Case("k", "metal", "lower-metal bias line of photodiode 3 cut", cut_bias),
    Case("l", "etch", "etch box over the 2 x 4 coupler", etch_box),
    Case("active_heater", "active", "delay arm heater shifted 18 um south", shift_layer("mzdi", "heat", "HEATER", 0.0, -18.0)),
    Case("active_contact", "active", "contacts of photodiodes 2 and 4 shifted 40 um north",
         shift_layer("pdbank", "pd2", "M1", 0.0, 40.0)),
    Case("plates_short", "metal", "first metal across the slot between the bias plates",
         metal_box("pdbank", "M1", 1240.0, 120.0, 1266.0, 126.0)),
    Case("lead_to_ground", "metal", "second metal from pad 4 to the bias lead below it",
         metal_box("pdbank", "M2", 1205.0, 250.0, 1215.0, 276.0)),
    Case("plate_contact", "metal", "via between the ground plate and the east bias plate",
         metal_box("pdbank", "VIA1", 1600.0, 120.0, 1610.0, 130.0)),
]


def guard_cases() -> int:
    """Negative tests of build.core_guard on copies of the built layout (in memory)."""
    build = importlib.import_module(f"{PKG}.build")
    chipcfg.use(CHIP)
    gds = CHIP / "outputs" / "layout.gds"

    def cut(v: Variant) -> None:  # across the upright end of the bus, 10 um before its joint
        b = v.cell("wg_mzdi_bus").dbbox()
        v.cut_metal("wg_mzdi_bus", "WG", (b.right - 1.0, b.top - 10.0, b.right + 1.0, b.top - 9.999))

    bad = 0
    for tag, edit, want in (("core_clean", None, ()), ("core_cut", cut, ("gap", "pieces")),
                            ("core_pieces", lambda v: v.delete_instance("mzdi", "bus"), ("pieces",))):
        v = Variant(gds)
        if edit:
            edit(v)
        out = build.core_guard(v.cell(TOP))
        ok = bool(out) == bool(want) and all(any(w in line for line in out) for w in want)
        bad += not ok
        print(f"{tag} build guard -> {len(out)} findings {'ok' if ok else 'NOT AS EXPECTED'} {'; '.join(out[:2])}", flush=True)
    return bad


def swap_diodes(text: str) -> str:
    """Photodiodes 1 and 2 of the upper bank exchanged in every connection, instances untouched."""
    head, tail = text.split("\nconnections:", 1)
    for a, b in (("pd_u_pd1", "@"), ("pd_u_pd2", "pd_u_pd1"), ("@", "pd_u_pd2")):
        tail = re.sub(rf"(?<![\w]){re.escape(a)}(?=[\".])", b, tail)
    return head + "\nconnections:" + tail


def move_lead(text: str) -> str:
    """The upper lead of controller heater 1 drawn from pad 1 instead of pad 3."""
    return "\n".join(x.replace("tpad3_u", "tpad1_u") if "from:" in x and "lead_ps1_u" in x else x for x in text.split("\n"))


def drawing_cases() -> int:
    """Negative tests of build.drawing_guard on edited text of netlist_schematic.yaml (in memory)."""
    build = importlib.import_module(f"{PKG}.build")
    text = (CHIP / "netlist_schematic.yaml").read_text()
    bad = 0
    for tag, edit, want in (("drawing_clean", None, False), ("drawing_diodes", swap_diodes, True), ("drawing_lead", move_lead, True)):
        new = edit(text) if edit else text
        if edit and new == text:
            raise ValueError(f"{tag}: the edit changes nothing")
        out = build.drawing_guard(new)
        ok = bool(out) == want
        bad += not ok
        print(f"{tag} build guard -> {len(out)} findings {'ok' if ok else 'NOT AS EXPECTED'} {'; '.join(out)}", flush=True)
    return bad


def stroke_cases() -> int:
    """Negative tests of build.kind_guard and build.stroke_guard on edited drawing netlists and views (in memory)."""
    build = importlib.import_module(f"{PKG}.build")
    nl, drawn = (schematic.load_netlist(CHIP / f) for f in ("netlist.yaml", "netlist_schematic.yaml"))
    sch = schematic.build_schematic(drawn)
    marked = copy.deepcopy(drawn)
    c = next(c for c in marked["connections"] if c["from"] == "common.e11" and c["to"] == "heat1_l.e2")
    c["kind"] = "optical"
    c.pop("route", None)
    solid, dashed = copy.deepcopy(sch), copy.deepcopy(sch)
    it = next(i for i in solid["items"] if i["kind"] == "wire" and "stroke-dasharray" in i["draw"])
    it["draw"] = it["draw"].replace(' stroke-dasharray="4 3"', "")
    it = next(i for v in dashed["views"] for i in v["items"] if i["comps"] == ["arm_nw"] and i["kind"] == "wire")
    it["draw"] = it["draw"].replace("/>", ' stroke-dasharray="4 3"/>', 1)
    bad = 0
    for tag, out, want in (
        ("kind_clean", build.kind_guard(nl, drawn), 0),
        ("kind_optical", build.kind_guard(nl, marked), 2),
        ("stroke_clean", build.stroke_guard(nl, sch), 0),
        ("stroke_optical", build.stroke_guard(nl, schematic.build_schematic(marked)), 3),  # every view that shows it
        ("stroke_solid", build.stroke_guard(nl, solid), 1),
        ("stroke_dashed", build.stroke_guard(nl, dashed), 2),  # count of the view, and the guide by name
    ):
        ok = bool(out) == bool(want) and len(out) >= want
        bad += not ok
        print(f"{tag} build guard -> {len(out)} findings {'ok' if ok else 'NOT AS EXPECTED'} {'; '.join(out[:3])}", flush=True)
    return bad


def main() -> int:
    return 1 if cli(CHIP, CASES, __doc__) + guard_cases() + drawing_cases() + stroke_cases() else 0


if __name__ == "__main__":
    sys.exit(main())
