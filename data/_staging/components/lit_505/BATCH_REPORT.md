# lit_505 batch report

Papers: lit:lim2007, lit:koonath2006, lit:kopp2014. verified_on 2026-12-07.
Totals: 8 components, 49 metric rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_505
--dry-run`: 0 errors (3 warnings, all on merged rows of other papers).

Page-1 titles match the source rows for all three. koonath2006 (JLT 24(4) 2006) and kopp2014 (JLT 33(3), 2015 issue;
published online 2014-10-22, which matches the source row year 2014) are IEEE copies with the institutional stamp line
(ignored). lim2007 is Optics Express 15(18) 2007. No correction / erratum. Figures and the kopp2014 Fig. 3 table were
read from the page renders.

## lit:lim2007 (0 components / 0 metrics)

Simulation-only design-rule study (3-D imaginary-distance BPM, RSoft BeamPROP) of single-mode and zero-birefringence
conditions for SOI photonic wires and sub-micron rib waveguides at 1310 / 1550 nm. Nothing was fabricated or measured.
No component row: every printed result is a birefringence, a single-mode boundary or a dimension, and none has a
registry performance parameter (geometry-only items are not rows).

Not entered:
- Zero-birefringence, single-mode rib designs at H = 400 nm, 1550 nm: D = 360 nm, W = 277 nm and D = 380 nm,
  W = 318 nm (p.7 Fig. 5 caption, p.8): birefringence = 0 has no parameter (see registry gaps).
- Birefringence change of 0.02 (H 300 nm) vs 0.002 (H 600 nm) for a +/-10 nm photonic-wire width error (p.9-p.10):
  no parameter.
- Single-mode width ranges (H 300 nm, D 280 nm: W 180-310 nm at 1310 nm, p.3; +325 % vs D 200 nm; -25 % at H 400 nm),
  fitted single-mode condition Eq. (1) (p.8), 300 x 350 nm wire single mode at 1550 nm (p.8): design rules, no
  performance parameter.
- Simulation inputs (n_Si 3.477, n_SiO2 1.444, 0.75 um claddings, 5 nm mesh; p.2): setup values.
- Experimental points of refs. [6]-[8] and the MIT plane-wave results of ref. [10] plotted in Fig. 5(b) (p.8-p.9):
  cited, not entered. +/-5 nm deep-UV accuracy (p.10): cited.
- Note for the coordinator: the paper has two figures captioned "Fig. 5" (p.7 and p.9) and the text cites "Fig. 6" for
  the single-mode map that is the p.9 "Fig. 5"; harmless here since nothing was entered.

Fab / facility: none (simulation only). Orgs: none missing.

## lit:koonath2006 (5 components / 27 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_koonath2006_buried_rib_wg | waveguide_platform.straight (soi_rib) | ~4 dB/cm cutback (C+L band inferred) |
| cmp_lit_koonath2006_microdisk_r23 | resonator.disk (soi) | FSR ~5.4 nm; FWHM 1.16 nm (best) at 1564 nm; Q_L ~1350 (derived, lambda / FWHM); throughput dip 30.2 dB; kappa 45 % and Q_i ~4.5e4 (author_estimate, symmetric coupling assumed); R 23 um; vertical gap ~100 nm |
| cmp_lit_koonath2006_adddrop_1x3 | wdm.mrr (soi) | 3 channels; R 20 / 20.5 / 21 um; FSR ~5 nm; spacing ~1.0 nm (B-C), ~1.5 nm (B-D); mean adjacent crosstalk 12.1 / 8.3 / 6.2 dB (ports D / B / C, 1534-1560 nm) |
| cmp_lit_koonath2006_cascaded_2stage | wdm.mrr (soi) | FSR ~5.7 nm; max drop-port ER ~12 dB; R 20 um; bus 2000 nm (derived) |
| cmp_lit_koonath2006_vernier_r20_r25 | wdm.mrr (soi) | Vernier FSR 23 nm; R 20 / 25 um; bus 2000 nm (derived) |

Fab `org_university_of_california_los_angeles` on all rows; no facility (only a person is thanked; DARPA MTO is the
funder).

Not entered:
- Setup fiber-to-fiber insertion loss ~30 dB (p.3): not tied to a named device; in component notes.
- Fig. 2 SEM layer labels 272 / 374 / 266 / 97 / 414 nm (p.2): the figure does not say which layer each label belongs
  to; Fig. 16 (double implantation) has only a scale bar.
- Shape factor 0.47 (two-stage) vs 0.22 (single-stage on the same chip) and the 4 dB rejection improvement at twice
  the 3-dB bandwidth (p.5, Fig. 13): no parameter (registry gap); the single-stage comparison device has no other
  printed value, so no row.
- Fig. 18(a) identical-radii (20 um) cascaded device, FSR 5.5 nm (p.6): not stated whether it is the Fig. 12 device
  (FSR ~5.7 nm, first process) or another one on the double-implantation wafer; not entered on either row, noted on
  both.
- "Effective FSR increased by more than a factor of 4" (p.6): ratio of two entered values.
- Process parameters (implant dose / energy, anneal 1320 C 7.5 h, SiN mask 0.1 um, oxide stripes 0.06 / 1.00 um x
  2 um): in core_material only.
- Defect density < 1e5 cm-2 and the dose / energy windows of ref. [23] (p.1): cited.

Judgment calls:
- Fab UCLA (all three authors at UCLA EE): SIMOX 3-D sculpting is called the authors' own previously demonstrated
  process (p.1), and two first-person statements tie the devices to the authors ("we have realized waveguides as well
  as microdisk structures on both layers", p.4; "We have explored a modified version ... in the fabrication of these
  vernier filters", p.5). The core fabrication sentences are passive. If the coordinator reads these statements as
  "we developed" rather than "we fabricated", fab should be emptied on all five rows (question 1).
- The paper "begins by reviewing" the process, buried waveguides and waveguide-coupled microdisks of its refs.
  [19]-[22] (p.1). No value sentence or figure in Sec. III / IV-A cites those papers, and the new Q_i extraction is
  applied to the Fig. 6 / 7 disk, so the values are kept (question 2: remove the 4 dB/cm and single-disk rows if the
  coordinator treats the review statement as attribution).
- Class: the single disk characterized for Q is `resonator.disk`; the 1x3 multiplexer, the passband-flattened two-stage
  filter and the Vernier filter are channel filters for WDM (`wdm.mrr`, second-order ring filter precedent).
- Microdisk radius 23 um from the Fig. 3 SEM caption and the Fig. 4 46 um label; the text ties Figs. 3-7 to "a
  microdisk resonator" without repeating the radius.
- Gap ~100 nm entered as `design_target` (stated with "~", not from a named SEM of this device).
- Wavelength of the 4 dB/cm loss: not stated; `cl_band` inferred from the 1534-1610 nm characterization range.
- Q_L 1350 `derived` (printed as corresponding to the 1.16 nm FWHM at 1564 nm); kappa and Q_i `author_estimate`
  (equal input / drop coupling assumed; round-trip time not printed).
- Platform: buried rib `soi_rib`; disks and filters `soi`.

## lit:kopp2014 (3 components / 22 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_kopp2014_profa_61ch | fiber_interface.fan_out (glass) | pitch 40 um; 61 channels; position error mean / std / max 0.7 / 0.2 / 1.0 um (inner 37) and 1.2 / 0.3 / 1.6 um (61) |
| cmp_lit_kopp2014_vgc_high_eff | fiber_chip_coupler.grating (platform empty) | 65 % / 1.9 dB theoretical per coupler (simulated); ~2.5 dB measured per coupler without index matching; ~6 dB fiber-to-fiber back-to-back at 1565 nm (best) before attachment; 1-dB BW 30 nm; peak 1565 -> 1590 nm after attachment; ~7.5 dB back-to-back after attachment (Fig. 6 read); 3 dB per channel (abstract / conclusion); pitch 40 um; 37 channels |
| cmp_lit_kopp2014_splitter_tree_1x32 | splitter.other (platform empty) | mean splitting loss ~16 dB and std 0.7 dB at 1590 nm; 32 outputs |

Fab / facility empty on all rows (see judgment calls). No facility statement (NSF grants only).

Not entered:
- Standard (non-high-efficiency) couplers: "coupling losses ... predicted to be 30%" (p.2) is ambiguous between loss
  and efficiency, no measured value; no row. Dual-polarization back-to-back coupler and the 8-channel dual-polarization
  WDM splitter / combiner: no values, no rows.
- "1 dB per VGC" above the predicted loss and "+0.7 dB per VGC" after attachment (p.3): differences, in notes.
- PROFA polish angle 10 deg (p.2): the fiber tilt to the chip normal is not printed (polish angle is excluded from
  facet_angle_deg); in core_material.
- Required alignment accuracy ~1 um (p.1): a requirement, not a measured tolerance.
- Fig. 3 inner 7- and 19-channel subsets (mean 0.3 / 0.4, std 0.1 / 0.2, max 0.3 / 0.7): in component notes only.
- Fig. 2 "MFD ~10 um" standard fiber (schematic), cladding diameter ~125 um: setup / generic.

Judgment calls:
- PROFA fab empty: "We have manufactured 61-channel PROFAs" (p.1) is first-person from authors at Chiral Photonics
  (seven) and IMEC (three); the vanishing-core technology is Chiral Photonics' (refs. [3], [4]), but no sentence names
  the maker (question 3: `org_chiral_photonics` if the coordinator reads the technology attribution as enough).
- PIC fab empty: passive sentence, no org named; the imec authors alone do not set fab.
- Platform empty on the PIC rows (never states SOI or a stack).
- The ~2.5 dB measured value is scoped `per_coupler` (the paper sets it against the 1.9 dB theoretical value of one
  coupler); method and test fiber not stated.
- The 3 dB per channel is entered as printed (`per_coupler`, measured, cl_band inferred) with a note that it equals
  half of the ~6 dB back-to-back value; its attachment state is not stated.
- Back-to-back pairs are assigned to the high-efficiency coupler: they sit on the splitter-tree die of Fig. 4(b), the
  PROFA was attached to the high-efficiency splitter tree, and the "1 dB per VGC above prediction" is set against the
  high-efficiency theory.
- Splitter tree: printed "across all 37 output channels" for a 1x32 tree whose 37-channel layout also holds the input
  and two back-to-back pairs; n_samples left empty; scope `unspecified` (normalization not stated).
- Position-error maxima entered as `le` bounds with statistic `single`; table unit inferred from the text's um means
  (noted).

## Registry gaps

- `birefringence` (waveguide_platform, modal n_eff,TE - n_eff,TM; dimensionless, sign as printed): lim2007 zero
  birefringence at H 400 nm / D 360 nm / W 277 nm and D 380 nm / W 318 nm at 1550 nm (p.7 Fig. 5), 0.02 / 0.002 change
  for +/-10 nm width (p.9-p.10). An earlier batch report already proposed a material `birefringence` (worhoff2009);
  this would be the modal counterpart, all values simulated.
- `shape_factor` (wdm / resonator filters: ratio of the -1 dB to the -10 dB bandwidth, dimensionless): koonath2006
  0.47 two-stage and 0.22 single-stage (p.5, Fig. 13).

## Missing orgs

None. UCLA (`org_university_of_california_los_angeles`) and Chiral Photonics (`org_chiral_photonics`) are in the
registry; no fab or facility org was left out for lack of an id.

## Coordinator questions

1. koonath2006 fab UCLA from the "own process" plus first-person "realized" / "explored ... in the fabrication"
   statements: keep, or empty as "developed"-type wording? Recommendation: keep.
2. koonath2006 review statement for refs. [19]-[22]: keep the 4 dB/cm and single-disk values (no attribution at the
   value sentences)? Recommendation: keep.
3. kopp2014 PROFA fab: empty (two-org "we") or `org_chiral_photonics`? Recommendation: empty.
