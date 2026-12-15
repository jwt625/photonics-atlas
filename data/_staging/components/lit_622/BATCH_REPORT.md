# lit_622 batch report

Date 2026-12-14. Papers: hu2020a, dong2013, gonzalezandrade2019b. Total 12 components, 84 metric rows, no attribute rows. Page-1 title checked for each paper; hu2020a and gonzalezandrade2019b are the arXiv versions.

## lit:hu2020a: 2 components, 6 metrics

- `racetrack_10ghz` (resonator.ring) and `eo_comb_10ghz` (laser.comb): one physical device, two classes, as merged zhang2019b and shamsansari2022a.
- arXiv v1 title is "High-dimensional frequency crystals and quantum walks in electro-optic microcombs"; same authors, abstract topic and arXiv number as the source row.
- Not entered:
  - Modulator row and attributes: the paper reports no Vpi, VpiL, EO bandwidth, tuning efficiency or data result.
  - Linewidth: "few MHz" (p.19), no number. Q, coupling rates, waveguide width, electrode gap, etch depth, RF and optical power: not given.
  - Fig. 2 transmission minima (about 0.84-0.87): line shapes under RF drive, not the notch depth of the resonator.
  - Fig. 4(d) two-tone spectrum: fills the plotted window (about 1593-1607 nm), in the notes.
  - "Hundreds" of modes (p.1): no count.
- Fab Harvard University + facility Center for Nanoscale Systems: fabrication "performed at" the center (p.12).

## lit:dong2013: 4 components, 39 metrics

- `ring_r75`, `ring_r72p73` (resonator.ring), `cascaded_ring_notch_filter` (wdm.other, as zhuang2015 and rasras2009), `grating_coupler`.
- Not entered:
  - Simulated filter responses (Fig. 5): the measured ones are entered.
  - Q from the measured linewidths (about 3.9e4 to 4.1e4): the paper does not print it.
  - Q against gap series (Fig. 2(b)) except the fabricated 330 nm gap.
  - Modulator (20 GHz), photodetector (40 GHz), EDFAs: purchased setup parts.
  - Centre-frequency tuning 2.5-17.5 GHz: no parameter, in the notes.
- Fab Huazhong University of Science and Technology: "we fabricate" (p.4), all authors there.

## lit:gonzalezandrade2019b: 6 components, 39 metrics

- Phase shifters (phase_shifter.other): `swg_ps_p86` (fabricated), `swg_ps_p84_design`, `tapered_ps` (fabricated), `asymmetric_ps_design`. Plus `swg_mmi_2x2_77p` and `swg_edge_coupler`.
- Not entered:
  - Measured phase slopes 16 and 63 deg/um: no parameter, in the notes.
  - Absolute measured phase shift: the plotted error (Fig. 6(c)) has a fitted fabrication offset subtracted (6 and -6.5 deg).
  - Phase errors with +/-20 nm dimensional errors (7, 18.7, 23.3 deg): no parameter, in the notes.
  - SWG period, duty cycle, taper length, period count on the phase shifters: parameters not allowed for the class, in the notes.
  - Multimode coupler dimensions (cited, ref. 39), 5 um bends with "negligible" loss (cited, ref. 45).
- Fab empty: "a commercial foundry", not named (p.4).

## Judgment calls

1. dong2013: the paper prints radii 72.73 / 75.0 um and FSRs 160 / 165 GHz, each "respectively". Physics gives the reverse pairing (ratio 1.031; group index 3.98 gives 160 GHz at 75 um), so 160 GHz and 0.04 nm are on the 75 um ring.
2. dong2013: RF notch width range 6-9.5 GHz (abstract) against 6-9 GHz (p.7, conclusion); entered 6-9.5 because the points of Fig. 8(b) reach about 9.5.
3. dong2013: filter rows hold the RF response of the full link in `extinction_db` and `bw_3db_ghz`, `method` link_eoe.
4. dong2013: ring notch depths read from Fig. 4(b); the notches are assigned to the rings from the FSR order.
5. dong2013: grating coupler 5 dB "for a single side" as `per_coupler`, method unspecified.
6. hu2020a: platform left empty (no etch depth, no cross-section). `lnoi_rib` is the likely value if the auditor accepts it, as for herrmann2022 with no stated etch depth.
7. hu2020a: FSR and line spacing 10 GHz `author_estimate` (nominal, origin not stated). Comb spans read from Fig. 3; the first is a lower bound set by the plot axis.
8. gonzalezandrade2019b: simulated phase error +/-x deg stored as a `phase_shift_pi` range (90 -/+ x) / 180, basis simulated.
9. gonzalezandrade2019b: 84- and 86-period versions are two rows, since the length differs; the 84-period one is a design row because its fabrication is only implied.
10. gonzalezandrade2019b: edge coupler "less than ~4.5 dB" stored with `lt`.

## Missing organizations

None for the registry. gonzalezandrade2019b foundry is not named.

## Registry gaps

- `phase_error_deg` on phase_shifter: largest deviation from the nominal phase over a stated band. +/-1.7, +/-13.5, +/-14.4 deg nominal (p.3, p.4); 7, 23.3, 18.7 deg with +/-20 nm errors (p.4).
- `phase_slope_deg_per_um` (phase_shifter): wavelength slope of a passive phase shift. Measured 16 and 63 (p.5), simulated about 64 and 71 (p.3).
- `rf_center_frequency_ghz` (wdm, resonator): centre or notch frequency range of a microwave photonic filter. 2.5-17.5 GHz (dong2013 p.2, p.6).
- `subwavelength_period_nm`, `fill_factor`, `n_periods`, `taper_length_um` on phase_shifter: 200 nm, 0.5, 84 / 86, 3 um (p.3, p.5).
