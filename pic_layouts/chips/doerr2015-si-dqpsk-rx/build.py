"""Top assembly of the Bell Labs dual-polarization DQPSK receiver chip -> outputs/layout.gds.

Hierarchy = netlist blocks: top `doerr2015-si-dqpsk-rx` > frontend, polctl, mzdi_u / mzdi_l, pd_u / pd_l, thermo, marks
(blocks/assemble.py, blocks/marks.py) > unit cells (cells/devices.py, route cells cells/wg.py). Instance names = netlist ids
(a leaf of a block with two copies: `<block instance>_<leaf>`). Geometry: blocks/plan.py from config/placement.yaml and
config/cells.yaml. The nominal chip outline (DIE) is drawn in the top from scale.yaml die_px.

Guards on every build (raise, no output written):
  radii   a route corner reduced to fit between its neighbours, or a route below the minimum radius of
          config/checks.yaml that no bends.exceptions entry covers, fails the build.
  core    the merged waveguide core (whole chip, flat) has no notch and no gap under 10 nm between edges that are both at
          least 0.4 um long (a cut across a 0.5 um guide at a cell seam, which the check classes do not see), and it
          has exactly CORE_PIECES pieces.
  drawing netlist_schematic.yaml equals the text that netlist_gen.py derives from netlist.yaml and the drawing hints, so the
          schematic views cannot show other connections than the netlist; the kind (optical / electrical) of every
          connection is the same in both files.
  strokes in every schematic view the solid wires stand for the optical connections of netlist.yaml and the dashed ones for
          the electrical ones (counts per view, and every wire that carries a guide or a lead by its own kind).

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/doerr2015-si-dqpsk-rx build
"""

from __future__ import annotations

import argparse
import difflib
import re
from collections import Counter
from pathlib import Path
from typing import Any

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg, schematic

CHIP = Path(__file__).resolve().parent
TOP = "doerr2015-si-dqpsk-rx"
GAP_NM = 10  # core guard: notch / gap limit (dbu = 1 nm)
EDGE_UM = 0.4  # core guard: both edges of a reported pair at least this long (the guide is 0.5 um wide)
CORE_PIECES = 3  # the connected network, and the dropped stub of each clean-up filter (0.2 um beside its guide)


def radius_guard(p) -> list[str]:
    bc = chipcfg.active().load("checks.yaml")["bends"]
    thr = float(bc["min_radius_um"]) * (1 - float(bc.get("info_tolerance", 0.0)))
    exc = [(re.compile(e["cell"]), float(e["min_radius_um"])) for e in bc.get("exceptions") or [] if e.get("cell")]
    errors = []
    for items in p.items.values():
        for it in items.values():
            if it.kind != "wire":
                continue
            floor = next((f for rx, f in exc if rx.search(it.cell.name)), thr)
            if any(u < r * (1 - 1e-9) for r, u in zip(it.req, it.used, strict=True)):
                errors.append(f"{it.cell.name}: a corner was reduced to fit ({it.req} -> {it.used})")
            if it.rmin < floor:
                errors.append(f"{it.cell.name}: min radius {it.rmin:.2f} um under {floor:.2f}")
    return errors


def core_guard(top: kdb.Cell) -> list[str]:
    ly = top.layout()
    li = ly.find_layer(*chipcfg.layer("WG"))
    reg = kdb.Region(top.begin_shapes_rec(li)).merged()
    lim = EDGE_UM / ly.dbu
    out = []
    for kind, ep in (("notch", reg.notch_check(GAP_NM)), ("gap", reg.isolated_check(GAP_NM))):
        for e in ep.each():
            if e.first.length() >= lim and e.second.length() >= lim:
                c = e.bbox().center()
                out.append(f"WG {kind} {e.distance() * ly.dbu * 1000:.1f} nm at "
                           f"({c.x * ly.dbu:.3f}, {c.y * ly.dbu:.3f}) um")
    if reg.count() != CORE_PIECES:
        out.append(f"merged core has {reg.count()} pieces, expected {CORE_PIECES}")
    return out


def drawing_guard(text: str) -> list[str]:
    """Findings when `text` (of netlist_schematic.yaml) is not what netlist_gen.py derives from netlist.yaml on disk."""
    from .netlist_gen import display_text

    diff = [x for x in difflib.unified_diff(display_text().splitlines(), text.splitlines(), lineterm="", n=0)
            if x[:1] in "+-" and x[:3] not in ("+++", "---")]
    return [f"netlist_schematic.yaml differs from netlist.yaml in {len(diff)} lines (rerun netlist_gen), first: {diff[0][:160]}"] if diff else []


def kind_guard(nl: dict[str, Any], drawn: dict[str, Any]) -> list[str]:
    """Connections whose kind differs between netlist.yaml and the drawing netlist (the direction may differ)."""
    def kinds(x: dict[str, Any]) -> Counter[tuple[Any, ...]]:
        return Counter((*sorted((str(c["from"]), str(c["to"]))), str(c.get("via") or ""), c.get("kind", "optical"))
                       for c in x["connections"])

    a, b = kinds(nl), kinds(drawn)
    return [f"{p} - {q}{' via ' + v if v else ''}: {k} only in {where}"
            for where, d in (("netlist.yaml", a - b), ("netlist_schematic.yaml", b - a)) for p, q, v, k in d]


def stroke_counts(sch: dict[str, Any]) -> dict[str | None, tuple[int, int, int, int]]:
    """{view id (None = root): (solid wires, dashed wires, connections of the solid ones, of the dashed ones)} of a drawn
    schematic (build_schematic, or `schematic` of the exported manifest); an xN label counts N connections."""
    out = {}
    for vid, view in [(None, sch), *((v["id"], v) for v in sch["views"])]:
        n = [0, 0, 0, 0]
        for it in view["items"]:
            if it["kind"] == "wire":
                d = "stroke-dasharray" in it["draw"]
                m = re.search(r">x(\d+)</text>", it["draw"])
                n[d] += 1
                n[2 + d] += int(m[1]) if m else 1
        out[vid] = (n[0], n[1], n[2], n[3])
    return out


def stroke_guard(nl: dict[str, Any], sch: dict[str, Any]) -> list[str]:
    """Findings when a view of `sch` draws an electrical connection of netlist.yaml solid or an optical one dashed."""
    hy = schematic._Hier(nl)
    kind = {c["via"]: c["kind"] for c in hy.conns if c["via"]}
    out = []
    counts = stroke_counts(sch)
    for vid, view in [(None, sch), *((v["id"], v) for v in sch["views"])]:
        want = Counter(c["kind"] for c in hy.conns for _ in hy.segments(vid, c))
        if counts[vid][2:] != (want["optical"], want["electrical"]):
            out.append(f"view {vid or 'root'}: {counts[vid][2]} connections solid and {counts[vid][3]} dashed, netlist.yaml has "
                       f"{want['optical']} optical and {want['electrical']} electrical")
        for it in view["items"]:
            if it["kind"] == "wire":
                stroke = "electrical" if "stroke-dasharray" in it["draw"] else "optical"
                out += [f"view {vid or 'root'}: {i} drawn as {stroke}" for i in it["comps"] if kind.get(i, stroke) != stroke]
    return out


def schematic_guards() -> list[str]:
    path = CHIP / "netlist_schematic.yaml"
    if errors := drawing_guard(path.read_text()):
        return errors
    nl, drawn = schematic.load_netlist(CHIP / "netlist.yaml"), schematic.load_netlist(path)
    return kind_guard(nl, drawn) or stroke_guard(nl, schematic.build_schematic(drawn))


def build() -> gf.Component:
    chipcfg.use(CHIP)
    if errors := schematic_guards():
        raise ValueError("schematic guard: " + "; ".join(errors))
    from .blocks.assemble import block_instances, build_blocks
    from .blocks.marks import build_marks
    from .blocks.plan import plan
    from .cells.common import add_region, region

    p = plan()
    if errors := radius_guard(p):
        raise ValueError("radius guard: " + "; ".join(errors))
    blocks = build_blocks(p)
    top = gf.Component(name=TOP)
    for inst, b, t in block_instances(p):
        top.add_ref(blocks[b], name=inst).trans = t
    top.add_ref(build_marks(), name="marks")
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    add_region(top, region([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]), "DIE")
    if errors := core_guard(top.kdb_cell):
        raise ValueError("core guard: " + "; ".join(errors))
    return top


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    from .blocks.plan import plan

    p = plan()
    fsr_ng = 299792.458 / (10.7 * p.delta)
    print(f"wrote {out} top={c.name} cells={len(c.called_cells()) + 1}")
    print(f"delay path difference {p.delta:.1f} um; group index {fsr_ng:.3f} for the stated 10.7 GHz free spectral range")
    for items in p.items.values():
        for it in items.values():
            if it.kind == "wire":
                print(f"  {it.id}: {it.cell.name} length {it.length:.1f} um, min radius {it.rmin:.2f} um")


if __name__ == "__main__":
    main()
