# lit_630 batch report

Date 2026-12-14. Papers: ohashi2009, shen2025a, hu2021f, cai2026a, matsumoto2023a. Total 2 components, 13 metric rows, no attribute rows. Page-1 title checked for each paper.

## lit:ohashi2009: 0 components

Invited review (Proc. IEEE) of the authors' own on-chip optical interconnect work. Every component value is credited to an earlier paper of the authors, so nothing is entered (same handling as heck2010 and zaman2008).

- SiON waveguide: 0.2-0.3 dB/cm at 850 nm TM (p.6, refs. 25, 28), core width 2 um (refs. 25, 26, 28), Fig. 8 spectra (ref. 28).
- MMI branch (p.5, refs. 25, 26): simulated field picture only, no value.
- Si nanophotodiode: 10 um coupling length, 20 ps pulse width, 10 % efficiency (p.7, ref. 23); electrode area < 0.1 um2 (ref. 29). Junction capacitance < 100 aF is a general "can be reduced to" statement.
- 5 GHz clock operation (p.4, ref. 23): circuit result.
- PZT / PLZT: waveguide loss 4 dB/mm (p.9, ref. 47), ring modulator 250 x 300 um with 7 dB extinction at 3 Vpp (ref. 36), EO coefficients 100 and 170 pm/V (ref. 35).
- PLZT ring modulator power 115 mW / 40 pJ and 7 mW / 2.3 pJ at 10 Gb/s (p.8): the sentence itself has no citation, but they are calculated power-delay products for a 10 mm interconnect and belong to the Fig. 12 comparison (ref. 24).
- Fig. 14 dielectric constant of PLZT films (no citation): material data, not a component.

## lit:shen2025a: 0 components

Network simulator toolchain for AI, HPC and storage workloads. The text contains no optical, photonic or transceiver content.

## lit:hu2021f: 0 components

Signal-processing experiment (cached equalizer coefficients for 56 GBd PAM-4 bursts). All optical parts are unnamed setup equipment (p.3): LiNbO3 2 x 2 MZ switch (6 dB insertion loss, about 20 dB extinction), EAMs (about 40 GHz, 12 / 10 dB signal extinction), 50 GHz photodiode, EDFA, 2 nm filter. AWGR drift values (p.3) are cited (refs. 4, 28). BER, adaptation delay (0.36 ns) and wavelength tolerance are link results.

## lit:cai2026a: 0 components

28 nm CMOS burst-mode receiver chip (amplifier, equalizer, clock recovery). The optical parts are a commercial receiver sub-assembly and a 1286 nm directly modulated laser, both setup equipment with no vendor or device data (p.3). Receiver sensitivity -26 dBm (50 Gb/s NRZ) and -16 dBm (100 Gb/s PAM-4), 3.8 pJ/b, 6.4 ns settling and 9.6-10.9 ns locking (p.3-4) are electronic-receiver or link results with no component class.

## lit:matsumoto2023a: 2 components, 13 metrics

- `selector_32x1_filter` (switch_fabric.other): packaged 32 x 1 selector with tunable filter, 8 metrics.
- `mzi_element_eo` (switch_fabric.other): single element switch, 5 metrics.
- Not entered:
  - 1 dB loss per electro-optic asymmetric MZI (p.2, ref. 13) and the filter bandwidth formula 4400/2^k GHz with the Fig. 2 top axis (ref. 12): cited.
  - Calculated switching times for 2 to 7 filter stages (Fig. 2, up to 13 ns): designs not built.
  - -15 dB crosstalk (p.3): emulated with an external signal copy.
  - About 5 dB possible loss improvement (p.3): projection.
  - Silicon ring filter TF2 (ref. 18), EDFA powers, BER and Q values: cited part or system results.
  - Doping about 1e20 cm-3: no parameter, in the notes.
  - Polarization splitter-rotators, directional couplers, filter: no value of their own.

## Judgment calls

1. ohashi2009: the two uncited PLZT modulator power figures (p.8) are left out, as explained above.
2. hu2021f: the LiNbO3 switch values are left out as setup equipment; vendor and model are not named.
3. matsumoto2023a: platform left empty. The Si rib cross-section is given, SOI is never stated; `soi_rib` is the likely value if the auditor accepts it, as merged konoike2022 states SOI for the same cross-section.
4. matsumoto2023a: fab AIST from the first-person fabrication statement (p.1, p.2) and a single affiliation; no clean room is named, so no facility.
5. matsumoto2023a: class `switch_fabric.other` for the 32 x 1 tree, as li2019a, martin2018 and rogers2021; nakamura2016 and the OFC 2026 1x8 switch use `mzi_mesh`.
6. matsumoto2023a: the 55 ns switching time comes from the received Q-factor, not optical power. Kept in `rise_time_us` because the paper presents it as the switching speed of the fabricated switch; the condition says how it was obtained.
7. matsumoto2023a: 1530-1565 nm for loss and PDL is inferred; the paper prints only "35 nm wavelength range".
8. matsumoto2023a: 8 ns is printed "for 90% power level transition", so it is not labelled 10-90 %.

## Missing organizations

None. AIST is in the registry.

## Registry gaps

- Receiver sensitivity: -26 / -16 dBm (cai2026a p.3 Fig. 7). Already reported as a gap in earlier batches; an electronic receiver also has no component class.
