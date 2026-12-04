# lit_434 batch report

Distilled 2026-12-04. Papers: lit:hammond2021, lit:yoshida2017, lit:dai2012d, lit:mekis2012. All four cached texts
match their source rows (page-1 titles checked); none is a correction or another paper. No modulators, so no
component_attributes.csv. Validation: `merge_component_staging.py data/_staging/components/lit_434 --dry-run` ->
+37 components, +104 metrics, 0 errors (the three warnings name rows of other batches).

## hammond2021 (Optics Express 2021, topology optimization with foundry design rules): 33 components / 73 metrics

All `row_kind: design` (Meep FDTD, adjoint TO; no fabrication).

- 9 mirrors (`reflector.other`, Fig. 7), 9 bends (`waveguide_platform.bend`, Fig. 9), 9 T-splitters (`splitter.other`,
  Fig. 11), one per grid position (ids `_mirror_rRcC`, `_bend_rRcC`, `_tsplit_rRcC`). Metric = the "mean% +/- x%"
  printed above each design (band 1.5-1.6 um; +/- in notes): `reflectivity_pct` / `split_ratio_pct` simulated;
  bends `bend_loss_db_per_90` derived from the mean transmission (-10 log10 T).
- Featured designs: mirror Fig. 6 (`reflectivity_pct` 94.6-95.6 % read off Fig. 6(c)), bend Fig. 8
  (`bend_loss_db_per_90` 0.056-0.070 dB derived from the Fig. 8(c) 98.39-98.71 %), T-splitter Fig. 10
  (`split_ratio_pct` 49 % printed, `excess_loss_db` 0.088 dB derived, `min_feature_rule_nm` 90).
- Fig. 5 nominal and etch-robust T-splitters: `split_ratio_pct` read off Fig. 5(b) at -20 / 0 / +20 nm (+/- 1 %).
- Re-run of the least-restrictive splitter with relaxed constraint weights (49.5 % +/- 0.05 %, p.19).
- `footprint_um2` 9 (derived, 3 um x 3 um design region, p.13) on every row.

Not entered / why:
- Rulebooks of most grid positions: the figures show them only as legend dot sizes. Pixel measurement of the dots gives
  three size classes, but (a) the decode disagrees with the text for the lower-right mirror (text p.15: 120 nm / 0.2 um2;
  dots: area circles 0.2 um2, linewidth / spacing dots smaller than the 120 nm class), (b) the text's "device on its
  right shares the same linewidth / linespacing" (p.15) also disagrees with the dots, and (c) the splitter grid's dot
  pattern differs from the mirror / bend grids. Rulebook entered only where printed: upper-left = least restrictive
  (60 nm, 0.005 um2) and mirror row 2 column 1 (90 nm, 0.005 um2) in notes; `min_feature_rule_nm` 60 on the splitter
  upper-left and its re-run, 90 on the Fig. 10 splitter.
- Minimum-area / enclosed-area rules and the mirror / bend linewidth rules: no parameter (see registry gaps).
- Fig. 5 nominal value at 0 nm (hidden behind the robust marker); the "24x smaller error bars" statement (relative).
- Whether the Figs. 6 / 8 / 10 designs are among the grid designs is not stated: separate rows, noted.
- Platform empty: the paper gives Si n = 3.4 in SiO2 n = 1.44 and calls the devices 2D; no Si thickness or stack.
- Fab / facility: none (PACE computing cluster at Georgia Tech is not a fabrication facility).

## yoshida2017 (Optics Express 2017, fused fan-out for 7-core fiber): 1 component / 13 metrics

`fiber_interface.fan_out`, fabricated, fab `org_tohoku_university` (all three authors at RIEC Tohoku University; first-person
fabrication account p.2-3). Metrics: bundle IL 0.07 dB mean and 0.05-0.08 dB range (cutback, Table 1, `per_component`,
excludes splice); MCF-to-bundle splice loss (`per_interface`, method direct): one device 0.2-0.35 dB (Table 2),
ten devices mean 0.30 / std 0.048 / range 0.2-0.42 dB, < 0.4 dB over 35-42 mA; crosstalk 52.8-54.8 dB (Table 3,
1550 nm); pitch 44.6 um (measured mean, 10 bundles); pitch deviation 0.2-0.4 um as `placement_error_um`; n_channels 7;
SMF MFD 10 um (specification); bundled part 2.5 mm (`length_um` 2500 derived).

Not entered / why: damage threshold > 1 W (registry gap); OTDR "no reflection visible" (no number; adhesive reference
device 6 dB above Rayleigh is a comparison device); SMF-SMF preliminary splices 0.1 / 0.08 dB (not this device);
0.15 dB "can be expected" (estimate); previous-work values 0.25 / 0.31 / 0.37 dB (authors' ref. [11], gray points of
Fig. 8(a)). Splice-loss wavelength not stated (`band: unspecified`). Platform empty (fiber material not stated).
Acknowledged Kohoku Kogyo and Adamant "for supporting our experiments": role not stated, not entered as fab or
facility; neither is in the registry (listed below only for the org round's information).

## dai2012d (JLT 2012, three-waveguide asymmetric-coupling PBS): 2 components / 15 metrics

Both `polarization.pbs`, `row_kind: design`, platform `soi_strip` (220 nm nanowires, SiO2 cladding; Dai-paper precedent).
Final design (Figs. 8-11): IL < 0.01 dB TM at 1550 nm (Fig. 8 peak about 1.00, simulated), TE ER > 35 dB over
1450-1650 nm, TM ER > 15 dB over 1530-1580 nm and `extinction_bw_nm` 50, TM ER about 28 dB at 1550 nm (Fig. 10(a)
read), width tolerance +/- 20 nm (criterion not quantified), length 27 um, widths 410 / 1195 nm, gap 300 nm, Lc1 11.3 /
Lc2 12.7 um, Si 220 nm. Intermediate L0 = 10 um design: IL 0.22 dB derived from printed 0.95, Lc2 12.4 um.
Not entered: first-stage coupler alone (Figs. 3-4, a building block of the same device), Fig. 7 L0 sweep, S-bend /
offset dimensions (no role parameter; in notes), cited 0.76 % CMOS width uniformity (ref. [31]).
Fab: none (simulation only).

## mekis2012 (IPC 2012 invited, Luxtera CMOS photonics platform): 1 component / 3 metrics

`fiber_chip_coupler.grating`, fabricated, platform `soi`, fab `org_luxtera`. Loop of two SPGCs 1.5 dB at 1492 nm
(`fiber_to_fiber`, loopback, measured), single SPGC 0.75 dB (`loopback_half`, derived: the paper prints the halving),
narrowest trench 60.6 nm (`min_feature_nm`, measured, SEM label Fig. 2(a)).
Not entered: single-coupler bandwidth (only the two-coupler loop spectrum is shown; converting its width needs an
identical-coupler assumption); the 0.6 dB (mirror) and 0.5 dB (apodization) improvements (design statements, no
parameter); polarization (single-polarization coupler, TE not named).

## Judgment calls for the auditor

1. mekis2012 fab: `org_luxtera` only ("We have designed and fabricated", all authors Luxtera). The platform paragraph
   (p.1) puts Luxtera's process in Freescale's 0.13 um CMOS SOI line, but the paper does not say the double-SOI
   coupler went through it; Freescale and a process name left out. Alternative: add `org_freescale_semiconductor`
   as in the mekis2010 rows (there the paper stated the wafers were processed in that fab).
2. hammond2021 granularity: one row per grid design (27) plus featured, Fig. 5 and re-run rows (sapra2019 precedent).
   Alternative: keep only text-identified designs. Rulebooks withheld where only legend symbols show them (see above).
3. hammond2021 bends: `bend_loss_db_per_90` derived from the printed mean transmission (no % transmission parameter
   for bends); hammond2021 platform left empty.
4. hammond2021 Fig. 5 split ratios: read at -20 / 0 / +20 nm; which sign is over-etch is not printed (left neutral).
5. yoshida2017 splice-loss scope `per_interface` (fiber-to-fiber splice; miller1978 splice precedent) and bundle IL
   `per_component`; pitch deviation as `placement_error_um` range.
6. dai2012d length 27 um (body) vs about 25 / below 25 um (abstract / conclusion): body value entered; IL row at the
   inferred 1550 nm design wavelength.

## Missing orgs

- Kohoku Kogyo (yoshida2017 p.10 Acknowledgments; role "supporting our experiments", not entered as fab / facility).
- Adamant (yoshida2017 p.10 Acknowledgments; same).

## Registry gaps (skipped value + locator + proposed definition)

- `power_handling_dbm` not allowed on `fiber_interface`: yoshida2017 damage threshold > 1 W (> 30 dBm), p.9 Table 4.
  Proposal: add `fiber_interface` to the class list (same definition).
- `min_feature_rule_nm` not allowed on `reflector` / `waveguide_platform`: hammond2021 Fig. 6 mirror and Fig. 8 bend
  90 nm linewidth / spacing rules (captions p.14 / p.17). Proposal: extend the class list.
- Minimum area / minimum enclosed area design rules: hammond2021 0.005 / 0.08 / 0.2 um2 (Figs. 6-11 captions, p.15).
  Proposal: `min_area_rule_um2` (geometry, um2): minimum polygon / hole area imposed by a foundry or optimizer rule
  (solid or enclosed area in condition).
