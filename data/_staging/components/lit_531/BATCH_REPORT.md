# lit_531 batch report

Distilled 2026-12-09 (verified_on). Dry run `merge_component_staging.py data/_staging/components/lit_531 --dry-run`:
+18 components, +64 metrics, +0 attributes, 0 errors (the 5 duplicate-value warnings are in other, already merged
papers).

Both cached texts match their source rows (page-1 titles: "Recent Advances in Integrated Photonic Sensors", Sensors
2012; "High-Density Wafer-Scale 3-D Silicon-Photonic Integrated Circuits", JSTQE 2018). Neither has rows in
`data/components/` yet.

## lit:passaro2012 (Sensors 2012 review, integrated photonic sensors): 0 components / 0 metrics

- Review. The only first-person sentence is "we propose a complete review" (p.1). Every device value is credited to a
  cited reference, including the authors' own work: the SOI Raman ring-laser gyroscope (ref. [7], Sec. 4.1, p.24-25:
  coupling factors, pump threshold, output power, sensitivity; all "calculated" design values), the SOI
  WGM / Fabry-Perot MOS and p-i-n electric-field sensors (refs. [11], [115], Sec. 5, p.32-33: disk radius, minimum
  detectable field / voltage, bandwidth), and the slot / Vernier sensor designs (refs. [45], [47], [56]). Section 2 is
  theory (equations only). Table 1 (p.19) is a comparison of cited works. Nothing entered (values cited from earlier
  work, including the authors' own, are excluded; same outcome as earlier review papers fontaine2022, wang2020,
  errandoherranz2019).
- `garbled_text_layer` is set (page 4); Greek symbols and numbers with units are font-shifted throughout, but no value
  would be entered anyway.
- No orgs, no registry gaps.

## lit:zhang2018c (JSTQE 2018, UC Davis 3D Si-photonic PICs for wafer-scale LIDAR): 18 components / 64 metrics

Fabricated (10):
- `u_coupler_off130` (waveguide_platform.transition): vertical U-shaped Si-Si coupler, 8.4 dB per coupler measured
  (minimum, cascaded test structure, p.3 / Fig. 7), 500 nm Si, 800 nm width.
- `u_coupler_off180`, `u_coupler_off80`: the two other offset designs of Fig. 7, ~9.7 / ~11 dB per coupler,
  extracted_from_figure (+/-0.5 dB).
- `opa_120ch` (free_space_emitter.other): ~8 dB unit-cell transmission loss (preliminary, device_total), 120 channels,
  2 um pitch.
- `sin_assisted_grating` (free_space_emitter.grating_emitter): ~23 dB/cm emission strength, 5 mm length, 60 nm SEM
  step height.
- `evanescent_sin_100_200` (chip_chip_coupler.evanescent): flip-chip SiN-SiN coupler, min 3.1 dB (scope unspecified),
  1-dB tolerance ~+/-3 um, simulated ~0.5 dB at +/-2 um (Fig. 13(c) red), 500 um overlap, 250 nm tip, ~1 um gap,
  200 / 100 nm SiN, 0.4 um overcladding.
- `si_sin_transition` (waveguide_platform.transition): 0.34 dB per Si-SiN coupling (fit over 2-10 couplings,
  Fig. 13(d)), 250 nm SOI.
- `uli_wg_lpcvd_oxide`, `uli_wg_eagle_glass` (waveguide_platform.straight): 0.7-0.8 dB/cm each, measured mode
  diameters 5.99 x 7.96 um / 5.79 x 5.97 um at 1550 nm (Fig. 15).
- `uli_sbend_lpcvd_oxide`, `uli_sbend_eagle_glass` (waveguide_platform.bend): S-bend excess loss ~1.4-2.2 dB /
  0.3-0.4 dB (derived), 20 mm radius.
- `uli_to_sin_taper_butt` (chip_chip_coupler.butt): min 2.8 dB per interface, ~0.6 dB expected (author_estimate),
  < 2 dB increment within 2 um, 250 nm tip (SEM), taper-tip mode 4.98 x 4.70 um, 200 nm SiN.

Design rows (7): `u_coupler_fdtd_opt` (74 % / 1.3 dB simulated, gap 1300 nm), `wsoi_star_1x10` (~1 dB excess,
< 0.1 dB port variation), `wsoi_stitch_junction` (<= 0.01 dB at 100 nm misalignment), `wsoi_sin_waveguide` (~12 %
confinement read off Fig. 9(b), 500 um bend radius), `evanescent_sin_100_100_design` (~1.5 dB at +/-3 um, Fig. 13(c)
black), `uli_sin_taper_design` (< 1 dB, < 0.5 dB with a long taper, Fig. 16).

Not entered:
- WSOI propagation loss < 0.1 dB/cm and < 1.5 dB over 15 cm (p.5): "based on our previous fabrication runs", earlier
  work.
- 45-degree mirror roughness < 10 nm (p.3): expectation credited to ref. [26].
- a-Si via film k < 0.017 over 1500-1600 nm, < 0.6 dB absorption in 1 um (p.3): film property from ellipsometry; no
  parameter (absorption_loss_db_per_cm excludes film coefficients; refractive_index is n, not k).
- Fig. 4 intermediate sweep optima (0.66 at offset 125 nm / gap 1000 nm; 0.71 at d = 450 nm): steps toward the
  entered optimum, noted on the design row.
- 4-5 dB loss attributed to fabrication errors (FDTD, p.4) and the expected < 50 nm misalignment: attributions /
  targets, not device values.
- Fig. 6 SEM labels of vias on dummy wafers (452 / 441 nm, 1.1 um, 460 / 170 / 810 nm, 1 um pitch) and the summary's
  ~0.8 x 0.5 x 1.3 um size and 1 um pitch: via-specific geometry on dummy wafers; `pitch_um` is not allowed for
  waveguide_platform (gap below).
- Fig. 8(f) labels 574 nm and 280 nm on the grating top view: roles (period, tooth, gap) not stated.
- Fig. 9 minimum width / bend radius vs core thickness, Fig. 12 full curve, Fig. 13(c) other points: design curves;
  only the values tied to the chosen designs are entered.
- ULI writing parameters (1038 nm, 500 kHz, 300 fs, 130 mW "pulse energy", 0.55 NA, 3 mm/s, 15 / 150 um depth), wafer
  bow < 30 um for 40 um oxide, assumed 0.8 % index change: process / simulation inputs, in component notes only.
- Abstract "< 3 dB/facet" and summary "0.8 dB/cm", "+/-2 um alignment tolerance": restatements of entered values (the
  +/-2 um has no criterion).
- 1x128 MMI tree and thermo-optic phase modulators of the OPA: no values.

Judgment calls:
1. Fab `org_university_of_california_davis` on all 10 fabricated rows (first-person fabrication, all five authors at
   UC Davis, p.1 footnote); facilities `org_marvell_nanofabrication_laboratory` + `org_center_for_nano_micro_manufacturing`
   from "Fabrication took place at ..." (p.9), applied to every fabricated row incl. the ULI rows (the acknowledgment
   is not part-specific). Same pattern as the merged fu2023 rows (same group).
2. U-shaped coupler platform `soi` (two Si layers in SiO2 with an a-Si via); no Si-Si multilayer enum value.
3. SiN-SiN flip-chip coupler 3.1 dB scope `unspecified`: measured interposer -> chip -> interposer, printed as loss
   "from the coupler"; per coupler vs both passes not stated. The 1-dB tolerance ~+/-3 um is kept as printed although
   Fig. 14(b) shows points up to ~2.5 dB above the minimum inside the band (dust, per the authors).
4. ULI-SiN two-chip measurement as `chip_chip_coupler.butt`, platform `other`, scope `per_interface` (abstract: "per
   facet"); fab UC Davis though the SiN chip fabrication is passive. The Fig. 16 simulation (SiN taper inside the ULI
   core) is a separate same-chip design row `waveguide_platform.transition`, platform `other`.
5. ULI rows 1550 nm `wavelength_inferred` (mode profiles at 1550 nm, Fig. 15); every U-coupler / OPA / interposer value
   `band: unspecified` (no wavelength stated anywhere for them).
6. Glass mode diameters: axis order (horizontal first) taken from the oxide panel, where the text fixes the larger
   diameter as vertical; taper-tip mode axes left as "first / second printed".
7. Star coupler "~1 dB from the splitter" entered as `excess_loss_db` (a 1x10 split is 10 dB by itself).
8. Fig. 17(d) horizontal points at +/-2 um are ~2.1 dB below the minimum while the text says < 2 dB; entered as
   printed with the conflict noted.
9. Grating 60 nm SEM label entered as `etch_depth_nm` (step height of the partially etched SiN teeth).

Missing orgs / aliases (org round):
- "Marvell Nanolab Facility (Berkeley, CA)" (p.9 Acknowledgment, facility): alias of
  `org_marvell_nanofabrication_laboratory` is missing (registry has "Marvell Nanofabrication Laboratory (Berkeley,
  CA)"); the existing id is used.
- "Center for Nano-Micro Manufacturing (Davis, CA)" (p.9): alias present.

Registry gaps:
- `pitch_um` for waveguide_platform (U-shaped coupler / vertical via array pitch 1 um and 2 um, p.4 Fig. 6, p.8
  summary); proposed: allow `pitch_um` = center-to-center pitch of an array of identical transitions / vias.
- Film extinction coefficient k (a-Si k < 0.017 at 1500-1600 nm, p.3); proposed `extinction_coefficient` (unit 1,
  measured film k, material and method in condition) for waveguide_platform.
