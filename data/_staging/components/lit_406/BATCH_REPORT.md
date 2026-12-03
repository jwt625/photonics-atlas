# lit_406 batch report

Distilled 2026-12-02. Papers: lit:wu2018c, lit:yang2015a, lit:song2016b, lit:kudelin2024. All four cached texts match
their source rows (page-1 titles checked); none is a correction or another paper. kudelin2024 is the arXiv v1 (main text
only; the Supplementary Information is not in the cached file). Values were checked against the page renders (song2016b
p.5, p.7, p.9; yang2015a p.3, p.8, p.9; wu2018c p.3 Table I).

Validation: `merge_component_staging.py data/_staging/components/lit_406 --dry-run` -> +21 components, +67 metrics,
0 errors (the three warnings are on unrelated merged rows: guo2024a, ni2025b, yang2018c).

| paper | components | metric rows |
|---|---|---|
| song2016b | 11 (5 design-only) | 29 |
| yang2015a | 4 | 21 |
| wu2018c | 2 | 5 |
| kudelin2024 | 4 | 12 |
| total | 21 | 67 |

## lit:song2016b (3D integrated hybrid silicon laser, Opt. Express 2016)

Rows: two SPECL lasers (`laser.ecl`, platform `other`): with ring filter + DBR (threshold 23 mA at 20 C, 2 mW coupled
into the Si waveguide at 100 mA, 0.5 mW / 1557.5 nm / SMSR > 30 dB at 48 mA) and DBR-only (1562.5 nm, 1.4 mW at
72.8 mA, SMSR 30 dB); Si DBR mirror (`reflector.bragg`, ~40 %, ~10 nm 3-dB), intracavity ring (`resonator.ring`, D400;
FSR ~19 nm, Q ~1000), Si waveguide (~2 dB/cm); RSOA-to-Si vertical coupler Design 1 (fabricated, simulated CE ~5 % read
off Fig. 5) and Designs 2-6 (`row_kind design`, simulated CE 13 / 32 % read off Fig. 5, 50 / ~75 / 85 % from the text).

Not entered and why:
- DBR / ring / waveguide values are "approximately" with no measurement described: entered as `author_estimate`
  (origin not stated), band C inferred from the lasing wavelengths. Ring bend loss "negligible" not entered.
- 2D-simulation tolerances (Fig. 4(c)(d): < 5 % CE drop for a 2 deg mirror-angle change at 1550 nm; ~1 um misalignment
  "does not significantly degrade"): no parameter for an angle tolerance in % CE; misalignment statement qualitative.
- Thermal impedance x length product (simulated generic structures): 3.7e-2 K m/W (InP on SiO2) vs 1.5e-2 K m/W (InP
  bonded on Si) (p.9): `thermal_resistance_k_per_w` is K/W and the structure length is not given; registry gap below.
- Flip-chip tool 1 um alignment accuracy, bonding 350 C / 20 N, InP chip size 1.5 x 1.0 mm2 (process / setup).
- IV curves (Fig. 7) have no printed numbers.

Fab / facility: Si chip "fabricated at the Interuniversity Microelectronics Centre (IMEC) from 200-mm SOI wafers"
(p.7) -> `org_imec` on the DBR, ring and waveguide rows only (Contract v7 per-component fab), process_name
"IMEC 200-mm SOI, poly-Si overlay" (printed wording). Lasers and RSOA-grating couplers: fab empty (RSOA "were
fabricated with an etched-facet process [27]", passive, no org; bonding passive; the acknowledgment thanks three
non-author persons for RSOA fabrication with no affiliation, so D84b does not apply). No facility statement.

Judgment calls:
1. One `chip_chip_coupler.other` row per Table 1 design (Designs 2-6 `design`, Design 1 `fabricated` with only a
   simulated value, D80e). Designs 2 and 3 have figure-only values (simulated curve reads, D454).
2. The 2 mW "coupled in the silicon waveguide" is entered `measured`, `ref_plane on_chip`; the referral method is not
   described (Ge PDs were used "primarily for calibrating fiber coupling loss", p.7). Fig. 8(b) knee reads ~25 mA vs
   the printed 23 mA threshold (printed value kept, noted).
3. The 0.5 mW / 1.4 mW powers have no stated reference plane: `ref_plane unspecified`.
4. Journal extension of the authors' ECOC 2015 paper (ref. [22]); no value is attributed to it (D408 kept).

## lit:yang2015a (Phase coherence length in silicon photonic platform, Opt. Express 2015)

Rows: strip (500 x 220 nm, `soi_strip`) and rib (500 nm, 50 nm slab, `soi_rib`) waveguides: cutback loss 4.8 / 5.2 dB/cm
at ~1550 nm (one die, Fig. 5), group index 4.2 / 4.0 `derived` (Eq. (6) from measured resonance wavelength and FSR) and
4.2 / 3.9 `simulated`, cross-section geometry (BOX 3 um, top Si 220 nm, cladding 2 um from the Fig. 1 label); two
unbalanced MZI test-structure rows (dL 144 um): FSR 3.92 / 4.20 nm (mean) and peak-resonance spread +/-0.71 / +/-0.96 nm
across the wafer.

Not entered and why:
- Phase coherence length (headline result): strip 4.17 +/- 0.42 mm, rib 1.61 +/- 0.12 mm (p.7, Fig. 4); simulated rib
  ~1.8 mm (Monte Carlo, p.8): no parameter (registry gap below). Recorded in component notes.
- Effective-index sensitivities C_t, C_w, C_alpha, C_s (Table 1, simulated) and dneff/dlambda k (p.6): no parameter.
- Section 4 examples (0.69 / 0.71 rad, 4.47 rad, 3.7 fs, 5.4 V) use cited data or are model calculations, not device
  measurements; sidewall / surface roughness and slab variations are cited (refs. [14], [23], [28]).
- Five dL groups (50, 144, 444, 744, 1044 um): only the dL = 144 um sets have stated FSR / wavelength statistics.

Fab / facility: "the MZIs were fabricated by BAE Systems [26] through an MPW passive run with 248 nm lithography"
(p.6) -> `org_bae_systems` on all rows; process_name "MPW passive run, 248 nm lithography" (printed). SOITEC wafer in
notes (supplier, D428). No facility.

Judgment calls:
5. The MZI test structures are classed `wdm.cascaded_mzi` (single stage, `test_structure true`) because it is the only
   class that carries `fsr_nm` and `wavelength_spread_nm` for an interferometer; they are not WDM filters (D400 analogue
   for rings would argue against). Alternative: drop the two rows and record the values as a registry gap.
6. "+/-" on loss, FSR and wavelength is undefined in the paper: FSR entered as `statistic mean`, the wavelength +/- as
   `wavelength_spread_nm` with "definition not stated" in condition; loss +/- (regression uncertainty) in notes.

## lit:wu2018c (RF Photonics: An Optical Microcombs' Perspective, IEEE JSTQE 2018, invited review)

Rows: only the Table I row marked "This paper": Hydex micro-ring (`resonator.ring`, Q 1.5e6 as `q_loaded`
author_estimate, FSR ~49 GHz) and its Kerr comb (`laser.comb`, ~49 GHz spacing, 1500-1600 nm window -> span 100 nm
`derived`, 81 comb lines used as TTDL channels, Fig. 6(c)); platform `glass` (ferrera2021 precedent).

Not entered and why: all other Table I rows and every figure "Adapted from" refs. [38], [139], [40], [39], [158] are
cited (rule 3); the ~200 GHz Hydex ring comb (Fig. 6(b), Fig. 10) is the authors' earlier device (Fig. 10 adapted from
ref. [39], D259); TTDL delay steps, RF filter / Hilbert / differentiator figures of merit (RMSE, 3-dB RF bandwidths,
tap coefficients) are system-level RF results, not component metrics. Fab: no fabrication statement (fab empty).

Judgment calls:
7. The 49 GHz device: the same micro-comb TTDL is the subject of the authors' Photon. Res. 2018 paper (ref. [182],
   published after this review), but the review cites [182] only for comb-line power variations (p.15) and Table I
   labels the device "This paper"; kept under D408 (no value sentence or figure attributes it to [182]). Auditor may
   rule otherwise (D259 forthcoming-paper clause).
8. Q has no wavelength: `wavelength_nm` 1500-1600 (Table I comb window), `wavelength_inferred true`.

## lit:kudelin2024 (Photonic chip-based low-noise microwave oscillator, Nature 2024; arXiv v1 cached)

Rows: Si3N4 spiral resonator (`resonator.other`, FSR 135 MHz author_estimate, length 1.41 m); SIL lasers (`laser.sil`,
1557.3 / 1562.5 nm); dark-soliton comb (`laser.comb`, ~20 GHz repetition rate, span "nearly 10 nm" (p.2) and "6 nm"
(Fig. 2 caption), ~30 % pump-to-comb efficiency at ~100 mW pump, phase noise -96 dBc/Hz at 100 Hz and -135 dBc/Hz at
10 kHz on the 20 GHz carrier under 2P-OFD lock, -145 dBc/Hz minimum at 40 kHz scaled to 10 GHz `derived`); MUTC
photodiode (`photodetector.other`, -10 dBm at 20 GHz, 5 mA).

Not entered and why:
- Spiral Q: "The intrinsic and loaded Q factors of the two spiral resonators are 164 and 126 million, respectively,
  enabling phase noise of -85 dBc/Hz at 10 kHz offset [14]" (p.3-4): the sentence carries ref. [14] and does not say
  the Q values were measured here; not entered (rule 3 / D159), recorded in notes. Auditor may rule them in (q_intrinsic
  author_estimate per D403, q_loaded).
- SIL noise reductions (40 dB, up to 60 dB) cite refs. [14, 15, 16]; > 50 dB free-running vs locked improvement and
  ~40 dB AM-PM rejection are relative values with no parameter; division factor 32 and the f_IF lock are system terms.
- Miniature F-P reference cavity (ULE glass, 6.3 mm long, 1 m mirror ROC, finesse ~900,000, Q ~5e9, < 9 cm3, p.3):
  not entered: a bulk free-space reference cavity of rigidly held glass mirrors is outside the D411 scope (not chip-scale,
  not a fiber-coupled passive part). Auditor ruling requested (resonator.other, finesse 900000 approx, p.3).
- Fig. 5 single-chip concept, inverse-designed polarization-splitting grating and micro-fabricated mirrors: future work
  / Supplement (not cached).
- EDFA output powers (~30 mW, 60 mW) and the +3 dBm amplified microwave: setup items (rule 13).

Fab / facility: Si3N4 coupled-ring microresonator "fabricated at a CMOS foundry" (p.4), foundry not named: fab and
process_name empty (no node or flow printed). Spiral, DFBs, MUTC: no fabrication statement. No facility statement.

Judgment calls:
9. Two comb-span values conflict (p.2 "nearly 10 nm" vs Fig. 2 caption "6 nm"): both kept as printed with cross-notes
   (D417).
10. Locked phase noise entered on the comb row (li2012 precedent): it is the photodetected repetition-rate carrier of
    this comb under 2P-OFD lock to the SIL / F-P references; the scaled 10 GHz values -102 / -141 dBc/Hz are not
    entered twice (only the -145 dBc/Hz minimum, which has no printed 20 GHz form).
11. Platform: comb and spiral `sin` (Si3N4 printed); MUTC platform empty (material not stated, D422); SIL `other`
    (hybrid DFB + Si3N4).

## Missing fab / facility orgs

None: every named fabricator is in the registry (`org_imec`, `org_bae_systems`). Unnamed: kudelin2024 "a CMOS foundry"
(p.4).

## Registry gaps (skipped value, locator, proposed definition)

1. `phase_coherence_length_mm` (waveguide_platform): yang2015a strip 4.17 +/- 0.42 mm, rib 1.61 +/- 0.12 mm (p.7,
   Fig. 4(b)(d)); "waveguide length L_coh at which the fabrication-induced random phase reaches <exp(i dphi)> = e^-1,
   i.e. phase standard deviation sqrt(2L/L_coh); extraction method (MZI cross-wafer regression), scale (die / wafer) in
   condition".
2. `neff_sensitivity_per_nm` (waveguide_platform): yang2015a Table 1 C_t 3.7e-3 / 3.2e-3, C_w 1.6e-3 / 1.2e-3,
   C_s 1.4e-3 per nm (p.4, simulated); "change of effective index per nm change of the stated dimension (thickness,
   width, slab), dimension in condition".
3. `thermal_impedance_length_k_m_per_w` (laser): song2016b 3.7e-2 / 1.5e-2 K m/W (p.9, simulated); "thermal impedance
   multiplied by the active-region length (K m/W) as stated".
4. `period_nm` / `fill_factor` for `chip_chip_coupler`: song2016b Designs 3, 4, 6 grating periods 635 / 615 /
   548-604 nm and fill factors 0.6 / 0.5 / 0.08-0.37 (p.5 Fig. 4 caption, p.6) for grating-coupler based die-to-die
   interfaces (kept in core_material).
5. `wavelength_spread_nm` / `fsr_nm` for interferometric test structures outside `wdm` (see judgment call 5).
