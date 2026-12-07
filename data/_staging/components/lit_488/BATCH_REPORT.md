# lit_488 batch report

Papers: lit:erdogan1997, lit:wang2020d, lit:goh1997. verified_on 2026-12-06. Totals: 8 components, 24 metric rows,
0 attribute rows. `merge_component_staging.py lit_488 --dry-run`: 0 errors (3 duplicate warnings belong to merged rows
of other papers).

Page-1 titles match the source rows for all three (erdogan1997 "Fiber Grating Spectra", JLT 15(8) 1997; wang2020d
"Tolerant, broadband tunable 2 x 2 coupler circuit", OE 28(4) 2020; goh1997 "Estimation of Waveguide Phase Error in
Silica-Based Waveguides", JLT 15(11) 1997). No correction / erratum. erdogan1997 and goh1997 carry the IEEE
institutional stamp; values were checked against page renders (pages re-rendered at 300-400 dpi in the scratch
folder for figure readings).

## lit:erdogan1997 (4 components / 17 metrics)

Invited tutorial on fiber-grating theory. Only the four measured gratings shown as experimental examples are rows
(fiber-only passive parts, in scope; platform `other`, kim2004 / kim2005 CFBG precedent).

| component | class | metrics |
|---|---|---|
| cmp_lit_erdogan1997_fbg_uniform_1mm | reflector.bragg | reflectivity 87 % (fig), peak 1559.0 nm (fig), FWHM 1.4 nm (fig), first-zero width 1.9 nm (fig), kappa 16.4 /cm (author_estimate), length 1000 um (derived) |
| cmp_lit_erdogan1997_lpg_uniform_50mm | reflector.band_stop | notch depth 0.68 dB (fig, from T_min about 0.855), centre 1545 nm (fig), FWHM 10 nm (fig), kappa 0.078 /cm (author_estimate), length 50000 um (derived) |
| cmp_lit_erdogan1997_fbg_gaussian_5mm | reflector.bragg | stopband centre 1541.5 nm (fig), width at 50 % transmission 2.4 nm (fig), length 5000 um (derived) |
| cmp_lit_erdogan1997_fbg_gaussian_flexcore | reflector.bragg | Bragg dip 1541 nm (printed, measured), FWHM length 4000 um (derived) |

Not entered:
- All calculated spectra (Figs. 5, 7, 10-19, 22, 24) and design examples (L = 1 cm, 1550 nm, index change 1e-4 /
  4e-4; Gaussian grating FWHM 5 mm, 7.25e-4; tilt study): theory, no fabricated device.
- Induced index changes (8e-4, 2e-3, 2.8e-3), visibility about 1, LPG effective-index difference 0.0042: no
  parameter (see registry gaps); kept in component labels / notes.
- Fig. 6 design wavelength 1558 nm: a theoretical weak-grating Bragg wavelength, noted in the centre-wavelength row,
  not a separate row.
- Fig. 20 / 21 stopband depth: transmission floor at about zero on a linear axis (not readable in dB). Fig. 21(a)
  stopband width: its x axis carries no tick labels (only Fig. 21(b) does), so not read.
- Fig. 20(a)/(b) radiation-mode loss spectra and Fig. 21 cladding-mode resonances: no defined single metric.

Judgment calls:
- LPG class: `reflector.band_stop` (a transmission band-rejection filter; reflector holds center / FWHM / extinction /
  kappa / grating length). Alternatives: `mode_converter.other` (huang2019a / li2021 LPG precedent, but those are
  integrated mode filters) or `wdm.other`. Coordinator may re-class.
- kappa_per_cm basis `author_estimate`: printed kappa L divided by the printed length; the paper computes kappa L from
  an induced index change of unstated origin (fit or estimate).
- extinction_db 0.68 is a figure reading converted to dB: kept `extracted_from_figure` with the linear reading and the
  conversion in notes (not `derived`), since the input itself is a figure reading.
- Fig. 20 and Fig. 21 gratings treated as two physical gratings (different printed length and index change).
- The paper does not say who wrote or measured the gratings and gives no citation for the measured data; treated as
  the author's own data (no attribution to earlier work printed). Fig. 20 / 21 sit in the cladding-mode section that
  points to ref. [33] for theory only.
- Fab empty on all rows (no fabrication statement). No facility. Corning named only as the fiber maker (note).

## lit:wang2020d (3 components / 6 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2020d_dc_5050 | splitter.directional_coupler | cross coupling 75 % @1525, 15 % @1575 (printed linear model of the measured DC, measured), about 50 % @1550 (measured) |
| cmp_lit_wang2020d_tunable_coupler_a | splitter.other | coupling_variation <= 0.05 over 1525-1575 nm (derived from printed 5 %) |
| cmp_lit_wang2020d_tunable_coupler_b | splitter.other | split_ratio 0-100 % (range, measured LUT settings), coupling_variation <= 0.05 (derived), 0 % setting suppression 24-29.3 dB over 1530-1575 nm (fig) |

Fab `org_imec;org_europractice`, process "imec ISiPP50G (Europractice MPW)" on all three rows (p.8 Sec. 5 "fabricated
on IMEC's standard ISiPP50G ... accessed through the Europractice multi-project wafer service"). Platform `soi`
(stack not stated). No facility.

Not entered:
- Device C (nominal DC 70:30): fabricated (p.8) but no result shown or attributed to it; not a row.
- Fig. 10 Nelder-Mead broadband 40 % / 50 % settings (ripple from grating-coupler Fabry-Perot): the device is not
  named (ambiguous sample identity).
- Fig. 9 gradient-descent search: no number, device not named.
- Fig. 7(c,d) device A measured coupling / variation maps (dB colour maps): no printed value; heater power per 2 pi
  could be estimated from the map periodicity (about 37 mW) but is not stated -> not entered.
- Thermo-optic phase shifters (diode in series, ref. [9]): no stated metric; not a row.
- All simulation results (Figs. 2-5, Fig. 7(a,b): 3 % / 1 dB variation regions, 25:75 tolerance window): generic
  design analysis, not tied to a fabricated component metric.
- Grating couplers: no values.

Judgment calls:
- Tunable coupler class `splitter.other` (franken2025a precedent: variable-ratio 2x2 MZI coupler, not a switch).
- coupling_variation <= 0.05 entered on both A and B: the conclusion states "within 5%" in measurement "for different
  tunable couplers with intentional variations in the directional couplers"; A (Fig. 7) and B (Fig. 8) are the two
  devices with measured data. If the auditor reads the statement as not identifying devices, drop the A row (A would
  then have no metric and should be removed).
- Device A nominal split conflict as printed: text 60:40 (p.8), Fig. 7 caption "50:50"; noted.
- DC row: the Fig. 3(c) DC is "a single 50:50 DC used in our fabricated device"; which tunable coupler it belongs to is
  not stated and conflicts with the nominal 60:40 / 65:35 / 70:30 designs; kept as its own row with the conflict in
  notes. 75 % / 15 % are the paper's linear simplification of the measured curve (fit of own data inside its range ->
  measured; measured curve endpoints about 0.77 / 0.13 noted).
- Device B extinction: read as the magnitude of the measured 0 % trace (best coupling dB axis) relative to the 100 %
  setting at about 0 dB; the legend's -30 dB is the target, not a measurement.

## lit:goh1997 (1 component / 1 metric)

| component | class | metrics |
|---|---|---|
| cmp_lit_goh1997_awg_conventional_075 | wdm.awg | crosstalk 25 dB (printed experimental value, type not stated, band unspecified) |

Not entered (registry gap, main result of the paper): measured phase-error standard deviation per unit length of
three FHD / RIE GeO2-SiO2 straight waveguides (NTT PLC, Table I p.2): 0.75 % Delta (7.3 x 6.0 um core, V 2.69)
0.8e-2 rad/mm; 1.28 % (5.0 x 5.0 um, V 2.68) 2.4e-2 rad/mm; 1.79 % (3.8 x 4.5 um, V 2.63) 2.8e-2 rad/mm (least-squares
slopes, p.3 Sec. IV; p.4 Fig. 7 labels; p.4 Fig. 8), 12 chips per Delta, MZI arm lengths 10-55 mm, 1.55 um
depolarized light; fitted core-size error sigma 2.1e-3 um and refractive-index error sigma 1.9e-6, correlation length
> 55 mm, worst-case width error 0.025 um (p.1 abstract; p.3 Sec. IV). With no performance parameter the three
waveguides are geometry-only and not rows.

Also not entered:
- Fig. 5 symmetric-MZI transmittance example (Cr thin-film heater; about 800 mW between extinction points, about 17
  dB dip): the waveguide Delta and arm length of this example are not stated (ambiguous sample).
- Fig. 9 / Fig. 11 AWG crosstalk estimates (-60 dB ideal, -25 dB at 0.2 rad, optimum Delta 0.85 / 0.7 %, reflection
  type -39 dB at 0.3 %): model estimates for generic AWG types, not a designed device.
- Introduction values (-38 dB requirement, -29 dB practical AWGs): cited ([4], [6]).

Judgment calls:
- The -25 dB experimental AWG point: the paper gives no citation and no description (channel plan, wavelength, maker)
  for it; entered as measured with that caveat in notes. If the auditor judges it to be an earlier NTT result
  reproduced without attribution, delete the row (goh1997 then has 0 rows).
- Fab empty on the AWG: the first-person "We fabricated three kinds of silica-based waveguides" (p.2 Sec. III; all
  authors at NTT Opto-electronics Laboratories, alias of org_ntt exists) covers the phase-error test waveguides only.
  The acknowledgment thanks named staff "for their help in planar lightwave circuit fabrication" without naming an org.

## Missing fab / facility orgs

None. (wang2020d: org_imec and org_europractice exist; goh1997 NTT Opto-electronics Laboratories already aliases to
org_ntt, but no row uses it.)

## Registry gaps

1. Waveguide phase-error statistic: proposed `phase_error_std_rad_per_mm` (unit rad/mm, classes [waveguide_platform],
   def "standard deviation of the optical phase error per unit waveguide length from an ensemble of interferometers;
   correlation length, sample count and wavelength in condition"). Skipped values: goh1997 0.8e-2 / 2.4e-2 / 2.8e-2
   rad/mm (p.4 Fig. 7, Fig. 8; p.3 Sec. IV).
2. Process-variation sigmas for a waveguide platform: proposed `width_error_std_um` (um) and `index_error_std` (1) on
   waveguide_platform, def "standard deviation of core width / refractive index inferred from phase-error data or
   wafer metrology; method in condition". Skipped values: goh1997 2.1e-3 um, 1.9e-6 (p.1 abstract; p.3 Sec. IV;
   fitted -> author_estimate).
3. Grating index modulation: proposed `index_modulation` (unit 1, classes [reflector, wdm, laser], def "induced
   (ac or dc) refractive-index change of a grating as printed; which one in condition"). Skipped values: erdogan1997
   8e-4 (p.5), 2e-3 (p.14), 2.8e-3 (p.15).
