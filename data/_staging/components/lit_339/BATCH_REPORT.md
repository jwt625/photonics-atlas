# Batch lit_339 report

Distilled 2026-11-29 (contract v7, D851 registry). Papers: lit:ferrera2021, lit:kittlaus2017, lit:papp2011,
lit:furst2010.
Result: 9 components, 43 metric rows (ferrera2021 4 / 16, kittlaus2017 3 / 11, papp2011 2 / 16, furst2010 0 / 0).
Dry run: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_339 --dry-run` ->
+9 components, +43 metrics, 0 errors (the two warnings it prints concern merged guo2024a / ni2025b rows, not this
batch).

Page-1 title check: all four cached texts are their source rows' papers. No correction / erratum files.
Preprints (D433): ferrera2021 = arXiv 2103.00351 v1 (posted 2021) of the Nature Photonics 2008 article
(10.1038/nphoton.2008.228); papp2011 = arXiv 1106.2487 v1 of the PRA article; furst2010 = arXiv 0912.3864 v4 of the
PRL article. Kept as the same works by authors and title; journal versions not read; locators are preprint pages.
kittlaus2017 is the Nature Communications version of record (no supplement in the cached text).

## lit:ferrera2021 (CW nonlinear optics in Hydex doped silica glass ring, Nat. Photon. 2008, arXiv text) - 4 components / 16 metrics

- `cmp_lit_ferrera2021_hydex_ring_r48` (resonator.ring, glass): q_loaded ~65,000 (unqualified Q), linewidth_pm 24
  (Fig. 1(d) label, TM), linewidth_mhz 3000 (printed 3 GHz, derived), fsr_ghz 575, radius_um ~48 (design_target),
  power_handling_dbm 13 gt (no saturation up to 13 dBm incident, source-limited).
- `cmp_lit_ferrera2021_hydex_ring_fwm` (frequency_converter.other, same physical ring, D396): idler output powers
  930 pW / 100 pW in the bus (output_power_mw, derived), first idler at 1548.7 nm, external efficiency (P_idler /
  P_signal, fiber to fiber) 0.00226 % at 12.8 dBm read from Fig. 5 vector markers (-46.45 dB), predicted -24 dB at
  250 mW as 0.398 % (author_estimate, D435 extrapolated fit).
- `cmp_lit_ferrera2021_hydex_waveguide` (waveguide_platform.straight): 0.06 dB/cm (cutback), fiber-to-fiber ~3 dB
  (the authors' sum, derived), gamma 233 /W/km -> 0.233 /W/m (author_estimate: rests on the ~2 um2 mode area of
  unstated origin), mode area ~2 um2 (author_estimate).
- `cmp_lit_ferrera2021_fiber_pigtail` (fiber_chip_coupler.edge): 1.5 dB per facet (cutback).
- Not entered: ring / waveguide cross-section 1.45 x 1.5 um (SEM; which is width not stated -> core_material text
  only); n = 1.7 and 17 % contrast and the ~20 um bend radius (cited refs. [5, 22], rule 3); 25 GW/cm2 / 700 W
  no-multi-photon-absorption result (separate experiments of ref. [32], the authors' CLEO 2008 paper, rule 3 /
  D259); -39.5 dB efficiency at the Si-ring saturation pump power (comparison statement, ambiguous pump reference,
  above the measured range); n2 = 1.15e-19 m2/W and field enhancement 1.4e7 (no parameter); Fig. 5 black points
  (cited Si-ring data, ref. [17]).
- Judgment calls: TE / TM: the Q / FSR text names both polarizations, the Fig. 1(d) labels sit at the TM dip
  (polarization unspecified on q_loaded, tm on the figure-label linewidth); the spectrum is called INPUT-DROP in the
  text and INPUT-THROUGH in the caption (noted). Fiber-to-fiber 3 dB put on the waveguide row (device length not
  stated). Fab empty: passive fabrication sentence, no org named (D80b); Hydex "commercially available from
  Infinera" is a material note; the Infinera logo on the SEM is not a fabrication statement.
- Missing orgs: none needed.
- Registry metadata: lit:ferrera2021 title carries a page-number prefix ("1 Low power continuous-wave ...") and
  year 2021 / venue arXiv, while the DOI is the 2008 Nature Photonics article; fix candidate for the title sweep
  (D845 pattern).

## lit:kittlaus2017 (On-chip inter-modal Brillouin scattering, Nat. Commun. 2017) - 3 components / 11 metrics

- `cmp_lit_kittlaus2017_sims_amp_w2p85` (amplifier.other, soi_rib, suspended membrane w = 2.85 um): Brillouin gain
  3.5 dB at 88 mW on-chip pump (measured), net on-chip amplification 2.3 dB (gain minus total loss, derived),
  length 23000 um (2.3 cm, derived), ridge_width_um 1.5 (design_target). Class follows otterstrom2019
  (amplifier.other for an inter-modal Brillouin amplifier).
- `cmp_lit_kittlaus2017_sims_amp_w2p77` (amplifier.other, w = 2.77 um sibling): 50 % pump-to-Stokes energy transfer
  at 75 mW + 75 mW (power_conversion_efficiency_pct, measured).
- `cmp_lit_kittlaus2017_suspended_ridge_wg` (waveguide_platform.straight, w = 2.85 um device): effective index 2.8
  (E1) / 2.7 (E2) simulated at 1550 nm; probe linear loss over the active waveguide 0.72 dB (Fig. 3(e), PDF vector
  total-loss line at 0 mW, extracted_from_figure, method ring_extraction, scope de_embedded); width 1500 nm,
  etch depth 80 nm, membrane 135 nm.
- Fab org_yale_university on all three rows: author contributions (p.9) "E.A.K. and N.T.O. fabricated the waveguide
  devices", both at Yale (D72 / D80b). No facility: the acknowledgment thanks two named people for process
  development (D72). Wavelength 1550 nm from "around 1,550 nm" (D393).
- Not entered (no parameter on amplifier): Brillouin frequency 6.03 GHz (simulated 6.07 GHz), acoustic Q 460,
  13 MHz gain bandwidth, Brillouin gain coefficients GB 470 +/- 30 (B6), 420 +/- 20 (w = 2.77 device), Table 1
  B1 30 +/- 5 / B3 140 +/- 20 W^-1 m^-1 with simulated 430 +/- 70 / 155 +/- 30 / < 40; 150 mW guided without
  adverse effects (p.7); probe-arm taper of the mode multiplexer damaged above 100 mW (p.7); operating wavelength
  tunable over 20 nm by the pump (p.8, grating-coupler limited, no gain criterion); net-gain onset near 18 mW
  (Fig. 3(f), not printed); >90 % transfer projected for ~7 cm (p.7). Mode multiplexers and grating couplers: no
  values in the main text (Supp. Note 3 not cached), so no rows.
- Judgment calls: one waveguide row for the w = 2.85 um device only (the 150 mW statement belongs to the
  w = 2.77 um device and power_handling_dbm is not allowed on amplifier, so it stays a note rather than a mixed
  waveguide row, D159); the Fig. 3(e) linear loss read from the total-loss line intercept (the dashed line is not
  a vector object), +/- 0.03 dB. The text layer prints "o200 mW" / "50 mm" for "<200 uW" / "50 um" (font glyph
  mapping); values entered from the rendered meaning.
- Missing orgs: none needed.

## lit:papp2011 (Fused-quartz microresonator frequency comb, PRA 2011, arXiv text) - 2 components / 16 metrics

- `cmp_lit_papp2011_fused_quartz_disk_d1p9mm` (resonator.disk, silica): Q0 5.2e8 (linewidth, K ~ 0.03) and 6.2e8
  (ring-down, K = 1), both author_estimate (D403); loaded linewidth 0.37 MHz; ring-down decay 260 ns
  (photon_lifetime_ns, loaded, K = 1); absorption-limited Q ~2e10 (author_estimate, origin not stated); mode area
  ~500 um2 (simulated); FSR ~36 GHz; radius 950 um (derived from 1.9 mm diameter).
- `cmp_lit_papp2011_kerr_comb_36ghz` (laser.comb): threshold 3.7 mW measured and 4 mW predicted (simulated); line
  spacing 36.0012 GHz as repetition_rate_ghz (the paper calls it f_rep and makes pulses, D83b); span 50 nm (level
  not stated); ~150 lines; 2.5 ps pulses after external line-by-line shaping (derived, ps -> fs, shaping in
  condition); RF tone 55 dB above the pedestal (RBW 10 kHz); RF width <= 10 kHz (RBW limited, derived).
- Fab org_national_institute_of_standards_and_technology: "We fabricated an array of disk-like microresonators"
  (p.2), both authors at NIST Boulder (D72).
- Not entered: residual phase noise "mostly below -100 dBc/Hz" (residual, not the absolute L(f) the parameter
  defines), absolute phase noise (figure only), equidistance 3e-17 over 6.4 nm, Allan deviation 1e-17 at 400 s,
  |gamma_P| = 0.3 MHz/mW with ~20 Hz bandwidth, three-line visibility 0.7 / 0.007 and 20 mrad phase uncertainty,
  828 / 864 GHz threshold spacings, diameter uniformity 0.1 %, disk spacing 0.45 mm, HNLF broadening (external).
- Judgment calls: in scope as a fiber-taper-coupled amorphous fused-silica resonator, following the bino2018 ruling
  (1 mm silica microrod in scope; D411 excludes polished crystalline bulk parts). The disk is 1.9 mm and ground /
  flame-polished on a rod, so the coordinator may prefer to treat it as bulk; if so, delete both rows. The comb row
  is not tied to disk four explicitly (D396 cross-note on the shared disk type). The 2.5 ps pulse width is a
  property of the comb plus an external programmable filter and EDFA (kept with that condition; drop if the
  coordinator considers it a setup result).
- Missing orgs: none needed.

## lit:furst2010 (Naturally phase-matched SHG in a WGM resonator, PRL 2010, arXiv text) - 0 rows

- Stopped on scope (D411; rueda2019 / zhang2025e precedents): the resonator is a polished bulk crystal disk, cut from
  a 5 % MgO-doped congruent z-cut LiNbO3 wafer, R = 1.9 mm, height ~0.5 mm, rim polished to a spheroid, coupled by a
  diamond prism with free-space beams (p.3).
- Values therefore not entered: Q = 3.4e7 / linewidth 8.3 MHz (critically coupled, Lorentzian fit), 90 % contrast,
  SHG conversion efficiency 9 % at 30 uW in-coupled pump, saturation power W0 = 3.2 mW (theory 6 uW), bulk
  phase-matching temperature 121.7 C and calculated 94.1 C, non-optimal conversion between 94 and 122 C.
- Missing orgs: none needed.

## Registry gaps (skipped value + locator + proposed definition)

1. `mech_frequency_mhz` and `mech_q` on amplifier: kittlaus2017 B6 6.03 GHz (simulated 6.07 GHz), Q 460 (p.6);
   otterstrom2019 5.95 GHz precedent. Proposed: allow both on amplifier for Brillouin / optomechanical amplifiers
   (acoustic mode in condition).
2. `brillouin_gain_coefficient_per_w_m` (1/W/m, amplifier, laser, resonator, mode_converter): Brillouin gain
   coefficient G_B of the waveguide mode pair, fitted / simulated in condition; kittlaus2017 470 +/- 30 and
   420 +/- 20 (p.6-7, Table 1), otterstrom2019 380.
3. Amplifier gain bandwidth in frequency (`gain_bw_mhz`, full width of the Brillouin / narrowband gain at the stated
   level): kittlaus2017 13 MHz (Fig. 3(d)ii, p.8), otterstrom2019 about 10 MHz.
4. `power_handling_dbm` on amplifier and mode_converter: kittlaus2017 150 mW guided without adverse effects (p.7),
   mode-multiplexer probe taper damaged above 100 mW (p.7).
5. Comb line-spacing stability (papp2011 p.5): equidistance 3e-17 over 6.4 nm, Allan deviation 1e-17 at 400 s,
   residual phase noise of the line spacing below -100 dBc/Hz; pump-power sensitivity of the line spacing
   0.3 MHz/mW. Proposed (single examples, below the D851 threshold): `residual_phase_noise_dbc_per_hz`,
   `rep_rate_power_sensitivity_mhz_per_mw`.
6. Material Kerr index n2 of the core glass (ferrera2021 1.15e-19 m2/W, p.10): `n2_m2_per_w` on waveguide_platform
   (fitted / measured in condition).
