# lit_492 batch report

Distilled 2026-12-07. Papers: lit:lihachev2021, lit:fukui2020, lit:yu2023c. Validation:
`uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_492 --dry-run` ->
+24 components, +89 metrics, 0 errors (the 3 warnings printed concern merged rows of other papers).

| Paper | Components | Metric rows |
|---|---|---|
| lihachev2021 | 14 | 53 |
| fukui2020 | 0 | 0 |
| yu2023c | 10 | 36 |

## lihachev2021 (arXiv 2104.02990 v2, 26 pages incl. supplement)

Page-1 title matches the source row ("Ultralow-noise frequency-agile photonic integrated lasers"). Cached text is the
arXiv v2 preprint (2021-07-15 stamp) with the full supplement on pp.12-26.

**Main judgment call (coordinator decision needed): the journal version is already merged.** `lit:lihachev2022`
(Nature Communications 2022, "Low-noise frequency-agile photonic integrated lasers for coherent ranging", same
authors plus two) is the published version of this work and has 12 components / 39 metrics merged. The D607
precedent (lorenzen2025, the arXiv preprint of merged lorenzen2026) left the preprint with 0 rows because every
device and value was already in the journal rows. That condition does not hold here: the preprint prints different
numbers and carries a supplement the journal text in the repo lacks. Following the brief ("keep them"), I distilled
the preprint in full, as it prints it, with the same component split as the lihachev2022 rows (DFB, 4 rings,
3 SIL lasers + PZT SIL, 3 actuators) plus 2 rows the journal set does not have (DFB-to-Si3N4 butt coupler, soliton
comb configuration). Each component note says the journal version is a separate source. If the coordinator prefers
the D607 handling, `delete_components` on all 14 rows; the preprint-only facts could then go to lihachev2022 notes.

Preprint vs merged journal rows (for that decision; the journal values are not used in this batch):
- PZT tuning efficiency 260 MHz/V at 7 V amplitude + 7 V bias (p.7, Fig. 5(c)) vs 520 MHz/V at 3.5 V + 3.5 V in the
  journal rows; nonlinearity 0.95 % over 525 MHz at 2.2 V (p.8) vs 1.1 V.
- Q0 > 10e6 for the chips (p.2) vs > 15e6; DFB free-space power 80 mW (p.2) vs up to 120 mW; AlN excursion > 1 GHz
  and 1.2 GHz (p.4, p.6) vs 1.1 GHz.
- Preprint-only (supplement): ring radii / widths / heights and loaded Q of the 2.45, 9.87 and 190.7 GHz rings
  (p.16), 7 dB DFB-to-chip input coupling loss and 250 nm double-inverse taper tip (p.15), AlN DC / 1 MHz
  dissipation (p.16), free-running DFB current-chirp nonlinearity (p.20-21), FM phase noise during chirping (p.20),
  soliton-comb repetition-rate phase noise and D2 (p.23-24), beta-line linewidth 46 kHz of the 9.87 GHz SIL laser
  (p.3; the journal rows give integration-time-resolved values instead).
- Fab: the preprint contributions (p.9) name J.L., R.N.W., J.H. (EPFL) and H.T. (Purdue) together as having
  "designed, fabricated, and characterized the Si3N4 chips", so the ring and taper rows carry fab
  org_epfl;org_purdue_university (D80b two-org rule); the journal rows have EPFL only because the journal
  contributions separate the AlN actuators. AlN actuator rows carry org_oem_group as fab next to the chip authors
  ("AlN deposition was performed at OEM Group Inc.", p.9; "sputtered on SiO2 cladding through foundry services (OEM
  Group)", Supp. p.16): org_oem_group is in the registry now (curated from tian2020 with the same sentence, supply role
  foundry_service); the journal rows kept it as a note when it was missing. PZT actuator fab org_radiant_technologies
  only ("PZT layer was fabricated at Radiant Technologies Inc.", p.9), facility empty, as in the journal rows.
  Facilities org_center_of_micronanotechnology;org_birck_nanotechnology_center ("chip samples were fabricated in the
  EPFL center of MicroNanoTechnology (CMi), and in the Birck Nanotechnology Center at Purdue University", p.9) on the
  chip, coupler, actuator and SIL rows. DFB provided by Lin Chang and John Bowers (p.9), affiliation not printed:
  fab empty.

Components: dfb_chip (laser.dfb), dfb_sin_butt (chip_chip_coupler.butt), ring_2p45ghz / ring_9p87ghz / ring_190ghz /
ring_100ghz (resonator.ring), sil_2p45ghz / sil_9p87ghz / sil_190ghz / sil_100ghz_pzt (laser.sil),
sil_soliton_comb_10ghz (laser.comb), aln_actuator_single / aln_actuator_dual_apodized / pzt_actuator
(phase_shifter.other).

Other judgment calls:
- Ring FSRs `author_estimate` (device names, measurement not described), as the merged journal rows; loaded Q
  `measured` (comb-calibrated spectroscopy, Supp. Fig. 5); intrinsic Q / kappa_0 `author_estimate` (D403: fit and
  coupling regime not described); ring dimensions `design_target` ("specs", p.16). Q rows: band c_band inferred from
  the 1555-1556.5 nm DFB tuning range (p.18 Supp.).
- Q0 > 10e6 (p.2, "the Si3N4 photonic chips ... feature") entered on the 2.45, 190.7 and 100 GHz rings as the journal
  precedent did; the 9.87 GHz ring carries its own Q0 > 20e6 / kappa_0 < 10 MHz (p.4 Fig. 2(c)). Whether the PZT
  chip (100 GHz ring) is covered by the p.2 statement is not explicit.
- GHz excursions / locking range converted to tuning_range_nm with lambda^2 / c at 1556 nm (derived): 2.1 GHz ->
  0.017 nm (le), > 1 GHz -> 0.0081 nm (gt), 1.2 GHz -> 0.0097 nm, 1832 MHz -> 0.0148 nm. MHz/V -> pm/V likewise:
  PZT 260 MHz/V -> 2.1 pm/V; AlN 1.2 GHz / 150 Vpp = 8 MHz/V -> 0.065 pm/V (not printed; journal precedent did the
  same arithmetic).
- Free-running DFB chirp nonlinearity 2.5 % and 10 % derived from the printed 30 / 120 MHz RMS over 1.2 GHz.
- 46 kHz beta-line linewidth `derived` (boerma2026 / lihachev2022 precedent).
- FM-chirp frequency noise about 1e4 Hz2/Hz at 1 MHz offset (Supp. p.20) entered on the 190.7 GHz SIL row: the
  paper ties it to "self-injection locking to the 190.7 GHz microresonator" and Fig. 3 experiments use that ring.
- Soliton comb: the supplement names the ring only as "FSR of about 10 GHz" and the repetition rate is 9.827 GHz
  (Fig. 14(c) axis), so it is a separate laser.comb row rather than the 9.87 GHz SIL row (D159).
- AlN AC dissipation 2.9 uW at 1 MHz `author_estimate` (calculated with a loss tangent of unstated origin); DC
  240 nW `derived` from the measured 2 nA at 120 V. Entered as tuning_power_mw (dong2019 precedent).
- 1.69 MHz apodized-chip resonance `derived` (MHz -> kHz); 967 kHz `simulated` (FEM label) as the journal rows.

Values not entered and why:
- Intrinsic linewidth about 25 Hz (p.1, p.2, Supp. Table II) and SMSR 60 dB / > 60 dB (p.2, Fig. 2(d)): no resonator
  named (D159); in notes of every SIL row (pi x 8 Hz2/Hz = 25 Hz noted on the 2.45 GHz row, not tied).
- "Ultralow-loss (1 dB/m)" Si3N4 (abstract): not tied to one ring (journal precedent).
- Chirp nonlinearity "as low as 1 %" up to 800 kHz (p.1, p.4): ramp rate not stated (the 10 kHz value 0.05 % is
  entered). 1.5 MHz RMS at 100 kHz: excursion at that rate not printed, not converted.
- Flat actuation response up to 10 MHz (abstract) and within 1 dB up to nearly 20 MHz (p.6): no parameter (gap).
  First HBAR mode 17 MHz: carries citation [34] (rule 3).
- PZT breakdown 25 V and the expected ~6 GHz range (p.8): no phase_shifter breakdown parameter; the range is an
  estimate.
- Supplement simulations (Table I rate-equation parameters, relaxation oscillation 17.8 GHz, > 10 GHz, linewidth
  narrowing > 3e4, modulation response to 50 GHz; pp.12-15): model results with assumed parameters, not device data.
- TRN model inputs (mode half-widths 1.5 / 0.75 um, Si3N4 material constants; p.9): model inputs.
- Free-running DFB P-I and spectra (Supp. Fig. 11), RIN curves (Supp. Fig. 9), frequency-noise curves: curves only.
- Laser chip dissipation about 1.5 W (Supp. p.16): packaging estimate, in the DFB note.
- Supp. Table II comparison rows of other lasers (Toptica CTL, Koheras, NPRO, cited papers): other devices; the
  EPFL-measured commercial lasers are setup instruments (rule 13).
- Supp. Fig. 13 comparison of other integrated lasers: cited work.

Missing orgs: none (org_epfl, org_purdue_university, org_center_of_micronanotechnology,
org_birck_nanotechnology_center, org_oem_group, org_radiant_technologies all in the registry).

## fukui2020 (IEEE JLT copy, 6 pages)

Page-1 title matches ("Single-Pixel Imaging Using Multimode Fiber and Silicon Photonic Phased Array"); the
institutional stamp line on each page was ignored. **0 rows**: the paper reports imaging-system results only.
- Si OPA (128 Ta-heater thermo-optic phase shifters, 250 um long; cascaded 1 x 2 MMIs; 400 nm wide waveguides on
  220 nm SOI with 3 um BOX; 25 um output pitch; p.4 Sec. IV.A, Fig. 5): no performance value of the OPA, phase
  shifters or MMIs (no loss, P_pi, speed; the 3 s settling wait is an operating choice). Geometry-only, not rows.
  Fabrication passive, no org named.
- 3D glass waveguide interface (128 laser-inscribed waveguides in a 1 x 2.4 x 0.1 cm glass chip, 25 um 1D pitch to a
  7.1 um 2D square lattice; p.3-4, Fig. 2) provided by Optoscribe Ltd. ("providing the 3D glass waveguide chip at an
  academic price", acknowledgment p.5): no loss or other performance value. The 6.5 um MFD is an assumed Gaussian
  mode of the simulation (p.3 "We assume ... MFD of 6.5 um"), and mfd_chip_um is not allowed for fiber_interface;
  not a row.
- System values (1007 resolvable points, PSF FWHM 3.31 um over 885 locations, 557 MMF modes per polarization; p.3,
  p.5): imaging / fiber properties, not component parameters. The MMF (Thorlabs FG105LCA) is a purchased fiber used
  as the imaging medium.
- Missing org (informational, no row uses it): Optoscribe Ltd. (vendor of the 3D glass waveguide chip, p.5
  acknowledgment); not in organizations.csv / org_aliases.csv.

## yu2023c (arXiv 2212.12698 v1, 4 pages)

Cached text is the arXiv v1 of the Optics Letters paper; the arXiv title is "On-chip single-mode thin film lithium
niobate laser based on Sagnac loop reflectors" (the journal title adds "Fabry-Perot resonator"); same authors and
work, kept per the brief, noted in every component note.

Components: er_fp_laser (laser.other), fp_resonator (resonator.photonic_crystal), sagnac_loop_reflector
(reflector.loop_mirror), dc_gap2p9 ... dc_gap3p5 (7 x splitter.directional_coupler).

Judgment calls:
- Laser subtype `other`: a Fabry-Perot cavity between two Sagnac loop reflectors, optically pumped (not DBR / DFB).
  Platform lnoi_rib (about 210 nm ridge etch in a 500 nm film). Process_name "PLACE (photolithography assisted
  chemo-mechanical etching)" as printed; fab empty (passive "fabricated ... using the PLACE technology", details in
  the group's earlier ref. 23; no org named; zheng2024 PLACE precedent).
- One physical device in two roles (D396): the laser row carries lasing metrics, the resonator.photonic_crystal row
  the cold-cavity loaded Q 1.6e5 and FSR 63 pm (wu2018 precedent: FP cavity with Sagnac mirrors). Geometry (cavity
  length, footprint, film, etch, width) on the resonator row.
- Output power: 44.7 uW (abstract, Fig. 4(d) label "P about 44.7 uW", conclusion) entered; the p.3 text prints
  44.6 uW for the same measurement (noted). Total of both output ports, on-chip axis.
- Pump reference: the text says "on-chip pump power coupled into the Er: TFLN FP resonator", the Fig. 4(c) caption
  says "absorbed pump power"; both quoted in the condition of the slope-efficiency and threshold rows.
- SMSR 25.3 (Fig. 4(a) label, approx) vs "> 25 dB" in the text: label value entered with the text in notes.
- Lasing wavelength: two rows, about 1544 nm (Fig. 4) and about 1552 nm (Fig. 3(c)); the paper does not explain the
  difference.
- Loop-mirror normalized transmission about -28 dB at 3.3 um gap: computed by the authors from Eq. (1) with the
  measured coupling ratio, so `derived`, entered as extinction_db 28 (clemmen2009 / her2022 loop-mirror precedent).
  Fig. 2(b) values at the other gaps are the same formula applied to the other couplers (whether loops with those
  gaps were made is not stated): not entered.
- Directional-coupler gap sweep (Fig. 2(a), fixed Lc 300 um, 1550 nm): one row per gap (sibling designs). 3.3 um:
  "about 48 %" from the text (measured, approx); other six gaps read off the figure (extracted_from_figure, +/- 1.5 %):
  2.9 um 93 %, 3.0 um 87 %, 3.1 um 69 %, 3.2 um 63.5 %, 3.4 um 24 %, 3.5 um 20.5 %. Port convention not printed;
  the condition says "fraction coupled to the other waveguide, as used in Eq. (1)". Gap values in nm are unit
  conversions (derived).

Values not entered and why:
- Laser linewidth 28 pm (p.3): limited by the OSA resolution (about 0.01 nm); D250 rejects OSA-limited emission
  widths.
- Er doping 0.5 mol% and the X-cut film: in core_material, no parameter.
- Fig. 2(a) insets: simulated field profiles, no values.
- Comparison with DBR-based TFLN FP resonators and WGM lasers (refs. 18-26): cited work.
- Er:TFLN propagation loss: not reported.

Missing orgs: none needed (no fab or facility statement). Header affiliations (SIOM, ECNU) are header-batch data.

## Registry gaps (proposals; skipped value + locator)

1. Flat-band (1-dB) actuation bandwidth for phase_shifter / laser actuators: lihachev2021 "within 1 dB ... nearly
   20 MHz" (p.6) and "flat actuation response up to 10 MHz" (p.1). Proposed `actuation_bw_1db_mhz` (MHz; frequency up
   to which the actuator-to-frequency response stays within 1 dB; mounting and drive scheme in condition). Same gap
   already reported for lihachev2022 and lihachev2024.
2. `breakdown_voltage_v` for phase_shifter (piezo / ferroelectric actuators): lihachev2021 PZT 25 V (p.8). Single
   value; low priority.
3. (Informational) MFD of a fiber_interface's own waveguides (mfd_chip_um not allowed for fiber_interface): fukui2020
   6.5 um, but it is an assumed simulation input, so no row would follow even with the parameter.

## Notes for the auditor

- lihachev2021 locators use the text.md pages; the supplement is pp.12-26 ("p.N Supp. <section>").
- No EO-atlas candidates (yu2023c mentions electro-optic tuning as a design intent only).
