# lit_592 batch report

Papers: govdeli2024, zhang2023l, spott2016, srinivasan2020b. verified_on 2026-12-12. Validation:
`merge_component_staging.py data/_staging/components/lit_592 --dry-run` -> +11 components, +165 metrics, +21 attributes,
0 errors. The five duplicate-value warnings in that run belong to other batches. Page-1 titles match the source rows.
Generator script: scratchpad `lit_592/build.py`.

| paper | components | metric rows | attributes |
|---|---|---|---|
| govdeli2024 | 4 | 69 | 0 |
| zhang2023l | 1 | 33 | 0 |
| spott2016 | 2 | 28 | 0 |
| srinivasan2020b | 4 | 35 | 21 |

## govdeli2024 (Optics Express 2025, visible MEMS MZI switch)

Components: `mems_mzi_switch` (switch_fabric.mems, single 1x2 MZI element, following the merged MEMS switch-cell
precedent, e.g. nagai2018 1x2), `mems_cantilever_ps` (phase_shifter.mems, same physical device, cross-noted per D396),
`mmi_2x2` (splitter.mmi, simulated values only, fabricated row per D80e), `sin_bend_r50` (waveguide_platform.bend,
simulated only). All platform `sin`, fab `org_amf` ("fabricated on a 200-mm diameter SOI wafer at Advanced Micro Foundry
(AMF)", p.6), process_name "Gen-2 VIS Si photonics platform" (as printed). No facility.

- Switch: Table 1 (p.8) ER and IL for both outputs at 8 wavelengths, 526-550 nm (32 rows; IL de_embedded with a
  reference waveguide, p.7); IL about 9 dB at 630 nm (scope unspecified: normalization not restated); rise 5 us, fall 28 us;
  static power 0.5 nW (mean of 5) and dynamic < 70 uW (unit converted, derived); n_inputs / n_outputs; footprint
  915 x 766 um2 (this-work row of Table 2, derived); arm waveguide length, routing width, SiN thickness.
- Phase shifter: simulated max phase shift 2.49 pi, measured about 0.3 pi at 488 nm, simulated 115 kHz first mechanical
  resonance, simulated rise / fall < 10 us, capacitance < 580 fF (3 structures), author_estimate loss about 0.9 dB (rests
  on a cited 3 dB/cm waveguide loss), simulated interface scattering 0.04 dB, simulated 1.32 um off-state air gap,
  geometry.
- 2x2 MMI: simulated split ranges 51-53 % (Port-1) and 38-47 % (Port-2) over 520-560 nm, MMI-limited max ER 13 dB at
  540 nm and 11-17 dB over the band.
- Not entered: combined 1x2 + 2x2 MMI excess loss (0.4-1 dB, 0.6 dB at 540 nm; two components); modulation depth %
  (no parameter; ER entered instead); switching voltage 60 V (not stated as a pi-shift voltage); MZI FSR about 10 nm and
  8 um arm mismatch (no switch_fabric parameter); simulated -44 dB coupling between folded waveguides (no phase_shifter
  crosstalk parameter; in notes); 0.12 / 0.68 dB scattering for thinner-SiO2 variants (not fabricated designs);
  Table 2 rows of other works (comparison table).
- Judgment calls: Fig. 1(b)-(e) and Fig. 3(a)-(c) are captioned as adapted from the authors' conference abstract (ref. 36).
  Per D259a / D408 no value is taken from those panels; the 540 nm ER / IL come from Table 1 (spectra of Fig. 3(d), not
  adapted), which the abstract repeats. The paper is a journal extension, other values kept (D408).
  ER entered per output and wavelength from Table 1 only; the "7.2 to 7.3 dB" text sentence (p.6, tied to Fig. 3(c))
  is covered by the Table 1 540 nm rows.
- Missing orgs: none.

## zhang2023l (Optics Express 2023, double-layer polymer waveguides; garbled_text_layer)

Garbled pages 4, 6, 8, 11 hold only figure-text garbage; all values come from clean passages and were checked on the
page 11 render (Table 3, Fig. 11(b) fit equations).

Component: `double_layer_wg` (waveguide_platform.straight, platform `polymer`), one row for the double-layer array; the
upper and lower layers share one design (20 x 20 um), so the layer is a metric condition. Fab empty (passive voice,
no org; authors all at Shanghai University). No facility.

- Rows: propagation loss per layer at 850 / 1310 nm (cut-back, 4 rows); cut-back intercepts per layer and wavelength as
  fiber_to_fiber coupling loss excluding propagation (4 rows, printed fit equations of Fig. 11(b), basis measured);
  12-channel IL lowest / mean / std at both wavelengths (6 rows, fiber_to_fiber); interlayer crosstalk > 52 / > 60 dB,
  inter-channel > 36 / > 40 dB, plus the 12.5 um-displacement (> 35 dB) and 50 um-shift (> 30 dB) values (one row each,
  value stated once for both wavelengths); simulated interlayer crosstalk 32 dB (d 24 um, sigma 0) and the > 30 dB design
  criterion (sigma < 80 nm); design and profiler-measured core sizes, interlayer distance (gap_nm), cladding thicknesses,
  length (unit conversions derived).
- Not entered: process-optimization values (0.24 dB/cm at 10 s plasma, Fig. 8; 1-cm IL 0.76 / 0.38 dB, Fig. 9): the
  test-sample layer / structure is not identified (D159). AFM roughness (1.31 / 4.82 nm top, 25.69 / 33.22 nm sidewall):
  statistic (rms vs average) not stated, so not entered under the rms-only roughness parameters. Simulated TL values for
  other core sizes (10 x 10, 50 x 50) and Table 1 minimal interlayer distances (design studies of other sizes; no
  parameter). Manufacturer refractive indices (vendor values).
- Missing orgs: none.

## spott2016 (Optica 2016, QCL on silicon)

Components: `qcl_device_a`, `qcl_device_b` (laser.heterogeneous, platform `other`, hybrid Si-QCL on SONOI in
core_material). Different designs (Si waveguide 1 vs 1.5 um, taper 20 vs 45 um), so two rows. Fab empty: no
fabrication statement names an org; authors at UCSB, NRL and U. Wisconsin. QCL material grown at U. Wisconsin and NOI
wafers bought from Rogue Valley Semiconductor are material supply (notes). No facility.

- A: threshold 388 mA, max single-facet power 17 mW, slope 150 mW/A, J_th about 1.6 kA/cm2, simulated confinement
  about 76 % (active core) and < 4 % (n-InP contact), T0 175 K (10-60 C fit), lasing at 60 C (max_operating_temperature
  ge, highest measured temperature), after AR coating 466 mA and 89 mW/A (condition), geometry.
- B: threshold 387 mA, 31 mW, 170 mW/A, WPE 0.35 %, peak wavelength 4.82 um, J_th about 1.6 kA/cm2, confinement about
  73 % / < 4 %, geometry.
- Not entered: T1 = 87 K (registry gap, below); simulated effective indices 2.97 / 3.17 (effective_index not allowed for
  laser); III-V taper lengths 20 / 45 um and 500 nm taper tip (taper_length_um / tip_width_nm not allowed for laser;
  in notes and condition text); SiO2-absorption contribution < 1.0 dB/cm in the passive waveguide (rests on a cited
  200 dB/cm); n-InP sheet resistance 60-70 ohm/sq and < 0.1 ohm lateral series contribution (layer values, not device
  series resistance); far-field profiles (no printed divergence).
- Judgment call: Device A slope is 150 mW/A in Sec. 4 and 153 mW/A in the AR comparison; the Sec. 4 value is entered,
  153 in the device notes and the after-AR row note.
- Missing orgs: none.

## srinivasan2020b (ECOC 2020, heterogeneous SISCAP microring modulator)

Components: `mrm_r10`, `mrm_r20`, `mrm_r25` (modulator.ring, platform `soi_rib`: the paper says the mode is mainly in
the Si rib; GaAs layer in core_material), `grating_coupler` (fiber_chip_coupler.grating, `soi`, about 6 dB per coupler).
Attributes per modulator: eo_material other (n-GaAs / p-Si SISCAP), eo_effect plasma_dispersion, integration
wafer_bonded_iii_v, temperature_class room, substrate, modulation_format, driver. Fab empty: passive voice only, no org
named (authors all at HPE). No facility.

- Rows: r10 10 Gb/s eye ER 5.5 dB at 2 Vpp, 16 Gb/s ER 3 dB, 20 Gb/s ER > 7 dB at 3.5 Vpp; r20 / r25 20 Gb/s ER > 7 dB
  at 3.5 Vpp; data_rate_gbps and drive_vpp_v per result; geometry (radius, 500 nm width, 200 nm gap, about 170 nm etch,
  300 nm Si, 2 um BOX, 150 nm n-GaAs as eo_film_thickness_nm). Wavelength: band o_band inferred (device stated as an
  O-band modulator).
- Not entered (D159, device not identified): 28 Gb/s pre-distorted eye at 2.5 Vpp (Fig. 6; abstract), photon-lifetime
  bandwidths 22-30 GHz across the three devices, Fig. 3 dc-bias spectra (resonance near 1319 nm, about 16 dB dip at 0 V).
  Bus width 500 nm: bus_width_nm is not allowed for modulator (in condition / notes). Electrode type and drive not
  stated (attributes omitted).
- Judgment call: the 16 Gb/s 3 dB ER is entered on the 10 um ring because the sentence continues the Fig. 4 device.
- Missing orgs: none.

## Registry gaps

| value | locator | proposed parameter |
|---|---|---|
| T1 = 87 K (spott2016 Device A, fit of slope efficiency vs temperature) | p.4 Sec. 4 | `characteristic_temperature_slope_k` (laser): characteristic temperature T1 of the slope efficiency, temperature range in condition |
| Modulation depth 43-73 % per output and wavelength (govdeli2024 switch) | p.8 Table 1 | none proposed: ER of the same states is entered; depth = (Pon - Poff) / mean power |
| Effective index 2.97 / 3.17 (spott2016, simulated) | p.2 Sec. 2 | widen `effective_index` to laser |
| III-V taper length 20 / 45 um (spott2016) | p.2 Sec. 2 | widen `taper_length_um` to laser |
| MZI FSR about 10 nm and 8 um arm mismatch (govdeli2024 switch) | p.3 Sec. 2; p.12 Appendix | widen `fsr_nm` / `arm_length_increment_um` to switch_fabric |
| Bus width 500 nm (srinivasan2020b rings) | p.2 | widen `bus_width_nm` to modulator |
