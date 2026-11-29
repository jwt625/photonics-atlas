# lit_330 batch report

Distilled 2026-11-29. Papers: lit:gyger2020, lit:kondratiev2017, lit:groote2016, lit:boyraz2004.
Result: 6 component rows, 33 metric rows; `merge_component_staging.py --dry-run`: +6 components, +33 metrics,
0 errors (the 2 warnings name merged rows of other batches). Page-1 titles match the source rows; none is another
paper or an erratum. `garbled_text_layer` false for all four; figure values checked on the page renders. No modulator
metrics (rule 2). No existing rows for these sources in `data/components/`.

## lit:gyger2020 (arXiv v1 preprint of the Physical Review Letters 2020 paper, SBS in Si3N4 waveguides)

Page 1 is arXiv:1908.09815v1, same title and authors as the source row; values only from the preprint (main text
p.1-5, Supplementary Material p.8-14 of text.md).

Components: 2 (both `sin`, fab `org_epfl`, facility `org_center_of_micronanotechnology`). Metric rows: 11.
- `cmp_lit_gyger2020_si3n4_wg_5mm` (`waveguide_platform.straight`), 7 rows: chip insertion loss ~7 dB
  (`fiber_to_fiber`, `author_estimate`: "alpha_wg ~0.2 (7 dB)" is an input of the noise estimates, origin not
  stated, p.9 / p.11); group index 2.1 at 1550 nm (`author_estimate`, p.11); width 2000 nm and thickness 800 nm
  (`derived` from 2 x 0.8 um2, p.2); length 5000 um (`derived`); top cladding 2.3 um and lower oxide 3.9 um
  (`extracted_from_figure`, SEM labels in Fig. 3(c), "precisely measured").
- `cmp_lit_gyger2020_inverse_nanotaper` (`fiber_chip_coupler.edge`), 4 rows: < 2 dB per facet (`measured`, D167,
  p.12); 40 % fiber-chip-fiber coupling (`derived`, the authors' 2 x 2 dB conversion); back-reflection ~22 dB
  ("R_wg ~ -22 dB", `measured`, p.9); taper length 300 um (`design_target`, Fig. 1 caption).

Not entered and why:
- Brillouin gain gB 0.07 +/- 0.01 1/(m W) and (8 +/- 1) x 10^-14 m/W at 25 GHz; shift 25 GHz; Lorentzian FWHM
  390 MHz (p.4, p.12); intrinsic gain 7 x 10^-13 m/W and SBS threshold 87 kW (estimates, p.4, p.13): no registry
  parameter (registry gap below). The 87 kW threshold is not a `power_handling_dbm` (an estimate, not a
  demonstrated power).
- |p12| = 0.047 +/- 0.004: material constant, fitted.
- Parasitic Fabry-Perot of the waveguide facets: FSR 14.375 GHz (measured, Fig. 2(a)), finesse ~0.53 (S1.3).
  `fsr_ghz` is not allowed for `waveguide_platform`; I did not make a `resonator` row for an unintended facet cavity
  (judgment call 1).
- Simulated n_eff 1.85 and A_eff 1.2 um2 (no parameter); pump power 20.8 dBm in the waveguide (operating point);
  "below 1 dB/m" loss (p.1, general Si3N4 statement with ref. [1], rule 3); silica comparisons (fiber 100 W, silica
  waveguide 20 kW thresholds) are calculations for other media.

Judgment calls:
1. Facet-cavity FSR / finesse kept in notes, not a resonator row.
2. 7 dB chip IL (p.9, p.11) and "< 2 dB/facet, 40 %" (p.12) are inconsistent; both kept as printed, with a cross-note.
3. Fab from "The Si3N4 samples were fabricated in the EPFL center of MicroNanoTechnology (CMi)" (p.5): fab
   `org_epfl` + facility CMi (D83c, D448, cai2025 precedent).
4. Box / cladding thickness from SEM labels: `extracted_from_figure` (labelled values, not scale-bar reads).

Missing orgs: none (EPFL, CMi in the registry). Purdue (author affiliation) has no fab / facility role.

## lit:kondratiev2017 (Optics Express 2017, self-injection locking to a high-Q WGM microresonator)

Components: 0. Metric rows: 0. Stop reason: the paper is analytical / numerical; the only experiment (p.11, shown
"only as an illustration") uses a diamond-turned and polished bulk MgF2 WGM resonator, 5.4 mm diameter, prism coupled
(FSR ~13 GHz, intrinsic Q > 10^9), and a purchased free-space DFB laser diode (linewidth ~10 MHz, 10 mW, 1550 nm).
Out of scope under D411 (mm-scale polished bulk crystalline resonator; zhang2025e, rueda2019 precedents); the
laser diode values are setup / datasheet values of a bench-top assembly (rule 13, D706). Table 1 (p.9) holds
"typical achievable" parameters and estimates, not device results. The 4 GHz frequency pulling is cited ([36]).

Missing orgs: none (no fab statement).

## lit:groote2016 (Optics Express 2016, transfer-printed III-V-on-Si broadband light emitter)

Components: 2 (fab `org_imec`, `process_name` "imec CMOS pilot line, 200 mm SOI wafers"). Metric rows: 12.
- `cmp_lit_groote2016_tp_op_led` (`laser.other`, `inp_membrane`), 3 rows: 3-dB bandwidth 130 nm (`measured`,
  abstract, p.8, Fig. 8); peak ~1550 nm (`extracted_from_figure`, Fig. 8, +/- 5 nm); membrane 200 nm
  (`design_target`).
- `cmp_lit_groote2016_iiiv_si_taper` (`waveguide_platform.transition`, `other`), 9 rows: transition loss < 0.5 dB
  (`simulated`, "better than -0.5 dB", p.8), III-V tip 500 nm, III-V width 1000 nm (`derived` from 1 um), Si width
  700 nm, Si tip 150 nm, Si 220 nm, membrane 200 nm (`layer2_thickness_nm`), gap 150 nm, taper length 18 um.

Not entered and why: ~10 % TE spontaneous-emission coupling to the fundamental mode (FDTD) and 38 % confinement
(simulated, no laser parameter); "power efficiency of the same order of magnitude" (no number); alignment accuracy
+/- 1.5 um 3 sigma (cited, ref. [9]); release-etch selectivities (Table 1) and coupon height variation 20-60 nm
(Fig. 3) are process results, not component metrics; grating coupler and 2x1 MMI in the test path have no reported
values.

Judgment calls:
1. LED as `laser.other` (light-source class; it is not a laser, so not `laser.heterogeneous`; wen2022 LED-mode
   precedent). Platform `inp_membrane` (light generated and guided in the 200 nm III-V membrane on BCB / SiO2;
   maeda2023 precedent).
2. Fab `org_imec` on both rows from "The SOI circuit was fabricated in the imec CMOS pilot line on 200 mm SOI wafers"
   (p.8), as on liu2025 / akritidis2026 transfer-printed rows; transfer printing and III-V processing are passive,
   so no second org (D80b). The benchmark coordinator may want to exclude the LED bandwidth from an imec column
   (the measured value is set by the III-V emitter; D933).
3. Transition wavelength 1550 nm `wavelength_inferred` (the -0.5 dB sentence gives none; the next Fig. 7 simulation is
   at 1550 nm).

Missing orgs: none needed (no fab / facility statement names X-Celeprint or the Ghent Center for Microsystems
Technology).

## lit:boyraz2004 (Optics Express 2004, demonstration of a silicon Raman laser)

Components: 2 (both `soi_rib`, fab empty: no fabrication statement). Metric rows: 10.
- `cmp_lit_boyraz2004_si_raman_rib_wg_2cm` (`amplifier.other`), 4 rows: on-off gain up to 9 dB at 25 W peak pump
  (`le`, 1675 nm probe, Fig. 1, p.3); ~3.9 dB at 9 W (p.4); total insertion loss 0.8 dB "coupling plus propagation"
  (`fiber_to_fiber`, `band: unspecified`, wavelength not stated); length ~20000 um (`derived`).
- `cmp_lit_boyraz2004_si_raman_fiber_ring_laser` (`laser.other`), 6 rows: threshold 9000 mW peak pump (`derived`
  from 9 W); peak 1675 nm; 3-dB width 0.36 nm; repetition rate 0.025 GHz (`derived` from 25 MHz); pulse width
  17700 fs (`derived`, Gaussian deconvolution of the 25 ps autocorrelation, D84c); output peak power ~940 mW
  (`extracted_from_figure`, highest Fig. 3 point at ~23.5 W pump, +/- 20 mW).

Not entered and why: slope efficiency 8.5 % (optical output / pump peak power; `slope_efficiency_w_per_a` is W/A,
no % laser parameter: registry gap); ~38.5 GHz width (frequency form of the 0.36 nm row; `bw_3db_ghz` not allowed
for laser); time-bandwidth product 0.68; total cavity loss 3.7 dB (fiber cavity incl. the waveguide, in notes);
pump 3-dB width 0.7 nm (setup laser, rule 13); 25 ps autocorrelation width (not the pulse width; in notes); fiber
Raman gain estimates (other medium); Raman bandwidth ~100 GHz (cited, refs. [4, 15-16]); 11 dB fiber-to-fiber net
gain (cited, ref. [13]).

Judgment calls / coordinator question:
1. Scope of the laser row: the cavity is a ~8 m fiber ring with WDM couplers and a 5/95 tap; only the gain medium is
   integrated. I entered it as `laser.other` (the paper is cited as the first Si laser, and its gain medium is the
   authors' integrated waveguide) with a scope flag in the notes. Under a strict reading of D411 / D706 (bench-top
   cavity) the row would be deleted and only the amplifier row kept. Recommendation: keep, since the gain element
   is the integrated component under test and the metrics are the laser's own.
2. On-off gain as `gain_db` with "on-off" in the condition (chang2026 precedent).
3. 0.8 dB IL scoped `fiber_to_fiber` (the waveguide sits in a fiber ring, Fig. 2; "coupling plus propagation"
   printed), `measured` (stated directly), method `unspecified`.

Missing orgs: none (no fab statement; UCLA in the registry).

## Registry gaps (proposed definitions; skipped values + locators)

- `brillouin_gain_per_w_m` (unit 1/(W m), waveguide_platform / resonator): peak Brillouin gain coefficient G_B of
  a waveguide as measured (gyger2020 0.07 +/- 0.01 1/(m W), p.12 Supp. S3). Companion `brillouin_shift_ghz` (25 GHz,
  p.4) and `brillouin_linewidth_mhz` (390 MHz FWHM, Lorentzian fit, p.4). Material-normalized m/W values
  ((8 +/- 1) x 10^-14 m/W) would stay notes.
- `slope_efficiency_pct` (unit %, laser): optical-to-optical slope efficiency of an optically pumped laser,
  definition and reference plane in condition (boyraz2004 8.5 %, p.1 Abstract, p.4, Fig. 3).
