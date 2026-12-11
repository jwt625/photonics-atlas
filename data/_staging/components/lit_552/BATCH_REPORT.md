# lit_552 batch report

Distilled 2026-12-10. Totals: 22 components, 161 metric rows, 8 attribute rows. Dry run
(`merge_component_staging.py data/_staging/components/lit_552 --dry-run`): 0 errors, no warnings on this batch.
Page-1 titles of all four cached texts match their source rows.

| paper | components | metrics | attributes |
|---|---|---|---|
| lit:mcintyre1972 | 0 | 0 | 0 |
| lit:mohsin2014 | 2 | 10 | 8 |
| lit:schuck2013a | 4 | 24 | 0 |
| lit:wang2014i | 16 | 127 | 0 |

## lit:mcintyre1972 (APD gain-distribution theory, IEEE TED 1972)

0 rows. Theory paper (gain distributions, detection probabilities); values read from the page renders (p.5-9).
Not entered:
- k = 0.0333 "approximate effective value for a silicon avalanche diode fabricated in this laboratory [10] and
  measured at 77 K" and its dark current below 1 aA (p.5): the sentence carries the ref. [10] citation to the
  author's earlier device paper (cited work).
- Geiger-mode test (p.5-6): "evaluated very roughly" on "an avalanche diode cooled to 77 K", up to 50 V above
  breakdown, dark pulse rate of order 1e2 /s. The device is not identified (material, structure, area not stated;
  not tied to the ref. [10] diode), so no component row can be described. See judgment call (b).
- Discriminator setting 1800 electrons (amplifier noise, p.5), Figs. 2-8 and Tables I-II: computed from the theory
  (Table II for the diode of companion paper [8] with cited ionization coefficients); the 85 % silicon APD quantum
  efficiency at 900 nm is a general statement ("can be as high as") used as a model input.

## lit:mohsin2014 (graphene EAM on SOI, Optics Express 2014)

- `cmp_lit_mohsin2014_mod_graphene_eam` (modulator.eam, soi_strip): IL 3.3 dB (derived: -13.3 dB final vs about
  -10.0 dB initial fiber-to-fiber, scope de_embedded, includes the 0.7 dB Al2O3 grating-coupler penalty), static ER
  16 dB, EO bandwidth 0.67 GHz, capacitance 2300 fF (derived from 2.3 pF), OMA -20 dBm (derived from 10 uW) at 6 Vpp
  / 50 MHz, length 300 um, width 520 nm, Si 220 nm. Attributes: graphene_2d, pauli_blocking, transferred_2d,
  lumped, single_ended, room, nickel contacts, SOI substrate.
- `cmp_lit_mohsin2014_gc_1550` (fiber_chip_coupler.grating, soi): about 10.0 dB fiber-to-fiber (two couplers + Si
  waveguide, before graphene).
- Not entered: delta alpha / alpha 4.8 (ratio of two entered values); 15 uW DC-curve expectation (comparison, in
  notes); 105 ohm device resistance (registry gap); graphene absorption 0.06 dB/um and < 0.01 dB/um (registry gap);
  graphene sheet resistance ~2 kohm/sq and contact resistance ~5 kohm um (material / TLM values, p.5); Al2O3 94 nm,
  HSQ ~30 / ~130 nm, 5 um contact distance, 300 x 6 um overlap (in core_material / cladding / notes; no matching
  modulator geometry parameter: the contact-to-waveguide distance is not an electrode gap); charge-neutrality
  point -20 V (notes); 0.7 dB coupler penalty (in includes / notes, no parameter).
- Fab: empty on both rows. Printed "The silicon waveguides were fabricated within the ePIXnet network of
  excellence" (p.6 Acknowledgments). The registry holds two ePIXnet platforms (`org_epixfab`, alias "ePIXnet
  Silicon Photonics Platform", and `org_epixnet_nanostructuring_platform_for_photonic_integration`); the paper names
  only the network. Graphene processing by the authors ("our process", p.3) with authors at AMO GmbH and RWTH Aachen
  University: authors' org not unambiguous, not entered. See judgment call (c).

## lit:schuck2013a (NbTiN SSPDs on Si3N4, APL 2013; cached text is the arXiv preprint)

Kept as instructed; component notes say the cached text is the arXiv preprint of the APL paper. Not the same paper
as merged `lit:schuck2013` (Sci. Rep. 2013, dark counts); that paper also lists 80.1 / 52.5 % for its 75 nm, 40 um
design (merged rows `cmp_lit_schuck2013_nbtin_w75_l40-m1/m2`). No cross-note added (different source; owner /
coordinator may want one).
- Two detector rows (photodetector.snspd, sin), one per circuit, since the paper names two independent detectors
  (p.4) of the same nanowire design on 1 um (telecom) and 600 nm (visible) waveguides:
  `cmp_lit_schuck2013a_sspd_1542_w1000` (on-chip DE 52.5 % at 1542 nm, 99 % Ic) and
  `cmp_lit_schuck2013a_sspd_768_w600` (80.1 % at 768 nm); each with switching current 17.76 uA at 1.57 K, dark
  count rate < 10 Hz, FDTD absorbed fraction (95.1 % at 1550 / 99.8 % at 775 nm) and absorption rate (3300 / 7100
  dB/cm from 0.33 / 0.71 dB/um, simulated), nanowire 75 nm / 40 um / 8 nm, waveguide width, Si3N4 330 nm, BOX 3.3 um.
- Two grating couplers (fiber_chip_coupler.grating): 10.9 dB at 1542 nm and 13.1 dB at 768 nm, printed per coupler;
  scope loopback_half / method loopback (reference-port path = input coupler x 50:50 splitter x output coupler,
  equal couplers by reciprocity, p.4); whether the splitter's 3 dB is removed is not stated (in includes).
- Fab `org_yale_university`: "We fabricate" (p.1), all authors at Yale (one author's current address KIT). Staff
  thanks for fabrication assistance (org not printed) and the NbTiN film supplier (R. Cantor, org not printed) are
  notes only.
- Not entered: 50:50 splitter (only a 4 % splitting uncertainty, no measured split: no row); waveguides (no loss
  value); output pulse width 1.4 ns FWHM (registry gap); wire spacing 90 nm (registry gap); film sheet resistance
  231 ohm/sq (material); real-index change 0.7 % / 0.1 % and SiN:NbTiN cross-section ratios 103:1 / 172:1
  (simulation detail, no parameter); attenuation 90-100 dB (setup); photon-number uncertainty 5.9 % (notes).

## lit:wang2014i (SWG Bragg gratings and rings, Optics Express 2014)

- 8 design rows `cmp_lit_wang2014i_swg_bragg_<f2>_n<2000|4000>` (reflector.bragg, soi, 2.5D FDTD): Bragg
  wavelength (Table 1; plus the 1405.3 nm higher-order Bloch-mode peak on both f2 = 53.33 % rows), 3-dB reflection
  bandwidth (Table 3, per segment count), Bragg period 600 nm, duty cycles f1 / f2 as fill_factor, W 450 nm,
  h 220 nm, BOX 3 um, cladding 2 um. See judgment call (a).
- 2 simulated ring designs (R = 10 / 15 um, gap 550 nm, W 450 nm; FSR, 3-dB bandwidth, Q, ER at 1682.3 / 1614.4
  nm) and 2 simulated racetrack designs (ER > 30 / > 20 dB; resonance wavelengths 1740.7 / 1888.8 nm read off
  Fig. 9, wavelength_inferred) (resonator.ring, row_kind design).
- 3 fabricated rings `cmp_lit_wang2014i_swg_ring_r10/r15/r20` (resonator.ring, soi_strip, TE): FSR 16.3 / 11.1 /
  ~7.5 nm, ER ~30 / ~23 / ~13 dB, Q ~8833 / 20400 / ~7930 at 1616.4 / 1631.9 / 1586.1 nm, R, gap 600 nm, W 500 nm,
  h 220 nm, BOX 3 um. Class resonator.ring: single add-drop rings demonstrated as building blocks, not channel
  filters in a WDM path.
- `cmp_lit_wang2014i_swg_wg` (waveguide_platform.straight, test structure): 3 dB/cm, measured ("estimated" from
  test waveguides), band unspecified (no wavelength printed), method unspecified.
- Fab `org_university_washington` + facility `org_washington_nanofabrication_facility` on the 4 fabricated rows
  ("fabricated at the University of Washington Nanofabrication Facility (WNF)", p.8; p.11), following the merged
  wang2016a / naghdi2016 pattern for the same WNF service.
- Not entered: Table 2 Bloch-mode effective indices (effective-medium indices of SWG structures are excluded by the
  parameter definition); Fig. 3 peak reflectivities (figure only, segment count of the plotted runs not stated);
  Fig. 10 cross-over length vs gap (simulated curves, no specific design); total fiber-to-fiber ~42 dB at 1600 nm
  (set-level statement, notes); SWG taper geometry (no performance; notes); vertical grating couplers (no value);
  SWG period 300 nm on reflector / resonator rows (registry gap; in notes / condition).

## Judgment calls

(a) wang2014i Bragg designs: one row per (duty cycle f2, segment count) because the segment count is a length
sibling; Table 1 prints the Bragg wavelength per duty-cycle pair without a segment count, so the same simulated
value is entered on both segment-count rows (with a condition saying so). Alternative: enter it on neither and keep
it in notes (strict ambiguous-identity reading), or collapse to 4 rows with the segment count as a condition.
(b) mcintyre1972: 0 rows; the rough Geiger-mode test (order 1e2 dark pulses/s at 77 K, up to 50 V overbias) is not
entered because the diode is not identified. Alternative: a `photodetector.spad` row with platform empty and a
dark_count_rate_hz ~100 Hz row (measured, approx).
(c) mohsin2014 fab empty: "ePIXnet network of excellence" does not say which ePIXnet platform; mapping to
`org_epixfab` (silicon photonics platform, the laere2009 alias) would be a guess.
(d) mohsin2014 IL 3.3 dB basis `derived` (difference of the final and initial fiber-to-fiber transmissions printed
by the authors) and scope `de_embedded` with the 0.7 dB coupler penalty in `includes`; ER 16 dB `measured` (one
sweep's max / min).
(e) schuck2013a coupler losses scoped `loopback_half` (printed per coupler, derived by the paper from the
reference-port path); the merged Sci. Rep. sibling used `per_coupler` for its typical ~11 dB.
(f) mohsin2014 OMA 10 uW at a 50 MHz sine (not a data signal) entered as oma_dbm -20 dBm with the drive swing as
drive_vpp_v; both conditions say it is an analog sine test.

## Registry gaps (value, locator, proposed definition)

- `series_resistance_ohm` on modulator: mohsin2014 105 ohm extracted from the RC fit with the measured 2.3 pF
  (p.5). Proposal: allow the existing parameter on modulator (device series / access resistance, method in notes).
- `absorption_loss_db_per_cm` on modulator: mohsin2014 lower graphene layer 0.06 dB/um = 600 dB/cm (measured in a
  separate length series, p.3) and upper layer < 0.01 dB/um (p.4). Proposal: allow on modulator (absorber-induced
  modal loss per length of an EAM section, state in condition).
- `output_pulse_width_ns` (photodetector): schuck2013a 1.4 ns FWHM output pulse of the 2 x 40 um detectors (p.4).
  Definition: width of the amplified detector output pulse (FWHM / 1/e, amplifier in condition).
- `gap_nm` (or `wire_spacing_nm`) on photodetector: schuck2013a nanowire spacing 90 nm (p.2). Definition: spacing
  between adjacent nanowire legs of an SSPD.
- `subwavelength_period_nm` on reflector and resonator: wang2014i SWG period 300 nm in the Bragg sections (p.4) and
  the SWG rings (p.7, p.8). Definition as on waveguide_platform.
- Coupler penalty of a later overlayer (fiber_chip_coupler): mohsin2014 0.7 dB added by 94 nm Al2O3 on the grating
  couplers, reference device (p.4). Proposal: `excess_loss_db` allowed on fiber_chip_coupler with the cause in
  condition (low priority, one example).

## Missing orgs

- Fab: "ePIXnet network of excellence" (mohsin2014 p.6 Acknowledgments). Possibly an alias of one of the two
  registry ePIXnet platform orgs; the paper does not say which (judgment call (c)).
- None for schuck2013a, wang2014i (registry ids exist), mcintyre1972 (no rows).
