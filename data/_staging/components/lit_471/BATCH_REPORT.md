# lit_471 batch report (distill, 2026-12-06)

Papers: lit:pasquariello2002, lit:delhaye2012, lit:magden2017, lit:tanzilli2005. Page-1 titles match the source rows
for all four. Texts: pasquariello2002 (IEEE JSTQE invited review, clean text), delhaye2012 (arXiv 1211.2255 copy of
the PRL paper, clean), magden2017 (Optics Express; figure text layer garbled into CJK code points on pages 5-8,
values read from `page_05` - `page_08`), tanzilli2005 (arXiv quant-ph/0509011 preprint of the Nature paper; ligature
letters dropped and the text split one word per line; no page renders cached, so the PDF pages were rendered to the
scratch folder and every value was read there; component notes say the values come from the preprint).

Validation: `merge_component_staging.py data/_staging/components/lit_471 --dry-run` -> +6 components, +31 metrics,
0 errors (the three warnings name rows of other papers already merged).

## Components / metric rows (6 / 31)

| paper | component_id | class | metrics | content |
|---|---|---|---|---|
| pasquariello2002 | (none) | - | 0 | wafer-bonding review; no component with an optical performance value (see below) |
| delhaye2012 | cmp_lit_delhaye2012_microrod_r230 | resonator.disk | 2 | Q 4.1e8 (q_loaded, author_estimate, 1556 nm inferred), radius 230 um (design_target) |
| delhaye2012 | cmp_lit_delhaye2012_microrod_comb_143ghz | laser.comb | 2 | mode spacing ~143 GHz (channel_spacing_ghz, measured), parametric threshold ~0.5 mW (author_estimate) |
| magden2017 | cmp_lit_magden2017_al2o3_film_250c_90w | waveguide_platform.other | 7 | slab loss 0.1 dB/cm best at 1550 nm (measured), ~0.15 / ~0.1 dB/cm at 633 / 829 nm (Fig. 1(b) reads), n 1.578 at 1550 nm, Rq 0.35 nm, 1 um film (derived), 6 um oxide |
| magden2017 | cmp_lit_magden2017_qws_dfb_1553 | laser.dfb | 13 | 1552.98 nm (measured); on-chip Pth 24.9 mW, slope 1.3 %, 2.6 mW at 220 mW pump (author_estimate, on_chip); kappa 7.56 cm-1 and confinement 82.8 % (1550) / 84.1 % (976) simulated; geometry: 1.5 cm, SiN segment 450 nm, grating element 300 nm, gain film 1200 nm, 6 um oxide, duty 0.5 |
| tanzilli2005 | cmp_lit_tanzilli2005_ppln_w1_spdc | frequency_converter.other | 4 | poling period 14.1 um, 1 cm, pair centers 1312 / 1555 nm at 85 C (author_estimate, design wording) |
| tanzilli2005 | cmp_lit_tanzilli2005_ppln_w2_sfg | frequency_converter.sfg_dfg | 3 | internal SFG efficiency 80 %/W (author_estimate), generated wave 712.4 nm (author_estimate), 1 cm |

Platforms: silica (microrod), al2o3 (film, DFB; purnawirman2017 / belt2014 precedent), other (soft-proton-exchanged
PPLN in bulk LiNbO3, carpenter2020 precedent for diffused PPLN). Fab and facility empty on every row.

## Values not entered and why

pasquariello2002 (0 rows)
- Invited review of InP-to-Si wafer bonding. Own results are bonding-process data: surface energy vs self-bias and
  vs annealing temperature (p.9-10 Fig. 6, Fig. 8), contact angles / ellipsometry (Tables II-III), AFM of InP surfaces
  (p.10 Fig. 9), I-V of n-InP / n-Si heterojunctions (p.11 Fig. 10), C-V of an InP MOS capacitor (p.11 Fig. 12).
  None is a PIC component metric. The InP-based LED structures transferred to Si at 125 C (p.11 Fig. 11) have no
  performance value (only HRXRD "no degradation"). Table I (p.6: APDs, p-i-n PDs, lasers, VCSELs, microdisk laser,
  InP p-i-n on SiO2-Si FET, 280 A/W) lists cited devices (refs. 41-58): rule 3.

delhaye2012
- Fractional / absolute 1-s instability of the mode spacing: 2.5e-8 (3.6 kHz) free running, 1.2e-15 (170 uHz)
  in-loop, 2.9e-15 sub-harmonic in-loop, 1e-12 (140 mHz) out-of-loop, residual EOM / detection chain 3.5e-16
  (p.4-5, Fig. 3(a)): no registry parameter (in comb notes).
- Mode-spacing tuning by launched pump power: total about 1.5 MHz, slope -5.7 kHz/mW (Fig. 4 caption, p.6) vs
  "approximately -6 kHz/mW" in the text (p.6): no parameter (in comb notes).
- Fig. 3(b)-(c) beat notes (RBW 1 kHz): no width or SNR printed; the out-of-loop tone is a difference frequency of
  two beats against a reference comb, not the repetition-rate tone itself. Not entered.
- Comb span: not printed; the Fig. 2(a) comb reaches the edges of the 1465-1650 nm plot window, so no reliable
  figure read.
- FSR on the resonator row: the Fig. 1 caption ties "143 GHz mode spacing" to the rod; entered once on the comb row
  (delhaye2008 precedent), cross-noted.
- EOM (LiNbO3 MZ modulator, 21-27 GHz drive, +27 dBm), ECDL, EDFA, 250 MHz reference fiber comb: setup equipment.

magden2017
- Fig. 1(a)-(b) deposition sweeps (125-450 C, 0-90 W) and the 0 W film (Rq 3.34 nm, p.4 Fig. 1(c); loss "over
  10 dB/cm" stated jointly for low / high temperature and small bias): process-sweep films, not rows; the 0 W film's
  loss is tied to several conditions in one sentence and the bias-sweep temperature is not printed in the caption.
- Er-doped films (V_Er = 75 V / 60 V, N0 = 1.9e20 / 9.5e19 cm-3; background loss "on the order of 0.1 dB/cm" at both,
  p.5; p.6 Fig. 2): one approximate value stated for two films, obtained from a linear fit with a cross-section cited
  from ref. [24]; no parameter for dopant concentration. Not entered (in film notes).
- Grating period 490-496 nm (p.7): set across devices; the characterized laser's period is not stated (purnawirman2017
  precedent: no period_nm). In notes.
- SiN segment gap 400 nm and grating gap 300 nm: gap_nm is not allowed for laser (kept in conditions).
- h_gap = 200 nm (p.7) vs "final thickness of 100 nm" of the SiO2 over the SiN (p.6): conflicting, not entered.
- Pump-signal intensity overlap gamma = 0.903 (simulated): no parameter.
- SMSR: not printed ("no output above the noise floor", 50 pm OSA resolution). Number of SiN segments (five in the
  not-to-scale Fig. 4(a) sketch) not printed.
- Abstract "0.1 dB/cm background loss" for the films: same value as the undoped film row, not duplicated.

tanzilli2005
- PPLN/W1 "down-conversion efficiency greater than 1e-7" (p.6 Fig. 2 caption): definition not printed (per pump
  photon vs power); power_conversion_efficiency_pct would need a guessed definition. Not entered (registry gap).
- 15 nm spectral bandwidth of the down-converted light (p.2): frequency_converter has no bandwidth parameter, width
  definition not stated. Registry gap.
- PPLN/W2 acceptance: efficiency halves for +/- 1 nm of the single-photon wavelength (p.3), i.e. about 2 nm full
  width at half maximum: no frequency_converter bandwidth parameter. Registry gap.
- Qubit-transfer success probability about 5 % (p.3; abstract "greater than 5 %"): estimate from the 80 %/W value,
  0.7 W, an assumed "realistic 40 %" coupling for both inputs and the 712/1312 photon-energy ratio (photon-number
  probability). Not entered (assumed input, no matching parameter).
- Two-photon visibilities (net / raw 97.0 / 87.4 % before, 96.2 / 86.4 % after transfer), fidelity 98.5 %,
  coherence lengths, > 60 % coupling into visible single-mode fiber, 712 nm band-pass filter (10 nm, > 30 dB at
  1550 nm): system or setup values.
- Detectors (NEC Ge-APD, id Quantique id200 InGaAs APD with ~10 % / ~14 % efficiency and 3e-5 / 1e-5 per ns dark
  count probability; EG&G Si-APD), pump laser (Toptica DL100), reservoir laser (HP 8168A + Keopsys EDFA):
  measurement equipment, not rows.

## Fab / facility orgs

- delhaye2012: no fabrication statement (microrod cited to ref. 6); all authors NIST. Fab / facility empty.
- magden2017: "with the exception of the sputtered Al2O3:Er3+ gain medium, the laser was fabricated in a 300 mm
  CMOS foundry" (p.5): foundry not named -> fab empty; `process_name` left empty ("300 mm CMOS foundry" names no node
  or flow; wording in notes). Gain film deposited by the authors (first person, p.3) but authors at MIT RLE, Harvard,
  McMaster, Lockheed Martin and University at Albany CNSE -> no unambiguous own org. No missing org to report.
- tanzilli2005: "fabricated using the technique of soft proton exchange [23]" (p.7 Fig. 3 caption), passive, no org.
  Fab empty. No missing org to report.
- pasquariello2002: no rows.

## Judgment calls

- (a) delhaye2012 Q 4.1e8: unqualified Q -> q_loaded, author_estimate (no linewidth shown, delhaye2008 precedent);
  wavelength 1556 nm marked inferred (the "around 1556 nm" belongs to the pump laser in the same sentence).
- (b) delhaye2012 threshold ~500 uW: author_estimate (origin not stated), uW -> mW noted.
- (c) magden2017 on-chip threshold, slope and output: author_estimate with ref_plane on_chip (the coupling loss used
  for on-chip referencing is not described; purnawirman2017 / franken2025 precedent), although the paper says
  "measured".
- (d) magden2017 pump confinement factor entered at 976 nm (Fig. 4(b) panel label and pump diodes); the caption says
  980 nm. Noted on the row.
- (e) magden2017 film rows: optimum film only (waveguide_platform.other, bonneville2020 precedent); 633 / 829 nm
  losses read off Fig. 1(b) at 90 W, with the assumption (from the text) that the 90 W point is the optimum film.
- (f) tanzilli2005 PPLN/W2 80 %/W: author_estimate because "internal" needs a coupling-loss removal whose method is
  not stated (same logic as (c)); the paper prints it as measured with classical fields. Auditor may prefer measured.
- (g) tanzilli2005 pair centers 1312 / 1555 nm and generated 712.4 nm: author_estimate (design wording / origin not
  stated, no spectra shown).
- (h) Soft-proton-exchanged PPLN in a bulk crystal kept in scope as an integrated waveguide device (sundaram2025 /
  carpenter2020 precedents); platform `other`.

## Registry gaps (skipped value + locator + proposed definition)

- `pair_generation_efficiency` (frequency_converter): photon-pair (SPDC / SFWM) generation probability per pump photon
  or per unit pump power as printed; tanzilli2005 > 1e-7 (p.6 Fig. 2 caption, definition not printed).
- `bw_fwhm_nm` / `bw_3db_nm` for frequency_converter: spectral width of the generated light or phase-matching
  acceptance; tanzilli2005 15 nm down-converted bandwidth (p.2), PPLN/W2 efficiency halves at +/- 1 nm (p.3).
- `comb_spacing_instability` (laser.comb): fractional Allan deviation of the mode / repetition spacing at a gate time,
  free running vs locked in condition; delhaye2012 2.5e-8 / 1.2e-15 / 1e-12 at 1 s (p.4-5 Fig. 3(a)).
- `spacing_tuning_khz_per_mw` (laser.comb): mode-spacing change per mW of pump power; delhaye2012 -5.7 kHz/mW over
  about 1.5 MHz (p.6 Fig. 4).
- `gap_nm` for laser: segment gap 400 nm and grating gap 300 nm of the magden2017 DFB (p.6-7).
- `overlap_factor` (laser / amplifier): pump-signal intensity overlap in the gain medium; magden2017 0.903 (p.7).
