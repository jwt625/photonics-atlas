"""Top assembly of the Bell Labs core-, wavelength- and polarization-diversity receiver -> outputs/layout.gds.

Hierarchy = netlist blocks: top `doerr2011b-si-mcf-diversity-rx` > gc (grating stack), te1..te7 and tm1..tm7 (one
demultiplexer cell per half: split, arm_up, ps, comb), te_wg / tm_wg (input, output and lane routes), rx (photodiodes,
GSG pads, lines, capacitor), heat (d.c. pads, heater leads, return bars, bias lines) > unit cells. Instance names =
netlist ids; the demultiplexer parts have the joined ids `<row>_<part>`. Geometry: blocks/geo.py from config/placement.yaml
and config/cells.yaml. The die outline (DIE) is drawn in the top from scale.yaml die_px.

Seams checked here: both ends of every route against the device port it joins, every heater end against its lead and
its return bar. guards.py stops the build when the core is not whole, a corner was reduced to fit, a heater-end via
is not well inside the metal over it or on its heater, a heater is off the centre of its arm, or the germanium leaves the
photodiode body.

Run from the repository root:
    uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/doerr2011b-si-mcf-diversity-rx build
"""

from __future__ import annotations

import argparse
from pathlib import Path

import gdsfactory as gf
import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "doerr2011b-si-mcf-diversity-rx"


def build() -> gf.Component:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from . import guards
    from .blocks import elec, geo, optics
    from .cells import devices as dv

    if errors := guards.radius_guard(guards.corner_table()):
        raise ValueError("radius guard: " + "; ".join(errors))
    if errors := guards.heater_guard():
        raise ValueError("heater guard: " + "; ".join(errors))

    top = gf.Component(name=TOP)
    elec.die(top)
    ref = {"gc": top.add_ref(optics.gc_block(), name="gc")}
    for pol in geo.POLS:
        cell = dv.mzi(pol)
        for k in geo.KS:
            ref[f"{pol}{k}"] = top.add_ref(cell, name=f"{pol}{k}")
            ref[f"{pol}{k}"].move(tuple(geo.row(pol, k)))
        ref[f"{pol}_wg"] = top.add_ref(optics.wg_block(pol), name=f"{pol}_wg")
    ref["rx"] = top.add_ref(elec.rx_block(), name="rx")
    ref["heat"] = top.add_ref(elec.heat_block(), name="heat")

    def at(p) -> np.ndarray:
        return np.array(p.center, float)

    def seam(a, b, what: str) -> None:
        if np.hypot(*(at(a) - at(b))) > 1.5e-3:
            raise ValueError(f"seam {what}: {at(a)} != {at(b)}")

    cells = optics.route_cells()
    n = 0
    for r in optics.routes():
        for end, dev in (("o1", r.a), ("o2", r.b)):
            d, p = dev.split(".")
            if d.startswith(("gc", "pd")):  # block cells sit at the origin of the top
                q = ref["gc" if d.startswith("gc") else "rx"].cell.insts[d].ports[p]
            else:
                row, part = d.split("_")
                q = ref[row].ports["o1" if part == "split" else p]
            seam(cells[r.id].ports[end], q, f"{r.id}.{end} - {dev}")
            n += 1
    heat = ref["heat"].cell
    for pol in geo.POLS:
        for k in geo.KS:
            seam(heat.insts[f"lead_{pol}{k}"].ports["e2"], ref[f"{pol}{k}"].ports["e2"], f"lead {pol}{k}")
            seam(heat.insts[f"bar_{pol}"].ports[f"e{k}"], ref[f"{pol}{k}"].ports["e1"], f"bar {pol}{k}")
            n += 2
    if errors := guards.core_guard(top.kdb_cell):
        raise ValueError("core guard: " + "; ".join(errors))
    if errors := guards.device_guard(top.kdb_cell):
        raise ValueError("device guard: " + "; ".join(errors))
    print(f"{n} seams; guards: core {guards.CORE_PIECES} pieces, {guards.CORE_LOOPS} closed loops, no gap under "
          f"{guards.MIN_GAP_NM} nm; {sum(len(r[1]) for r in guards.corner_table())} corners at their radius; "
          f"{2 * len(geo.KS) * 2} heater ends inside their metal; heaters centred on their arms, heater-end vias on their "
          f"heaters, germanium on the photodiode body")
    return top


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(CHIP / "outputs" / "layout.gds"))
    a = ap.parse_args()
    c = build()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_gds(out, with_metadata=True)
    print(f"wrote {out} top={c.name} cells={len(c.called_cells()) + 1}")
    from .cells import devices as dv

    for pol in ("te", "tm"):
        A = dv.arm_lines(pol)
        from .cells import route

        lu, ll = route.length(A["up"]), route.length(A["lo"])
        print(f"{pol}: arm lengths upper {lu:.2f} um, lower {ll:.2f} um, difference {ll - lu:.2f} um; "
              f"minimum radius upper {dv.arm_radius(pol, 'up'):.1f} um, lower {dv.arm_radius(pol, 'lo'):.1f} um")


if __name__ == "__main__":
    main()
