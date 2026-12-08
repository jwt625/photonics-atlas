# lit_506 batch report

Papers: lit:lee2015, lit:rohit2012, lit:lee2007, lit:liu2019g, lit:narasimha2007. verified_on 2026-12-07. Totals:
32 components, 131 metric rows, 6 attribute rows. `merge_component_staging.py data/_staging/components/lit_506
--dry-run`: 0 errors (the 3 duplicate warnings are on merged rows of other papers).

Page-1 titles match the source rows for all five: lee2015 "Silicon Photonic Switch Fabrics in Computer Communications
Systems" (JLT 33(4) 2015, invited); rohit2012 "Monolithic Nanosecond-Reconfigurable 4 x 4 Space and Wavelength
Selective Cross-Connect" (JLT 30(17) 2012; the registry title only carries the inline-math "4$\,\times\,$4"); lee2007
"Temperature Dependence of Silicon Nanophotonic Ring Resonator With a Polymeric Overlayer" (JLT 25(8) 2007); liu2019g
"Silicon Multimode Waveguide Grating Filter at 2 um" (JLT 37(10) 2019); narasimha2007 "A Fully Integrated 4x10Gb/s
DWDM Optoelectronic Transceiver in a standard 0.13um CMOS SOI" (ISSCC 2007, paper 2.1). No correction or erratum.
The institutional stamp line on each page was ignored. Tables and figure values were read from the page renders
(rohit2012 p.4-5, lee2007 p.2 and p.4-6, liu2019g p.4-5, narasimha2007 p.1-2); the narasimha2007 text layer is
interleaved and partly garbled in the interleaver paragraph, so that paragraph was read from the p.1 render.

## lit:lee2015 (2 components / 6 metrics)

Invited review by the IBM group. All measured hardware values in it are the authors' earlier results (ref. [30]:
"Results originally published in [30]") and are not entered. Only the paper's own new simulations are entered, as two
design rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_lee2015_mz_switch_single_ended_design | switch_fabric.other (design) | crosstalk ~20 dB (Eq. 1), IL 0.9 dB (T11 ON), phase shifter 250 um |
| cmp_lit_lee2015_mz_switch_push_pull_design | switch_fabric.other (design) | crosstalk ~27 dB, IL 0.4 dB (both states), phase shifter 250 um |

Not entered:
- Sec. II own earlier results (ref. [30]): reconfiguration < 5 ns / < 10 ns, footprint ~0.02 mm2, power < 2 mW,
  crosstalk < -15 dB over 75 nm and -18 dB at 1520 nm (Fig. 2), driver / logic areas 0.015 / 0.007 mm2, 4x4 fabric
  < 50 mW total.
- Link-budget assumptions (MZ 1.5 dB, crossing 0.1 dB, fiber transition 1.5 dB, mux 1 dB, SOA 15 dB net gain),
  footprint projections (6.4 mm2, 45 mm2, 10.4 mm2), receiver sensitivities (refs. [37], [38]), SOA cascade results
  (refs. [44]-[46]), Fig. 6 eye-width statistics (link model, not a device), Fig. 8 topology counts.
- T12 OFF loss in the single-ended case: "no loss in our idealized scenario" (0 dB, idealized), not entered.
- Carrier densities and free-carrier absorption (23 / 10 cm-1) are model inputs: in component notes only.

Judgment calls: platform left empty (the simulated switch is silicon with a p-i-n phase shifter, but no wafer stack is
stated); single-ended and push-pull drives are separate design rows because the push-pull design has a phase shifter
in each arm and a fixed pi/2 extra path (different physical design, not an operating point).

## lit:rohit2012 (9 components / 50 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_rohit2012_xconnect_4x4 | switch_fabric.other | 4 in / 4 out / 4 wavelengths; net on-chip loss at transparency 23.7 dB mean (sigma 2.0, 36 paths, chip 2), predicted 21.8-23.7 dB; on-state 9.4 dB mean (sigma 5.8, 12 paths, chip 1), best 2.8 dB (chip 1) / 4.1 dB (chip 2); rise time < 2 ns; 12 pJ/bit; footprint 4.2 x 3.6 mm |
| cmp_lit_rohit2012_awg_4x4_cyclic | wdm.awg | spacing 400 GHz mean (sigma 75 / 26 GHz, chips 1 / 2, n 27 / 66), 3-dB width 183 / 180 GHz (sigma 38 / 10), design 400 GHz / 3.2 nm / 180 GHz, ADS peak loss 4.0 dB, 4x4, 1.5 um deep-etched width |
| cmp_lit_rohit2012_fiber_facet | fiber_chip_coupler.edge | 7.5 dB per fiber (estimated), 250 um pitch |
| cmp_lit_rohit2012_passive_wg | waveguide_platform.straight | 3.5 dB/cm ("test chips give") |
| cmp_lit_rohit2012_mmi_1x2 | splitter.mmi | simulated excess 0.49 dB (3.5 dB printed incl. split), 6.5 x 46.5 um |
| cmp_lit_rohit2012_mmi_1x1_mode_filter | mode_converter.other | simulated IL 0.5 dB |
| cmp_lit_rohit2012_crossing | crossing.other | simulated 0.20 dB; photocurrent-based 0.25 dB mean, sigma 0.48 dB; 2 um, 90 deg |
| cmp_lit_rohit2012_soa_gate_bss | amplifier.soa | gain 18 dB, extinction 40 dB (both estimated), 750 um |
| cmp_lit_rohit2012_soa_gate_wss | amplifier.soa | gain 5 dB, extinction 18 dB, 140 um, series resistance 20.5 ohm, diode voltage 0.75 V |

Not entered:
- Table I (architecture comparison of other works, refs. [5]-[21]).
- Predicted on-state circuit range "1.2 dB gain to 0.7 dB loss" (would need a negative loss).
- Waveguide loss "2.8 to 3.5 dB total" per path (budget term).
- Power penalties (< 1 dB multipath, 0.7 / 0.8 / negative penalty per channel, 0.1 dB downstream, < 1 dB upstream),
  10 Gb/s routing, BER curves: link-level results; switch_fabric has no data-rate parameter.
- Transparency current density 1.0 kA/cm2 (sigma 0.5) and gain saturation near 5 kA/cm2 (registry gap below).
- Deep-etched minimum bend radius 100 um and mode-matching tapers: geometry only, no own performance value.
- Discussion values: extra fan-out loss "2 x 3.5 x n dB" (projection), crosstalk "of order ... dB" (cited, refs.
  [33], [36], [37]).

Judgment calls:
- Fab = org_jeppix on every row: the paper says the circuit was realized in the JePPIX multi-project wafer program and
  acknowledges JePPIX "for the fabrication" (MPW platform as fab org); the processing foundry is not named.
- Net on-chip losses are author_estimate (they rest on the estimated 15 dB total fiber-chip coupling loss, itself from
  an assumed ideal photodetection); scope de_embedded.
- Chips 1 and 2 are the same design: one row per component, chip in condition.
- SOA gates are amplifier.soa rows (gain, extinction, resistance) like the merged alboresmejia2010 precedent; the
  rise time and the energy per bit are on the cross-connect row (switch_fabric parameters).
- SOA gain / extinction "estimated by comparing circuit level losses": derived (arithmetic on own measured losses).
- Crossing 0.25 dB from photocurrent differences: derived, method indirect.
- AWG / circuit loss wavelengths: band c_band with the Fig. 4 axis range 1542.4-1568 nm, wavelength_inferred.

## lit:lee2007 (7 components / 26 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_lee2007_ring_500x220 | resonator.ring | drift TE ~70 / TM ~5 pm/K (2 chips), simulated TE +101 / TM -6 pm/K (Table I), 500 x 220 nm, BOX 3 um, gap 190 nm, Lc 16.5 um, min bend 6 um |
| cmp_lit_lee2007_ring_l60 | resonator.ring | drift TE -10 / TM -40 pm/K (Fig. 8 labels), widths 500 / 250 nm |
| cmp_lit_lee2007_si_wg_500x220 | waveguide_platform.straight | TE 28 / TM 19 dB/cm (printed 2.8 / 1.9 dB/mm) |
| cmp_lit_lee2007_bend_r6 | waveguide_platform.bend | TM 0.5 dB/90 deg at R = 6 um (derived); simulated min radius 1.5 (TE) / 4.5 (TM) um |
| cmp_lit_lee2007_ssc_si_polymer | waveguide_platform.transition | < 1 dB per SSC (origin not stated), tip ~80 nm |
| cmp_lit_lee2007_polymer_wg | waveguide_platform.straight | 3 dB/cm (cutback) |
| cmp_lit_lee2007_polymer_facet | fiber_chip_coupler.edge | 2 dB/facet (cutback, "estimated") |

Not entered:
- Table I rows for 300 x 220 nm (TE +12, TM -63 pm/C) and 250 x 220 nm (TE -80, TM -84 pm/C) and the 280 x 260 nm
  design (Fig. 9, "approaches zero"; simulated min bend radius 4 / 4.5 um): waveguide cross-sections simulated only,
  no ring of that cross-section fabricated; thermal_drift_pm_per_k is not allowed for waveguide_platform (registry gap
  below). The fabricated L60 ring uses 250 nm sections but has its own measured values.
- L20 and L100 rings (Fig. 8): no printed drift values (slopes would have to be fitted from the plot).
- Fig. 6 R500N (calculated without polymer) and Fig. 8 "Si TE 120 / Si TM 90 pm/C" lines: calculated references for
  a ring without the overlayer, not a fabricated device.
- Ring FSR / extinction from Fig. 5: not stated.
- Polymer material loss 0.42 dB/cm: stated without method or source; in the polymer waveguide notes only.
- Effective indices of Table I: simulated waveguide values for the drift calculation (effective_index is not allowed
  for resonator rows; not needed).

Judgment calls:
- Fab = org_electronics_and_telecommunications_research_institute on all rows: first-person "we fabricated a silicon
  ring resonator" with all authors at ETRI; the loss and SSC structures sit on the same chips (Fig. 3, Fig. 11).
- pm/C stored as pm/K without conversion (same magnitude; precedent bucio2017).
- Fig. 8 printed slope labels (-10, -40 pm/C) entered as measured, tied to the L60 traces by position.
- Si-polymer SSC: waveguide_platform.transition, platform other (Si-polymer hybrid); the 2 dB/facet fiber term is a
  separate fiber_chip_coupler.edge row on the polymer waveguide facet (platform polymer).
- Loss measurement wavelength is not stated: c_band inferred (ring spectra and Table I at about 1550 nm).

## lit:liu2019g (11 components / 41 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_liu2019g_mwg_d200_p446 | wdm.bragg_cdc | 0.5-dB width 6 nm, through ER 7 dB, period 446, delta 200, W 1.2 um, N 160, L 100 um, Si 220 nm, BOX 2 um, clad 2 um |
| cmp_lit_liu2019g_mwg_d225_p458 | wdm.bragg_cdc | 0.5-dB width 15 nm, period 458, delta 225 |
| cmp_lit_liu2019g_mwg_d250_p462 | wdm.bragg_cdc | 0.5-dB width 26 nm, through ER ~30 dB, period 462, delta 250 |
| cmp_lit_liu2019g_mwg_adddrop_d225_p452 | wdm.bragg_cdc | drop loss ~1.0 dB (de-embedded), ER ~20 dB, interferometric crosstalk 18-22 dB, period 452, delta 225 |
| cmp_lit_liu2019g_mwg_apod_b0 / _b8 / _b10 / _b15 | wdm.bragg_cdc | SLSR 7 / 12 / 13 / 20 dB (Fig. 7 labels) |
| cmp_lit_liu2019g_mwg_heater_d250 | wdm.bragg_cdc | tuning ~160 pm/mW, delta 250, heater 100 x 2 um, Ti 100 nm |
| cmp_lit_liu2019g_mwg_design_d200_p440 | wdm.bragg_cdc (design) | simulated drop loss 0.2 dB with tapers, SLSR > 30 / > 24 dB, period 440, delta 200 |
| cmp_lit_liu2019g_mwg_design_d250_p450 | wdm.bragg_cdc (design) | simulated through ER ~40 dB, period 450, delta 250 |

Not entered:
- Abstract / Sec. I ranges for the demonstrated filters as a group (0.5-dB width 6-26 nm, SLSR 22-27 dB, > 22 dB,
  > 20 dB): stated once for the family; per-filter values entered where printed.
- Fig. 10 period series (446 / 452 / 458 nm, b = 15, corrugation depth not stated; centre wavelengths about 1917,
  1933, 1948 nm read off Fig. 10(b); shift about +30 nm): the 446 and 452 nm devices may be the delta 200 nm /
  period 446 nm and the Fig. 9 delta 225 nm / period 452 nm filters, which the paper does not say; ambiguous sample
  identity, so no rows (noted on the add-drop row).
- Simulated bandwidth "as large as ~40 nm" (level not stated); theory SLSR "24~30 dB" (restates the design rows);
  simulated through-port transmission 90 % -> ~100 % out of band (not a parameter).
- Mode (de)multiplexer (adiabatic dual-core taper): design geometry and calculated transmissions (Fig. 2(b)) with no
  printed value: in component notes only.
- Grating couplers: no own value (normalized out).
- SLSR 27 dB of the SWG contra-DC and 7 / 18.5 dB of the 1.55 um MWGs (refs. [27]-[29]): cited.

Judgment calls:
- Class wdm.bragg_cdc for a single-channel MWG add-drop filter (Bragg grating add-drop with a mode demultiplexer as
  the drop path).
- Corrugation depth delta entered as sidewall_corrugation_depth_nm with the printed value; per-side vs full depth is
  not defined in the text (condition says "as printed").
- The Fig. 11 heater device is kept separate from the delta 250 nm / period 462 nm filter of Fig. 8: its 0 mW centre
  (about 1933 nm) differs from that filter (about 1922 nm) and its period is not stated.
- The Fig. 7 apodization series (b = 0 ... 15) has no stated delta or period and sits near 1945-1950 nm: four
  separate rows, one SLSR each, from the printed figure labels (measured).
- Drop-port ~1.0 dB loss: insertion_loss_db de_embedded, method reference_structure (normalized to a straight
  waveguide with grating couplers), as for merged contra-DC rows.
- Band nir_above_u for the 1.9 um band (precedent: 63 merged rows near 1850-2100 nm).
- Fab empty: passive "were fabricated" with no org; no facility acknowledged.

## lit:narasimha2007 (3 components / 8 metrics / 6 attributes)

| component | class | metrics |
|---|---|---|
| cmp_lit_narasimha2007_interleaver_mux | wdm.interleaver | spacing 1.6 nm / 200 GHz (measured), adjacent crosstalk > 20 dB, 4 channels |
| cmp_lit_narasimha2007_mzm_tx | modulator.mzm | eye ER 4.14 dB (Fig. 2.1.5 readout; text ~4 dB), 10 Gb/s error-free (BER < 1e-14, loopback), nominal 5 V differential swing; attributes eo_material, eo_effect, integration, drive, modulation_format, driver |
| cmp_lit_narasimha2007_pin_pd | photodetector.other | 10 Gb/s error-free receiver (PD + TIA + LA) |

Not entered:
- Holographic-lens couplers (fiber in / out and waveguide-to-PD): no value; the HL is described in ref. [1].
- Receiver sensitivity better than -15 dBm (BER 1e-12, 10 Gb/s) and 120 mW per receiver: receiver chain, not the PD.
- Driver power 575 mW, 50 mVpp input: driver electronics (in notes).
- Crosstalk power penalty 0.6 dB: link-level.
- Fig. 2.1.2 transmitter lines (1549.28, 1550.90, 1552.52, 1554.18 nm): laser / channel wavelengths, not an
  interleaver property.
- Eye rise / fall time 38.9 / 30.1 ps (Fig. 2.1.5 readout): no modulator parameter (registry gap below).
- Demultiplexer interleaver: stated to act identically to the multiplexer, no own value.

Judgment calls:
- Fab empty on all rows: all authors at Luxtera, but no fabrication statement; process named as printed
  ("standard 0.13um CMOS SOI") with no foundry. Platform soi from "SOI photonics" / CMOS SOI; layer thickness not
  stated.
- The MZM is an in-scope modulator row with the transmitter's own eye ER and data rate; the device design itself is
  from the authors' earlier paper (ref. [1]), but the eye and BER results are this paper's. integration = monolithic
  (same die as the driver); electrode type and Vpi convention not stated, so no attribute rows for them.
- Drive swing 5 V entered as author_estimate (nominal driver design value).
- PD row: data_rate_gbps from the receiver BER test (condition says the chain includes TIA and LA); PD material and
  platform not stated, left empty.

## Missing fab / facility orgs

None. Orgs used: org_jeppix (rohit2012, fab), org_electronics_and_telecommunications_research_institute (lee2007,
fab). Luxtera (narasimha2007 p.1 affiliation) is not used as fab (no fabrication statement). No facility is named in
any of the five papers.

## Registry gaps

1. SOA transparency current density (rohit2012 p.5 Sec. IV-C: mean 1.0 kA/cm2, sigma 0.5 kA/cm2, lock-in electrode
   voltage method). Proposed `transparency_current_density_a_per_cm2` (amplifier, laser): current density at which the
   gain medium is transparent at the signal wavelength, method in condition.
2. Optical rise / fall time of a modulator output eye (narasimha2007 p.2 Fig. 2.1.5: 38.9 ps / 30.1 ps readout).
   Proposed `optical_rise_time_ps` / `optical_fall_time_ps` (modulator): 20-80 % or 10-90 % transition time of the
   modulated optical signal, definition in condition.
3. Thermal drift of a waveguide cross-section without a resonator (lee2007 p.2 Table I: 300 x 220 nm TE +12 / TM -63,
   250 x 220 nm TE -80 / TM -84 pm/C, simulated). Proposed: allow `thermal_drift_pm_per_k` for waveguide_platform
   (temperature-dependent wavelength shift of a resonant feature computed from the waveguide's dn_eff/dT, wavelength in
   condition).
4. Centre-wavelength shift per grating-period change (liu2019g p.5 Sec. III, Fig. 10: about +30 nm for 446 -> 458 nm,
   i.e. about 2.5 nm/nm). Proposed `wavelength_sensitivity_period_pm_per_nm` (wdm, reflector) analogous to
   `wavelength_sensitivity_width_pm_per_nm`. Not entered even if added, because of the sample-identity question above.
