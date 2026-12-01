# lit_363 batch report

Distilled 2026-11-30. Papers: lit:soraceagaskar2019, lit:mckenna2020, lit:fukuda2005, lit:chen2014b. Totals: 49
components, 198 metric rows. Validator: `merge_component_staging.py data/_staging/components/lit_363 --dry-run` ->
+49 components, +198 metrics, 0 errors (the two WARN lines name rows of other batches).

Page-1 titles match the source rows for all four papers; no erratum, no other paper. mckenna2020 is the arXiv v1
(2020-05-02) of the listed Optica 2020 paper (kept, noted in component notes). Table values of soraceagaskar2019 and
chen2014b were read from the page renders (the text layer drops the table bodies); figure readings from the embedded
images with axis-grid calibration (helper script in the session scratchpad only).

## lit:soraceagaskar2019 (SiN and alumina platforms UV to SWIR, IEEE JSTQE 2019): 34 components, 108 metrics

Fab `org_mit_lincoln_laboratory` on every fabricated row: "All devices reported in this paper were fabricated using a
production-class 200-mm-diameter-wafer silicon toolset housed in MIT-LL's Microelectronics Laboratory" (p.2 Sec. II).
`process_name` per module ("MIT-LL 200-mm silicon toolset (90-nm-node line), <module>"), module names as printed.

| group | components | metrics |
|---|---|---|
| 200 nm LPCVD SiN, 1550 nm: loss ring R 100 um, TO-test ring, 1.5 um straight waveguide, bends (R 50 / 100 / 150 um), adiabatic 3-dB coupler, crossing, edge coupler, star coupler | 8 | 24 |
| TiN thermo-optic phase shifters, BOX 3 / 5 / 10 um (Table IV; Tables V / IX on the 5 um row) | 3 | 11 |
| thermo-optic asymmetric MZI ("MZM", switch_fabric.other, D158) | 1 | 4 |
| 100 nm LPCVD SiN straight waveguides, widths 250 / 500 / 1100 nm x bottom / top layer (Table I) | 6 | 31 |
| 100 nm PECVD SiN straight waveguides 250 / 500 / 1100 nm (Table II) | 3 | 13 |
| 633 / 1092 nm libraries: bends, in-plane crossings, out-of-plane crossings, edge couplers (Tables VII, VIII) | 8 | 12 |
| alumina 405 nm: straight 510 / 610 nm (Fig. 9), bend R 80 um, crossing, designed edge coupler | 5 | 13 |

Values not entered and why:
- Alumina loss vs wavelength (Table III, Fig. 8; 3.13 / 2.89 dB/cm at 371 nm etc.), the Fig. 9 710 nm points (equal to
  Table III) and the alumina bulk TO coefficient 2.75e-5 RIU/C: "originally reported in [12]" (authors' APL Photonics
  paper), D259 / D408.
- Heater thermal crosstalk (< -12 dB within 50 um, > -20 dB at 2 mm, 7 Hz bandwidth at 1500 um, Fig. 12; Table V
  -15 dB at 500 um): restated from ref. [25] (authors' CLEO 2018 paper) and no phase_shifter crosstalk parameter.
- Focusing grating couplers (633 / 1092 nm: ~40 um focal spot, 9 x 2.5 / 9 x 3.8 um spot, 40 / 47 deg): cited to
  ref. [18]. Fig. 16(d) ion-trap chip and Fig. 19 interleaver filter: reproduced from [18] / [28]; no values.
- MDM multiplexers (Table VI "1-to-5 mode TE design and 1-to-3 mode TM design with < -15 dB crosstalk"): which design
  the bound belongs to is ambiguous (D159); no row (no other metric).
- 633 nm adiabatic coupler "< 3 % splitting variation" and alumina designed 3-dB splitters "simulated splitting
  variation < 3 %": no stated wavelength span, so `coupling_variation` (defined over a wavelength span) does not fit;
  no rows. Star coupler "6 % splitting variation": same, in notes.
- Power taps (633: "Tunable (30-90 %)"; 1092: "5-95 %, 10-90 %"): design families, no per-device value. Directional
  coupler "Tunable", tunable ring filter (Fig. 18), ring filter banks / delay-line interferometer (Fig. 20): no numbers.
- Table VII "~0.3 dB/cm for 0.5 um" and Table VIII "< 0.1 dB/cm for 1.1 um": layer not named (Table I has both
  layers), notes on the bottom-layer rows (D159).
- Predicted scattering-only losses (2D model: TM 0.1 / 0.001 dB/cm, TE 0.6 / 0.01 dB/cm at 634 / 1092 nm, the ~6 vs
  18 dB/cm 405 nm estimate) and the ring-predicted per-bend losses (~0.003, 0.005, 0.08 dB, p.10): model values that
  are not a device's loss.
- AFM sidewall roughness (SiN 1.54 nm rms / 30 nm correlation; alumina 5.9 nm / 60 nm): "the waveguide" not tied to a
  width row; in notes.
- Sellmeier fits (LPCVD / PECVD SiN, SiO2, Al2O3), effective TO coefficient 2.26e-5 and nitride TO 3.80e-5 RIU/C,
  2-pi tuning voltage 9 V (Table V), MZM "phase control range > 2 pi", single-mode cut-off width fits: no matching
  registry parameter (or material, not component).
- Fig. 3 power sweep (loss change within about +/- 0.15 dB/cm up to about 26 dBm) and Fig. 15 measured bend loss in
  dB/cm: covered by the entered text / table values.

Missing orgs: "MIT-LL's Microelectronics Laboratory" (p.2 Sec. II; in-house trusted-foundry line of the fab org, not
a shared user facility, so not entered as `facility_org_ids`; not in the registry). Coordinator may decide whether it
is a facility org.

## lit:mckenna2020 (cryogenic microwave-to-optical conversion, LN on sapphire, arXiv v1 of Optica 2020): 2 components, 16 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_mckenna2020_coupled_racetracks | resonator.coupled_rings | 14 |
| cmp_lit_mckenna2020_gc | fiber_chip_coupler.grating | 2 |

Fab `org_stanford_university` ("We fabricate the device", p.3; all authors Stanford, D72). Facilities
`org_stanford_nano_shared_facilities` + `org_stanford_nanofabrication_facility` ("Part of this work was performed at
the Stanford Nano Shared Facilities (SNSF) and Stanford Nanofabrication Facility (SNF)", p.8; pre-merger names D80d).
Niobium-deposition help from named individuals and NTT Research support: not facilities (staff thanks / funding).

Values not entered and why:
- Transducer metrics (on-chip photon-number efficiency 6.6e-6, off-chip 3.9e-7, normalized 9.5e-8 / 8.2e-7 per uW,
  3-dB conversion bandwidth ~20 MHz, g0/2pi 1.2 kHz, Stokes / anti-Stokes selectivity 24.2 dB, single-resonance
  penalty 24.2 dB, 20 Hz pair-rate estimate): electro-optic transduction, EO-atlas candidates (rule 2, D168
  precedent); no registry parameter for microwave-to-optical efficiency.
- Microwave LC resonators (6.801 GHz, kappa_c, total Q 200-700 / 2000-3000, Q > 100,000 without oxide, acoustic FSR
  6.2 MHz): not photonic components.
- Fig. 3 avoided crossing (46 pm splitting at -65 V): different chip (Fig. 3 caption).
- Simulated impedance ~300 ohm, filter suppression ~110 dB (setup), background count rate 4.8 kHz (setup).
- Typo kept out: p.4 prints "6.6 x 10^-6 dB" for a linear efficiency (abstract and outlook print 6.6 x 10^-6).

Missing orgs: none.

## lit:fukuda2005 (four-wave mixing in Si wire waveguides, Opt. Express 2005): 8 components, 31 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_fukuda2005_si_wire_400x200 | waveguide_platform.straight | 5 |
| cmp_lit_fukuda2005_ssc | fiber_chip_coupler.edge | 6 |
| cmp_lit_fukuda2005_fwm_l1p58cm / l0p74cm / l0p45cm / l0p35cm | frequency_converter.other | 4 each |
| cmp_lit_fukuda2005_ring_r5 | resonator.ring | 3 |
| cmp_lit_fukuda2005_si_wire_old | waveguide_platform.straight | 1 |

Fab empty on all rows: passive "were fabricated on SOI wafer", details cited to ref. [7]; all authors NTT (D80b).

Values not entered and why:
- n2 = 9e-18 m2/W (measured on 0.74 cm, Fig. 6) and dng/domega = 6.5e-16 (mode solver): no registry parameter
  (`nonlinear_gamma_per_w_m` would need arithmetic with the simulated A_eff and an assumed wavelength).
- 3-dB-down detuning bandwidth "over 50 nm" (0.35 cm): no bandwidth parameter on frequency_converter.
- FWM enhancement of about 8 dB in the R 5 um ring (Fig. 7): no parameter.
- 10 Gb/s wavelength conversion in the 5.18 cm wire (Fig. 8-9; abstract and Fig. 8 caption print 5.8 cm, Sec. 2.6
  prints 5.18 cm): `data_rate_gbps` is not allowed on frequency_converter; no other metric, so no row.
- Fig. 4 maximum (about -28 dB at about 12 dBm pump): pump-power reference plane on the x-axis not stated (Sec. 2.2
  quotes +7 dBm at the wire entrance); not entered.
- Calculated crosstalk / efficiency projections (Fig. 10: -26 dB for 2 cm / 1 dB/cm / 10 mW; -4.8 dB for 5 cm / 0.5
  dB/cm / 50 mW; ~-5 dB practical limit) and L_coh values: model of hypothetical devices.

Missing orgs: none.

## lit:chen2014b (Ge p-i-n PD with Si contacts, JLT 2015): 5 components, 43 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_chen2014b_si_lpin_w0p5 | photodetector.ge_waveguide | 19 |
| cmp_lit_chen2014b_bl_vpin_w0p8 | photodetector.ge_waveguide | 12 |
| cmp_lit_chen2014b_si_lpin_w0p4 / w0p6 / w0p7 (Fig. 10) | photodetector.ge_waveguide | 4 each |

Fab `org_imec` on the Si-LPIN rows ("implemented in IMEC's fully integrated Si Photonics Platform", p.1 Sec. II),
`process_name` "IMEC fully integrated Si Photonics Platform (process flow of ref. [11])". The IEEE download stamp on
every page was ignored.

Values not entered and why:
- Wafer-scale responsivity yield (91 % above 0.95 A/W, Fig. 6): no yield parameter. Fig. 6 contour colours: not
  values. Std-dev panels of Fig. 8 / Fig. 10: no printed numbers.
- Relative statements (photocurrent ~2.5x, dark current 3x lower than BL-VPIN): relative only.
- Electric-field simulation (Fig. 2, > 1e4 V/cm): not a component metric.

Missing orgs: none.

## Judgment calls for the auditor

1. chen2014b BL-VPIN reference PD: fab left empty (the platform sentence names the Si-LPIN devices; "our BL" baseline
   PD of the same imec platform is likely but not stated). Rule on adding `org_imec`.
2. chen2014b Fig. 10 width series: labels assigned to devices 01-04 by left-to-right order in each bias group
   (consistent with the text trend); values Hz -> GHz `derived`. Fig. 5 / Fig. 8 values that only appear as figure
   labels in A or Hz are `derived`; values the text prints in nA / GHz are `measured`. `wafer_prober` method assumed
   for "wafer-scale" data (probe set-up not described).
3. fukuda2005 Fig. 5 length series: 0.74 / 0.45 / 0.35 cm efficiencies are figure readings (+/- 0.5 dB) converted to %
   and kept `extracted_from_figure`; the 1.58 cm row uses the printed -34 dB (`derived`, abstract "about -35 dB" in
   notes). Auditor may prefer to drop the read-off rows.
4. fukuda2005 SSC coupling losses entered `measured` per_coupler (D167) although the SSC design is cited to the
   authors' ref. [4]; the losses carry no citation.
5. soraceagaskar2019 R 100 um ring: q_intrinsic, q_external and the 0.2 dB/cm loss `author_estimate` (regime stated
   "slightly over-coupled", D403). The printed linewidth 300 MHz and loaded Q 450,000 are mutually inconsistent at
   1553 nm; both entered as printed with a note.
6. soraceagaskar2019 Table I values attributed as "preliminary results first reported in [18]" (SPIE 2018, same
   authors): kept as a journal extension of a conference paper (D408). Alumina Table III dropped (journal paper [12]).
7. soraceagaskar2019 MZM insertion loss "~0.4 dB/device": scope `unspecified`. Thermo-optic phase shifters: wavelength
   1550 nm inferred (heater module only on the SWIR platform); the 5 um BOX row carries both Table IV (200 mW, 9 kHz)
   and Table IX / V (206 mW, 9.4 kHz) values.
8. soraceagaskar2019 alumina designed edge coupler (~3 dB/facet expected): `row_kind design`, `author_estimate`, fab
   empty (fabrication of that design not stated).
9. mckenna2020 Table 1 kappa rows `measured` (table titled measured parameters; extraction method not described,
   D403 check). Printed kappa_a = 923 MHz does not equal kappa_a,i + kappa_a,e = 797 MHz (mode b sums correctly);
   entered as printed with a note. GC per-coupler 9-15 dB range kept as `author_estimate` ("based on our previous
   experience"); auditor may drop it as prior-work based.

## Registry gaps (skipped value + locator + proposed definition)

- `n2_m2_per_w` (waveguide_platform / frequency_converter): fukuda2005 9e-18 m2/W, p.5 Sec. 2.4, Fig. 6. "Nonlinear
  refractive index of the guided mode as extracted by the paper (method in condition)".
- `conversion_bw_3db_nm` (frequency_converter): fukuda2005 > 50 nm for 0.35 cm, p.4 Sec. 2.3. "3-dB width of the
  conversion efficiency vs pump-signal detuning".
- `data_rate_gbps` on frequency_converter: fukuda2005 10 Gb/s conversion, p.6-7 Sec. 2.6.
- `resonant_enhancement_db` (frequency_converter / resonator): fukuda2005 ~8 dB, p.6 Sec. 2.5.
- `thermo_optic_coefficient_per_k` (waveguide_platform): soraceagaskar2019 2.26e-5 RIU/C effective, p.4 Sec. II.A.2.
- `v_2pi_v` (phase_shifter): soraceagaskar2019 9 V, p.9 Table V. "drive voltage for a 2 pi phase shift".
- `mw_to_optical_efficiency` (EO transducer, EO atlas): mckenna2020 6.6e-6 on-chip, p.4 Sec. 3.
