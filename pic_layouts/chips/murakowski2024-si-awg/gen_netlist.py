"""Generate netlist.yaml (schema pic-netlist/2) for the Murakowski et al. 2024 AWG from config/discs.yaml, config/strip.yaml,
config/logos.yaml and plan.py.

The 127 arms repeat one pattern (spiral + two routes), so the netlist is generated; netlist.yaml is this script's output
and is not edited by hand. Run from the repository root:
    uv run python pic_layouts/chips/murakowski2024-si-awg/gen_netlist.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan  # noqa: E402
from cells import logos  # noqa: E402

CIT = "p.3"
NOT_ON_WAFER = "not functional on this wafer (no Ge, doping or metal, p.4)"
LOGO_NAMES = {
    "logo_nasa": ("NASA logo", "NASA insignia: disc, lettering, orbit and vector; the stars are not drawn"),
    "logo_psi": ("Phase Sensitive Innovations logo", "square with a wave"),
    "logo_sandia": ("Sandia National Laboratories logo", "rounded frame with the emblem"),
    "logo_jpl": ("JPL logo", "block lettering"),
}


def _cfg(name: str) -> dict:
    return yaml.safe_load((HERE / "config" / name).read_text(encoding="utf-8"))


def main() -> int:
    arms = plan.arms()
    strip = _cfg("strip.yaml")
    sites = strip["sites"]
    site_x = [sites["x0_px"] + sites["pitch_px"] * i for i in range(plan.N_OUT)]
    logo_shapes = logos.shapes(_cfg("logos.yaml"))
    rows = sorted({a["row"] for a in arms})
    nl: dict = {
        "schema": "pic-netlist/2",
        "chip": {"id": "murakowski2024_si_awg", "name": "Silicon AWG spectrometer chip, 127 arms (passive die)"},
        "categories": {
            "io": {"name": "Optical I/O", "color": "#90a4ae", "desc": "input and output waveguides"},
            "star": {"name": "Star coupler", "color": "#40c4ff", "desc": "slab free-propagation regions of the AWG"},
            "delay": {"name": "Delay spiral", "color": "#ffd740", "desc": "double spiral delay line, one per arm"},
            "phase": {"name": "Phase shifter", "color": "#69f0ae", "desc": "PIN phase-adjustment segments"},
            "pd": {"name": "Photodiode", "color": "#b388ff", "desc": "germanium photodiodes at the AWG outputs"},
            "wg": {"name": "Waveguide", "color": "#4dd0e1", "desc": "arm and output routing waveguides"},
            "logo": {"name": "Logo", "color": "#05bcc3", "desc": "logos on the die, not part of the circuit"},
        },
        "blocks": [{"id": "star_in", "name": "Input star coupler", "color": "#40c4ff",
                    "desc": "single input waveguide into a 1 x 127 slab star coupler",
                    "source": "[paper: p.2 Fig. 2; p.3 single optical input]", "gds_path": ["/star_in"]}]
        + [{"id": f"row{r:02d}", "name": f"Arrayed waveguides, spiral row {r}", "short": f"Spiral row {r}",
            "color": "#ffd740",
            "desc": (f"{sum(1 for a in arms if a['row'] == r)} arms with their delay spirals; row {r} of 11 counted "
                     "from the top of the picture"),
            "source": "[paper: p.2 Fig. 2; p.3 127 waveguides] [measured: spiral row on Fig. 8 p.5]",
            "gds_path": [f"/row{r:02d}"]} for r in rows]
        + [{"id": "star_out", "name": "Output star coupler", "color": "#40c4ff",
            "desc": "127 x 51 slab star coupler with 51 output waveguides",
            "source": "[paper: p.2 Fig. 2; p.3 51 photodiodes]", "gds_path": ["/star_out"]},
           {"id": "pd_bus", "name": "Output waveguides to the photodiode sites", "short": "Output waveguides",
            "color": "#4dd0e1",
            "desc": ("51 waveguides from the output star coupler down the output fan, west along the output bus and "
                     "down to the 51 photodiode sites near the bottom edge of the die"),
            "source": "[paper: p.3 51 photodiodes] [measured: output fan, bus band and site row, Fig. 8 p.5] "
                      "[assumed] bus track pitch and fan geometry",
            "gds_path": ["/pd_bus"]},
           {"id": "logos", "name": "Logos", "color": "#05bcc3",
            "desc": "four logos below the spiral rows, rebuilt shape by shape from the picture",
            "source": "[measured: Fig. 8 p.5]", "gds_path": ["/logos"]},
           {"id": "active", "name": "Active devices (described, not drawn)", "short": "Active devices",
            "color": "#b388ff",
            "desc": f"described in the paper; {NOT_ON_WAFER}",
            "source": "[paper: p.3; p.4 Section IV-B]"}],
        "instances": [],
        "connections": [],
        "stated_counts": {
            "arms": {"count": plan.N_ARMS, "category": "delay",
                     "source": "[paper: p.3 \"we chose 127 waveguides\"] one delay spiral per arm"},
            "photodiodes": {"count": plan.N_OUT, "category": "pd", "source": "[paper: p.3 integrated PDs (51)]"},
        },
        "schematic": {"dx": 130, "dy": 40, "block_frames": True, "title": True, "views": True},
    }
    inst = nl["instances"]
    conns = nl["connections"]
    inst.append({"id": "input_wg", "name": "Input waveguide", "short": "IN", "category": "io",
                 "block": "star_in", "symbol": "edge", "ports": ["o1", "o2"], "conf": "I",
                 "bbox_px": [66, 1750, 77, 1770],
                 "source": f"[paper: {CIT} single optical connection; p.5 polarization-maintaining fiber] [measured: "
                           "faint line below the input slab, x 66-74 px, y 1750-1770 px, Fig. 8 p.5]",
                 "desc": "Single optical input, drawn straight down from the input star coupler as far as the picture "
                         "shows it (about 127 um). Its continuation to the fiber and the coupler type are not stated "
                         "or visible."})
    inst.append({"id": "sc_in", "name": "Input star coupler (1 x 127)", "short": "SC1", "category": "star",
                 "block": "star_in", "symbol": "splitter", "ports": {"input": ["o1"], "array": [
                     f"o{i}" for i in range(2, 129)]}, "conf": "I", "bbox_px": [48, 1643, 95, 1751],
                 "source": "[paper: p.2 Fig. 2] [measured: funnel neck of the left arm bundle at (71.5, 1645) px, "
                           "Fig. 8 p.5] [assumed: slab length equal to the measured output slab; Rowland geometry]",
                 "desc": "Slab free-propagation region below the neck of the left arm bundle. The picture shows the "
                         "funnel and neck but does not resolve the slab; its length is taken equal to the output "
                         "slab (103 px)."})
    for a in arms:
        n = a["k"] + 1
        x, y, r = a["x_px"], a["y_px"], a["r_px"]
        tag = " (shortest)" if a["k"] == 0 else (" (longest)" if a["k"] == plan.N_ARMS - 1 else "")
        inst.append({"id": a["spiral"], "name": f"Delay spiral, arm {n}{tag}", "short": f"A{n}",
                     "category": "delay", "block": a["block"], "symbol": "box", "ports": ["o1", "o2"], "conf": "L",
                     "bbox_px": [round(x - r, 1), round(y - r, 1), round(x + r, 1), round(y + r, 1)],
                     "source": f"[paper: {CIT} 127 waveguides] [measured: disc at ({x}, {y}) px, rim radius {r} px, "
                               f"row {a['row']} position {a['j'] + 1}]",
                     "desc": f"Double spiral delay of arm {n}; outer radius from the picture, turns not resolved. "
                             "Inner radius solved for the arm length (estimate; the picture shows a 23-28 px flat "
                             "centre)."})
        inst.append({"id": a["wg_in"], "name": f"Arm {n} input route", "category": "wg", "block": a["block"],
                     "ports": ["o1", "o2"], "schematic": False,
                     "source": "[measured: left bundle lane and bus line on Fig. 8 p.5] [assumed] track order"})
        inst.append({"id": a["wg_out"], "name": f"Arm {n} output route", "category": "wg", "block": a["block"],
                     "ports": ["o1", "o2"], "schematic": False,
                     "source": "[measured: bus line and right bundle lane on Fig. 8 p.5] [assumed] track order"})
    inst.append({"id": "sc_out", "name": "Output star coupler (127 x 51)", "short": "SC2", "category": "star",
                 "block": "star_out", "symbol": "combiner", "ports": {"array": [f"o{i}" for i in range(1, 128)],
                                                                      "output": [f"o{i}" for i in range(128, 179)]},
                 "conf": "I", "bbox_px": [1591, 1643, 1639, 1751],
                 "source": "[paper: p.2 Fig. 2; p.3 51 photodiodes] [measured: neck at y 1645 px, dark slab y "
                           "1650-1748 px centred at x 1613 px, output fan apex at (1612, 1748) px, Fig. 8 p.5] "
                           "[assumed: arc shape (Rowland geometry), port pitches]",
                 "desc": "Slab free-propagation region below the neck of the right arm bundle; slab extent from the "
                         "picture. Its 51 outputs on the lower arc feed the output waveguides."})
    for i in range(plan.N_OUT):
        inst.append({"id": f"wg_pd_{i:02d}", "name": f"Output waveguide {i + 1} to photodiode site {i + 1}",
                     "category": "wg", "block": "pd_bus", "ports": ["o1", "o2"], "schematic": False,
                     "source": f"[paper: p.3 51 photodiodes] [measured: output fan, bus band y 1799-1830 px, site at "
                               f"({site_x[i]:.1f}, {sites['y_px']}) px, Fig. 8 p.5] [assumed] track order, bus "
                               "pitch and fan geometry"})
    for lid, shp in logo_shapes.items():
        nm, what = LOGO_NAMES[lid]
        b = unary_union(list(shp.values())).bounds
        inst.append({"id": lid, "name": nm, "category": "logo", "block": "logos", "schematic": False,
                     "bbox_px": [round(v, 1) for v in b],
                     "source": "[measured: Fig. 8 p.5] rebuilt shape by shape (config/logos.yaml)",
                     "desc": f"{what}; {' and '.join(c for k, c in (('LOGO', 'cyan'), ('LOGO_ACCENT', 'green')) if k in shp)} "
                             "shapes as pictured. Logos are trademarks of their owners, drawn as they appear on the "
                             "pictured die; no endorsement implied."})
    inst.append({"id": "pin_shifters", "name": "PIN phase-adjustment segments (127 x 2 mm)", "short": "PIN x127",
                 "category": "phase", "block": "active", "symbol": "phase", "count": plan.N_ARMS,
                 "withheld": f"{NOT_ON_WAFER}; plan view and position along each arm not fixed by any source",
                 "source": "[paper: p.3 one 2 mm PIN segment in each of the 127 waveguides, full 2 pi below 8 V]",
                 "desc": f"Described in the paper; {NOT_ON_WAFER}. Plan view and position along each arm are not "
                         "fixed by any source, so no layout is drawn. One entry stands for all 127 segments."})
    inst.append({"id": "photodiodes", "name": "Germanium photodiodes (51)", "short": "PD x51", "category": "pd",
                 "block": "active", "symbol": "pd", "count": plan.N_OUT,
                 "withheld": f"{NOT_ON_WAFER}; photodiode plan view not fixed by any source (sites measured)",
                 "bbox_px": [round(site_x[0] - 5, 1), round(sites["y_px"] - 5, 1), round(site_x[-1] + 5, 1),
                             round(sites["y_px"] + 5, 1)],
                 "source": "[paper: p.3 integrated PDs (51); p.2 Fig. 2] [measured: 51 sites at "
                           f"{sites['pitch_px']:.2f} px pitch, x {site_x[0]:.0f}-{site_x[-1]:.0f} px, y "
                           f"{sites['y_px']} px, Fig. 8 p.5]",
                 "desc": f"Described in the paper; {NOT_ON_WAFER}. The 51 sites are fixed on the picture and the "
                         "output waveguides end there; the photodiode plan view is not fixed by any source, so no "
                         "layout is drawn. One entry stands for all 51."})
    conns.append({"from": "input_wg.o2", "to": "sc_in.o1",
                  "source": "[paper: p.2 Fig. 2; p.3 single optical connection]"})
    for a in arms:
        n = a["k"] + 1
        conns.append({"from": f"sc_in.{a['sc_in_port']}", "to": f"{a['spiral']}.o1", "via": a["wg_in"],
                      "note": f"arm {n}",
                      "source": "[paper: p.2 Fig. 2 arrayed waveguides] [measured: arm order by disc size, Fig. 8]"})
        conns.append({"from": f"{a['spiral']}.o2", "to": f"sc_out.{a['sc_out_port']}", "via": a["wg_out"],
                      "note": f"arm {n}",
                      "source": "[paper: p.2 Fig. 2 arrayed waveguides] [measured: arm order by disc size, Fig. 8]"})
    for i in range(plan.N_OUT):
        conns.append({"from": f"sc_out.o{plan.N_ARMS + 1 + i}", "to": "photodiodes", "via": f"wg_pd_{i:02d}",
                      "note": f"output {i + 1}, photodiode site {i + 1}",
                      "source": "[paper: p.2 Fig. 2; p.3 integrated PDs (51)] [measured: site row, Fig. 8 p.5]"})
    out = HERE / "netlist.yaml"
    out.write_text("# Generated by gen_netlist.py from config/discs.yaml, strip.yaml, logos.yaml and plan.py; do not "
                   "edit by hand.\n"
                   "# Murakowski et al., IEEE JSTARS 17, 16100 (2024), doi 10.1109/JSTARS.2024.3452033; picture Fig. 8 p.5.\n"
                   + yaml.safe_dump(nl, sort_keys=False, width=120, allow_unicode=False), encoding="utf-8")
    print("wrote", out.name, len(inst), "instances", len(conns), "connections")
    return 0


if __name__ == "__main__":
    sys.exit(main())
