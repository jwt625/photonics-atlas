# lit_435 batch report

Distilled 2026-12-04. Papers: lit:robinson2004, lit:noe1988, lit:jinguji1996, lit:chen2017a,
lit:sarmientomerenguel2015. Page-1 titles match the source rows for all five (publisher PDFs; no `low_text` or garbled
flag). Values cross-checked on the page renders: chen2017a p.6-7, sarmientomerenguel2015 p.4, noe1988 p.7-8,
jinguji1996 p.3 and p.7.

Totals: 9 components, 57 metric rows, 0 attribute rows (no `modulator` row). Dry-run merge: 0 errors (the 3 warnings
belong to other papers' merged rows).

## lit:robinson2004 (IEEE TAP 2004, particle swarm optimization in electromagnetics)

0 components. Algorithm paper; its only design example is a simulated profiled corrugated horn antenna (feed for a
1.41 GHz reflector, p.7-8). Microwave antenna, not a photonic component: out of scope, nothing entered.

## lit:noe1988 (JLT 1988, endless polarization control systems)

1 component / 1 metric row.

| component | class | metrics |
|---|---|---|
| cmp_lit_noe1988_ti_linbo3_retarder_pair | polarization.compensator (platform other) | residual tracking loss < 0.15 dB at 1300 nm (pdl_db) |

Not entered and why:
- Fiber-squeezer systems (Sec. II: three-squeezer system, total device insertion loss about 0.1 dB, p.3; four-squeezer
  error-tolerant system, 0.07 dB loss in the abstract, 0.02 dB worst signal loss + 0.05 dB modulation loss, p.5):
  piezo fiber squeezers are fiber actuators, neither chip-scale nor passive fiber parts; out of scope (judgment call 1).
- Retarder control law V_B = -34.7 V + 15.7 V/rad x d1 x cos(d2), V_C = -13.3 V + 7.5 V/rad x d1 x sin(d2 - 0.34 rad)
  (p.8 Eqs. (21)-(22)): no parameter for a retardation-per-volt of an EO polarization transformer; kept in notes, as
  the merged walker1990 LiNbO3 controller keeps its voltages in notes. A derived Vpi-like value (15.7 x pi = 49 V on
  V_B, 7.5 x pi = 24 V on V_C) was not computed into a row.
- Residual intensity Imax = 0.05 at d1 = pi after optimization, < 0.01 with the nonlinear correction, 0.3 rad drift,
  < 0.005 tracking loss in Fig. 16(a) (p.8): SOP-accuracy figures with no registry parameter; notes.
- Fab empty: no fabrication statement; authors at Siemens AG (Noe, now Bellcore) and the Heinrich-Hertz-Institut
  (Heidrich, Hoffmann). Earlier conference versions of the integrated retarder are refs. [21], [22]; the closed-loop
  two-retarder system is presented as new here, so no value is excluded as earlier work.

## lit:jinguji1996 (JLT 1996, two-port cascaded-MZI wavelength circuits with point symmetry)

2 components / 6 metric rows (both `row_kind design`).

| component | class | metrics |
|---|---|---|
| cmp_lit_jinguji1996_wins_design | switch_fabric.other | simulated crosstalk < -20 dB over 1.2-1.7 um |
| cmp_lit_jinguji1996_wdm_1p3_1p55_design | wdm.cascaded_mzi | simulated stopband attenuation about 33 dB (1.55 um, cross port) and about 22 dB (1.3 um, through port) read from Fig. 11; L = 2.358 mm, dL = 1.599 um, 3 stages |

Not entered and why:
- Sec. V measurement results (20 % WINC 20 +/- 2 % over 1.25-1.65 um; WINS 0.5 dB IL and < -17 dB crosstalk; WDM
  multiplexer 0.6 dB IL incl. fiber coupling, 130 / 60 / 95 / 75 nm band widths, p.9): the sentence introducing them
  attributes the fabrication and measurement to refs. [1], [11]-[13], the authors' earlier papers (Electron. Lett.
  1990, OFC 1992, PTL 1992, Electron. Lett. 1995). Values the paper reproduces from earlier work are not entered.
- Fig. 4(a) measured 100 % coupling length Lc(lambda) and S-bend increment dl(lambda) of a directional coupler (core
  printed "8 x 8 mm", delta 0.3 %, gap 3 um, p.3): curves only, no number printed, and no parameter for a 100 %
  coupling length (registry gap below).
- Single-stage WINC designs (Fig. 6), tunable WINC (Figs. 7-8) and the 10 GHz frequency multiplexer (Fig. 12, dL 2.07
  mm, theta values): design curves with no printed performance number beyond flatness ranges; not rows. The tunable
  WINC is the same circuit as the WINS row (parameters in its notes).
- WINS geometry (L1 1.372 mm, L2 0.378 mm, dL 0.322 um): `coupling_length_um` and `arm_length_increment_um` are not
  allowed for switch_fabric; notes only.
- Simulated WINS off-state insertion loss (Fig. 9, lossless model): not entered.

## lit:chen2017a (Opt. Express 2017, dual-etch apodised grating couplers near 1310 nm)

3 components / 25 metric rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_chen2017a_dual_etch_apod_gc | fiber_chip_coupler.grating (fabricated) | 1.9 dB per coupler (half of fiber-to-fiber, derived), 1-dB BW 23 nm, peak about 1310 nm (Fig. 7), simulated 85 %, directionality 95 %, back reflection 0.7 % (21.5 dB), 0.3 dB fiber-height loss, stack / etch / period / fill factor / SWG period / taper / widths |
| cmp_lit_chen2017a_dual_etch_uniform_gc_design | fiber_chip_coupler.grating (design) | simulated peak about 69 % (Fig. 5), period 568 nm |
| cmp_lit_chen2017a_interleaved_trench_gc_design | fiber_chip_coupler.grating (design) | simulated max directionality 0.85, 70 / 120 nm trenches |

Not entered and why:
- Simulated directionality 0.71 of a single-etch grating on 220 nm SOI with 2 um BOX at 1310 nm (p.2): generic
  intro simulation, no specific design; not a row.
- Simulated directionality 0.98 at f1 = 0.15 (Fig. 3): an unselected design point; in the GC notes.
- Overlap integral 90 % and 80 % maximum for a uniform grating with a 9.2 um MFD fiber (the latter cited, ref. [15]);
  coupling strength alpha values (Table 1): no parameter; notes.
- Process-error losses (over 0.3 dB per 20 nm overlay error, 0.4 dB per 10 nm etch-depth error, p.7, simulated): no
  parameter for loss per process deviation; notes.
- Values of refs. [9], [10] (Na et al., Shi et al.) in the introduction: other works.

## lit:sarmientomerenguel2015 (Optica 2015, integrated polarization controller with 40 dB extinction range)

3 components / 25 metric rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_sarmientomerenguel2015_pol_controller | polarization.compensator | PER 20 dB (vertical) and 20 dB (horizontal) at 1550 nm, Fig. 6 ranges 18.7-21.3 / 20-23.5 dB over 1530-1570 nm, IL < 3 dB excluding coupling, 0.5 nm measured / 0.4 nm simulated PER > 16 dB bandwidth, core 490 x 260 nm, SU-8 5 um |
| cmp_lit_sarmientomerenguel2015_rotator | polarization.psr (test structure) | conversion 30-47 % from Fig. 6 single-rotator PER, length 20 um, trench widths / depths |
| cmp_lit_sarmientomerenguel2015_tpps | phase_shifter.thermo_optic | P_pi 44.9 mW (test structure) and 157.1 mW (in controller), > 2 pi range, heater 165 ohm, 1000 um, heater 2 um wide / 2 um gap / 100 nm |

Not entered and why:
- Rotator insertion loss about 0.7 dB: the sentence cites ref. [17] (Velasco et al. 2012); not entered.
- Total tuning power about 300 mW average and 700 mW peak (p.3): `power_consumption_w` and `tuning_power_mw` are not
  allowed for the polarization class (registry gap).
- Poincare-sphere coverage 98 % (estimate, p.4), PER range about 40 dB (span of the two states): no parameter; notes.
- Waveguide birefringence 0.45 and effective thermo-optic coefficients (mode-solver values, p.2): no parameter for an
  index difference in this class; notes. SiO2 / SU-8 / Si thermo-optic coefficients cited to ref. [18].
- Liquid-crystal phase shifter below 200 um and > 2 nm bandwidth (p.3): proposal; not entered.
- "Maximum PER reported so far" 10 / 20 dB (p.1): other works.

## Missing fab / facility orgs

- "nano-center CTU-IEF-Minerve" (lit:sarmientomerenguel2015 p.5 Acknowledgment, "The fabrication of the device was
  performed at ..."): fab and facility for all three sarmientomerenguel2015 rows. No registry entry or alias found
  (parent unit Institut d'Electronique Fondamentale exists as org_institut_delectronique_fondamentale). Fields left
  empty pending the org round.
- chen2017a "the nanofabrication cleanrooms at the University of Southampton" (p.6 Sec. 3): fab set to
  org_university_of_southampton; facility left empty because the cleanroom is not named (the registry has
  org_southampton_nanofabricaton_centre; see judgment call 4).

## Judgment calls for the auditor

1. noe1988: fiber-squeezer systems judged out of scope (active fiber actuators, not chip-scale, not passive). The
   integrated Ti:LiNbO3 retarder chip is `polarization.compensator`, following the merged LiNbO3 controllers (walker1990,
   noe2016, lin2022, gao2026); the registry `modulator.other` subtype names polarization converters, so a
   `modulator.other` row with attributes is the alternative if EO polarization controllers now belong to that family.
2. noe1988: the residual polarization-matching loss under closed-loop tracking (< 0.15 dB incl. 0.05 dB dither loss)
   entered as `pdl_db`, like the velha2016 compensated-output power spread; if not accepted, the row has no other
   metric and the component would be deleted (all values to notes / registry gap).
3. jinguji1996: the WINS and WDM rows are `design` rows built from the paper's own simulations; the fabricated
   counterparts are measured in earlier papers (values excluded). `fabricated` would apply only if the simulated
   designs are the fabricated ones, which the paper does not state. The WDM crosstalk values are plot readings of a
   lossless simulation (about +/- 2-3 dB).
4. chen2017a: fab University of Southampton from the stated place of fabrication; the unnamed "nanofabrication
   cleanrooms" not mapped to org_southampton_nanofabricaton_centre (likely the same facility, but not printed).
5. chen2017a: 1.9 dB is `derived` (halving of the fiber-to-fiber loss, done by the authors) with scope
   `loopback_half`; the 23 nm 1-dB width of the halved spectrum kept `measured`. Fill factor 0.3 = 1 - f1 - f2
   (unetched fraction of a dual-etch period) is `derived`; drop it if the tooth of a dual-etch grating should not be
   reduced to one number. 0.3 dB fiber-height loss entered as `misalignment_excess_loss_db` `author_estimate`.
6. sarmientomerenguel2015: TPPS tuning rates printed in rad/W converted to `p_pi_mw` (pi / rate, derived); the phase
   is the TE-TM polarization phase, not a single-mode phase (condition says so). The 0.5 nm bandwidth is `measured`
   (printed in the results, no trace shown); `author_estimate` is the alternative.
7. sarmientomerenguel2015: rotator PER read from Fig. 6 (-0.5 to -3.6 dB) converted to
   `polarization_conversion_efficiency_pct` 30-47 % (PER / (1 + PER), normalized to the total output), basis
   `extracted_from_figure` with the conversion in notes; per_db was not used because a -1 dB PER is not an extinction.
   Trench depths (about 230 / 250 nm, set by etch lag) are `design_target` as dimensions of unstated measurement.
8. sarmientomerenguel2015: Fig. 6 vertical-output points at 1530, 1540 and 1570 nm sit about 19 dB, below the text's
   "better than 20 dB" claim; entered as the figure range 18.7-21.3 dB with the text claim in notes.

## Registry gaps

- `retardation_voltage_v_per_rad` (or a Vpi for EO polarization transformers): noe1988 p.8 Eqs. (21)-(22), 15.7 V/rad
  (V_B) and 7.5 V/rad (V_C); walker1990 p.11 also printed such voltages. Definition: drive voltage per radian of
  retardation of a variable-eigenmode retarder, electrode in condition.
- `sop_residual_intensity` (linear) or `sop_error_rad`: noe1988 p.8 Imax 0.05 / < 0.01, 0.3 rad drift. Definition:
  residual normalized power in the orthogonal analyzer during endless tracking (or the SOP deviation angle).
- `poincare_coverage_pct`: sarmientomerenguel2015 p.4, 98 % (estimate). Definition: fraction of the Poincare sphere a
  polarization controller can reach.
- `tuning_power_mw` / `power_consumption_w` for class polarization: sarmientomerenguel2015 p.3, about 300 mW average,
  about 700 mW peak.
- `coupling_length_100pct_um` (directional-coupler 100 % coupling length Lc vs wavelength): jinguji1996 p.3 Fig. 4(a)
  (curve only).
- `coupling_length_um` / `arm_length_increment_um` for switch_fabric: jinguji1996 WINS L1 1.372 mm, L2 0.378 mm,
  dL 0.322 um (p.5).
- `overlay_error_loss_db_per_nm` (loss sensitivity to process deviations): chen2017a p.7, over 0.3 dB / 20 nm overlay,
  0.4 dB / 10 nm etch depth (simulated).
- `mode_overlap_pct` (grating output to fiber-mode overlap): chen2017a p.6, 90 % simulated.
