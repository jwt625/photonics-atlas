# Batch lit_361 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7, DevLog-007 rulings through D869).
Papers: lit:rumley2014, lit:krishnamoorthy2011, lit:taubenblatt2011, lit:gan2007. Page-1 titles match the source rows.
Validation: `merge_component_staging.py data/_staging/components/lit_361 --dry-run` -> +6 components, +50 metrics,
0 errors (the two warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| rumley2014 | 0 | 0 |
| krishnamoorthy2011 | 4 | 31 |
| taubenblatt2011 | 0 | 0 |
| gan2007 | 2 | 19 |
| total | 6 | 50 |

## rumley2014 (Silicon Photonics for Exascale Systems, JLT invited tutorial)

0 rows. Review / system-modeling paper with no device of its own:
- Sec. III component survey: every number cited (1 dB coupling [21], 60 Gb/s [35], 320 Gb/s 8-channel [42], SOA gain /
  NF / output power [77], laser efficiency "on the order of 1 %" generic).
- Sec. IV power-penalty modeling (Figs. 5-6, 20 dBm waveguide threshold [59], -20 dBm sensitivity "typically", 15 dB
  assumed link penalty): models and assumptions, not device characterization.
- Sec. V network sizing (Figs. 7-9) and reconfiguration time (~100 us measured in [81]): system-level or cited.
- Sec. VI FPGA hardware-software platform: no device values.
Precedent: D794 (shekhar2024), D818 (winzer2018).

## krishnamoorthy2011 (Exploiting CMOS Manufacturing to Reduce Tuning Requirements for Resonant Optical Devices)

4 components / 31 metric rows, all `wdm.mrr`:
- `cmp_lit_krishnamoorthy2011_mux4_r30_gen1` (8): first-generation 1x4 mux/demux of four identical R 30 um rib rings;
  resonance spread within an array < 1.6 nm (8 arrays, measured), array center-wavelength spread about 6.0 nm
  (Fig. 3(a), extracted), rib geometry 300 / 360 / 150 nm, ring pitch 500 um (0.5 mm, derived), 4 channels.
- `cmp_lit_krishnamoorthy2011_mux4_r7p5` (10) and `..._mux4_r10` (10): second-generation 1x4 cascaded arrays, two
  sibling designs. FSR (7.5 um: about 12.5 nm, text; 10 um: 9.24-9.48 nm per-wafer means read off Fig. 6), FSR sigma
  intrawafer (Fig. 6 labels) and wafer-to-wafer (Fig. 8(a)), mean channel spacing about 1.36 nm (both designs, "in
  every case"), channel-spacing sigma intrawafer (Fig. 7) and wafer-to-wafer (Fig. 8(b)), center-resonance spread
  (Fig. 9, extracted), radius, 45 um pitch, 4 channels.
- `cmp_lit_krishnamoorthy2011_mux8_comb` (3): 1x8 synthetic-resonant-comb mux/demux; FSR 12.8 nm (author_estimate,
  design or measured not distinguished), 200 GHz channel spacing after tuning at 1560 nm, 8 channels.

Values not entered and why:
- Average tuning of 1.2 nm (150 GHz) per channel to align the 1x8 comb to the 200 GHz grid (p.11 Sec. 5, Fig. 13
  caption): no registry parameter for an applied alignment shift (`tuning_range_nm` is a capability). Kept in the
  component notes; registry gap below.
- Monte Carlo average tuning 1.72 nm per channel at 99 % coverage (p.11, Fig. 12; 100 000 runs): system-level
  simulation on assumed variations; not a device property.
- Tuning powers 0.3 / 0.52 mW and 15 / 26 / 41 fJ/bit (p.12 Sec. 6): computed from the cited tuning efficiencies
  3.9 / 2.4 mW per FSR of refs. [38] / [39] (rule 3).
- Introduction values from [7], [35]-[37] (6-sigma 0.9 / 10.8 / 2.4 nm, 1 THz): cited work (rule 3). Fig. 1 is
  "after [7]" (the authors' earlier work, D259 / D408).
- Doped-resistor heater (N type, 1e18 cm^-3, Fig. 4) "as reported in [27]": no performance value in this paper.
- Design channel spacing 1.6 nm (200 GHz) of the 1x4 designs: design statement, kept in conditions / notes.
- Fig. 5 / Fig. 13 spectra (drop loss, isolation, bandwidth): no printed values ("helped to derive reliable channel BW
  and isolation" without numbers); not read off the plots.
- Fig. 10 wafer maps: qualitative (no systematic pattern).
- 6-sigma values: the text's 6 sigma numbers equal 6 x the per-dataset sigma labels of Figs. 6-8; stored as the printed
  sigma labels (`statistic std`, measured) with the 6 sigma text in notes, not as separate rows.

Orgs: gen-1 fab `org_freescale_semiconductor` ("fabricated in an 8-inch 130-nm Freescale-Luxtera CMOS process [25]",
p.4 Sec. 2). Second-generation and 1x8 fab empty: "commercial 130 nm CMOS SOI foundry" (8-inch) names no foundry
(process_name kept as printed, D536) and the 1x8 is only "experimental CMOS". No facility statement; the
acknowledgment thanks one person for mask layouts. No missing orgs.

## taubenblatt2011 (Optical Interconnects for High-Performance Computing, JLT invited tutorial)

0 rows. Tutorial: VCSEL eye [10] / [14], 300 Gb/s 8.2 pJ/bit module [16], multicore-fiber transceiver [23], polymer
waveguide modules and lens tolerances (Fig. 17, refs. [24]-[28]), Table III modulator comparison [38], Table II
reliability computation [10] are all cited; Table I link power breakdown and connector losses ("typically no more
than 0.5 dB", "typically 0.25 dB additional") are generic. Single-author paper with no device characterization of
its own.

## gan2007 (Maximizing the Thermo-Optic Tuning Range of Silicon Photonic Structures, PS 2007)

2 components / 19 metric rows:
- `cmp_lit_gan2007_ring_r7_ti_heater` (15, `resonator.ring`): Q_i about 250k / 130k without / with Ti heater and the
  corresponding 2-2.5 / 4.5 dB/cm (author_estimate, D403 / D76), FSR 16 nm, tuning range 20 nm at up to 44 mW,
  average tuning efficiency 287 pm/mW (first 10 nm) and 475 pm/mW (full 20 nm) converted from the printed 28 / 17
  uW/GHz (derived), geometry R 7 um, 600 x 106 nm, 3 um BOX, heater width 8 um, heater thickness 100 nm.
- `cmp_lit_gan2007_mzi_ti_heater` (4, `phase_shifter.thermo_optic`): rise 7 us / fall 14 us (MZI with the same
  heater cross-section), heater 0.9 um above the waveguide, 100 nm Ti.

Values not entered: simulated +80 % tuning-efficiency gain with SiO2 upper cladding (Fig. 1; no parameter for a
relative gain); heater temperature about 500 C (no parameter); heater wire width 0.8-1 um, wire gap 0.8 um, wire
length about 250 um and heater diameter 20 um (no matching geometry parameter; in notes); intermediate Fig. 3
operating points (15-40 mW) not entered as separate rows. The 16 nm InP figure in the introduction is cited ([1]).

Orgs: fab empty (passive "fabrication with contact photolithography", all authors at MIT RLE, D80b); no facility.
No missing orgs.

Note for the auditor: the merged dahlem2010 ring row (same MIT group, 2010) carries the same Q / loss numbers
(250k / 130k, 2-2.5 / 4.5 dB/cm); gan2007 is the earlier paper and states them without citation, so they are
entered here as its own values.

## Judgment calls for the auditor

1. gan2007 ring class `resonator.ring` (standalone tunable single-ring add-drop filter, not a channel filter in a WDM
   path, D400) rather than `wdm.mrr`.
2. gan2007 tuning efficiency converted from uW/GHz to pm/mW with lambda^2/c at the midpoint of the shift read from
   Fig. 3 (8.03 / 8.08 pm/GHz), basis `derived`, qualifier approx. Alternative: not enter (no uW/GHz parameter) or
   `author_estimate` (dahlem2010 precedent kept author_estimate there only because its source value already was).
3. gan2007 tuning_power_mw 44 from the Fig. 3 label tied by an arrow to the 20 nm-shifted resonance, basis `measured`
   (printed label, D702 style).
4. gan2007 platform `soi` (Si core on 3 um SiO2 undercladding over the Si substrate stated; no strip cross-section
   figure, so not `soi_strip`); the rise / fall times put on a separate MZI heater row (different physical device with
   the same heater cross-section).
5. krishnamoorthy2011 gen-1 fab `org_freescale_semiconductor` only; Luxtera is named in "Freescale-Luxtera CMOS
   process" and is an author affiliation (`org_luxtera` exists) but there is no Luxtera fabrication statement
   (mekis2010 precedent). Rule whether the hyphenated process name makes Luxtera a co-fab.
6. krishnamoorthy2011 gen-1 platform `soi_rib`: rib dimensions are stated for these rings; SOI rests on the paper's
   general discussion and the Fig. 4 heater cross-section (BOX), not on a sentence about this chip.
7. krishnamoorthy2011 7.5 um FSR about 12.5 nm entered as `measured` from the p.9 sentence ("In our example above ...
   the FSR was approximately 12.5 nm"); the sample identity (7.5 vs 10 um) is resolved only by Fig. 6 (D159 check).
8. krishnamoorthy2011 mean channel spacing 1.36 nm entered on both second-generation rows: the text says "in every
   case" (both radii, all wafers), so not a single family value on one representative row (D254).
9. krishnamoorthy2011 1x8 channel_spacing_ghz 200 after tuning entered as `measured` (achieved grid alignment, Fig. 13);
   platform, fab and process empty (D422).

## Registry gaps

- `alignment_tuning_nm` (proposed; wdm, resonator, laser): average or maximum static wavelength shift applied (or
  required) per channel to align as-fabricated resonances to a target grid; statistic, grid and tuning direction in
  condition. Skipped value: krishnamoorthy2011 1x8 comb, 1.2 nm (150 GHz) average per channel, measured, p.11 Sec. 5,
  Fig. 13 caption (also the simulated 1.72 nm at 99 % coverage, Fig. 12, if simulated rows are wanted).
- `tuning_efficiency_uw_per_ghz` (optional alternative to the conversion in judgment call 2; resonator, wdm,
  phase_shifter): heater power per GHz of resonance shift as printed. Skipped value: none (gan2007 28 / 17 uW/GHz
  were converted to pm/mW).
