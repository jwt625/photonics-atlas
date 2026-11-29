# lit_328 batch report

Distilled 2026-11-29. Papers: lit:chauhan2021, lit:shu2022, lit:acoleyen2010. Totals: 19 components, 69 metric rows.
`merge_component_staging.py data/_staging/components/lit_328 --dry-run`: +19 components, +69 metrics, 0 errors (the
two warnings it prints are on rows of other batches).

Page-1 checks: chauhan2021 is arXiv 2102.10198v1 with the source-row title ("Visible light photonic integrated
Brillouin laser"). shu2022 is arXiv 2110.12856v1 titled "Bridging microcombs and silicon photonic engines for
optoelectronics systems", same authors as the Nature paper "Microcomb-driven silicon photonic systems"; accepted as
the same work. Values come from the preprints only. The shu2022 preprint has no Supplementary Information
(Supplementary Notes I-VI are referenced but not in the cached text). acoleyen2010 is the Optics Express 18(13) 13655
journal PDF; title matches. No correction or erratum. No stop.

## lit:chauhan2021 (5 components, 31 metrics)

| component | class | metrics |
|---|---|---|
| ring_674 | resonator.ring | Q_L 27.7e6, Q_i 55.4e6, FWHM 16.1 MHz, kappa_0 / kappa_ex 8.0 / 8.0 MHz, FSR 3.577 GHz measured + 3.587 GHz design, loss 1.09 dB/m (0.0109 dB/cm), kappa^2 ~1.5 %, R 8950.9 um, 2.3 um x 20 nm, BOX 15 um, cladding 6 um |
| sbs_laser_674 | laser.other | S1 threshold 14.7 mW on-chip, S2 threshold 59.4 mW (model), fundamental linewidth 269.7 Hz (36 mW) and 1.1 kHz (18 mW), 120 kHz beat-note FWHM just above threshold, S1 power ~9 mW (Fig. 4(a) read) |
| ring_698 | resonator.ring | Q_L 33.8e6, Q_i 60e6, FWHM 12.7 MHz, FSR 3.421 GHz, kappa^2 ~1 %, R 9.4 mm, gap 3.4 um, 2.3 um x 20 nm |
| sbs_laser_698 | laser.other | S1 threshold ~75 mW on-chip |
| edge_facet | fiber_chip_coupler.edge | ~4 dB per facet at 674 nm |

Not entered, and why:
- 45 % slope efficiency (p.6, Fig. 4(a)): optical W/W; `slope_efficiency_w_per_a` is W/A (registry gap below).
- 25.110 GHz Stokes shift, 290 MHz Brillouin gain bandwidth, 2.73 (W m)-1 gain coefficient of the 2 m spiral
  (p.1, p.3, p.5, Fig. 2(c)); 698 nm beat note 23.892 GHz and simulated 24.243 GHz / ~300 MHz (p.8-9): no Brillouin
  parameters. Because of that the spiral waveguide has no row (no other performance value of its own; the ~1 dB/m on
  p.2 is the ring-derived loss).
- Below-threshold emission widths 16.5 MHz and 12.0 MHz (Fig. 4(b)): not lasing.
- Model and forecast values: theoretical S1 threshold 7.0 mW with simulated G_B (p.22) and "7 mW with closer FSR
  matching" (p.10); estimated minimum fundamental linewidths 10.5 Hz (p.22), ~153 Hz at S2 onset and ~2 Hz (p.10);
  estimated G_B 0.49 (W m)-1, gain rate 50.7 mHz, thermal phonon occupation ~1300 (p.22).
- Mode area 3.0 / 3.3 um2 (simulated, no parameter). Fig. 1 integrated clock (ion trap, grating emitters, three-ring
  filter, reference cavity) is a concept illustration.

Orgs: fab org_ucsb from the author contributions ("J.W. and Q.Z. fabricated the devices", p.17; both at UCSB
affiliation 1). No facility acknowledged (DARPA contract and NDSEG fellowship are funding; thanks to UCSB Physics
colleagues for pump alignment are staff thanks). No missing org.

Judgment calls:
- Q_i (both rings), kappa_0 / kappa_ex and the 1.09 dB/m loss are `author_estimate` (D403 / D76): the paper does not
  say how the coupling regime was determined (674 nm: Q_i = 2 Q_L, Fig. 3(d) dip near zero; 698 nm: "designed" under-
  coupled). The auditor may judge the near-zero Fig. 3(d) dip enough for `derived`.
- 1.1 kHz and 120 kHz entered in Hz as `derived` (D256). Trace (iv) pump 18 mW taken from the Fig. 4(c) legend
  order (16 / 18 / 28 / 36 mW for traces iii-vi).
- S1 output ~9 mW read off Fig. 4(a) marker (vi); the marker sits near 33-34 mW on the pump axis while the text gives
  36 mW for (vi) (noted). Reference plane of the Stokes-power axis unstated.
- 674 nm ring geometry entered on ring_674; ring_698 carries width / thickness again (paper states the same
  geometry), BOX / cladding only once.
- ~4 dB fiber-to-facet loss `measured` per D167 (stated directly).

## lit:shu2022 (10 components, 18 metrics)

| component | class | platform | metrics |
|---|---|---|---|
| algaas_ring | resonator.ring | algaas | FSR ~90 GHz, R 144 um |
| dark_pulse_comb | laser.comb | algaas | line spacing ~180 GHz (2-FSR dark pulse, ~10 mW on-chip pump) |
| algaas_edge_coupler | fiber_chip_coupler.edge | algaas | 3-5 dB per facet (lensed fiber), facet width 200 nm |
| si_edge_coupler | fiber_chip_coupler.edge | soi | 2-3 dB per facet; ~2 dB per facet (data-link chip) |
| si_grating_coupler | fiber_chip_coupler.grating | soi | ~40 % per coupler |
| si_waveguide | waveguide_platform.straight | soi | ~1.2 dB/cm, C band |
| tin_heater | phase_shifter.thermo_optic | soi | ~200 ohm, ~20 mW per pi |
| spiral_delay_60ps | waveguide_platform.other | soi | < 0.5 dB total loss |
| ge_pd | photodetector.ge_waveguide | soi | 0.5-0.8 A/W (on-chip), saturation ~20 mW (13.0 dBm), 3-dB bandwidth > 30 GHz |
| mrr_array | wdm.mrr | soi | 20 mW for 180 GHz shift, ~30 dB notch (Fig. 2(i) read), 8 channels |

Not entered, and why:
- AlGaAsOI Q > 2 million, loss < 0.3 dB/cm, parametric-oscillation threshold down to tens of uW (p.2): tied to the
  process of refs. [54, 55], the authors' earlier work (rule 3, D259).
- Si MZM values (33.4 GHz / > 30 GHz EO bandwidth, 13 dB IL incl. coupling; LN reference modulator 8 dB): modulators
  have no class here (EO atlas scope).
- CMOS driver (electronic), data-link results (2 Tbit/s, 1.65 Tbit/s net, 448 Gbit/s with DFB pump, BER), the
  microwave-photonic filter (1.97-2.42 GHz / 0.95-1.35 GHz bandwidths, MSSR ~10 / > 20 dB, RF FSR 1.8 / 3.6 / 7.2 GHz):
  system level.
- Comb: dark-pulse access window of tens of GHz, > 7 h stability, intensity noise at the ESA floor, 20 lines over
  1537-1567 nm with < 5 dB spread after notch filter + EDFA (a property of the processed, amplified source).
- Delay-line variation < 3 % / within 3 ps; MRA reconfiguration ~53 us (Supplementary Note VI, absent); heater power
  per channel in Fig. 2(f); Ge PD photocurrent plateau near 9-10 mA (Fig. 2(h), not printed); Ge PD ~2.3 dB receiver
  penalty (system level).
- InP DFB pump chip: no DFB values reported (commercial part, packaged with support from Shenzhen PhotonX
  Technology).

Orgs: AlGaAsOI rows fab org_ucsb ("The AlGaAsOI microresonators are fabricated by W.X. and L.C.", p.10; both UCSB)
and facility org_ucsb_nanofabrication_facility ("The UCSB nano-fabrication facility was used", p.10; set on the
AlGaAsOI rows only). SiPh rows fab org_compoundtek ("fabricated ... at CompoundTek Pte.", p.8; "commercial SiPh
foundry in a one-to-one 200 mm wafer run with its standard 90 nm lithography SOI process", p.4); process_name
"standard 90 nm lithography SOI process, one-to-one 200 mm wafer run" (same group's eo:han2023 rows print the same
process). Missing org (not a fab / facility of any row; packaging support for the pump laser): Shenzhen PhotonX
Technology Co., Ltd. (p.10 acknowledgment), for the record only.

Judgment calls:
- "Vertical epitaxial Ge photodetector": `photodetector.ge_waveguide` (responsivity quoted versus on-chip power),
  not `vertical` (vertical illumination).
- Ring FSR ~90 GHz `author_estimate` (origin not stated); comb spacing ~180 GHz `measured` (Fig. 2(c) label) in
  `channel_spacing_ghz` (no pulse characterization, D82g / D83b).
- Coupler losses, GC efficiency and the 1.2 dB/cm platform loss `measured` with method unspecified (D167, stated
  directly). C band inferred where the paper gives no wavelength with the value.
- Ring cross-section "400 nm x 1000 nm" kept as printed in core_material, not split into width / thickness (order not
  stated, Contract v5).
- Fig. 2(i) notch depth ~30 dB entered as `extracted_from_figure` (+/-2 dB) on the MRA row.

## lit:acoleyen2010 (4 components, 20 metrics)

| component | class | metrics |
|---|---|---|
| focusing_gc_emitter | free_space_emitter.grating_emitter | far-field FWHM 4.8 deg (theta) / 9.6 deg (phi), theta ~10.7 deg (Fig. 3(c) read), period 625 nm, etch 70 nm, Si 220 nm, BOX 2 um |
| opa_2x2 | free_space_emitter.other | -0.24 deg/nm, lobe width 0.66 deg, lobe theta ~11.1 deg (Fig. 6(a)), coverage ~10 deg, 4 elements, 60 um pitch |
| opa_4x4 | free_space_emitter.other | -0.20 deg/nm, lobe width 0.36 deg, lobe theta ~10.5 deg, coverage ~10 deg, 16 elements, 60 um pitch |
| input_gc | fiber_chip_coupler.grating | ~5.2 dB mean (author_estimate, origin not stated) |

Not entered, and why:
- Directivity Dmeas 37.0 / 38.4 dBi, Dth 34.9 / 40.0 dBi (Table 1): no parameter (registry gap). Delta L 87.2 /
  72.2 um in labels / notes (`arm_length_increment_um` is wdm-only).
- Waveguide loss < 3 dB/cm and 0.013 dB/bend (ref. [5]); -1.6 dB GC with Si overlay (ref. [10]): cited. Total loss
  < 3 dB / antenna losses < 3 dB (abstract, p.6): computed from the cited losses (rule 3).
- Dispersion contributions -0.11 / -0.09 deg/nm (model split), lobe spacing 1.48 deg (computed), required steering
  range 1.5 deg and < 7 nm fine-tuning shift (requirements), n_eff,gc 2.67 and dn_eff/dlambda -0.013 /nm (model
  inputs).

Orgs: fab org_imec ("fabricated on SOI ... using standard CMOS processes in imec", p.2). process_name "(ePIXfab
silicon photonics platform cited, ref. 6)" following the acoleyen2011 / acoleyen2011a precedent; here refs. [5, 6]
are attached to the following platform sentence (bend radii), so the coordinator may prefer an empty process_name.
No facility (FWO grant and Ghent University Methusalem project are program support). No missing org.

Judgment calls:
- Lobe widths 0.66 / 0.36 deg `author_estimate` (D76): the Fig. 5 caption does not say whether the width is of the
  theory or the measured curve, nor the level.
- ~10 deg 3-dB coverage `steering_range_deg` on both OPA rows (printed for "these antennas"; set by the shared
  element envelope, Fig. 6(b) schematic), `author_estimate`.
- Input GC -5.2 dB `author_estimate`: loss-budget paragraph, no measurement shown, no citation on that sentence
  (rule 4); wavelength 1550 nm inferred.
- Emission angles read off Fig. 3(c) (+/-0.3 deg) and Fig. 6(a) (+/-0.1 deg).

## Registry gaps (skipped value + locator + proposed definition)

1. `slope_efficiency_pct` (laser): chauhan2021 45 % S1 slope efficiency vs on-chip pump power (p.6, Fig. 4(a)).
   Definition: optical-to-optical slope efficiency dP_out / dP_pump above threshold, linear %, pump reference plane in
   condition. (Already listed as an open D532-D545 gap "laser slope efficiency".)
2. `brillouin_shift_ghz` and `brillouin_gain_bw_mhz` (waveguide_platform, laser): chauhan2021 25.110 GHz / 290 MHz
   (p.3, p.5, Fig. 2(c)), 698 nm beat note 23.892 GHz (p.9). Definitions: peak Stokes frequency shift of the
   spontaneous / stimulated Brillouin gain; FWHM of the Brillouin gain spectrum.
3. `brillouin_gain_per_w_m` (waveguide_platform): chauhan2021 2.73 (W m)-1 (p.3, p.5; fitted simulation scaled to the
   measurement, Supp. Note 2). Definition: Brillouin gain coefficient G_B in 1/(W m), extraction method in notes.
4. `directivity_dbi` (free_space_emitter): acoleyen2010 Dmeas 37.0 / 38.4 dBi, Dth 34.9 / 40.0 dBi (p.6 Table 1).
   Definition: peak directivity 4 pi I / P_tot of the radiated lobe, dBi.
5. `delay_ps` / `delay_error_pct` (waveguide_platform): shu2022 60 ps spiral, variation < 3 % (p.3 Fig. 2(g) caption,
   p.4). Definition: group delay of a delay line and its deviation across nominally identical lines.
6. `arm_length_increment_um` for free_space_emitter: acoleyen2010 Delta L 87.2 / 72.2 um (Table 1); delay-line length
   difference between adjacent OPA elements.

## Privacy

No e-mail or postal addresses in the outputs (grep checked); author e-mails and street addresses on page 1 of the
sources were not copied.
