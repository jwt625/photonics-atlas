# Batch lit_394 report

Papers: lit:zhang2021f, lit:doany2010, lit:roelkens2007a, lit:chen2010b, lit:doerr2012. verified_on 2026-12-02.
Result: 10 components, 57 metric rows. `merge_component_staging.py data/_staging/components/lit_394 --dry-run`: 0 errors
(the two warnings it prints are about merged rows from other batches: guo2024a, ni2025b).
Identity: page-1 titles of zhang2021f, doany2010, roelkens2007a and doerr2012 match their source rows. chen2010b has no
readable title (see below). None of the papers is a correction or erratum.

## zhang2021f (Optica mini-review, thin-film LN EO modulators): 0 components / 0 metrics

- A review: every device value is credited to cited work (Fig. 4 reprinted devices, Fig. 5 and Table 2 benchmark
  data, propagation-loss and coupling-loss figures with refs.). Rule 3, D259 / D408 (wooten2000, zhu2021, boes2023
  precedents).
- The authors' own content is modulator design: simulated Vpi*L 2.05-5.4 V*cm (Table 1, Appendix A, p.4 / p.12) and
  the Fig. 1(a) / Sec. 5 performance projections. These are modulator metrics (rule 2, EO atlas) or forecasts, not
  entered. The < 0.2 dB/cm metal-absorption limit used to choose the electrode gap is a design constraint (p.12).

## doany2010 (JLT, multichannel tapered coupler, IBM / Chiral Photonics): 3 components / 29 metrics

- `cmp_lit_doany2010_mtc` (fiber_interface.fan_out, glass), 7 rows: IL 3.0 dB mean of 8 channels (printed
  +/- 0.3 dB, spread type not stated), polarization crosstalk as `per_db` ~20 dB typical and > 17 dB on 7 channels at
  1550 nm, tapered-end pitch 20.0 um mean / 0.34 um std (8 couplers, measured), 250 um wide-end pitch, 12 channels.
- `cmp_lit_doany2010_sion_ssc` (fiber_chip_coupler.edge, sion), 13 rows: MTC-to-Si-waveguide coupling < 1 dB
  (`derived`, loss_breakdown 9.1 - 2.0 - 3.3 - 3.0), 9.1 dB fiber-to-fiber, 3.3 dB SSC-to-lensed-fiber
  (test sites), measured 1-dB tolerances X +/-0.7 um, Y +/-0.4 um, Z 0.7 um; simulated lateral 0.45 um and wdl < 0.05 dB
  over 1300-1550 nm; SSC 3 x 1 um, Si taper 250 um long, tip < 100 nm.
- `cmp_lit_doany2010_su8_ssc_array` (fiber_chip_coupler.edge, polymer), 6 rows: 10.3 dB best-channel
  fiber-to-fiber, interchannel crosstalk > 35 dB, 20 um pitch, 8 channels, SU-8 SSC 3 x 2 um.
- Not entered: Fig. 9(a) per-channel losses and Fig. 6 per-channel bars (figure readings; only the printed values
  entered); simulated vertical window -0.25 / +0.4 um (asymmetric, no +/- value); simulated < 0.04 dB variation over
  SiON sizes and < 0.1 dB penalty of a 30 um outer core (no parameter); designed MTC tip core 2.4 x 1.2 um (computed
  design value); the ~2.0 dB Si waveguide propagation term (waveguide length not stated); system values (8 Tb/s/mm,
  BER penalty, < 0.3 dB crosstalk-induced sensitivity degradation, link-level).
- Fab / facility: none entered. MTC "were fabricated" (p.3) and SiON SSC process (p.2) in the passive voice with no
  org named; authors split between IBM T. J. Watson (`org_ibm_watson`) and Chiral Photonics (`org_chiral_photonics`)
  (D80b). No facility acknowledgment. No missing orgs.
- Judgment calls: (1) MTC IL wavelength not stated -> `band: unspecified` (PER at 1550 nm, simulations 1300-1550 nm);
  the same for the SSC and SU-8 link values. (2) Fig. 6 caption (cleaved SMF launch) and text (PM pigtail launch)
  describe the IL set-up differently; both noted. (3) The < 1 dB MTC-to-chip value scoped `per_interface` (one
  fiber-coupler-to-chip interface incl. the on-chip SSC); `per_coupler` would also be defensible. (4) Vertical 1-dB
  tolerance stored in `tol_1db_lateral_um` with "vertical (Y)" in condition (barwicz2017 / caillaud2021 precedent).
  (5) The 3.3 dB lensed-fiber coupling is `measured` (test sites on the same chip, "approximately", wording "are
  expected to result from").

## roelkens2007a (Optics Express, SOI grating duplexer, Ghent University - IMEC): 1 component / 15 metrics

- `cmp_lit_roelkens2007a_gc_duplexer_1d` (fiber_chip_coupler.grating, soi, `row_kind: design`): simulation-only
  paper. Simulated: average coupling efficiency 55 % (1310 / 1490 nm average, band `other`), 3-dB bandwidth 55 nm at
  1310 nm and 60 nm at 1490 nm, inter-channel crosstalk > 20 dB, 1-dB tolerance ~ +/-1.5 um. Design: period 520 nm,
  fill factor 0.4 (`derived`, printed 60 % slit duty cycle, D253), 18 periods, 10 x 10 um, fiber angle 14.3 deg, 140 nm
  Si overlay, 220 nm etch, 220 nm core, 2 um BOX, assumed fiber MFD 10.4 um (`specification`).
- Not entered: average directionality > 80 % and |d lambda / d theta| ~ 12 nm/deg (no parameter), Fig. 6(b) crosstalk
  vs grating length (plot only), 2-D polarization-diversity duplexer (Fig. 7, layout without values, no row).
- Fab / facility: none (design). Judgment call: class `fiber_chip_coupler.grating` rather than `wdm.other`, because the
  device is a fiber grating coupler whose two access waveguides separate the bands; crosstalk_db is allowed for
  fiber_chip_coupler.

## chen2010b (PTL, cantilever couplers, image-only scan): 1 component / 6 metrics

- low_text scan, no OCR; read from `figures/img_p01_1.png` .. `img_p03_1.png` (rotated 90 deg in the scratchpad for
  reading). Page 1: abstract, introduction and Fig. 1 readable; the title, most of the author line and the left column
  bottom are blank in the scan. Pages 2 and 3: text washed out and unreadable; figure axes (mode profiles, loss vs
  offset, TE / TM loss spectrum, SEMs) without readable numbers.
- Identity: the readable abstract matches the listed title (cantilevered glass waveguide, 10.4 um mode-diameter
  cleaved fibers, Si3N4 or Si waveguides; author line shows "R. Doerr" and "Tsung-Ya..."). Accepted as the listed
  paper; the auditor should confirm against the render.
- `cmp_lit_chen2010b_cantilever_sin` (fiber_chip_coupler.edge, silica at the facet, D82f / chen2012a precedent):
  0.7 dB/facet best ("we demonstrate ... as low as"), PDL 0.2 dB and WDL 0.4 dB over 1480-1580 nm, fiber MFD 10.4 um
  (`specification`), Si3N4 waveguide 500 x 400 nm (`design_target`).
- Stopped on: the Si (500 x 220 nm) coupler, 1.5-2.0 dB/facet at 1550 nm (p.1 abstract): the sentence is cut after
  "is" in the scan, so it cannot be read whether the value is measured or projected; not entered and no Si coupler row.
- Judgment calls: (1) "from 1480 to 1580 nm" read as applying to both PDL and WDL (noted on the PDL row). (2) The
  0.7 dB value has no wavelength in the readable text -> `band: unspecified`.
- Fab / facility: not readable (the acknowledgment and affiliation footnote are blank in the scan); none entered.

## doerr2012 (PTL, PDM-DQPSK Si receiver, Bell Labs Alcatel-Lucent): 5 components / 7 metrics

- `cmp_lit_doerr2012_gc_2d` (fiber_chip_coupler.grating): 5 dB (loss breakdown, `author_estimate`), etch depths 60 /
  110 nm, Si 220 nm, normal-incidence fiber (0 deg).
- `cmp_lit_doerr2012_to_ps` (phase_shifter.thermo_optic, suspended Si + heater): P_pi ~5 mW (`measured`, printed
  "efficiency ~5 mW/pi").
- `cmp_lit_doerr2012_mmi_1x2_2x2` (splitter.mmi): 0.5 dB excess loss each (loss breakdown).
- `cmp_lit_doerr2012_mmi_2x4_hybrid` (splitter.hybrid_90): 1 dB excess loss (loss breakdown).
- `cmp_lit_doerr2012_monitor_tap` (splitter.other): ~5 % tap ratio (`author_estimate`, design statement) and 1 dB
  loss (loss breakdown).
- Not entered: 14 dB total fiber-to-PD excess loss (whole receiver, no component class); 2 dB propagation (no length);
  1.5 dB "from the limited responsivity of the Ge PDs" (not a responsivity or QE value; a conversion would rest on an
  assumption), so the vertical p-i-n Ge PDs (900 nm Ge) have no row; MZDI 93 ps delay (no parameter), polarization
  tracking ~30 mrad/s and Fig. 5 heater powers (system level); "~6 dB lower loss" vs ref. [2] (comparison with the
  authors' earlier work, D259).
- Fab: `org_astar_ime` on all five rows, borderline per D84b (acknowledgment thanks T. Y. Liow and G. Q. Lo of the
  Institute of Microelectronics, Singapore "for discussions and fabrication", p.3; chen2012a precedent). Process stack
  (200-mm SOI, 248-nm stepper, two-depth grating, selective Ge) in notes; no named process, `process_name` empty.
- Judgment calls: (1) loss-breakdown terms have no stated wavelength -> `c_band` with `wavelength_inferred: true`
  (system laser 1530 nm, Fig. 3); same for P_pi. (2) The seven 1x2 / 2x2 MMIs share one printed 0.5 dB value: entered
  as one family row (the paper does not separate the two designs), not on a representative row (D254 wording); the
  auditor may prefer to drop it. (3) MMI and hybrid values as `excess_loss_db` (the breakdown is of "excess optical
  loss"); the tap's 1 dB as `insertion_loss_db` (it includes the tapped power).

## Missing fab / facility orgs

None. All orgs named for fabrication resolve to registry ids (`org_astar_ime`); IBM T. J. Watson, Chiral Photonics,
Ghent University / imec and Alcatel-Lucent Bell Labs exist in the registry (affiliations only, not entered).

## Registry gaps (no proposal unless the definition is unambiguous)

- Grating directionality (%): roelkens2007a > 80 % average simulated (p.3); also merged roelkens2006 notes 85 %.
  Proposed definition: fraction of the power diffracted by a grating coupler that goes toward the fiber side,
  fiber_chip_coupler, basis simulated / measured. Two papers now carry a skipped value.
- Fiber-tilt wavelength sensitivity (nm/deg): roelkens2007a |d lambda / d theta| ~12 nm/deg (p.4), single value; not
  proposed.
