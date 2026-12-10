# lit_542 batch report

Distilled 2026-12-09. Papers: bogaerts2019, tu2012, soganc2009, feng2010, doerr2011c. Page-1 titles match the
source rows for all five; none is a correction or erratum; no `garbled_text_layer` flag. The IEEE letters drop
symbols and numbers in the text layer; values were read from the page renders where the text was fragmented
(doerr2011c p.1-3, feng2010 p.2, soganc2009 p.1-2).

Validation: `merge_component_staging.py data/_staging/components/lit_542 --dry-run` -> +22 components, +128
metrics, 0 errors (the 5 WARN lines are duplicates in other, already merged batches).

| paper | components | metrics |
|---|---|---|
| soganc2009 | 2 | 17 |
| feng2010 | 1 | 11 |
| doerr2011c | 4 | 28 |
| tu2012 | 10 | 43 |
| bogaerts2019 | 5 (all `row_kind: design`) | 29 |
| total | 22 | 128 |

## soganc2009 (InP 1x16 phased-array switch, IEEE PTL 2010)

- Rows: `switch_fabric.other` switch (16 metrics: fiber-to-fiber IL 15.1-17.0 dB range over 16 states; on-chip
  IL < 7 dB `author_estimate`, `de_embedded`, method `indirect`; static ER mean 18.6 dB, min 11.3 dB; dynamic ER
  > 10.9 dB; output nonuniformity 1.9 dB; rise / fall 11.0 / 5.4 ns stored in us `derived`; 1x16 ports; footprint;
  waveguide widths, phase-shifter and star-coupler lengths, 500 nm InGaAsP core) and `fiber_chip_coupler.edge`
  lateral-taper facets (about 10 dB two-facet coupling, `fiber_to_fiber`, `loss_breakdown`, `author_estimate`).
- Not entered: wavelength dependence < 0.8 dB over 1530-1565 nm (p.2; `wdl_db` not allowed on switch_fabric);
  40 Gb/s power penalty < 0.4 dB (link-level); 11 dB improvement over the authors' earlier 1x8 switch (comparison
  with ref. [8]); bend radius 500 um, pitches 2.5 / 2.8 um, 24 arrayed waveguides (no parameter on switch_fabric;
  in notes); phase-shifter bias -10 to +1.5 V (no metric).
- Fab empty: passive growth / processing; only "we diced" and mounted (p.2); authors at two orgs (University of
  Tokyo, TU Eindhoven COBRA).
- Missing facility org: "University of Tokyo VLSI Design and Education Center (VDEC)", p.1 footnote (photomasks
  written with its 8-in EB writer) -> facility role; not in `organizations.csv` / `org_aliases.csv`
  (the existing `org_nanofabrication_platform_center_of_school_of_engineering_the_university_of_tokyo` is a
  different unit).

## feng2010 (Kotura 12-channel echelle, IEEE PTL 2011)

- Row: `wdm.eg`, platform `soi` (3 um SOI, BOX about 0.4 um). Metrics: on-chip loss 1.7 dB (`per_component`,
  `reference_structure`, normalized to a straight reference waveguide), 1-dB bandwidth 5.5 nm, PDL < 0.2 dB,
  adjacent crosstalk > 25 dB, measured spacing 8 nm, 12 channels, TE-TM shift about 0.3 nm, footprint 13 x 6 mm
  (`derived`), 250 um multimode bend radius, 3 um core (`derived`), BOX about 0.4 um.
- All printed performance values are worst channel / worst polarization (p.3): stored with polarization `both`
  and that condition, no qualifier.
- Not entered: "etched to 1.2 um" input waveguide (etch depth or rib height ambiguous); centre wavelengths within
  1 nm of design (no parameter); simulated facet-angle tolerance of the conventional comparison design (Figs. 2-3);
  Al facet coating 200 nm (no parameter; in core_material).
- Fab empty: "fabricated using standard CMOS compatible processes", no org named; all authors at Kotura.

## doerr2011c (Bell Labs 8-channel CWDM receiver, IEEE PTL 2011)

- Rows: cantilever SSC (`fiber_chip_coupler.edge`, platform `silica` = SiO2 at the fiber facet), Si3N4 AWG
  (`wdm.awg`, `sin`), Si3N4-to-Si transition (`waveguide_platform.transition`, `si_sin_multilayer`), Ge PD
  (`photodetector.ge_waveguide`, `soi`; evanescent coupling stated).
- Loss-budget terms 1.5 / 2.1 / 0.5 dB entered as `author_estimate` + `loss_breakdown` (chen2011a precedent).
  AWG: design geometry (86 arms, order 5, 3 inputs, 0.8 / 2.0 um arms, 300 nm partial etch, 10.8 um output ports,
  9.6 um tapered outputs, 400 nm Si3N4, 3.0 um BOX), PDWS simulated +1.9 / -1.5 nm and measured -5.3 / -8.0 nm
  (magnitudes, signs in notes), PDL < 1.2 dB, 1-dB width about 17 nm. PD: responsivity > 0.34 A/W fiber-referred
  (best channel, all polarizations), dark current about 600 nA at -1 V, 2.5 Gb/s with TIA, Ge 850 nm, 8 x 66 um
  growth window as 528 um2 footprint, 942 um pitch.
- Not entered: "< 1.5 dB" cantilever loss (printed with ref. [4], the authors' earlier coupler paper); 85 nm PDWS
  of an uncompensated 2.0 um waveguide (reference case); insertion loss < 5.6 dB / net loss 5.6 dB (against an
  ideal 1.2 A/W detector, no component scope, chen2011a precedent); "1.5 dB from Si to photocurrent" (no
  parameter); BER sensitivity -20.3 dBm and 3.5 dB penalty after 40 km (link-level); ~60 nm TEM width shrink (no
  matching parameter; in notes); TIA transimpedance 3.5 kohm (electronics).
- Fab `org_astar_ime` borderline on all four rows: acknowledgment thanks two IME staff "for discussions and
  fabrication" (p.3), as the doerr2011a / doerr2010 precedent rows.

## tu2012 (IME SiN slot-waveguide athermal MZI biosensor, Optics Express 2012)

- Rows: SiN strip waveguide (0.602 dB/cm TE, ng 2.0534 `derived`, 1 um / 400 nm / 80 nm slab / 150 nm oxide /
  3 um BOX), SiN slot waveguide (0.872 dB/cm TE, ng 1.9218, 440 nm rails, 190 nm slot), strip-slot converter pair
  (0.03 dB per pair, `statistic: best`, `per_component` with "one converter pair" in includes), five L = 1 mm
  athermal MZIs (dL/L 0.26-0.42; thermal drift read off Fig. 2(f): -11.6 / -4.5 / 1.4 / 4.9 / 7.0 pm/K,
  `extracted_from_figure` +/-0.5; dip wavelengths from the figure labels; L and dL), the L = 7 mm sensing MZI
  (FSR 0.42 nm with water), and the Vernier cascade (FSRs 0.502, FSRr 0.570, FSRc 4.14 nm; L' 26.1 mm; 2 um oxide).
- Not entered (registry gaps, no parameter): bulk sensitivity 1730 (2 pi)/RIU and DL 1.29e-5 RIU (p.6-7);
  surface sensitivity 7.16 nm/(ng mm-2), DL 1.30 pg mm-2, dn 6.46e-3, shift 14.33 nm, 3 sigma 9.33 pm (p.7,
  Table 1); cascade K = 8.38, 60.00 nm/(ng mm-2), 0.155 pg mm-2 (p.8-9 Table 1); effective-index thermo-optic
  coefficients 3.58e-5 / 2.43e-5 per C (p.5, measured; simulated 3.49e-5); MZI interference orders M 150-361
  (Fig. 2(f)). Calculated athermal dL/L = 0.83 for water (p.5, no device). Setup PD 0.45 A/W (equipment).
- Fab empty: "fabricated ... using standard CMOS processes" (p.4), no org named.

## bogaerts2019 (layout-aware variability analysis, IEEE JSTQE 2019)

- Simulation-only paper (circuit Monte-Carlo with the Caphe variability extensions on the imec iSiPP50G design
  kit); no fabricated or measured device. Entered as five `row_kind: design` rows, platform `soi`, process_name
  "iSiPP50G (imec design kit)", fab empty: 4-channel ring demux (`wdm.mrr`: 4 channels, 1.6 nm / 200 GHz spacing
  `simulated`, 10 % DC coupling `author_estimate`, 200 um ring pitch of the wide layout), 8-stage MZI lattice
  (`wdm.cascaded_mzi`: 8 stages, FSR 800 GHz / 6.4 nm and 1550 nm centre `simulated`), regular MZI (900 pm/nm
  width sensitivity `simulated`, printed 0.9 nm/nm), width-tolerant MZI and its folded version (400 / 500 nm arms,
  FSR about 10 nm `author_estimate` as the design aim, 100 x 130 um footprint for the opposed-arm one), plus 220 nm
  core / 2 um BOX / 450 nm width design geometry.
- Not entered: yields (77 %, < 10 %, 2-14 stage sweep; Fig. 10(c)) -> no `yield_pct`; channel-spacing spread
  (within 0.2 nm in the packed layout, about 5 pm from thickness; Fig. 6) -> no parameter; passband 80 GHz (level
  not stated); spec limits (40 GHz offset, 1 dB IL, -15 dB crosstalk, 1 dB ripple: thresholds, not results);
  wafer thickness map -6 to -2 nm (wafer property); intro sensitivities (1 nm per nm width, about 2 nm per nm
  thickness, 10 C per nm; generic statements); directional-coupler model curves (Fig. 4, no values); MZI order
  m = 105 (no parameter). Nothing is credited to cited works in the entered rows; the tolerant-MZI method is from
  ref. [28] but the widths, order and layouts are this paper's.

## Judgment calls for the auditor

1. bogaerts2019: entering simulation-only design rows at all; FSR / spacing design specs as `simulated` where
   the paper shows the nominal simulated response meeting them (ring, lattice) but `author_estimate` for the
   tolerant MZIs ("aimed for ... as close as possible to 10 nm"); `process_name` set on design rows with fab empty.
2. tu2012: MZI sensors classed `wdm.cascaded_mzi` (melati2022 test-MZI precedent); five L = 1 mm sibling rows
   built from Fig. 2(f); the abstract's 5.0 pm/C is not entered separately (not tied to a device; matches the
   dL/L = 0.38 point, noted there); FSR 0.42 nm (Fig. 3, water) vs 0.502 nm (Sec. 3.4 / Table 1) kept on
   different rows as printed; group indices `derived` (dispersion-model fit).
3. soganc2009: on-chip < 7 dB as `author_estimate` + `indirect` (FP cross-check with unstated facet reflectance,
   not the D394 measured case); 10 dB two-facet coupling on a separate edge-coupler row, `fiber_to_fiber`
   (feyisa2022 / chen2021b precedent); minimum ER 11.3 dB with no qualifier / statistic, worst output in condition.
4. doerr2011c: SSC platform `silica` (facet layer) while the chen2011a cantilever row uses `sin`; PD growth window
   stored as area (which side is the length is not printed); channel-span wavelengths 1451-1551 / 1451-1591 nm
   computed from the 1451 nm channel 1 and 20 nm grid (`wavelength_inferred: true`); channel 1 centre 1451 nm
   `author_estimate`.
5. feng2010: wavelength span 1510-1605 nm read off the Fig. 5 axis (`wavelength_inferred: true`); on-chip loss
   `measured` + `reference_structure` + `per_component`.

## Registry gaps (value + locator, proposed definition)

- `wdl_db` on switch_fabric: soganc2009 < 0.8 dB over 1530-1565 nm, all 16 states (p.2) - wavelength-dependent
  loss of a switch path over the stated band.
- `min_bend_radius_um`, `pitch_um` on switch_fabric: soganc2009 500 um; 2.5 / 2.8 um (p.1).
- `yield_pct` (wdm / any class): bogaerts2019 77 % / < 10 % (p.8) - fraction of simulated or fabricated devices
  meeting a stated specification set (spec in condition).
- `thermo_optic_coefficient_per_k` (waveguide_platform): tu2012 3.58e-5 / 2.43e-5 per C (p.5) - dn_eff/dT of the
  stated mode.
- Sensor figures of merit for interferometric sensors: phase bulk sensitivity (2 pi / RIU), detection limit (RIU),
  surface sensitivity (nm per ng mm-2), surface detection limit (pg mm-2), Vernier enhancement factor (tu2012
  p.6-9). `bulk_sensitivity_nm_per_riu` exists for resonators only, in nm/RIU.
- MZI interference order (wdm): tu2012 M 150-361 (Fig. 2(f)); bogaerts2019 m = 105 (p.9).
- Centre-wavelength accuracy (wdm): feng2010 within a 1 nm range of design (p.3).
