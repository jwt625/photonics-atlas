"""Generate netlist.yaml (schema pic-netlist/2) of the Liu et al. 2023 four-channel TFLN WDM transmitter.

netlist.yaml is generated: edit this file, then rerun. Picture boxes (bbox_px, image px of the deskewed Fig. 3(a)) are
computed here from the picture measurements in config/placement.yaml and the paper dimensions in config/cells.yaml,
never from the built layout:
- conf L (located): electrodes, squares and grating couplers from their measured boxes / centres and sizes; routes
  from their own bend circle fits and measured rows, ended at the neighbouring components' joints (a coupler taper end
  from the measured taper length; a mode (de)multiplexer, MWG or FP end from the measured L23 end plus paper lengths).
- conf I (inferred, not resolved on the picture): mode (de)multiplexers, MWGs, FP cavities and the straights before
  the gratings, from the measured L23 end and grating gaps with the paper / assumed dimensions.

Run from the repository root:
    uv run python -m pic_layouts.chips.liu2023-tfln-wdm-tx.netlist_gen
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
N_CH = 4
LAM = [1531, 1551, 1571, 1591]          # design wavelengths, nm [paper: p.5]


def _r(v: float) -> float:
    return round(float(v), 1)


def boxes() -> dict[str, list[float]]:
    """bbox_px per instance id (image px, y down)."""
    cfg = chipcfg.active()
    pl: dict[str, Any] = cfg.load("placement.yaml")
    cells: dict[str, Any] = cfg.load("cells.yaml")
    mux, mf, mp = cells["mux"], cells["mwg_filter"], cells["mwg_fp"]
    ft = pl["features"]
    fits = ft["bend_fits"]
    g = ft["gc_px"]
    hw = ft["waveguide_px"] / 2
    px = geom.len_um_to_px
    ch = pl["channels"]
    ya_bus, ya_mod = pl["rows"]["bus_a_y"], pl["rows"]["mod_a_y"]
    mux_len = px(mux["L01"] + mux["L12"] + mux["L23"])
    gap_f, gap_m = pl["grating_gap_px"]["filter"], pl["grating_gap_px"]["modulator"]
    gw, gl, tl = g["width"] / 2, g["grating_length"] / 2, g["taper_length"]
    b: dict[str, list[float]] = {}

    def put(name: str, x0: float, y0: float, x1: float, y1: float) -> None:
        b[name] = [_r(min(x0, x1)), _r(min(y0, y1)), _r(max(x0, x1)), _r(max(y0, y1))]

    def gc_up(name: str, cx: float, cy: float) -> float:
        """Coupler with its taper pointing up (image -y); returns the taper-end y."""
        put(name, cx - gw, cy - gl - tl, cx + gw, cy + gl)
        return cy - gl - tl

    # mode (de)multiplexer local extent about the A input centre: A top wa2 - wa1/2 above, B bottom wa1/2 + wg1 + wb1
    a_top = px(mux["wa2"] - mux["wa1"] / 2)
    b_bot = px(mux["wa1"] / 2 + mux["wg1"] + mux["wb1"])
    a_shift = px((mux["wa2"] - mux["wa1"]) / 2)
    xe = [(ch["l23_end_x_bus"][i] + ch["l23_end_x_mod"][i]) / 2 for i in range(N_CH)]
    mwg_end = []
    for i in range(N_CH):
        k = i + 1
        x_ms = xe[i] - mux_len
        lf = px(int(mf["N"]) * float(mf["periods"][i]))
        lr = px(2 * int(mp["N"]) * float(mp["periods"][i]) + float(mp["Lwg"]))
        hf = px(float(mf["W"]) / 2 + float(mf["delta0"]))
        hr = px(float(mp["W"]) / 2 + float(mp["delta0"]))
        hl = px(float(mux["wa2"]) / 2)
        for blk, ya, gap, length, h, name in (("wdm", ya_bus, gap_f, lf, hf, f"wdm_mwg{k}"),
                                              ("mod", ya_mod, gap_m, lr, hr, f"mod{k}_fp")):
            put(f"{blk}_mux{k}" if blk == "wdm" else f"mod{k}_mux", x_ms, ya - a_top, xe[i], ya + b_bot)
            axis = ya - a_shift
            put(f"wdm_link{k}" if blk == "wdm" else f"mod{k}_link", xe[i], axis - hl, xe[i] + gap, axis + hl)
            put(name, xe[i] + gap, axis - h, xe[i] + gap + length, axis + h)
        mwg_end.append(xe[i] + gap_f + lf)
        fp_end = xe[i] + gap_m + lr
        # routes (conf L): own bend fit, measured rows / coupler boxes, joints as described in the module docstring
        f = fits[f"inbend{k}"]
        t_in = gc_up(f"mod{k}_gc_in", *ch["gc_input"][i])
        put(f"mod{k}_in", f["cx"] - f["r"] - hw, f["cy"] - f["r"] - hw, x_ms, t_in)
        f = fits[f"loop{k}"]
        put(f"mod{k}_loop", f["cx"] - f["r"] - hw, f["cy"] - f["r"] - hw, x_ms, f["cy"] + f["r"] + hw)
        f = fits[f"thru{k}"]
        t_th = gc_up(f"mod{k}_gc_thru", *ch["gc_through"][i])
        put(f"mod{k}_thru", fp_end, f["cy"] - f["r"] - hw, f["cx"] + f["r"] + hw, t_th)
    for i in range(N_CH - 1):
        put(f"wdm_bus{i + 1}", mwg_end[i], ya_bus - hw, xe[i + 1] - mux_len, ya_bus + hw)
    cx, cy = pl["gc_output"]
    put("wdm_gc_out", cx - gw, cy - gl, cx + gw, cy + gl + tl)
    f = fits["out_bend"]
    put("wdm_out", f["cx"] - f["r"] - hw, cy + gl + tl, xe[0] - mux_len, f["cy"] + f["r"] + hw)
    t_end = gc_up("wdm_gc_end", *pl["gc_bus_end"])
    f = fits["bus_end"]
    put("wdm_end", mwg_end[-1], f["cy"] - f["r"] - hw, f["cx"] + f["r"] + hw, t_end)
    for k in range(N_CH):
        put(f"mod{k + 1}_el_top", *ft["electrode_boxes"][2 * k])
        put(f"mod{k + 1}_el_bot", *ft["electrode_boxes"][2 * k + 1])
    for i, bx in enumerate(ft["mark_boxes"], start=1):
        put(f"mark{i}", *bx)
    return b


def main() -> None:
    chipcfg.use(CHIP)
    cfg = chipcfg.active()
    pl: dict[str, Any] = cfg.load("placement.yaml")
    cells: dict[str, Any] = cfg.load("cells.yaml")
    per = [round(v * 1000) for v in cells["mwg_filter"]["periods"]]
    link_mod = round(geom.len_px_to_um(pl["grating_gap_px"]["modulator"]), 1)
    link_wdm = round(geom.len_px_to_um(pl["grating_gap_px"]["filter"]), 1)
    bb = boxes()
    used: set[str] = set()
    L: list[str] = []
    w = L.append
    w("""# Netlist of the Liu et al. 2023 four-channel TFLN WDM transmitter (schema pic-netlist/2; reference:
# pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one.
# Instance id = GDS instance name (unique, block-prefixed). Locators: Liu et al., Light: Advanced Manufacturing 4, 13
# (2023). bbox_px: image px of the deskewed Fig. 3(a) (config/scale.yaml), computed from the picture measurements
# (config/placement.yaml) and paper dimensions, not from the built layout: for located instances (conf L) the measured
# feature (electrode, square and coupler boxes; routes from their own bend fits, ended at the neighbouring joints);
# for inferred ones (conf I) the paper-dimensioned component at the measured end of L23 and grating gaps.
# Stated counts [paper: p.3 Fig. 1(a)]: 4 modulators, 4 filter stages, 4 channel inputs, 1 output.
# Direction of optical connections: signal flow (channel input -> modulator -> filter -> output); the bus-end and
# through-port links follow the light not reflected by the gratings. Electrical connections (electrode -> FP e1 / e2)
# are schematic-only: the electrodes drive the cavity electro-optically, without metal contact, so the FP cell has no
# e1 / e2 port in the layout.
schema: pic-netlist/2
chip: {id: liu2023_tfln_wdm_tx, name: "Four-channel TFLN WDM transmitter (Liu et al. 2023)"}

categories:
  gc: {name: Grating coupler, color: "#90a4ae", desc: "fiber grating couplers at the channel inputs and the output, and at the modulator through ports and the bus far end (these two kinds are not described in the paper)"}
  mux: {name: Mode (de)multiplexer, color: "#40c4ff", desc: "adiabatic dual-core taper, TE0 (waveguide B) to TE1 (waveguide A)"}
  mwg: {name: Multimode waveguide grating, color: "#69f0ae", desc: "Gaussian-apodized MWG reflecting forward TE1 into backward TE0"}
  fp: {name: FP-cavity modulator, color: "#ffd740", desc: "2 x 2 Fabry-Perot cavity between two MWG reflectors"}
  electrode: {name: Electrode, color: "#ffab40", desc: "Ti/Au electrode beside the cavity, also the probe pad"}
  wg: {name: Waveguide, color: "#4dd0e1", desc: "routing waveguides, straights and tapers"}
  mark: {name: Gold-coloured square, color: "#bcaaa4", desc: "small gold-coloured squares on the picture (gold inferred from the colour); identity not stated"}

blocks:""")
    for k in range(1, N_CH + 1):
        w(f"  - {{id: mod{k}, name: Channel {k} modulator, color: \"#ffd740\", desc: \"input coupler, FP-cavity modulator ({LAM[k-1]} nm design), through port and loop to the filter\", source: \"[paper: p.3 Fig. 1(a, b); p.5] [measured: through port]\", gds_path: [/mod{k}]}}")
    w("  - {id: wdm, name: Four-channel WDM filter, color: \"#69f0ae\", desc: \"four cascaded stages (mode (de)multiplexer and MWG), output and bus-end couplers\", source: \"[paper: p.3 Fig. 1(a, c); p.4-5]\", gds_path: [/wdm]}")
    w("  - {id: marks, name: Gold-coloured squares, color: \"#bcaaa4\", desc: \"eight small gold-coloured squares on the picture; not described in the paper\", source: \"[measured: Fig. 3(a) picture]\"}")
    w("\ninstances:")
    at: dict[str, list[int]] = {}
    for k in range(1, N_CH + 1):
        at.update({f"mod{k}_gc_in": [0, 0], f"mod{k}_mux": [1, 0], f"mod{k}_fp": [2, 1], f"mod{k}_gc_thru": [3, 1],
                   f"mod{k}_el_top": [2, 2], f"mod{k}_el_bot": [2, 3]})

    def inst(id_: str, name: str, short: str, cat: str, block: str, sym: str, ports: list[str] | None, conf: str,
             source: str, desc: str = "", schematic: bool = True) -> None:
        used.add(id_)
        s = f"  - {{id: {id_}, name: \"{name}\", short: {short}, category: {cat}, block: {block}, symbol: {sym}, "
        if id_ in at:
            s += f"at: {at[id_]}, "
        if ports:
            s += f"ports: [{', '.join(ports)}], "
        s += f"conf: {conf}, bbox_px: {bb[id_]}, source: \"{source}\""
        if desc:
            s += f", desc: \"{desc}\""
        if not schematic:
            s += ", schematic: false"
        w(s + "}")

    end_src = "[measured: ends at the end of L23, line darkness drop where waveguide B ends]"
    for k in range(1, N_CH + 1):
        w(f"  # channel {k}")
        inst(f"mod{k}_gc_in", f"Channel {k} input grating coupler", f"IN{k}", "gc", f"mod{k}", "gc", ["o1"], "L",
             f"[paper: p.3 Fig. 1(a) channel #{k}; p.7 grating couplers] [measured: grating region box, taper length]")
        inst(f"mod{k}_mux", f"Modulator {k} mode (de)multiplexer", f"MX{k}", "mux", f"mod{k}", "coupler",
             ["o1", "o2", "o3"], "I", f"[paper: p.4 dimensions; p.3 Fig. 1(b)] {end_src}",
             "o1 A left (reflected output), o2 B left (input), o3 A right (to the cavity)")
        inst(f"mod{k}_link", f"Straight, 2 um wide, {link_mod} um long, modulator {k} mode (de)multiplexer to cavity",
             "w", "wg", f"mod{k}", "box", None, "I",
             "[paper: p.4 width wa2] [measured: cavity start after the end of L23, apodization-envelope fit]; Fig. 1(b) draws no gap",
             schematic=False)
        inst(f"mod{k}_fp", f"Modulator {k} FP cavity", f"FP{k}", "fp", f"mod{k}", "box", ["o1", "o2", "e1", "e2"], "I",
             "[paper: p.5 N 180, delta0 600 nm, Lwg 20 um; p.3 Fig. 1(b)] [measured: start, apodization-envelope fit in the electrode gap] [assumed] reflector period = channel filter period (not stated)",
             "MWG reflector, 20 um straight, MWG reflector; e1 / e2 are schematic-only")
        inst(f"mod{k}_el_top", f"Modulator {k} upper electrode", f"E{k}U", "electrode", f"mod{k}", "pad", ["e1"], "L",
             "[paper: p.5 G-S electrodes, d 5 um; p.8 GS pads] [measured: electrode box]", "which electrode is ground is not stated")
        inst(f"mod{k}_el_bot", f"Modulator {k} lower electrode", f"E{k}L", "electrode", f"mod{k}", "pad", ["e1"], "L",
             "[paper: p.5 G-S electrodes, d 5 um; p.8 GS pads] [measured: electrode box]", "which electrode is ground is not stated")
        inst(f"mod{k}_gc_thru", f"Modulator {k} through-port grating coupler", f"T{k}", "gc", f"mod{k}", "gc", ["o1"], "L",
             "[measured: picture, the waveguide past the electrodes ends in a grating coupler]", "not drawn in Fig. 1(a)")
        inst(f"mod{k}_in", f"Waveguide, channel {k} input to modulator {k}", "w", "wg", f"mod{k}", "box", None, "L",
             "[paper: p.3 Fig. 1(a)] [measured: bend fit and route on the picture] [assumed] 10 um taper 1 to 0.6 um", schematic=False)
        inst(f"mod{k}_thru", f"Waveguide, modulator {k} through port", "w", "wg", f"mod{k}", "box", None, "L",
             "[measured: bend fit and route on the picture] [assumed] taper 2 to 1 um", schematic=False)
        inst(f"mod{k}_loop", f"Waveguide loop, modulator {k} to filter stage {k}", "w", "wg", f"mod{k}", "box", None, "L",
             "[paper: p.3 Fig. 1(a)] [measured: semicircle fit] [assumed] 10 um taper 1 to 0.6 um", schematic=False)
    w("  # four-channel WDM filter")
    for k in range(1, N_CH + 1):
        inst(f"wdm_mux{k}", f"Filter stage {k} mode (de)multiplexer", f"MUX{k}", "mux", "wdm", "coupler", ["o1", "o2", "o3"], "I",
             f"[paper: p.4 dimensions; p.3 Fig. 1(c)] {end_src}",
             "o1 A left (toward the output), o2 B left (from the modulator), o3 A right (to the MWG)")
        inst(f"wdm_link{k}", f"Straight, 2 um wide, {link_wdm} um long, stage {k} mode (de)multiplexer to MWG", "w", "wg", "wdm",
             "box", None, "I",
             "[paper: p.4 width wa2] [measured: MWG start after the end of L23, apodization-envelope fit]; Fig. 1(c) draws no gap",
             schematic=False)
        inst(f"wdm_mwg{k}", f"Filter stage {k} MWG ({per[k-1]} nm period, {LAM[k-1]} nm)", f"MWG{k}", "mwg", "wdm", "box", ["o1", "o2"], "I",
             f"[paper: p.4-5 W 2 um, N 450, delta0 640 nm, b 10, period {per[k-1]} nm; p.3 Fig. 1(c)] [measured: start, apodization-envelope fit]")
    inst("wdm_gc_out", "Output grating coupler", "OUT", "gc", "wdm", "gc", ["o1"], "L",
         "[paper: p.3 Fig. 1(a) output; p.7 grating couplers] [measured: grating region box, taper length]")
    inst("wdm_gc_end", "Bus far-end grating coupler", "END", "gc", "wdm", "gc", ["o1"], "L",
         "[measured: picture, the bus past stage 4 ends in a grating coupler]", "not drawn in Fig. 1(a)")
    for k in range(1, N_CH):
        inst(f"wdm_bus{k}", f"Bus waveguide, stage {k} to stage {k+1}", "w", "wg", "wdm", "box", None, "L",
             "[paper: p.3 Fig. 1(a)] [measured: bus row] [assumed] taper 2 to 1 um", schematic=False)
    inst("wdm_out", "Waveguide, filter to output coupler", "w", "wg", "wdm", "box", None, "L",
         "[paper: p.3 Fig. 1(a)] [measured: bend fit and route on the picture]", schematic=False)
    inst("wdm_end", "Waveguide, filter to bus far-end coupler", "w", "wg", "wdm", "box", None, "L",
         "[measured: bend fit and route on the picture] [assumed] taper 2 to 1 um", schematic=False)
    w("  # gold-coloured squares")
    for i in range(1, len(pl["marks"]) + 1):
        inst(f"mark{i}", f"Gold-coloured square {i}", f"M{i}", "mark", "marks", "box", None, "L",
             "[measured: colour-deviation box on the picture] identity not stated; gold inferred from the colour", schematic=False)
    missing = set(bb) - used
    if missing:
        raise ValueError(f"boxes without an instance: {sorted(missing)}")

    w("\nconnections:")
    for k in range(1, N_CH + 1):
        w(f"  - {{from: mod{k}_gc_in.o1, to: mod{k}_mux.o2, via: mod{k}_in, source: \"[paper: p.3 Fig. 1(a, b) input TE0 into waveguide B]\"}}")
        w(f"  - {{from: mod{k}_mux.o3, to: mod{k}_fp.o1, via: mod{k}_link, source: \"[paper: p.3 Fig. 1(b)] [measured: straight between them]\"}}")
        w(f"  - {{from: mod{k}_fp.o2, to: mod{k}_gc_thru.o1, via: mod{k}_thru, source: \"[measured: route on the picture]\"}}")
        w(f"  - {{from: mod{k}_mux.o1, to: wdm_mux{k}.o2, via: mod{k}_loop, source: \"[paper: p.3 Fig. 1(a) modulator output to the filter stage B input]\"}}")
    for k in range(1, N_CH):
        w(f"  - {{from: wdm_mwg{k}.o1, to: wdm_mux{k}.o3, via: wdm_link{k}, source: \"[paper: p.3 Fig. 1(c) MWG after the mode (de)multiplexer] [measured: straight between them]\"}}")
    w(f"  - {{from: wdm_mux{N_CH}.o3, to: wdm_mwg{N_CH}.o1, via: wdm_link{N_CH}, source: \"[paper: p.3 Fig. 1(c) MWG after the mode (de)multiplexer] [measured: straight between them]\"}}")
    for k in range(1, N_CH):
        w(f"  - {{from: wdm_mux{k+1}.o1, to: wdm_mwg{k}.o2, via: wdm_bus{k}, source: \"[paper: p.3 Fig. 1(a) cascade; p.5 order lambda1 < lambda4 from the output]\"}}")
    w("  - {from: wdm_mux1.o1, to: wdm_gc_out.o1, via: wdm_out, source: \"[paper: p.3 Fig. 1(a) output]\"}")
    w(f"  - {{from: wdm_mwg{N_CH}.o2, to: wdm_gc_end.o1, via: wdm_end, source: \"[measured: route on the picture]\"}}")
    note = "schematic-only: electrode beside the cavity, electro-optic drive, no metal contact"
    for k in range(1, N_CH + 1):
        w(f"  - {{from: mod{k}_el_top.e1, to: mod{k}_fp.e1, kind: electrical, note: \"{note}\", source: \"[paper: p.5; p.3 Fig. 1(b)]\"}}")
        w(f"  - {{from: mod{k}_el_bot.e1, to: mod{k}_fp.e2, kind: electrical, note: \"{note}\", source: \"[paper: p.5; p.3 Fig. 1(b)]\"}}")
    src_n = "[paper: p.3 Fig. 1(a); p.1 abstract]"
    w(f"""
stated_counts:
  modulators: {{count: {N_CH}, category: fp, source: "{src_n} four FP-cavity modulators"}}
  filter_stages: {{count: {N_CH}, category: mwg, source: "{src_n} four-channel WDM filter, one MWG per stage"}}
  inputs: {{count: {N_CH}, ids: '^mod\\d_gc_in$', source: "{src_n} four channel inputs"}}
  outputs: {{count: 1, ids: '^wdm_gc_out$', source: "[paper: p.3 Fig. 1(a)] one multiplexed output"}}

nets:""")
    for k in range(1, N_CH + 1):
        for side in ("upper", "lower"):
            w(f"  - {{name: mod{k}/ch{k}_electrode_{side}, source: \"[paper: p.5 G-S electrode pair per modulator] "
              f"name: modulator {k} {side} electrode\"}}")
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true}")
    out = CHIP / "netlist.yaml"
    out.write_text("\n".join(L) + "\n")
    print(f"wrote {out.name}: {len(used)} instances")


if __name__ == "__main__":
    main()
