# eo_gf_17 batch report (DevLog-021 gap-fill), 2026-12-02

Patch: `patch.yaml` (8 component edits, 73 metric edits, 1 metric deleted, 63 metrics added, 0 components added or
deleted). Check: `eo_gf_check.py ... --papers dong2026,fukui2025,ghavami2023,karakida2026,li2024,nelan2022a,steckler2025,suceava2025,vanackere2023,yue2023`
-> errors 0 for these papers (15 across all papers are the known no-performance rows of other batches); second run 0
changes. No pending values and no basis-conflict rows for this batch (`pending.csv`, `basis_conflicts.csv` have none).

## Per paper

| paper | comp. edits | metrics changed | deleted | added |
|---|---|---|---|---|
| dong2026 | 0 | 7 | 0 | 4 |
| fukui2025 | 1 | 13 | 1 | 7 |
| ghavami2023 | 0 | 2 | 0 | 0 |
| karakida2026 | 1 | 8 | 0 | 5 |
| li2024 | 0 | 7 | 0 | 19 |
| nelan2022a | 0 | 3 | 0 | 2 |
| steckler2025 | 4 | 21 | 0 | 14 |
| suceava2025 | 0 | 0 | 0 | 0 |
| vanackere2023 | 0 | 6 | 0 | 4 |
| yue2023 | 2 | 6 | 0 | 8 |

### dong2026 (OFC 2026 Th4A.4)
- Added dynamic ER 4.71 / 4.22 dB at 300 / 360 Gb/s and data results 300 / 360 Gb/s (BER 3e-6, 2e-2) (p.2, Fig. 3).
- Vpi 7 V: basis derived -> author_estimate (authors' effective Vpi = VpiL / length, inputs and method not stated);
  condition now says the frequency is not stated (p.1 Sec. 2).
- Drive 2.5 V: basis -> specification (maximum swing of the purchased SiGe driver, ref. 11).
- Geometry (220 nm Si, 2.8 um Al, 3 um BOX): measured -> design_target.
- Fab empty: no fabrication sentence names an org (all authors Coherent; D1012). Wavelength, IL, length not stated.
- Not entered: RLM 0.93-0.95 (no parameter); driver 135 GHz / 18 dB gain (driver spec, attribute text only).

### fukui2025 (arXiv 2505.07072v1, main + supplement)
- Fab `org_the_university_of_tokyo;org_d_lab`, facility `org_d_lab` (p.8 author contributions: T.F., K.S. fabricated;
  p.8 acknowledgments: part of the fabrication at the d.lab cleanroom, D448).
- Deleted m10 electrode gap 0.345 um (period minus bar width computed by the EO build, D1018); added period 750 nm and
  n-InP membrane 590 nm (core_thickness_nm).
- Tuning 18 pm/V: paper prints pm/V -> basis measured (fit of own data), locator Supp. Note 7. IL < 0.56 dB now spans
  1480-1540 nm as stated. Q 102 / tuning: 1510 nm stated. Drive 20 Vpp: 1515 nm stated. Capacitance: wavelength removed
  (electrical), 1 MHz CV condition. Footprint length and bar width basis / condition fixed.
- Design row b: 1550 nm stated in Supp. Table S1 (wavelength no longer inferred); tuning 180 pm/V restored to simulated;
  added simulated IL 0.21 dB at 1547.4 nm, simulated 5 dB modulation and the predicted 5.6 Vpp, period 760 nm, d 630 nm.
- Not entered: dR/R 3.1 % and dT/T 3.35 % at 20 Vpp (small-signal depths, not an ER, D1018; see Q2); -1.5 dB at
  10 GHz (a 3-dB crossing exists, so not eo_rolloff_db); Hall / TLM material values (ND 3.4e18, mobility, resistivity,
  contact resistivity; no parameter, material data); >100 GHz at 24x24 um2 (simulated other size, notes); 80x80 um2
  capacitance (figure only).

### ghavami2023 (arXiv 2311.16679v1, design study)
- Bandwidth rows: method eo_s21 -> unspecified (COMSOL simulation plus equalizer gain, not a measured S21).
- Left as the EO row had it: Vpi / VpiL contradiction (intro "half wave voltage of 4.5 V" vs abstract / conclusion
  "4.5 V.cm"; no figure settles it) -> both readings stay in notes, no value; "optical losses below 0.1 dB" (conclusion
  only, no body result, scope undefined). All thicknesses printed as "x" placeholders. No fab (design only).

### karakida2026 (OFC 2026 W2A.5, paper p.1-3 + poster p.4)
- Fab and facility `org_takeda_sentanchi_super_cleanroom` (p.3 acknowledgments: fabricated in part at "Takeda Clean
  Room, the University of Tokyo", D448). The printed name has no alias in the registry (see missing orgs).
- Bandwidth 40 GHz: wavelength 1515 (inferred) -> 1532 nm (stated, Fig. 2(e)); basis derived -> measured (fit inside the
  measured span to 70 GHz, D435 / D80a).
- IL 3.0, ER 2.0, drive 10 V: 1515 nm stated; ER condition -5 V to +5 V.
- r13 43 pm/V: derived -> author_estimate (model and inputs not stated). Q about 40: derived -> measured. Diameter
  30 um and OEO 370 nm: design_target.
- Added: ER > 4 dB for all linear polarizations at 1524.8 nm, 20 Vpp 10 kHz (poster p.4) with its drive row; IL as
  small as 2 dB (statistic best, wavelength inferred 1515 nm); Au thicknesses 0.13 / 0.03 um (unit conversion).
- Not entered: poster simulations (3.3 dB at 9.1 Vpp, 2.0 dB at 5.0 Vpp, ~70 GHz at 20 um; assume r13 130 pm/V, a
  different device); r33 ~130 / ~390 pm/V (assumption / cited).

### li2024 (JLT 42(3), 2024)
- C-band row: 6-dB bandwidth "within 40 to 50 GHz" -> range 40-50 (was > 40). Added DC tuner power < 0.1 mW (unit
  conversion of < 100 uW), drive 3.3 and 3.7 Vpp, net rates 212 (112 GBd PAM-4, KP4), 262 (112 GBd PAM-6, HD), 264
  (110 GBd PAM-8, SD), 117 (128 GBd OOK driver-less), 200 Gb/s (106 GBd PAM-4 driver-less, BER 3.5e-3), symbol rates
  106 and 122 GBd. 1550 nm now stated on the data rows (Fig. 2(d), Fig. 3). Energy note: printed 9 fJ/bit rests on a
  "conservatively estimated" 100 uW tuner power (stored basis stays derived, unit conversion).
- O-band row: net 250 Gb/s 2 km now 1291-1321 nm (Table I) with the text's 1291-1331 nm in notes (Fig. 6(c) 1331 nm
  point at or above HD-FEC, read by eye); added net 200 (10 km, 1301-1321), 250 (10 km, 1311-1321), 200 (2 km,
  1291-1331, Table I), DFB 1310 nm results 200 / 234 / 232 / 240 Gb/s (10 km), TDECQ 0.74 and 3.03 dB (2 km).
- Not entered: O-band Vpi / IL (the paper says Section II parameters apply to both bands but gives no O-band
  measurement; EO decision kept); 5 dB response drop at 40 GHz from signal spectra; footprint 0.4 x 1.6 mm2 (would need
  a product); process "commercial 8-inch SiPh process" (no node or foundry named; process_name left empty, fab empty).

### nelan2022a (arXiv 2207.02934v1)
- Fiber-to-fiber IL 7.47 dB: derived -> measured (stated as the device's measured value with lensed fibers; the facet
  / propagation split is the authors' breakdown). Vpi condition -> dc. n_RF condition "at 120 GHz".
- Added top cladding 0.5 um (unit conversion) and SiNx strip thickness 100 nm.
- Not entered: Z_l 40-55 ohm (legend colours ambiguous, EO decision kept), n_RF 2.3-2.1 over W_STEM 10-42 um and the
  standard-CPW 1.92 (other electrode designs), 69 % LN confinement, T-segment dimensions (no parameter, D1017).
  Fab empty (no fabrication statement naming an org; film from NanoLN, note).

### steckler2025 (Nat. Commun. 16, 10789)
- Fab IHP + process "IHP 200 mm BiCMOS pilot line, Ge-fin process" on all four EAM rows (p.2 fabrication sentence,
  p.10 author contributions; same as the merged GeSi-fin PD side rows).
- Wavelengths: bandwidth and IL at 1580 nm stated; ER of the GeSi EAMs moved from 1580 (inferred) to 1575 nm (stated);
  pure-Ge ER at "around 1635 nm" stated; biases -3 V (static / S21), 0 V (IL), -1.5 V (eyes) added.
- Added dynamic ER 2.9 / 2.25 / 1.6 dB (120 / 140 / 160 Gbit/s, 1575 nm) and 1.5 / 1.9 / 2.15 dB at 140 Gbit/s
  (1555 / 1560 / 1565 nm); data results 120, 140 Gbit/s (1575 nm), 140 Gbit/s over 1555-1565 nm, and the 120 / 140
  Gbit/s link with the co-integrated GeSi-fin PD; 20 um EAM bandwidth approx 140 GHz author_estimate (Table 1 estimate
  beyond the 110 GHz limit, D435); pure-Ge IL at 1635 nm read off Fig. 3 (about 11 dB at 40 um, 6.5 dB at 20 um,
  +/-1 dB, extracted_from_figure).
- Lengths 20 / 40 um: design_target (printed in um). Width condition -> "Ge / GeSi region width". Capacitances:
  wavelength removed (electrical).
- Not entered: dark current about 800 nA (GeSi) / 50 nA (Ge) at -2 V (no modulator parameter; registry gap); RC
  estimates 108 / 150 GHz (calculated, notes only, D1017); Table 1 drive 1.8 Vpp (in notes beside the 2.4 Vpp AWG
  output); BER table (supplement not cached).

### suceava2025 (Adv. Mater. 2025, arXiv 2510.13256v1)
- Material-only paper (r_eff of a strained BaTiO3 film from a free-space polarizer-sample-compensator-analyzer
  measurement with surface electrodes, 5 K to room temperature). No device modulation result, no converted row:
  nothing entered.

### vanackere2023 (APL Photonics 8, 086102)
- 1550 nm now stated on bandwidth, ER ("near 1550 nm") and data rows (shared optical setup, p.4-5).
- RF loss 20 dB/cm: measured -> derived (unit conversion of the printed 2 dB/mm, D157).
- Added: estimated eye ER 3.7 dB at 56 Gb/s / 4.4 Vpp (author_estimate), 56 Gb/s data result, FSR 9.5 nm of the
  imbalanced MZI, simulated VpiL 3.0 V cm (push-pull MZM, COMSOL; D80e).
- Fab empty: no fabrication statement names an org (author contributions list no fabrication).
- Not entered: no measured VpiL printed (14.8 V x 0.2 cm would be our arithmetic); printing yield 27 / 32 (no parameter).

### yue2023 (arXiv 2312.14537v1)
- Fab: row a `org_semiconductor_manufacturing_international` + process "SMIC CMOS process" (p.8, p.15 "manufactured
  by SMIC"); row b `org_amf` (p.11, p.15 "manufactured by Advanced Micro Foundry"); both match the merged GC rows.
- Added the other equalization-factor operating points of row a (open-eye 30 / 60 / 80 GBd with eye ER 3.59 / 4.10 /
  2.92 dB at EF 0 / 0.36 / 0.61) and row b at EF 0 (100 GBd, ER 1.62 dB) from the Fig. 6 / Fig. 9 annotations.
- Row b electrode gap / signal width: derived -> design_target (the paper states the electrode equals the low-speed
  version's size; no arithmetic).
- Not entered: the other 14 Fig. 6 and 4 Fig. 9 eye ERs at lower baud rates (kept to the headline rate per EF);
  step-response bandwidths 76 / 88 / 105 GHz (simulation with assumed inputs).

## Basis conflicts
None listed for these papers in `basis_conflicts.csv`.

## Judgment calls
- Capacitance rows (fukui2025, steckler2025): the converter-copied optical wavelength was removed (electrical value).
- karakida2026 ">4 dB ER" from the poster page (p.4 of the cached PDF, same source) entered as extinction_db; it is a
  10 kHz, 20 Vpp full-swing modulation labelled ER by the authors.
- li2024 O-band 2 km 250 Gb/s range: Table I kept over the text, both in notes (Fig. 6(c) reading supports Table I).
- steckler2025 pure-Ge IL read off Fig. 3 (the EO row skipped it); reading +/-1 dB.

## Coordinator questions
1. OOK / NRZ identity rows: yue2023 a-m5 / b-m5 (`data_rate_gbps` = baud) and steckler2025 a-m5 (`symbol_rate_gbd` =
   bit rate) are basis derived from "1 bit per symbol". Under D1018 (no values the paper does not state) delete them or
   keep them as a definitional identity? Recommendation: keep (no numeric arithmetic, the format fixes it), with the
   formula in notes as now.
2. fukui2025 small-signal modulation depths dR/R 3.1 % and dT/T 3.35 % at 20 Vpp (p.3): not entered as ER under D1018.
   Recommendation: keep out until a modulation-depth parameter exists (registry gap below).
3. "Takeda Clean Room" (karakida2026 p.3) mapped to `org_takeda_sentanchi_super_cleanroom` (same building, as for
   soma2025 "Takeda Cleanroom", D1015 open item). Recommendation: add the alias "Takeda Clean Room" in the next org round.
4. dong2026 effective Vpi 7 V entered in `v_pi_v` although dc vs RF is not stated (condition says so).
   Recommendation: keep in v_pi_v (D1004 default when unstated) with the condition text.

## Registry gaps
- Modulator dark current: steckler2025 GeSi EAM about 800 nA, Ge EAM about 50 nA at -2 V (p.5, Fig. 3(c,d)); proposed:
  allow `dark_current_na` for class modulator (reverse-biased EAM leakage at the stated bias).
- Modulation depth (already listed in D1018): fukui2025 dR/R 3.1 %, dT/T 3.35 % at 20 Vpp, 200 Hz, 1515 nm (p.3, Fig.
  4(c)); proposed `modulation_depth_pct`.
- Relative level mismatch (RLM) of PAM4 eyes: dong2026 0.93 at 300 Gb/s, about 0.94-0.95 at 360 and 420 Gb/s (p.2, Fig. 3);
  proposed `rlm` (unitless, rate and format in condition).
- Footprint for modulators is available (`footprint_um2`, classes *) but the printed footprints are products
  (li2024 0.4 x 1.6 mm2, fukui2025 40 x 40 um2): not entered (would need arithmetic).

## Missing orgs
- "Takeda Clean Room, the University of Tokyo" (karakida2026 p.3 acknowledgments; fab + facility): alias of
  `org_takeda_sentanchi_super_cleanroom` missing.
