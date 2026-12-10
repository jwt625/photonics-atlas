# lit_540 batch report

Distilled 2026-12-09. Papers: gardes2022, holmes2005, halir2010a, john2012. Page-1 titles of all four cached texts match
their source rows. Totals: 15 components, 103 metric rows. `merge_component_staging.py --dry-run`: 0 errors (the
only warnings are duplicate-condition warnings on rows of other batches already merged).

## gardes2022 (Sensors 2022 review, SiN hybrid integration) - 0 components / 0 metrics

- Every quantitative value is credited to a cited work: Table 1 / Table 2 (refs [22]-[48]), Table 3 and Fig. 5
  ("reproduced from [39]"), Table 4 ("reprinted from [41]"), Fig. 6 and the IM-BS-FWM campaign (p.10, "reproduced from
  [40]"), USRN results ([36], [43], [48], [58]-[61]), modulator Tables 5 / 6 (refs [82]-[144]), PCM and trimming results
  ([184]-[218]), laser compilations Figs. 10-11 ([239]-[285]). Several are the authors' own earlier papers (e.g. [39],
  [40], [41] Si-rich SiN nonlinear study, [85] and [187] / [202] Faneca et al., [218] laser trimming): not entered
  (cited values, including the authors' earlier work).
- No passage presents a new, uncited result of the authors. Fig. 9 is a schematic (no performance values).
- No modulator rows (all modulator values cited).

## holmes2005 (IEEE PTL 2006, RIE-lag GaAs/AlGaAs mode converters) - 3 components / 17 metrics

- `cmp_lit_holmes2005_wmc_three_trench` (polarization.psr): conversion > 96 % (best, at about 280 um), geometry
  (1.0 um section width derived, 490 nm core derived, 4.7 um AlGaAs lower cladding, 10 um tapers, lengths 100-250 um).
- `cmp_lit_holmes2005_wmc_two_trench` (polarization.psr): 67 % at 915 nm (best, L1/2 about 150 um), Fig. 4(a)
  range 55-71 % over 900-938 nm (figure read), centre 930 nm (printed), device loss < 0.6 dB at the 50 % conversion
  length, same geometry set (lengths 10-150 um).
- `cmp_lit_holmes2005_rie_lag_two_trench_wg` (waveguide_platform.other): same physical two-trench section, one row per
  class: 11 dB/cm (printed 1.1 dB/100 um, derived) and 0.21 dB per interface (`transition_loss_db`).
- Not entered: Fig. 3(a) / 3(b) individual points (the printed maxima are entered); access waveguide width 0.9 um
  (in condition / notes only, to keep `width_nm` = converter section); the 65 um length offset of the fit (notes);
  SEM / profilometer geometries are mentioned but not printed.
- Fab: `org_university_of_glasgow` as a borderline fab on all 3 rows: passive process description, both authors at
  Glasgow, acknowledgment thanks "all the fabrication staff at the University of Glasgow" (p.3) (staff-thanks
  borderline precedent, as the Bookham rows). No facility named.
- Judgment calls for the auditor:
  1. Wavelength of the three-trench efficiency, the < 0.6 dB loss and the regression terms is not printed; entered as
     900-940 nm `wavelength_inferred` (characterization range, p.2).
  2. The 0.21 dB per interface: `measured` (printed directly per interface, halving of the intercept not shown) rather
     than `derived`; class `waveguide_platform.other` + `transition_loss_db` because the symmetric-to-asymmetric
     transition is within one layer stack (not an inter-layer transition), scope per_component.
  3. `center_wavelength_nm` 930 kept as printed although the Fig. 4(a) curve still rises at the 940 nm sweep edge
     (conflict noted).
  4. Text says three-trench lengths 100-250 um but Fig. 3(a) plots up to about 350 um and the maximum is at 280 um;
     noted, length range entered as printed.

## halir2010a (IEEE PTL 2010, PDL of SOI 2-D grating couplers) - 2 components / 27 metrics

- `cmp_lit_halir2010a_gc_2d` (fiber_chip_coupler.grating): about 7 dB per coupler (author_estimate, loss-budget term
  of the 21 dB router IL), simulated coupling efficiency peaks about 21 % (P1,in, about 1568 nm) and about 19 %
  (P2,in, about 1548 nm) and the two peak wavelengths read off the Fig. 1 inset, typical 1-dB fiber position tolerance
  about 2 um (author_estimate), design geometry (400 nm holes, 605 nm pitch, 19 x 19, 70 nm etch, 220 nm Si).
- `cmp_lit_halir2010a_pol_div_ring_router` (wdm.mrr): 21 dB fiber-to-fiber IL, ring FSR about 4.5 nm, PDL 0.15 dB
  best (1556 nm, 17.8 mW + 6 mW heaters), 0.5 dB (14 mW waveguide heater only), Table I PDL heaters on / off at six
  peaks (12 rows).
- Not entered: fiber tilt "typically ~10 deg" (generic statement, not the tilt used; notes); outgoing-waveguide angle
  83.8 deg (no registry parameter for a GC output-waveguide angle; notes); insertion-loss variation about 0.2 dB while
  heating (notes); heater powers at PDL minimum as P_pi (the paper attributes an initial non-zero phase, so they are
  not a pi-shift power); no separate phase-shifter row (no own metric); 1x4 splitter (no own metric); ring extinction
  (not printed, "will still be optimized").
- Fab: empty (passive "was fabricated ... using deep UV lithography", no org named; authors at Universidad de Malaga
  and Ghent University - IMEC). No process name printed (193 nm DUV only as generic lithography). No facility.
- Judgment calls for the auditor:
  1. Router classed `wdm.mrr` (ring filters route user wavelengths in a WDM path) rather than polarization.compensator;
     the PDL values are fiber-to-fiber of the whole circuit and stay on the router row, not the GC row.
  2. Simulated coupling efficiency entered `per_coupler` with "whether one or both arms are counted is not stated".
  3. Platform `soi` for both rows (router mixes fully etched wires and 70 nm etched GCs).
  4. Fig. 4(a) heaters-off PDL at 1556 nm (about 1.1 dB) differs from Table I (1.4 dB); Table I values entered,
     conflict in router notes.

## john2012 (IEEE PTL 2012, multilayer Si3N4 platform) - 10 components / 59 metrics

- `cmp_lit_john2012_vdc_w1_4um` (splitter.directional_coupler, Wafer 1, 4 um x 50 nm, 2,952 nm gap): average excess
  loss 0.19 dB (mean, n 39, derived: sum of outputs minus reference), maximum cross coupling per lateral offset
  54.0 / 54.7 / 48.8 / 50.0 %, geometry (width derived, core 50 nm and gap measured on watch samples, s-bend 9.8 mm
  derived, coupling length 0-500 um, 10 um upper cladding).
- `cmp_lit_john2012_wg_w2_15um_layer1` / `_layer2` (waveguide_platform.straight, Wafer 2, 15 um x 60 / 62 nm): group
  index 1.5045 / 1.5131 (OFDR, mean over the 20 nm window), film index 1.978 / 1.985 (ellipsometry, no wavelength),
  fitted core index about 1.925 / 1.975 (derived), core thickness, width, spiral length 1.23 m.
- 7 `crossing.multilevel` rows (Wafer 2, perpendicular inter-layer crossings): 15 um guide with 10 / 20 / 50 / 100 um
  crossing guides and 4 um guide with 10 / 50 / 100 um crossing guides. Loss per crossing: < 0.254 dB (15 um / 10 um,
  printed bound, derived), 1.05 dB (4 um / 10 um, printed, derived), the rest read off the vector Fig. 4(b)
  (0.27 / 0.73 / 1.89 dB and 1.69 / 2.73 dB). Backscatter per crossing from the Fig. 4(b) right axis as
  `back_reflection_db` (73.9 / 72.1 / 66.6 / 73.1 and 90.6 / 83.0 / 78.6 dB). Width, gap 2,923 nm, 90 deg angle on each.
- Not entered: propagation losses 21.2-31.3 dB/m (range over the Wafer 2 guides, not assigned to a guide; notes);
  Fig. 3(b) fitted sinusoid period / phase per lateral offset (no registry parameter for a coupler beat length);
  group-index difference 8.6e-3 (notes; the two group indices are entered); film indices of the gap oxide
  (1.466 / 1.472) and the lower-cladding index 1.4458 (a cladding film, not a component core; cladding text only);
  Wafer 1 film indices (DC row class does not allow `refractive_index`); lateral offset (no parameter; condition).
- Fab: `org_ucsb` on all 10 rows ("We fabricated", all authors UCSB). No facility named (UCSB Nanofab not mentioned).
- Judgment calls for the auditor:
  1. Coupler array kept as one component row (array-level average loss over all four offsets; maximum coupling per
     offset as metric rows with the offset in condition) rather than one row per lateral offset.
  2. Measurement wavelength not printed for the coupler, spiral or crossing data: 1550 nm / C band entered with
     `wavelength_inferred` from the 1550 nm laser used for TE alignment and the 1550 nm indices.
  3. One crossing row per (guide width, crossing width) design; which layer carries the spiral is not stated.
  4. `back_reflection_db` from the "Backscatter (dB)" axis: the reference level of the axis is not stated (in
     condition); delete if the auditor judges the quantity not to be a reflection below the input.
  5. Crossing losses: printed values `derived` (subtraction, propagation correction and halving by the authors), figure
     reads `extracted_from_figure`.
  6. Fitted core indices `derived` (model extraction from the measured group index).

## Missing orgs

None. Glasgow (`org_university_of_glasgow`) and UCSB (`org_ucsb`) exist in the registry; halir2010a has no fab /
facility org.

## Registry gaps

- Grating-coupler output-waveguide angle (halir2010a p.2: outgoing waveguides at 83.8 deg for the tilted fiber).
  Proposed `output_waveguide_angle_deg` (fiber_chip_coupler): angle between the two output waveguides of a 2-D grating
  coupler, as printed. One example only.
- Directional-coupler power-transfer period vs coupling length (john2012 Fig. 3(b), about 170-220 um per lateral
  offset, figure read). Proposed `coupling_period_um` (splitter): period of the fitted cross / bar power oscillation
  vs straight coupling length. One example only.
- Lateral offset of a vertical directional coupler (john2012: -1 to +1 um; kept in condition).
