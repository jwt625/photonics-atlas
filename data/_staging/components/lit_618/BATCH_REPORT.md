# lit_618 batch report

Distilled 2026-12-14. Papers: lit:buscaino2020, lit:mi2009, lit:srinivasan2015, lit:lu2020b. Totals: 8 components, 75 metrics, 0 attributes (no modulator rows).
Validation: `merge_component_staging.py data/_staging/components/lit_618 --dry-run`: 0 errors.
Page-1 titles checked: all four cached texts are the listed papers. lu2020b is arXiv v1 (2020-03-26) of the Optica paper; the journal version was not read.

## lit:buscaino2020 (JLT): 0 components, 0 metrics

Link-budget and reliability model of co-packaged interfaces; no device is designed, built or measured.

- Tables II-VI (laser, SOA, passive component, transceiver and reliability parameters, p.5-6 and p.8): every row carries a reference number, so all are cited inputs.
- Other inputs are stated assumptions: multi-wavelength source at 2 % wall-plug efficiency and 50 / 30 mW (p.5), modulator loss 3 / 6 dB and extinction ratio 10 dB, photodetector 1 A/W (p.7).
- Fig. 2 outputs (external laser about 125 mW, integrated laser about 75 mW, SOA gain curves, p.5) are calculated from those cited parameters for generic sources, not for a physical design.
- Table VII and Figs. 4-7 are system link budgets (8.4 dB for 4-PAM, 33.1 dB for DP-16-QAM at 51.2 Tb/s), not component values.

## lit:mi2009 (Proc. IEEE, invited review): 0 components, 0 metrics

The paper calls itself a review of the authors' recent work, and the device sections and data figures point to their own earlier papers. The values are therefore restated, not new (same handling as heck2010 and tsuchizawa2005). Not entered:

| Device | Values | Locator | Earlier paper |
|---|---|---|---|
| Quantum dot laser on Si | Jth 900 A/cm2, about 1500 A/cm2 without the dot filter; T0 103 K undoped (5-95 C), 278 K p-doped (5-85 C) | p.5, Fig. 5 | [35], [36] |
| Quantum dot laser on Si | output power 150 mW | p.5 | [56] |
| Laser + electroabsorption modulator | coupling slightly above 20 %, groove 5.25 um, facet reflectivity 28 % and 3 % (coated), modulation depth 45 % at 3 V and 100 % at 5 V reverse bias | p.6, Figs. 6-7 | [40] |
| Laser + a-Si:H waveguide | coupling 22 %, groove 3.20 um, waveguide loss 10 dB/cm at 1.02 um | p.7, Figs. 8-9 | [49] |
| Laser / LED + crystalline Si membrane waveguide | no performance value; laser characterization "in progress" | p.8-9, Figs. 10-11 | [46], [59]-[61] |

None of [35], [36], [40], [49] was found in the source registry by title search; they are the papers to queue for these values.

## lit:srinivasan2015 (IEEE Photonics Journal): 4 components, 39 metrics

- `crr_mirror_laser` laser.tunable (16): threshold 56 mA, > 15 mW, 29 nm tuning, SMSR > 40 dB, linewidth 160 kHz, 106 pm/K, lases up to 65 C, 8 GHz mode spacing, geometry.
- `crr_mirror_471um`, `crr_mirror_513um` resonator.coupled_rings (11 each): 91 / 103 mW per FSR, design couplers, ring and heater geometry.
- `soa_gain` amplifier.soa (1): peak net modal gain about 9 cm-1 = 39 dB/cm, read off Fig. 3(d).
- Not entered:
  - Static current tuning -330 MHz/mA (p.7): the pm/mA parameter excludes converted GHz/mA values. Kept in the notes.
  - Simulated interstitial peak suppression > 12 dB (p.4), effective cavity length about 3x (p.7), A / B / F factors (Fig. 9): no parameter.
  - Simulated mirror peaks in Fig. 3(b)-(c): no printed value, and the 5 dB/cm loss behind them is an assumed input.
  - SEM labels 402 nm / 384 nm (Fig. 2(a)): the paper does not say which mirror was imaged. Kept in the notes.
  - SOA length: 1.1 mm in the text, 1 mm in the Fig. 3 caption.
  - Heater resistance 1 kohm/mm (p.3): per length, and the parameter is not allowed on resonators.
- Fab / facility: none named. The SEM images carry a "UCSB" label (p.4), which is not a fabrication statement.

## lit:lu2020b (arXiv v1 of the Optica paper): 4 components, 36 metrics

- `ring_rw826` resonator.ring (7): Q0 1.67e6 at 777.7 nm, Q0 range 1e6-2e6, loaded Q about 1e6, FSR about 0.9 THz, geometry.
- `opo_rw826` frequency_converter.other (15): signal and idler at four pump points (568.4 / 1181 nm widest), threshold < 30 mW, sweep and power-tuning ranges, geometry.
- `opo_rw824_830` frequency_converter.other (10): population row for six devices; yellow, orange and red spectra, coverage, geometry.
- `opo_design_rw825` frequency_converter.other, design (4): simulated signal / idler at a 384 THz pump, geometry.
- Not entered:
  - Spans and shifts in THz (273.7 THz widest; 123 / 113 THz): no frequency-span parameter. Spans are in the conditions; ranges are converted through the wavelengths.
  - Dropped pump powers 4 / 8 / 22 / 37 mW and 42 mW in the waveguide: operating points, in conditions and notes.
  - Points in Figs. 3(b), 4(a) and 5 beyond the labelled ones, and the doublet splitting in Fig. 3(a) (not printed).
  - Other works in Fig. 1(c): cited.
- Fab / facility: none named; the acknowledgment lists funding only. Authors are at NIST and University of Maryland.

## Judgment calls for the auditor

1. mi2009 at 0 rows. The closest call is the 10 dB/cm a-Si:H loss (p.7), whose sentence has no citation, but the device and its figures are from [49].
2. srinivasan2015 output power: text > 15 mW (p.3, p.9) against about 14 mW at the Fig. 5 maximum (20 C, both outputs). Both are entered, with the conflict in the notes.
3. srinivasan2015 fab left empty. "We rely on the DUV lithography system" (p.4) is the only first-person wording; all authors are at UC Santa Barbara.
4. srinivasan2015 mirrors as `resonator.coupled_rings`, not `reflector.other`: the only measured value (heater power per FSR) is not allowed on reflectors. Couplings are `simulated` (chosen from the computed map, Fig. 4(d)).
5. srinivasan2015 linewidth: the paper does not say whether 160 kHz is the beat width or half of it. Entered as printed.
6. lu2020b threshold < 30 mW (p.6) is `author_estimate`: neither the power reference nor the on-chip calibration is described, and the octave spectrum itself was taken at about 37 mW dropped.
7. lu2020b idler at the 391.1 THz pump: p.3 prints 254.1 THz (1140 nm), Fig. 3(c) and p.5 give 263.1 THz. 1140 nm matches 263.1 THz and is the entered value.
8. lu2020b printed wavelengths differ from c / f by up to about 1 nm. Printed values are kept, with c / f in the notes.

## Registry gaps

- `radius_um` is not allowed for frequency_converter: lu2020b R = 25 um (p.3) is in the labels and on the resonator row.
- Signal-idler span of a parametric oscillator (THz): lu2020b 273.7 THz (p.4). Proposed `opo_span_thz`: signal minus idler frequency at the stated pump.
- Static laser current tuning in GHz/mA: srinivasan2015 -0.33 GHz/mA (p.7). Proposed `static_tuning_ghz_per_ma`: static lasing-frequency shift per mA of drive current, sign as printed.
- `tuning_power_mw` is not allowed for reflector: srinivasan2015 91 / 103 mW per FSR (p.6).
