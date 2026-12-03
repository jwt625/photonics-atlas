# Batch lit_405 report

Distilled 2026-12-02. Papers: lit:guidry2021, lit:kikuchi2012, lit:kleijn2013, lit:pavlov2018. Each cached text was checked
against its source row (page-1 title): all four are the listed works (guidry2021 and pavlov2018 are arXiv v1 preprints of
the Nature Photonics papers; guidry2021 includes its supplement, pavlov2018 does not include its SI).
Dry run `merge_component_staging.py data/_staging/components/lit_405 --dry-run`: +12 components, +66 metrics, 0 errors.

| paper | components | metric rows |
|---|---|---|
| guidry2021 | 2 | 16 |
| kikuchi2012 | 2 | 3 |
| kleijn2013 | 7 | 42 |
| pavlov2018 | 1 | 5 |

## guidry2021 (Quantum optics of soliton microcombs, 4H-SiCOI)

Rows: `cmp_lit_guidry2021_sic_ring_r100` (resonator.ring, 13 metrics), `cmp_lit_guidry2021_soliton_comb` (laser.comb,
3 metrics); D396 cross-notes.

- Ring: Q_L 3.19e6 measured and Q_0 5.61e6 author_estimate at 1553.318 nm TE00 (p.17 Fig. S3(b)); D1/2pi 358.663 GHz
  measured and D2/2pi 8 MHz (derived, MHz -> kHz) from the Fig. S4(c) dispersion fit; D2/2pi 3.65 MHz FEM `simulated`
  (p.19); 2-FSR device Q_i 2.37e6 / Q_c 6.55e6 (pump mode) and mean Q_i 2.77e6 / Q_c 7.47e6 (mu = -3..+14), all
  `author_estimate` (D403); finesse ~3500 `author_estimate` (origin not stated); R 100 um, width 1850 nm, height 500-600 nm
  `design_target`.
- Comb: OPO threshold 0.51 mW (Table I, on-chip, 1553.3 nm pump); soliton operation power 2.3 mW as `pump_threshold_mw`
  (liu2020b / zhang2019j precedent); comb span ~125 nm `extracted_from_figure` (Fig. S4(a), +/- 10 nm).
- Not entered: nominal 350 GHz FSR (measured D1 entered instead); n and n2 of SiC (cited, ref. S5); 2-FSR crystal pump power
  6.6 mW and 150 MHz soliton step (no parameter; operating power, not a threshold); threshold proximity 0.99896(5); g2 /
  entanglement results (not component metrics); SPOSA / SNSPD / monochromator figures (setup equipment, rule 13); inverse-
  designed vertical couplers (no value; ref. S5).
- Orgs: fab org_stanford_university, facility org_stanford_nanofabrication_facility + org_stanford_nano_shared_facilities
  (p.6 Acknowledgments, printed SNF / SNSF, D80d). No missing org.
- Judgment calls: (1) fab from the first-person "We demonstrate the fabrication of SiC microresonators" (p.17) with all
  authors at Stanford (D84a; lukin2019 precedent); (2) temperature_k 4 on every measured row from the general statement
  "The device is operated at 4 K" (p.16), not restated per measurement; (3) one ring row for several devices of one design
  (Fig. S3, Fig. S4, 2-FSR device), the device named in each condition; whether Fig. S3 and Fig. S4 are one ring is not
  stated; (4) Q_0 5.61e6 `author_estimate`: dip nearly zero, Q_0 / Q_L = 1.76 means the under-coupled branch was chosen, not
  fixed by the data (D403); (5) 2.3 mW soliton operation power in `pump_threshold_mw` (the paper does not call it a
  threshold); (6) 2-FSR Q values band `c_band` / mean `cl_band` inferred from the ~1560 nm pump line of Fig. S5(a).

## kikuchi2012 (semiconductor-laser phase noise with offline coherent receivers)

garbled_text_layer (pages 7-8, figure labels): values from clean body text (p.6) and the page_08 render.
Rows: `cmp_lit_kikuchi2012_nel_dfb_nlk1564stb` (laser.dfb, 2 metrics), `cmp_lit_kikuchi2012_dbr_laser` (laser.dbr, 1).

- DFB: per-laser linewidth 85 kHz `author_estimate` (half of the 170 kHz beat, equal-linewidth assumption printed);
  center wavelength ~1550 nm `author_estimate`.
- DBR: intrinsic Lorentzian linewidth ~600 kHz `author_estimate` (beat attributed to the DBR laser, DFB contribution
  neglected).
- Not entered: 170 kHz beat linewidth (pair property, in notes); 3-dB widths of the measured field spectra at 1e-2 s (DFB,
  Fig. 6(a)) and for the DBR (Fig. 8(a)) - no number printed, rough render reading only (~10 MHz for the DBR, too
  uncertain); white FM-noise spectral densities (not printed; would be computed from the estimates); BER / power penalties
  (system level); "3-dB linewidth below 100 kHz [3]" (cited, restates the estimate).
- Missing org: "NEL" (p.6 Sec. 3, '(NEL, DFB NLK1564STB)'), vendor of the purchased DFB lasers, fab role. Proposed: alias of
  `org_ntt_innovative_devices` (registry already aliases "NTT Electronics" / "NTT Electronics Corporation"; NLK model
  prefix also on weng2021 / ofc2026:W4D.6). Fab left empty until the alias exists (Contract v7: no new id, no guessed
  mapping). DBR laser vendor not stated.
- Judgment call: the DFB pair is one component row (same model, "similar characteristics").

## kleijn2013 (multimode interference reflectors, InP)

Rows: `cmp_lit_kleijn2013_mir_m1` .. `_m5` (reflector.other, fabricated, 7 metrics each: TE / TM loss mean + std,
W, L, W_wg), `cmp_lit_kleijn2013_mir_typec_design` (reflector.other, design, 6 metrics),
`cmp_lit_kleijn2013_mzi_test_mmi_1x2` (splitter.mmi, 1 metric).

- MIR losses (Table V, mean +/- sigma over 1530-1570 nm): M1 0.9 / 0.4, M2 0.7 / 0.7, M3 2.3 / 1.7, M4 1.5 / 1.8,
  M5 2.5 / 1.4 dB (TE / TM), `insertion_loss_db` per_component, statistic mean, with matching `std` rows.
- Design row: simulated loss at 1550 nm TM read off Fig. 5 (BPM ~0.07 dB, hybrid ~0.22 dB, `simulated`, D454); optimum
  lengths 78.5 um (BPM) and 77.9 um (hybrid); W 6.0 um, input width 2 um.
- 1x2 MMI of the MZI test structure: parasitic coupling "can be as large as -16 dB" -> `crosstalk_db` 16 `ge`,
  `author_estimate`.
- Not entered: measured R:T split ratios of M3-M5 (Table V; no reflector parameter), simulated 1 dB bandwidth > 100 nm,
  R_norm 0.5 +/- 0.03, width tolerance +/- 100 nm (< 1 dB, < 0.02 R_norm), single-mirror sidewall-angle tolerance ~4 deg
  per 0.5 dB (Fig. 4), Goos-Haenchen shift 0.021 um, access-waveguide gap 1 um, theoretical split ratios of Tables II-III
  (design formulas); "Typical insertion losses for MMIs in this technology are less than 1 dB [14]" (cited).
- Orgs: fab org_oclaro ("on an InP platform developed by Oclaro", MPW run; fandino2016 precedent), process_name "Oclaro InP
  platform, PARADIGM multi-project wafer run". No facility named. No missing org.
- Judgment calls: (1) method `reference_structure` for losses from interferometric characterization structures
  (Michelson / Fabry-Perot / Mach-Zehnder; no enum value for this; reniers2019 used `ring_extraction` for a Fabry-Perot
  method); (2) MIR W and W_wg as two `width_nm` rows (derived um -> nm) because `mmi_width_um` / `port_width_um` do not
  allow `reflector`; (3) design row separate from fabricated M5 (L 78.5 vs 78.4 um, rule 9); the text calls the simulated
  device "type D" once (p.4) after introducing it as type C (noted); (4) the 1x2 MMI crosstalk row is a worst-case author
  estimate for a test-structure part.

## pavlov2018 (self-injection-locked FP laser diodes, MgF2 microresonator)

Row: `cmp_lit_pavlov2018_seminex_fp_diode_1535` (laser.other, 5 metrics): longitudinal-mode spacing 17.68 GHz measured
(beat note, Fig. 2(d)); adjacent-line beat FWHM ~1 MHz (`rf_linewidth_hz`, derived); central wavelength ~1535 nm and
200 mW maximum output `author_estimate`; chip length 2500 um.

- Out of scope (D411): the 5.5 mm MgF2 crystalline WGM resonator (diamond-turned, polished, prism coupled), and the
  self-injection-locked laser and soliton comb that rest on it (370 Hz Lorentzian / 1.7 kHz Gaussian linewidth, ~30 nm
  comb at 12.5 GHz, 220 fs soliton, ~1 GHz locking range, up to 50 % conversion); values listed in the component notes.
  Precedents: herr2012, guo2016b, kondratiev2017 (MgF2 out). The FP diode itself is a chip-scale purchased device under
  test (dmitriev2022 precedent).
- Not entered: ~10 nm spectral coverage (not a 3-dB width); Methods ranges for all chips (1.5-2.5 mm, ~50 lines, 1-3 MHz
  beat, 100-500 mW) kept in notes; SI values (SI not in the cached file).
- Orgs: fab org_seminex (printed "Seminex", p.3). Possible missing short alias "Seminex" for org_seminex (registered name
  "Seminex Corp."). Samsung / RQC / MIPT / MSU are author affiliations only.
- Judgment calls: (1) SIL laser and comb excluded with the bulk resonator (D411 extension to an assembled source whose
  cavity is the bulk crystal); (2) `rf_linewidth_hz` used for the inter-mode beat of a free-running, not mode-locked, FP
  diode; (3) platform `inp` from "free-space multi-frequency InP diode" (p.2).

## Registry gaps (skipped value + locator + proposed definition)

1. `split_ratio_pct` (or a `reflection_ratio_pct`) allowance for `reflector`: normalized reflection R / (R + T) of a 2-port
   partial reflector. kleijn2013 p.7 Table V (M3-M5: 49:51, 58:42, 49:51, 50:50, 61:39, 62:38 with +/- sigma); p.4
   simulated 0.5 +/- 0.03.
2. `bw_1db_nm` allowance for `reflector`: kleijn2013 p.4 Sec. VI.A, simulated 1 dB bandwidth > 100 nm (type C MIR).
3. `width_tolerance_nm` allowance for `reflector`: kleijn2013 p.5 Fig. 6 caption, +/- 100 nm for < 1 dB additional loss.
4. `mmi_width_um`, `mmi_length_um`, `port_width_um`, `gap_nm` allowance for `reflector` (MMI-based reflectors): kleijn2013
   p.5 Table IV, p.5 Sec. VII.A (gap 1 um).
5. Sidewall-angle tolerance of an etched mirror (deg for a stated loss increase): kleijn2013 p.3 Sec. IV, Fig. 4 (~4 deg
   for 0.5 dB per mirror, simulated).
6. Soliton existence (step) width in MHz: guidry2021 p.20 Fig. S6 caption (150 MHz measured, 220 MHz simulated).
