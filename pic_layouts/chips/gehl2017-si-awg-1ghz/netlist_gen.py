"""Generate netlist.yaml (schema pic-netlist/2) for the Gehl et al. 2017 1 GHz silicon AWG from plan.py and
config/placement.yaml. The 35 arms repeat one pattern, so the netlist is generated; netlist.yaml is this script's
output ("generated, do not edit").

Run from the repository root:
    uv run python -m pic_layouts.chips.gehl2017-si-awg-1ghz.netlist_gen
"""

from __future__ import annotations

from pathlib import Path

import yaml

from pic_layouts.harness import chipcfg

from . import plan as plan_mod

CHIP = Path(__file__).resolve().parent
TOP = "gehl2017_si_awg_1ghz"
FIG = "p.3 Fig. 1(a)"


def r1(v: float) -> float:
    return round(float(v), 1)


def main() -> None:
    cfg = chipcfg.use(CHIP)
    p = plan_mod.Plan(cfg.um_per_px())
    P, C = p.P, p.C
    s = p.s
    ps_c = C["phase_shifter"]
    sb_h = 2 * p.r * p.turns
    nl: dict = {
        "schema": "pic-netlist/2",
        "chip": {"id": TOP, "name": "1 GHz silicon AWG with 35 thermo-optic phase shifters"},
        "categories": {
            "star": {"name": "Star coupler", "color": "#40c4ff", "desc": "silicon slab free-propagation regions"},
            "switchback": {"name": "Switchback", "color": "#ffd740",
                           "desc": "delay sections: 17 passes and 16 turns of 180 deg at 6 um radius"},
            "phase": {"name": "Phase shifter", "color": "#ff8a65",
                      "desc": "thermo-optic phase shifters: two n+ doped slab strips in series beside a rib waveguide"},
            "wg": {"name": "Waveguide", "color": "#4dd0e1", "desc": "arm routes, slab tapers and rib sections"},
            "pad": {"name": "Wire-bond pad", "color": "#ffcc80", "desc": "pads of the phase shifters"},
            "trace": {"name": "Metal trace", "color": "#ffe0b2",
                      "desc": "row runs to the column edges, wedge sectors and pad risers (drawn); the joints from "
                              "the phase-shifter leads to the row runs, the lines between the column edges and the "
                              "wedges and the two common ground traces (described, not drawn)"},
            "io": {"name": "Edge coupler", "color": "#90a4ae", "desc": "inverse silicon tapers at the die edges"},
            "unresolved": {"name": "Unresolved feature", "color": "#9e9e9e",
                           "desc": "features seen on the picture whose nature it does not resolve"},
        },
        "blocks": [],
        "instances": [],
        "connections": [],
        "stated_counts": {
            "phase_shifters": {"count": 35, "category": "phase",
                               "source": "[paper: p.4 the 35 integrated thermo-optic phase shifters]"},
            "switchbacks": {"count": 70, "category": "switchback",
                            "source": "[paper: p.3 35 arrayed waveguides; p.3 each waveguide goes through two sets of "
                                      "switchbacks which each contain 16 turns]"},
            "star_couplers": {"count": 2, "category": "star",
                              "source": "[paper: p.3 eleven input waveguides combined at a star coupler; the light "
                                        "recombines at a second star coupler, p.2]"},
            "edge_couplers": {"count": 22, "category": "io",
                              "source": "[paper: p.3 eleven input and output channels; edge coupled with an inverse "
                                        "silicon taper]"},
        },
        "nets": [],
        "schematic": {"dx": 120, "dy": 44, "block_frames": True, "title": True, "views": True},
    }
    B, insts, X = nl["blocks"], nl["instances"], nl["connections"]

    def arm_set_desc(hi: bool) -> str:
        """Plain-word pad rows of one arm set, read from the pad map (placement.yaml pads)."""
        parts = []
        for w in p.wedges.values():
            ns = sorted(35 - int(v) for v, _j in w.nets if not isinstance(v, str) and (int(v) <= 17) == hi)
            if ns:
                pads = sorted(j + 1 for v, j in w.nets if not isinstance(v, str) and (int(v) <= 17) == hi)
                parts.append(f"signals of phase shifters {ns[0]}-{ns[-1]} to {w.row} pads {pads[0]}-{pads[-1]} "
                             f"({w.name.replace('_', '-')} wedge)")
        gw, gi = p.wedge_of("gnd_hi" if hi else "gnd_lo")
        lead = ("phase-shifter leads point north (mirrored inset (b))" if hi else
                "phase-shifter leads point south (inset (b) orientation)")
        return (f"arms with phase shifters {'18-35' if hi else '1-17'}; {lead}; " + "; ".join(parts)
                + f"; common ground to {gw.row} pad {gw.nets[gi][1] + 1}")

    B.append({"id": "io_in", "name": "Input edge couplers (described, not drawn)", "short": "Input couplers",
              "color": "#90a4ae",
              "desc": "eleven inverse-taper edge couplers on the left die edge and their waveguides to the input star",
              "source": "[paper: p.3 eleven input channels, edge coupled with an inverse silicon taper]"})
    B.append({"id": "star_in", "name": "Input star coupler", "short": "Input star", "color": "#40c4ff",
              "desc": "eleven input waveguides into a slab free-propagation region with 35 array waveguides",
              "source": "[paper: p.3 Fig. 1(c)]", "gds_path": ["/star_in"]})
    for blk, name, short, hi in (("arms_hi", "Arrayed waveguides 18-35 (top rows)", "Arms 18-35", True),
                                 ("arms_lo", "Arrayed waveguides 1-17 (bottom rows)", "Arms 1-17", False)):
        B.append({"id": blk, "name": name, "short": short, "color": "#ffd740",
                  "desc": arm_set_desc(hi),
                  "source": "[paper: p.3 35 arrayed waveguides; p.9 phase shifters 1-17 and 18-35 share two common "
                            "metal ground traces; p.11 phase shift proportional to waveguide length, linearly "
                            "increasing across the 35 waveguides; p.10 Fig. 6(b) cross-talk relative to waveguide 18 "
                            "negative for 1-17, positive for 19-35: waveguide 35 is the longest] [measured: 35 rows on "
                            "Fig. 1(a) p.3, the top row has the widest switchbacks, the phase-shifter staircase changes "
                            "direction between rows 17 and 18]", "gds_path": [f"/{blk}"]})
        for a in p.arms:
            if a.ps_rot != hi:
                continue
            B.append({"id": f"arm{a.n:02d}", "name": f"Arm {a.n}", "short": f"Arm {a.n}", "parent": blk,
                      "color": "#ffd740",
                      "desc": f"arrayed waveguide {a.n} (row {a.k + 1} from the top), {a.length / 1e4:.3g} cm",
                      "source": f"[measured: row y {r1(p.ypx(a.y_rib))} px in the aligned picture, Fig. 1(a) p.3]",
                      "gds_path": [f"/{blk}/arm{a.n:02d}"]})
    B.append({"id": "star_out", "name": "Output star coupler", "short": "Output star", "color": "#40c4ff",
              "desc": "35 array waveguides into a slab free-propagation region with eleven output waveguides",
              "source": "[paper: p.3 Fig. 1(c)] [measured: callout circle (c) on Fig. 1(a) p.3]",
              "gds_path": ["/star_out"]})
    B.append({"id": "io_out", "name": "Output edge couplers (described, not drawn)", "short": "Output couplers",
              "color": "#90a4ae",
              "desc": "eleven inverse-taper edge couplers on the right die edge and their waveguides from the output "
                      "star",
              "source": "[paper: p.3 eleven output channels, edge coupled with an inverse silicon taper]"})
    B.append({"id": "dc", "name": "Pads and metal traces", "short": "Pads", "color": "#ffcc80",
              "desc": "two rows of 20 wire-bond pads, four metal wedges with their pad risers, the signal runs of "
                      "every phase shifter along its row, and the signal lines between them (not drawn)",
              "source": "[paper: p.4 the 35 phase shifters are wire bonded to a breakout board; p.9 two common "
                        "ground traces] [measured: pad rows, pad risers and metal wedges on Fig. 1(a) p.3]",
              "gds_path": ["/dc"]})
    B.append({"id": "ground", "name": "Common ground traces (described, not drawn)", "short": "Ground traces",
              "color": "#ffe0b2",
              "desc": "the two common ground traces of phase shifters 1-17 and 18-35, with the ground runs along the "
                      "rows and the ground sectors of the wedges (the joints from the leads to the runs and the "
                      "traces between the runs and the sectors are not drawn)",
              "source": "[paper: p.9 phase shifters 1-17 and 18-35 share two common metal ground traces]"})
    for gid, rng in (("gnd_hi", "18-35"), ("gnd_lo", "1-17")):
        B.append({"id": f"ground_{gid[4:]}", "name": f"Common ground of phase shifters {rng}",
                  "short": f"Ground {rng}", "parent": "ground", "color": "#ffe0b2",
                  "desc": f"ground runs and lead joints of phase shifters {rng}, their common ground trace and its "
                          f"wedge sector",
                  "source": f"[paper: p.9 phase shifters {rng} share a common metal ground trace]"})
    gblk = {}                                       # arm number -> ground child block id (two halves per ground,
    for gid in ("gnd_hi", "gnd_lo"):                # for a readable schematic view)
        ns = sorted(p.arms[k].n for k, _ln in p.ground_runs(gid))
        h = (len(ns) + 1) // 2
        for part, sub in (("a", ns[:h]), ("b", ns[h:])):
            bid = f"ground_{gid[4:]}_{part}"
            B.append({"id": bid, "name": f"Ground runs of phase shifters {sub[0]}-{sub[-1]}",
                      "short": f"Runs {sub[0]}-{sub[-1]}", "parent": f"ground_{gid[4:]}", "color": "#ffe0b2",
                      "desc": f"ground runs and lead joints of phase shifters {sub[0]}-{sub[-1]}",
                      "source": "[paper: p.9] [measured: row metal, Fig. 1(a) p.3]"})
            gblk.update({n: bid for n in sub})
    wblk = {}                                       # pad (row, index) -> wedge block id
    for w in p.wedges.values():
        bid = f"dc_{w.name}"
        rows = sorted(j + 1 for _n, j in w.nets)
        where = w.name.replace("_", "-")
        B.append({"id": bid, "name": f"{where.capitalize()} wedge: {w.row} pads {rows[0]}-{rows[-1]} and their lines",
                  "short": f"{where.capitalize()} wedge", "parent": "dc", "color": "#ffcc80",
                  "desc": "the pads of one metal wedge and the lines from the phase shifters to them (lines described, "
                          "not drawn)",
                  "source": "[measured: wedge outline and pad risers, Fig. 1(a) p.3] [paper: p.4 the phase shifters "
                            "are wire bonded to a breakout board; p.9 two common ground traces]"})
        for _n, j in w.nets:
            wblk[(w.row, j)] = bid

    sw_src = ("[paper: p.3 two sets of switchbacks with 16 turns of 180 deg each; p.4 the length increment is in the "
              "straight sections; p.4 bend radius 6 um, Fig. 1(e) p.3] [measured: inset (d), (e) p.3]")
    for side in ("in", "out"):
        x0, y0 = p.star_in_xy if side == "in" else p.star_out_xy
        L = p.L_fpr
        box = p.bbox_px(x0 - 60, y0 + 50, x0 + 60, y0 - L - 70)
        insts.append({"id": f"sc_{side}", "name": f"{'Input' if side == 'in' else 'Output'} star coupler (11 x 35)",
                  "short": "SC1" if side == "in" else "SC2", "category": "star", "block": f"star_{side}",
                  "symbol": "splitter" if side == "in" else "combiner",
                  "ports": {"io": [f"oi{q:02d}" for q in range(1, 12)], "array": [f"oa{m:02d}" for m in range(1, 36)]},
                  "conf": "I" if side == "in" else "L", "bbox_px": box,
                  "source": ("[paper: p.3 Fig. 1(c) eleven input waveguides along an arc, slab free-propagation "
                             "region, 35 output waveguides] [measured: inset (c) slab 182 um, array pitch 2.5 um, I/O "
                             "pitch 3.1 um] [assumed: Rowland geometry] "
                             + ("[measured: x on the input lane band, x 285.1-285.8 px in the aligned picture, Fig. "
                                "1(a) p.3] [assumed: at the height of the output star; the input star itself is not "
                                "resolved]" if side == "in" else
                                "[measured: callout circle (c) at (824.5, 522) px, Fig. 1(a) p.3; x on the output lane "
                                "band]")),
                  "desc": "array side up, I/O side down (inset (c) orientation)"})
    for a in p.arms:
        nn = f"a{a.n:02d}"
        blk = f"arm{a.n:02d}"
        yr = p.ypx(a.y_rib)
        sxl, sxr = p.xpx(a.xs_l_meas), p.xpx(a.xs_r_meas)
        cl, cr = p.xpx(a.x_il), p.xpx(a.x_ir)
        insts.append({"id": f"wg_in_{nn}", "name": f"Arm {a.n} input route", "category": "wg", "block": blk,
                  "ports": ["o1", "o2"], "schematic": False, "conf": "I",
                  "source": "[paper: p.3 the light is directed along the left edge of the chip; one by one each "
                            "waveguide turns to the right] [measured: input lane band at x 285.4 px in the aligned "
                            "picture, Fig. 1(a) p.3; inset (c) fan shape] [assumed: lanes at 4.7 um pitch (the inset "
                            "(c) fan width), top arm outermost; Euler bends of 20 um and more]"})
        insts.append({"id": f"sb_l_{nn}", "name": f"Arm {a.n} left switchback", "short": "SB-L",
                  "category": "switchback", "block": blk, "symbol": "box", "ports": ["o1", "o2"], "conf": "L",
                  "bbox_px": p.bbox_px(a.xs_l_meas, a.y_rib, a.x_il, a.y_rib + sb_h),
                  "source": f"{sw_src} [measured: stair edge {r1(sxl)} px, column edge {r1(cl)} px, row {r1(yr)} px "
                            f"in the aligned picture]",
                  "desc": f"17 passes of {a.w_l:.1f} um"})
        insts.append({"id": f"rib_l_{nn}", "name": f"Arm {a.n} left slab taper and rib", "category": "wg", "block": blk,
                  "ports": ["o1", "o2"], "schematic": False, "conf": "I",
                  "source": "[paper: p.4 tapered to a partially etched rib at the centre of the chip] [measured: "
                            "inset (d) slab taper, inset (b) slab band]"})
        xw = a.x_ps + float(ps_c["lead_left_x_um"]) - float(ps_c["lead_width_um"]) / 2
        xe = a.x_ps + float(ps_c["lead_right_x_um"]) + float(ps_c["lead_width_um"]) / 2
        ylo, yhi = (a.y_rib - 20, a.y_rib + 20)
        clamp = (f" [assumed: shifted {a.ps_clamp_um:.0f} um east of the measured step so the doped strips lie on the "
                 f"full slab, past the slab taper]" if abs(a.ps_clamp_um) > 1e-6 else "")
        insts.append({"id": f"ps_{nn}", "name": f"Phase shifter {a.n}", "short": f"PS{a.n}", "category": "phase",
                  "block": blk, "symbol": "phase",
                  "ports": {"optical": ["o1", "o2"], "electrical": ["e1", "e2"]}, "conf": "L",
                  "bbox_px": p.bbox_px(xw, ylo, xe, yhi),
                  "source": (f"[paper: p.4 n+ doped slab regions 1.8 um from the waveguide centre, connected in "
                             f"series; p.9 phase shifters numbered 1-35] [measured: inset (b) p.3 cell] [measured: "
                             f"metal step at x {a.ps_step_px:.1f} px in row {a.k + 1}, aligned picture, Fig. 1(a)]"
                             + clamp),
                  "desc": ("leads north (mirrored copy of inset (b))" if a.ps_rot else "leads south (inset (b) "
                           "orientation)") + "; signal on the left lead, ground on the return trace and the right "
                           "lead" + ("; shifted east of the measured step to clear the slab taper" if clamp else "")})
        insts.append({"id": f"rib_r_{nn}", "name": f"Arm {a.n} right rib and slab taper", "category": "wg",
                  "block": blk, "ports": ["o1", "o2"], "schematic": False, "conf": "I",
                  "source": "[paper: p.4] [measured: inset (d) slab taper, inset (b) slab band]"})
        insts.append({"id": f"sb_r_{nn}", "name": f"Arm {a.n} right switchback", "short": "SB-R",
                  "category": "switchback", "block": blk, "symbol": "box", "ports": ["o1", "o2"], "conf": "L",
                  "bbox_px": p.bbox_px(a.x_ir, a.y_rib, a.xs_r_meas, a.y_rib + sb_h),
                  "source": f"{sw_src} [measured: column edge {r1(cr)} px, stair edge {r1(sxr)} px, row {r1(yr)} px "
                            f"in the aligned picture]" + (" [measured: inset (d) shortest switchback 126.3 um, the "
                                                         "end condition of the length solve]" if a.k == plan_mod.N - 1 else ""),
                  "desc": f"17 passes of {a.w_r:.1f} um"})
        insts.append({"id": f"wg_out_{nn}", "name": f"Arm {a.n} output route", "category": "wg", "block": blk,
                  "ports": ["o1", "o2"], "schematic": False, "conf": "I",
                  "source": "[measured: output lane band at x 827.1 px in the aligned picture, Fig. 1(a) p.3; inset "
                            "(c) fan shape] [assumed: lanes at 4.7 um pitch along the right edge, top arm outermost; "
                            "Euler bends of 20 um and more]"})
        X.append({"from": f"sc_in.oa{a.m_in + 1:02d}", "to": f"sb_l_{nn}.o1", "via": f"wg_in_{nn}",
                  "kind": "optical", "source": "[paper: p.3]"})
        X.append({"from": f"sb_l_{nn}.o2", "to": f"ps_{nn}.o1", "via": f"rib_l_{nn}", "kind": "optical",
                  "source": "[paper: p.4]"})
        X.append({"from": f"ps_{nn}.o2", "to": f"sb_r_{nn}.o1", "via": f"rib_r_{nn}", "kind": "optical",
                  "source": "[paper: p.4]"})
        X.append({"from": f"sb_r_{nn}.o2", "to": f"sc_out.oa{a.m_out + 1:02d}", "via": f"wg_out_{nn}",
                  "kind": "optical", "source": "[paper: p.3]"})
    # pads, traces
    pc = C["pad"]
    run_src = ("[measured: row metal from the phase-shifter step to the column edge, Fig. 1(a) p.3] [assumed: split of "
               "the row metal into a 4 um signal run 16.5 um beside the core on the lead side and a 4 um ground run "
               "13.9 um beside it on the other side, both from 2 um beyond the inset (b) window; sub-pixel on the die]")
    joint_held = ("joint from the {lead} lead to the {what} row run not resolved on Fig. 1(a) p.3; inset (b) shows "
                  "the leads leaving its window")
    joint_src = ("[measured: inset (b) p.3 both leads run at full width to the inset edge, 33 um from the core, and "
                 "on past it; the row metal, Fig. 1(a) p.3]")
    sec_src = ("[measured: metal wedge outline and the pad-width riser of the pad, Fig. 1(a) p.3] [assumed: split of the "
               "wedge into one sector per pad, 2.5 um apart, order-preserving]")
    held_src = ("path from the row run at the column edge to the wedge not resolved on Fig. 1(a) p.3: the picture shows "
                "no metal inside the column or in the dark triangles between the wedges, the column rims do not read "
                "as metal, and inset (d) shows no metal along the bottom-right column edge where a column-edge path "
                "would run")
    for row, tag in (("top", "t"), ("bottom", "b")):
        ys = pc[f"{row}_y_px"]
        yc = p.Y((ys[0] + ys[1]) / 2)
        hh = (ys[1] - ys[0]) * s / 2
        hw = float(pc["width_px"]) * s / 2
        for i, x in enumerate(P["pads"][f"{row}_x_px"]):
            v = P["pads"][f"{row}_map"][i]
            what = ("not connected on the picture (no riser)" if v is None else
                    ("common ground trace of phase shifters " + ("18-35" if v == "gnd_hi" else "1-17"))
                    if isinstance(v, str) else f"phase shifter {35 - int(v)}")
            insts.append({"id": f"pad_{tag}{i + 1:02d}", "name": f"Pad {i + 1} ({row} row)", "short": f"{tag.upper()}{i + 1}",
                      "category": "pad", "block": wblk.get((row, i), "dc"), "symbol": "pad", "ports": ["e1"], "conf": "L",
                      "bbox_px": p.bbox_px(p.X(x) - hw, yc - hh, p.X(x) + hw, yc + hh),
                      "source": f"[measured: pad centre {x} px, row y {ys[0]}-{ys[1]} px in the aligned picture, Fig. "
                                f"1(a) p.3]",
                      "desc": what})
    for k, row, i, _pts in p.signal_traces():
        a = p.arms[k]
        nn = f"a{a.n:02d}"
        tag = "t" if row == "top" else "b"
        w, _ = p.wedge_of(k)
        side = "east" if a.ps_rot else "west"
        net = f"sig_{nn}"
        insts.append({"id": f"sjoint_{nn}", "name": f"Signal lead joint, phase shifter {a.n} (not drawn)",
                  "short": f"J{a.n}", "category": "trace", "block": f"dc_{w.name}", "symbol": "box",
                  "ports": ["e1", "e2"], "withheld": joint_held.format(lead="left", what="signal"),
                  "source": joint_src,
                  "desc": f"from the end of the left lead to the start of the signal run of row {a.k + 1}"})
        insts.append({"id": f"run_{nn}", "name": f"Signal run, phase shifter {a.n}", "short": f"Run {a.n}", "category": "trace",
                  "block": f"dc_{w.name}", "symbol": "box", "ports": ["e1", "e2"], "conf": "I", "source": run_src,
                  "desc": f"along row {a.k + 1} from beyond the inset (b) window to the {side} column edge"})
        insts.append({"id": f"sigline_{nn}", "name": f"Signal line, phase shifter {a.n} (not drawn)",
                  "short": f"L{a.n}", "category": "trace", "block": f"dc_{w.name}", "symbol": "box", "ports": ["e1", "e2"],
                  "withheld": held_src,
                  "source": "[paper: p.4 the phase shifters are wire bonded to a breakout board, so each has a line "
                            "to its pad] [measured: its row run ends at the column edge and its wedge sector at the "
                            "wedge base, Fig. 1(a) p.3]",
                  "desc": f"from the {side} column edge at row {a.k + 1} to the {w.name.replace('_', '-')} wedge"})
        insts.append({"id": f"sec_{nn}", "name": f"Wedge sector and riser, phase shifter {a.n}", "short": f"Sector {a.n}",
                  "category": "trace",
                  "block": f"dc_{w.name}", "schematic": False, "conf": "I", "source": sec_src,
                  "desc": f"{w.name.replace('_', ' ')} wedge, pad {i + 1} of the {row} row"})
        X.append({"from": f"ps_{nn}.{p.sig_port(a)}", "to": f"sjoint_{nn}.e1", "kind": "electrical", "net": net,
                  "source": "[measured: inset (b) left lead]"})
        X.append({"from": f"sjoint_{nn}.e2", "to": f"run_{nn}.e1", "kind": "electrical", "net": net,
                  "source": "[measured: row metal, Fig. 1(a) p.3]"})
        X.append({"from": f"run_{nn}.e2", "to": f"sigline_{nn}.e1", "kind": "electrical", "net": net,
                  "source": "[measured: row metal, Fig. 1(a) p.3]"})
        X.append({"from": f"sigline_{nn}.e2", "to": f"pad_{tag}{i + 1:02d}.e1", "via": f"sec_{nn}",
                  "kind": "electrical", "net": net,
                  "source": "[paper: p.4 each phase shifter wire bonded to the breakout board] [measured: wedge and "
                            "riser, Fig. 1(a) p.3] [assumed: pad order]"})
        nl["nets"].append({"name": net, "source": "[paper: p.4] one signal net per phase shifter"})
    for net, hi in (("gnd_lo", False), ("gnd_hi", True)):
        w, iw = p.wedge_of(net)
        row, i = w.row, w.nets[iw][1]
        rng = "18-35" if hi else "1-17"
        tag = "t" if row == "top" else "b"
        side = "east" if hi else "west"
        insts.append({"id": net, "name": f"Common ground trace, phase shifters {rng} (not drawn)", "short": f"GND {rng}",
                  "category": "trace", "block": f"ground_{net[4:]}", "symbol": "box", "ports": ["e1"],
                  "withheld": ("path of the common ground trace not shown on Fig. 1(a) p.3: no metal inside the column "
                               "or in the dark triangles between the wedges, and the column rims do not read as metal; "
                               "the paper states only that the two ground traces exist"),
                  "source": (f"[paper: p.9 phase shifters {rng} share a common metal ground trace; heat also flows "
                             f"through the metal traces] [measured: its ground runs end at the {side} column edge; "
                             f"outermost pad and riser of the {w.name.replace('_', '-')} wedge, Fig. 1(a) p.3]"),
                  "desc": "one metal network joining its pad and every ground run; drawn only at its ends"})
        gs = f"gsec_{net.split('_')[1]}"
        insts.append({"id": gs, "name": f"Wedge sector and riser, ground of phase shifters {rng}",
                  "short": f"GND {rng} sector", "category": "trace",
                  "block": f"ground_{net[4:]}", "schematic": False, "conf": "I", "source": sec_src,
                  "desc": f"{w.name.replace('_', ' ')} wedge, pad {i + 1} of the {row} row"})
        X.append({"from": f"{net}.e1", "to": f"pad_{tag}{i + 1:02d}.e1", "via": gs, "kind": "electrical",
                  "net": net,
                  "source": f"[paper: p.9] [measured: outermost pad of the {w.name.replace('_', '-')} wedge] "
                            f"[assumed: the outermost pad is the ground]"})
        for k, _ln in p.ground_runs(net):
            a = p.arms[k]
            nn = f"a{a.n:02d}"
            insts.append({"id": f"gjoint_{nn}", "name": f"Ground lead joint, phase shifter {a.n} (not drawn)",
                      "short": f"GJ{a.n}", "category": "trace", "block": gblk[a.n], "symbol": "box",
                      "ports": ["e1", "e2"], "withheld": joint_held.format(lead="right", what="ground"),
                      "source": joint_src,
                      "desc": f"from the end of the right lead (return trace) to the start of the ground run of row "
                              f"{a.k + 1}"})
            insts.append({"id": f"grun_{nn}", "name": f"Ground run, phase shifter {a.n}", "short": f"GND run {a.n}",
                      "category": "trace", "block": gblk[a.n], "symbol": "box", "ports": ["e1", "e2"], "conf": "I",
                      "source": run_src,
                      "desc": f"along row {a.k + 1} from beyond the inset (b) window to the {side} column edge"})
            X.append({"from": f"ps_{nn}.{p.gnd_port(a)}", "to": f"gjoint_{nn}.e1", "kind": "electrical",
                      "net": net, "source": "[measured: inset (b) right lead]"})
            X.append({"from": f"gjoint_{nn}.e2", "to": f"grun_{nn}.e1", "kind": "electrical", "net": net,
                      "source": "[measured: row metal, Fig. 1(a) p.3]"})
            X.append({"from": f"grun_{nn}.e2", "to": f"{net}.e1", "kind": "electrical", "net": net,
                      "source": f"[paper: p.9 common ground trace of phase shifters {rng}] [measured: row metal]"})
        nl["nets"].append({"name": net, "source": f"[paper: p.9 common ground of phase shifters {rng}]"})
    insts.append({"id": "pad_outlines", "name": "Dashed outlines beside the pad rows", "category": "unresolved",
              "block": "dc", "schematic": False,
              "withheld": ("two dashed lines at pad pitch above the top pads (y 157 and 167 px) and below the bottom "
                           "pads (y 552 and 563 px); the picture does not show what they are or whether they join "
                           "the drawn pads"),
              "source": "[measured: 7x crops of Fig. 1(a) p.3]"})
    for side, nm in (("in", "input"), ("out", "output")):
        for q in range(1, 12):
            insts.append({"id": f"ec_{side}{q:02d}", "name": f"Edge coupler, {nm} {q}", "short": f"{'I' if side == 'in' else 'O'}{q}",
                      "category": "io", "block": f"io_{side}", "symbol": "edge", "ports": ["o1"],
                      "withheld": ("inverse-taper edge coupler and its waveguide from the star coupler to the "
                                   f"{'left' if side == 'in' else 'right'} die edge: not visible on Fig. 1(a) (the "
                                   "fibres meet the die edges at about y 555-565 px)"),
                      "source": "[paper: p.3 light is edge coupled onto the chip with an inverse silicon taper; "
                                "eleven inputs and outputs]"})
            if side == "in":
                X.append({"from": f"ec_in{q:02d}.o1", "to": f"sc_in.oi{q:02d}", "kind": "optical",
                          "source": "[paper: p.3]"})
            else:
                X.append({"from": f"sc_out.oi{q:02d}", "to": f"ec_out{q:02d}.o1", "kind": "optical",
                          "source": "[paper: p.3]"})
    out = CHIP / "netlist.yaml"
    head = ("# generated by netlist_gen.py, do not edit. Gehl et al., Optics Express 25, 6320 (2017): 1 GHz silicon "
            "AWG, 35 arms.\n")

    class _D(yaml.SafeDumper):
        pass

    def _flow(d, data):
        return d.represent_mapping("tag:yaml.org,2002:map", data, flow_style=True)

    lines = [head, yaml.safe_dump({k: nl[k] for k in ("schema", "chip")}, sort_keys=False, width=1000)]
    lines.append(yaml.safe_dump({"categories": nl["categories"]}, sort_keys=False, width=1000,
                                default_flow_style=None))
    for key in ("blocks", "instances", "connections", "nets"):
        lines.append(f"{key}:\n")
        for e in nl[key]:
            lines.append("  - " + yaml.dump(e, Dumper=_D, sort_keys=False, width=100000, default_flow_style=True)
                         .strip() + "\n")
    lines.append(yaml.safe_dump({"stated_counts": nl["stated_counts"]}, sort_keys=False, width=1000,
                                default_flow_style=None))
    lines.append("schematic: " + yaml.safe_dump(nl["schematic"], sort_keys=False, width=1000,
                                                default_flow_style=True))
    out.write_text("".join(lines), encoding="utf-8")
    print(f"wrote {out.relative_to(CHIP.parents[2])}: {len(B)} blocks, {len(insts)} instances, {len(X)} connections, "
          f"{len(nl['nets'])} nets")


if __name__ == "__main__":
    main()
