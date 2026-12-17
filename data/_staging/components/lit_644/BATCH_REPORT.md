# lit_644 batch report

Date 2026-12-16. Papers: ramirez2019, kwong2014a, felipe2014, plant2005, zhang2009a. Total 16 components, 127 metric rows, 0 attribute rows. Page-1 title checked for each paper. Dry-run merge: 0 errors.

## lit:ramirez2019: 1 component, 1 metric

- Invited overview. Entered: 30 GHz photodiode bandwidth of "a new set of devices" (p.7 Sec. IV-B), the only device value given without a link to an earlier paper.
- Not entered (D259 / D408 / D789; each device section points to the authors' own paper):
  - Tunable laser > 90 nm, 9 mW, taper transmission 95 % (p.4, ref. [43]); fast tunable laser 2 mW, 45 nm, < 2 ns (p.4, [47]).
  - Tapered DFB > 45 dB, 15 GHz, 25 Gb/s (p.5, [50]); high-Q DFB < 60 mA, 1.8 mW, 128 kHz and its 3.8 MHz reference (p.5-6, [51]).
  - O-band transmitter with EAM 5 dB / 18 GHz / 15 dB (p.6, [53]); coherent receiver 0.1 A/W, PD 0.9 A/W, LO 45 nm and 150 kHz (p.7, [58]).
  - Ring heaters 150 / 100 mW (p.9, [72]); micro thermoelectric cooler COP 0.25 (p.8-9, [70]); ONU module (p.8, [67]); regrown quantum wells (p.3, [34], material result).
  - Si MZM package with 2D grating coupler (p.9-10 Sec. V-B): developed for this work, but no optical or RF value.

## lit:kwong2014a: 5 components, 43 metrics

- `corrugated_emitter`, `opa_16_phc`, `swg_input_gc`, `mmi_tree_1x16`, `si_waveguide`.
- Not entered: array without photonic crystal (Fig. 6(a), no number); photonic-crystal transmission (Fig. 3(b), simulated plane wave, no number; band gap in the note); comparison values of refs. [1], [2].

## lit:felipe2014: 6 components, 40 metrics

- `ecl_shallow_trench`, `ecl_deep_trench`, `ecl_module`, `ecl_tm`, `hwp_rotator`, `inp_polymer_butt`.
- Not entered: filter tuning efficiency 0.43 nm/mW ([13]); > 50 nm tuning ([8], [12]); linewidth < 300 kHz (p.4, "such external cavity lasers can reach", no device); thermo-optic coefficient -1.1e-4 /K (material property); millisecond tuning time (no value).

## lit:plant2005: 4 components, 43 metrics

- Two SCOWL structures and their butt coupling to SMF-28. This is the source of the 55 % value left out of juodawlkis2011.
- Not entered: > 80 % butt coupling of the 1.3 um SCOWL ([5]); other lasers of refs. [1]-[4], [6], [7].

## lit:zhang2009a: 0 components

Receiver-algorithm paper (decision-aided maximum-likelihood phase estimation). Monte Carlo and analytic linewidth tolerances only (4.4 MHz / 400 / 88 / 250 kHz per laser for QPSK / 8-PSK / 16-PSK / 16-QAM at 40 Gb/s, p.3 Table I): requirements of the algorithm, not laser linewidths. No device.

## Judgment calls for the auditor

1. ramirez2019 photodiode kept on one uncited sentence, bias and size not stated. Dropping it leaves the paper with 0 rows.
2. kwong2014a steering range 15 deg entered as printed; Fig. 5(b) spans about 17 deg (26.8 to 9.6 deg). In the note.
3. kwong2014a loss-budget terms (3 dB splitter, 5 dB/cm, 3.5 dB output grating) and the 14.4 dB sum `author_estimate`, origin not stated. Splitter 3 dB kept as a `device_total` of the four-level tree (yoon2023 precedent), not divided by four.
4. felipe2014 fab HHI rests on staff thanks ("TZL team at HHI ... device fabrication") with all authors at HHI and the HHI logo on the chip: borderline fab kept with a note (D84b, D463).
5. felipe2014 module output power (about 6 dBm) read from the stress-test plots; power calibration not described. The 20 nm tuning of the modules is an operating point.
6. plant2005 internal loss and quantum efficiency come from pulsed, uncoated devices of 0.3-1.2 cm but sit on the 1 cm laser rows (same structure, 1 cm within the series); alternative is a separate cavity-length series row.
7. plant2005 wavelength 1500 nm is the nominal 1.5 um and flagged inferred (photoluminescence peak 1.53 um). Mode axes (vertical / lateral) assigned from the near-field images.
8. plant2005 ridge dimensions `design_target` / `derived`: printed to 0.01 um, but the paper does not say they were measured.

## Missing orgs

None for the entered rows. Fab left empty for kwong2014a, plant2005 and ramirez2019 (no fabrication statement naming an org). ChemOptics Inc. (felipe2014 p.2, polymer supplier) is a material supplier, note only.

## Registry gaps

- Wavelength and power stability of a laser in a constant-operation test: < 0.8 nm and < 0.5 dB over > 2000 h at 45 C (felipe2014 p.3 Sec. III). Proposal: `aging_wavelength_drift_nm` and `aging_power_change_db`, with duration, temperature and number of devices in the condition. In the component note.
- Photonic band gap range 1300-1800 nm (kwong2014a p.2): no stop-band parameter for `free_space_emitter`; in the note.
