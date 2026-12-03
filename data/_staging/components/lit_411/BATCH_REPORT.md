# Batch lit_411 report

Papers: lit:munoz2019, lit:bahadori2019, lit:frey2006, lit:epping2015a, lit:epping2015. verified_on 2026-12-02.
Result: 14 components, 58 metric rows. `merge_component_staging.py data/_staging/components/lit_411 --dry-run`:
+14 components, +58 metrics, 0 errors (the three WARN lines name merged rows of other batches: guo2024a, ni2025b,
yang2018c).
Identity: page-1 titles of all five cached texts match their source rows; none is a correction or erratum. No
existing component rows for these papers. All texts clean (no garbled flag); munoz2019 Table I / II and the
bahadori2019 Table I are images, read from page renders (munoz2019 Table II also re-rendered at 4x from the PDF
into the scratchpad to read the reference column).

## munoz2019 (JSTQE 2019, SiN open-foundry overview): 1 component / 5 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_munoz2019_lx_sds_lic_wg | waveguide_platform.straight | 5 |

- Foundry / review paper (UPV, LioniX International, LIGENTEC, IMB-CNM, imec, VLC Photonics). Table II
  (p.3) lists per-technology wavelength, stack, width, bend radius, loss, group index and GVD with a Ref(s).
  column; every row cites a reference except LX-SDS-LIC (the cell is blank; the LX-SDS-HIC row above cites
  [62], Zhuang 2011, a high-index-contrast paper). Only that row is entered, as `author_estimate` platform figures
  (roeloffzen2018 precedent): < 0.1 dB/cm and n_g 1.46 at 1550 nm TE, width 1 um, stripes 35 nm, SiO2 8.0 um.
  Bend radius printed as infinity (not entered); stripe interlayer 0.5 um only in `core_material`.
- Not entered (rule 3, D259 / D408; cited): all other Table II rows (LX-SS [59, 60] / [61] / [36], LX-SDS-HIC
  [62], LX-ADS [59, 60], LX-SS-VIS / LX-DS-VIS [63, 64], LX-SS-NIR [65], LX-Box / LX-Buried [59, 60],
  LGT-AN800 / AN150 [48, 49], CNM-MINI / RIB / STRIP [26, 50, 51], CNM-VIS [66], BIOPIX300 / 150 [40]); 0.001 dB/m
  [36] and 0.067 dB/cm [48, 49] (p.2); LX PZT actuator < 4 mW per actuator ("calculated", refs. [99]-[101], p.9);
  CNM-VIS 0.16 / 0.34 um sections (Fig. 5, ref. [66]); application examples (OCT AWG [75], OBFN [86], OFDR chip
  [89], CORES [93], SCG [97, 98]).
- Not entered (platform-generic / no stated quantity): LGT heater "power consumption in the order of 120 mW, with
  0.5 mm long waveguides packed in less than 40 um", "within 3V envelope" (p.9 Outlook; uncited, but the phase
  shift it buys is not stated, so neither `p_pi_mw` nor `tuning_power_mw` with a stated range fits); thermo-optic
  tuners "several hundreds of mW", PZT 15 mm vs heater 2 mm, > 250 um heater spacing (p.9, in the cited PZT
  context); BIOPIX anti-reflective SiN 100 / 70 nm, lithography resolutions (150-200 nm DUV, 600 nm i-line,
  < 1 um mask aligner), wafer sizes 4-8 in, turnaround times (Table I).
- Fab: `org_lionix_international` on the LX-SDS-LIC row: Table I / II caption "Technologies are from LioniX
  International (LX)" and p.5 "LX technologies are produced either by mask or stepper lithography" (foundry named
  with the process). `process_name` "LX-SDS-LIC" as printed.

## bahadori2019 (JLT 2019, analytic optimal bends in SOI): 5 components / 22 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_bahadori2019_circ_l_r5 | waveguide_platform.bend | 4 |
| cmp_lit_bahadori2019_opt_l_r5 | waveguide_platform.bend | 5 |
| cmp_lit_bahadori2019_circ_u_r5 | waveguide_platform.bend | 4 |
| cmp_lit_bahadori2019_opt_u_r5 | waveguide_platform.bend | 5 |
| cmp_lit_bahadori2019_two_opt_l_u_r5 | waveguide_platform.bend | 4 |

- Simulation-only paper (3D FDTD, TE00, 400 x 220 nm Si strip in SiO2): all rows `row_kind design`, losses
  `simulated`. 90-deg bends: `bend_loss_db_per_90` (circular 0.0125 dB, optimal 0.0019 dB at R / R0 5 um);
  180-deg bends: `insertion_loss_db` per_component (circular 0.023, optimal 0.013, two cascaded optimal L-bends
  0.004 dB). Optimal L-bend min radius 3.28 um `derived` (1 / printed max curvature 0.305 um-1); optimal U-bend
  min radius 4.35 um as printed. R0 as `effective_bend_radius_um` (same end points as the circular bend).
- Wavelength: never stated (p.2 names C / L band only for material absorption) -> `band unspecified` on all
  loss rows.
- Not entered: loss-model coefficients a = 181.98 dB/cm, b = 2.49, am = 0.1315 dB, bm = 2.37 (power-law fit of
  FDTD data over R 2-15 um, Fig. 2; a and am are values at R = 1 um, i.e. outside the fitted range); Table I
  loss improvements (%) of optimal / Bezier / Euler / Hybrid L-bends for R 2-10 um (no registry parameter; absolute
  Bezier / Euler / Hybrid losses only on Fig. 6(d) / 7(d) / 8(d) linear plots with values near 0.002 dB, reading
  error comparable to the value); Bezier B = 0.2906, Hybrid r = 0.53 (cited optimum [22]), x0 / A / d curve
  parameters (in notes); alpha0 = 1 dB/cm assumption of Fig. 3(b); "typically 1-3 dB/cm" sidewall loss (cited).
- Fab / facility: none (no fabrication).

## frey2006 (SPIE 2006, CHARMS refractive index of Si and Ge): 0 components

- Material-property paper: absolute refractive index and dn/dT of Si (1.1-5.6 um) and Ge (1.9-5.5 um) at
  20-300 K, measured by minimum-deviation refractometry on bulk prisms (Si apex 20.0 deg, Ge 17.0 deg; faces
  38.1 x 28.6 mm) cut from one boule each (p.1-2), with temperature-dependent Sellmeier fits (Tables 5 and 10).
- Out of scope (D411): bulk mm-scale prisms, material-level values with no integrated or fiber-coupled component.
  Values reported but not entered, e.g. Table 2 Si n = 3.51113 (1.1 um, 30 K) to 3.54394 (1.1 um, 295 K),
  uncertainty about 1e-4 (Table 1), Sellmeier residuals 1e-4 to 1e-5 (p.2), plus Ge tables. `refractive_index`
  exists only for a named film of a component (waveguide_platform / fiber_chip_coupler / polarization).

## epping2015a (OE 2015, 470-2130 nm supercontinuum in thick Si3N4): 2 components / 8 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_epping2015a_sin_scg_wg_w800 | waveguide_platform.straight | 6 |
| cmp_lit_epping2015a_input_facet_lens | fiber_chip_coupler.edge | 2 |

- Waveguide h 1.0 x w 0.8 um, 5.5 mm: 1.3 dB/cm at 1064 nm `measured` (stated as measured at the pump
  wavelength, no data or method: method `unspecified`, polarization empty); A_eff 0.55 um2 and gamma 2.6 /W/m at
  1064 nm `simulated`; geometry. fan2021 precedent for the SCG waveguide as `waveguide_platform.straight`.
- Input facet: about 9 dB coupling loss with an aspheric lens, `per_facet`, `measured` (D167: per-facet value
  stated directly), 1064 nm, quasi-TM.
- Not entered: supercontinuum 470-2130 nm at -30 dB, > 495 THz (497 THz label), > 2.1 octaves (no parameter;
  `comb_span_nm` excludes supercontinua); dispersive-wave peaks 648 -> 635 nm vs pulse energy, blue band near
  480 nm above 248 pJ (Fig. 4); 610 +/- 25 pJ incoupled across widths (Fig. 5); damage threshold 1 nJ incoupled
  with 10 ps pulses ("other experiments", p.6); calculated D = 60 ps/(nm km) at 1064 nm (not converted, registry
  rule); zero-dispersion wavelengths 1010 / 1410 nm (w 0.70) and 990 / 1560 nm (w 0.80) (Fig. 1(b), simulated);
  nonlinear length 0.15 mm, dispersion length 0.37 m, effective length 5.1 mm, modelled dispersive waves 710 /
  2080 nm; n2 2.4e-19 m2/W and silicon gamma about 300 /W/m (cited, refs. [24], [15, 16]); < 0.1 dB/m and
  earlier SCG results (cited). Waveguides w 0.675-0.775 um (Fig. 4, 5) carry no registry value: no rows.
- Fab empty (no fabrication sentence; refs. [29, 30] cited for the technique; authors at four orgs, D80b / D154);
  `process_name` "TriPleX" (p.8 "provided here using the TriPleX platform").

## epping2015 (OE 2015, crack-free trench-filled thick Si3N4): 6 components / 23 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_epping2015_triplex_wg_d800 | waveguide_platform.straight | 4 |
| cmp_lit_epping2015_triplex_wg_d1000 | waveguide_platform.straight | 3 |
| cmp_lit_epping2015_triplex_wg_d1200 | waveguide_platform.straight | 4 |
| cmp_lit_epping2015_bend_w800_d800_r20 | waveguide_platform.bend | 4 |
| cmp_lit_epping2015_bend_w800_d1200_r20 | waveguide_platform.bend | 4 |
| cmp_lit_epping2015_bend_w500_d800_r20 | waveguide_platform.bend | 4 |

- Straight: cutback over 2.30 / 3.89 / 6.90 / 10.48 cm spirals, quasi-TM, SLD centred at 1560 nm: 0.37 / 0.45 /
  1.37 dB/cm for d = 0.8 / 1.0 / 1.2 um, widths 0.7-0.9 um pooled ("no variation" with width, so one row per
  depth). SEM widths 0.83 um (d 0.8) and 0.9 um (d 1.2) entered as `derived` unit rescales of SEM values (D157).
- Bends: simulated (FieldDesigner, finite element) at 1550 nm, quasi-TM, R = 20 um, as `prop_loss_db_per_cm` with
  "bend loss coefficient at bend radius 20 um" in condition (merged ectc / bend precedent): w 0.8 x d 0.8 um
  0.7 dB/m -> 0.007 dB/cm (`derived`), w 0.8 x d 1.2 um 1.2e-5 dB/cm, w 0.5 x d 0.8 um 2.9 dB/cm.
- Not entered: total coupling loss 13-15 dB (range over all measured waveguides of all three depths, D159: no
  single component); conclusion bound "below 0.01 dB/cm at R 20 um" (same simulations); w 0.5 x d 1.2 um bend and
  all other radii (Fig. 4(b) log plot only); ZDWs 1200 / 1420 / 1560 nm for w 0.8 um and d 0.8 / 1.0 / 1.2 um
  (Fig. 1, simulated; no parameter); about 10 nm ZDW blue-shift from the rounded shape (p.5); trench SEM w 0.8 x
  d 1.0 um (Fig. 3(a), trench not core); 250 nm per deposition step, 8 um thermal oxide, 8 um PECVD top oxide, 1150 C
  anneal (process, in `core_material` / `cladding`); yield: six 100 mm wafers without a crack (no parameter);
  absorption < 0.055 dB/cm and 0.32 dB/m (cited, refs. [18], [7, 8]).
- Fab empty: p.3 "we first etch trenches ... The trenches are then filled" is first-person, but the authors sit at
  University of Twente, LioniX BV and XiO Photonics BV and no sentence names the site (D80b, D154); p.4 passive.
  `process_name` "TriPleX" as printed (p.3). Ref. 20 ("TriPleX is commercially available through LioniX BV") not
  used for fab (Contract v7). No facility acknowledged (STW funding only).

## Missing fab / facility orgs

None. Orgs that would apply if the coordinator rules otherwise are all in the registry: `org_lionix_international`
(munoz2019, used), `org_lionix` (LioniX BV, epping2015 / epping2015a affiliation), `org_university_of_twente`,
`org_mesa_plus_institute_for_nanotechnology`, `org_xio_photonics`.

## Judgment calls for the auditor

1. munoz2019 LX-SDS-LIC row entered although the paper is a foundry review: the Table II reference cell is blank
   (the neighbouring [62] is a high-contrast paper). Alternative: delete as platform-generic (boes2023 /
   langrock2006 / alibart2016 Table III precedent) or as a typesetting omission of a citation.
2. munoz2019 fab `org_lionix_international` from the Table I / II caption + p.5 "LX technologies are produced ...";
   roeloffzen2018 (a LioniX overview of devices) kept fab empty. Alternative: fab empty with the foundry in notes.
3. epping2015 bends: `row_kind design` because no R = 20 um bend of these cross-sections is stated on the chip
   (w 0.8 um lies inside the fabricated 0.6-0.9 um range; D80e would make them `fabricated` if the spirals'
   bends count).
4. epping2015 / epping2015a fab empty despite LioniX co-authors and the TriPleX name; first-person "we etch" with
   authors at three or four orgs.
5. epping2015a 1.3 dB/cm kept `measured` (paper says measured; no structure, data or method shown) and the 9 dB
   facet loss `measured` under D167; either could be `author_estimate` under D418 / D437.
6. bahadori2019 180-deg bends as `insertion_loss_db` per_component (whole U-bend) rather than halving into
   `bend_loss_db_per_90`; R0 entered as `effective_bend_radius_um` for the variational bends.

## Registry gaps (skipped value + locator + proposed definition)

- `supercontinuum_span_nm`: epping2015a 470-2130 nm at -30 dB (p.5 Fig. 3(a)); "full spectral extent of a
  supercontinuum at the stated level (level, pump, pulse energy, length in condition)". `comb_span_nm` excludes
  supercontinua by definition.
- `zero_dispersion_wavelength_nm`: epping2015 1200 / 1420 / 1560 nm (p.3 Fig. 1), epping2015a 990 / 1560 nm
  (p.4 Fig. 1(b)); "wavelength where the group-velocity dispersion of the stated mode crosses zero (simulated /
  measured, mode in condition; two ZDWs as value..value_max or one row each)".
- `bend_loss_reduction_pct`: bahadori2019 Table I (p.8); "loss reduction of a shaped bend relative to the circular
  bend of the same end points, %". Low priority.
- `damage_threshold_pj`: epping2015a 1 nJ incoupled with 10 ps pulses (p.6); "highest incoupled pulse energy
  without waveguide damage (pulse width in condition)". Low priority.
