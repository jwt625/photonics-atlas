# lit_656 batch report (2026-12-18)

| paper | components | metrics |
|---|---|---|
| nedeljkovic2015 | 3 | 18 |
| wohlfeil2016 | 2 | 13 |
| gao2016 | 4 | 25 |
| bai2017 | 1 | 13 |
| nespola2018 | 1 | 2 |
| total | 11 | 71 |

Page-1 titles match the source rows (no erratum, no wrong paper). No modulator rows, so no attributes file.
`merge_component_staging.py --dry-run`: 0 errors (+11 components, +71 metrics). No existing rows for these papers.

## nedeljkovic2015 (mid-IR SOI Fourier-transform spectrometer)

Rows: SOI rib waveguide; spectrometer FTIR1 (42 straight-arm MZIs, MMI tree); spectrometer FTIR2 (20 spiral-arm MZIs,
Y-junction tree).

Judgment calls:
- (a) Class `wdm.other` for the spatial-heterodyne FT spectrometers (no FT-spectrometer precedent; AWG spectrometers
  are `wdm.awg`). Resolution (FWHM of the retrieved line, 2.7 / 2.9 nm) entered as `bw_fwhm_nm`, measured FSR 57 / 29 nm
  as `fsr_nm`; nominal FSRs 58.8 / 28 nm as `fsr_nm` `author_estimate` (design values, Eq. 2, no simulation stated).
- (b) MZI insertion loss 1.5-3.5 dB (p.3) on FTIR1 only: the text ties it to the straight-arm MZIs; scope
  `per_component`, method `reference_structure` (normalization structures with the same splitting trees).
- (c) Thermal fringe shift 180 pm/K measured on "a few MZIs" (p.3) without the chip named: not entered on either
  spectrometer (sample identity ambiguous), stated in both notes.
- (d) Wavelength not printed with the loss / resolution values: `mid_ir` with `wavelength_inferred` (devices optimized
  for 3715-3800 nm, p.2).
- (e) Footprints 0.95 / 0.57 cm2 converted to um2 (`derived`).

Not entered: design resolution 2.8 nm and Lmax 1.383 mm (notes; no parameter for a maximum path difference); 2 dB ER
variation along the array (note); SWG nanohole grating coupler (geometry only: period 2.09 x 1 um, fill factors
0.35 / 0.5, 400 nm etch; no performance, not a row); 1x2 MMI (geometry only, in the FTIR1 note); losses of earlier work
(refs. 5-7).
Fab / facility: none stated (passive fabrication sentence, authors at three orgs).

## wohlfeil2016 (2D grating coupler for mode-division multiplexing)

Rows: 2D MDM grating coupler; heater phase shifter.

Judgment calls:
- (a) The only measured loss, "-22 dB" from laser source to power meter with LP01 selected (p.4), entered on the grating
  row as `insertion_loss_db` 22, scope `fiber_to_fiber`, with the full path in `includes` (1D input GC, MMI, heater arm,
  2D GC, 20 m FMF, FMF-SMF butt joint). Wavelength not printed for it: `band unspecified` (design 1.55 um, field maps
  at 1600 nm).
- (b) Grating geometry (period 570 nm, groove 350 / ridge 220 nm, 21 periods, 210 nm etch) is the optimum of the Fig. 4
  scan, entered as `design_target`; fill factor 0.386 = ridge / period (`derived`).
- (c) 150 nm epitaxial Si on the grating entered as `layer2_thickness_nm` (closest role parameter).
- (d) `mfd_fiber_um` 11 um = 2 x w0 (5.5 um e^-1 radius) of the assumed parabolic few-mode fiber, `author_estimate`.
- (e) Heater 130 ohm ("approximately", origin not stated) `author_estimate`.
- (f) The device was presented before at a conference (ref. 9); the paper says the FMF tests are new. Values kept (journal
  extension).

Not entered: simulated overlap integrals 0.7-0.8 (Fig. 5; an overlap, not a coupling efficiency); crosstalk "below the
numerical accuracy" (no number); heater voltages 1.2 / 2.2 V (no Vpi printed); TE10 generator MZI, 1x2 MMI and 1D GCs
(no values).
Fab / facility: none stated. OFS supplied the few-mode fibers (note).

## gao2016 (SiN 2x2 MZI PBS)

Rows: PBS; asymmetric 3-dB DC; s-bend; 100 um input taper.

Judgment calls:
- (a) Minimum IL 0.13 dB TE / 0.34 dB TM: `statistic best` over the measured 1530-1610 nm band, scope `de_embedded`
  (normalized to averaged 800 nm reference waveguides). Measurement error +/- 0.15 dB in notes.
- (b) PBS ER (output-port power ratio) as `per_db` (merged PBS precedent). TM "> 20 dB over the entire C band": `band
  c_band`, no nm edges (not printed). TE extinction width 80 nm `ge` (`derived`, window-limited); no TM width (C-band
  edges not printed).
- (c) DC row has only a simulated value (3-dB point at 1550 nm for both polarizations, Fig. 2): `split_ratio_pct` 50
  `simulated`, row `fabricated` (the coupler is on the chip).
- (d) S-bend (< 0.015 dB per s-bend, design) and taper (< 0.005 dB) rows carry simulated values only; the about 0.06 dB
  s-bend contribution to the PBS loss (p.3-4) is a note (number of s-bends not stated).
- (e) Sidewall "almost vertical (less than 1 deg error)" entered as `sidewall_angle_deg` 89 `gt`, measured (SEM).
- (f) Conference version ref. 25 by the same authors; journal values kept.

Not entered: simulated IL / ER curves (Figs. 6-7), eigenmode indices of the s-bends and phase calculations (p.2-3),
SSC tip 200 nm (no performance).
Facility: `org_melbourne_centre_for_nanofabrication` ("performed in part at the Melbourne Centre for Nanofabrication
(MCN) in the Victorian Node of the Australian National Fabrication Facility", p.1); ANFF itself not added (merged MCN
rows with the same wording list MCN only). Fab empty (passive fabrication, authors at NICTA and The University of
Melbourne).

## bai2017 (hybrid plasmonic grating TM-pass polarizer)

Rows: one `design` row (simulation-only paper; the Fig. 1 caption says "fabricated on SOI platform" but nothing is
fabricated or measured).

Judgment calls:
- (a) Platform `soi` (light in the 340 nm Si waveguide with Ag strips above an SiO2 gap), as the merged hybrid-plasmonic
  PBS (chee2012); class `polarization.other` (merged TM-pass polarizers).
- (b) TM transmission > 0.95 over 1.45-1.65 um entered as IL < 0.223 dB (`simulated`, formula in notes).
- (c) Tolerances as `width_tolerance_nm` windows: metal strip length d (-30, 30) nm for ER > 19 dB and IL < 0.1 dB
  (d is a length along propagation, not a width: auditor may prefer notes only); core width (-30, 10) nm for ER > 12 dB
  and (-30, 30) nm for IL < 0.3 dB.

Not entered: metal height hm 85 nm, gap g 50 nm, strip width 1 um, d 260 nm (core_material; no role parameter for a
metal strip on a polarizer); mode overlap ratio 0.98 and effective-index curves (Figs. 2-3); TM reflection peak at
1.71 um (no value); polarizer comparisons with refs. 21, 22, 28 (cited work).

## nespola2018 (SiP polarization rotator for PM-PAM)

Rows: one `polarization.compensator` row.

Judgment calls:
- (a) PER > 25 dB "for CW signals, it was tested" (p.3) entered as measured. The sentence follows one about ref. 5's
  architecture and shows no data; the auditor may read it as recalled from the authors' conference paper (ref. 2) and
  delete it.
- (b) Fiber-to-fiber IL about 20 dB (free-space micro-optic coupling) entered `approx`, `band unspecified` (no operating
  wavelength in the paper; the 1300 nm laser belongs to the data-center fiber SOP measurement).
- (c) Platform empty: "silicon photonic" only, waveguide stack never stated.

Not entered: 25 kHz small-signal bandwidth of each phase section (quoted from the authors' ref. 2); tracking speed
> 100 rad/s and BER results (system level; registry gap below); data-center SOP statistics (fiber link, not a
component); off-the-shelf LN modulators of the transmitter (setup).
Fab / facility: none stated (authors at ISMB, Cisco and Politecnico di Torino).

## Missing orgs

None (MCN is in the registry; no fab statements in this batch).

## Registry gaps

- Polarization tracking speed: > 100 rad/s with negligible BER penalty, 100 rad/s for 2 h below KP4 (nespola2018 p.3-4,
  Figs. 5-6). Proposed `tracking_speed_rad_per_s` (polarization, switch_fabric): highest SOP rotation speed tracked under
  the stated criterion (criterion and signal in condition).
- `n_stages` for polarization controllers: 5 MZ stages (nespola2018 p.3); currently wdm only.
- Maximum path difference of an MZI-array spectrometer, Lmax 1.383 mm (nedeljkovic2015 p.1); same gap as the
  interferometer optical path difference reported in lit_650.
- Metal-to-core gap and metal thickness of a hybrid plasmonic polarizer: g 50 nm, hm 85 nm (bai2017 p.2-3); `gap_nm`
  for polarization covers in-plane gaps and bilayer spacing only. Proposed: widen `gap_nm` (polarization) to the
  dielectric gap between a metal layer and the Si core.
