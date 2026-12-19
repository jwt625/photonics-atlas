# lit_663 batch report

Distilled 2026-12-19. Papers: lit:guan2013, lit:haq2020a, lit:saha2013, lit:campenhout2007. All four cached texts match their
source rows (page-1 titles checked; guan2013 is the Optics Express 22(1) 2014 article, DOI 10.1364/OE.22.000145, published
online 2013-12-23). No existing component rows for these sources. Totals: 11 components, 67 metrics, 0 attributes (no
modulators). Validation: `merge_component_staging.py data/_staging/components/lit_663 --dry-run` -> +11 components, +67
metrics, 0 errors, no warnings on this batch's rows. Helper script: scratchpad `lit_663/build.py`. Text layers are clean (no
garbled flag); figure values read from the page renders / embedded images.

## guan2013 (Optics Express 2014, hybrid silica PLC + fs-laser-written 3D waveguide OAM mux / demux) - 4 components / 17 metrics

- `cmp_lit_guan2013_oam_mux_hybrid` (mode_converter.mdm_mux, platform other; eznaveh2018 OAM-mux precedent, 4 metrics): total
  excess loss ~7.5 dB (author_estimate: the authors define excess loss as measured minus simulated loss), its 1.5 dB variation
  over inputs as `mdl_db` (per-mode IL spread of an MDM mux), crosstalk max ~-8 dB (single, worst pair) and average -17 dB
  (mean), both in the single-device retro-reflection (mux + demux pair) setup, fiber-to-fiber normalized.
- `cmp_lit_guan2013_silica_plc_star_coupler` (splitter.other, silica, 7 metrics): measured total loss 16.9-18.7 dB over outputs
  1-16 and simulated FPR loss 13.2-15.7 dB (both read off Fig. 4(a), +/- 0.1 dB), excess loss ~3.5 dB (author_estimate; Fig. 4(b)
  2.7-3.9 dB in notes), pitch 127 um, 17 inputs / 17 outputs, length 15 mm (derived).
- `cmp_lit_guan2013_plc_heater` (phase_shifter.thermo_optic, silica, 1 metric): P_pi ~400 mW, no isolation trenches, stage 30 C.
- `cmp_lit_guan2013_3d_waveguide_fanout` (fiber_interface.fan_out, glass, 5 metrics): insertion loss 1.3-2.1 dB per waveguide
  (Fig. 4(b), +/- 0.05 dB), IL variation < 0.6 dB (text), pitch 40 um, 16 channels, length 19 mm (derived).
- Wavelength: no loss / crosstalk / P_pi value carries a wavelength; all entered at 1550 nm with `wavelength_inferred` (device stated
  to operate at 1.55 um, p.3; link at 1546 nm).
- Fab / facility: none. 3D circuit "fabricated at a commercial foundry" (p.4 Sec. 2) with no name; PLC maker not stated. No
  facility acknowledged (DARPA grants only).
- Not entered: simulated operating bandwidth ~9 nm (crosstalk < -10 dB criterion, two identical devices; registry gap below);
  3D-waveguide output MFD ~10 um (NA 0.1; no MFD parameter for fiber_interface); delta n 2 % (no parameter); circle diameter
  204 um and 40 um path-length matching (core_material only); individual pair crosstalk values (-8.38 / -23.19 / -16.93 /
  -8.79 / -23.87 / -17.09 dB, p.12) kept in the max-crosstalk note rather than as rows; link results (BER, OSNR penalties: system
  level); OAM spectrum of a single pass (Fig. 2(f) of the authors' CLEO paper, cited work).
- Judgment calls: (1) scope `unspecified` on all loss rows: measured with cleaved SMFs and index-matching fluid, but the paper does
  not say whether the values are fiber-to-fiber; the excess values say they include the fiber-PLC mode mismatch (includes).
  (2) Measured-minus-simulated excess loss as author_estimate (merged precedent: 9 author_estimate vs 2 derived rows).
  (3) Text "< 0.6 dB" 3D-waveguide loss variation conflicts with Fig. 4(b) (points span about 0.75 dB); text value entered, conflict
  in notes. (4) Four rows (hybrid + three parts) because the PLC, heaters and 3D circuit are characterized separately; cross-notes.

## haq2020a (Optics Express 2020, micro-transfer-printed III-V-on-Si C-band DFB laser) - 3 components / 26 metrics

- `cmp_lit_haq2020a_mtp_dfb_laser` (laser.heterogeneous, platform other, 20 metrics): threshold 80 mA (20 C); single-sided
  waveguide-coupled power 9.1 / 6.9 / 2.8 mW at 15 / 20 / 25 C (on_chip, derived: grating-coupler and mode-transition loss of
  reference waveguides calibrated out); slope 0.27 W/A (on_chip, derived); SMSR > 33 dB at 90 mA; lasing 1558.3 nm; differential
  series resistance 8.0 ohm; current tuning 13.5 pm/mA (printed 0.0135 nm/mA, derived) and 0.4 nm range (80-110 mA, le "up to");
  thermal drift 90 pm/K (printed 0.09 nm/C, derived); kappa 53.1 1/cm (derived: authors' kappa L 2.6 / 490 um grating);
  QW confinement 2.1 % (simulated, C band inferred); geometry: period 242 nm, duty cycle 0.5, III-V ridge 3.2 um, Si rib 2000 nm
  (derived from 2.0 um), etch 20 nm, Si 400 nm, BOX 2 um.
- `cmp_lit_haq2020a_iiiv_si_adiabatic_taper` (waveguide_platform.transition, other; beeck2020 / dhoore2016 precedent, 3 metrics):
  calculated coupling loss 0.2 dB at 0.6 um lateral misalignment on a 2.0 um Si waveguide (simulated, C band inferred), taper
  224 um, III-V tip 600 nm (derived from 0.6 um).
- `cmp_lit_haq2020a_gc_mode_transition` (fiber_chip_coupler.grating, soi, 3 metrics): single-sided PIC-to-fiber loss 12.3 dB at
  1558 nm (per_coupler, includes the 20-to-180 nm etch mode transition, reference_structure, measured), etch 180 nm, Si 400 nm.
- Fab / facility: none. Processing described in passive voice; authors at Ghent University-IMEC and Tyndall (not one org); staff
  thanks for "assistance related to fabrication and processing" (p.8) name no org. X-Celeprint uTP-100 printing tool in notes only
  (equipment; vendor facts belong to the supply scan).
- Not entered: stopband 2 nm (stopband_width_nm is reflector-only; registry gap below); "1 um alignment tolerance" when printed on
  a 3.0 um Si waveguide (p.3, sits with the citation of the authors' earlier taper paper and describes a different waveguide
  width); SOA coupon pitch 90 um and coupon size (source-wafer layout, in core_material); epitaxial layer thicknesses (cited
  structure, ref. [13]); comparison values of other lasers (ref. [3], cited work).
- Judgment calls: (1) on-chip output power and slope efficiency `derived` (fiber power plus the measured reference-waveguide loss,
  as for amplifier internal gain from own measured losses); (2) the 12.3 dB coupler loss kept although the paper says it is
  consistent with its earlier paper: it is stated as this sample's own reference measurement, not a restated value; (3) kappa from
  kappa L kept as derived; coordinator may drop it if a derived kappa from an author-derived kappa L is unwanted.

## saha2013 (Optics Express 2013, mode-locked Kerr combs and femtosecond pulses in Si3N4 microresonators) - 3 components / 10 metrics

- `cmp_lit_saha2013_sin_resonator_99ghz` (resonator.other, sin, 4 metrics): FSR 99 GHz (Fig. 2(b) comb spacing label), GVD -64
  ps2/km (printed -0.064 ps2/m) and gamma 1.09 1/W/m at 1560 nm (both author_estimate: origin not stated, used for the soliton
  number), cavity length 1.44 mm (derived). resonator.other because Fig. 2(a) shows a folded, non-circular cavity (spiral
  precedent beals2026).
- `cmp_lit_saha2013_kerr_comb_99ghz` (laser.comb, sin, 3 metrics): repetition rate 99 GHz (10.1 ps pulse period), pulse width
  147 fs FWHM (best, "as short as"; 25 nm filtered, 32 lines at 1546 nm), comb span > 300 nm (level not stated).
- `cmp_lit_saha2013_kerr_comb_225ghz` (laser.comb, sin, 3 metrics): repetition rate 225 GHz (4.44 ps), pulse width 205 fs FWHM
  uncompressed (25 nm filtered, 14 lines at 1543 nm), ring radius 112 um.
- Facility: `org_cornell_nanoscale_facility` on all three rows ("performed in part at the Cornell Nano-Scale Facility", p.9).
  Fab empty (passive "fabricated monolithically", no org).
- Not entered: estimated pulse peak power 1.2 W and 633 W (no parameter; estimates), transform limit 129 fs (calculated), 14.5 fs
  pulse duration and soliton number 1.5 (calculation inputs / results, not measurements), RF noise drop > 20 dB at the transition
  (not a device parameter), 225 GHz comb span (not printed as a number), pump 2.5 W (EDFA output, condition / notes only), the
  432 fs and earlier comb results (refs. [21]-[29], cited work).
- Judgment calls: (1) one resonator row only for the 99 GHz device (it carries resonator-only values: GVD, gamma); the 225 GHz
  device has only FSR / radius, kept on its comb row (radius_um allowed for laser); (2) pulse widths entered as printed FWHM
  without knowing whether the autocorrelation was deconvolved (said in notes).

## campenhout2007 (Optics Express 2007, electrically pumped InP microdisk laser on SOI) - 1 component / 14 metrics

- `cmp_lit_campenhout2007_microdisk_laser_d7p5` (laser.heterogeneous, inp_membrane, 14 metrics): threshold 0.5 mA (best, CW,
  20 C), 1130 A/cm2 (printed 1.13 kA/cm2, derived, uniform injection assumed), threshold voltage ~1.65 V (forward_voltage_v at
  0.5 mA), slope 0.03 W/A (printed 30 uW/mA, author_estimate: assumes 25 % coupler efficiency and 2 dB on-chip loss), max CW
  power 0.01 mW (printed 10 uW, on_chip, author_estimate, same normalization), pulsed peak power up to 0.1 mW (measured, ref plane
  unspecified; Fig. 3(a) shows pulsed only to about 23 uW, noted), lasing ~1600 nm, WGM FSR 32 nm, thermal resistance 10000 K/W
  (printed 10 K/mW, derived), calculated internal loss 11 1/cm (simulated), radius 3.75 um (derived), disk 1000 nm, bottom contact
  slab ~100 nm, BOX 1 um.
- Fab / facility: none. Passive fabrication steps; authors at Ghent University-IMEC, INL Lyon, CEA-LETI, TRACIT (not one org);
  staff thanks for part of the III-V processing (p.6) name no org; FP6 PICMOS / ePIXnet and FWO are programs.
- Not entered: group index 3.4 (from the FSR; group_index not allowed for laser, registry gap below); linewidth < 60 pm (OSA
  resolution limited, not a device property); calculated coupling loss 9.5 1/cm, extraction efficiency 46 %, lateral injection
  efficiency ~36 %, assumed vertical injection 0.7, theoretical slope 46 uW/mA, fitted scattering loss 10 1/cm and the projected
  250 uA / 100 uW/mA (model values and projections); earlier pulsed microdisk threshold 550 uA (refs. [13, 14], cited work); SOI
  wire 550 x 220 nm and bonding oxide ~125 nm (in core_material; gap_nm not allowed for laser).
- Judgment calls: (1) platform `inp_membrane` (mode in the bonded 1 um InP disk), matching lit_661 liu2010c (same group, same
  device type); coordinator may prefer `other`; (2) measured device assumed to be one of the smallest-top-contact lasers because the
  paper says only those lased CW with low threshold (stated in notes, not as a geometry row).

## Missing fab / facility orgs

None. No fabricator or facility is named in guan2013, haq2020a or campenhout2007; Cornell Nano-Scale Facility (saha2013) is in
the registry (`org_cornell_nanoscale_facility`).

## Registry gaps (skipped value + locator, proposed definition)

1. guan2013 p.4 Sec. 2: simulated operating bandwidth ~9 nm (crosstalk < -10 dB per OAM state, two identical devices). Proposal:
   allow `xt_bandwidth_nm` for `mode_converter` (full width over which crosstalk stays below the stated level; level in condition).
2. guan2013 p.4 Sec. 2: 3D-waveguide output MFD ~10 um (NA 0.1). Proposal: allow `mfd_chip_um` for `fiber_interface` (MFD at the
   device's own waveguide facet).
3. haq2020a p.7 Sec. 5: DFB stopband 2 nm. Proposal: allow `stopband_width_nm` for `laser` (DFB / DBR grating stopband width,
   level in condition).
4. campenhout2007 p.5 Sec. 3: group index 3.4 of the disk WGM (from the 32 nm FSR). Proposal: allow `group_index` for `laser`
   (group index of the lasing mode, method in condition).
