# Batch lit_524 report (2026-12-08)

Papers: lit:suhara1986, lit:alonsoramos2010, lit:doerr2018, lit:herrerobermello2019. Totals: 6 components, 56 metric
rows, 0 attribute rows. Dry run (`merge_component_staging.py data/_staging/components/lit_524 --dry-run`): +6
components, +56 metrics, 0 errors, no warnings for this batch. Page-1 titles match the source rows for all four papers;
no correction / erratum copies.

## lit:suhara1986 (2 components / 3 metrics)

IEEE JQE 1986 invited review (Suhara and Nishihara, Osaka University) of the authors' EB-written grating components.
The text layer is usable (OCR noise only); values were checked on 110 dpi renders of p.12 and p.14.

Components:
- `cmp_lit_suhara1986_sin_fanout_array_200ch` (waveguide_platform.other, sin, fabricated): adjacent-guide crosstalk
  > 20 dB (printed "less than -20 dB"), measured, band unspecified (p.11 Sec. IV-D, Fig. 25). Its reference [58] is the
  authors' "unpublished work, 1985", so the result is first reported here (not reproduced from an earlier paper).
- `cmp_lit_suhara1986_locos_taper_si_photodiode` (photodetector.other, platform empty, fabricated): guide-to-diode
  coupling efficiency > 90 % entered as `absorbed_fraction_pct` 90 gt, measured, band unspecified; diode length
  150 um `derived` from 0.15 mm (p.14 Sec. V-C, Fig. 31(c)). The value sentence carries no citation and the paragraph's
  references [68] / [69] / [70] are other groups' work.

Values not entered and why:
- Nearly every experimental result is credited to the authors' earlier papers or to other groups: transmission /
  reflection Bragg deflectors and chirped gratings [25] / [26] (p.6-7), Fresnel and chirped-grating lenses [37], [42],
  [43], [44], [46] (p.8-10), grating couplers and FGCs around 50 % / 40 % [51], [52] (p.10), guided-beam multidivider
  [71], WDM receiver [75], demultiplexers [73], [74], [77]-[81] (p.14-16), AO Bragg cell 1 GHz [64] (p.13), As2S3
  Bragg cell 1.2 %/mW and 93 % [62] (p.18), IOSA resolutions [46], [64], [90], [95] (p.16-18), disk pickup [52] (p.18),
  substrate-radiation FGCs [98] (p.19). Not entered (cited / reproduced values).
- Blazed (gradient-dose) gratings with "efficiencies up to 70 percent" for about 2 um period (p.8, ref. [34] = the
  authors' unpublished work, 1984): first reported here, but the sentence names no waveguide, wavelength or specific
  device and the quantity is a grating diffraction efficiency with no registry parameter; not entered.
- Fig. 28 Bragg cell with multiple tilted-array transducers on Ti:LiNbO3 (p.12-13, no citation): acousto-optic
  deflector, values only in the figure (diffraction efficiency per channel at 65-220 mW RF); no class / parameter for
  acousto-optic Bragg cells (diffraction efficiency, RF bandwidth); not entered.
- Fan-out array 200 channels and the Fig. 25 spacing labels 5.3 um / 15.4 um: no `n_channels` / `pitch_um` for
  waveguide_platform (notes only).
- Fig. 11 holographic contact-printing experiment (0.4 um Cr master, p.6): fabrication demonstration, no component.
- Theory (Sec. II, Fresnel lens efficiency limits 90.2 % / 35 %, Eq. (22) 40.5 %), IOFSS design projections (p.19):
  calculations, not entered.

Fab / facility orgs: fan-out fab `org_osaka_university` (time-correct name as printed; the registry also has
`org_the_university_of_osaka`). Basis: p.4-5 Sec. III-B says the EB writing system "is being used in the authors'
laboratory" and "has actually been used for fabrication of the devices reviewed", and the fan-out pattern was written
with that system's tilt-scan function (p.11); the etching site is not stated. Photodiode fab empty ("was used to
fabricate", no org). No facility. No missing orgs.

## lit:alonsoramos2010 (2 components / 22 metrics)

Optics Express 2010 design paper (Universidad de Malaga, NRC Canada). Simulation only: in-house Fourier eigenmode
expansion tool checked with RSoft FDTD; nothing fabricated or measured (the conclusion's "has been demonstrated" refers
to the design). Both rows `row_kind: design`, fab empty.

Components:
- `cmp_lit_alonsoramos2010_gc_rib1p5um` (fiber_chip_coupler.grating, soi_rib, 15 rows): CE 65.6 % (EME, access slab to
  SMF-28, 1550 nm) and 65.1 % / 1.86 dB (FDTD Gaussian input, 1550 inferred), 3-dB bandwidth ~40 nm, back-reflection
  27.88 dB from P_R = 0.163 % (simulated, arithmetic on a simulated value), radiation angle -13.4 deg as
  `fiber_angle_deg`, Bloch-mode effective index 3.37, 0.5 dB excess loss at +/-2.5 um in-plane displacement
  (`misalignment_excess_loss_db`, Fig. 7(c)); geometry: period 860 nm, fill factor 0.5, etch 750 nm, Si 1500 nm,
  access slab 750 nm, grating 34.4 x 14.1 um.
- `cmp_lit_alonsoramos2010_inverse_taper_rib_slab` (waveguide_platform.other, soi_rib, 7 rows): IL < 0.2 dB for
  L > 1000 um (Fig. 9(b)), 0.5 dB at +/-3.5 um taper-grating offset (Fig. 9(c)), tip 320 nm, rib width 1300 nm, length
  ~1000 um, Si 1500 nm, rib etch 750 nm.

Values not entered and why:
- 88.9 % of the incident power radiated upwards (p.9): fraction of the guided input, not a directionality
  (registry definition excludes input-referenced fractions).
- Near-field / fiber-mode overlap 73.7 % (Fig. 7(b) label): no parameter.
- Reflection 0.16 % at the taper-grating boundary (p.8): same quantity as the device P_R 0.163 % (p.10); kept only on
  the grating row (note), not duplicated on the taper.
- Conventional-taper comparison (Bloch-mode excitation 0.12 / 0.11 / 0.09, 31.6 % reflection, p.7-8): comparison
  case, not a proposed component.
- Regions-of-interest limits (0.035-0.36 Np/um, 10 % reflection, 60 % overlap bound, p.8) and the < 25 nm variation of
  the optimum access height over 1530-1570 nm (p.7): design criteria / sensitivity, no parameter.
- "Typical bandwidth (~40 nm)" of grating couplers (p.3) and the 80 % unapodized overlap limit (p.8, ref. [28]):
  generic / cited.
- n_periods (34.4 / 0.86 = 40) not printed; not computed.

Fab / facility orgs: none (nothing fabricated). No missing orgs.

## lit:doerr2018 (0 components / 0 metrics)

Proceedings of the IEEE 2018 review (Acacia Communications). No rows:
- Component numbers in Sec. IV are generic state-of-the-art statements or cited (0.7 dB/cm [14]; GC ~1.0 / ~2.0 dB,
  > 3.5 dB C-band, ~2 um 1-dB tolerance; edge couplers < 1.5 dB; Ge PD ~10 nA, 1.1 A/W; modulator 0.2 / 1.5 V-cm,
  65 / 10 dB/cm, 15 / 2.5 pF/cm with [29], [31]); the PD bandwidth numbers (44 GHz, > 75 GHz) are a worked example.
- BGA coherent transceiver (Figs. 12-13) is the first author's OFC 2017 paper (ref. [41]); 370 nm span (Fig. 16) and
  OCT (Figs. 17-18) are refs. [43] / [45], the authors' own earlier work: reproduced, not entered.
- Receiver "mean losses from fiber to photodetector current are less than 1.7 dB with best numbers less than 1.0 dB"
  (p.8 Sec. VI, uncited): a whole-receiver path (coupler, polarization diversity, hybrid, PD) of unnamed shipping
  products, no component class and no identified sample; not entered.
- Figs. 9, 14, 15 (chirp waveforms, BER / OSNR curves at 30 Gbaud and 100 Gb/s): system-level, no component value.

Fab / facility orgs: none. No missing orgs.

## lit:herrerobermello2019 (2 components / 31 metrics)

IEEE Photonics Journal 2019 design paper (CSIC Instituto de Optica, Universidad de Malaga, NRC Canada); 3D FDTD only,
nothing fabricated; both rows `row_kind: design`, fab empty. The fabricated nominal design is the merged
lit:herrerobermello2020 row (tilt 7 deg, 417 periods); conventions follow it (ER as `per_db`, duty cycle as
fill_factor derived).

Components:
- `cmp_lit_herrerobermello2019_pbs_si220_tilt7_n417` (polarization.pbs, soi, 22 rows): IL 0.32 dB TE / 0.51 dB TM and
  ER 36.4 / 35.2 dB at 1550 nm; IL < 1 dB and ER > 20 dB over 1504-1635 nm (both polarizations); IL+ER bandwidth 131 nm
  nominal, 128 nm at 45 % duty cycle (1497-1625 nm), 130 nm at 55 % (1516-1646 nm), > 120 nm for +/-20 nm MMI width;
  centre ~1550 nm; geometry: L_MMI 92.4 um, 417 + 50 (taper) periods, SWG period 220 nm, fill factor 0.5, MFS 110 nm,
  W_MMI 4000 nm, access width 1000 nm, Si 220 nm, BOX 3 um, cladding 2 um (assumed).
- `cmp_lit_herrerobermello2019_pbs_si260_tilt12_n423` (polarization.pbs, soi, 9 rows): IL < 0.6 dB TE / < 1.5 dB TM,
  ER > 30 dB TE / > 20 dB TM within a 116 nm band (edges not printed, band unspecified + note), IL+ER bandwidth 116 nm,
  L 95.1 um, 423 periods, period 220 nm, Si 260 nm.

Values not entered and why:
- SWG tilt angles 7 deg / 12 deg (and the 7-9 / 12-15 deg splitting ranges, p.5): no parameter (registry gap).
- Fig. 3 port overlaps P_TE,P2 = 0.94, P_TM,P3 = 0.90 and conversion terms (2.6e-7 ... 3.0e-8): the paper's own IL rows
  in dB cover the transmission; the small differences to 0.32 / 0.51 dB are left to the figure.
- Polarization purity "virtually 100 %"; leakage < 0.1 dB for a 2 um BOX / 1 um cladding variant (p.4, a partial loss
  term of a stack variant); bandwidth loss > 60 % at 40 % / 60 % duty cycle (relative, p.6): not entered.
- Table 1 rows of other works (p.7): cited.
- Simulation grid / window: setup, not entered.

Fab / facility orgs: none. No missing orgs.

## Judgment calls for the auditor

1. suhara1986 review rows: the fan-out crosstalk (ref. = authors' unpublished 1985 work) and the uncited LOCOS
   photodiode > 90 % are treated as first reported in this review; every other value is cited or reproduced.
2. suhara1986 fan-out fab `org_osaka_university` from the "authors' laboratory" EB-system statement (p.4-5) plus the
   tilt-scan writing of this pattern (p.11); empty is the alternative if that statement is read as too general.
   `org_osaka_university` (printed name, renamed org) chosen over `org_the_university_of_osaka`.
3. suhara1986 fan-out as `waveguide_platform.other` with `crosstalk_db` (neighbouring-guide crosstalk of an array);
   `fiber_interface.fan_out` would allow `n_channels` / `pitch_um` but the array feeds a detector array, not fibers.
4. suhara1986 "guide-to-diode coupling efficiency" stored as `absorbed_fraction_pct` on a photodetector.other row,
   platform empty (guiding film of that structure not stated).
5. alonsoramos2010: radiation angle -13.4 deg entered as `fiber_angle_deg` (simulated); P_R 0.163 % converted to
   27.88 dB `simulated`; the two 0.5 dB tolerances as `misalignment_excess_loss_db` with the +/- offset in condition;
   platform `soi_rib` (cheben2007 1.5 um SOI precedent) for both rows.
6. herrerobermello2019: duty-cycle and MMI-width tolerance results entered as extra `il_er_bw_nm` rows with the
   perturbation in condition (not `width_tolerance_nm`, whose criterion would be a bandwidth).

## Registry gaps

- `swg_tilt_angle_deg` (polarization, splitter, waveguide_platform): angle of subwavelength-grating segments to the
  transverse axis; skipped values 7 deg (220 nm design) and 12 deg (260 nm design), lit:herrerobermello2019 p.5 / p.6.
- `diffraction_efficiency_pct` (reflector / micro_optics / free_space_emitter, possibly an acousto-optic deflector
  subtype): power diffracted into the wanted order of a grating deflector, lens or Bragg cell; skipped: suhara1986
  blazed gratings up to 70 % (p.8) and Fig. 28 Bragg-cell channels (p.13).
- `n_channels` / `pitch_um` for waveguide_platform arrays: skipped suhara1986 200 channels, 5.3 / 15.4 um (p.11-12).
