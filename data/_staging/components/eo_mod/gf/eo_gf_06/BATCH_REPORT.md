# eo_gf_06 batch report (DevLog-021 re-ingestion), 2026-12-02

Papers: bao2026b, falcone2026, gaier2025, gui2022, liu2025c, oe2026, shabaninezhad2025, wang2022a, weigel2018, xue2026.
Patch: `patch.yaml` (built by a scratchpad helper). Totals: 54 metrics added, 61 metrics changed, 0 deleted; 9 component
rows changed (fab / facility / process), 0 components added or deleted; 0 attribute ops. Pending values: 4 / 4 resolved.
Basis conflicts: 1 / 1 resolved (kept measured). Check: `eo_gf_check.py ... --papers <10 ids>` 0 errors; second patch
run 0 changes. No supplement is cached for any paper of the batch.

## Per paper

| paper | metrics added | metrics changed | components changed | pending |
|---|---|---|---|---|
| bao2026b | 4 | 4 | 0 | - |
| falcone2026 | 4 | 7 | 2 | - |
| gaier2025 | 6 | 2 | 2 | 2 / 2 resolved |
| gui2022 | 5 | 10 | 0 | - |
| liu2025c | 2 | 4 | 1 | - |
| oe2026 | 3 | 4 | 0 | - |
| shabaninezhad2025 | 13 | 9 | 0 | - |
| wang2022a | 0 | 3 | 1 | - |
| weigel2018 | 4 | 9 | 1 | - |
| xue2026 | 13 | 9 | 2 | 2 / 2 resolved |

### bao2026b (OFC 2026 W2A.12, microdisk array)
- Added: TDECQ 2.68-3.24 dB range over 16 channels (p.1, p.3 Fig. 3); Q 3200-3700 range over the array (p.2); radius
  4.1 um and disk-bus gap 180 nm (design, p.2).
- Changed: bias -2 V on the bandwidth and capacitance rows (p.2); capacitance 8 fF derived -> measured (authors' own S11,
  standard fit, Contract v4); 256 Gb/s PAM4 conditions; width 380 nm measured -> design_target.
- Not entered: 4 Tb/s aggregate (data_rate def excludes aggregates); 128 GBd (arithmetic, not printed); 14 fF racetrack
  comparison; -8 dBm per-channel output before the PDFA (no modulator parameter, see gaps). Tuning efficiency -25 pm/V
  kept derived (sign convention differs from the printed 25 pm/V). No fab / facility statement.

### falcone2026 (sol-gel BTO)
- Components: fab `org_eth_zurich` (p.9 contributions: three named authors fabricated the devices, all authors ETH
  Zurich), facilities ScopeM / BRNC / FIRST (p.9 acknowledgments), process "soft nanoimprint lithography (SNIL)", same
  as the merged side GC row.
- Added: imprinted waveguide height 350 nm, waveguide length set 100-2000 um (both rows, p.6).
- Changed: 1550 nm stated for VpiL (p.6, p.9); propagation loss derived -> measured (fit of own length series, quoted
  "estimated"); electrode gap 9.7 um measured -> design_target (no measurement stated); r_eff 20 pm/V derived ->
  author_estimate (rests on FEM overlap and a cited permittivity, ref. 41).
- Not entered: 360 Vpp triangular drive (no data result); film index / porosity / grain size (material); poling field
  (gap, below).

### gaier2025 (wireless mmWave TFLN phase modulators)
- Components: fab `org_harvard_university` on both rows (p.20 contributions, same ruling as the merged side rows).
- Pending resolved: prop_loss_db_per_cm 10 for -a and -b: located at p.5 (1 dB/mm, "measured optical loss"), entered
  derived (unit conversion), 1550 nm TE stated.
- Added: rf_loss_db_per_cm 32 (110 GHz, -a) and 39 (270 GHz, -b), n_rf 2.28 / 2.24, read off the "Exp." curves of
  Fig. 3(e),(f) (p.8), extracted_from_figure with reading uncertainty; the curves are the authors' fit to measured
  forward / backward sideband ratios (p.14).
- Changed: VpiL 3.4 / 3.65 V cm derived -> author_estimate (the on-chip power rests on the Eq. 1 coupling-efficiency
  model and an unstated Z_TL), 1550 nm stated, band in condition.
- Not entered: sideband ratio per mW, coupling efficiency, reflection coefficient, mmWave-cavity Q, comb slope / span,
  g0 (gaps, below); IF detection flatness 10 MHz-6 GHz (not an EO response, EO ruling kept).

### gui2022 (ITO plasmonic MZI, design study)
- Added: delta_neff 0.1516 (p.6, simulated; note: 2 pi dn L / lambda with 4.7 um gives about 0.92 pi, not the stated
  0.33 pi, the paper does not reconcile); 15 nm Al2O3 gating oxide (buffer_oxide_um) and 220 nm Si height on both rows.
- Changed: 1550 nm stated for all simulated performance rows (p.3-4 captions); ER conditions (ON -3.5 V / OFF +3.5 V,
  splitter ratio).
- Not entered: SI pi-shift splitting-ratio variants (generic assumed alpha L, no device length) and the SI photonic-mode
  design (only "anticipated" 108 GHz, no length / ER / IL); 25 ohm resistance; 25 % / 10 % transmission difference;
  footprint.

### liu2025c (LN vertical-cavity free-space modulator)
- Component: fab and facility `org_nanofabrication_platform_of_nankai_university` (p.4 acknowledgment: thanked "for
  fabricating samples"; question 1).
- Added: extinction_db 2.44 dB derived from the stated modulation depth M = 43 % at 787 nm, +-50 V (10 log10(1/(1-M)),
  p.1, p.4; question 4); linewidth about 1300 pm (Fano fit FWHM 1.3 nm, p.4).
- Changed: film 1 um (purchased NANOLN film), electrode gap 10 um and Au thickness 50 nm measured -> design_target;
  bandwidth method eo_s21 -> unspecified (delayed sampling at multiples of 50 kHz with a lock-in, amplifier-limited).
- Not entered: GHz-regime intrinsic bandwidth (Supporting Information VNA, not cached); peak transmission.

### oe2026 (OFC 2026 Tu3J.4, differential tandem-EAM EML)
- Added: dynamic ER 5.2 dB, TDECQ 1.28 dB (SER 9.6e-3), OMA 8.6 dBm at 113.4375 GBd PAM4, 2.0 Vpp differential (p.3).
- Changed: wavelength 1311.1 nm stated (lasing wavelength at the same 55 C / 100 mA condition, p.2); bias -1.7 V on
  the bandwidth row; ER 0 to -3 V condition; PAM4 conditions.
- Not entered: return loss and CMRR (gaps). Fab empty: all authors at Sumitomo Electric Device Innovations, passive
  "fabricated" with no org (D80b, D1012 gong2026).

### shabaninezhad2025 (ITO plasmonic taper EAM, design study)
- Added (each of 3 rows): CDD-model ER_max (6.8 / 3.9 / 3.1 dB at 2.0 / 1.9 / 1.6 V, Table 1 p.17) as a second
  simulated extinction row; minimum MIM gap as slot_width_nm (340 / 400 / 415 nm); Si height 300 nm; 3.6 nm Al2O3 gate
  oxide. Row -a: delta_neff 0.155 (Re part at the ENZ voltage, SPC; reference state not stated beside the number).
- Changed: 1550 nm stated; TM polarization; IL at flat band (-0.26 V); ER on / off voltages; RC-estimate condition.
- Not entered: 8.1 fF/um capacitance per length and 3.35 ohm um resistance (no per-length parameters); Im(neff)
  change 0.19; back reflection; ENZ voltages.

### wang2022a (TFLN DP-IQ)
- Component: facilities CMFC of WNLO and CNCD (p.4 "facility support"), as on the merged PRC row; fab empty (passive
  sentence, no org).
- Changed: 136 GBd / 1.6 Tb/s conditions (DP-PS-256QAM, 2 km SSMF, BER below 2e-2 at 36 dB OSNR, 15 % FEC and 3.5 %
  pilot overheads); ER condition.
- Not entered: S11 below -14 dB (gap).

### weigel2018 (bonded TFLN on Si photonics)
- Component: facility `org_san_diego_nanotechnology_infrastructure` (p.16 Funding, as on the merged side rows); Si
  foundry not named (fab empty).
- Basis conflict m4 (fiber-to-fiber 13.6 dB, evidence measured vs row derived): kept measured, the paper prints the
  measured total (p.6).
- Changed: m3 on-chip 7.6 dB derived -> author_estimate (printed by the authors, rests on about 3 dB per edge with no
  stated origin) and scope device_total -> de_embedded; 1560 nm stated for VpiL, ER (Fig. 3(a) caption p.18) and the
  sideband bandwidth (p.9); RF loss 7.7 dB/cm and n_m 2.25 derived -> measured (power-law fits to own S-parameters);
  electrode thickness 1.6 um measured -> design_target; length note (design, not measured).
- Added: Z_c 53.4-55.1 ohm over dc-110 GHz (p.7); Si thickness 150 nm (core_thickness_nm, D1013); phase-shifter Si
  width 320 nm; 50 nm SiO2 top buffer (p.17).
- Not entered: calculated intrinsic loss 2.9 dB and simulated 0.4 dB electrode-line loss (estimates); n_m - n_o 0.07.

### xue2026 (CLTW TFLN MZM on 12 um SiO2)
- Components: fab and facility `org_center_for_advanced_electronic_materials_and_devices` (p.3: fabrication carried
  out at AEMD, Shanghai Jiao Tong University; question 1).
- Pending resolved: slab_thickness_nm 100 for -a and -b, derived from 360 nm film and 260 nm etch (both p.3).
- Added: sidewall 60 deg as printed (p.3, reference plane not stated) and simulated VpiL 1.20 V cm (p.6) on both rows;
  -b: dynamic ER 7.14 / 4.42 dB (OOK 80 / 112 Gb/s), 5.05 / 5.09 dB (PAM-4 40 / 50 GBd); 100 Gb/s and 50 GBd PAM-4;
  80 Gb/s PAM-4 with the HD-FEC criterion above -17 dBm (p.9, Fig. 6(f)).
- Changed: 1550 nm stated for Vpi, VpiL, ER and F-P loss (p.6); OOK conditions.
- Not entered: KP4 claim for 64 Gb/s OOK and 80 Gb/s PAM-4 (contradicted by Fig. 6(f), EO audit); extrapolated
  >120 GHz (D435); EE S21 3-dB / 6-dB values and microwave loss coefficients (gaps).

## Registry gaps (value, locator, proposed parameter)

1. `channel_spacing_nm` / `channel_spacing_ghz` not allowed for modulator: bao2026b 1.14 nm (200 GHz), p.2. Proposal:
   extend both to `modulator` (array spacing after tuning).
2. Optical output power of a modulator / transmitter channel: bao2026b -8 dBm per channel before the PDFA, p.3.
   Proposal: extend `output_power_dbm` to `modulator` (ref_plane in condition).
3. `poling_field_kv_per_cm` (kV/cm): falcone2026 65 kV/cm (700 C) and about 190 kV/cm (800 C), p.6. Definition: DC
   poling field applied before operation of a ferroelectric modulator.
4. `modulation_depth_pct` (%): liu2025c 43 % at 787 nm, +-50 V, p.1 / p.4. Definition: 1 - Tmin/Tmax as stated
   (entered meanwhile as derived extinction_db 2.44 dB).
5. `sideband_ratio_per_mw` (1/mW): gaier2025 1e-4 /mW (configuration A), 3e-5 /mW (B), p.7. Definition: optical
   sideband-to-carrier ratio per mW of incident mmWave power.
6. `antenna_coupling_efficiency_pct`: gaier2025 1-8 % (WR9.0), 2-6 % (WR2.8), p.7, Fig. 2(h),(i) (model-estimated).
7. `rf_reflection_coefficient` (linear): gaier2025 about 0.69 near 110 GHz, 0.61 near 270 GHz, p.9.
8. EO comb / transducer figures: gaier2025 comb slope 0.05 dB/GHz, span about 2 THz (p.11-12), g0 4.98 +- 0.53 kHz
   (123.2 GHz) and 9.93 +- 1.33 kHz (307.9 GHz) (p.12), mmWave-cavity loaded Q about 6 / 12, intrinsic about 8 / 16
   (p.12). Proposal: `g0_khz`, `comb_span_thz`, `comb_slope_db_per_ghz` for `modulator.cavity` / `resonator`.
9. Electrical return loss / S11 of the drive line: oe2026 differential return loss below -10 dB to 60 GHz (p.2);
   wang2022a S11 below -14 dB (p.3); xue2026 S11 below -21 dB (p.6). Proposal: `rf_return_loss_db` (positive dB, span in
   condition) for `modulator`.
10. `cmrr_db`: oe2026 above 15 dB to 60 GHz (p.2), common-mode rejection of a differential drive.
11. `rf_loss_coeff_db_per_cm_sqrt_ghz`: xue2026 0.74 (CLTW) vs 1.05 (CPW) dB cm^-1 GHz^-1/2, p.7 Fig. 4(d).
12. Electrode electrical bandwidth: xue2026 EE S21 3 dB about 35 GHz, 6 dB beyond 67 GHz (Fig. 4(a) caption p.8).
    Proposal: `ee_bw3db_ghz` / `ee_bw6db_ghz`.
13. Per-length capacitance / resistance: shabaninezhad2025 8.1 fF/um, 3.35 ohm um (p.15). Proposal:
    `capacitance_ff_per_um`, `series_resistance_ohm_um`.

## Missing orgs

None: every fab / facility org named in the batch is in `organizations.csv` (ETH Zurich, ScopeM, BRNC, FIRST, Harvard
University, Nanofabrication Platform of Nankai University, CMFC, CNCD, SDNI, AEMD).

## Coordinator questions

1. Facility named as the place of fabrication (liu2025c: Nanofabrication Platform of Nankai University "for fabricating
   samples", p.4; xue2026: "carried out at" AEMD, p.3): I set the facility org as both fab and facility (D448 wording).
   The lit precedent baumgartner2020 has BRNC as fab with facility empty. Recommendation: keep both (D448) unless the
   coordinator prefers the baumgartner2020 form; apply one form batch-wide.
2. Attribute basis corrections cannot be expressed idempotently: `patch_component_staging.py` keys attributes by
   (component, attribute, value), so delete + add of the same value with a new basis re-applies on the second run.
   Wanted: liu2025c crystal_cut, electrode_metal, substrate, waveguide_orientation and weigel2018 crystal_cut,
   electrode_metal basis measured -> design_target (purchased film / stated process facts, D402). Recommendation: add an
   `attributes:` set-op keyed by (component, attribute, value) to the patch script, or a coordinator sweep.
3. gaier2025 mmWave EO comb (racetrack with an antenna-fed line): device-level EO results (comb slope, span, g0) but none
   of the listed modulator result types. Recommendation: no modulator.cavity row (D1012 holzgrafe2020 precedent); keep
   the merged resonator.ring side row; gap 8.
4. liu2025c headline result is a modulation depth (43 %); entered as derived extinction_db 2.44 dB. Recommendation:
   keep, and add `modulation_depth_pct` (gap 4) at the next registry round.
5. gaier2025 RF loss / index read off the fitted "Exp." curves of Fig. 3(e),(f) at 110 / 270 GHz (inside the data
   range, D435 not triggered). Recommendation: keep as extracted_from_figure.

## Judgment calls

- Wavelength made "stated" (wavelength_inferred cleared) only where the paper gives the wavelength for that
  measurement or design (bao2026b kept inferred; oe2026 uses the lasing wavelength at the same condition).
- Basis changes beyond basis_conflicts.csv: VpiL of gaier2025 and r_eff of falcone2026 -> author_estimate (model / cited
  inputs); fits of own data -> measured (falcone2026 loss, bao2026b capacitance, weigel2018 RF loss and index).
- Geometry rows: every stated dimension without a stated measurement is design_target (liu2025c, falcone2026 gap,
  weigel2018 electrode thickness, bao2026b width).
- gui2022 / shabaninezhad2025: gate oxides entered as buffer_oxide_um with the layer named in notes.
