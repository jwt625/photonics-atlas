# lit_528 batch report

Distilled 2026-12-08 (verified_on). Dry run `merge_component_staging.py data/_staging/components/lit_528 --dry-run`:
+18 components, +116 metrics, +22 attributes, 0 errors (the 5 duplicate-value warnings are in other, already merged
papers).

All four cached texts match their source rows (page-1 titles checked). None is a review; li2014b is the journal version
of the authors' ISSCC 2013 paper (ref. [13]) and keeps its values. soares2011 states its AWG differs from the flat-top
device of its ref. [14], so its values are its own. No paper names a fabricating org or a shared facility, so every
row has empty fab / facility orgs and no org is missing from the registry.

## lit:li2014b (JSSC 2014, CMOS transceiver circuits with ring modulators): 5 components / 19 metrics / 8 attributes

- `mod_ring_4vpp` (modulator.ring): eye ER 12.7 dB and 5 Gb/s (Fig. 21(b)), 4 Vpp drive, Q ~8000 (Table I), ring
  IL 0.9 dB (simulated), radius 2.5 um (Table I).
- `mod_ring_2vpp_bias_tuning` (modulator.ring): static ER > 10 dB over 190 mV (Fig. 9), eye ER 11.0 / 1.8 dB (ring 1,
  loop on / off, 500 Mb/s), > 11 dB (ring 2, 800 Mb/s), data rates 0.5 / 0.8 Gb/s, 2 Vpp drive, tuning power 0.34 mW
  for 0.28 nm (Table I).
- `ring_wafer_series` (resonator.ring): nine 2.5 um rings across an 8-inch wafer, Q 7750-9950 (Fig. 3 read), resonance
  spread 5.48 nm, radius.
- `grating_coupler` (fiber_chip_coupler.grating): 7 dB per coupler, author_estimate (origin not stated).
- `si_waveguide` (waveguide_platform.straight): 3 dB/cm measured.
- Not entered: transmitter power 4.04 mW / 0.81 pJ/b and 3.48 mW / 0.70 pJ/b (CMOS circuit power incl. serializer;
  `energy_pj_per_bit` excludes totals with control electronics); contact resistance ~2 kOhm (p.11); tuning efficiency
  6.8 uW/GHz; predicted crosstalk < 1 dB at 24 GHz / 0.2 dB at 50 GHz spacing (p.7, inferred from the spectrum);
  Cosemi LPD3012 discrete photodiode 1.0 A/W (purchased receiver-test part outside the chip scope, likely a datasheet
  value); all CMOS receiver / clock results (sensitivity, jitter, TIA power); Fig. 5 / 13 simulations except the 0.9 dB
  IL; comparison columns of Table I ([16], [18], [36], [38]).
- Judgment calls:
  1. Two modulator rows by drive configuration (4 Vpp differential pre-emphasis vs 2 Vpp single-ended + bias DAC);
     which physical ring gave the 5 Gb/s eye is not stated, so no `physical_device` attribute.
  2. Ring IL 0.9 dB entered as `simulated`: Table I lists it, but the only text source is the simulated lock point of
     Fig. 13 (p.8).
  3. Wavelength of the 4 Vpp results, the grating coupler and the waveguide: 1310 nm inferred from Table I ("near
     1300 nm" in the text). Q ~8000 and the static ER: O band inferred.
  4. Fig. 3 wafer data as a separate resonator.ring row (test-series rings) so the resonance spread can be stored;
     same design per Table I radius, identity with the tested rings not stated.
  5. Grating coupler 7 dB/port as author_estimate ("exhibits", while the waveguide loss next to it is "measured").
  6. Fab empty: "fabricated in a 130 nm SOI process" names no foundry; process_name "130 nm SOI process" as printed
     ("130 nm CMOS SOI" on the wafer-series row, Fig. 3 caption wording).
- Registry gaps: `series_resistance_ohm` for modulator (~2 kOhm contact resistance, p.11); `tuning_range_nm` for
  modulator (0.28 nm, p.11 / Table I); a tuning-power-per-frequency parameter (6.8 uW/GHz, p.11 / Table I, proposed
  `tuning_power_uw_per_ghz` = heater or bias-tuning power per GHz of resonance shift); `wavelength_spread_nm` for
  modulator (worked around with the resonator row).

## lit:wang2022f (JLT 2022, 1x12 polarization-insensitive 3 um SOI AWG): 2 components / 65 metrics

- `awg_1x12_100ghz` (wdm.awg): Table III per band (O, E, S, C, L) x 8 parameters: IL TE and TM ranges (de_embedded),
  crosstalk range, PDL range, PDWS range, IL non-uniformity, mean 3-dB bandwidth, mean channel spacing (40 rows);
  O-band fiber-to-fiber ~5 dB; design (Table II): 12 channels, 100 arms, order 96, 100 GHz, 1547.61 nm, FSR 16 nm /
  2000 GHz, 41 um path difference, ~50 um Euler radius, ~400 um focal length, footprint < 6.6 mm2; geometry (3 um
  core, 3 um strip width, rib 1.2 um etch / 1.8 um slab, 3 um BOX, 0.5 um cladding); simulated IL 0.70 dB, crosstalk
  > 50 dB, PDL 0.10 dB, PDWS 0.004 nm, two width tolerances (Fig. 4).
- `facet_lensed_fiber` (fiber_chip_coupler.edge): ~2 dB per facet, author_estimate.
- Not entered: 0.1 dB/cm propagation loss of the 3 um platform (cited, ref. [15]); simulated birefringence ~1e-5 / 1e-4
  (Fig. 2(c), no parameter); rib-strip converter (simulated field plot only, no value); ITU-grid deviations; BER power
  penalties; "physical spacing between output channels" 3 um (pitch or gap not defined); 5.0 um maximum taper width;
  Table I comparison rows.
- Judgment calls:
  1. On-chip IL rows are `de_embedded`, method `loss_breakdown`, basis `author_estimate`: the subtracted coupling loss
     (~2 dB per facet) has no stated origin.
  2. L-band crosstalk: Table III prints -33 ~ -31 dB, the text (p.6) -31 to -35 dB; the table value is entered with a
     conflict note.
  3. Bandwidth and spacing rows carry `statistic: mean` from "in average" (p.5-6); crosstalk without a stated type is
     `crosstalk_db`.
  4. Design FSR / spacing / center wavelength `author_estimate` (design-stated performance; AWG precedent); um / nm /
     THz / mm2 printed values stored after unit conversion are `derived`.
  5. Fab empty: passive "were fabricated on a SOI wafer"; two authors are at VTT Micronova but the paper does not say
     where the chip was made.
- Registry gaps: ITU-grid channel offset (O 14, E 10, S 1, C 0, L 1 GHz, p.5 Table III; proposed `grid_offset_ghz` =
  mean deviation of the channel centers from the DWDM ITU grid); BER power penalty (< 0.1 / < 0.2 / 0.8 dB at 10 / 20 /
  35 Gb/s, p.7-9; proposed `power_penalty_db` with rate and BER in condition).

## lit:soares2011 (IEEE Photonics J. 2011, monolithic InP 100 x 10 GHz OAWG): 8 components / 24 metrics / 14 attributes

- `awg_100ch_10ghz` (wdm.awg): 100 channels, 10 GHz, crosstalk mean 15.1 / std 1.2 / range 11.5-17.7 dB (100 outputs,
  after correction), channel 12 adjacent crosstalk 17 dB after and 5 dB before correction, mean channel bandwidth 6 GHz
  (level not stated, `bw_3db_ghz` with a note), round-trip fiber-to-fiber IL ~43 dB typical.
- `inp_waveguide` (waveguide_platform.straight): 1.7-2 dB/cm (Fabry-Perot, own cleaved samples), ~1 dB/cm from
  doping (author_estimate, `absorption_loss_db_per_cm`).
- `mod_michelson_electrical` (modulator.other): 20 dB static ER on channel 92 for 0 / -3 / -6 V, 1 mm length.
- `mod_michelson_optical` (modulator.other): 20 dB ER for 0 vs 2.5 mW 1310 nm control, optical-to-optical bandwidth
  > 0.1 GHz (initial) and > 0.125 GHz (full device), sideband roll-off 6 / 7 dB at 300 / 500 MHz vs 100 MHz, 1 mm.
- `mod_michelson_h_implant` (modulator.other): > 1 GHz with 8e12 ions/cm2 H+ implantation (sample modulators).
- `hr_ar_facet_mirror` (reflector.other): 86 % at 1550 nm, 6 % at 1310 nm, author_estimate (origin not stated).
- `cleaved_facet_lensed_fiber` (fiber_chip_coupler.edge): 6 dB per facet; `mmi_2x1_io` (splitter.mmi): 3 dB per pass;
  both loss-budget terms of the 43 dB round trip, author_estimate.
- Not entered: number of arrayed waveguides (400 on p.4 vs 200 on p.5-6 and Fig. 3: ambiguous, not entered); AWG
  phase-error std 1.03 / 0.33 rad (p.6); output amplitude std 1.0 dB (p.7); "< 8 V reverse bias for 2 pi" of a 4 mm
  InGaAsP/InP waveguide (p.6, stated as typical with no measurement shown; it describes the phase-error correctors);
  ~3 rad phase change at -3.7 V on channel 92 (Fig. 9); peak phase-modulation index 0.2 rad at 100 MHz (p.9); the
  1.6e11 ions/cm2 curve of Fig. 11 (no value printed); device dimensions 30 mm x 35 mm; waveform-shaping results.
- Judgment calls:
  1. Michelson modulators as `modulator.other`, one row per control mode (electrical reverse bias, optical control)
     linked by a `physical_device` attribute (channel 92 in both Fig. 7 panels); implanted samples a separate row.
     Electrical row `eo_effect: other` (printed only as "the electrooptic effect" of reverse-biased QWs).
  2. The 0.1 GHz initial bandwidth (Fig. 11 green) may be a sample device rather than the OAWG chip; kept on the
     optical-control row with the wording in condition.
  3. `eo_rolloff_db` used for the sideband drop referenced to 100 MHz (not dc), noted.
  4. Round-trip 43 dB placed on the AWG row with scope fiber_to_fiber and the full path in `includes`.
  5. Waveguide loss "estimated" from own Fabry-Perot measurement entered as measured, method direct; the facet
     reflectivity used is not stated (auditor may prefer author_estimate, chen2021b-style).
  6. Channel 92 wavelength ~1558.25 nm read from the Fig. 7 axis (wavelength_inferred).
  7. Fab empty: first-person process description by authors at UC Davis, KTH and Multiplex, Inc. (not one org).
- Registry gaps: AWG phase-error spread (1.03 rad before / 0.33 rad after correction, p.6; proposed `phase_error_rad`
  with statistic std for wdm); `phase_shift_pi` for modulator (~3 rad = ~0.95 pi at -3.7 V, p.8-9); a std form of
  channel output uniformity (1.0 dB, p.7).

## lit:burla2011 (Opt. Express 2011, TriPleX ODL with separate carrier tuning): 3 components / 8 metrics

- `osbf_mzi_ring` (wdm.interleaver, zhuang2011 precedent): FSR 6.7 GHz (measured response), sideband suppression
  >= 22 dB.
- `odl_two_orr` (resonator.ring, roeloffzen2013 precedent for ring delay lines): FSR 13.4 GHz (author_estimate,
  origin not stated), group delay 396 / 200 / 109 ps (Fig. 5(a)) and ~540 ps (filter demo).
- `sct_two_orr` (phase_shifter.other): carrier phase shift > 2 pi.
- Not entered: stopband width 1.91 GHz and the "passband 2.2 GHz" label (Fig. 3(a); no wdm stopband parameter, the
  passband arrow marks the carrier-to-sideband span); delay bandwidth > 1 GHz; microwave photonic filter FSRs
  93.6 / 98.6 MHz (system result); Fig. 3(b)-(c) simulations; tunable coupler (no values).
- Judgment calls:
  1. Platform empty on all rows: the paper names only "TriPleX waveguide technology [22]" and never states the
     waveguide materials (zhuang2011 / roeloffzen2013 stated Si3N4, this paper does not). The benchmark can place
     these with a family override if wanted.
  2. SCT unit as `phase_shifter.other` (ring-resonance phase shift, thermo-optic actuation) rather than
     `thermo_optic`.
  3. "over 2 pi" -> `phase_shift_pi` 2 with `gt` although Fig. 5(b) spans exactly -180 to +180 deg.
  4. 540 ps delay entered as measured (printed "approximately 540 ps is set", consistent with the measured filter FSR
     shift).
  5. No operating wavelength printed: all wavelength-conditioned rows `band: unspecified`.
- Registry gaps: `stopband_width_ghz` for wdm (1.91 GHz, p.5 Fig. 3(a); full width of the rejection band at the stated
  suppression level); a delay-bandwidth parameter (> 1 GHz, p.9; proposed `delay_bw_ghz` = RF band over which the
  group delay is flat).
