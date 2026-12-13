# Final re-audit: gehl2017-si-awg-1ghz (before public release)

Date 2026-12-13 (run 01:38-01:55). Fresh context, read-only. Chip `pic_layouts/chips/gehl2017-si-awg-1ghz/`, paper Gehl
et al., Opt. Express 25, 6320 (2017), `references/gehl2017/`, Fig. 1 = `img_p03_1.png` (1512 x 1156 px). GDS audited:
`outputs/layout.gds` (sha256 6281856d..., built 01:36:27). All figures, scripts, logs and GDS copies are in
`<chip>/.scratch/audit_final/`. Each figure cited was looked at. Outputs and web images were hashed before the audit and
re-verified at the end (`shasum -c`: 7/7 OK). Nothing outside `audit_final/` and this report was written.

## Verdict

**Publish after listed fixes.** One high finding (R1): at inset (b)'s own scale the phase-shifter cell does not match
the inset. The leads are cut 3.2 um long where the inset shows them at least 24 um long, and both row runs leave the
cell inside the inset window, where the inset shows no metal. Two medium findings (R2: the bridge rule plus a wide
floating-metal allow box lets a detached or deleted wedge sector pass every check; R3: two block descriptions in the
manifest give the wrong pad row) and four low ones. Everything else holds: all checks, LVS, lyp, self-test, a
byte-identical rebuild, a one-piece core, and every earlier finding F1-F12 and S1-S5 resolved or ruled.

## Findings

| # | Severity | Finding |
|---|---|---|
| R1 | high | Inset (b) vs the phase-shifter cell: leads truncated at 12 um (the inset shows them to its 33 um edge); signal and ground runs drawn leaving the cell inside the inset window, where the inset shows no metal |
| R2 | medium | Bridge rule + floating-metal allow box: a riser cut near the wedge, or a wedge sector deleted down to its riser stub, passes every check |
| R3 | medium | Manifest block descriptions "leads north to the top pads" / "leads south to the bottom pads" are false for 18 of 35 arms |
| R4 | low | Top-left wedge base drawn 2.3-2.5 px (50-55 um) north of its measured lower edge; the note says "within 2 px" |
| R5 | low | Arm schematic views merge each heater's signal and ground into one "Pads x2" wire (same class as chen2012a final-audit R3, fixed there before staging) |
| R6 | low | params.md stale text: route floor, a bend-radius locator, open point 3 |
| R7 | low | Port jargon in a user-facing description: "e1 stands for every point of it" |

### R1 (high): inset (b) contradicts the drawn lead and run metal

Evidence: `inset_b_ps_a16.png` (inset (b) at 0.1796 um/px | ps_a16 rendered from the GDS at the same scale, anchored on
the left contact column | overlay; ps_a16 is row 19, the callout row, bottom group, inset orientation) and
`inset_b_ps_a01.png`:
- Leads: the inset shows both leads 12.6 um wide from y -8.8 um down past its lower edge (-33 um from the core). The cell
  draws them from -8.8 to `port_y_um` -12.0 (`cells/rib.py` line 81: `box(llx - lw/2, py, llx + lw/2, lt)`). That is
  3.2 um of a lead the inset shows for at least 24 um. It is not drawn and has no withheld entry.
- Signal run: drawn turning west from the left lead at 16.5 um below the core (`cells.yaml trace.signal_offset_um`
  [assumed]). That is inside the inset window, and the inset shows no metal west of the left lead.
- Ground run: drawn as a westward extension of the U-shaped return trace at +13.9 um (`plan.ground_runs`). The inset
  shows the U ending at its upper-left contact, with no metal west of it.
- The rest of the cell matches: slab band, core, contact and bridge columns, U trace, lead x positions.
- params.md open point 3 records this as "not reconciled", and chip.yaml calls the phase shifter "with its contacts,
  return trace and leads (inset b)" measured and drawn. The skill makes the inset the cell-level source: "every feature
  the inset resolves is drawn or withheld with a specific reason".

Fix:
- Draw both leads at 12.6 um down to 33 um from the core `[measured: inset (b)]`. Mirror them for the top group.
- Start each row run outside the inset window. On the bottom group that is at least about 6 um west of the left lead's
  west edge (the inset window edge), on the row where the die shows the row metal. Mirror for the top group.
- Make the joint from each lead end to its run a withheld line part with the same `net:`. The bridge rule already
  carries the net. Reason: "inset (b) shows the leads running south past its edge and no metal beside the cell; the
  die shows the row metal on the row; the joint is outside both".
- Ground: drop the U-top extension. Take the ground run from the right lead (the ground lead per the cell docstring)
  through the same kind of withheld joint.
- Then regenerate the netlist, rebuild, rerun the inset (b) compare at its scale, and update params.md open point 3
  and the chip.yaml attribution.

### R2 (medium): the bridge rule can hide a detached or missing wedge sector on this chip

The bridge rule makes the drawn end islands of a connection through a withheld part one node. Here those ends are
`ps_aNN.e1` (the lead island, which includes the run) and `pad_xNN.e1` (pad, riser, sector). The rule does not
require the drawn `via` part (the sector) to stay on the pad's island. The chip's `floating_metal_allow` box
[490, 190, 625, 530] px is meant for the 35 phase-shifter series bridges, but it also covers the wedge sectors next to
the column corners. Breaks on GDS copies (`bridge_breaks.py`, `bridge_breaks2.py`; logs `brk_*_checks.log`):

| Break | Result |
|---|---|
| R: sec_a32 riser cut 2-6 um below its label (pad t15) | caught: metal FLOATING (the detached sector reaches raw y 186, outside the allow box) |
| R2: sec_a32 riser cut near the wedge (raw y 190.8); the detached sector, raw [596.5, 190.9, 615.3, 202.8], lies inside the allow box | **not caught**: CHECKS PASS, allow box "used 36x" (35 expected) |
| R3: sec_a32 clipped to its riser stub (whole wedge sector deleted) | **not caught**: CHECKS PASS |
| G: ground run grun_a20 deleted | caught: metal OPEN terminal ps_a20.e2, nets 1 |
| C2: run_a20 severed between the lead and its first label | caught: metal split + OPEN (run edge port) + FLOATING; nets 1 |
| V: both VIA1 of the left contact column of ps_a20 removed (own cell copy) | caught: metal HEATER contact x2, split; conn, nets, ports also fail |
| C (first attempt, a 1 um notch beside the label) | did not sever the run (label on the short vertical first segment): not a valid test, kept for the record |

Riser label swaps, a cut run and one missing VIA1 are caught by the chip negtests k, i and q (19/19 caught in this
run). The runs are safe because each run ends in an electrical port at the column edge (a detached piece is an OPEN
terminal). The sectors have no such port.

Fix (chip):
- Give each wedge sector (`sec_aNN`, `gsec_lo`, `gsec_hi`) an electrical port at its neck, where the withheld line
  arrives, as the runs have at the column edge. A sector cut from its riser is then an OPEN terminal.
- Replace the allow box with 35 boxes around the bridge columns, or with a cell-scoped allowance, so wedge metal is
  never inside it.
- Add R2 and R3 as negtests.

Fix (harness, coordinator, optional): for a connection bridged through a withheld part, require its drawn `via`
part's metal to lie on the island of its drawn end. Self-test case first.

### R3 (medium): block descriptions give the wrong pad row

`netlist_gen.py` writes for `arms_hi` "...; leads north to the top pads" and for `arms_lo` "...; leads south to the
bottom pads". Both are in the manifest (1x each). The pad map sends rows 8-17 (arms 18-27) to the bottom-right wedge
(e.g. sigline_a18 -> pad_b09) and rows 18-27 (arms 8-17) to the top-left wedge (e.g. sigline_a17 -> pad_t11). The
grounds go to pad t20 (18-35) and pad b01 (1-17). "North/south" is true only of the phase-shifter lead orientation.

Fix: for example, `arms_hi`: "phase-shifter leads north (mirrored inset (b)); signals to the top-right and
bottom-right wedges, common ground to top pad 20"; `arms_lo`: "leads south (inset (b) orientation); signals to the
top-left and bottom-left wedges, common ground to bottom pad 1".

### R4 (low): top-left wedge base north of the measured edge

`wedge_edges.py` (green-channel half-intensity vs drawn M2, raw px):
- Lower edge of the top-left wedge at x 460-510: picture 203.9-204.5, drawn 201.4-201.75, so 2.3-2.5 px apart.
  placement.yaml itself records 206.2 aligned px against row 0 at 204.9, while the base is drawn 21 um north of row 0.
- Top-right: 0.6-1.0 px. Bottom wedges: 0.9-1.6 px.
- Outer (pad-side) edges agree within 0.1-1.0 px.

Fix: put the top-left base on its measured edge. Row 0's signal run runs east from x 597 px, so it does not reach the
top-left wedge, and M2 over the core has an `over_core` reason. Alternatively, state 2.5 px in the note.

### R5 (low): heater ends merged in the arm views

`sch/sch.arm20.png`: PS20 has one wire, "x2" to the "Pads" boundary. Signal and ground both end inside block `dc`.
They are connected, but the two ends are not distinguishable. chen2012a fixed the same pattern before staging (its
final audit, R3).

Fix: move `gnd_lo` / `gnd_hi` (and `grun_*`, `gsec_*`) into their own top-level block, e.g. "Common ground traces".
Each arm view then shows one wire to Pads and one to Ground.

### R6 (low): params.md text

- Unit cells, Waveguide row: "(6 um floor)" is stale; the floor is 20 um and the switchbacks keep a 6 um exception.
- Same row: "[paper: p.4, p.5]" should be p.4, as on the bend-radius row.
- Open point 3 and the phase-shifter row (leads "top at y -8.8", no length): update with R1.

### R7 (low): "e1" in a user-facing description

The gnd_lo / gnd_hi `desc` reads "one metal network: e1 stands for every point of it (its pad and every ground run)".
Reword it in plain words, e.g. "one metal network joining its pad and every ground run; drawn only at its ends".

## Earlier findings

| Finding | Status | Evidence (this audit) |
|---|---|---|
| F1 column interior / dark triangles | resolved | `m2_inventory.py`: column interior M2 only row runs (4 um tall), ground runs (4 um) and phase-shifter cells (max 27 um tall). `m2_triangles.py`: 1.2 px2 inside the top triangle (sec_a17 neck at the inner corner, raw 511-517 px), 0.15 px2 in the bottom one, both within the edge-fit rms. No M2 left or right of the column between rows 1-33 |
| F2 rims as ground traces | resolved | gnd_lo / gnd_hi withheld, no ground bus or second metal level; layers drawn: WG, SLAB90, HEATER, VIA1, M2, PADOPEN, DIE, NET_LABEL |
| F3 wedges, risers, "comb" | resolved | `top_wedges_4x.png`, `bot_wedges_4x.png`, `top_left_risers_10x.png`; `riser_profile.py`: picture stripes at 423.4 / 430.4 / 438.1 / 444.6 / 451.1 ... px vs drawn riser edges 423.0 / 429.6 / 436.1 / 442.7 / 450.0 ... (within 0-2 px, same on the other three wedges); comb entry gone; risers drawn solid although the picture shows only edge pairs (params open point 4, accepted) |
| F4 tilt | resolved | rotation_deg 0.47 |
| F5 shortest switchback | resolved | `inset_d_sb_r_a01.png`: pass pitch, loop extent and taper tip coincide |
| F6 input lanes / star | resolved | `left_lanes_star_4x.png`: lanes on the band at x 282-289 px, run rows on the picture's faint lines |
| F7 lead offsets | resolved on the die; see R1 for the cell level |
| F8 scale documentation | resolved | scale.yaml: 193.96 um, floor 21.02, pass grid, inset (d), footprint and FSR lines |
| F9 arm numbering | resolved | tagged p.11 / p.10 Fig. 6(b) |
| F10 star fans | resolved | `inset_c_sc_out.png`: array flare, slab, I/O aperture and I/O vase shape coincide |
| F11 schematic edge couplers | resolved | `sch/sch.png`: Input couplers left of the input star, Output couplers right of the output star |
| F12 manifest text | resolved | no "17.4000 cm", no bracket tags, no "wire bonds land" claim, no "comb" |
| S1 core seams | resolved | WG merged: 1 piece, 34 enclosed areas; still 1 piece after shrinking 1, 2 and 5 dbu |
| S2 bend floor | resolved | floor 20 um, switchback exception 6 um (70 cells); smallest radius 5.935 um (sb_r_a35, inside 3 %) |
| S3 block-name swap | ruled (no change); the LVS export catches it |
| S4 negtests | resolved | q, r, s present; 19/19 caught |
| S5 kfactory name conflict | resolved | no "Name conflict" line in the negtest log |

## Results

| Item | Result |
|---|---|
| checks (`checks_20261213-013835.log`, 4.9 s) | CHECKS PASS, all 8 classes 0. Metal info: "37 nets on 2+ islands bridged by 37 withheld netlist parts ... not a split"; 145 islands, 35 allowlisted bridges, 37/37 nets; conn 162 connections, nets 107 |
| selftest | SELFTEST PASS (108 cases) |
| lvs_export --check | strict, 0 findings, 0 errors; exact 394, none 60 (all withheld); stated counts 35 / 70 / 2 / 22 ok; nets 37 = 37 |
| lyp --check | 8 entries, 3 groups, 8 sources resolved, NET_LABEL hidden |
| Rebuild (`build.main --out audit_final/rebuild.gds`) | sha256 identical to `outputs/layout.gds` (6281856d...), 362 cells; copy removed after the check |
| Chip negtests (`--out audit_final/negtests_chip`) | 19/19 caught |
| Netlist chain walk (`chain_walk.py`) | 35/35 arms sc_in.oaNN -> sb_l -> ps -> sb_r -> sc_out.oaNN, 22 edge-coupler connections; every heater: e1 -> sigline -> one pad, e2 -> gnd trace -> one pad; 37 nets used = declared |
| Schematic (`sch/`, 47 views) | 0 errors; all views at or above 9 / 7 px in the pane; root, arm20, dc and dc_bottom_right looked at; every arm continuous; every heater end reaches a pad or ground block (R5) |
| Die compare (`die_compare.png`) | floorplan, stairs, column, wedges and pads on the picture |
| Column at 6x (`column_mid_6x.png`) | phase-shifter staircase and run directions (east rows 0-17, west rows 18-34) on the picture's bright steps |
| Inset (e) (`inset_e_sb_r_a01.png`) | radius, pitch and taper coincide |
| Text sweep (`text_sweep.py`, 15192 strings) | no decision ids, DevLog references, finding ids, absolute paths, agent / wave names, emoji or non-ISO dates in the manifest, netlist names / short / desc / withheld or chip.yaml; only `pic_layouts/harness/lvs_export.py` in `provenance.generator` (harness convention) and `paper_id: lit:gehl2017` (schema field); "px" appears in measurement notes. params.md headings plain |
| chip.yaml / SCHEMA | `build_pic_layouts.py --check`: 9 chips valid; counts 362 / 454 / 516 equal the rebuild and the manifest; date 2026-12-13 |
| Published names | `_20261213` in lvs.yaml (manifest, GDS), manifest `design.gdsFile`, lyp.yaml (`output`, `hf_name`), chip.yaml files and the served JSON |
| Web preview | `layout.png` 01:36:34, after the GDS; no column-edge metal; micrograph unchanged |
| Withheld reasons | edge couplers (not visible; fibre position given), dashed pad-row outlines (positions given), 35 signal lines (column, triangles, rims, inset (d)), two ground traces (p.9 states existence only): each names the feature and why |

## Files

Scripts: `wedge_edges.py`, `riser_profile.py`, `m2_inventory.py`, `m2_triangles.py`, `insets.py`, `chain_walk.py`,
`text_sweep.py`, `bridge_breaks.py`, `bridge_breaks2.py`. Figures: `die_compare.png`, `top_wedges_4x.png`,
`bot_wedges_4x.png`, `top_left_risers_10x.png`, `column_mid_6x.png`, `left_lanes_star_4x.png`,
`right_lanes_star_4x.png`, `inset_b_ps_a16.png`, `inset_b_ps_a01.png`, `inset_c_sc_out.png`, `inset_d_sb_r_a01.png`,
`inset_e_sb_r_a01.png`, `sch/`. Kept GDS copies (the two uncaught breaks): `brk_R2.gds`, `brk_R3.gds`. Removed by name:
`rebuild.gds` and the caught-break copies `brk_{R,G,C,C2,V}.gds`.
