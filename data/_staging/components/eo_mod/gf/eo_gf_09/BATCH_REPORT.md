# eo_gf_09 batch report (DevLog-021), 2026-12-02

Papers: hou2024, lee2026, li2026b, mao2024, prountzou2026, sun2026, valdez2023, wang2026b, xue2023 (9 papers, 34
converted modulator rows). Every text.md read in full; figure renders used for lee2026 Fig. 3 and sun2026 Fig. 3.

Check: `scripts/eo_gf_check.py data/_staging/components/eo_mod/gf/eo_gf_09/patch.yaml --papers <the 9 papers>`:
run 1 = 317 changes, run 2 = 0 changes, errors 0 (the 'all papers: 14' count is rows with no performance metric in
other batches; none left in this batch, lee2026-e fixed).

Totals: components changed 22, metrics changed 107, metrics deleted 8, metrics added 94; components added / deleted 0.

## Per paper

| paper | comp chg | met chg | met del | met add | main items |
|---|---|---|---|---|---|
| hou2024 | 0 | 1 | 0 | 5 | tuning 4.8 pm/V basis measured; ring-pair linewidth 177.7 pm; radius 40 um; cladding 1.5 um |
| lee2026 | 5 | 37 | 0 | 12 | fab + facility John O'Brien Nanofabrication Laboratory; stated wavelengths; VpiL basis measured; 25 geometry rows -> design_target; MW Vpi 5.26 V / 4.5-6.5 V; bw 50 GHz author_estimate; roll-off 2.7 dB simulated; RF loss 2 / 3.75 dB/cm; Z0 50 design; PAM-4 / PAM-8 symbol rates; 3 Gb/s (pending); PM row active loss |
| li2026b | 1 | 6 | 0 | 0 | fab imec, process "imec ISIPP50G PDK"; biases (0 / -2 / -1.4 V); 1563 nm stated; data conditions |
| mao2024 | 2 | 11 | 0 | 6 | fab Kyushu University; stated wavelengths; r_eff -> author_estimate; OOK 172 Gb/s rows; prop loss 6.6 dB/cm (pending); phase-shifter IL 1.7 dB; cladding 1 um |
| prountzou2026 | 2 | 2 | 0 | 14 | facilities BRNC, FIRST, ScopeM; ER from dT/T; linewidths; radius, period, pillar height, AlOx; footprint; length basis design_target |
| sun2026 | 0 | 2 | 0 | 8 | tuning basis extracted_from_figure (axis pm/V), statistic mean; ring loss per radius (Fig. 3(a)); radius / gap ranges |
| valdez2023 | 8 | 34 | 0 | 36 | facility SDNI; per-device VpiL (derived); Si width / thickness, CMP oxide; simulated 40-ohm bandwidths; IL basis author_estimate; geometry -> design_target |
| wang2026b | 4 | 4 | 0 | 12 | fab City University of Hong Kong; VpiL basis measured; switch IL range 1540-1595 nm; switch crosstalk > 20 dB; layer stack on am2 / pm / switch |
| xue2023 | 0 | 10 | 8 | 1 | stated wavelengths; VpiL basis measured; scale-bar / sketch dimensions deleted; raw 16 GHz bandwidth |

## Pending values

- lee2026-a max_line_rate_gbps 3: entered as `cmp_lee2026_mod_a-m25` data_rate_gbps 3 (derived, PAM-4 1.5 GBd x 2, p.7
  Fig. 5(e)).
- mao2024-1550 prop_loss_db_per_cm 6.6: entered as `cmp_mao2024_mod_1550-m18` (derived from 0.66 dB/mm, p.6 Methods).
- sun2026a-b capacitance (pending row of paper sun2026a, not in this batch; matched only by id prefix): not touched.

## Basis conflicts (basis_conflicts.csv)

- `cmp_wang2026b_mod_am-m2` v_pi_rf_v 3.7 V (evidence derived, row measured): kept derived. p.6: the authors extract it
  from the dc Vpi and the chip-level EO S21 (arithmetic on two own measurements, rule 4).

## Other basis changes (not in basis_conflicts.csv)

- Printed VpiL of the own dc Vpi derived -> measured (eo_gf_02 audit precedent): lee2026 b/c, wang2026b am, xue2023 a/b/c.
- mao2024 r_eff 195 pm/V derived -> author_estimate (model inputs d, n, Gamma not shown, p.6-7).
- valdez2023 CN1 / CN2 IL 2.1 / 1.6 dB derived -> author_estimate (estimated edge-coupling losses and a feeder loss cited
  from earlier work, p.6-7).
- hou2024 b tuning 4.8 pm/V derived -> measured (printed in pm/V); sun2026 a/b tuning derived -> extracted_from_figure
  (Fig. 3(e) axis in pm/V); prountzou2026 a/b length 50 um derived -> design_target (printed in um).
- Geometry measured -> design_target (no stated measurement): lee2026 film / etch / slab / width / electrode thickness on
  all 5 rows; valdez2023 film / gap / electrode thickness on all 8 rows.

## Values not entered

- hou2024: full-swing voltage 55 V (pair) / 50 V (single ring) (p.9): no parameter (registry gap). Intrinsic Q 20k / 25k
  stay on the merged side ring.
- lee2026: FOM 17.4 GHz/V (ratio on an extrapolated bandwidth); RF loss slopes 0.26 / 0.31 dB/cm/GHz^0.5 (gap); PM
  modulation index 4 pi / 4.2 pi at 29.2 / 27.2 GHz and comb span 0.8 THz, 33 lines (gap); segmented-electrode
  dimensions s, t, r, l (no parameters); VpiL at MW frequencies not printed.
- li2026b: 4 dB self-heating loss (loss-budget term, origin not stated; kept in IL excludes); 320 Gb/s line rate not
  printed.
- mao2024: eye Q factors (2.99 / 4.17, 3.0 / 4.0); confinement factor 73 % (simulated; confinement_factor_pct not allowed
  for modulators); 85 C / 2000 h Vpi and temperature BER stability (no numbers beyond figure trends).
- prountzou2026: simulated Q 207 / 204 and FEM dT/T 0.9 / 1.8 %; poling gain 25 % (relative); device resistance about
  10 kohm; process_name left empty (SNIL is a technique, not a foundry process).
- sun2026: resonance-wavelength std (Fig. 3(b), about 2.5x smaller) and the simulated 1 nm vs 5.1 nm shift per 8 nm etch
  variation: no parameter (gap). Fab: "commercial CMOS foundry", not named; process_name empty (no node or flow).
- valdez2023: Fig. 8 RF Vpi curves (no values printed); EO S21 slope -0.012 to -0.029 dB/GHz (Fig. 9(c), gap); electrode
  S21 -6 dB at 75 GHz (1.0 cm) and > 118 GHz (0.54 cm) (gap, same as eo_gf_05 rf_bw6db_ghz proposal); skin-loss
  coefficient 0.7-0.8 dB/cm/GHz^0.5 (gap); 0.1-10 MHz Vpi constancy (cited ref. 18).
- wang2026b: switching rise / fall 33 / 34 ps (gap); comb flatness / line counts; 40 GBd capability (authors' estimate
  with an assumed spectral efficiency); FC bond loss and electrical crosstalk (package, not the modulator); etch depth
  ("half-etched" only).
- xue2023: waveguide-electrode gap 0.8 um (no parameter); Fig. 1(c)-(e) simulations; Fig. 2(d) other devices.

## Registry gaps (proposals)

1. `full_swing_voltage_v` (modulator): voltage swing from minimum to maximum transmission of a resonant modulator;
   hou2024 55 V (pair) and 50 V (single ring), p.9 Fig. 4(a),(c).
2. `phase_shift_pi` extended to modulator (as proposed in eo_gf_05): lee2026-e modulation index 4 pi at 29.2 GHz,
   2.7 um and 4.2 pi at 27.2 GHz, 2.36 um (p.3; p.7 Fig. 4 caption).
3. `rf_loss_slope_db_per_cm_rtghz` (modulator): ohmic loss coefficient of the electrode line; lee2026 0.26 (after) /
   0.31 (before suspension) dB/cm/GHz^0.5 (p.2-3; Fig. 3(a)); valdez2023 0.7-0.8 (p.6).
4. `switching_time_ps` (modulator / switch_fabric): 10-90 rise / fall time; wang2026b 33 / 34 ps, oscilloscope-limited
   (p.5-6; Fig. 3(e)).
5. `eo_s21_slope_db_per_ghz` (modulator): valdez2023 -0.012 to -0.029 dB/GHz over 10-110 GHz (p.13; Fig. 9(c)).
6. `waveguide_electrode_gap_um` (modulator): xue2023 0.8 um (p.1); distinct from electrode_gap_um.
7. `resonance_spread_nm` (wafer-level std of resonance wavelength): sun2026 Fig. 3(b).

## Fab / facility / process (Contract v7)

- Set: lee2026 a-e fab + facility org_john_obrien_nanofabrication_laboratory (p.11, D448); li2026b fab org_imec, process
  "imec ISIPP50G PDK" (p.1, p.3); mao2024 fab org_kyushu_university (p.2 "we fabricated", all authors Kyushu, p.1);
  prountzou2026 facilities BRNC, FIRST, ScopeM (p.16); valdez2023 facility org_san_diego_nanotechnology_infrastructure
  (p.16); wang2026b fab org_city_university_of_hong_kong (p.7 contributions).
- Left empty: hou2024 (first-person fabrication, no affiliation in the cached text); prountzou2026 fab (passive
  fabrication, no contribution statement); sun2026 (foundry not named); valdez2023 fab (Si from an unnamed foundry,
  Q2); xue2023 (no fabrication statement).

## Missing orgs

- None. All org ids used exist in `data/registry/organizations.csv`.

## Coordinator questions

1. lee2026-e (PM) had no performance metric; I entered the platform active-loss values (6.4 / 10.5 dB/cm, p.10), whose
   extraction set includes the recycled PMs. Recommendation: keep, and add `phase_shift_pi` for modulators to hold the
   PM's own result (4 pi / 4.2 pi); if the audit rejects the loss rows, the row needs that parameter or deletion.
2. valdez2023: Sandia staff thanked for "discussions and fabrication assistance" (p.16) and the Si layer came from an
   unnamed foundry. Recommendation: leave fab empty (staff thanks; D84b borderline, side components merged without fab).
3. valdez2023 per-device VpiL added as derived (Vpi x design L; ON1 2.6 and ON2 2.36 V cm exceed the p.12 text range
   2.0-2.3 V cm). Recommendation: keep; if the app already computes Vpi x L, drop these 8 rows.
4. prountzou2026 ER from |dT/T| at 400 kHz (0.0035 / 0.0052 dB) under the modulation-depth rule. Recommendation: keep
   as extinction_db with the small-signal condition, or rule that small-signal dT/T is not an ER.
5. lee2026 2.7 dB at 40 GHz entered as simulated (Fig. 3(d): measured EO points 27-34 GHz, the 40 GHz end is the
   simulated trace), while the abstract calls it a 2.7-dB EO bandwidth of 40 GHz. Recommendation: keep simulated.
6. mao2024 Vpi wavelength: Fig. 2 caption 1310 nm, p.3 text 1330 nm. Recommendation: keep 1310 (caption, row label).

## Judgment calls

- wang2026b am2 / pm / switch: layer stack (500 nm film, 1 um Cu/Au, 3 um SiO2) entered on every row of the chip; PM
  length 1.1 cm entered as electrode length (double-pass optical length not stated).
- sun2026 Fig. 3(a) loss means read from the page render: 170 / 178 dB/cm (5 um, simple / stable), 145.5 / 153.5 dB/cm
  (10 um), +/-1.5 dB/cm; n_samples left empty (75 dies tested, valid count per group not stated).
- xue2023 deleted signal width 19 um (scale-bar reading) and electrode thickness 0.7 um (scaled off a simulation sketch)
  on rows a-d (Contract v5).
- lee2026 PAM-8 symbol rate 0.5 GBd from Fig. 5(f) caption; Table 1 says PAM8 at 1.5 Gbaud.
