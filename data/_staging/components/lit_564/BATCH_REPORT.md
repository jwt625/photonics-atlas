# lit_564 batch report

Distilled 2026-12-11. Papers: lit:koch1990, lit:bao2016, lit:harty2014, lit:itoh2020.
Totals: 6 components, 23 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings
are on rows already merged from other batches).

Page-1 title check: all four cached texts match their source rows (itoh2020 prints the "Continous-wave" spelling of
the source row). None is a correction or another paper. bao2016 and harty2014 are arXiv versions (bao2016 includes
the Supplementary Information on p.7-11).

## koch1990 (J. Lightwave Technol. 1990, invited review, AT&T Bell Labs)

Components 3, metric rows 5. The paper is a review ("reviewed for nonexperts", p.1) with examples drawn from
experimental devices. Almost every device result is credited to cited work: the authors' own refs. [27] (three-section
MQW-DBR: Figs. 4, 10, 11), [48] (two-section MQW-DBR: Figs. 8, 14 and the 37 dB SMSR on p.7), [66] (extended-tuning
WDM PIC: Figs. 19, 20, ~5 mW, ~210 A), [70] (tunable laser + directional-coupler switch PIC: Figs. 23, 24, ~5 %
efficiency, ~2 mW, ~3 MHz, ~50 A, ~10 dB, < 4.5 dB, 50 MHz, BPM > 25 dB / < 1 dB), [50] (wavelength uniformity
sigma 2.7 A), [65] (44 A), [82] (private communication); other labs: Figs. 5 (BTRL), 6 (NTT), 7 and 17 (Fujitsu),
22 (Bellcore). None of these is entered (cited values, including the authors' own earlier papers).
Entered under the uncited-figure precedent (merged akiyama2007, D581: a review figure with no citation in its caption or sentence is the
paper's own content):

- `cmp_lit_koch1990_two_section_mqw_dbr_615um` and `_298um` (`laser.dbr`, `inp`; 2 rows each): discrete tuning range
  8.3 nm and 9.4 nm (printed Fig. 9 labels, `measured`), grating kappa ~140 cm-1 (p.8, `author_estimate`, origin not
  stated; stated once for both devices, which share the Bragg section, so entered on both).
- `cmp_lit_koch1990_three_section_mqw_dbr_fig15` (`laser.dbr`, `inp`; 1 row): lowest linewidth about 3 MHz at about
  1528.9 nm, `extracted_from_figure` (Fig. 15, +/- 0.5 MHz), stored in Hz.

Judgment calls:
- Fig. 9 label assignment: 8.3 nm -> 615 um, 9.4 nm -> 298 um, by line style (solid reference line and solid trace for
  615 um; dashed line and dotted trace for 298 um), checked on the full-resolution crop of the page image. If the
  auditor reads it differently, swap the two values.
- Fig. 9 and Fig. 15 devices may be the same devices as refs. [48] / [27] (the two-section and three-section MQW-DBR
  lasers of the cited figures); the paper does not say so. If the coordinator rules that uncited figures of the
  authors' own device families in a review are cited work, delete all three components (5 rows) and the paper has 0
  rows.
- Not entered, family statements with no identified device: eta_d as high as ~35 % front facet and powers as high as
  ~30 mW in uncoated MQW-DBR devices (p.10); phase-section FM 3-dB frequency as low as ~40 MHz, varying from sample
  to sample (p.14). In component notes.
- Not entered, material or generic: below-bandgap material index shift up to ~0.055 (p.8, material, not a component
  metric); alpha_N ~40 (p.10, from the [70] devices); ~15 GHz/mA FM efficiency (p.14, formula estimate for a "typical"
  device, agreement credited to [82]); "typical" active-passive overlap coupling efficiency >= 95 % (p.9, numerical,
  for the [27] layer structure); layer thicknesses ~700 A QW stack, ~3000 A guide, 200 A stop-etch (p.9, [27] device);
  the p.5 design example (kappa 20 cm-1, L_Beff 250 um, L_P 750 um) is a calculation, not a device.
- Fig. 13 spectrum (uncited) has no numeric value.

Missing orgs: none (fab empty, no fabrication statement for the entered devices).

## bao2016 (Phys. Rev. Lett. 2016, arXiv v2 with Supplementary Information)

Components 2, metric rows 8.

- `cmp_lit_bao2016_sin_ring_r100` (`resonator.ring`, `sin`; 6 rows): linewidth 100 MHz of the pumped resonance
  (`measured`: printed as the device's own value, method not described; wavelength 1551.28 nm inferred from the pump);
  R 100 um, 2000 nm x 800 nm (`design_target`); beta2 -81 ps2/km and gamma 0.9 1/W/m (`author_estimate`: inputs of
  the generalized LLE simulations chosen to reproduce the measured spectrum; same convention as the merged bao2019
  beta2 row).
- `cmp_lit_bao2016_breather_soliton_comb` (`laser.comb`, `sin`; 2 rows): breather-soliton pulse width 270 fs
  (SHG autocorrelation, sech2 deconvolution, `measured`, with the authors' caution in notes); simulated breathing
  pulse width 50-140 fs (`simulated`).

Values not entered and why:
- Round-trip time 4.5 ps, alpha 0.0024 / theta 0.0004 per round trip, TOD -0.84 ps3/km, Raman parameters: model inputs
  (no FSR is printed; an FSR from 1/4.5 ps would rest on a model input).
- Breathing frequency (nearly 4 x linewidth, > 350 MHz on p.3, 370 MHz label in Fig. S1 p.7) and comb-line power
  modulation depth ~50 % (p.3): no registry parameter (gap below).
- Breather excitation threshold vs pump wavelength (Fig. S1, power in the fiber): threshold of the breathing state,
  not an oscillation threshold; figure read only.
- Average powers 1 / 1.2 mW (Supp. p.10): estimated after the EDFA, not the device output. Notch filter (setup).
- Comb span: Fig. 1(b) spectrum has no printed span or level.

Missing orgs: none. No fabrication statement; "Birck Nanotechnology Center, Purdue University" appears only as an
author affiliation (p.1), so no facility entered.

## harty2014 (Phys. Rev. Lett. 2014, arXiv; trapped-ion qubit)

Components 0, metric rows 0. Out of scope: the paper reports qubit preparation, gate, memory and readout fidelities of
a 43Ca+ ion in a room-temperature microfabricated surface-electrode trap with integrated microwave circuitry. No
integrated or fiber-coupled photonic component is characterized; lasers, imaging optics and photon detection are
setup equipment.

## itoh2020 (Opt. Express 2020, 1.3 um InP PCSEL, Sumitomo Electric / Kyoto University)

Components 1, metric rows 10.

- `cmp_lit_itoh2020_pcsel_d150` (`laser.pcsel`, `inp`): threshold 120 mA CW 15 C (`measured`); threshold current
  density 680 A/cm2 (`derived` from the printed 0.68 kA/cm2; Sec. 3 prints "<= 0.68", abstract "="; consistent with
  the 150 um p-electrode area); differential resistance 0.44 ohm at 300 mA as `series_resistance_ohm` (method in
  condition); peak wavelength 1320.8 nm; far-field divergence 1.0 deg horizontal / 0.8 deg vertical (pulsed, RT,
  angle convention not stated); kappa1D 560 and kappa2D 214 cm-1 (`author_estimate`: "calculated", inputs not stated;
  the merged itoh2024 rows are `derived` because that paper names the measured band structure as input); lattice
  constant 404 nm and current injection diameter 150 um (`design_target`).

Values not entered and why:
- Air-hole diameter / depth before and after regrowth (181 / 650 nm, 190 / 505 nm, Fig. 2) and 0.22 nm rms AFM
  roughness (Fig. 3): regrowth test samples made "prior to the device fabrication" (the PL test used 1.5 um MQWs);
  same treatment as the merged itoh2024 test sample. In notes.
- Output power and slope efficiency: L-I in arbitrary units only (Fig. 4).
- Band-structure device (300 um electrode / 400 um PC, Fig. 5(a)): no numeric result.
- PC area diameter 200 um, spacer ~100 nm, hole depth ~500 nm: no matching parameter for a PCSEL (in core_material).

Missing orgs: none. Fab empty: "we have developed", authors at Sumitomo Electric Industries and Kyoto University, the
fabricating org not named. Funding (SIP, CREST) is not a facility.

## Registry gaps

- `breathing_frequency_mhz` (laser / comb): oscillation frequency of a breather soliton. bao2016: > 350 MHz (p.3),
  370 MHz (Fig. S1 label, p.7). Proposed definition: "fundamental frequency of the periodic power oscillation of a
  breather soliton state (RF tone), pump power and detuning in condition". Single paper; low priority.
- `surface_roughness_rms_nm` is not allowed for `laser` (itoh2020 0.22 nm, but that value is on a test sample and
  would not be entered anyway; no proposal).
