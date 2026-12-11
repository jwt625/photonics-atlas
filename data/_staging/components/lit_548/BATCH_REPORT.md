# lit_548 distill report (2026-12-10)

Papers: brusberg2015, seki1996, zhao2016c, kaur2015 (selected because other papers cite them in benchmark tables; only
what each paper itself reports is entered). All four cached texts match their `lit:` source rows (page-1 title and
authors; the seki1996 text layer clips the first letters of the title lines but is otherwise clean). None is a
correction / erratum; none is flagged `garbled_text_layer`. All are `restricted_local_only`: facts and locators only.
Table and figure values were checked on the page renders (kaur2015 Table 1 and Fig. 4 inset, brusberg2015 Tables 1-2,
seki1996 Figs. 2-4 and 8-9, zhao2016c Figs. 4-6). Generator: session scratchpad `lit_548/gen.py`.

Dry-run: `batch lit_548: +13 components, +71 metrics, +0 attributes; errors 0` (the WARN lines printed are pre-existing
rows of other batches).

| paper | components | metrics |
|---|---|---|
| brusberg2015 | 5 | 28 |
| seki1996 | 3 | 15 |
| zhao2016c | 1 | 12 |
| kaur2015 | 4 | 16 |
| total | 13 | 71 |

## brusberg2015 (5 components / 28 metrics)

Display-glass (Corning Gorilla Glass 1) Ag ion-exchange multimode graded-index waveguides for an electro-optical
circuit board (EOCB) with eight optical layers (Fraunhofer IZM, ILFA, TU Berlin).

Rows:
- `iox_set1_straight`, `iox_set7_straight` (waveguide_platform.straight, glass): Table 2 cut-back propagation loss at
  850 / 980 / 1310 nm (50-50 MMF) and 1310 nm (50-200 MMF), measured, printed +/- in notes; approximate waveguide width
  (~120 / ~200 um, derived to nm); set 7 crosstalk 12.7 dB (125 um pitch) and 45.2 dB (250 um pitch).
- `set1_mmf_butt`, `set7_mmf_butt` (fiber_chip_coupler.edge, glass; the IOX butt-coupling precedent of the packaging
  rows): Table 2 cut-back "coupling loss" per wavelength / detection fiber, scope `unspecified`.
- `eocb_8layer_wg` (waveguide_platform.straight): mean fiber-to-fiber insertion loss 3.3 dB over 96 channels at
  250 um and at 125 um pitch (1310 nm), crosstalk 34.8 / 32.0 dB, and four placement_error_um ranges (front / back
  layer offset within a panel, lateral panel-to-panel misalignment, facet-plane z offset, cut-edge offset).

Fab: "Fraunhofer IZM/TU Berlin successfully fabricated different sets of multi-mode glass waveguide panels" (p.9
Sec. 5): `org_fraunhofer_izm;org_tu_berlin` on all five rows. No facility statement.

Not entered:
- Table 1 (p.6) delta-n (0.013-0.029), NA (0.2-0.3) and depth of the index maximum (13-30 um) for sets 1-7: no registry
  parameter (registry gap below); sets 2-6 have no performance values of their own other than Figs. 5-6.
- Fig. 5 (p.7) insertion loss of the 12-waveguide groups per set and Fig. 6 (p.9) 90-degree arc-bend insertion loss vs
  radius per set: seven overlapping curves per panel, single values cannot be tied to a set reliably; text gives only
  "best insertion loss values are below 4 dB" (set not named) and "almost same loss ... down to bend radius of 10 mm".
- Expected 3.1 dB and the 0.2 dB lamination increase (p.12): rests on an expected value.
- Intermediate-layer thickness about 184 um (p.10-11): geometry of the board, in notes.
- Polymer waveguide absorption 0.20 / 0.82 dB/cm (p.2): cited (ref. 4). 32 Gb/s operation and 3.072 Tb/s (p.13): cited
  (ref. 7) and an extrapolation.

Missing fab org: "ILFA Feinstleitertechnik GmbH" (p.1 affiliation) / "ILFA GmbH" (p.9 Sec. 5, p.10 Sec. 5): EOCB
lamination and stack-up ("the panels were delivered to ILFA GmbH for EOCB fabrication", "The thin glasses ... were
successfully processed by ILFA GmbH"); fab role on `cmp_lit_brusberg2015_eocb_8layer_wg` once registered.

## seki1996 (3 components / 15 metrics)

1.3 um InAsP / InGaAsP strained-layer MQW Fabry-Perot buried-heterostructure lasers, 300 um, cleaved / HR (96 %), with
4, 6 and 10 wells (NTT Opto-electronics Laboratories). One laser.other row per well number (different designs).

Rows / values:
- 4-well: threshold 5.5 mA at 303 K and slope efficiency > 0.75 W/A (text, measured); T0 = 55 K (Fig. 2 label,
  measured); internal quantum efficiency > 0.9 over the studied range (derived: eq. (14) from measured threshold
  voltage and emission energy).
- All three: differential quantum efficiency at 303 K (Fig. 3, log axis; 82 / 79 / 64 %) and internal loss at 303 K
  (Fig. 9; 3.4 / 4.5 / 9.1 cm-1; the authors obtained it from eq. (12)), extracted_from_figure; cavity length
  300 um design_target.
- 6- and 10-well: threshold current at 303 K from Fig. 4 (6.5 / 6.9 mA, extracted_from_figure, +/-0.5 mA).

Fab: "We fabricated SL-MQW Fabry-Perot buried-heterostructure (BH) lasers" (p.3 Sec. III), all authors at NTT
Opto-electronics Laboratories (alias of `org_ntt`): `org_ntt`.

Not entered:
- T0 of the 6- and 10-well lasers: Fig. 4 labels 58 K and 60 K are not tied to a curve; the text says 55-60 K for all
  well numbers (family statement): bound in component notes.
- Critical temperatures Tc (Fig. 3 / 4 arrows; no parameter, figure arrows only), d(eta_d)/dT labels -0.017 / -0.02 /
  -0.028 dB/K (no parameter), threshold voltage vs temperature (Fig. 7), calculated band profiles, carrier densities,
  current densities (Figs. 5, 6, 10-12; theory, not device performance).
- alpha_1 = 1.25 cm-1 at room temperature: cited (ref. 31). gamma = 0.025 cm-1/K: fitting assumption.
- Fig. 1 L-I curves at 303-373 K: no stated values beyond the threshold / efficiency sentence.

## zhao2016c (1 component / 12 metrics)

Design-and-simulation paper (no fabricated device): two-section lambda/4-shifted DFB laser, 150 um active plus 150 um
uninjected reflection section with the same AlGaInAs MQW core, AR / AR. One `laser.dfb` row, `row_kind design`.

Values: threshold about 5 mA, slope about 0.4 W/A (printed mW/mA), 3-dB modulation bandwidth > 30 GHz at 80 mA,
reflection-section reflectivity about 75 % (full simulation) and 85 % (simple transparency model), emission peak about
1309.6 nm (Fig. 4(b)), 40 Gb/s simulated eye (all `simulated`); kappa 150 cm-1 and waveguide loss 20 cm-1 as simulation
inputs (`author_estimate`); active / reflection section lengths and 2 um width (`design_target`).

Not entered: other phase-shift positions (rp 0.35 / 0.45 / 0.5) and other reflection-section lengths (Fig. 5;
0.25 / 0.6 at 37 / 75 um, p.4): sibling designs without rows; remaining Table 1 inputs (confinement factor, indices,
recombination and gain coefficients) in component notes; SMSR (no number printed, Fig. 4(b) peak clipped); group index
3.6 (not a laser parameter). Platform empty: the substrate is not stated. No fab (design).

## kaur2015 (4 components / 16 metrics)

Flip-chip bonding of 1.55 um VCSELs onto SOI grating couplers through laser-ablated SU8 prisms (imec / Ghent
University, TU Munich).

Rows:
- `soi_gc_pair` (fiber_chip_coupler.grating, soi): Table 1 reference GC-WG-GC transmission of S1 / S2 (18.5 / 17 dB,
  fiber_to_fiber) and the GC design (630 nm period, 50 % duty ratio, 70 nm etch, 220 nm Si, 10 deg). Fab `org_epixfab`
  ("fabricated using deep UV lithography on 200 mm SOI wafers in a CMOS environment via ePIXfab", p.3); foundry not
  named.
- `su8_prism` (micro_optics.other, polymer): prism excess loss 0.3-0.7 dB over 8 samples (Fig. 4 inset) and 0.5 dB
  for both Table 1 samples (derived).
- `vcsel_prism_gc_bond` (chip_chip_coupler.other): total excess loss (prism + bonding) 1.5 / 0.7 dB (S1 / S2) and
  VCSEL-to-output-fiber transmission 20 / 17.7 dB.
- `vcsel` (laser.vcsel, inp): typical -4 dBm at 5 mA before bonding, 1548.5 nm peak after bonding, 20 Gb/s NRZ open
  eye through the assembly.

Fab: prism, bond and VCSEL rows empty (authors at imec / Ghent University units and TU Munich; first-person process
description with no single org; VCSEL maker not stated, design cited ref. 15). A Photonics Research Group staff member is
thanked for the evaporation step: staff thanks, no facility.

Not entered: optical extinction ratio of the eyes 6.5 dB (p.7; no laser parameter); prism angle 24 deg and depth about
22 um (no parameter); Fig. 2 ablation depth vs laser energy / speed (process calibration); indium bump size (bond
geometry, notes); Fig. 4 full transmission spectra (sample not identified); background GC loss < 2.5 dB and waveguide
< 1 dB/cm (p.2, cited refs. 1-2).

## Judgment calls

(a) kaur2015: the Table 1 VCSEL column (and the excess loss computed from it) rests on the typical pre-bonding VCSEL
emission of -4 dBm (S2: -21.7 dBm output gives the printed -17.7 dB), so those four rows are `author_estimate`, not
`measured` / `derived`.
(b) kaur2015: the Table 1 reference column is headed "fiber-to-waveguide coupling efficiency", but the text describes a
GC-WG-GC insertion-loss reference and Fig. 4 peaks near -16.5 dBm at 0 dBm input: entered as `fiber_to_fiber`.
(c) brusberg2015: cut-back intercepts printed as "coupling loss" entered on fiber_chip_coupler.edge rows with scope
`unspecified` (per end face vs both interfaces not stated); the 50-200 MMF values (0.51 / 0.25 dB) suggest the sum of
both interfaces but the paper does not say so.
(d) brusberg2015: the EOCB-embedded set-1 waveguides are a separate row from the set-1 test-panel waveguides (laminated
eight-layer assembly, different samples); layer and panel misalignments entered as placement_error_um ranges.
(e) seki1996: the 4-well T0 = 55 K is a printed figure label, entered `measured`; the Fig. 4 4-well point at 303 K
reads about 4.8 mA against the 5.5 mA in the text (noted on the 6- / 10-well threshold rows, reading uncertainty
+/-0.5 mA). The experimental Tc behaviour was first reported in the authors' APL letter (ref. 16); this paper does not
assign its figures or values to it, so they are kept.
(f) zhao2016c: simulation inputs kappa (from kappa L = 2.25) and waveguide loss entered as `author_estimate`; the
simple-model 85 % reflectivity entered on the 150 um design because its length matches; platform left empty.

## Registry gaps

- Waveguide numerical aperture and peak index contrast (waveguide_platform): brusberg2015 Table 1, p.6 (NA 0.2-0.3,
  delta-n 0.013-0.029, refractive near field at 678 nm, sets 1-7). Proposed `numerical_aperture` (unit 1): "NA of a
  multimode / graded-index waveguide, measured (refractive near field, far field) or calculated; method in condition"
  and `index_contrast` (unit 1): "peak core-cladding index difference as stated".
- Burial depth of the index maximum below the surface (waveguide_platform): brusberg2015 Table 1, p.6 (13-30 um).
  Proposed `burial_depth_um`: "depth of the mode / index maximum of a buried (ion-exchanged, laser-written) waveguide
  below the substrate surface".
- Prism / wedge angle (micro_optics): kaur2015 p.3 (24 deg SU8 prism). Proposed `prism_angle_deg`: "apex / facet angle
  of a refracting micro-prism or wedge as designed or measured".
- Eye extinction ratio of a directly modulated laser: kaur2015 p.7 (6.5 dB). Proposal: allow `dynamic_extinction_db`
  for laser.
