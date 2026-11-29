# gf_04 registry back-fill report (D851), 2026-11-29

Scope: the 95 skipped values of `rows.csv` (40 papers, cheung2022 ... du2018), re-checked at their locators in
`references/<paper_id>/text.md` and page renders, entered with the D851 parameters / class allowances.

Outputs in this directory:
- `patch.yaml`: 149 `add_metrics` on 84 existing components (each `why` names the parameter and the rows.csv row id;
  extras marked "found during back-fill").
- `components.csv`: the 84 touched components copied unchanged + 5 new components.
- `component_metrics.csv`: all current metric rows of the 84 components (unchanged) + 10 metric rows of the 5 new
  components.

Totals: 93 of 95 rows.csv rows entered (2 skipped), 159 metric rows (149 patch + 10 on new components), 5 new
components. Validation on a scratch copy: patch 149 changes, re-run 0 changes, `merge_component_staging.py --replace
--dry-run` 0 errors (the only warnings are pre-existing guo2024a / ni2025b duplicates outside this batch).

Legend: `rNNNN` = rows.csv row id; `x` = found during back-fill (same paper, same new parameter family).

## Per paper

**cheung2022** - iiiv_si_interface_45deg-m3 back_reflection_db 60 gt (r269, 3D-FDTD, O-band inferred);
qd_comb_laser-m13 length_um 1200 SOA section (r5403, mm -> um derived), -m14 length_um 180 SA section (r5404).

**chiles2017** - new components (rule 9: crosstalk is a performance metric): `cmp_lit_chiles2017_xtalk_p1p2_dw0`,
`_xtalk_p1p2_dw80`, `_xtalk_p1p3` (waveguide_platform.other, co-propagating overlapped waveguides on two planes; fab /
stack copied from the sibling rows). Measured crosstalk_db 4.8 (r1437), 12.5 (r1438), 35 (r1439), +/-0.7 dB in notes;
x: FDTD predictions with the 10 nm thinner film / 700 nm pitch, 2.8 / 6.7 / 34.5 dB. Not entered: "< -33 dB with a
1 um horizontal offset" (FDTD of an unfabricated variant). Class note: rows.csv listed `transition`; these are not
transitions, so subtype `other`.

**chowdhury2024** - wbg_fp_cavity-m11 sidewall_corrugation_depth_nm 72 (r1100). Correction: rows.csv put it under
laser.dfb; the 72 nm corrugation belongs to the WBG Fabry-Perot cavity. Text calls it corrugation width "w", Fig. 2(a)
labels the per-side corrugation Delta w (w = waveguide width): entered as per-side depth, symbol conflict in notes.

**chrysostomidis2021** - edwa_5p9cm-m10 signal_enhancement_db 29.3 at 1532 nm (r5514, -9.45 dBm chip input, 300 mW
980 nm pump); x: -m11 15-17 dB at 1550 nm, -m12 ~10 dB at 1565 nm (input power not tied to the values).

**chrysostomidis2025** - Correction of r1014: the report read "53 / 47 %" as TE / TM; the text gives 53 % for the
500 nm and 47 % for the 700 nm Si3N4 width (BTO power confinement, hybrid TE mode, 2D-FDE). Entered as
ps_hybrid_w500-m6 (53) and ps_hybrid_w700-m5 (47).

**chu2023** - qdash_laser_7p1um_3mm-m9 max_operating_temperature_k 298.15 (r3424; "our lasers lased CW up to 25 C
only", a statement about the authors' lasers in general, placed on the 7.1 um device, noted); -m10/-m11/-m12
threshold_current_density 657 / 1183 / 1944 A/cm2 total (r6133-r6135; per-layer values in condition only). Not
entered: transparency current densities 278 / 301 A/cm2 (infinite-length extrapolation, excluded by the definition).

**chung2017** - opa_1024-m10 power_consumption_w 0.054 per antenna (r4562; Table III "This Work"; origin not stated ->
author_estimate kept after mW -> W, D256a).

**chung2019** - prs-m7 polarization_conversion_efficiency_pct 31.2 mean of 4 (r4524; normalized to total output,
consistent with the printed 26.51 / 58.52 uW arm powers); -m8 47 simulated (r4525).

**ciminelli2013** - inp_rib_wg-m10 confinement_factor_pct > 80 (r1006; region and method not stated ->
author_estimate); -m11 effective_index 3.205 (r1893, 3D FEM). Wavelength 1550 inferred (stated 1.55 um operation).

**clark2003** - apd_20um-m15 ionization_coefficient_ratio 0.31 at M = 10, McIntyre fit of own F(M) (r3166).

**clemmen2009** - si_wire_500x220_11p3mm-m5 gvd_ps2_per_km -700 (r2819, -0.7 ps2/m derived), -m6 mode_area_um2 0.064
(r3706), -m7 nonlinear_gamma 280 (r3947); all FIMMWave computed, wavelength 1539.6 nm inferred (pump).

**cui2023a** - euler_mm_racetrack-m20 length_um 1000 MSW section (r5420); x: -m21 length_um 150 LAT section
(taper_length_um not allowed on resonator).

**dai2011** - psr_ltp1_4um-m9 coupling_length_um 7.0 (r1208), -m10 gap_nm 150 (r2676, um -> nm), -m11
width_tolerance_nm -10..+20 approx (r2086), psr_ltp1_10um-m6 -40..+30 approx (r2087); asymmetric windows
stored as value..value_max. x: extinction_bw_nm > 70 (4 um design) and > 130 nm (10 um design) for ER > 10 dB;
coupling_length 7.0 and gap 150 on the 10 um design ("other parameters the same").

**dai2011a** - bent_dc_pbs-m8 coupling_length_um 4.5 (r1209; paper defines Ldc = R2 sin(theta), noted), -m9 gap_nm
203 (r2677), -m10 min_bend_radius_um 18 R3 (r4886), -m11 4 R0 (r4887: printed 4 um p.4 vs 3 um p.5; design-statement
value entered, conflict in notes, D417). x: R2 20 um and R1 19.3 um of the bent coupler.

**dai2012** - mzi_pbs-m19 taper_length_um 20 cosine tapers (r5949).

**dana2024** - pl_6mode-m8 mdl_db 4.43 measured by holography + SVD (r3444; basis derived as the sibling IL row m3;
text 4.4, Table 1 4.43), -m9 1.4 simulated full device (r3445), mux_section-m4 0.29 simulated (r3446).
Skipped r3447 (taper 0.5 dB): the output taper is `fiber_chip_coupler.other`, and mdl_db allows only fiber_interface /
mode_converter; the 16.8 um facet-to-fiber MDL 0.5 dB and the n = 0.6 taper 0.4 dB (p.6-7) are skipped for the same
reason (registry gap: mdl_db on fiber_chip_coupler).

**davenport2016** - iii_v_si_taper-m13 back_reflection_db 60 gt (r268; fitted field r = 1e-3 at the noise floor,
-20 log10 r, derived; band C/L inferred).

**dean2025** - shr_shg_l6mm-m6 roundtrip_loss_db 1.549 (r5283; gamma = 0.3 power fraction, -10 log10(1 - 0.3);
includes coupling, from the loaded SH Q). Placed on the SH-resonant SHG row (whose notes held the value) instead of
amplifier.parametric as rows.csv listed; SH wavelength not printed (band nir_below_o inferred).

**debevc2022** - 22 rows from 18 rows.csv entries + extras:
pbs1_design-m7 coupling_length 8.23 (r1205), -m8 il_er_bw 163 (r1291), -m9 crosstalk 34 gt TE Cross (r1421), -m10
crosstalk 52 TM Thru at 1550 (r1422), -m11 fill_factor 0.55 (r2192), -m12 gap 518 (r2672), -m13 subwavelength_period
150 (r5800); pbs2_design-m8 il_er_bw 263 (r1290), -m9 crosstalk 30 gt (r1420), -m10 min_bend_radius 20 R_dL (r3557);
pbs2_70nm-m9 extinction_bw >= 140 ER > 30 dB measured (r1289), -m10 crosstalk 32 gt (r1418), -m11 33 gt (r1419), -m12
fill_factor 0.53 fabricated (r2192); pbs2_100nm-m6 il_er_bw 229 (r1293); te_polarizer_design-m4 min_bend_radius 2.5
Rp (r3556), -m5 period_nm 300 (r5801). x: pbs2_design L1 12.07 / L2 13.69 um, gap 518, ff 0.55, P 150 (cross-section
"the same as the DC of PBS-1"); polarizer graded ff 0.17-0.83 (design) and 0.23-0.76 (fabricated, on pbs2_70nm);
pbs2_100nm extinction_bw > 140 (Table 1).
Skipped r1292 (273 nm): the text gives it as the BW where IL < 1 dB for the 70 nm-modified structure whose ER fell to
33 dB, i.e. not an IL-and-ER (> 35 dB) bandwidth; it stays in the condition of pbs2_70nm-m4. Note: Table 1 lists
BW_sim 263 nm under the "min. feat. 70 nm" row while the text says 273 nm for that structure (printed inconsistency,
in the m8 notes of pbs2_design). The 229 nm row uses the Table 1 ER_sim 34 dB as level (not restated).

**deng2016** - Key correction: rows.csv proposed gap_nm for r2613 / r2614, but Wslot is the slot between the two rails
of one slot waveguide -> slot_width_nm (D851 definition). mmi_strip_slot_l4-m15 100 design (r2613), -m16 90 SEM
(r2614); x: 100 nm design on l2 / l3 / l5.

**deng2024** - ring_topic_r1p2-m9 roundtrip_loss_db ~0.05 (r5295, stated for R >= 1.2 um, 1300 nm). New components
(as the report anticipated): `cmp_lit_deng2024_ring_topic_r2` (default TOPIC angles) with roundtrip_loss 0.047 mean
(r5296) + radius 2 um, and `cmp_lit_deng2024_ring_topic_r2_opt` (optimized angles 42.5 / 65 deg) with 0.032 mean
(r5297) + radius 2 um. Coupling gap of this R = 2 um comparison is not stated (the report's "100 nm" is the Fig. 5
radius-series gap; not entered on the new rows). Fab / process copied from the radius-series rows (imec iSiPP300).

**deng2026a** - mz4_lattice_cwdm-m28 bw_0p5db_nm 12.5 single device (r503); wafer statistics as mean + std companion
rows (convention of the merged CI rows): -m29/-m30 11.4 / 1.3 (r504), -m31/-m32 11.1 / 1.2 (r505), -m33/-m34 11.6 /
0.9 (r506), -m35/-m36 11.3 / 1.0 (r507).

**deotare2009** - hole_diameter_nm 184.8-240.8 (2 x 0.28a, a 330-430 nm, derived) on s146-m10 (r2963) and x on the
other five cavity lengths (same printed rule); s146-m11 mode_volume 0.39 fundamental (r3782), -m12 0.71 second-order
mode (r3783, wavelength not stated).

**deotare2009a** - double_nanobeam_s146-m5 mode_volume ~0.7 odd supermode (r3786, simulated design row).

**derose2011** - nep_w_per_rthz on all 15 Table 1 variants (r3905; each value re-read from Table 1: 3.8E-14 ...
6.6E-13, all match the component notes), measured at 1.5 um.

**desiatov2019** - rib_wg-m9 sidewall_roughness_rms_nm 0.7 (r5230; AFM on a 500 nm wide waveguide, noted).

**dietrich2018** - lens_on_laser-m9 surface_roughness_rms_nm 37 (r5190; AFM 25 x 25 um of a lens on a laser facet).

**ding2012** - gap_nm 100 on tdc_psr_w324 (r2667) and x on the other five w1 variants (one stated gap for the
fabricated devices, p.6).

**ding2013** - tdc_mux_design-m7 gap 100 design and tdc_mdm_circuit-m9 gap 100 SEM (r2572); tdc_mdm_circuit-m10
width_tolerance_nm > 20 measured (r2081; criterion not stated explicitly, noted); x: tdc_mux_design-m8 ~40 nm EME
window (r_TE0-TE0 < -25 dB).

**ding2013a** - psr_taper_mmi-m13 polarization_conversion_efficiency > 95 % simulated (r4526); -m16 L2 120 um
(r5416) entered as taper_length_um instead of length_um (it is a taper section; taper_length_um now allowed on
polarization); -m19 length_um 140 converter (r5417). x: L1 / L3 10 um taper sections; width_tolerance 40 nm (EME,
conversion > 95 %) and -20..+30 nm (six fabricated devices).

**ding2014** - apodized_phc_gc_al-m12 hole_diameter_nm 70 D_hole,min design (r2907); x: same on the no-mirror
reference row. The fabricated device is "the designed grating coupler"; which of the 70 / 100 / 150 nm designs is not
restated (70 nm assumed as in rows m4-m5, noted).

**ding2019** - slot_width_nm 120 on pd_l19 (r5597) and x on pd_l2p7 / l3p5 / l9 and graphene_slot_wg.

**dmitriev2022** - sil_comb_1thz-m5 comb_span 500 (r928), sil_comb_150ghz-m7 > 200 (r929), level not stated;
ring_150ghz-m6 d2_khz 1380 (r1509), ring_1thz-m7 14300 (r1510) (MHz -> kHz derived).

**doerr2005** - todc_4stage-m7 pd_wavelength_shift_nm 0.058 (r4233; chip PDW 58 pm, derived).

**doerr2010** - sin_gc_400nm-m20 min_feature_nm 600 (r3601; derived from 0.6 um).

**dolgaleva2011** - lcbgw_tft_10nm-m2 center_wavelength 1550.5 (r723), -m3 dispersion 34.8 measured FTSI (r1751),
-m4 48 simulated TMM (r1752).

**dong2019** - port_aln_actuator-m5 mech_q 100 in air, 1.1 MHz flapping mode (r3483).

**doolin2015** - sin_disk_d20-m5 bulk_sensitivity 230 (+/-20) from p.3 (r454) and -m6 200 (+/-30) from the abstract
(r455): printed conflict for the same 20 um disk, both entered with cross-notes. Fig. 3(a) event values 227-238
nm/RIU not entered (disk identity not stated, D159).

**dostart2020** - sopa_tile_nitride-m14 emission_rate_db_per_cm 0.15 estimated (r1940; power vs field not stated).
Locator: the text.md marker puts the Supplement "Component Loss Measurements" on page 10; the merged dostart2020 rows
cite it as p.11 (coordinator may want to check).

**du2018** - ceyig_racetrack_resonator-m4 absorption_loss_db_per_cm 13.7 (r29; 17.5 - 3.8, rests on the Q-derived
total -> author_estimate; the 270 dB/cm material value not entered); gesbse_ceyig_ring_isolator-m6
nonreciprocal_shift_nm 0.044 mean of 5 (r3963, pm -> nm derived).

## Skipped (2)

| row | paper | value | reason |
|---|---|---|---|
| 3447 | dana2024 | MDL 0.5 dB (taper) | component is fiber_chip_coupler.other; mdl_db not allowed on that class (gap) |
| 1292 | debevc2022 | il_er_bw 273 nm | printed as an IL < 1 dB width with ER 33 dB (< 35 dB criterion); not an IL+ER bandwidth |

## Corrections vs the earlier reports

- chrysostomidis2025: 53 / 47 % are the 500 / 700 nm Si3N4 widths, not TE / TM.
- deng2016: Wslot -> slot_width_nm, not gap_nm.
- chowdhury2024: corrugation value belongs to the WBG FP cavity (resonator.bragg), not laser.dfb.
- dean2025: round-trip loss placed on the SH-resonant SHG row (frequency_converter), not amplifier.parametric.
- ding2013a: L2 120 um as taper_length_um, not length_um.
- chiles2017: crosstalk test structures are waveguide_platform.other (new rows), not `transition`.
- deng2024: no gap entered for the R = 2 um rows (not stated for that comparison).

## For the coordinator

- Stale notes on merged rows that still say a value is "not entered (registry gap)" now that it is entered (left
  unchanged, outside this brief): cheung2022 iiiv_si_interface_45deg (component notes + m2 notes), dana2024
  pl_6mode-m3 / -m4 notes, deng2024 ring_topic_r0p7 / r1p2 / r2_heater component notes, chowdhury2024 / dean2025 / derose2011 / doolin2015
  component notes mentioning the values.
- Registry gap remaining: mdl_db on fiber_chip_coupler (dana2024 output taper, 3 values).
- No new fab / facility orgs needed; no org issues.
