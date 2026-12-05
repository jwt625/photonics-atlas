# Batch lit_449 report

Distilled 2026-12-04. Papers: lit:shalaginov2021, lit:mahajan2021, lit:zhang2009, lit:he2020. Totals: 8 components /
113 metrics (zhang2009 4 / 56, he2020 3 / 47, shalaginov2021 1 / 10, mahajan2021 0 / 0). Dry run
(`merge_component_staging.py data/_staging/components/lit_449 --dry-run`): 0 errors, no warnings for this batch (the
three duplicate-value warnings printed belong to merged rows of other papers). Helper script: scratchpad
`lit_449/build.py` (writes both CSVs).

Page-1 title check: all four cached texts are their source rows' papers. shalaginov2021 is the arXiv v2 preprint
(1911.12970, with an MIT Lincoln Laboratory distribution-statement header) of the Nature Communications paper.
mahajan2021 is the JLT version (printed Vol. 40 No. 2, Jan. 2022; published online 2021-08-13, invited paper).
zhang2009 is the JSTQE paper (printed Vol. 16 No. 1, Jan./Feb. 2010; online 2009-11-13). he2020 is the JLT paper
(Vol. 38 No. 17). No garbled pages flagged; zhang2009 Tables I-III and he2020 Table I are images, read from the p.6 / p.7
renders.

## zhang2009 (4 components / 56 metrics)

- `cmp_lit_zhang2009_rotator_{40,60,80,100}um` (`polarization.psr`, pure rotator; `soi`): two-layer mode-evolution
  rotator in 400 nm SOI, vertical input waveguide 200 x 400 nm, horizontal output 400 x 200 nm. One row per
  fabricated transition length (sibling designs); the two launch conditions (TE or TM into the vertical waveguide) are
  metric conditions.
- Per row: Table II TE-to-TM PER and fiber-to-fiber total IL, Table I TM-to-TE PER and total IL, Table III mean TE-to-TM
  PER (repeated measurements of one sample series; repeat count not printed), "< 1 dB" transition-region loss
  (`per_component`, `reference_structure`, `derived`), geometry (length, 200 / 400 nm widths, 400 nm Si, 200 nm second
  etch, 2 um BOX, 2 um HDP SiO2).
- 40 um row only: 3D-FDTD PER 14.6 dB (TM-to-TE) and 15.1 dB (TE-to-TM) at 1550 nm (`simulated`), Fig. 15 C-band total IL
  2.5-3 dB, top-layer tip < 20 nm (SEM, `min_feature_nm`, measured). Its Table II PER (15 dB) carries the Fig. 15
  wavelength span 1530-1570 nm as stated; the other table rows carry 1530-1570 nm with `wavelength_inferred` (ASE band of
  the setup; tables print no wavelength).
- Not entered: the set-wide ranges "rotator contributed 0.5-0.8 dB" (TE-to-TM) and "5-6 dB" (TM-to-TE) (span all four
  lengths, no per-device attribution; component notes); Table II minus 2.5 dB gives 0.5 / 0.4 / 0.8 / 0.0 dB, which does
  not reproduce the printed range (100 um total equals the 2.5 dB term; noted on that row); the about 2.5 dB reference
  (lensed-fiber coupling + 3 mm horizontal waveguide) as its own edge-coupler row (the 180 nm end tapers have no
  isolated value and the reference's taper / polarization are not stated); about 60 nm layer misalignment (no
  parameter, in notes); Fig. 9 / Fig. 10 simulated length and wavelength dependence (curves only; the text gives only
  "< 2 dB / < 1 dB ER decrease over 1450-1750 nm" and "2 dB ER drop at +60 nm misalignment"); comparison values for NTT,
  MIT and Pirelli rotators in the introduction (cited, rule on cited values).
- Fab empty: "were fabricated on a silicon-on-insulator wafer" (p.5, passive), no org named; all authors at A*STAR IME.
  No facility.

## he2020 (3 components / 47 metrics)

- `cmp_lit_he2020_fork1_edge`, `cmp_lit_he2020_fork2_edge`, `cmp_lit_he2020_dual_trident_swg_edge`
  (`fiber_chip_coupler.edge`, `soi`, 220 nm Si / 3 um BOX / 2 um PECVD SiO2, single EBL + ICP).
- Measured per row: loss at 1550 nm (1.25 / 1.49 / 1.82 dB per facet), minimum loss (`statistic: best`, 1.0 dB at
  1579 nm / 0.7 dB at 1596 nm / 1.59 dB at 1581 nm), loss < 2 dB over the printed "2-dB bandwidth" spans
  (1514-1628 / 1526-1628 / 1536-1628 nm), `wdl_db` (Table I fluctuation 1 / 1.23 dB; dual-trident 0.4 dB over
  1536-1628 nm stated in the text). Scope `loopback_half`, method `loopback`, basis `measured` (paper prints per-facet
  values from a two-identical-coupler transmission; it states 3.6 dB/cm strip loss but not the chip length or whether it
  was removed; notes say so).
- Simulated (3D FDTD, `per_facet`): fork1 0.63 dB at 1550 nm (tip 100 nm) and 1.51 dB at 1310 nm; fork2 < 1 dB at
  1550 nm over slot widths 0-200 nm and 1.60 dB at 1310 nm; dual-trident 0.5 dB at 1550 nm, 0.48 dB best at 1566 nm,
  <= 0.6 dB and 0.1 dB fluctuation over 1507-1628 nm, 3.36 dB at 1310 nm. `width_tolerance_nm`: fork2 slot width
  -100..+100 nm, dual-trident tip width -100..+60 nm (loss < 1 dB; printed absolute ranges 0-200 / 40-200 nm).
- Geometry: tip width (100 / 100 / 140 nm), taper length (55 / 40 um), output strip width (350 / 600 / 400 nm), SWG
  period 300 nm and duty cycle 0.5 (`fill_factor`), fabricated minimum features (fork1 slot about 40 nm vs 0 nm design;
  fork2 about 100 nm; SEM, `measured`), stack, design fiber MFD 6 um (`specification`).
- Not entered: tip gaps G (400 nm, 400 nm, 1.2 um) and fork2 design slot width 100 nm (no tip-gap / slot-width parameter
  on fiber_chip_coupler; in core_material, see registry gaps); fork2 4 um slot and 11 um converter lengths and the
  dual-trident 30 / 10 / 30 um sections and two 400 nm labels of Fig. 8(a) (figure labels; which dimension each 400 nm
  label marks is not stated); fork1 2 dB simulated loss at 60 nm slot width; mode-mismatch sweeps (Figs. 2, 9);
  Table I rows of other works (cited).
- Fab empty: "are fabricated on an SOI wafer" (p.3, passive), no org named; all authors SJTU. No facility.

## shalaginov2021 (1 component / 10 metrics)

- `cmp_lit_shalaginov2021_gsst_varifocal_metalens` (`micro_optics.metalens`, platform `other`, GSST on CaF2): one row,
  the amorphous and crystalline states as conditions. Focusing efficiency measured 23.7 % (amorphous, f1) and 21.6 %
  (crystalline, f2) at 5.2 um (`coupling_efficiency_pct`, `reference_structure`: gold-aperture reference sample),
  simulated 39.5 / 25.4 %; design focal lengths 1500 / 2000 um and footprint 2.25e6 um2 (`derived`, mm conversions);
  film thickness 1100 / 1070 nm (profilometer, `derived` from um); sidewall angle > 85 deg (SEM, measured).
- Not entered (no parameter, values in component notes): Strehl ratios (> 0.99 / 0.97 measured, > 0.99 simulated),
  switching contrast ratio 29.5 dB measured (power ratios 10 and 90) and 42.1 dB simulated, design NA 0.45 / 0.35. Also
  not entered: RMS phase errors and average meta-atom transmittance (unit-cell design values), imaging resolution, the
  GSST electrothermal-switching and 1550 nm metasurface results the discussion attributes to the authors' earlier papers
  (refs. 39, 55; cited).
- Fab `org_mit`: author contributions (p.12) "M.Y.S. fabricated the metalens" (MIT DMSE), four further MIT co-authors
  contributed to fabrication. Facilities (p.12 acknowledgments): `org_mit_microsystems_technology_laboratory` and
  `org_center_for_nanoscale_systems` (fabrication facility support), `org_materials_research_laboratory_at_mit`
  (characterization facility support), same pattern as the merged zhang2019 rows of this group. Substrate vendor
  (MTI Corp.) and the UCF target-material preparation are in notes.

## mahajan2021 (0 components / 0 metrics)

Invited status paper on Intel co-packaged photonics: switch package with socketable 1.6 Tbps photonic engines and an
FPGA co-packaged with Ayar Labs TeraPHY optical tiles. The quantitative results are electrical, thermal and assembly
results (LGA socket IL < 0.5 dB and RL < -10 dB to 28 GHz, FEXT / NEXT below -50 dB, contact resistance about 37 mOhm
per pin, full XSR channel loss about 8.6 dB, thermal-resistance budgets, BGA warpage < 150 um). No optical component
(PIC, V-groove attach, grating coupler, FAU) has a stated optical performance value; the 1.6 Tbps engine bandwidth is a
module capacity with no parameter in the component registry and no characterized optical device. Nothing entered.
The acknowledgment names Advanced Semiconductor Engineering (ASE) as the OSAT partner for photonic-engine assembly; no
row carries it.

## Judgment calls for the auditor

1. shalaginov2021 kept in scope as `micro_optics.metalens` (lithographic free-space metasurface on a substrate;
   precedents lai2025, zhang2025g). The alternative reading is out of scope (mid-IR free-space imaging optic, not a PIC
   part).
2. zhang2009 "< 1 dB" transition-region loss entered on all four TE-to-TM rows as `derived` (the paper subtracts its
   printed about 2.5 dB reference; chen2021c printed-subtraction precedent) rather than `measured`; the 0.5-0.8 dB and
   5-6 dB set-wide ranges kept in notes only (sample identity spans four devices).
3. zhang2009 table rows carry the 1530-1570 nm ASE band with `wavelength_inferred`; the 40 um Table II PER takes the
   Fig. 15 span as stated.
4. he2020 per-facet values as `loopback_half` / `loopback` / `measured` (per-facet printed, propagation-loss handling not
   stated) rather than `per_facet`.
5. he2020 "2-dB bandwidth" (absolute 2 dB threshold) entered as `insertion_loss_db` < 2 over the span, not as a
   bandwidth parameter; Table I fluctuation spans inferred from the 2-dB bandwidth of the same row.
6. he2020 dual-trident tip width 140 nm stored as `design_target` although the paper prints it only as the simulated
   optimum; tolerance windows stored as deviations from absolute printed ranges, basis kept `simulated`.
7. mahajan2021 0 rows (electrical / thermal / assembly results only).

## Missing orgs

None. All fab / facility orgs exist in the registry (org_mit, org_mit_microsystems_technology_laboratory,
org_center_for_nanoscale_systems, org_materials_research_laboratory_at_mit).

## Registry gaps

- `micro_optics`: `strehl_ratio` (unitless, measured or simulated, state in condition); `switching_contrast_db`
  (bi-state focal power contrast, 10 log10 of the product of true / phantom focus power ratios; shalaginov2021 p.5
  Eq. (4), p.7: 29.5 dB measured, 42.1 dB simulated); `numerical_aperture` (design or measured; 0.45 / 0.35, p.3).
- `fiber_chip_coupler`: `gap_nm` for the tip-to-tip gap of multi-tip edge couplers (he2020 G = 400 nm, 400 nm, 1.2 um;
  p.3, p.5) and `slot_width_nm` (fork2 design 100 nm, p.3).
- `fiber_chip_coupler`: an absolute-threshold loss span (`il_bw_nm`, span where loss stays below a stated level, level in
  condition; he2020 114 / 102 / 92 nm below 2 dB per facet, p.4, p.6), distinct from bw_1db / bw_3db relative to the
  peak.
