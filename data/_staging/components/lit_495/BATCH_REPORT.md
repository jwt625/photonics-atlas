# lit_495 batch report

Distilled 2026-12-07. Papers: lit:tanzilli2011, lit:mathlouthi2008, lit:piels2014, lit:bulgan2008.
Totals: 18 components, 82 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (3 warnings, all
on rows of other batches already merged).

Page-1 title check: all four cached texts are the listed papers (tanzilli2011 arXiv 1108.3162 = LPR review; piels2014
JLT 32(20) 3502; mathlouthi2008 OE 16(21) 16735; bulgan2008 APL 92 101110). piels2014 IEEE stamp lines and bulgan2008
"Downloaded ... AIP" footer lines ignored. bulgan2008 text layer drops the +/- and x glyphs ("152 dB" = 15 +/- 2 dB,
"54020 nm" = 540 +/- 20 nm, "4060 m2" = 40 x 60 um2): values read from the page renders (p.1, p.3).

## lit:tanzilli2011 (review, 28 pages): 4 components / 5 metrics

- Everything in Sec. I-VI is cited (figures "extracted from Ref. N", values with reference numbers) or reprinted from
  the authors' own earlier work: not entered (rule 3, D259 / D408). Examples skipped: HSPS P1 37 %, guide-fiber
  coupling 58 %, P2 5e-3 (p.6, Fig. 5 extracted from Ref. [79], authors' earlier HSPS); 2010 Paderborn source 0.5 nm /
  1.1e-9 (p.8, Refs. [112, 113]); quantum relay HOM 99 % / 93 % (p.11-12, Ref. [38]); up-conversion ~5 % and > 99 %
  fidelity (p.15, Ref. [101]); all other groups' visibilities, efficiencies, losses (Sec. IV-VI).
- Entered: the quantum relay chip of Sec. VII (p.23, Fig. 24), "designed and fabricated in our group", with a
  classical / single-photon characterization reported without any reference (same treatment as the alibart2016
  review precedent: an own value with no citation is entered).
  - `relay_chip_ppln_spdc` (frequency_converter.other): pair wavelength about 1535 nm (measured, approx), poling period
    about 16 um (design).
  - `relay_chip_eo_coupler` (splitter.directional_coupler, EO-tunable): split ratio 50 % (approx, both couplers).
  - `relay_chip_segmented_taper` (fiber_chip_coupler.edge): chip input / output insertion loss about 7 dB,
    scope fiber_to_fiber (includes coupling plus straight and bend propagation; D83a: totals keep fiber_to_fiber in any
    class).
  - `relay_chip_spe_waveguide` (waveguide_platform.straight): about 0.3 dB/cm, author_estimate (no measurement
    described; origin not stated).
- Not entered: "switching from 0 to 100 % coupling ratios" (design capability statement); index step 2.2e-2 (no
  parameter; kept in core_material); "very high conversion efficiency" (no number).
- Judgment calls: (1) entering the Sec. VII chip at all (0 rows would also be defensible if the coordinator treats
  the chip as the subject of a forthcoming paper; the review itself assigns it to none, so D408 does not apply on the
  text). (2) EO-tunable coupler as splitter.directional_coupler (subtype covers "tunable"), not modulator.other: the
  only value is a set split ratio, which the modulator parameters do not carry. (3) Platform `other` for soft proton
  exchange on PPLN (31 merged proton-exchange / Ti-diffused LN rows use `other`). (4) Wavelength 1535 nm / C band
  inferred on the coupler, taper and waveguide rows (chip design wavelength).
- Missing org (fab): "Laboratoire de Physique de la Matiere Condensee, UMR 6622 du CNRS et de l'Universite de Nice -
  Sophia Antipolis" (p.1 affiliation; fabrication statement p.23 "designed and fabricated in our group"). The 2011
  Universite de Nice - Sophia Antipolis is not in the registry (successor org_universite_cote_dazur exists, founded
  2019; time-correct org needed, D80d). LPMC is a joint CNRS / university unit, so even with the university registered
  the coordinator must choose (D154 analogue): fab left empty on all 4 rows.

## lit:mathlouthi2008: 10 components / 43 metrics

- 4 waveguide_platform.straight rows (rib W 0.3 / 0.6 / 0.8 / 1.0 um, H 340 nm, h 130 nm, 2.5 cm): propagation loss
  0.8 / 0.6 / 0.4 / 0.2 dB/cm (measured, cutback + Fabry-Perot; C band inferred), simulated Aeff read off Fig. 1
  (right), geometry; W 1.0 um also simulated beta2 minimum 0.7 ps2/m -> 700 ps2/km (Fig. 10).
- 4 frequency_converter.other rows (FWM converters, same physical waveguides, cross-noted): W 0.6 um -5.5 dB ->
  28.18 % derived (p.4, Fig. 3(a), 25 dBm coupled pump); W 0.3 / 0.8 / 1.0 um highest measured points of Fig. 6(b)
  (about -10.0 / -6.6 / -7.2 dB -> 10.0 / 21.88 / 19.05 %, extracted_from_figure, +/- 0.2 dB). The W 0.6 um Fig. 6(b)
  top point (about -6.0 dB) was not added (text value covers this device).
- 1 fiber_chip_coupler.edge row (5 um wide, 500 um long horizontal rib taper): 7 dB lensed-fiber coupling loss, scope
  unspecified (the text does not say per facet or both facets), geometry.
- 1 frequency_converter.other row for the commercial MQW InGaAsP SOA benchmark (purchased device under test, vendor not
  named, platform empty): peak efficiency about -10 dB -> 10 % derived (its own definition: converted output over
  original input signal).
- Not entered: OSNR "about 20 dB higher" for Si than SOA (relative), BER power penalties (2 dB SOA, none Si; link-level),
  Fig. 7 simulated optimum width 0.51 um and Fig. 8 simulated efficiency vs carrier lifetime (design studies, no
  device), n2 = 4e-14 cm2/W (material fit using cited TPA / FCA coefficients; no parameter).
- Registry gaps (values skipped):
  - frequency-converter conversion bandwidth: Si W 0.6 um 3-dB conversion bandwidth 20 nm vs SOA 1.6 nm (p.4, Fig. 4);
    first-null bandwidth 15 nm (W 0.3 um) to 22 nm (W 1 um) (p.9, Fig. 9(b)). Proposed `conversion_bw_3db_nm`
    (full 3-dB width of the efficiency vs signal wavelength, or detuning half-width as printed, definition in
    condition). Known gap, also reported by earlier FWM batches.
  - free-carrier lifetime: tau = 3, 2.25, 2.5, 3.3 ns for W 0.3 / 0.6 / 0.8 / 1.0 um (p.6, Fig. 6(a); fit parameter of
    the TPA transmission model using cited beta_TPA and sigma_FCA, so author_estimate). Proposed
    `carrier_lifetime_ns` (waveguide_platform, frequency_converter; method in condition). Known gap.
- Judgment calls: (1) SOA benchmark entered as a device under test (scope D411: chip-scale active part); drop if the
  coordinator treats it as setup equipment. (2) Fig. 6(b) efficiency rows carry wavelength_nm 1552.2 inferred from the
  section's stated pump wavelength. (3) Fab empty: passive "are fabricated", acknowledgment thanks named people for
  "assistance in device fabrication" without naming their org (D84b needs the org); all authors print Intel
  Corporation (org_intel exists). Coordinator may rule D84b applies (fab org_intel, borderline).
- Missing orgs: none.

## lit:piels2014 (IEEE copy): 3 components / 22 metrics

- 2 photodetector.ge_waveguide rows (Si/Ge UTC): 4 x 13 um (40 GHz at -5 V; 0.5 A/W bias not printed; dark current
  24 nA at -1 V, 20 uA at -5 V; -1 dB compression current 1.5 mA at 40 GHz; max RF output -21.4 dBm at 30 GHz) and
  3 x 90 um (33 GHz at -5 V; 0.55 / 0.7 A/W at -1 / -5 V; PDL 1 dB; dark current 36 / 700 nA; 2.1 mA at 30 GHz;
  -11.7 dBm; series resistance 27 ohm); geometry (175 nm Ge absorber, mesa width / length).
- 1 fiber_chip_coupler.edge row: lensed fiber to Si rib facet 11 dB per facet (measured; "measured facet coupling
  loss", p.4).
- Not entered: optical bandwidths 54 / 56 GHz (10log10 S21 definition; in notes only, bw3db_ghz holds the electrical
  3-dB width); "around 2 mA" / "around -20 dBm" compression statements for both devices (bias and curve not tied,
  p.6); Fig. 8 responsivity vs length (other devices, not identified); capacitance slope 231 aF/um2 (measured) vs 259
  aF/um2 (model), pad capacitance 16 fF, p-contact resistance 1e-5 ohm cm2, n-well sheet resistance 1.2 kohm/sq,
  compression-current slope 0.4 mA/V vs simulated 4 mA/V (no parameters); simulated QE, transit time and bandwidth
  contours (Fig. 2-4, design studies for a 20 um / 4 x 30 um design).
- Registry gap: capacitance per junction area (231 aF/um2, p.5 Sec. V, Fig. 9; linear fit over all devices).
  Proposed `capacitance_density_af_per_um2` (photodetector, modulator). Low priority.
- Judgment calls: (1) responsivity basis measured with ref_plane on_chip (facet loss subtracted as printed, 1 mm input
  waveguide loss assumed negligible, noted); an auditor might prefer derived. (2) 0.5 A/W for the 4 x 13 um device has
  no bias; Fig. 8 at -1 V reads lower near 13 um, noted, not resolved. (3) 1.5 / 2.1 mA abstract values entered without
  bias (Fig. 14 points do not pin 2.1 mA to one bias). (4) Platform soi from Fig. 1(c) / Fig. 5 (buried oxide drawn);
  the facet row soi_rib ("silicon rib waveguide", p.2). (5) Lawrence Semiconductor Research Laboratories did the
  epitaxial growth: treated as a growth / film supplier (note, not fab).
- Facility: "Fabrication made use of the UCSB nanofab" (p.6) -> org_ucsb_nanofabrication_facility (castro2025 rows use
  the same id). Registry: alias "UCSB nanofab" not present in org_aliases.csv (proposed printed_variant).
- Missing org (supplier, note only): "Lawrence Semiconductor Research Laboratories" (p.6 Acknowledgment), epitaxial
  growth.

## lit:bulgan2008: 1 component / 12 metrics

- switch_fabric.mems (single 1x1 contact switch, by the hu2025a / papon2019 single-element MEMS precedent): extinction
  15 dB (printed 15 +/- 2 dB, measured), about 21.6 dB (author_estimate from fixed-gap structures), about 21 dB
  (simulated, 400 nm displacement design); on-state transmittance 27.4 % -> 5.62 dB (derived, scope unspecified:
  normalization of the scattered-light readout not stated); simulated 4.6 % beam-section loss -> 0.20 dB; mechanical
  resonance 109 kHz (measured); geometry (500 x 260 nm wire, 2 um BOX, 12.79 um movable waveguide, 700 nm initial gap,
  about 40 x 60 um2).
- Not entered: 52.3 % per contact pair (square root of the same measurement, in notes), displacement 540 +/- 20 nm and
  65 V (conditions), spring constant 0.79 N/m, 45 degree tip angle, 110.9 nm penetration depth, 1.6 um minimum
  input-output spacing (design / no parameters), cited values in the introduction (refs. 2, 3, 10-12).
- Registry gap: simulated back-reflection 1.2 % at full closure (p.2) -> back_reflection_db (19.2 dB derived) is not
  allowed for switch_fabric. Proposed: widen back_reflection_db to switch_fabric.
- Fab empty: "fabricated on a SOI wafer" (passive, no org); all authors Tohoku University (org_tohoku_university),
  not entered (D80b). No facility acknowledged. Missing orgs: none.

## Stops

None. No cached file was another paper or an erratum.
