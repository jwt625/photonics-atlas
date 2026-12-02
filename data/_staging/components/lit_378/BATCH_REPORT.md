# lit_378 batch report

Distilled 2026-12-02. Papers: kippenberg2018, guo2013, mercer1991, franken2021, liao2007. Page-1 titles of all five
cached texts match their source rows (franken2021 is the arXiv v2 of the Optics Letters paper). Dry run
`merge_component_staging.py data/_staging/components/lit_378 --dry-run`: +19 components, +78 metrics, 0 errors (the
two warnings are on merged rows of other papers).

| paper | components | metric rows |
|---|---|---|
| kippenberg2018 | 0 | 0 |
| guo2013 | 6 | 33 |
| mercer1991 | 2 | 10 |
| franken2021 | 7 | 31 |
| liao2007 | 4 | 4 |

## kippenberg2018 (Science review, dissipative Kerr solitons)

- 0 rows. Review (author contributions: "This Review was written by ..."): device values are from cited works (rule
  3, D259 / D408); Figs. 1-3 are "adapted from" refs. (9, 63), Fig. 2 is numerical simulation, Figs. 4-6 illustrate
  published devices and applications (partly with citations). The text describes no new measurement.

## guo2013 (InP 2-D beam-steering PIC, JSTQE invited)

Components: deep-ridge passive waveguide, SOA, current-injection phase shifter, OPA emitter (first PIC, external
SG-DBR input), OPA emitter of the second PIC with on-chip SG-DBR, on-chip SG-DBR laser.

- Journal extension of the authors' 2011 post-deadline paper [10]; the Sec. V on-chip-laser values cite nothing (the
  OFC 2013 paper [15] is cited only in Sec. II): all values kept (D408).
- Fab / facility empty: Sec. III is passive with no org or first-person statement (D80b); no acknowledgment section.
- Not entered: grating scattering loss "about 0.8 cm-1" (calculated; field vs power form not fixed, so not
  `emission_rate_db_per_cm`); bend loss "can add about 3 dB" (2 dB/mm over 1.5 mm, in notes); steering speeds 2e7 and
  1.2e7 deg/s (no parameter); +/-1st orders about 16 deg away (no parameter); 2.8 um gap in the emission array
  (gap_nm not allowed for free_space_emitter); "about 80 nm tuning ... TFOV about 11 deg" (projection); phase-shifter
  GHz bandwidth (expectation); off-chip SG-DBR wavelength switching (setup laser, rule 13).
- Geometry-only items not rows: monitor photodiodes (5 um x 200 um, -2 V), 1x2 / 1x3 / 2x1 / 2x2 MMIs.
- Judgment calls:
  1. `series_resistance_ohm` 5 ohm (typical) on the SOA row: the sentence covers "all the diodes on the PIC", the next
     sentences concern the SOA bias network. Alternative: note only (D159-like ambiguity).
  2. SOA 20 mW (13.0 dBm, ref_plane unspecified) and phase-shifter 1.5 dB additional loss at 2 pi entered `measured`
     as direct statements in the test-structure paragraph (D167 analogue); measurement not shown.
  3. Directionality 50 % `derived` from "powers radiated upward and downward are approximately equal" (Ge detector
     measurement plus theory); denominator not stated.
  4. Second PIC emitter as its own row (new layout, separate chip; rule 9).
  5. SG-DBR tuning span 25 nm read from the Fig. 22 supermode peaks (about 1533-1558 nm) next to the "close to 30 nm
     expected" `author_estimate`.
  6. Beam-steering temperatures 289.15 K (heat sink 16 C, Sec. IV-B) on the first-PIC measured rows; not stated for
     Sec. V, left empty there.

## mercer1991 (1/f noise in self-heterodyne linewidth, JLT method paper)

Components: two purchased laser diodes under test (Hitachi HL8314E, Spectra Diode SDL-5410-C), `laser.other`,
platform empty (structure, wavelength not stated; D422).

- HL8314E: the five Fig. 13 caption widths (Lorentzian 7.2, Voigt 12.1, 3-dB 10.2, 20-dB 8.0, Gaussian 7.6 MHz), all
  `derived` (MHz -> Hz, D256), delay 2.5 us (500 m fiber).
- SDL-5410-C: Fig. 14 ranges read off the plot (Lorentzian, Voigt, 3-dB, 20-dB, Gaussian), `extracted_from_figure`,
  1/P 0.011-0.052 1/mW.
- Not entered: Figs. 1-2, 4-12 (numerical results), the 0.5-7 MHz intercept range (calculation), 5 / 10 MHz minimum
  directly measurable linewidths (calculation, partly cited [7]).
- Judgment calls:
  1. Purchased discrete laser diodes kept as `laser.other` rows (device under test, rule 12; precedent liu2019c
     purchased DFB). Alternative: 0 rows if the coordinator treats a method paper's test lasers as out of scope.
  2. Fig. 13 values taken as individual-laser widths per the paper's convention (p.6 Sec. VII, p.8); the caption does
     not restate it.
  3. Gaussian widths entered although delay-dependent (delay in condition).

## franken2021 (visible hybrid AlGaInP / Si3N4 Vernier laser)

Components: hybrid laser, Si3N4 straight waveguide, two-ring Vernier filter (one row, boller2019 / fan2025a
precedent), output fiber taper (simulated), SOA-chip butt coupling (simulated), purchased AlGaInP SOA, Cr heater
phase shifter.

- Fab / facility empty: no fabrication statement (authors at University of Twente, LioniX International, University
  of Munster); acknowledgment thanks one person only.
- Not entered: Vernier FSR 9.90 +/- 0.05 nm (p.2): the sentence ends with a citation to the authors' ref. [9]
  (= merged lit:boller2019, which prints about 10 nm), so D259 / D408 caution; the laser's own mode-hop distance
  9.9 nm (p.4 Fig. 4(b)) is entered as `fsr_nm` on the laser row instead. Also not entered: 49 cm effective roundtrip
  length and ring length enhancement 18 / 14 cm (no parameter), SOA "up to 25 mW in Littrow configuration" (vendor
  value for another cavity), 1 km fiber 6 dB/km (setup).
- Judgment calls:
  1. Output power 4.8 mW and slope 0.11 W/A `derived`: fiber power corrected by the authors for the 50:50 coupler
     (D80a), slope also printed in mW/mA (D256).
  2. `osnr_db` 40 with qualifier gt (text "40 dB", figure "> 40 dB").
  3. `tuning_efficiency_pm_per_mw` about 25 pm/mW read from the Fig. 4(b) fitted lines (magnitude; wavelength
     decreases with heater power).
  4. `p_pi_mw` 200 halved from "approximately 400 mW" per 2 pi (derived); one heater design statement for all heaters.
  5. SOA values `specification` (part properties as stated, no datasheet cited); MFD 3.6 / 1.5 um `author_estimate`.
  6. Ring loss 0.13 dB/cm `measured` (fit of calculated responses to own transmission, D80a) at nominal 685 nm
     (inferred); power coupling 4.3 % from a separate identical directional coupler.

## liao2007 (40 Gbit/s Si travelling-wave pn-depletion MZI modulator, Electronics Letters)

- EO-atlas candidate: Intel Si MZI modulator, 1 mm pn-diode phase shifters, ~30 GHz 3-dB bandwidth (14 ohm
  termination, PCB and on-chip TiN), VpiL < 4 V cm, 40 Gbit/s eye with ER 1.1 dB (6 Vpp, 3 V dc), on-chip loss < 4 dB
  incl. 1.8 dB phase-shifter loss, rib 0.6 um wide / 0.5 um high / 0.22 um etch. Not in `../eo-modulator-atlas`
  `data/devices.csv` (checked). None of these entered here (rule 2).
- Entered (other components): 1x2 MMI 0.5 dB and passive waveguides 1 dB (loss-breakdown terms, `author_estimate`,
  scope unspecified; per-MMI vs both MMIs not stated; no waveguide length), untapered facet ~9 dB per facet to a
  lensed fiber (`measured`, D167), separately "designed and tested" tapers "should improve" to ~3 dB per facet
  (`author_estimate`).
- Wavelength: ~1550 nm is the CW laser of the high-speed tests (p.2); the loss statements carry no wavelength, so
  `wavelength_inferred` true (judgment call; D393 would make it stated if the coordinator ties them to that laser).
- Fab empty (all authors at Intel, no fabrication statement; D80b). Not entered: PCB trace RF loss 0.3 dB/cm at
  40 GHz (electrical), TiN resistor (electrical), simulated < 1 dB phase-shifter loss (EO).

## Missing org aliases (fab)

- "Spectra Diode" (product SDL-5410-C), mercer1991 p.7 Sec. VII: vendor of the purchased laser under test; registry
  has `org_sdl` ("SDL") without this alias. Fab left empty on `cmp_lit_mercer1991_sdl_5410c`.
- "Sacher" (product SAL-0690-25), franken2021 p.2 Sec. 2: vendor of the purchased SOA; registry has
  `org_sacher_lasertechnik` ("Sacher Lasertechnik") without a "Sacher" alias. Fab left empty on
  `cmp_lit_franken2021_algainp_soa`.
- "Hitachi" (HL8314E), mercer1991 p.7: mapped to `org_hitachi` (exact registry name).

## Registry gaps

- Drive current for a 2 pi (or pi) phase shift of a current-injection phase shifter: guo2013 "2 pi with a current
  injection less than 20 mA" (p.3 Sec. III). Proposed `i_2pi_ma` (mA, phase_shifter): injection current for a 2 pi
  phase change, qualifier for bounds.
- Beam-steering speed: guo2013 2e7 deg/s lateral, 1.2e7 deg/s longitudinal (p.9 Sec. IV-F). Proposed
  `steering_speed_deg_per_s` (free_space_emitter): angular change per unit time demonstrated, axis and switching
  rate in condition.
- Effective cavity length of an extended-cavity laser: franken2021 maximum effective roundtrip length 49 cm
  (calculated, p.3). Proposed `effective_cavity_length_cm` (laser), round trip vs one-way in condition.
