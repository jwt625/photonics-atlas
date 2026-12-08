# lit_504 batch report

Date: 2026-12-07. Papers: lit:mia2020, lit:ma2016a, lit:you2008. Output: `components.csv` (14 rows),
`component_metrics.csv` (93 rows), `component_attributes.csv` (11 rows, the two modulator rows; categorical modulator
facts live there under the modulator rules, as in earlier lit batches with modulators). Dry run
`merge_component_staging.py data/_staging/components/lit_504 --dry-run`: +14 components, +93 metrics, +11 attributes,
0 errors. Privacy / internal-id grep of the three CSVs: clean.

## Source checks (page-1 title vs source row)

| paper | page-1 title | registry title | result |
|---|---|---|---|
| mia2020 | "Exceptional coupling in extreme skin-depth waveguides for extremely low waveguide crosstalk" (arXiv 2002.10579 v1, 2020-02-24) | "Exceptional coupling in photonic anisotropic metamaterials for extremely low waveguide crosstalk" (Optica 2020) | preprint of the listed journal paper (same authors, same experiment); kept with a note on every row, as briefed |
| ma2016a | "Silicon photonic transmitter for polarization-encoded quantum key distribution" (Optica 3, 1274) | same | ok |
| you2008 | "12.5 Gbps optical modulation of silicon racetrack resonator based on carrier-depletion in asymmetric p-n diode" (OE 16, 18340) | "125 Gbps optical ..." | same paper; registry title has lost the decimal point (registry gap 1) |

No file is a correction / erratum or another paper. No garbled-text flag; two-column texts were read against the page
renders where fragmented (ma2016a p.2-3, you2008 p.2-4, mia2020 p.4 Fig. 3).

## mia2020 (10 components / 56 metrics)

Components: `eskid_pair_w420 / w430 / w440 / w450` (waveguide_platform.other, soi), `strip_pair_w420 / w430 / w440 /
w450` (waveguide_platform.other, soi_strip), `adiabatic_transition`, `direct_transition` (mode_converter.converter, soi).
- Crosstalk values come from Fig. 3(d). The plot is vector data in the PDF: the traces were read from the path
  coordinates (axes calibrated on the tick labels and the -60 dB / -10 dB red guide lines, which land at -59.8 / -10.0
  dB). Eskid traces are noisy near the floor, so the dip is the +/-1 nm average (raw single samples noted).
  Eskid dip / 1550 nm: w420 58 dB at 1514 nm / 40 dB; w430 56 at 1530 / 43; w440 57 at 1538 / 51; w450 54 at 1551 /
  53 (all `approx`, `extracted_from_figure`). Strip at 1550 nm: 6 / 8 / 10 / 11 dB; over 1500-1580 nm 4-10 / 5-12 /
  8-14 / 9-15 dB (`range`).
- Geometry per pair (all `design_target`, Fig. 3 caption / Methods): width w, 220 nm Si, 2 um SiO2 below, L = 100 um,
  multilayer period 100 nm (eskid only).
- Transitions (Supp. Sec. II, Fig. S2): simulated (3D FDTD) coupled-port leakage Ic/Iin read off Fig. S2(c) for
  w = 420-450 nm: adiabatic 45-47 dB (caption prints "close to 1e-5", 50 dB), direct 41-45 dB (text "border-line of
  1e-4"); through-port I0/Iin about 99.6 % / 99.2 % (Fig. S2(d)). Wavelength not printed for FDTD: 1550 nm inferred.
- Fab `org_texas_tech_university`: author contributions say one author fabricated all reported devices (p.6); that
  author is at the Texas Tech Department of Physics and Astronomy (affiliation 2). Purdue authors only supplied
  initial device sets (note). Facility `org_center_for_integrated_nanotechnologies` ("performed, in part, at", p.6).
  No process_name (EBL / HSQ / RIE described in notes).

Not entered:
- Set-level text values (p.5): "down to about -60 dB", "about 50 dB lower than strip", peak Lc/lambda "of the order of
  1e5", "about 500 times longer": no single design named (the per-width figure reads carry the data); coupling length
  has no parameter (registry gap 2).
- Fig. 3(e) Lc/lambda traces, Fig. 3(h-k) and Fig. S4(a-d) crosstalk maps (other N / Lambda / fill designs, no printed
  values), all simulated coupling-length / kappa curves (Figs. 1-2, S1, S3: theory, no device values).
- Gap g of the fabricated pairs: not printed (Fig. S1 / S3 use g = 550 nm in EMT simulations only); fill fraction 0.5
  and N = 5 in notes / conditions (no waveguide_platform parameter; registry gap 6).
- Top cladding not stated (simulations use air): `cladding` empty.

## ma2016a (3 components / 15 metrics, 5 attributes)

- `ring_mod` (modulator.ring, soi): static ER 25.6 dB at 1549.9 nm for a 50 mV change (Fig. 2(c)); resonance-dip depth
  about 27 dB (Fig. 2(b)); FSR 0.65 nm; intrinsic Q about 1.9e6 (`author_estimate`, method not stated); dynamic ER
  20 dB (1-ns pulse carving at 10 MHz); 400 um PIN length. Attributes: silicon_plasma_dispersion, plasma_dispersion,
  foundry_native, modulation_format, driver.
- `voa_mzi` (phase_shifter.thermo_optic, as chung2017 / abediasl2015 VOA cells): maximum attenuation per cell M1-M4
  40.3 / 44.0 / 53.3 / 46.4 dB at 1550 nm (Fig. 3 caption), 300 um phase shifter, 250 um heater.
- `pol_modulator` (polarization.compensator, as the lin2022 SOP generator / an2019 PIN polarization controller): PER
  > 30 dB and 0.9 dB power variation across the prepared states (entered as `pdl_db`, judgment call 2) at 1550 nm,
  1.2 V bias; 1000 um PIN per arm.
- Fab `org_astar_ime;org_cmc_microsystems`, process_name "A*STAR IME Baseline Si Photonics process" (p.2: "fabricated
  in the A*STAR IME Baseline Si Photonics process"; p.4: "The fabrication was supported by CMC Microsystems", MPW
  access provider as fab next to the foundry). No facility.

Not entered: pulse FWHM 2.4 ns and jitter 1.2 ns (registry gap 3); mean photon numbers 0.14 +/- 0.0036 / 0.01 +/-
0.0009 and 0.094 / 0.029 (transmitter-level); 27 dB VOA setting in the QKD run (operating point); QKD QBER 5.4 %,
key rates, link loss 6.1 dB, 5 dB WDM + BPF loss, external LiNbO3 modulator 30 dB ER (system / external parts);
edge coupler (200 nm x 220 nm tip, 2.5 um lensed fibers): geometry only, no loss printed, so no row; intracavity and
MZI-coupler heaters 100 um and PRC-input heaters 250 um (no heater_length for modulator / polarization; registry gap
5); Supplement 1 (PDL model, electroluminescence) not in the cached file.

## you2008 (1 component / 22 metrics, 6 attributes)

- `racetrack_mod` (modulator.ring, soi_rib): Q 9482 (`q_loaded`, unqualified), DC on/off 8 dB at -12 V, about 3 dB at
  -4 V and about 6 dB at -8 V (measured, p.4), 0 V dip about 19 dB (Fig. 2 read), 2.3 pm/V (magnitude as printed; the
  figure shows a red shift under reverse bias), < 700 fF (`derived` from "< 0.7 pF"), 3-dB bandwidth about 8 GHz at
  -2 V (`eo_s21`, signal generator + RF spectrum analyzer, as hsu2024), 5 and 12.5 Gb/s NRZ eyes with ER 1.45 / 1.16 dB,
  4 Vpp, fiber-to-fiber loss > 26 dB (`author_estimate`, "estimated"), geometry (600 nm rib width and Si, 200 / 300 nm
  slabs, 1 um BOX, R 30 um, 500 nm gap, 260 um circumference). Attributes: silicon_plasma_dispersion, plasma_dispersion,
  monolithic, lumped (`derived`, not named in the paper), modulation_format, driver.
- Fab empty: "The device was fabricated with a standard CMOS-compatible process" (p.2), passive, no org; all authors at
  ETRI (not enough on its own). process_name empty (generic wording).

Not entered: fitted kappa 0.519 and alpha 0.883 (Yariv notation; registry gap 4); index change 5.41e-6 /V (notes);
predicted 14 GHz electrical bandwidth (calculated limit, notes); calculated on/off 2.04 dB / 6 dB (simulation, notes);
35 um directional-coupler length (coupling_length_um not allowed for modulator; registry gap 5); target doping
2e18 / 3e17 cm-3 (core_material); two-step-etch simulation gains "~3 times" coupling and "~5 times" shorter coupler
(simulated comparison, no parameter); "fastest p-n resonator modulator" claim (comparison with others).

## Judgment calls

1. mia2020 one row per core width (rule 9 sibling designs) instead of one series row; the printed "about -60 dB" set
   statement stays in notes (no single design named; the per-width reads reach 54-58 dB averaged, 60-63 dB single
   samples, plus one isolated 70 dB spike on the w430 trace near 1529 nm). The two transitions are fabricated rows with simulated values only (direct transition: the text implies
   measured devices). Eskid platform `soi`, strip `soi_strip` (jahani2018 precedent).
2. ma2016a 0.9 dB "power variation across the polarization states" as `pdl_db` of the polarization modulator: the paper
   ties it to PDL (absorption in the PIN diodes, PRC and edge-coupler errors). If the auditor prefers, move to notes.
3. ma2016a polarization modulator classed `polarization.compensator` (EO / PIN SOP generators precedent), not
   `modulator.other`; no Vpi or speed is reported for it.
4. ma2016a ring Q / FSR / dip wavelength: `wavelength_inferred` 1548-1551 nm from the Fig. 2(b) span; dynamic ER band
   c_band inferred.
5. ma2016a CMC Microsystems as fab (MPW access provider "supported the fabrication"); one ring row for the two
   identical rings.
6. you2008 static rows at 1543.1 nm inferred (resonance near 1543.09 nm, printed with the RF / eye tests); tuning
   efficiency unsigned (text prints no sign).
7. `component_attributes.csv` written although the brief names only the two metric tables: the modulator rules put
   categorical modulator facts there, and lit batches with modulators (lit_420-lit_454) did the same.

## Missing orgs

None. All needed ids exist: `org_texas_tech_university`, `org_center_for_integrated_nanotechnologies`,
`org_astar_ime`, `org_cmc_microsystems`.

## Registry gaps

1. Source metadata: lit:you2008 title "125 Gbps optical modulation ..." should read "12.5 Gbps optical modulation ..."
   (page 1, p.1; abstract and conclusion say 12.5 Gbit/s). lit:mia2020: cached file is arXiv v1 with the preprint title
   (above); the row title is the journal title.
2. Coupling (power-transfer) length as a performance value: mia2020 peak Lc/lambda of the order of 1e5 (about 155 mm
   at 1550 nm), about 500 times the strip pairs (p.5, Fig. 3(e)). Proposed `coupling_length_lc_mm` (mm, performance,
   classes waveguide_platform / splitter): "power-transfer length Lc of two coupled waveguides, measured from the
   crosstalk (I2/I1 = tan^2(pi L / 2 Lc)) or simulated; normalization (Lc / lambda) and wavelength in condition".
3. Optical pulse width and timing jitter of a pulse-carving modulator: ma2016a 2.4 ns FWHM, 1.2 ns jitter (p.2,
   Fig. 2(d)). Proposed `pulse_width_ns` (modulator) and allowing `timing_jitter_ps` for modulator.
4. Ring coupling / round-trip fit parameters of a ring modulator: you2008 field coupling kappa 0.519 and round-trip
   amplitude factor alpha 0.883 (p.3, Yariv notation). Proposed: allow `power_coupling_pct` and `roundtrip_loss_db` for
   modulator (both would be `derived`: 0.519^2 = 26.9 %, -20 log10(0.883) = 1.08 dB), or a field-factor parameter.
5. Geometry allowances: `coupling_length_um` for modulator (you2008 35 um coupler, p.2); `heater_length_um` for
   modulator (ma2016a 100 um intracavity heater, 100 um MZI-coupler heaters, p.2 Fig. 2(a)) and for polarization
   (ma2016a 250 um heaters, p.3 Fig. 4(a)).
6. `fill_factor` and `n_periods` for waveguide_platform (metamaterial-clad waveguides): mia2020 Si fill fraction 0.5,
   N = 5 layers (p.4 Fig. 3 caption), now in conditions only.
