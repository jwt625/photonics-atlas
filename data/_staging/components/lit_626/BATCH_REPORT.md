# lit_626 batch report (2026-12-14)

Papers: liao2025, zali2022, xie2018b, zheng2025. Total 10 components, 137 metric rows, 0 attributes (no modulator rows). Page-1 titles match the source rows. `merge_component_staging.py --dry-run`: 0 errors.

| paper | components | metrics |
|---|---|---|
| liao2025 | 0 | 0 |
| zali2022 | 6 | 68 |
| xie2018b | 4 | 69 |
| zheng2025 | 0 | 0 |

## liao2025 (0 rows)

Networking paper (MixNet). No own photonic component.
- Table 2 (p.3) port counts and switching delays of commercial optical circuit switches: cited or vendor values.
- Own measurement on the purchased Polatis switch (32 x 32 in the testbed): control-to-completion reconfiguration time, mean 41.44 / 42.44 / 46.75 ms for 1 / 4 / 16 port pairs, 99th percentile about 60 / 62 / 68 ms (p.18-19, Fig. 21). Not entered, for two reasons: the switch is a piezo-actuated free-space unit, not a lithographic MEMS / LCoS chip (D411 / D424), and the number includes the TL1-over-Ethernet command path, so it is not an optical rise time. No loss or crosstalk is reported.
- NIC / transceiver activation 5.67 s mean (p.19): network equipment.

## zali2022

Simulation-only paper; all rows `row_kind: design`, performance basis `simulated`. SOA rows 300 / 700 / 1100 um (2 um ridge), 1100 um with 1 um and 3 um ridge, and the active-passive butt joint (`waveguide_platform.transition`).

Judgment calls:
- Width variants (1 and 3 um) are separate rows; the +/- tolerance study on the 300 um device stays on that row as ranges with the varied dimension in `condition`.
- Text and figure disagree in several places. Moderate disagreements: printed value kept, figure reading in the notes (gain 11.6 dB at 60 mA, 7.05 dB and 20 dB at 6 kA/cm2, PDG 2.5 dB at 60 mA, PDG 3.78 dB at the peak, TM saturation power 12 dBm at 3 um).
- Not entered because text and figure conflict strongly: noise figure versus input power for all lengths (text 9.4 / 9.15 / 8.3 dB at -20 dBm and 12.5 / 15.2 / 14.5 dB at +10 dBm for 300 / 700 / 1100 um at 10 kA/cm2, p.7; Fig. 5 reads about 5.8 / 6.0 / 5.5 and 8.0 / 10.1 / 10.9 dB); 700 um noise figure spectrum (text 6.8 to 5.5 dB, Fig. 3(d) about 10.3 to 8.8 dB); 1100 um maximum PDG < 3.6 dB (Fig. 3(f) about 3.8 dB), PDG 0.5 dB at -5 dBm (Fig. 5(f) 0.8-1.2 dB), NF 5.9 dB at 1280 nm (Fig. 3(f) about 5.5 dB). The auditor may prefer printed values with a conflict note (D417).
- Saturation power of the nominal 1100 um device (10.7 / 9.7 dBm TE / TM) and of the 300 um device (6.85 dBm) are curve readings, basis `simulated` (D454). Compression level not stated in the paper.
- Confinement factors (26.4 / 21.8 %) repeated on the three 2 um SOA rows: same cross-section; wavelength not stated, O band inferred.
- Reflection coefficients 1.3e-5 / 1.23e-5 converted to 48.86 / 49.1 dB, basis `simulated` (D1186).

Not entered: 11.45 dB gain at 10 kA/cm2 (same operating point as 11.6 dB, in the notes); 1.5 and 2.5 um widths (Fig. 6 markers only); Table II "This work" line (rounded, length and bias not stated); other Table II lines, butt-joint loss < 0.2 dB, reflection < 9e-5 and passive loss < 2 dB/cm (earlier work); material gain curves; A / Gamma ratios.

Orgs: fab empty. SMART Photonics (registered) is named only as a process that could make the design (p.3). No facility.

Registry gaps:
- Transparency current of an SOA: 20 / 50 / 70 mA at 1280 nm (p.5). Proposed `transparency_current_ma` (amplifier, laser): bias current at zero net gain, wavelength and length in condition.
- SCH layer thickness 155 nm (Table I) has no amplifier parameter; kept in `core_material`.

## xie2018b

Rows: four 1x4 splitters (1:1:1:1, 2:2:1:1, 2:2:2:1, 4:3:2:1), `splitter.other` as the same group's xie2020 and liu2021d.

Judgment calls:
- `excess_loss_db` from the printed total transmission: measured 77 / 73 / 75 / 71 % (`derived`), simulated 83 / 82 / 82 / 80 % (`simulated`). No wavelength is printed with either; the measured and simulated bands are used as inferred ranges. Upper end of the measured band: 1975 nm (abstract) used, 1980 nm on p.6.
- Per-port shares at 1950 nm from the Fig. 5 ratios (pixel calibration, about +/-1 point), `extracted_from_figure` with the formula in the notes. Port 4 is the reference (ratio 1).
- The hole patterns of Fig. 1(b) / 1(c) are swapped against the SEM images of Fig. 4(b) / 4(c) with identical captions; noted on both rows. No stored value depends on it.
- 136 nm mean hole diameter is printed once for all devices and repeated on the four rows.
- Pixel pitch 200 nm = 3.6 um / 18 (`derived`, not printed).

Not entered: simulated ratio spectra (Fig. 2, curves only), hole-diameter error curves (Fig. 3, the paper's own error definition), grating couplers (no loss given), access waveguide widths (not stated).

Orgs: fab empty; passive fabrication sentence (p.5), authors at Harbin Institute of Technology (Shenzhen) and Shanghai Jiao Tong University, "our clean room" (p.3) without an owner. SOITEC is the wafer supplier (notes). Auditor: confirm that "our clean room" is not enough for a fab org.

Registry gaps: none.

## zheng2025 (0 rows)

Receiver equalizer method for 50 GBaud PAM4 links through an optical circuit switch. The Mach-Zehnder modulators, lasers, photodetector and switch are setup parts with no maker, type or device value given. TDECQ 2.7 / 1.7 dB (p.2) belongs to the whole transmitters, the 1 us switching interval and 11.4 ns packet gap are test settings. Equalizer convergence and power (0.26 / 0.14 W per lane, p.3) are DSP figures.

## Missing organizations

None.
