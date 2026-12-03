# eo_gf_11 batch report (DevLog-021 re-ingestion, 2026-12-02)

Papers (10): akazawa2026, anderson2025, didier2026, kholeif2026, liu2025b, schwarzenberger2023, shen2026, sia2022,
taghavi2026, taghavi2026a. Whole text.md read for each; figure renders checked for didier2026 (Fig. 3, Fig. 4),
liu2025b (Fig. 4, Fig. 5), sia2022 (Fig. 4), taghavi2026 (Fig. 2, Fig. 3). Page-1 titles match the source rows.

Check: `eo_gf_check.py patch.yaml --papers <10 ids>`: run 1 324 changes, run 2 0 changes, 0 errors.
Totals: 11 component field changes, 116 metric changes, 53 metrics added, 1 component added (9 attributes),
0 deleted. pending.csv: no rows for these papers. Rows with no performance metric: none in this batch.

## Per paper

| paper | comp changed | comp added | metrics changed | metrics added | notes |
|---|---|---|---|---|---|
| akazawa2026 | 1 | 0 | 2 | 1 | fab / facility set; Vpi basis; length basis; carrier excess loss 0.20 dB/pi |
| anderson2025 | 0 | 0 | 0 | 0 | material-only (bulk SrTiO3 chips in a fiber MZI, r33 / d33); bulk crystal parts out of scope (D411); nothing entered |
| didier2026 | 8 | 1 | 60 | 7 | fab ETH Zurich + 3 facilities on all rows; 2 basis conflicts resolved; geometry basis; stated wavelengths; new 0.9 um / G 15.6 um sibling |
| kholeif2026 | 0 | 0 | 10 | 13 | data results per format (PAM4 60 GBd, PAM8 20 / 40 GBd), energies, NDR; wavelength 1560 nm for data rows; Q basis; geometry |
| liu2025b | 0 | 0 | 15 | 6 | wafer maps (Vpi, bandwidth), TDECQ, group index, buffer oxide, width; geometry basis; stated 1550 nm |
| schwarzenberger2023 | 0 | 0 | 6 | 10 | VpiL 0.19 V cm (from 1.9 V mm), slot width, rail height, OOK / PAM4 results after aging |
| shen2026 | 0 | 0 | 8 | 2 | 100 Gb/s NRZ, TDECQ 0.04 dB; VpiL basis measured; geometry basis; 1064 nm stated |
| sia2022 | 0 | 0 | 10 | 5 | bias_v per row, ER / FSR at 0 V, stated 1970 nm, gap 200 nm, VpiL 1.25 V cm at 8 V |
| taghavi2026 | 2 | 0 | 5 | 9 | fab AMF; DC tuning 150 pm/V; slow-response f-6dB 119 kHz; FWHM; f-3dB 2.1 GHz; radius, core thickness |
| taghavi2026a | 0 | 0 | 0 | 0 | OFC summary of the same 40 um FN-LC ring as taghavi2026 with identical values (EO papers.csv note); Fig. 2(d) 102 Gb/s eye is from refs. 6-7 (D259); nothing entered |

### akazawa2026
- Fab `org_the_university_of_tokyo` (p.8 author contributions: T.A. performed the III-V integration), facility
  `org_takeda_sentanchi_super_cleanroom` (p.8 "part of this work was conducted at"); same as the merged taper row.
  Staff thanks for fabrication support (p.8) not entered. 300 mm SOI waveguide maker not stated.
- m1 Vpi 2.2 V: derived -> author_estimate (p.4 prints it with no stated origin). m5 length 600 um: derived ->
  design_target (p.4 prints 600 um).
- Added insertion_loss_db 0.20 dB scope on_chip_excess (carrier-induced excess loss at pi, p.1 / p.3).
- Not entered: Vpi "approximately" 2.3 V (p.5, duplicate of m1); projected 0.22 dB section loss (p.3 / p.7,
  projection for a device not made); 1.1 mm MZI with > 2 pi tuning (p.3 Fig. 2(e): phase_shift_pi not allowed for
  modulator, so the sibling would have no metric); rise / fall 555 / 417 ps, static power 28.9 fW/pi (circuit median
  21.8 fW), switching energy 15.3 pJ/pi, leakage 13.3 fA (registry gaps below); EOT 19.2 nm (TEM, p.3; no parameter).

### didier2026
- Fab `org_eth_zurich` (p.8 author contributions: P.J. fabricated the modulator) and facilities ScopeM, BRNC, FIRST
  (p.8 acknowledgements: support for the fabrication and characterization) on all 8 rows; IBM Ruschlikon named there
  not entered (BRNC owner, D82c). LNOS wafer supplier NGK Insulator (p.6) in notes.
- Basis conflicts (basis_conflicts.csv): mod_a-m4 (at most 4 dB at 4 um) and mod_e-m2 (at most 5 dB at 4.3 um):
  evidence `derived` vs row `measured`. Resolved `measured` (the authors remove the coupling with the intercept of
  their own cutback, p.4; standard extraction of own data), scope device_total -> de_embedded, method cutback.
- Geometry basis -> design_target on all rows: film thickness (purchased wafer, D402), top width and etch depth
  (design w_ridge / h_ridge, p.7), sidewall about 65 deg (eo_gf precedent), 0.9 um gold, electrode gap. Methods p.7
  also says "dry etched to a depth of 1 um", conflicting with the per-film 400 / 920 nm (p.2); noted on the etch rows.
- g-m1 (18.4 V cm) and h-m1 (31.4 V cm): derived -> measured (the paper prints its own experimental values, p.3).
- Stated wavelengths (4.0 / 4.3 / 4.5 um) cleared of the inferred flag on 17 performance rows; 10 Gb/s condition
  with the eye label BER 10^-4.3.
- h: electrode_gap_um 13.2 added. New sibling `cmp_didier2026_mod_tf09_g15p6` (0.9 um film, gap 15.6 um named p.3):
  VpiL about 36 V cm extracted from the Fig. 3(c) experimental marker plus geometry.
- Not entered: Fig. 3(c) experimental VpiL / loss of the 1.5 um-film gaps between 6.5 and 12 um (gaps not named in
  the text); mod_b roll-off at 20 GHz (normalized trace starts about +2.5 dB, reference ambiguous); modulated output
  power 350 uW / 150 uW, 70 GHz comb at 7 GHz drive (registry gaps); the InAs/InAsSb photodetector of the setup
  (rule 13, measurement equipment).

### kholeif2026
- m2 / m4-m8: data experiment at "around 1560 nm" (p.2 Sec. 3) -> wavelength 1560, stated (was 1563.1 inferred).
- m7 NDR 152 Gb/s: derived -> measured (authors' NDR from their measured NGMI; eo_gf_02 / 06 precedent).
- m8 energy 12.8 aJ/bit: derived -> author_estimate (W_bit uses C_dev = 18 fF estimated from literature, p.3). New
  energy rows (60.5 and 25 aJ/bit) also author_estimate. See question 4.
- m10 Q 12 900: derived -> measured (Lorentzian fit of own data, D80a). m11 length 86 um and m12 rail width 160 nm:
  -> design_target; m12 condition "rib (top) width" corrected to slot rail width.
- Added: gap_nm 220 (directional coupler); PAM4 60 GBd / 120 Gb/s / 140 mVpp (HD-FEC); PAM8 20 GBd / 60 Gb/s /
  110 mVpp (HD-FEC); PAM8 40 GBd / 120 Gb/s / 100 mVpp (BER 2.4e-2); NDR 100.1 Gb/s; energies 60.5 and 25 aJ/bit.
- Not entered: FSR 279.5 GHz and shifting efficiency 25.5 GHz/V (registry gaps); round-trip loss 0.86 dB and
  kappa 0.379 (no parameter); AIR 164.5 / 106.5 Gb/s (in conditions only); projected 5.7 dB with edge couplers.
- Fab: base structure from an unnamed commercial SiP foundry (p.2); empty.

### liu2025b
- 1550 nm stated (p.4) for Vpi, VpiL, EO response, roll-off and cutback rows.
- Geometry basis -> design_target (360 nm purchased film, 180 nm rib / slab, g, Wsig, 1 um gold, 2.5 um BOX).
- Added: v_pi_v 2.43-3.6 V and bw3db_ghz 72-110 GHz wafer maps (12 printed per-chip labels of Fig. 5; 110 GHz labels
  are the LCA span limit); group_index 2.23-2.25 (author_estimate, origin not stated); buffer_oxide_um 1 (SiO2
  between LN and Au in the stated stack); width_nm 2500 (process-text top width of the LN waveguides, note that it
  is not stated per modulator arm); mod_b tdecq_db 3.14 dB.
- mod_b conditions: IL condition rewritten (the 10 dBm laser belongs to the data test); eye ER and symbol rate with
  format and equalizer.
- Not entered: 380 Gb/s (not printed), simulated electrode S21 drop, yield 6 of 12, Table 1 other-work values.
- Fab: empty; see question 1.

### schwarzenberger2023
- Added mod_a vpi_l_v_cm 0.19 (printed 1.9 V mm at 1550 nm, unit conversion, derived; frequency not stated).
- r33 row: 1550 nm stated. Rail-width rows: condition corrected to slot rail width.
- Added slot_width_nm 180 and core_thickness_nm 220 (rail height) on both rows (design_target).
- mod_b (after 2256 h at 120 C): PAM4 80 GBd / 160 Gb/s (HD-FEC), OOK 100 Gb/s (HD-FEC, 2.8 Vpp nominal), OOK 80 GBd
  (HD-FEC) with 0.9 Vpp nominal; conditions of the converted 100 GBd rows made explicit.
- Not entered: absolute Vpi after aging (only normalized factors 1.27 / 1.30, Fig. 1(c); identity with the as-poled
  device not stated); 85 C / 6000 h stability (registry gap).

### shen2026
- 1064 nm stated (Fig. 3 caption) for Vpi, VpiL, bandwidth, data rows. m2 VpiL: derived -> measured (authors extract
  it from their measured modulation depth). Geometry (360 nm film, 180 nm etch, about 62 deg, 0.9 um Au) ->
  design_target.
- Added data_rate_gbps 100 (NRZ, SNR 14.61 dB) and tdecq_db 0.04 (160 Gb/s PAM4, post-FFE). Symbol rates not printed.
- Fab: empty (bonding and fabrication passive; "Nexus's optical bridge methodology" names a method, not a fab).

### sia2022
- bias_v set on VpiL and bandwidth rows (-1 / -3 / -5 / -7 V, repo reverse-bias sign); ER 21.5 dB and FSR 7.7 nm at
  bias 0 V; ER condition corrected to a resonance dip (Fig. 4(a)). Lambda about 1970 nm stated (p.3-4): inferred flag
  cleared.
- Added gap_nm 200 (racetrack-to-arm gap) on all four rows; vpi_l_v_cm 1.25 at Vbias 8 V on the 7 V row (see
  question 6).
- Not entered: SFDR 75 / 91 / 95 / 82 dB Hz^(2/3) (registry gap); "rib height 0.09 um" (ambiguous between etch depth
  and slab); MMI and grating-coupler geometry (no performance).
- Fab: "our developed platform ... available commercially" (p.2), no org named; empty.

### taghavi2026
- Fab `org_amf` on both rows (p.4: DUV lithography at Advanced Micro Foundry on standard SOI); FN-LC coating by the
  authors noted (see question 3).
- mod_a: ER, IL, Q at 1534.5 nm (Fig. 3(c) axis); VpiL basis -> derived (printed 3.33 V mm, unit conversion, D256).
  Added tuning_efficiency_pm_per_v about 150 (p.5, p.7, Fig. 3(e); caption 250 pm/V conflict noted), linewidth_pm
  about 150 (Fig. 3(c) label), bw6db_ghz 0.000119 (slow birefringence response, p.6, Fig. 4(e)).
- mod_b: bw6db condition (reference = fast-response plateau, sweep 30 kHz-11 GHz); added bw3db_ghz about 2.1 (Fig. 6
  caption "experimentally obtained", see question 5) and drive_vpp_v about 2.83 (S21 drive).
- Both rows: radius_um 40, core_thickness_nm 220.
- Not entered: static power 4.77 nW/pi (registry gap), Isat 0.36 nA, Esat 1.2 V/um, IL improvement 7 dB on alignment,
  5-55 C aging, footprint 8400 um2, Fig. 6 Vpp 368 V and eta_ps; Fig. 2(a) layer-stack numbers (layer assignment not
  unambiguous from the label positions).

## Registry gaps (value, locator, proposed parameter)

1. Rise / fall time of a modulator: akazawa2026 555 / 417 ps (p.3, Fig. 2(f)). Extend `rise_time_us` to modulator or
   add `rise_time_ps` (10-90 %).
2. Static (hold) power per pi: akazawa2026 28.9 fW/pi (p.4), circuit median 21.8 fW (p.5); taghavi2026 4.77 nW/pi
   (p.5). Proposed `static_power_nw_per_pi`.
3. Switching energy per pi: akazawa2026 15.3 pJ/pi (p.4). Extend `switching_energy_pj` to modulator.
4. Phase-tuning range: akazawa2026 > 2 pi, 1.1 mm MZI, gate -1 to 5 V (p.3, Fig. 2(e)). Extend `phase_shift_pi`.
5. Leakage current: akazawa2026 13.3 fA at pi (p.4); taghavi2026 0.36 nA (p.5). Proposed `leakage_current_na`.
6. FSR in frequency and frequency tuning efficiency: kholeif2026 FSR 279.5 GHz, 25.5 GHz/V (p.2). Extend `fsr_ghz`
   to modulator; add `tuning_efficiency_ghz_per_v`.
7. SFDR: sia2022 75 / 91 / 95 / 82 dB Hz^(2/3) at Vbias 1 / 3 / 5 / 7 V, two tones 0.995 / 1.005 GHz (p.6, Fig. 9).
   Proposed `sfdr_db_hz23` (IMD3, noise floor and tone frequencies in condition).
8. Modulated optical output power: didier2026 350 uW and 150 uW (p.3). Extend `output_power_mw` to modulator.
9. EO comb span: didier2026 about 70 GHz at 7 GHz drive, 40 dBm RF (p.5, Fig. 4(d)). Proposed `comb_span_ghz`.
10. Vpi drift under storage: schwarzenberger2023 Vpi x1.27 after 1000 h and x1.30 after 2000 h at 120 C, no change
    after 6000 h at 85 C (p.2, Fig. 1(c)). Proposed `vpi_drift_ratio` (temperature, duration in condition).
11. Round-trip loss and coupling coefficient of a resonant modulator: kholeif2026 0.86 dB, kappa 0.379 (p.2).

## Missing orgs

None. All fab / facility orgs used are in `organizations.csv`. IBM Ruschlikon (didier2026 p.8) not entered by D82c.

## Coordinator questions

1. liu2025b fab: first-person "we etch the SiO2" (p.3), 9 of 10 authors at National Information Optoelectronics
   Innovation Center, chip label "NOEIC_TFLN" (Fig. 4(a)), one author only at Peng Cheng Laboratory. Recommendation:
   keep fab empty (rule 12 needs an unambiguous org; D80b); the benchmark affiliation rule can place it if wanted.
2. didier2026 merged side rows `cmp_didier2026_tops` and `cmp_didier2026_wg_lnos_1p5um` (data/components) have no
   fab although P.J. (ETH Zurich) fabricated the chip (p.8). Recommendation: set `org_eth_zurich` in a coordinator
   fix (not patchable from eo_mod).
3. taghavi2026: FN-LC coating done by the authors after the AMF run. Recommendation: AMF only (coating org ambiguous
   between UBC and Dream Photonics); list the rows in `exclude_values` only if the benchmark should drop
   post-processed foundry rows (D933).
4. kholeif2026 energy rows stored in pJ/bit with basis author_estimate (C_dev from literature) instead of the D256
   `derived` for a prefix conversion. Recommendation: author_estimate (the weaker basis of the input wins); confirm.
5. taghavi2026 bw3db_ghz 2.1 GHz from the Fig. 6 caption ("experimentally obtained", not in the main text, next to a
   368 V Vpp that is not a drive swing). Recommendation: keep as measured with the note; audit to confirm.
6. sia2022 VpiL 1.25 V cm at 8 V entered on the 7 V row as an operating point (bias_v -8). Recommendation: keep (no
   EO row for 8 V; D1001 operating points are metric conditions).
7. didier2026 etch depth: p.2 / p.7 design 400 / 920 nm vs Methods "dry etched to a depth of 1 um". Recommendation:
   keep the per-film design values with the conflict noted.

## Judgment calls

- Unit-converted rows where the paper prints another unit were left `derived` (didier lengths in cm, liu2025b length,
  schwarzenberger length, shen length, taghavi2026 b energy).
- Figure-printed per-chip labels (liu2025b Fig. 5) entered as measured ranges with statistic wafer_map, as for the
  merged liu2025b waveguide row.
- Nominal drive swings set at the amplifier output (schwarzenberger2023 0.9 Vpp) entered as measured with the
  "nominal, amplifier output" condition.
