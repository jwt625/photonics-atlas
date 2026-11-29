# gf_06 registry back-fill (D851), 2026-11-29

Input: `rows.csv` (97 skipped values, 40 papers, gissibl2016 to he2018). Output: `patch.yaml` (133 `add_metrics` on 81
existing components), 2 new component rows with 13 metrics written directly into `components.csv` /
`component_metrics.csv` (which also carry the 81 touched components and all their current metric rows, unchanged).
Validated on a scratchpad copy: patch 133 changes, re-run 0 changes, `merge_component_staging.py --replace --dry-run`
0 errors (2 pre-existing duplicate warnings: guo2024a exc02-m11 / m7, ni2025b pimmwc-m18 / m4, not from this batch).

Totals: 94 of 97 rows entered (some as several metric rows, see below), 3 skipped; 9 extra values found during the
back-fill; 2 new components. Metric ids below drop the `cmp_lit_<paper_id>_` prefix; `rNNNN` = rows.csv row_id.

## Per paper

- **gissibl2016**: r5193 (43 nm RMS) and r5194 (flat films < 10 nm RMS) **skipped**: p.3 gives the roughness for
  "lenses fabricated with a layer-by-layer distance of 400 nm" and for flat films; the paper's lenses use 200 nm
  (spherical / toric, upper part) or 100 / 50 nm (shapers) surface layer distances (p.7-8), so no component row is the
  measured sample (D159, as the existing component notes already say).
- **giuntoni2009**: bragg_d80_w1p6-m12 center_wavelength_nm 1549 nm (r724, measured, p.6 Fig. 6). Not entered: the
  deep-grating Bragg wavelength (about 1540 nm) is only readable off Fig. 5(c).
- **giuntoni2012**: tapered_bragg_drop_filter-m10 dispersion 500 ps/nm (r1761; `author_estimate`: the 500 ps over the
  1.2 nm band would give about 420 ps/nm, derivation not stated; wavelength inferred 1535.4 nm); m11 group-delay span
  500 ps (r2753, measured); m12 250 ps per grating pair (r2754, derived = 500 / 2). Not entered: tunable added delay
  0-440 ps at 1535.8 nm (p.4) - relative delay, `group_delay_ps` is absolute; coordinator may decide.
- **goh1999**: intersection-m2 crossing angle about 30 deg (r1369). **goh2001**: intersection-m2 about 30 deg (r1361).
- **golshani2021**: sidewall roughness < 1.3 nm rms AFM (r5236) on both waveguide rows (pvd_sin_wg_cband-m11,
  pvd_sin_wg_oband-m7), as the sidewall angle of the same sentence.
- **goncher1996**: vcsel_16um_linear-m12 / m13 differential QE 70 % (100 K) / 80 % (6 K) (r1672 / r1673); extra m14
  > 100 % near threshold near 150 K (p.2).
- **gopinath2007**: scowl_mll_b-m12 pulse energy 62 pJ (r4734, derived 489 mW / 7.92 GHz). r4957 coatings entered on
  all five devices (fabrication section common to all): back facet 95 % and front facet 8 %, `design_target`, 980 nm
  inferred (a-m6/m7, b-m13/m14, c-m6/m7, d-m6/m7, e-m7/m8).
- **groote2016**: tp_op_led-m4 confinement 38 % simulated (r988; band unspecified, the sentence ties it to pump
  absorption at 1310 nm).
- **govdeli2025**: absorbed fraction (3D-FDTD, PIN, TE): vis_pin_100-m7 > 88 % 400-570 nm (r14), m8 about 40 % at
  700 nm (r15; all Fig. 1(c) traces end near 0.4); nir_pin_200-m11 > 55 % 600-768 nm (r16), m12 16 % at 960 nm (r17).
  TE / TM EQE ratio: vis_pn_50-m16 < 0.48 dB, m17 < 2 dB (r4267 / r4268); nir_pn_200-m19 < 1.4 dB, m20 < 3 dB
  (r4269 / r4270). The Fig. 10 TM devices are PN; the TE spectra are those of Fig. 4(a), adapted from the authors' CLEO
  abstract (D408): the ratio itself is this paper's own and is entered, `derived`, with that caveat in notes (coordinator
  may overrule under D408 "values computed from them"). Not entered: VIS-PD geometry at L = 200 um absorbing < 3 %
  beyond 880 nm (Fig. 9(b), no such component row).
- **grottke2020**: mems_l150_del280-m14 / m15 mechanical Q 1132 (vacuum) / 15 (air) (r3480 / r3481); m16 switching
  energy 0.022 pJ (r5866, printed 22 fJ, `author_estimate`); VpiL m17 0.084 (r6447), mems_l210_del150-m10 0.042
  (r6446), mems_l250_del450-m11 0.113 V cm (r6445), all `derived` (printed Vpi x Lpt); extra mems_l250_del450-m12
  pull-in voltage 18.4 V (`author_estimate`, p.8).
- **gu2020**: r2918 (range 180-480 nm) entered as one design row per device: airhole_d180 / d240 / d300 / d360 / d420
  / d480 -m3. Extra: hole diameter 300 nm on the four location-series rows (airhole_d300_dl0p0 / 0p5 / 1p5 / 2p5 -m2) and
  ring_airhole_d300-m10. Fano slope rate ring_airhole_d300-m11 404.9 dB/nm at 1599.03 nm (r5575), ring_control-m9 about
  100 dB/nm (r5576).
- **gu2021**: tpc_nanobeam-m12 / m13 hole diameters 154 / 94 nm SEM (r2924 / r2925); tpc_design_lambda400-m7 / m8
  170 / 90 nm design (r2926 / r2927), m9 mode volume about 0.53 (lambda/n)^3 simulated (r3784); tpc_nanobeam-m14 / m15
  Fano SR 10.78 / 10.07 dB/nm (r5573 / r5574; locator p.5 Fig. 3(d)).
- **guan2014**: psr_double_etch_dc-m20 gap 200 nm (r2652, printed 0.2 um), m21 bend radius 5 um (r3549), m22 length
  21 um ridge L5 (r5418), m23 taper L3 3 um (r5946, p.4).
- **guan2014a**: dc_pbs-m6 coupling length 10 um (r1192), m7 gap 220 nm (r2647); psr_1310-m14 crosstalk > 20 dB
  1290-1330 nm (r1399, `derived` as the GC-normalized IL rows).
- **guan2018**: ecl-m13 RSOA internal loss 12 1/cm (r3131, `author_estimate`: "extracted", method not shown);
  rsoa_ssc_butt-m6 / m7 misalignment excess loss 1.2 dB vertical / 0.5 dB horizontal at 0.5 um, 3D FDTD, per_interface
  (r3648 / r3649).
- **guarino2007**: ln_ring_r100-m20 LN film surface roughness 4 nm RMS after Ar+ smoothing, AFM (r5213; locator p.7
  Methods).
- **guerber2018**: pbs_phase_dc-m9 Lc 30 um (r1187), m10 Lpc 18 um length_um (r1188), m11 gap 600 nm (r2643), m12
  S-bend radius 40 um (r3543), m13 taper Lt 6 um (r5940); all design (3D-FDTD optimized), p.2 Sec. II.
- **guillentorres2014**: ring_37p7mm-m7 excess loss per pass 0.8 dB (r5299, `author_estimate`; includes coupler,
  bends, tapers; excludes the MMWG propagation loss).
- **gundlapalli2022**: r1590 data rate >= 25 Gb/s (open eye) entered on all 16 APD rows (stated for "all device
  types"; Fig. 7 shows w200 / j300): apd_wXXX_jYYY metric numbers m17-m27 (see patch.yaml).
- **guo2016b**: sin_ring_100ghz-m3 D2/2pi 1000-2000 kHz (r1523, printed 1-2 MHz, `derived`).
- **guo2017a**: benes_16x16-m8 group delay about 45 ps (r2773), m9 dispersion 300 ps/nm all-cross path (r1771);
  1557.89 nm inferred.
- **guo2018**: r4147 / r5077 / r5098 belong to the 1.0 x 2.3 um2 waveguide (p.5: "generated in a waveguide with the
  cross-section of 1.0 x 2.3 um2"), not the 0.87 um-high row the report implied -> **new component**
  `cmp_lit_guo2018_sin_dw_wg_h2p3_w1p0` (frequency_converter.other, sin, fab org_epfl / facility CMi as the sibling
  row): m1 mid-IR output about 0.1 mW after the 2.5 um long-pass filter (derived from ~100 uW), m2 repetition-beatnote
  SNR > 70 dB, m3 linewidth about 50 kHz (RBW 10 kHz), m4-m6 core 2300 nm, width 1000 nm, length 5000 um. Not entered:
  CW-OPO heterodyne beat SNR > 20 dB / linewidth < 50 kHz (heterodyne, excluded by the rf_beat_snr_db definition).
- **guo2021**: heater_ps-m9 confinement up to 87 % in the Si3N4 core (r976; on the waveguide / heater cross-section row:
  no Si3N4 waveguide row, and on the laser row it would read as active-region confinement); ecl-m13 frequency-noise
  white floor 800 Hz2/Hz at 1537 nm (r2370), m14-m16 OSNR 75 / 70 / 72 dB (r4064-r4066).
- **guo2023**: mll-m10 pulse energy >= 2.6 pJ (r4726, `author_estimate`, two-pulse assumption; intro prints > 5 pJ).
- **guo2024a**: min feature 100 nm on exc01-m34 and exc02-m25 (r3615).
- **guzman2017**: ec_mll_1ghz-m14 RF SNR > 30 dB passive (r5082; conclusion prints > 20 dB), m15 > 50 dB hybrid
  (r5083; abstract prints > 40 dB), m16 RF linewidth 398 kHz (r5110), m18 round-trip passive loss about 26.75 dB
  (r5285, design estimate); extra m17 hybrid RF linewidth about 1.1 Hz (RBW-limited, p.3).
- **guzman2019**: mcpmll_100ghz-m18 about 400 kHz (r5106), m19 150 kHz best (r5107), m20 350 kHz at 25 GHz (r5108,
  abstract only), m21 < 1 Hz hybrid (r5109).
- **gyger2020**: si3n4_wg_5mm-m8 neff 1.85, m9 Aeff 1.2 um2 (r1897 / r3709; FEM; 1550 nm inferred).
- **hadijelhouati2019**: sgd_uniform_tap-m5 25 periods (r3873).
- **hakobyan2025**: dp_qcl_comb-m10 max operating temperature >= 323.15 K (r3394; 50 C is the highest measured
  temperature, qualifier ge).
- **halir2016**: swg_mmi_74p-m15 74 periods (r3868); extras swg_mmi_72p-m5 72, swg_mmi_76p-m5 76 periods, swg_mmi_74p-m16
  30 taper periods (Table 1).
- **hamaguchi2018**: ci_6um-m6 / ci_8um-m2 aperture 6 / 8 um (r127 / r128). Jth (r6094 / r6093): **pairing
  corrected** - p.4 prints 139 / 141 kA/cm2 for 6 / 8 um "respectively", the abstract gives 141 kA/cm2 for the 6 um
  device, and 40 mA / (pi (3 um)^2) = 141, 70 mA / (pi (4 um)^2) = 139 kA/cm2: entered ci_6um-m7 141000 and ci_8um-m3
  139000 A/cm2, conflict in notes (D417). Not entered: curved-mirror lenslet RMS roughness 0.2 nm (p.3;
  surface_roughness_rms_nm is not allowed on laser).
- **hamrouni2024**: r2806 / r2807 GVD: the converter waveguide had no row (rule 9) -> **new component**
  `cmp_lit_hamrouni2024_ppln_scg_wg` (frequency_converter.shg, lnos_rib, facilities SNF / SNSF as the facet row): m1 GVD
  20 ps2/km at 2050 nm, m2 < 5 ps2/km at the SH (1025 nm inferred), both simulated (fs2/mm = ps2/km, same number), m3-m7
  length 5000 um, width 1520 nm, film 931 nm, etch 608 nm, poling period 6.30 um (design).
- **han2015**: switch_unit_cell-m13 pull-in 24 V (r4711), `simulated` (analytic Eq. (2), same basis as the 179 kHz
  resonance m9; rows.csv suggested author_estimate).
- **han2018**: hole_crossing-m3 hole diameter 80 nm (r2939; Table 1 r1 = r2 = 0.040 um is in the extracted text,
  doubled, derived).
- **hausmann2014**: scd_ring_opo-m4 / m5 comb span 165 nm (20 lines, ~1598 nm pump) / 75 nm (10 lines, ~1552 nm pump)
  (r901 / r902), m6 slope efficiency about 2 % (r5545, `author_estimate`, in-waveguide inferred powers).
- **hazan2022**: fp_ba_1200x100-m8 / m9 internal loss 5 / 16 1/cm at 20 / 80 C (r3114, two endpoint rows of the printed
  range), m10 Jth 350 A/cm2 best, RT (r6080). Not entered: amplifier internal loss < 5 cm-1 (p.5; internal_loss_per_cm
  is laser-only).
- **gondarenko2009**: r1879 neff about 1.75 **skipped**: p.2 states it for a single-mode waveguide at the 744 nm film
  thickness, while the ring row is 644 nm high (D159); no wavelength either.
- **he2018**: gap 50 nm on te0_blocking_filter-m10 (p.3) and te1_blocking_filter-m11 (p.4) (r2616).

## For the coordinator

1. guan2014 psr_double_etch_dc-m11 `length_um` 19 um is the L2 coupling section: now fits `coupling_length_um`
   (re-key; not changed here, add-only batch).
2. govdeli2025 pdl rows rest partly on the D408 Fig. 4(a) TE spectra (see above); delete m16 / m17 / m19 / m20 if
   the ratio counts as computed from excluded values.
3. guo2018 and hamrouni2024 new components (rule 9 now met); giuntoni2012 relative delay 0-440 ps left out.
4. No missing orgs; no e-mail or street addresses copied.
