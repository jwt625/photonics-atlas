"""Top assembly of the Fandino et al. monolithic InP microwave photonic filter chip -> outputs/layout.gds.

Hierarchy = netlist blocks: top `fandino2016_inp_mwp_filter` > blocks laser1, laser2, mzm, pmod, ramzi, coupler, rx, mzi23,
routes, edge, metal (blocks/assemble.py) and marks (text and logo seen on the picture, blocks/marks.py) > unit cells
(cells/devices.py, route cells cells/wg.py). Instance names = netlist ids. Geometry: blocks/plan.py from
config/placement.yaml and config/cells.yaml. The die outline (DIE) is drawn in the top from scale.yaml die_px.

Guards on every build (raise, no output written):
  radii   every route corner reduced to fit between its waypoints is logged; a reduction in a cell that
          config/checks.yaml bends.exceptions does not list, or a route below the stated minimum (within the checks'
          info tolerance) that no exception covers or that falls under its listed floor, fails the build.
  core    the merged waveguide core (whole die, flat) has no notch and no gap under 10 nm between edges that are both
          at least 1 um long (slits at cell seams that the check classes do not see).

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/fandino2016-inp-mwp-filter build
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import gdsfactory as gf
import klayout.db as kdb

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "fandino2016_inp_mwp_filter"
ORDER = ("laser1", "laser2", "mzm", "pmod", "ramzi", "coupler", "rx", "mzi23", "routes", "edge", "metal", "marks")
GAP_NM = 10  # core guard: notch / gap limit (dbu = 1 nm)
EDGE_UM = 1.0  # core guard: both edges of a reported pair at least this long


def radius_guard(wires) -> list[str]:
    """Log every corner reduction; return the errors (see the module docstring)."""
    bc = chipcfg.active().load("checks.yaml")["bends"]
    thr = float(bc["min_radius_um"]) * (1 - float(bc.get("info_tolerance", 0.0)))
    exc = [(re.compile(e["cell"]), float(e["min_radius_um"])) for e in bc.get("exceptions") or []
           if e.get("cell") and not e.get("path")]
    errors = []
    for w in wires:
        cell = f"wg_{w.id}"
        floor = next((f for rx, f in exc if rx.search(cell)), None)
        red = [(k, rq, u) for k, (rq, u) in enumerate(zip(w.req, w.radii, strict=True)) if u < rq * (1 - 1e-9)]
        for k, rq, u in red:
            print(f"  {cell}: corner {k + 1} reduced {rq:.1f} -> {u:.1f} um")
        if red and floor is None:
            errors.append(f"{cell}: corner reduced to fit but not listed in bends.exceptions")
        if w.rmin < thr and (floor is None or w.rmin < floor):
            errors.append(f"{cell}: min radius {w.rmin:.1f} um under {thr:.2f} and "
                          + ("not listed" if floor is None else f"under its floor {floor:.1f}"))
    return errors


def core_guard(top: gf.Component) -> list[str]:
    """Notches and gaps under GAP_NM on the flat merged WG core between edges both >= EDGE_UM long."""
    ly = top.kcl.layout
    li = ly.find_layer(*chipcfg.layer("WG"))
    reg = kdb.Region(top.kdb_cell.begin_shapes_rec(li)).merged()
    lim = EDGE_UM / ly.dbu
    out = []
    for kind, ep in (("notch", reg.notch_check(GAP_NM)), ("gap", reg.isolated_check(GAP_NM))):
        for e in ep.each():
            if e.first.length() >= lim and e.second.length() >= lim:
                c = e.bbox().center()
                out.append(f"WG {kind} {e.distance() * ly.dbu * 1000:.1f} nm between edges of "
                           f"{e.first.length() * ly.dbu:.2f} / {e.second.length() * ly.dbu:.2f} um at "
                           f"({c.x * ly.dbu:.3f}, {c.y * ly.dbu:.3f}) um")
    return out


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from .blocks.assemble import build_blocks
    from .blocks.marks import build_marks
    from .blocks.plan import plan
    from .cells.common import add_region, region

    p = plan()
    errors = radius_guard(p.wires)
    if errors:
        raise ValueError("radius guard: " + "; ".join(errors))
    blocks = build_blocks(p)
    blocks["marks"] = build_marks()
    if set(blocks) != set(ORDER):
        raise ValueError(f"blocks {sorted(blocks)} differ from {ORDER}")
    top = gf.Component(name=TOP)
    for b in ORDER:
        top.add_ref(blocks[b], name=b)
    x0, y0, x1, y1 = chipcfg.active().frame.bbox_px_to_um(chipcfg.active().die_bbox_px())
    add_region(top, region([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]), "DIE")
    errors = core_guard(top)
    if errors:
        raise ValueError("core guard: " + "; ".join(errors))
    return top


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    ap.add_argument("--report-radii", action="store_true",
                    help="also list every route cell whose smallest radius is under the nominal bend radius")
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote {out} top={c.name} cells={len(c.called_cells()) + 1}")
    if a.report_radii:
        from .blocks.plan import plan

        for w in plan().wires:
            if w.rmin < w.nominal - 1e-6:
                print(f"  wg_{w.id}: min radius {w.rmin:.1f} um (nominal {w.nominal:.0f})")


if __name__ == "__main__":
    main()
