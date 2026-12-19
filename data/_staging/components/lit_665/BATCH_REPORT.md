# lit_665 batch report

Papers: lit:kippenberg2007, lit:grassani2015, lit:luo2011. verified_on 2026-12-19. Page-1 titles match the source
rows for all three. No modulator rows, so no component_attributes.csv. Dry run:
`merge_component_staging.py data/_staging/components/lit_665 --dry-run` -> +7 components, +37 metrics, 0 errors
(the 5 duplicate-value warnings belong to rows already merged from other batches).

| paper | components | metric rows |
|---|---|---|
| luo2011 | 3 | 21 |
| grassani2015 | 2 | 13 |
| kippenberg2007 | 2 | 3 |
| total | 7 | 37 |

## luo2011 (High quality factor etchless silicon photonic ring resonators, Opt. Express 2011)

Components:
- `cmp_lit_luo2011_etchless_ring_r50` resonator.ring, platform soi (etchless selective-oxidation waveguide; same
  platform choice as the merged cardenas2009 etchless rows). 14 metrics: Q_loaded ~280,000 and linewidth 5.5 pm at
  1531.416 nm (measured, Lorentz fit); Q_int 510,000 and ring loss 0.8 dB/cm (author_estimate); FSR 3.25 nm (measured);
  extinction 21.5 dB (derived, -10 log10 of the printed T0 = 0.007); total chip IL 2.5 dB device_total (measured);
  simulated n_eff 1.6 at 1550 nm; geometry radius 50 um, width / bus width 800 nm, Si height 60 nm, gap 930 nm, BOX 3 um.
- `cmp_lit_luo2011_etchless_inverse_nanotaper` fiber_chip_coupler.edge, soi. 6 metrics: 1.5 dB / 71 % per coupler
  (author_estimate), simulated n_eff 1.453, lensed-fiber MFD 2.5 um (specification), tip 220 nm, length 100 um.
- `cmp_lit_luo2011_untapered_800nm_facet` fiber_chip_coupler.edge, soi. 1 metric: > 10 dB per facet without the
  nanotaper (measured, p.4).

Fab org_cornell_university ("we design and fabricate", p.2; "We designed and fabricated", p.6; all authors Cornell);
facilities org_cornell_nanoscale_facility ("performed in part at", p.6) and org_cornell_center_for_materials_research
("use of the facilities", p.6). No missing orgs.

Judgment calls:
- Q_int 510,000 `author_estimate` (D403): Eq. (1) is the under-coupled branch; the paper states the ring is "slightly
  under-coupled" without showing how the regime was determined (no gap / power sweep). The over-coupled branch would
  give about 6.1e5. The 0.8 dB/cm ring loss follows from Q_int, so it is `author_estimate` too.
- Edge-coupler 1.5 dB `author_estimate`: p.5 says "We estimate"; the separation from the 2.5 dB total is not stated
  ("origin not stated"). The p.3 wording "approximately 1.5 dB per facet" conflicts with a 2.5 dB total that includes
  two facets and 1 cm of waveguide; the p.5 sentence ties 1.5 dB to the input lensed fiber only (output collected by a
  lens). Entered once, scope per_coupler, conflict in notes.
- Total chip IL 2.5 dB put on the ring row (the paper calls it the device's total chip insertion loss), wavelength span
  1520-1570 nm inferred from the Fig. 4(a) axis.
- Bus width 800 nm entered from the single design width for "the etchless silicon waveguides" of the coupling region
  (Fig. 2(b)-(c) show equal bus and ring); could be dropped if an auditor reads it as ring-only.
- Gap 930 nm `design_target` (mask value; the Fig. 2(d) SEM label is not stated as a measurement).

Not entered: simulated mode sizes (waveguide 1 x 0.52 um, nanotaper 5 x 2 um; definition not stated, no parameter);
lensed-fiber effective index 1.468; upper cladding thickness as a number (300 nm HTO + 1.8 um PECVD over a remaining
thermal oxide of unstated thickness; kept as text in `cladding`); values of refs. [8]-[21] in the introduction
(0.1 dB/cm rib, 400,000 Q, 1.8 dB/cm; rule 3).

## grassani2015 (Micrometer-scale integrated silicon source of time-energy entangled photons, Optica 2015)

Components:
- `cmp_lit_grassani2015_ring_r10um` resonator.ring, soi_strip. 9 metrics: Q ~15,000 average (q_loaded, mean,
  measured), FSR ~9 nm (measured), extinction 13.0-15.2 dB (derived from "minimum transmission about 3%-5%"),
  radius 10 um, width / bus width 500 nm, core 220 nm, gap 150 nm, device area ~300 um2 (Table 2).
- `cmp_lit_grassani2015_ssc_polymer` fiber_chip_coupler.edge, platform polymer (layer at the facet, azzini2012
  precedent for the same chip design). 4 metrics: 7 dB sample total (device_total, measured), 3.5 dB loopback_half
  (derived; the paper says "we assume" from sample symmetry, quoted in notes), tip 20 nm, length 300 um.

Fab and facility empty: only "etched on a silicon-on-insulator wafer" (passive, no org); authors at Pavia, Glasgow,
Strathclyde and Toronto; the acknowledgment thanks "the technical staff of the James Watt Nanofabrication Centre" with
no purpose stated (staff thanks; sinclair2020 precedent). The org exists as org_james_watt_nanofabrication_centre if the
coordinator rules otherwise. No missing orgs.

Judgment calls:
- Platform soi_strip: caption "silicon nanowire waveguide", deep-etched gap (p.2 Fig. 1); the text also says "silicon
  ridge waveguides" (p.2). azzini2012 (same groups, same design family) is soi_strip.
- 3.5 dB as `derived` loopback_half (halving, as the skill lists) rather than `author_estimate`, with the "we assume"
  wording in notes; azzini2012 precedent.
- Polarization left empty on all rows (not stated in the main text; the supplement is not in the cache).
- Q and extinction carry the plotted Fig. 1(b) span 1525-1575 nm as an inferred wavelength range.

Not entered (registry gaps, no parameter): photon-pair metrics (internal generation rate > 1e7 Hz; Table 1 pair rates
0.4-27 MHz, SNR 22.9-131.6, raw visibility 83.8-94.8 %, corrected visibility 88.2-99.8 %, Bell-violation margins
3.6-11.2 sigma; spectral brightness ~6e7 /nm/mW2/s; p.5-6); signal / idler bandwidth ~13 GHz and coherence time
~10 ps (photon properties from the mode linewidth, p.4, p.6; not a printed resonance linewidth); dispersion-limited
pair bandwidth ~80 nm (p.2). Setup values (31 / 34 dB detection-path losses, interferometer visibility 0.95,
Delta T 0.67 ns) are not component data. Table 2 rows of other works (refs. [11], [15], [16], [34]) are rule 3.

## kippenberg2007 (Cavity Opto-Mechanics, Opt. Express 2007; 34-page review)

Components (only uncited figure data):
- `cmp_lit_kippenberg2007_toroid_fig4_40p6mhz` resonator.disk, platform empty. 1 metric: mechanical eigenfrequency
  40.6 MHz (Fig. 4 caption and p.11 text, measured).
- `cmp_lit_kippenberg2007_toroid_fig9_probe_imaging` resonator.disk, platform empty. 2 metrics: 6.6 MHz fundamental
  and 15 MHz second mechanical mode (Fig. 9 panel labels, p.19, measured).

Fab and facility empty (no fabrication statement; Caltech Lee Center, DARPA, Max Planck group and NIM are funding).

Judgment calls (coordinator may prefer 0 rows, as for other reviews):
- Figs. 4 and 9 are the only experimental data the review does not credit to a cited paper: their captions and the
  introducing sentences ("Figure 4 presents such lineshape data taken using a microtoroid resonator", p.11; "Figure 9
  provides images taken of both a fundamental and first-excited mode in a microtoroid", p.19) carry no reference. The
  review does say it covers "both old and new experimental results" (p.6, citing [22]-[24]), so these may be
  reprints of the authors' earlier work that the review does not mark; the rows are thin (no dimensions, no optical
  Q). If the D408 progress-review refinement is read to cover them, delete both components.
- Platform left empty (D422): the material is not restated for these devices; the review's other toroid experiments
  are silica on silicon (p.24 "silica membrane", p.29 "silica microcavity").
- Fig. 4 and Fig. 9 are separate rows: the paper does not say they are the same toroid.

Not entered, credited to cited work (rule 3 / D259): Fig. 5, 7, 17, 18 and Sec. 5.2 values (57.8 MHz RBM, Q_m 2890,
optical linewidth 50 MHz / Q 4.4e6, m_eff 1.5e-11 kg, T_eff 11 K at 2 mW, Kerr-to-radiation-pressure ratio 260,
thermal poles 1.6 / 119 kHz, 113 MHz linewidth; ref. [28]); Fig. 13 threshold 20 uW (ref. [23]); Fig. 14 Q_m 5000 to
< 50, 6 MHz flexural mode and Fig. 15 4.4 / 49 MHz modes, m_eff 3.3e-8 / 5e-11 kg, Q_m 3500 / 2800 (ref. [22]); Fig. 16
oscillator linewidths (ref. [67]); mechanical Q > 50,000 (ref. [61]); displacement sensitivity ~5e-18 m/sqrt(Hz)
(experiments of ref. [28]). Not entered as estimates / theory: shot-noise sensitivity 5e-19 m/sqrt(Hz) for typical
numbers (F 40,000, eta 0.5, 1 uW, 1064 nm; Eq. 21); threshold "a few micro-Watts" from typical parameters; 60 um
sphere RBM ~55 MHz (general statement). Fig. 11 calibrated displacement spectrum (calibration credited to ref. [47]):
mode frequencies are not printed, no figure reading entered.

## Registry gaps

- Photon-pair source metrics (grassani2015 p.5 Table 1: pair rate R 0.4-27 MHz at 0.25-2.0 mW coupled pump, SNR /
  coincidence-to-accidental ratio, two-photon visibility; p.5 spectral brightness ~6e7 /nm/mW2/s). Proposed:
  `pair_rate_mhz` (internal or detected, pump power in condition), `car` (coincidence-to-accidental ratio as printed),
  `spectral_brightness_per_nm_mw2_s`. Already on the deferred photon-pair list (D250).
- Mode size of a waveguide / taper as printed width x height without a 1/e^2 definition (luo2011 p.4: 1 x 0.52 um,
  5 x 2 um). Proposed: `mode_size_um` with axis in condition; low priority.
