"""Generate netlist.yaml (schema pic-netlist/2) of the Rizzo 2023 32-channel Kerr-comb DWDM transmitter.

netlist.yaml is generated: edit this file, then rerun. Picture boxes (bbox_px, image px of Fig. 3d, config/scale.yaml)
come from the picture measurements in config/placement.yaml and the dimensions in config/cells.yaml, never from the
built layout; route boxes are the boxes of their measured corner points. Run from the repository root:
    uv run python -m pic_layouts.chips.rizzo2023-kerr-dwdm-tx.netlist_gen
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import numpy as np
import yaml

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TX = (
    "[paper: p.4 two stages of de-interleavers subdivide the comb into four groups incident on banks of eight cascaded "
    "microdisk modulators; the groups are recombined onto a single fibre by two stages of RMZI interleavers]"
)
RMZI = (
    "[paper: p.4 asymmetric ring-assisted MZIs (RMZIs); p.12 a thermo-optic phase shifter in both the ring and the "
    "bottom arm]"
)
ILV = "[measured: interleaver close-up of Fig. 3d p.5 at 0.4637 um/px, calibrated on the die]"
DIE = "[measured: Fig. 3d p.5, dark fill-free window traced on 6-14x crops]"
BUSTAP = "[paper: p.12 power taps at the end of each bus to align the second-stage de-interleaver and modulator resonances]"
TAP1 = "[paper: p.12 10 % power tap in the bottom arm of the first de-interleaver stage, looped back to an output edge coupler]"
TAP2 = "[paper: p.12 a tap before the last interleaver stage for the final alignment]"
ANC = "[paper: p.4 six ancillary optical I/O ports provide tapped light for alignment]"
DC = "[measured: Fig. 3d p.5, d.c. trace followed from pad to device on intensity profiles]"
RF = (
    "[paper: p.5 inner high-speed RF pads to the modulators left exposed for multi-contact wedge probes] [measured: "
    "triangular leads, modulator close-up and die]"
)
STAGE = {
    "L1": "de-interleaver stage 1",
    "L2U": "de-interleaver stage 2, upper cell",
    "L2L": "de-interleaver stage 2, lower cell",
    "U2U": "interleaver stage 1, upper cell",
    "U2L": "interleaver stage 1, lower cell",
    "U1": "interleaver stage 2",
}


def trace_name(dev: str) -> str:
    """Plain name of a d.c. trace from its device end, e.g. 'modulator A2, heater end 1'."""
    d, p = dev.split(".")
    if d.startswith("mod"):
        return f"modulator {d[3:]}, heater end {p[1]}"
    u, which = d.rsplit("_", 1)
    return f"{STAGE[u]}, {'ring' if which == 'ring' else 'delay-arm'} phase shifter, {'west' if p == 'e1' else 'east'} lead"


# waveguides outside the six cells that belong to a stage in the schematic
STAGE_LINES = {"L1": ["/deint/de_in", "/deint/de_arm_u", "/deint/de_arm_l1"], "L2U": ["/loops/lp_feedA", "/loops/lp_feedB"],
               "L2L": ["/loops/lp_feedC", "/loops/lp_feedD"], "U2U": ["/intl/in_arm_u"], "U2L": ["/intl/in_arm_l2"], "U1": ["/intl/in_out", "/edge/ec3"]}
DC_GROUPS: dict[str, tuple[str, str, str]] = {
    **{f"dc_{b}{a}": (f"modulators {b}{a} to {b}{z}", f"{b}{a} to {b}{z}", f"mod{b}[{z}-{a}]") for b in "ABCD" for a, z in ((8, 5), (4, 1))},
    "dc_L": ("the de-interleaver", "De-interleaver", "L[12]"),
    "dc_U": ("the interleaver", "Interleaver", "U[12]"),
}
ROW = {"t": "top row", "l": "left column", "b": "bottom row"}


def pad_groups(traces) -> dict[str, str]:
    """Pad id -> d.c. block: the devices its trace serves; the two pads without a trace go with their neighbours."""
    out = {t.pad: next(g for g, (_, _, rx) in DC_GROUPS.items() if re.match(rx, t.device)) for t in traces}
    return out | {"dcpad_t28": out["dcpad_t29"], "dcpad_b27": out["dcpad_b28"]}


def pad_span(pids: list[str]) -> str:
    """'top row pads 12, 13; left column pads 1': the pads of one d.c. block in row order."""
    rows: dict[str, list[int]] = {}
    for p in pids:
        rows.setdefault(p[6], []).append(int(p[7:]))
    return "; ".join(f"{ROW[r]} pads {', '.join(str(n) for n in sorted(v))}" for r, v in rows.items())


def _flow(d: dict[str, Any]) -> str:
    return yaml.safe_dump(d, default_flow_style=True, width=100000, sort_keys=False, allow_unicode=False).strip()


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks import dc, geo, optics
    from .blocks.plan import P, raw
    from .cells import devices as dv
    from .cells.common import params

    pl = raw()

    def bum(pts_um, pad: float = 1.0) -> list[float]:
        a = np.asarray([geom.um_to_px(float(p[0]), float(p[1])) for p in pts_um], float)
        lo, hi = a.min(0) - pad, a.max(0) + pad
        return [round(float(v), 1) for v in (lo[0], lo[1], hi[0], hi[1])]

    def about(c, hx: float, hy: float, pad: float = 0.0) -> list[float]:
        c = np.asarray(c, float)
        return bum([c - [hx, hy], c + [hx, hy]], pad)

    pad_group = pad_groups(dc.traces())
    out: list[str] = []
    w = out.append
    used: set[str] = set()
    cons: list[str] = []

    def inst(id_: str, **kw: Any) -> None:
        if id_ in used:
            raise ValueError(f"duplicate id {id_}")
        used.add(id_)
        w(f"  - {_flow({'id': id_, **{k: v for k, v in kw.items() if v is not None}})}")

    def wire(id_: str, name: str, block: str, pts_um, src: str) -> None:
        inst(id_, name=name, short="Guide", category="wg", block=block, conf="L", schematic=False, bbox_px=bum(pts_um), source=src)

    def con(a: str, b: str, src: str, via: str | None = None, net: str | None = None) -> None:
        d = {"from": a, "to": b}
        if via:
            d["via"] = via
        if net:
            d |= {"kind": "electrical", "net": net}
        d["source"] = src
        cons.append(f"  - {_flow(d)}")

    def term(id_: str, of: str, at, side: float, block: str) -> None:
        t = float(params("termination")["taper_um"])
        inst(id_, name=f"Termination, {of}", short="End", category="term", block=block, symbol="box" if block.endswith("tapline") else "terminator", ports=["o1"],
             conf="I", bbox_px=bum([at, np.asarray(at) + [side * t, 0.0]], 0.5),
             source="[assumed] no line leaves this port on the picture; tapered to a tip")

    w("""# Netlist of the 32-channel Kerr-comb DWDM transmitter of Rizzo et al., Nature Photonics 2023 (schema pic-netlist/2;
# reference: pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one.
# Source: the paper text (p.4, p.5, p.11-12) and the full-die image Fig. 3d (p.5) with its six close-ups. Instance id =
# GDS instance name. bbox_px: image px of Fig. 3d from the measured anchors (config/placement.yaml) and cells.yaml
# sizes, not from the built layout. Every lane reads end to end: coupler 7 -> stage-1 de-interleaver -> stage-2
# de-interleaver -> bus of eight modulators -> bus-end splitter -> left-side loop -> stage-1 interleaver -> stage-2
# interleaver -> coupler 3; every heater end -> its d.c. trace -> its wirebond pad; every modulator -> two RF pads.
schema: pic-netlist/2
chip: {id: rizzo2023_kerr_dwdm_tx, name: "Kerr comb-driven 32-channel DWDM transmitter"}

categories:
  io: {name: Edge coupler, color: "#90a4ae", desc: "Si3N4 inverse-tapered edge couplers at 127 um pitch"}
  split: {name: 3 dB splitter, color: "#4fc3f7", desc: "four-port and three-port 3 dB splitters"}
  coupler: {name: Directional coupler, color: "#80deea", desc: "ring couplers of the (de)interleavers and the two 10 % taps"}
  heater: {name: Phase shifter, color: "#ff8a65", desc: "thermo-optic phase shifters in the delay arm and the ring of every (de)interleaver"}
  mod: {name: Microdisk modulator, color: "#69f0ae", desc: "microdisk modulators with integrated heaters"}
  cross: {name: Waveguide crossing, color: "#ce93d8", desc: "waveguide crossings"}
  term: {name: Termination, color: "#bcaaa4", desc: "tapered ends of unused coupler ports"}
  rfpad: {name: RF probe pad, color: "#ffab40", desc: "probe pads of the modulators with triangular leads"}
  dcpad: {name: d.c. pad, color: "#ffd740", desc: "wirebond pads of the heaters"}
  trace: {name: d.c. trace, color: "#ffcc80", desc: "d.c. traces from the pads to the heaters"}
  fill: {name: Fill, color: "#9fa8da", desc: "dummy fill: large, fine and smallest squares"}
  logo: {name: Logo, color: "#f48fb1", desc: "logo on the die"}
  wg: {name: Waveguide, color: "#4dd0e1", desc: "routing waveguides"}

blocks:""")
    blocks: list[dict[str, Any]] = [
        {"id": "demux", "name": "Two-stage de-interleaver", "short": "De-interleaver", "color": "#a5d6a7",
         "desc": "three ring-assisted Mach-Zehnder cells, the 10 % tap and the lines to the four modulator banks",
         "source": f"{TX} {RMZI} [paper: p.5 Fig. 3d label 'Two stage (de-)interleaver']",
         "gds_path": ["/deint", "/rmzi_L1", "/rmzi_L2U", "/rmzi_L2L", "/edge/ec8", "/edge/ec7", *[f"/loops/lp_feed{b}" for b in geo.BANKS]]},
    ]
    cell = "ring-assisted Mach-Zehnder interferometer: three-port splitter, delay arm and ring-coupled arm, four-port splitter"
    short = {"L1": "Stage 1", "L2U": "Stage 2 upper", "L2L": "Stage 2 lower", "U2U": "Stage 1 upper", "U2L": "Stage 1 lower", "U1": "Stage 2"}

    def stage_block(u: str, parent: str, desc: str) -> None:
        blocks.append({"id": f"rmzi_{u}", "name": STAGE[u].capitalize(), "parent": parent, "short": short[u], "color": "#a5d6a7", "desc": desc,
                       "source": f"{TX} {RMZI} {ILV}", "gds_path": [f"/rmzi_{u}", *STAGE_LINES[u]]})

    def tap_block(pre: str, parent: str, k: int, src: str) -> None:
        g = "deint" if pre == "de" else "intl"
        blocks.append({"id": f"{pre}_tapline", "name": f"10 % tap and its monitor coupler (no. {k})", "parent": parent, "short": "10 % tap", "color": "#80deea",
                       "desc": "tap coupler on the lower arm, its terminated port and the line to an ancillary edge coupler", "source": f"{src} {ANC}",
                       "gds_path": [f"/{g}/{pre}_tap", f"/{g}/{pre}_tap_term", f"/{g}/{pre}_tap_out", f"/{g}/{pre}_arm_l{2 if pre == 'de' else 1}", f"/edge/ec{k}"]})

    stage_block("L1", "demux", cell)
    stage_block("L2U", "demux", cell)
    tap_block("de", "demux", 8, TAP1)
    stage_block("L2L", "demux", cell)
    for b in geo.BANKS:
        blocks.append({"id": f"bank{b}", "name": f"Modulator bank {b}", "short": f"Bank {b}", "color": "#69f0ae",
                       "desc": "bus with eight microdisk modulators",
                       "source": f"{TX} {BUSTAP} [paper: p.5 Fig. 3d label 'Cascaded modulator banks']", "gds_path": [f"/bank{b}"]})
    blocks.append({"id": "loops", "name": "Bus ends, left-side loops and crossings", "short": "Loops", "color": "#ce93d8",
                   "desc": "the splitter at the end of each bus and the lines from it around the left side to the interleaver and to four ancillary couplers, with two waveguide crossings",
                   "source": f"{DIE} {BUSTAP}", "gds_path": ["/loops", *[f"/bank{b}/tap{b}{t}" for b in geo.BANKS for t in ("", "_term")]]})
    for b in geo.BANKS:
        blocks.append({"id": f"end{b}", "name": f"End of bus {b}", "parent": "loops", "short": f"Bus {b} end", "color": "#80deea",
                       "desc": "four-port 3 dB splitter and its terminated port", "source": BUSTAP, "gds_path": [f"/bank{b}/tap{b}", f"/bank{b}/tap{b}_term", f"/loops/lp_{b}o", f"/loops/lp_{b}i"]})
    blocks.append({"id": "anc", "name": "Ancillary couplers no. 1, 2, 5 and 6", "short": "Couplers 1, 2, 5, 6", "color": "#90a4ae",
                   "desc": "each takes one of the two outputs of a bus-end splitter", "source": f"{ANC} {BUSTAP}", "gds_path": [f"/edge/ec{k}" for k in (1, 2, 5, 6)]})
    blocks.append({"id": "mux", "name": "Two-stage interleaver", "short": "Interleaver", "color": "#a5d6a7",
                   "desc": "three ring-assisted Mach-Zehnder cells, the tap before the last stage and the modulated output (coupler no. 3)",
                   "source": f"{TX} {RMZI} [paper: p.5 Fig. 3d label 'Two stage (de-)interleaver']",
                   "gds_path": ["/intl", "/rmzi_U2U", "/rmzi_U2L", "/rmzi_U1", "/edge/ec3", "/edge/ec4"]})
    mirrored = "the same cell as the de-interleavers, mirrored top to bottom"
    stage_block("U2U", "mux", mirrored)
    stage_block("U2L", "mux", mirrored)
    tap_block("in", "mux", 4, TAP2)
    stage_block("U1", "mux", mirrored)
    blocks.append({"id": "pads", "name": "Electrical pads and traces", "short": "Electrical pads", "color": "#ffd740",
                   "desc": "the 88 d.c. wirebond pads on the picture (40 top, 9 left, 39 bottom) with every d.c. trace, and the 64 RF probe pads; grouped by the devices they serve",
                   "source": f"[paper: p.4 d.c. wirebonds around the periphery at 100 um pitch] {DC} {RF}"})
    # order of the groups: the layout of that pane takes two columns, and a line of the left one passes below its
    # right neighbour only when the neighbour's target comes first among the outputs
    def dc_block(bid: str, parent: str) -> None:
        nm, sh, _ = DC_GROUPS[bid]
        blocks.append({"id": bid, "name": f"d.c. pads of {nm}", "parent": parent, "short": f"d.c. {sh}" if parent != "pads" else f"{sh} pads", "color": "#ffd740",
                       "desc": pad_span([pid for pid, _, _ in dc.pads() if pad_group[pid] == bid]), "source": DC})

    for g in ("B", "D", "dc_U", "A", "C", "dc_L"):
        if g in DC_GROUPS:
            dc_block(g, "pads")
            continue
        n = 2 * sum(geo.has_leads(g, k) for k in range(1, geo.N_MOD + 1))
        blocks.append({"id": f"pads_{g}", "name": f"Pads of modulator bank {g}", "parent": "pads", "short": f"Bank {g} pads", "color": "#ffd740",
                       "desc": f"{n} heater traces with their d.c. pads and 16 RF probe pads", "source": f"{DC} {RF}"})
        dc_block(f"dc_{g}8", f"pads_{g}")
        dc_block(f"dc_{g}4", f"pads_{g}")
    for b in geo.BANKS:
        for a, z in ((8, 5), (4, 1)):
            blocks.append({"id": f"rf_{b}{a}", "name": f"RF probe pads of modulators {b}{a} to {b}{z}", "parent": f"pads_{b}", "short": f"RF {b}{a} to {b}{z}", "color": "#ffab40",
                           "desc": "two pads per modulator: ring contact and centre contact", "source": RF})
    blocks.append({"id": "field", "name": "Fill and logo", "short": "Field", "color": "#9fa8da",
                   "desc": "three classes of dummy fill and the Columbia University logo text",
                   "source": "[measured: pale squares and pink text of Fig. 3d; fine classes on the close-ups]", "gds_path": ["/fill", "/fill_m", "/fill_s", "/logos"]})
    for b in blocks:
        w(f"  - {_flow(b)}")

    w("\ninstances:")
    # ---------------------------------------------------------------- edge couplers
    e = pl["edge"]
    roles = {1: "bank D bus tap", 2: "bank C bus tap", 3: "modulated output", 4: "interleaver tap", 5: "bank B bus tap",
             6: "bank A bus tap", 7: "comb input", 8: "de-interleaver tap"}
    ec_block = {1: "anc", 2: "anc", 3: "rmzi_U1", 4: "in_tapline", 5: "anc", 6: "anc", 7: "demux", 8: "de_tapline"}
    w("  # edge couplers")
    for k, y in enumerate(e["y"], start=1):
        inst(f"ec{k}", name=f"Edge coupler no. {k} ({roles[k]})", short=f"Coupler {k}", category="io", block=ec_block[k], symbol="box",
             ports=["o1"], conf="L", bbox_px=bum([P(e["x_si"], y), P(e["x_facet"], y)], 1.0),
             source=f"[paper: p.11 silicon-to-Si3N4 escalators; p.12 127 um pitch] [measured: fill-free window at y {y} px, widening from x {e['x_si']} px to the facet] "
                    f"role [measured: line followed to its device] taper dimensions [assumed: not stated]")
    # ---------------------------------------------------------------- (de)interleaver cells
    rz, q = params("rmzi"), geo.rmzi_px()
    s4, s3, ps = params("split4"), params("split3"), params("phase_shifter")
    qh = dv.Px(ps["origin_px"], dv.scale("phaseshifter"))

    def split4(id_: str, name: str, block: str, c, src: str, desc: str | None = None) -> None:
        inst(id_, name=name, short="4-port", category="split", block=block, symbol="coupler", ports=["o1", "o2", "o3", "o4"],
             conf="L", bbox_px=about(c, float(s4["length_um"]) / 2, float(s4["width_um"]) / 2, 0.5),
             source=f"[paper: p.5 Fig. 3d label 'Four-port 3 dB splitter'] {src} [measured: body 94.4 x 5.0 um on the four-port and interleaver close-ups]",
             desc=desc)

    def rmzi(u: str) -> None:
        up = geo.rmzi_sign(u)
        blk = f"rmzi_{u}"
        w(f"  # {STAGE[u]}")

        def D(*pts):
            return [geo.rmzi_to_die(u, p) for p in pts]

        split4(f"{u}_split4", f"Four-port 3 dB splitter, {STAGE[u]}", blk, geo.rmzi_origin(u),
               f"{RMZI} [measured: bright body on the die]", "o1 and o2 toward the modulator banks, o3 delay arm, o4 ring-coupled arm" if u != "L1" and u != "U1" else "o1 and o2 toward the second cell row, o3 delay arm, o4 ring-coupled arm")
        x3 = geo.rmzi_split3_x()
        inst(f"{u}_split3", name=f"Three-port 3 dB splitter, {STAGE[u]}", short="3-port", category="split", block=blk,
             symbol="splitter", ports=["o1", "o2", "o3"], conf="L",
             bbox_px=about(geo.rmzi_to_die(u, (x3, 0.0)), float(s3["length_um"]) / 2, float(s3["width_um"]) / 2, 0.5),
             source=f"[paper: p.5 Fig. 3d label 'Three-port 3 dB splitter'] {ILV} [measured: body 11.0 x 3.5 um on its close-up]",
             desc="o3 single port, o2 delay arm, o1 ring-coupled arm")
        for which, hx, nm in (("arm", rz["top"]["heater_x"], "delay arm"), ("ring", rz["ring"]["heater_x"], "ring")):
            xc, yc = q.x(hx), geo.rmzi_heater_y(which)
            sg = -1.0 if which == "arm" else 1.0
            inst(f"{u}_{which}", name=f"Thermo-optic phase shifter, {nm}, {STAGE[u]}", short={"arm": "Arm heater", "ring": "Ring heater"}[which], category="heater", block=blk,
                 symbol="box", ports={"optical": ["o1", "o2"], "electrical": ["e1", "e2"]}, conf="L",
                 bbox_px=bum(D((xc + qh.x(ps["body_px"][0]), yc + sg * qh.y(ps["finger_y_px"][0])),
                               (xc + qh.x(ps["body_px"][1]), yc + sg * qh.y(ps["finger_y_px"][1]))), 0.5),
                 source=f"{RMZI} [paper: p.5 Fig. 3d label 'Thermo-optic phase shifter'] [measured: comb 52 um long on its close-up and on the interleaver close-up] heater element under the metal [assumed: not visible]",
                 desc="e1 west lead (segmented bar), e2 east lead (continuous bar)"
                 + ("; the paper calls this arm the bottom arm (it is the only arm with a phase shifter outside the ring)" if which == "arm" else ""))
        c0, c1 = rz["bottom"]["coupler"]
        cy = q.y(rz["bottom"]["coupler_y"])
        inst(f"{u}_cpl", name=f"Ring coupler, {STAGE[u]}", short="Ring coupler", category="coupler", block=blk, symbol="coupler",
             ports=["o1", "o2", "o3", "o4"], conf="L",
             bbox_px=bum(D((q.x(c0), cy), (q.x(c1), cy - float(params("ring_coupler")["pitch_um"]))), 0.5),
             source=f"{RMZI} {ILV} [measured: two parallel lines over 41 um]; line spacing 1.0 um [estimate: 0.9-1.2, not fully resolved]",
             desc="o2 to o3 interferometer arm, o1 and o4 ring")
        H = dv.phase_shifter_half()
        ya, yr = geo.rmzi_heater_y("arm"), geo.rmzi_heater_y("ring")
        xa, xr = q.x(rz["top"]["heater_x"]), q.x(rz["ring"]["heater_x"])
        so, xo = dv.split4_half(), x3 - dv.split3_arm_x()
        routes = {
            "top_a": ("delay arm, four-port splitter to phase shifter", [(so, 1.2), q.p(rz["top"]["s1_end"]), *[q.p(v) for v in rz["top"]["a"]], (xa - H, ya)]),
            "top_b": ("delay arm, phase shifter to three-port splitter", [(xa + H, ya), *[q.p(v) for v in rz["top"]["b"]], (xo, 1.0)]),
            "bot_a": ("ring-coupled arm, four-port splitter to ring coupler", [(so, -1.2), q.p(rz["bottom"]["s1_end"]), (q.x(c0), cy)]),
            "bot_b": ("ring-coupled arm, ring coupler to three-port splitter", [(q.x(c1), cy), q.p(rz["bottom"]["s2"][0]), (xo, -1.0)]),
            "ring_a": ("ring, coupler to phase shifter, east side", [(q.x(c1), cy), *[q.p(v) for v in rz["ring"]["right"]], (xr + H, yr)]),
            "ring_b": ("ring, coupler to phase shifter, west side", [(q.x(c0), cy), *[q.p(v) for v in rz["ring"]["left"]], (xr - H, yr)]),
        }
        for r, (nm, pts) in routes.items():
            wire(f"{u}_{r}", f"Waveguide, {nm}, {STAGE[u]}", blk, D(*pts), f"{ILV} Euler corners at the measured runs")
        links = [("split4.o3", "arm.o1", "top_a"), ("arm.o2", "split3.o2", "top_b"), ("split4.o4", "cpl.o2", "bot_a"),
                 ("cpl.o3", "split3.o1", "bot_b"), ("cpl.o4", "ring.o2", "ring_a"), ("cpl.o1", "ring.o1", "ring_b")]
        for a, b, r in links:
            if up > 0 and not r.startswith("ring"):  # de-interleavers: light enters at the three-port splitter
                a, b = b, a
            con(f"{u}_{a}", f"{u}_{b}", f"{RMZI} {ILV}", via=f"{u}_{r}")

    # ---------------------------------------------------------------- lines between the stages
    def stage_lines(pre: str, block: str, s1: str, up: str, lo: str, ec_k: int) -> None:
        g = pl["arms"]["deint" if pre == "de" else "intl"]
        cy, dy = float(pl["rmzi"][s1]["y"]), float(pl["arms"]["split_dy"])
        de, tapb = pre == "de", f"{pre}_tapline"
        n, s = ("o2", "o1") if de else ("o1", "o2")  # west ports of the stage splitter on the die's north / south side
        src = TAP1 if de else TAP2
        tp, tc = np.array(P(g["tap_x"], cy + dy)), params("tap_coupler")
        hl, pt = float(tc["length_um"]) / 2, float(tc["pitch_um"])
        inst(f"{pre}_tap", name=f"10 % tap, {'de-interleaver stage 1, lower arm' if de else 'before interleaver stage 2, lower arm'}",
             short="Tap", category="coupler", block=tapb, symbol="box", ports=["o1", "o2", "o3", "o4"], conf="L",
             bbox_px=bum([tp + [-hl, 0.0], tp + [hl, -pt]], 1.0),
             source=f"{src} [measured: branch of the fill-free window at x {g['tap_x']} px, +-4 px] coupler length and gap [assumed: not resolved]"
             + ("" if de else "; 10 % [assumed: the same tap as in the de-interleaver, ratio not stated here]"),
             desc="o2 to o3 the arm, o1 and o4 the tap line")
        term(f"{pre}_tap_term", "tap line end", tp + [hl if de else -hl, -pt], 1.0 if de else -1.0, tapb)
        xs = g["s_end_x"]
        lab = {"de": "de-interleaver", "in": "interleaver"}[pre]
        wire(f"{pre}_arm_u", f"Waveguide, {lab} stage line to the upper cell", f"rmzi_{s1 if de else up}",
             [geo.rmzi_split(s1, "n"), P(xs, cy - dy), P(g["up_corners_x"][0], cy - dy), geo.rmzi_in(up)], DIE)
        wire(f"{pre}_arm_l1", f"Waveguide, {lab} stage line to the tap", f"rmzi_{s1}" if de else tapb, [geo.rmzi_split(s1, "s"), P(xs, cy + dy), tp], DIE)
        wire(f"{pre}_arm_l2", f"Waveguide, {lab} stage line, tap to the lower cell", tapb if de else f"rmzi_{lo}",
             [tp, P(g["lo_corners_x"][0], cy + dy), geo.rmzi_in(lo)], DIE)
        wire(f"{pre}_tap_out", f"Waveguide, tap to coupler no. {ec_k}", tapb, [tp, P(g["tap_line_x"], e["y"][ec_k - 1]), geo.ec_si(ec_k)], DIE)
        io = "de_in" if de else "in_out"
        k = 7 if de else 3
        wire(io, f"Waveguide, {'coupler no. 7 to de-interleaver stage 1' if de else 'interleaver stage 2 to coupler no. 3'}", f"rmzi_{s1}",
             [geo.ec_si(k), geo.rmzi_in(s1)], DIE)
        pairs = [(f"{s1}_split4.{n}", f"{up}_split3.o3", f"{pre}_arm_u"), (f"{s1}_split4.{s}", f"{pre}_tap.o3", f"{pre}_arm_l1"),
                 (f"{pre}_tap.o2", f"{lo}_split3.o3", f"{pre}_arm_l2"), (f"ec{k}.o1", f"{s1}_split3.o3", io)]
        for a, b, v in pairs:
            con(*((a, b) if de else (b, a)), f"{TX} {DIE}", via=v)
        con(f"{pre}_tap.{'o1' if de else 'o4'}", f"ec{ec_k}.o1", f"{src} {ANC} {DIE}", via=f"{pre}_tap_out")
        con(f"{pre}_tap.{'o4' if de else 'o1'}", f"{pre}_tap_term.o1", "[assumed] unused tap port terminated")

    w("  # de-interleaver")
    stage_lines("de", "demux", "L1", "L2U", "L2L", 8)
    for u in ("L1", "L2U", "L2L"):
        rmzi(u)
    # ---------------------------------------------------------------- banks
    lp = pl["loops"]
    md, rf = params("modulator"), params("rf_pad")
    R = float(md["disk_r_um"])
    for b in geo.BANKS:
        w(f"  # bank {b}")
        blk, rot = f"bank{b}", geo.rotated(b)
        west, east = ("o2", "o1") if rot else ("o1", "o2")
        for k in range(geo.N_MOD, 0, -1):
            o = geo.mod_centre(b, k)
            leads = geo.has_leads(b, k)
            inst(f"mod{b}{k}", name=f"Microdisk modulator {b}{k}", short=f"{b}{k}", category="mod", block=blk, symbol="ring",
                 ports={"optical": ["o1", "o2"], "electrical": ["e1", "e2", "e3", "e4"] if leads else ["e3", "e4"]}, conf="L",
                 bbox_px=about(o, R, R, 0.3),
                 source=f"{TX} [paper: p.11 embedded vertical p-n junction; p.12 integrated heater in each modulator] "
                        "[measured: modulator close-up at 0.1007 um/px and the RF pad pair on the die]"
                        + (" [assumed] heater course in the silicon and bus gap (not visible)" if leads else
                           " [measured: no d.c. trace reaches this modulator on either side; its two lead stubs end beside the disk]"),
                 desc="o1, o2 bus; " + ("e1, e2 heater; " if leads else "heater without d.c. trace on the picture; ")
                      + "e3 ring contact, e4 centre contact (anode / cathode not stated)")
            for j, sx, pe in ((1, -1.0, "e3"), (2, 1.0, "e4")):
                c = geo.mod_to_die(b, k, (sx * float(rf["dx_um"]), float(rf["dy_um"])))
                h = float(rf["size_um"]) / 2
                inst(f"rf{b}{k}_{j}", name=f"RF probe pad {b}{k}, {'ring' if j == 1 else 'centre'} contact", short=f"{b}{k} {'ring' if j == 1 else 'centre'}",
                     category="rfpad", block=f"rf_{b}{8 if k > 4 else 4}", symbol="box", ports=["e1"], conf="L", bbox_px=about(c, h, h), source=RF)
                con(f"rf{b}{k}_{j}.e1", f"mod{b}{k}.{pe}", RF, net=f"{blk}/mod{b}{k}_rf{j}")
            if k > 1:
                wire(f"bus{b}{k - 1}", f"Bus waveguide {b}, modulator {k} to {k - 1}", blk,
                     [geo.bus_end(b, k, "w"), geo.bus_end(b, k - 1, "e")], DIE)
                con(f"mod{b}{k}.{west}", f"mod{b}{k - 1}.{east}", f"{TX} {DIE}", via=f"bus{b}{k - 1}")
        tc = np.array(P(*lp["tap_split"][b]))
        split4(f"tap{b}", f"Four-port 3 dB splitter at the end of bus {b}", f"end{b}", tc, f"{BUSTAP} [measured: bright body on the die, the same shape as the interleaver splitters]",
               "o3 bus, o4 unused, o1 and o2 to the interleaver and to an ancillary coupler")
        wire(f"bus{b}0", f"Bus waveguide {b}, modulator 1 to the bus-end splitter", blk, [geo.bus_end(b, 1, "w"), geo.tap_split_port(b, "ne")], DIE)
        con(f"mod{b}1.{west}", f"tap{b}.o3", f"{BUSTAP} {DIE}", via=f"bus{b}0")
        term(f"tap{b}_term", f"unused port of the bus-{b} splitter", geo.tap_split_port(b, "se"), 1.0, f"end{b}")
        con(f"tap{b}.o4", f"tap{b}_term.o1", "[assumed] unused splitter port terminated")
    # ---------------------------------------------------------------- loops and crossings
    w("  # loops and crossings")
    H = float(params("crossing")["half_um"])
    for k, at in pl["crossings"].items():
        inst(f"cross_{k}", name=f"Waveguide crossing {k[1]}", short=f"Crossing {k[1]}", category="cross", block="loops", symbol="box",
             ports=["o1", "o2", "o3", "o4"], conf="L", bbox_px=about(P(*at), H, H),
             source="[paper: p.5 Fig. 3d label 'Waveguide crossing'] [measured: crossing close-up (correlation 0.964 at crossing 1) and the windows on the die]")
    for b, (u, side) in optics.FEED.items():
        f = lp["feed"][b]
        wire(f"lp_feed{b}", f"Waveguide, de-interleaver stage 2 to bus {b}", f"rmzi_{u}",
             [geo.rmzi_split(u, side), P(f["x"], f["y"]), geo.bus_end(b, geo.N_MOD, "e")], DIE)
        con(f"{u}_split4.{'o2' if side == 'n' else 'o1'}", f"mod{b}8.{'o1' if geo.rotated(b) else 'o2'}", f"{TX} {DIE}", via=f"lp_feed{b}")
    rx = lp["right_x"]

    def head(b: str, which: str):
        h = lp[which][b]
        return [geo.tap_split_port(b, "sw" if which == "outer" else "nw"), P(h["x"], h["y0"]), P(h["x"], h["y1"])]

    x1, x2 = (P(*pl["crossings"][k]) for k in ("x1", "x2"))
    ec = geo.ec_si
    rows = [  # id, name, points, from, to, purpose
        ("lp_Do", "bus-D splitter to coupler no. 1", [*head("D", "outer"), P(rx["Do"], lp["outer"]["D"]["y1"]), ec(1)], "tapD.o1", "ec1.o1", "tap"),
        ("lp_Di", "bus-D splitter to crossing 1", [*head("D", "inner"), P(rx["Di"], lp["inner"]["D"]["y1"]), x1], "tapD.o2", "cross_x1.o2", "main"),
        ("lp_Di2", "crossing 1 to the upper interleaver cell", [x1, P(rx["Di"], lp["rows_y"]["Di"]), geo.rmzi_split("U2U", "n")], "cross_x1.o4", "U2U_split4.o1", "main"),
        ("lp_Co", "bus-C splitter to crossing 1", [*head("C", "outer"), P(rx["Co"], lp["outer"]["C"]["y1"]), x1], "tapC.o1", "cross_x1.o1", "tap"),
        ("lp_Co2", "crossing 1 to coupler no. 2", [x1, P(lp["Co_x2"], pl["crossings"]["x1"][1]), ec(2)], "cross_x1.o3", "ec2.o1", "tap"),
        ("lp_Ci", "bus-C splitter to the upper interleaver cell", [*head("C", "inner"), P(rx["Ci"], lp["inner"]["C"]["y1"]), geo.rmzi_split("U2U", "s")], "tapC.o2", "U2U_split4.o2", "main"),
        ("lp_Bo", "bus-B splitter to the lower interleaver cell", [*head("B", "outer"), P(rx["Bo"], lp["outer"]["B"]["y1"]), geo.rmzi_split("U2L", "n")], "tapB.o1", "U2L_split4.o1", "main"),
        ("lp_Bi", "bus-B splitter to crossing 2", [*head("B", "inner"), P(rx["Bi"], lp["inner"]["B"]["y1"]), x2], "tapB.o2", "cross_x2.o2", "tap"),
        ("lp_Bi2", "crossing 2 to coupler no. 5", [x2, P(rx["Bi"], e["y"][4]), ec(5)], "cross_x2.o4", "ec5.o1", "tap"),
        ("lp_Ao", "bus-A splitter to crossing 2", [*head("A", "outer"), P(rx["Ao"], lp["outer"]["A"]["y1"]), x2], "tapA.o1", "cross_x2.o1", "main"),
        ("lp_Ao2", "crossing 2 to the lower interleaver cell", [x2, geo.rmzi_split("U2L", "s")], "cross_x2.o3", "U2L_split4.o2", "main"),
        ("lp_Ai", "bus-A splitter to coupler no. 6", [*head("A", "inner"), P(rx["Ai"], lp["inner"]["A"]["y1"]), ec(6)], "tapA.o2", "ec6.o1", "tap"),
    ]
    for id_, nm, pts, a, z, kind in rows:
        wire(id_, f"Waveguide, {nm}", f"end{a[3]}" if a.startswith("tap") else "loops", pts, DIE)
        con(a, z, f"{DIE} {f'{BUSTAP} {ANC}' if kind == 'tap' else TX}", via=id_)
    # ---------------------------------------------------------------- interleavers
    for u in ("U2U", "U2L"):
        rmzi(u)
    w("  # interleaver")
    stage_lines("in", "mux", "U1", "U2U", "U2L", 4)
    rmzi("U1")
    # ---------------------------------------------------------------- d.c.
    w("  # d.c. pads and traces")
    h = float(params("dc_pad")["size_um"]) / 2
    notes = {"dcpad_t28": " [measured: no trace of its own; a wide metal piece joins it to pad 29]",
             "dcpad_b27": " [measured: no metal leaves this pad]"}
    for pid, c, side in dc.pads():
        blk, rn = pad_group[pid], ROW[pid[6]]
        u = geom.um_to_px(*c)
        inst(pid, name=f"d.c. pad {pid[7:]} ({rn})", short=f"{'Bottom' if pid[6] == 'b' else ROW[pid[6]].split()[0].capitalize()} {pid[7:]}", category="dcpad", block=blk, symbol="box",
             ports=None if side == "none" else ["e1"], conf="L", bbox_px=about(c, h, h),
             source=f"[paper: p.4 100 um pitch] [measured: pad centre ({u[0] - 0.5:.1f}, {u[1] - 0.5:.1f}) px, edge fits]{notes.get(pid, '')}")
    for t in dc.traces():
        low = t.layer == "M2"
        inst(t.name, name=f"d.c. trace, {trace_name(t.device)}", short="Trace", category="trace", block=pad_group[t.pad], conf="L",
             schematic=False, bbox_px=bum(t.pts, 1.0),
             source=DC + (" on another metal level than the traces beside it [measured: they overlap in parallel or cross on the picture]; the lower one [estimate: it is the darker line]" if low else ""))
        con(f"{t.pad}.e1", t.device, f"{DC} net {t.net}", via=t.name, net=f"dc/{t.net}")
    sx0, sy0, sx1, sy1 = pl["dc"]["strap_px"]
    inst("strap", name="Metal strap joining top pads 28 and 29", short="Strap", category="trace", block=pad_group["dcpad_t28"], conf="L", schematic=False,
         bbox_px=bum([P(sx0, sy0), P(sx1, sy1)], 0.5), source="[measured: wide metal piece between the two pads]")
    con("dcpad_t28.e1", "dcpad_t29.e1", "[measured: wide metal piece between the two pads]", via="strap", net=f"dc/{dc.strap_net()}")
    # ---------------------------------------------------------------- field and logo
    w("  # field")
    f, ff, tf = chipcfg.active().load("fill.yaml"), params("fine_fill"), params("tiny_fill")
    whole = [0.0, 0.0, 1520.0, 420.0]
    inst("fill", name="Large fill squares", short="Large fill", category="fill", block="field", conf="L", count=int(f["count"]), bbox_px=whole,
         source=f"[measured: {f['count']} pale squares, centre of each from the picture; size on the crossing close-up] the squares that come within "
                f"{params('fill')['wg_margin_um']} um of a drawn waveguide are left out whole")
    inst("fill_m", name="Fine fill squares", short="Fine fill", category="fill", block="field", conf="L", bbox_px=whole,
         source=f"[measured: crossing, modulator, interleaver and phase-shifter close-ups, {ff['size_um']} um squares at {ff['pitch_um']} um pitch; {ff['wg_window_um']} um from the "
                f"waveguides, {ff['comb_window_um']} um from the phase-shifter combs]; grid position away from the close-ups [estimate: not resolved on the die picture]")
    inst("fill_s", name="Smallest fill squares, beside the modulators", short="Smallest fill", category="fill", block="field", conf="L", bbox_px=whole,
         source=f"[measured: modulator close-up, {tf['size_um']} um squares at {tf['pitch_um']} um pitch]; drawn in the field of that close-up at all 32 modulators [estimate: not resolved on the die picture]")
    g = pl["logo"]
    inst("logo_cu", name="Columbia University logo text", short="Logo", category="logo", block="field", conf="L",
         bbox_px=bum([P(g["text1"]["box"][0], g["text1"]["box"][1]), P(g["text1"]["box"][2], g["text2"]["box"][3])], 0.5),
         source="[measured: pink text lines on Fig. 3d] plain font, the original typeface is not reproduced")
    inst("logo_cu_crown", name="Crown emblem, Columbia University logo", short="Crown", category="logo", block="field", schematic=False,
         withheld="logo artwork of about 8 x 6 px, its shape is not resolved; not a device", source=f"[measured: emblem box {g['crown']} px]")

    w("\nconnections:")
    out.extend(cons)
    w("\nnets:")
    no_leads = [(b, k) for b in geo.BANKS for k in range(1, geo.N_MOD + 1) if not geo.has_leads(b, k)]
    for t in dc.traces():
        w(f"  - {_flow({'name': f'dc/{t.net}', 'source': f'{DC} labelled at the pad and at the device'})}")
    for b, k in no_leads:
        for j in (1, 2):
            w(f"  - {_flow({'name': f'bank{b}/mod{b}{k}_ht{j}', 'source': '[measured: lead stub beside the disk; no trace on the picture] labelled on the stub'})}")
    for b in geo.BANKS:
        for k in range(1, geo.N_MOD + 1):
            for j in (1, 2):
                w(f"  - {_flow({'name': f'bank{b}/mod{b}{k}_rf{j}', 'source': f'{RF} labelled on the pad and on the modulator contact'})}")
    w("""
stated_counts:
  modulators: {count: 32, category: mod, source: "[paper: p.4 32 wavelength channels, four groups incident on banks of eight cascaded microdisk modulators]"}
  edge_couplers: {count: 8, category: io, source: "[paper: p.4 a single fibre in, a single fibre out and six ancillary optical I/O ports]"}
  interleavers: {count: 6, ids: '_cpl$', source: "[paper: p.4 two stages of de-interleavers into four groups (1 + 2) and two stages of interleavers (2 + 1)]"}
  phase_shifters: {count: 12, category: heater, source: "[paper: p.12 a thermo-optic phase shifter in both the ring and the bottom arm of each RMZI] six RMZIs"}
  dc_pads_drawn_not_the_stated_96: {count: 88, category: dcpad, source: "[measured: 88 pads on the die of Fig. 3d (40 top, 9 left, 39 bottom) and bonds at the same 88 positions on Fig. 3c] conflict: [paper: p.4 96 wirebonds for d.c. electrical signals]; 8 positions are not on either picture and are not drawn. 88 = 32 x 2 modulator heaters + 12 x 2 phase shifters [estimate: a reading, the paper does not break the number down]"}

schematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true, fit_ports: true}""")
    (CHIP / "netlist.yaml").write_text("\n".join(out) + "\n")
    print(f"wrote netlist.yaml: {len(used)} instances, {len(cons)} connections")


if __name__ == "__main__":
    main()
