"""Generate netlist.yaml (schema pic-netlist/2) of the Fandino et al. monolithic InP microwave photonic filter chip.

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances, connections and picture
boxes come from the placement plan (blocks/plan.py: config/placement.yaml measured anchors + config/cells.yaml
dimensions), the same geometry the build draws; bbox_px are image px of references/fig1d.png. Withheld: the five
spot-size converters on the left facet and the two on the right facet (taper plan views not resolved), the
termination of the 3 dB coupler stub, the substrate (n-side) return, the blue layer seen in the metal-free gaps at the
laser east ends, the gold segment on the west MZM arm, the four dots on the
lower-arm heater leads and the illegible text. The waveguide bundles along the north and south die edges are drawn
(block edge) as unconnected guides.

Run from the repository root:
    uv run python -m pic_layouts.chips.fandino2016-inp-mwp-filter.netlist_gen
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "fandino2016_inp_mwp_filter"

CATS = {
    "laser": ("Laser", "#ff5252", "tunable DBR laser with four section electrodes"),
    "mod": ("Modulator section", "#69f0ae", "electro-optic phase section (MZM arm, phase modulator)"),
    "heater": ("Heater", "#ffd740", "thermo-optic heater on a racetrack, a filter arm or the 2 x 3 MZI arm"),
    "mmi": ("MMI", "#40c4ff", "multimode interference coupler (splitters, combiners, 3 dB couplers, taps)"),
    "cpl": ("Ring coupler", "#82b1ff", "custom 2 x 2 MMI with a tapered body coupling a racetrack to a filter arm"),
    "crossing": ("Crossing", "#b388ff", "waveguide crossing"),
    "pd": ("Photodiode", "#ea80fc", "waveguide photodiode with its contact"),
    "io": ("Optical I/O", "#90a4ae", "spot-size converter or facet guide end (plan view not resolved)"),
    "term": ("Termination", "#78909c", "end of an unused port"),
    "wg": ("Waveguide", "#4dd0e1", "routed waveguides"),
    "pad": ("Pad", "#ffab40", "DC pad (north and south rows) or RF pad (east column)"),
    "trace": ("Metal lead", "#ffcc80", "pad-to-device lead or RF line"),
    "mark": ("Text and marks", "#b0bec5", "text, logo and marks seen on the die, not connected"),
}
BLOCKS = [
    ("laser1", "Tunable laser TL 1", "#ff5252", "[paper: p.3 tunable DBR laser TL 1 feeds the MZM] [measured: laser bar with four section electrodes]"),
    ("laser2", "Tunable laser TL 2", "#ff5252", "[paper: p.3 an extra tunable DBR laser; p.4 Fig. 1(b) TL 2 feeds the PM] [measured: laser bar with four section electrodes]"),
    ("mzm", "Dual-drive MZM", "#69f0ae", "[paper: p.3 symmetric MZI with one electro-optic phase shifter on each arm; p.9 driven through RF pads 2 and 3]"),
    ("pmod", "Phase modulator", "#69f0ae", "[paper: p.3 phase modulator; p.4 Fig. 1(b) fed by TL 2]"),
    ("ramzi", "RAMZI filter", "#40c4ff", "[paper: p.3-4 symmetric MZI loaded with rings, two 3 dB couplers, tapered-body MMI ring couplers, thermo-optic heaters; p.9 six heaters] [atlas: cmp_lit_fandino2016_ramzi_filter]"),
    ("coupler", "3 dB coupler", "#40c4ff", "[paper: p.4 Fig. 1(b) 3 dB coupler joining the Input waveguide and the PM line before the filter]"),
    ("rx", "Photodiode 4", "#ea80fc", "[paper: p.3 the filtered signal is routed to an on-chip photodetector (PD 4); p.4 Fig. 1(b) RF pad 1]"),
    ("mzi23", "2 x 3 MZI with photodiodes", "#ffd740", "[paper: p.3 tunable 2x3 MZI with three DC photodiodes at its output; p.4 Fig. 1(b) two DC pads, taps to Aux. out 1-3 and PD 1-3]"),
    ("io", "Facet couplers", "#90a4ae", "[paper: p.9 angled spot-size converters on the left facet; p.3 Input and Output waveguides] [atlas: cmp_lit_fandino2016_ssc]"),
    ("routes", "Interconnect waveguides", "#4dd0e1", "[measured: waveguides followed on the picture between the blocks, with their crossings]"),
    ("edge", "Waveguide bundles along the die edges", "#4dd0e1", "[measured: four lines at each corner fan, facet to facet along the north and south edges; run positions estimated, the band is saturated] [paper: p.4 Fig. 1(c) draws grey waveguide bundles along both edges; not described in the text]"),
    ("metal", "Pads, leads and RF lines", "#ffab40", "[paper: p.9 DC pads on the upper and lower facets, RF pads close to the right facet, wire bonded] [measured: pads, leads and RF lines on the picture]"),
    ("marks", "Text and marks on the die", "#b0bec5", "[measured: text and logo on the picture; not described in the paper]"),
]
EDGE_SRC = {  # picture evidence of the edge bundle guides, per side
    "north": "[measured: facet ends and fan extents on 9x enhanced crops; the north-east fan passes outside the laser 2"
             " corner, no crossing] [estimate: run position inside the saturated band, 1 px pitch; split of the fan"
             " envelope into the four guides]",
    "south": "[measured: facet ends and fan extents on 9x enhanced crops; the south-east rise over x 570-672 px and the run"
             " envelope y 507.6-517.4 px over x 672-715 px] [estimate: run position west of x 570 px inside the saturated"
             " band, 1 px pitch; split of the envelope into the four guides]",
}
GDS_BLOCKS = {"laser1", "laser2", "mzm", "pmod", "ramzi", "coupler", "rx", "mzi23", "routes", "edge", "metal", "marks"}

DEV = {  # id: (name, short, category, symbol, source, desc)
    "tl1": ("Tunable DBR laser 1 (TL 1)", "TL1", "laser", "laser", "[paper: p.3 TL 1, a tunable DBR laser, feeds the MZM; p.6 Fig. 3 caption, current into the phase section (PS) of TL 1 shifts the response] [measured: laser bar x 232-401 px; four section electrodes, each a contact strip on the ridge joined to its pad box, split at the gaps in the bright bar]", "Four section electrodes, each a contact strip on the waveguide ridge joined to its pad box (section 3 also runs east under the gap to section 4); a phase section is stated (p.6 Fig. 3 caption, p.7), which electrode it is and the other sections' roles are not stated; active and grating regions not resolved"),
    "tl2": ("Tunable DBR laser 2 (TL 2)", "TL2", "laser", "laser", "[paper: p.3 an extra tunable DBR laser; p.4 Fig. 1(b) TL 2 feeds the PM] [measured: laser bar x 422-592 px; four section electrodes, each a contact strip on the ridge joined to its pad box, split at the gaps in the bright bar]", "Four section electrodes, each a contact strip on the waveguide ridge joined to its pad box (section 3 also runs east under the gap to section 4); section roles not stated"),
    "mzm_split": ("MZM input splitter", "SPL", "mmi", "splitter", "[paper: p.3 symmetric MZI] [measured: widened band y 113-125 px] [assumed] 1 x 2 MMI: the splitter type is not stated", ""),
    "mzm_ps1": ("MZM phase shifter, west arm (RF pad 2)", "PS1", "mod", "phase", "[paper: p.3 electro-optic phase shifter on each arm; p.9 RF pads 2 and 3 drive the two MZM ports] [measured: electrode x 713.5 px, gold y 197-288 px]", ""),
    "mzm_ps2": ("MZM phase shifter, east arm (RF pad 3)", "PS2", "mod", "phase", "[paper: p.3 electro-optic phase shifter on each arm; p.9 RF pads 2 and 3] [measured: electrode x 727 px, y 150-245 px]", ""),
    "mzm_comb": ("MZM output coupler", "MMI", "mmi", "mmi", "[paper: p.3 symmetric MZI] [measured: merged band y 318-363 px with two outputs; body y 318-359 px]", "2 x 2 MMI: output 1 to the filter, output 2 to the 2 x 3 MZI"),
    "pm": ("Phase modulator (RF pad 4)", "PM", "mod", "phase", "[paper: p.3 phase modulator; p.4 Fig. 1(b) RF pad 4] [measured: electrode x 746.4 px, y 108-198 px]", ""),
    "rz_mmi_w": ("RAMZI 3 dB coupler, west (filter outputs)", "3dB", "mmi", "coupler", "[paper: p.3 two 3 dB couplers split and recombine the arms; Output and PD 4 leave here] [measured: band x 108-127.5 px]", ""),
    "rz_mmi_e": ("RAMZI 3 dB coupler, east (filter inputs)", "3dB", "mmi", "coupler", "[paper: p.3 two 3 dB couplers; the MZM signal and the Input line enter here] [measured: band x 612-640 px]", ""),
    "rz_c_ul": ("Ring coupler, upper-left racetrack", "C1", "cpl", "coupler", "[paper: p.4 custom 2x2 MMIs with a tapered body couple the rings to the arms] [measured: racetrack tangents x 152-312.4 px]", ""),
    "rz_c_ur": ("Ring coupler, upper-right racetrack", "C2", "cpl", "coupler", "[paper: p.4 tapered-body 2x2 MMI] [measured: racetrack vertices x 404.8 / 629.7 px]", ""),
    "rz_c_ll": ("Ring coupler, lower-left racetrack", "C3", "cpl", "coupler", "[paper: p.4 tapered-body 2x2 MMI] [measured: racetrack vertices x 119.9 / 344.1 px]", ""),
    "rz_c_lr": ("Ring coupler, lower-right racetrack", "C4", "cpl", "coupler", "[paper: p.4 tapered-body 2x2 MMI] [measured: racetrack vertices x 404.5 / 629.3 px]", ""),
    "rz_h_ul": ("Heater, upper-left racetrack", "H1", "heater", "phase", "[paper: p.4 thermo-optic heaters tune the ring and arm phases; p.9 six heaters] [measured: lead ends x 220.6 / 247.5 px on the racetrack top]", ""),
    "rz_h_ur": ("Heater, upper-right racetrack", "H2", "heater", "phase", "[paper: p.4, p.9 six heaters] [measured: lead ends x 504.0 / 530.6 px]", ""),
    "rz_h_ll": ("Heater, lower-left racetrack", "H3", "heater", "phase", "[paper: p.4, p.9 six heaters] [measured: lead ends x 219 / 247 px]", ""),
    "rz_h_lr": ("Heater, lower-right racetrack", "H4", "heater", "phase", "[paper: p.4, p.9 six heaters] [measured: lead ends x 503.5 / 530.5 px]", ""),
    "rz_h_au": ("Heater, upper filter arm", "H5", "heater", "phase", "[paper: p.4 relative phase of the MZI arms; p.9 six heaters] [measured: lead ends x 362.0 / 389.3 px on the upper arm]", ""),
    "rz_h_al": ("Heater, lower filter arm", "H6", "heater", "phase", "[paper: p.4, p.9 six heaters] [measured: lead ends x 361.5 / 388.9 px on the lower arm]", ""),
    "cpl3": ("3 dB coupler, Input and PM lines", "3dB", "mmi", "coupler", "[paper: p.4 Fig. 1(b) 3dB coupler] [measured: band x 652-654 px, body y 267-309 px]", "2 x 2 MMI; one output feeds the filter, the other ends in a short terminated stub"),
    "pd4": ("Photodiode 4 (RF pad 1)", "PD4", "pd", "pd", "[paper: p.3 on-chip photodetector PD 4 at the filter output; p.4 Fig. 1(b) RF pad 1] [measured: stub x 750.4 px, contact y 333 px]", "Absorber region not resolved; drawn as a waveguide stub with its contact"),
    "mzi_mmi2": ("2 x 3 MZI input coupler", "MMI", "mmi", "mmi", "[paper: p.4 Fig. 1(b) 2x3 MZI input coupler] [measured: band x 595-640 px]", "2 x 2 MMI: MZM output 2 and aux input 1 enter"),
    "mzi_mmi3": ("2 x 3 MZI output coupler", "MMI3", "mmi", "mmi", "[paper: p.3 tunable 2x3 MZI; p.4 Fig. 1(b) the third input joins at the output coupler] [measured: band x 388-463 px]", "3 x 3 MMI: delay arm, heated arm and aux input 2 enter; three outputs to the taps"),
    "mzi_h": ("Heater, 2 x 3 MZI arm", "H7", "heater", "phase", "[paper: p.3 tunable 2x3 MZI; p.4 Fig. 1(b) two DC pads] [measured: lead ends (512, 476) and (538, 476) px]", ""),
    "x1": ("Crossing of the 2 x 3 MZI delay arm", "X", "crossing", "crossing", "[measured: the delay arm crosses its own loop side at (477.5, 423) px at 55-60 deg]", "Crossing plan view not resolved"),
    "pdc1": ("Tap coupler 1", "TAP1", "mmi", "splitter", "[paper: p.4 Fig. 1(b) couplers to Aux. out 1 and PD 1] [measured: band x 322-345 px, one input, two outputs]", "1 x 2 MMI on the picture (Fig. 1(b) draws a 2 x 2 symbol)"),
    "pdc2": ("Tap coupler 2", "TAP2", "mmi", "splitter", "[paper: p.4 Fig. 1(b) couplers to Aux. out 2 and PD 2] [measured: band x 322-345 px]", "1 x 2 MMI on the picture"),
    "pdc3": ("Tap coupler 3", "TAP3", "mmi", "splitter", "[paper: p.4 Fig. 1(b) couplers to Aux. out 3 and PD 3] [measured: band x 322-345 px]", "1 x 2 MMI on the picture"),
    "pd1": ("Photodiode 1", "PD1", "pd", "pd", "[paper: p.3 three DC photodiodes at the 2x3 MZI output] [measured: stub x 297-312 px, contact x 303-308 px]", ""),
    "pd2": ("Photodiode 2", "PD2", "pd", "pd", "[paper: p.3 three DC photodiodes] [measured]", ""),
    "pd3": ("Photodiode 3", "PD3", "pd", "pd", "[paper: p.3 three DC photodiodes] [measured]", ""),
}
CROSS = {
    "x_in": "Input line over the PD 4 line",
    "x_c682": "3 dB coupler output over MZM output 1",
    "x_o2_pm": "PM line over MZM output 2",
    "x_o2_pd4": "PD 4 line over MZM output 2",
    "x_o2_a1": "Aux input 1 over MZM output 2",
    "x_o2_a2": "Aux input 2 over MZM output 2",
    "x_r_a2": "Aux input 2 over the MZM output 2 return",
}
FACET = {  # id: (name, short, category, source, withheld reason)
    "ssc_out": ("Spot-size converter, Output", "Out", "io", "[paper: p.3 Output waveguide to a spot-size converter on the same facet as Input; p.9 angled SSCs with vertical and lateral tapers] [atlas: cmp_lit_fandino2016_ssc]",
                "angled spot-size converter at the left facet (guide at 7.4 deg over x 14-50 px); taper plan view not resolved, the guide is drawn to the facet"),
    "ssc_in": ("Spot-size converter, Input", "In", "io", "[paper: p.3 Input waveguide to a spot-size converter; p.9] [atlas: cmp_lit_fandino2016_ssc]",
               "angled spot-size converter at the left facet (7.9 deg over x 14-50 px); taper plan view not resolved"),
    "ssc_ao1": ("Spot-size converter, aux output 1", "AO1", "io", "[paper: p.4 Fig. 1(b) Aux. out 1] [measured: angled guide end at the left facet y 396 px]",
                "angled guide end at the left facet; converter plan view not resolved"),
    "ssc_ao2": ("Spot-size converter, aux output 2", "AO2", "io", "[paper: p.4 Fig. 1(b) Aux. out 2] [measured: angled guide end at the left facet y 428 px]",
                "angled guide end at the left facet; converter plan view not resolved"),
    "ssc_ao3": ("Spot-size converter, aux output 3", "AO3", "io", "[paper: p.4 Fig. 1(b) Aux. out 3] [measured: angled guide end at the left facet y 460 px]",
                "angled guide end at the left facet; converter plan view not resolved"),
    "ssc_ai1": ("Spot-size converter, aux input 1", "AI1", "io", "[paper: p.4 Fig. 1(c) converter symbols at the right facet on these guides; Fig. 1(b) auxiliary input of the 2x3 MZI] [measured: straight guide at 6.8 deg from x 733 px to the facet]",
                "angled spot-size converter at the right facet (guide at 6.8 deg over x 733-774 px); taper plan view not resolved, the guide is drawn to the die box"),
    "ssc_ai2": ("Spot-size converter, aux input 2", "AI2", "io", "[paper: p.4 Fig. 1(c) converter symbols at the right facet on these guides; Fig. 1(b) auxiliary input of the 2x3 MZI] [measured: straight guide at 6.8 deg from x 733 px to the facet]",
                "angled spot-size converter at the right facet (guide at 6.8 deg over x 733-774 px); taper plan view not resolved, the guide is drawn to the die box"),
    "term_c3": ("Termination of the 3 dB coupler stub", "T", "term", "[measured: the unused upper-left port of the 3 dB coupler runs up x 648.4-648.6 px and ends in an orange tip at y 228-238 px]",
                "termination at the stub tip (orange on the picture, possibly an absorber); shape and layer not resolved"),
}


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=True)


def fmt(d: dict) -> str:
    parts = []
    for k, v in d.items():
        if isinstance(v, str):
            parts.append(f"{k}: {q(v)}")
        elif isinstance(v, bool):
            parts.append(f"{k}: {'true' if v else 'false'}")
        elif isinstance(v, list):
            parts.append(f"{k}: [{', '.join(q(x) if isinstance(x, str) else repr(x) for x in v)}]")
        elif isinstance(v, dict):
            parts.append(f"{k}: {fmt(v)}")
        else:
            parts.append(f"{k}: {v}")
    return "{" + ", ".join(parts) + "}"


def bb_px(b: tuple[float, float, float, float]) -> list[float]:
    x0, y0, x1, y1 = geom.bbox_um_to_px(b)
    return [round(float(min(x0, x1)), 1), round(float(min(y0, y1)), 1), round(float(max(x0, x1)), 1),
            round(float(max(y0, y1)), 1)]


def pts_bb(P, w: float) -> tuple[float, float, float, float]:
    P = np.asarray(P, float)
    return (float(P[:, 0].min() - w / 2), float(P[:, 1].min() - w / 2), float(P[:, 0].max() + w / 2),
            float(P[:, 1].max() + w / 2))


def _ports(d) -> dict:
    o = sorted(p for p in d.ports if p.startswith("o"))
    e = sorted(p for p in d.ports if p.startswith("e"))
    out = {}
    if o:
        out["optical"] = o
    if e:
        out["electrical"] = e
    return out


def _wname(wid: str, frm: str, to: str) -> str:
    def lc(t: str) -> str:  # lower-case the first word unless it is an acronym or a number
        return t if len(t) > 1 and (t[1].isupper() or t[0].isdigit()) else t[0].lower() + t[1:]

    def word(e: str) -> str:
        i = e.split(".")[0]
        if i in DEV:
            return lc(DEV[i][0].split(" (")[0])
        if i in CROSS:
            return f"crossing ({lc(CROSS[i])})"
        if i in FACET:
            return lc(FACET[i][0])
        return "facet"

    return f"Waveguide from {word(frm)} to {word(to)}"


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks.assemble import net_name
    from .blocks.plan import plan

    p = plan()
    cfg = chipcfg.active().load("placement.yaml")
    marks = chipcfg.active().load("marks.yaml")
    wgw = float(chipcfg.active().load("cells.yaml")["xsection"]["wg_width"])
    L: list[str] = []
    w = L.append
    w("# Netlist of the Fandino et al. monolithic InP microwave photonic filter chip (schema pic-netlist/2; reference:")
    w("# pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one. Instance id = GDS")
    w("# instance name. Locators: arXiv copy 1612.06999 of Fandino et al., Nature Photonics (2016),")
    w("# doi:10.1038/nphoton.2016.233. bbox_px: image px of Fig. 1(d) (references/fig1d.png), computed from the picture")
    w("# measurements (config/placement.yaml) and the cell dimensions (config/cells.yaml) through blocks/plan.py, not read")
    w("# back from the GDS. Optical connections follow the light; route pieces end at device ports or crossings.")
    w("schema: pic-netlist/2")
    w(f"chip: {fmt({'id': TOP, 'name': 'Monolithic InP microwave photonic filter (Fandino et al. 2016)'})}")
    w("\ncategories:")
    for k, (n, c, dsc) in CATS.items():
        w(f"  {k}: {fmt({'name': n, 'color': c, 'desc': dsc})}")
    w("\nblocks:")
    for bid, n, c, src in BLOCKS:
        e = {"id": bid, "name": n, "color": c, "source": src}
        if bid in GDS_BLOCKS:
            e["gds_path"] = [f"/{bid}"]
        w(f"  - {fmt(e)}")
    w("\ninstances:")
    n_inst = 0
    for did, (n, sh, cat, sym, src, dsc) in DEV.items():
        d = p.devs[did]
        e = {"id": did, "name": n, "short": sh, "category": cat, "block": d.block, "symbol": sym, "ports": _ports(d),
             "conf": "L", "bbox_px": bb_px(d.bbox), "source": src}
        if dsc:
            e["desc"] = dsc
        w(f"  - {fmt(e)}")
        n_inst += 1
    for did, n in CROSS.items():
        d = p.devs[did]
        w(f"  - {fmt({'id': did, 'name': 'Crossing, ' + n, 'short': 'X', 'category': 'crossing', 'block': d.block, 'symbol': 'crossing', 'ports': _ports(d), 'conf': 'L', 'bbox_px': bb_px(d.bbox), 'source': '[measured: crossing on the picture] [assumed] plain crossing of two straights: the crossing plan view is not resolved'})}")
        n_inst += 1
    fac = cfg["facets"]
    for fid, (n, sh, cat, src, why) in FACET.items():
        e = {"id": fid, "name": n + " (not drawn)", "short": sh, "category": cat, "block": "io" if cat == "io" else "coupler",
             "symbol": "edge" if cat == "io" else "terminator", "ports": ["o1"], "withheld": why,
             "source": src}
        w(f"  - {fmt(e)}")
        n_inst += 1
    # other withheld parts
    extra = [
        {"id": "tl1_mark", "name": "Blue layer at the east end of laser 1 (not drawn)", "short": "M", "category": "mark", "block": "laser1", "symbol": "box",
         "withheld": "blue seen on the ridge where the contact metal stops: the gap between sections 3 and 4 (x 381-385 px) and the ridge east of section 4 (x 393-401 px), y 70-77 px; the metal gaps are drawn, the blue layer itself (the blue band under the laser rows in Fig. 1(c) p.4) is not: its process layer and function are not stated",
         "source": "[measured: half-level edges along the laser 1 bar] [paper: p.4 Fig. 1(c) blue band under the laser rows] function not stated, geometry withheld"},
        {"id": "tl2_mark", "name": "Blue layer at the east end of laser 2 (not drawn)", "short": "M", "category": "mark", "block": "laser2", "symbol": "box",
         "withheld": "blue seen on the ridge where the contact metal stops: the gap between sections 3 and 4 (x 571-575 px) and the ridge east of section 4 (x 583-591 px), y 62-70 px; the metal gaps are drawn, the blue layer itself (Fig. 1(c) p.4) is not: its process layer and function are not stated",
         "source": "[measured: half-level edges along the laser 2 bar] [paper: p.4 Fig. 1(c) blue band under the laser rows] function not stated, geometry withheld"},
        {"id": "mzm_gold_w", "name": "Gold segment on the west MZM arm (not drawn)", "short": "M", "category": "mark", "block": "mzm", "symbol": "box",
         "withheld": "short gold segment on the west MZM arm at x 710-717 px, y 151-160 px, separated from the electrode (gold from y 197 px) by bare guide (y 163-196 px); identity not resolved",
         "source": "[measured: colour along the arm, R-B of the brightest px in 3 px steps] [assumed] identity not resolved, geometry withheld"},
        {"id": "heater_lead_dots", "name": "Bright dots on the lower-arm heater leads (not drawn)", "short": "D", "category": "mark", "block": "metal", "symbol": "box", "count": 4,
         "withheld": "four bright yellow dots on the two leads of the lower filter arm heater at (361.5, 256), (388.5, 263), (361.5, 280.5) and (388.5, 285.5) px; no waveguide crosses there; identity not resolved",
         "source": "[measured: 5x crop of the lower-arm heater leads] [assumed] identity not resolved, geometry withheld"},
        {"id": "substrate_return", "name": "Substrate (n-side) return of lasers, modulators and photodiodes (not drawn)", "short": "GND", "category": "pad", "block": "metal", "symbol": "box",
         "withheld": "non-insulating n-doped substrate (p.9): the common n-side contact is not on the picture (back side or not shown); each device's p-side lead is drawn",
         "source": "[paper: p.9 non-insulating InP platform, n-doped substrate]"},
        {"id": "mark_text_green", "name": "Illegible green text near the logo (not drawn)", "short": "T", "category": "mark", "block": "marks", "symbol": "box",
         "withheld": "two faint green glyphs at x 617-632 px, y 92-122 px; not legible", "source": "[measured: 5x grid crop] [assumed] text not legible, geometry withheld"},
    ]
    for e in extra:
        w(f"  - {fmt(e)}")
        n_inst += 1
    # pads
    for did, d in p.devs.items():
        if d.kind not in ("pad", "pad_rf"):
            continue
        if d.kind == "pad":
            row = "north" if did.startswith("pad_t") else "south"
            n = f"DC pad {row} {int(did[5:])}"
            src = "[paper: p.9 DC pads on the upper and lower facets] [measured: pad on a 5x grid crop]"
        else:
            n = f"RF pad {did[-1]}"
            src = "[paper: p.4 Fig. 1(b) RF pads 1-4 (1: PD 4, 2-3: MZM arms, 4: PM); p.9 close to the right facet] [measured: round pad] numbered by function from Fig. 1(b) and p.9; on the die they run south to north (Fig. 1(b) draws them top to bottom); which MZM arm is pad 2 and which pad 3 is [assumed] (pad 2 west arm)"
        w(f"  - {fmt({'id': did, 'name': n, 'short': did[4:].upper(), 'category': 'pad', 'block': 'metal', 'symbol': 'pad', 'ports': ['e1'], 'conf': 'L', 'bbox_px': bb_px(d.bbox), 'source': src})}")
        n_inst += 1
    # wires
    rcfg = cfg["routes"]
    for wi in p.wires:
        r = rcfg[wi.id]
        if wi.block == "edge":  # unconnected bundle guides, facet to facet
            side, k = ("north", wi.id[-1]) if wi.id.startswith("edge_n") else ("south", wi.id[-1])
            e = {'id': wi.id, 'name': f'Edge waveguide, {side} bundle {k} (facet to facet, not connected)', 'short': 'w',
                 'category': 'wg', 'block': 'edge', 'symbol': 'box', 'ports': {'optical': ['o1', 'o2']}, 'conf': 'L',
                 'bbox_px': bb_px(pts_bb(wi.pts, wgw)),
                 'source': EDGE_SRC[side],
                 'desc': 'not part of the paper circuit; Fig. 1(c) p.4 draws the bundle'}
            w(f"  - {fmt(e)}")
            n_inst += 1
            continue
        frm = r["from"] if isinstance(r["from"], str) else _facet_of(fac, r["from"])
        to = r["to"] if isinstance(r["to"], str) else _facet_of(fac, r["to"])
        src = "[measured: waveguide followed on the picture; waypoints config/placement.yaml]"
        if "ring" in r:
            src = "[paper: p.3 ring resonators of the same perimeter; p.4 FSR 20 GHz] [measured: racetrack top and turn vertices; circular turns as measured]"
        e = {'id': wi.id, 'name': _wname(wi.id, frm, to), 'short': 'w', 'category': 'wg', 'block': wi.block, 'symbol': 'box', 'conf': 'L', 'bbox_px': bb_px(pts_bb(wi.pts, wgw)), 'source': src}
        if wi.id in LOOPS:
            e.update(name=LOOPS[wi.id], short='loop', ports={'optical': ['o1', 'o2']})
        w(f"  - {fmt(e)}")
        n_inst += 1
    for t in p.traces:
        kind = "RF line" if t.rf else "Lead"
        dev, term = t.to.split(".")
        dname = DEV[dev][0].split(" (")[0]
        dname = dname if len(dname) > 1 and (dname[1].isupper() or dname[0].isdigit()) else dname[0].lower() + dname[1:]
        pname = (f"DC pad {'north' if t.pad.startswith('pad_t') else 'south'} {int(t.pad[5:])}" if not t.rf
                 else f"RF pad {t.pad[-1]}")
        w(f"  - {fmt({'id': t.id, 'name': f'{kind} from {pname} to {dname}, terminal {term[1:]}', 'short': 't', 'category': 'trace', 'block': 'metal', 'symbol': 'box', 'conf': 'L', 'bbox_px': bb_px(pts_bb(t.pts, t.width)), 'source': '[measured: lead followed on 4-8x enhanced crops; waypoints +-1.5 px]'})}")
        n_inst += 1
    for mid, m in marks["text"].items():
        w(f"  - {fmt({'id': mid, 'name': 'Text ' + q(m['text'])[1:-1], 'short': 'T', 'category': 'mark', 'block': 'marks', 'symbol': 'box', 'conf': 'L', 'bbox_px': [float(v) for v in m['box']], 'source': '[measured: glyph box on a 5x grid crop]'})}")
        n_inst += 1
    for mid, m in (marks.get("frames") or {}).items():
        w(f"  - {fmt({'id': mid, 'name': 'Logo frame', 'short': 'F', 'category': 'mark', 'block': 'marks', 'symbol': 'box', 'conf': 'L', 'bbox_px': [float(v) for v in m['box']], 'source': '[measured: orange frame on a 5x grid crop]'})}")
        n_inst += 1

    w("\nconnections:")
    for wi in p.wires:
        r = rcfg[wi.id]
        if wi.block == "edge":
            continue
        frm = r["from"] if isinstance(r["from"], str) else _facet_of(fac, r["from"]) + ".o1"
        to = r["to"] if isinstance(r["to"], str) else _facet_of(fac, r["to"]) + ".o1"
        a, b = (to, frm) if wi.id in REVERSE else (frm, to)
        if wi.id in LOOPS:  # a loop between two ports of one crossing: listed as a device with two connections
            o_a, o_b = (f"{wi.id}.o2", f"{wi.id}.o1") if wi.id in REVERSE else (f"{wi.id}.o1", f"{wi.id}.o2")
            w(f"  - {fmt({'from': a, 'to': o_a, 'source': '[measured: the delay arm leaves the crossing and returns to it]'})}")
            w(f"  - {fmt({'from': o_b, 'to': b, 'source': '[measured: the delay arm leaves the crossing and returns to it]'})}")
            continue
        w(f"  - {fmt({'from': a, 'to': b, 'via': wi.id, 'source': 'measured: route followed on the picture'.join(['[', ']'])})}")
    for t in p.traces:
        w(f"  - {fmt({'from': f'{t.pad}.e1', 'to': t.to, 'via': t.id, 'kind': 'electrical', 'net': f'metal/{net_name(t.id, t.to)}', 'source': '[measured: lead followed on the picture]'})}")

    w("\nstated_counts:")
    sc = [
        ("lasers", 2, "laser", None, "[paper: p.3 TL 1 and an extra tunable DBR laser]"),
        ("photodiodes", 4, "pd", None, "[paper: p.3 PD 4 and three DC photodiodes at the 2x3 MZI output]"),
        ("rf_pads", 4, None, "^pad_rf", "[paper: p.4 Fig. 1(b) RF pads 1-4; p.9 up to 4 RF pads]"),
        ("ramzi_heaters", 6, None, "^rz_h_", "[paper: p.9 the 6 thermo-optic heaters of the RAMZI filter]"),
        ("ramzi_3db_couplers", 2, None, "^rz_mmi_", "[paper: p.3 two 3 dB couplers split and recombine the signal]"),
        ("mzm_phase_shifters", 2, None, "^mzm_ps", "[paper: p.3 a couple of electro-optic phase shifters, one on each arm]"),
        ("mzi23_photodiodes", 3, None, "^pd[1-3]$", "[paper: p.3 three DC photodiodes located at the 2x3 MZI output]"),
    ]
    for k, n, cat, rx, src in sc:
        e: dict = {"count": n}
        if cat:
            e["category"] = cat
        if rx:
            e["ids"] = rx
        e["source"] = src
        w(f"  {k}: {fmt(e)}")
    w("\nnets:")
    for t in p.traces:
        w(f"  - {fmt({'name': f'metal/{net_name(t.id, t.to)}', 'source': f'[measured: one lead per device terminal] pad {t.pad[4:].upper()}'})}")
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true}")
    out = CHIP / "netlist.yaml"
    out.write_text("\n".join(L) + "\n")
    print(f"wrote {out.name}: {n_inst} instances, {len(p.wires)} waveguides, {len(p.traces)} leads")


# waveguides that leave a crossing and come back to the same crossing: a connection from an instance to itself is not
# drawn by the schematic, so the loop is listed as a device (a delay loop) with one connection at each end
LOOPS = {"mzi_d2": "Delay loop of the 2 x 3 MZI (between two arms of one crossing)"}

# routes drawn against the light (connection written from the light's source end)
REVERSE = {
    "r_out", "rz_arm_u1", "rz_arm_l1", "rz_arm_u2", "rz_arm_l2", "rz_arm_u3", "rz_arm_l3", "rz_arm_u4", "rz_arm_l4",
    "mzi_d1", "mzi_d2", "mzi_d3", "mzi_lo1", "mzi_lo2",
}


def _facet_of(fac: dict, pt) -> str:
    for k, v in fac.items():
        if abs(v[0] - pt[0]) < 1e-6 and abs(v[1] - pt[1]) < 1e-6:
            return k
    raise KeyError(pt)


if __name__ == "__main__":
    main()
