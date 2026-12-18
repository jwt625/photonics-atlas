# lit_655 batch report (2026-12-18)

| paper | components | metrics |
|---|---|---|
| mair2001 | 0 | 0 |
| hennessy2007 | 1 | 4 |
| xie2020c | 1 | 20 |
| zhao2021a | 6 | 61 |
| total | 8 | 85 |

Page-1 titles match the source rows (mair2001 and hennessy2007 are the arXiv preprints quant-ph/0104070v3 and
quant-ph/0610034 of the listed Nature papers; values from the preprints only, noted on the component row). No
correction notices, no garbled text layers. No modulator rows, so no attributes file.
`merge_component_staging.py data/_staging/components/lit_655 --dry-run`: +8 components, +85 metrics, 0 errors (the
five duplicate-value warnings it prints belong to other, merged batches).

## mair2001 (0 rows)

Orbital-angular-momentum entanglement from spontaneous parametric down-conversion in a 1.5 mm BBO crystal (bulk),
analysed with film phase holograms (5 x 5 mm, 20 lines/mm; about 80 % transmission, 18 % into the first order at
632 nm) and single-mode fibers with avalanche detectors. Everything is bulk free-space optics or setup equipment (bulk
crystal parts are out of scope; measurement setup is not a component). The 70 % Gaussian-beam fiber coupling and the 2-3 %
overall collection efficiency are setup loss-budget terms. Visibilities 0.976 / 0.916 are quantum-optics results, not
component values. Nothing entered.

## hennessy2007 (1 component, 4 metrics)

Row: GaAs photonic-crystal membrane nanocavity on one buried InAs quantum dot (`resonator.photonic_crystal`,
`suspended_gaas`). Entered: cavity emission wavelength 942.5 nm (Fig. 1 caption / Fig. 1(d), measured), mode linewidth
0.071 nm -> 71 pm (p.4, derived unit conversion), mode FWHM 24.1 GHz -> 24100 MHz (p.5, derived), Q ~ 13,300 (p.5,
q_loaded, measured, approx).

Judgment calls:
- (a) Linewidth / Q wavelength: the measurements were taken after condensation tuning toward an exciton about 4.1 nm
  longer than the 942.5 nm cavity line; no wavelength is printed for them. Entered `band nir_below_o`,
  `wavelength_inferred true` with the reason, not a computed wavelength.
- (b) 71 pm and 24.1 GHz are both kept: printed separately (cavity-like PL peak at detuning > 0.05 nm, p.4; FWHM of the
  mode from a single Lorentzian at 1 uW pump, p.5 and note 16). They agree (0.071 nm at 942.5 nm is about 24 GHz).
- (c) Unqualified Q -> `q_loaded` with a note; printed with the FWHM, standard Lorentzian width, basis measured.
- (d) Highest Q 26,000 for a cavity with a single buried dot (p.10 note 11) belongs to an unidentified other device:
  not entered, in component notes.
- (e) Fab empty: "We then fabricated" (p.3) is first person, but the authors are at ETH Zurich and UC Santa Barbara
  (first author at both) and the place of fabrication is not stated.

Not entered: lattice constant and r/a (not printed); cavity design type (the AFM image looks like a line-defect
cavity, but the text never names it); quantum-dot positioning accuracy 30 nm (p.2; `placement_error_um` is not allowed
for resonator); mode-emission lifetime 1.3 ns (off-resonant PL decay fed by the dot, not the cavity photon lifetime);
polariton decay 13.3 ps; exciton lifetimes 7.6 ns / 1.6 ns / 60 ps and the factor-120 reduction; coupling g 18.4 GHz
(Rabi splitting, p.5) and 20.7 GHz (lifetime fit, p.6 / p.9); background emission rate 15 MHz; g2 54 % (no registry
parameters; cavity-QED quantities of the dot-cavity system).

## xie2020c (1 component, 20 metrics)

Row: four-mode TE0-TE3 multiplexer, inverse-designed pixelated region with etched air nanoholes (`mode_converter.mdm_mux`,
platform `soi`).

Entered: back-to-back IL < 3 dB (device_total of the MUX pair, measured); single-MUX IL < 1.5 dB (per_component,
derived: the paper halves the pair value); crosstalk at 1550 nm per input from the Fig. 7 labels 21 / 20 / 23 / 19 dB
(TE0 / TE1 / TE2 / TE3, measured, back-to-back); crosstalk > 14.6 dB over 1510-1570 nm (measured); simulated single-MUX
IL ~1 dB and CT > 18 dB at 1550 nm; simulated nanohole-diameter tolerance +/- 10 nm (`width_tolerance_nm`, criterion
IL < 2.5 dB and CT < -14 dB); geometry: footprint 32.4 um2 (5.4 x 6 multiplied out), region length 6 um, input /
output widths 600 / 1600 nm, hole diameter 130 nm, hole spacing 30 nm (`min_feature_nm`), 220 nm Si, 2 um BOX,
4 inputs / 1 output.

Judgment calls:
- (a) The measured ILs are "at peak wavelength" with the peaks unstated: entered with the measured span 1510-1570 nm,
  `wavelength_inferred true`, reason in notes.
- (b) Back-to-back pair scope `device_total` with the pair in `includes`; normalization reference of the spectra not
  stated (grating couplers about 6 dB per facet).
- (c) Body text "lower than -19 dB" at 1550 nm equals the smallest Fig. 7 label (I4) and is not entered separately;
  abstract "~-20 dB" noted. The labels are printed numbers, so basis measured, not figure readings.
- (d) `width_tolerance_nm` used for a hole-diameter window (the definition lists widths of waveguides, tips, MMIs,
  sub-gratings; a hole diameter is a lateral dimension). If the coordinator reads it as outside the definition, delete that row (m10).
- (e) Fab empty: "is fabricated" (passive, no org); authors at Harbin Institute of Technology (Shenzhen) and Shanghai
  Jiao Tong University. SOITEC is the wafer supplier (note only).

Not entered: simulated temperature robustness (IL change < 0.5 dB for TE0-TE2 over 300-400 K, average CT fluctuation
< 20 %; no registry parameter for a temperature-induced loss change); 830 pixels (no parameter); grating couplers
(about 6 dB per facet, stated in passing for the test circuit; no design, no row).

## zhao2021a (6 components, 61 metrics)

Rows: five fabricated 1x2 subwavelength nano-teeth directional-coupler splitters of the first chip (Fig. 6; Ltop 1.65,
1.5, 1.3, 1.1, 0.8 um for PSR 0.5-0.9), and one family row for the eight-device Ltop series on a second chip (Fig. 7),
all `splitter.directional_coupler`, `soi_strip` (one full etch, p.3).

Entered per Fig. 6 device: through-port split ratio at 1550 nm read off Fig. 6(a) (45 / 56 / 66 / 78 / 90 %,
`extracted_from_figure`, +/- 2 %); excess loss < 1 dB over 1520-1605 nm on the four devices other than PSR 0.9
(measured, normalized to straight waveguides); on the PSR 0.5 device the measured and simulated PSR fluctuation ~0.05
(`coupling_variation`); design geometry on each (W0 385 nm, gap 345 nm, nano-teeth pitch 250 nm, trapezoid taper 2 um,
Lc 11.5 um, footprint 15.12 um2 derived from 11.5 x 1.315 um, 220 nm Si, 2 um BOX, 1 um SU-8).
Family row: mean EL ~0.65 dB at 1550 nm (n 8 counted from Fig. 7(b)), range 0.4-0.9 dB (printed 0.65 +/- 0.25 dB,
derived, n 7 without the circled point), simulated EL < 0.13 dB over 1500-1620 nm (Ltop 0.3-1.7 um), Lc, footprint.

Judgment calls:
- (a) One row per Ltop design (sibling designs), plus a family row for the second-chip series whose per-device values
  are only in Fig. 7; per-device Fig. 7 PSR / EL readings not entered.
- (b) "ELs are less than 1 dB, besides PSR = 0.9" entered on each of the four devices it covers (each curve satisfies
  it), not on a representative row. The 50:50 curve in Fig. 6(b) rises above 1 dB near 1600 nm (reading); printed bound
  kept with a note.
- (c) PSR = Tthrough / (Tthrough + Tcross) is a fraction of the total output, entered as `split_ratio_pct` of the
  through port with the definition in condition.
- (d) "Fluctuation amplitude around 0.05" entered as `coupling_variation` (variation of the PSR equals variation of the
  cross fraction); peak-to-peak vs half amplitude not stated (noted).
- (e) Simulated EL < 0.13 dB is stated for the whole simulated Ltop family; placed on the family row (not on a fabricated
  design row).
- (f) Fab Zhejiang University on all six rows: first-person "we fabricated a series ... on another chip" (p.3) with one
  fabrication flow described, all authors at Zhejiang University (two also at its Ningbo Research Institute, a sub-unit).
  The first chip itself is described in passive voice only: borderline for the five Fig. 6 rows.

Not entered: simulated width tolerance "~+/- 10 nm" (criterion not stated); tip-roundness PSR variation "less than 0.6"
over 0-40 nm (Fig. 4; the printed number and the "um" axis labels look inconsistent with the text's nm); PSR-vs-Ltop
slope 0.51 per um (no parameter); EL of the PSR 0.9 device (only "slightly higher", no number); "> 80 nm bandwidth"
(no criterion); nano-teeth height 350 nm, Wt 200 nm, nano-teeth-taper amplitudes 222.5 / 127.5 nm and period 8 um (no
role-specific parameters; in notes); grating couplers (period 640 nm, duty 0.5, etch 70 nm; no performance value, not a
row).

## Missing orgs

None: the only fab org (Zhejiang University) is in the registry; no facility is named in any of the four papers.

## Registry gaps (proposals, for the coordinator)

- Emitter-cavity coupling rate g (GHz) for `resonator`: hennessy2007 g = 18.4 GHz (Rabi splitting, p.5) and 20.7 GHz
  (lifetime fit, p.6 / p.9). Definition: single-emitter vacuum coupling rate g / 2 pi of a cavity mode, method in
  condition. Probably out of the PIC component scope; listed only because the value is skipped.
- `placement_error_um` for `resonator` (emitter-to-cavity alignment): hennessy2007 30 nm (p.2).
- Temperature-induced IL change of a passive device (dB over a stated temperature span): xie2020c simulated < 0.5 dB
  over 100 K for TE0-TE2 (p.3, Fig. 5).
