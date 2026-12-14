# lit_603 batch report

Distilled 2026-12-13. Papers: lit:zhong2020, lit:boes2019, lit:kobayashi2020, lit:furuya2015, lit:mishra2021.
Totals: 9 components, 43 metric rows, 0 attribute rows (no modulator rows). Validation:
`merge_component_staging.py data/_staging/components/lit_603 --dry-run` -> +9 components, +43 metrics, 0 errors
(the warnings printed are pre-existing rows of other papers).

Page-1 titles checked: all five cached texts match their source rows. zhong2020 is the arXiv "Submitted version"
of the Science paper; boes2019 the arXiv v2 preprint of the Optics Express paper; mishra2021 the arXiv v1 preprint
(the source row is the CLEO 2021 paper of the same title; noted on every mishra2021 row); kobayashi2020 the JLT
paper (Vol. 39, No. 3, 2021 issue); furuya2015 the JLT paper (Vol. 34, No. 8, 2016 issue).

## lit:zhong2020 (Jiuzhang Gaussian boson sampling): 1 component / 1 metric

- `cmp_lit_zhong2020_snspd_100ch` photodetector.snspd: mean detection efficiency 81 % of the 100 detectors
  (n_samples 100, p.6), wavelength 1552 nm inferred (degenerate photons of the 776 nm pump, p.4).
- Not entered: PPKTP squeezed-light sources (bulk crystals; purity 0.938, collection efficiency 0.628, squeezing
  parameters), the 100-mode interferometer (free-space bulk optics: 300 beam splitters and 75 mirrors on a ULE plate;
  transmission 97.7 %, output coupling ~90 %, path-delay std 2.6 um), the piezo fiber stretcher of the phase lock
  (1.5 rad/V, 18.3 kHz resonance, 300 rad range): bulk / setup parts, out of atlas scope. Detector details (timing,
  dark counts, definition of efficiency) are in the separate supplementary material, not cached.
- Fab empty: the contributions say six SIMIT co-authors "developed single-photon detectors" (p.16); "developed" is
  not a fabrication statement. Platform empty (not stated).

## lit:boes2019 (lateral leakage in SiN-loaded LNOI, PPLN SHG): 3 components / 11 metrics

- `cmp_lit_boes2019_sin_lnoi700_wg` waveguide_platform.straight (cross-section similar to Chang 2016, LN ~700 nm):
  TM-over-TE transmission 16.9 dB at ~780 nm as `pdl_db` (printed 16.9 +/- 5.8 dB, p.7), length ~5 mm.
- `cmp_lit_boes2019_ppln_sin_lnoi300_shg` frequency_converter.shg (LN 300 nm, SiN 400 nm, 4.98 um, 4.8 mm):
  measured ~1160 %/W/cm2 (p.7, abstract), theoretical 1070 and 1606 (simulated), 1450 with assumed loss
  (author_estimate), peak fundamental ~1574 nm (Fig. 7 read), period, length, LN thickness.
- `cmp_lit_boes2019_sin_lnoi300_wg` waveguide_platform.straight: 0.6 dB/cm at the fundamental, author_estimate
  ("we estimate", method not stated, p.8).
- Not entered: additional TE loss ~9 dB/cm below ~1.485 um (p.6; excess over baseline, see registry gaps); FP fringe
  period ~0.11 nm (no fsr parameter for waveguide_platform); sinc2 bandwidth ~2.1 nm and theoretical 1.85 nm
  (registry gap); simulated facet reflectivities 9.7 / 11.6 %; SiN 400 nm loading thickness on the converter
  (layer2 thickness not allowed for frequency_converter, chang2016 precedent); simulated lateral-leakage maps
  (Figs. 2-5); simulated reference cross-section (SiN 2 um x 400 nm, 380 nm etch) not stated as fabricated.
- Fab empty: "we fabricated" (p.6, p.7) with authors at RMIT and UCSB (two orgs). Facilities MNRF and AMMRF at RMIT
  (acknowledged facilities and assistance, p.8; frigg2019 precedent).

## lit:kobayashi2020 (PPLN OPA inline repeater): 1 component / 7 metrics

- `cmp_lit_kobayashi2020_ppln_opa_half` amplifier.parametric (half configuration, 2 DFG + 2 SHG PPLN modules):
  gain > 15 dB over 1504-1588 nm (p.3, abstract), peak ~16.5 dB near 1513 nm (Fig. 4 read), gain bandwidth 84 nm
  derived from the printed window (10.2 THz), NF < 5.1 dB, WDM gain 15 dB at -5 dBm total input (p.5-6), Fig. 9
  saturation endpoints ~15.2 dB (-9 dBm) and ~14.0 dB (+7 dBm) at 1553.33 nm.
- Not entered: transient (no overshoot, Figs. 6 / 10), dynamic range >= 16 dB (no parameter; D250 rejected an
  input-dynamic-range parameter), transmission NGMI results, 5.125 THz transmission band (in notes), filter /
  wavelength-blocker losses (loop parts), module size 66 x 24.6 x 12 mm (core_material text).
- Journal extension of the authors' ECOC 2020 paper (ref. [24]): values kept (D408). The merged shimizu2022 row notes
  that its Sec. IV restates these results from the earlier demonstration; no overlap problem for this paper.

## lit:furuya2015 (athermal Ce:YIG / SOI MZI isolator): 1 component / 9 metrics

- `cmp_lit_furuya2015_mzi_isolator_rps20p51` nonreciprocal.isolator, platform soi_strip: isolation > 20 dB over
  1530.6-1531.5 and 1570.3-1571.7 nm for 20-60 C (two rows), isolation bandwidths 0.9 / 1.4 nm (derived),
  fiber-to-fiber forward loss 36-41 dB at ~1531 and ~1571 nm (Fig. 10 read, three temperatures), Si width 550 nm,
  Si 220 nm, BOX 3 um.
- Not entered: isolation-wavelength drift per kelvin (backward ~-0.01 nm/K at L_RPS 20.51 um; siblings 19.10 / 24.01
  um ~-0.037 / +0.041 nm/K, Fig. 11; m = 32 device 0.067 / 0.13 / 0.046 nm/K, p.4-5): `thermal_drift_pm_per_k` is
  not allowed for nonreciprocal (registry gap). With only that value, the two siblings and the m = 32 device are not
  rows (no other performance value). Ce:YIG dn/dT and dtheta_F/dT (material), the 0.75 Peltier correction factor
  (Si/SiO2 MZI calibration), design L_RPS 25.53 um / NPS 270 um (design, simulated Fig. 8 has no number), earlier
  results of refs. [9], [10] (30 dB / 13 dB, 8 nm, 39 nm; cited).
- Fab org_tokyo_institute_of_technology (first-person fabrication p.2, p.3, p.6; all authors Tokyo Tech, pre-merger
  org id).

## lit:mishra2021 (mid-IR SHG / DFG in TFLN on sapphire, arXiv preprint): 3 components / 15 metrics

- `cmp_lit_mishra2021_lnos_ppln_shg` frequency_converter.shg (population row: 10 periods x 2 widths): SHG
  efficiency "up to 100 %/W-cm2" (author_estimate, loss-corrected; le), simulated 47-92 (Fig. 3(b) read),
  phase-matched fundamental 2750-3270 nm, poling periods 6.4-7.3 um, widths 3.0 / 3.3 um, film ~630 nm, etch 295 nm
  measured, poled length ~4.1 mm.
- `cmp_lit_mishra2021_lnos_ppln_dfg` frequency_converter.sfg_dfg: DFG ~200 %/W-cm2 (author_estimate, loss-corrected),
  ~160 without correction (Fig. 3(c) read, best of 3), simulated 117-190, generated 2810-3660 nm.
- `cmp_lit_mishra2021_facet_output` fiber_chip_coupler.edge: output collection efficiency ~25 / 33 / 27.5 % at the
  1, 1.5 and 3 um bands (measured, mishra2022 precedent).
- Not entered: uncorrected SHG efficiencies (up to ~290, known biased high by the authors), the excess loss
  coefficient 1.7-0 /cm over 2.95-3.325 um (relative, normalized to the best-throughput wavelength; registry gap),
  phase-matching bandwidths, sidewall angle "~11.5 degrees" (reference not stated: from vertical would be 78.5 deg to
  the film plane; left out rather than guessed), ~20 nm fitted period offset.
- Fab org_stanford_university + facilities SNF, SNSF, Cell Sciences Imaging Facility ("Devices were fabricated at",
  p.4; mishra2022 precedent).

## Judgment calls for the auditor

1. zhong2020: SNSPD array entered as a component of the demonstrated machine (detectors developed by co-authors),
   not as setup equipment (rule 13). Basis `measured` for the printed average 81 % although the calibration is only
   in the uncached supplement; wavelength 1552 nm inferred as twice the 776 nm pump (degenerate PDC stated). If ruled
   setup equipment, the paper has 0 rows.
2. kobayashi2020: fab org_ntt from "in-house" PPLN module / waveguides with all authors at NTT (no "we fabricated").
   Platform left empty (waveguide type only by reference). ref_plane `module` for the OPA gain (shimizu2022 usage).
3. boes2019: the 16.9 dB TM-TE transmission difference stored as `pdl_db` on the 700 nm-LN waveguide row; the +/-5.8 dB
   spread kept in notes (undefined). Peak wavelength 1574 nm read off Fig. 7 and used (inferred) on the efficiency and
   loss rows.
4. mishra2021: printed SHG "up to 100 %/W-cm2" kept against the Fig. 3(b) corrected point ~130 (conflict note,
   D417 style); loss-corrected efficiencies `author_estimate` (correction attributes the relative throughput drop to
   waveguide loss), while mishra2022 rated its on-chip-normalized value `derived`. Population rows across 10 / 8
   devices and two widths (D165), since Fig. 3 does not identify the width of each point.
5. furuya2015: forward fiber-to-fiber loss read from Fig. 10 (dashed = forward per the figure's circled labels);
   platform soi_strip for the fully etched 220 x 550 nm Si wire under Ce:YIG (merged Ce:YIG rows ghosh2012 / bi2011
   use `soi`).

## Registry gaps (skipped value + locator + proposed definition)

- `excess_prop_loss_db_per_cm` widened to waveguide_platform: boes2019 ~9 dB/cm additional TE loss below ~1485 nm
  (p.6, Fig. 6(a)); mishra2021 1.7 /cm (7.4 dB/cm) at 2.95 um relative to 3.325 um (p.3). Definition: loss per length
  added relative to a stated reference wavelength / structure (leakage onset, absorption band).
- `thermal_drift_pm_per_k` widened to nonreciprocal: furuya2015 backward isolation-wavelength drift ~-10 pm/K
  (L_RPS 20.51 um), ~-37 / +41 pm/K (19.10 / 24.01 um) (p.6, Fig. 11); 67 / 130 / 46 pm/K for the m = 32 device
  (p.4-5).
- Phase-matching bandwidth for frequency_converter (bw_fwhm_nm or a `phase_matching_bw_nm`): boes2019 sinc2 envelope
  ~2.1 nm measured, 1.85 nm theoretical (p.7); candidate already listed at D429.
- `fsr_nm` on waveguide_platform (Fabry-Perot fringe period of a facet cavity): boes2019 ~0.11 nm (p.6).

## Missing orgs

None: all fab / facility orgs used exist in the registry (org_ntt, org_tokyo_institute_of_technology,
org_stanford_university, org_stanford_nanofabrication_facility, org_stanford_nano_shared_facilities,
org_cell_sciences_imaging_facility, org_micro_nano_research_facility,
org_australian_microscopy_and_microanalysis_research_facility).
