# Batch lit_428: distill report

Date: 2026-12-04. Papers: lit:johnson2001, lit:daudlin2025, lit:zhang2017f, lit:masood2014. Each cached text is
its source row's paper (page-1 title checked; the johnson2001 "Erratum" hits are inside reference entries).
daudlin2025 has `garbled_text_layer` on page 4 (the Fig. 2 page): every value comes from clean text on pages 3, 5,
9-10 or from page renders (page 4 rendered from source.pdf into the scratchpad; Fig. 2(c)-(g) read there).

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_428 --dry-run`
-> +11 components, +59 metrics, +13 attributes, 0 errors (the 3 warnings belong to rows of other papers already merged).

| paper | components | metric rows | attribute rows |
|---|---|---|---|
| johnson2001 | 0 | 0 | 0 |
| daudlin2025 | 4 (1 modulator) | 24 | 8 |
| zhang2017f | 4 (1 modulator) | 17 | 5 |
| masood2014 | 3 | 18 | 0 |
| total | 11 | 59 | 13 |

## johnson2001 (Opt. Express 2001, block-iterative planewave eigensolver)

0 rows. Numerical-method paper (the MPB planewave eigensolver): convergence, timing and preconditioner studies on bulk
3D photonic crystals (diamond lattice of spheres, fcc air holes) and a point-defect supercell. No integrated component,
no fabricated device, no component-level performance figure. Same outcome as earlier theory / method papers with 0 rows.

## daudlin2025 (Nat. Photonics 2025, 80-channel 3D-integrated photonic-electronic transceiver)

Components:
- `microdisk_mod` (modulator.ring): energy 0.05 pJ/bit at 1 V (printed 50 fJ/bit, unit-converted, derived) and
  about 0.111 pJ/bit at 1.5 V (Fig. 2(g) reading); drive 1-1.5 V; dynamic ER 4 dB and dynamic IL 2.5 dB at 1.5 V
  (printed); ER about 2.4 dB / IL about 3.4 dB at 1.0 V (Fig. 2(f) readings); static dip depth 7.1-8.9 dB over 4 disks
  (Fig. 2(c)); tuning -75 pm/V (Fig. 2(d), separate chip, same design); effective junction capacitance 128 fF (mean of
  4); Q 5800 and FSR 25.6 nm (author_estimate, origin not stated); 10 Gb/s (80 eyes, BER < 1e-12 with a reference
  receiver) and 8 Gb/s in the 4-channel link. Attributes: silicon_plasma_dispersion, plasma_dispersion, foundry_native,
  lumped (derived), single_ended (derived from Extended Data Fig. 2(a)), substrate, modulation_format, driver.
- `ring_filter_bus` (wdm.mrr): Q 2800, FSR 25.6 nm, channel spacing 6.4 nm (author_estimate), 4 channels, through-port
  dip depth 16.8-24.3 dB (Fig. 3(d)).
- `ge_pd` (photodetector.ge_waveguide): responsivity 1 A/W (ref_plane unspecified), capacitance 17 fF, 10 Gb/s receiver
  BER 4e-10 at -24.85 dBm.
- `sin_edge_coupler` (fiber_chip_coupler.edge, si_sin_multilayer): 3 dB per interface (link loss-budget term,
  author_estimate), 127 um pitch.

Not entered:
- Receiver sensitivity -22.3 dBm OMA, input-referred noise 480 nW (simulated 300 nW), receiver energy 70 fJ/bit (p.5):
  no photodetector parameter (registry gaps below). Combined 120 fJ/bit, 800 Gb/s aggregate, 5.3 Tb/s/mm2, 0.15 mm2:
  array / link-level, not one component.
- Cu-Sn microbump bonds (10 fF per bond, 2.1 kg / 114.9 MPa shear, 25 um pitch): electrical interconnect, no component
  class. Pad / bump capacitances 3-6 fF and <1 fF, driver 61 fF (simulated): circuit, not photonic.
- Link loss budget 14.5 dB, modulation penalty 1.5 dB, switch / connector 1.5 dB: link terms.
- Laser energy 47 / 30 fJ/bit and best-case thermal tuning 176 fJ/bit: supplementary estimates (Supplementary Notes 1-2
  are not in the cached text).
- Si3N4-to-Si escalator: no own value (part of the edge coupler row). Ring-filter doped-Si heater: no values.
- OMA (Fig. 2(e)) only normalized; eye amplitude scale bars not read.

Fab / facility: fab `org_aim_photonics` on all four rows ("The photonic chips were fabricated through the American
Institute for Manufacturing Integrated Photonics on a custom 300-mm silicon-on-insulator wafer", p.9; the PDK includes
the microdisks, ring filters and photodiodes). process_name "AIM Photonics PDK, custom 300-mm SOI wafer run". Electronic
chip by TSMC (28-nm shared MPW) is not a photonic component: noted only. Assembly steps (wafer bumping at Micross AIT,
electronic-chip plating at CVI, wire bonding at Cornell University, p.9) do not touch the optical devices: notes only.
Acknowledgment thanks the engineering teams at AIM/SUNY Poly Photonics, Micross AIT and CVI "for their roles in the
transceiver fabrication and assembly" (p.11): staff thanks, no facility entered.

Missing orgs (not needed on rows, reported for the org round if wanted): "Micross AIT" (p.9, p.11; bumping service),
"CVI" (p.9, p.11; plating service).

## zhang2017f (Opt. Express 2017, FTTH transceiver array with transfer-printed III-V PDs)

Components:
- `tp_opd` (photodetector.iii_v_on_platform, platform other as for other printed PDs on SOI gratings): responsivity
  0.39-0.49 A/W at 1310 nm (4 PDs, Fig. 5(a) legend), 0.43-0.46 A/W over 1270-1350 nm (one PD, Fig. 5(b) legend),
  2.5e-5 to 3.0e-5 A/W at 1550 nm (unit converted from 0.025-0.03 mA/W), dark current 600-1100 nA at -3 V (unit converted),
  bw3db 11.5 GHz at -3 V, 10 Gb/s and 12.5 Gb/s error-free without TIA, C-band through loss about 3.5 dB (author_estimate:
  subtracts the about 6.5 dB MMI value of unstated origin), absorber 1000 nm, mesa 30 x 40 um as footprint 1200 um2 (derived).
- `ring_mod` (modulator.ring): static ER 12.3 dB for 2.5 Vpp, bw3db 15 GHz at -1 V (eo_s21), dynamic ER 9.2-9.75 dB at
  10 Gb/s, drive 1.6 V, 10 Gb/s error-free downstream at -11 dBm. Attributes: silicon_plasma_dispersion,
  plasma_dispersion, foundry_native, modulation_format, driver.
- `gc` (fiber_chip_coupler.grating): 4 dB per coupler (loss-budget term, author_estimate).
- `mmi_tree` (splitter.mmi): about 6.5 dB per channel for two cascaded 1x2 MMIs (author_estimate, device_total).

Not entered: per-channel transceiver IL 18 dB (system); C-band loss breakdown 0.9 / 1.67 / 0.55 dB (calculated terms,
in notes); "less than 2 dB with optimized design [16]" (cited); transfer-printing alignment +/- 1.5 um 3 sigma (process
spec); 6 % polarization amplitude variation (notes, no parameter); ring tuning from Fig. 4(b) (no printed value; would
be my own figure arithmetic); C-band eye Q factor about 10 (condition text); PD cut-off wavelength 1.37 um (registry gap).
The authors' earlier bonded PD (ref. [14]) is not this device; nothing reproduced from it.

Fab / facility: Si circuit rows (ring, GC, MMI tree) fab `org_imec`, process_name "iSIPP25G" ("The silicon photonic
integrated circuit is realized in imec's iSIPP25G platform", p.3; ring "a standard building block in imec's iSIPP25G
platform", p.7). PD fab empty: the PD fabrication and printing are in passive voice with no org named; authors at
Ghent University-imec, Tyndall National Institute and X-Celeprint (X-Celeprint uTP-100 is the printing tool). No facility.
No missing orgs.

## masood2014 (Opt. Mater. Express 2014, CMOS-compatible tungsten heaters)

Components: three sibling heater designs `w_heater_w0p6`, `w_heater_w0p8`, `w_heater_w1p0`
(phase_shifter.thermo_optic, test_structure true): measured Ppi 23.38 / 24.99 / 27.77 mW (sinusoidal fit, p.6),
simulated Ppi 22.19 / 23.70 / 25.43 mW (2D FEM, p.5), heater 0.6 um x 200 um, Si 220 nm, BOX 2 um (design_target).
The paper's "second generation" devices are new; the 2012 conference paper (ref. [15]) values are not reproduced.

Not entered (D159-type identity ambiguity; values in component notes): MZI insertion loss about 1.8 dB with W heaters
vs about 1 dB without (p.5; no heater named, so no excess-loss row), heating / cooling time constants 38 / 45 us (p.6),
750-cycle test with Ppi change <= 0.3 mW and line-resistance change 0.03 ohm/um (Fig. 3(d) heater near 22.2 mW matches
none of the three printed values). Line resistance 1.10 ohm/um for 0.6 um W lines (no per-length parameter; a 200 um
heater resistance would extrapolate beyond the 100 um data range of Fig. 3(a)). Cited Ppi of other heater types (refs.
[8], [13], [14], [19]) per rule 3. Wavelength: none stated anywhere (band unspecified on Ppi rows).

Fab / facility: fab `org_imec` ("Device fabrication was done at the 200mm CMOS pilot line of imec (Leuven)", p.3);
process_name "imec iSiPP on the 200 mm CMOS pilot line, W heater module". No facility (imec's own pilot line, not a shared
facility).

## Judgment calls for the auditor

1. daudlin2025 energy per bit: entered on the modulator row although it counts the CMOS driver (61 of 198 fF) and
   pads (precedent: driver-inclusive energy kept with the condition saying what is counted). The 1.5 V value is a
   Fig. 2(g) reading.
2. daudlin2025 dynamic IL 2.5 dB (printed, Fig. 2(e)) vs the Fig. 2(f) IL line ending near 2.8 dB at 1.5 V: kept the
   printed value (repeated in the link budget, p.10), conflict in notes. Scope device_total, ref_plane on_chip.
3. daudlin2025 tuning -75 pm/V: signed (paper prints reverse bias and the red shift is shown in Fig. 2(d)), measured on a
   separate chip of the same design.
4. daudlin2025 Q 5800 / 2800, FSR 25.6 nm, channel spacing 6.4 nm: author_estimate (no method; the sentence follows the
   PDK statement, could be PDK nominal values). Edge coupler 3 dB per interface: author_estimate loss-budget term.
5. daudlin2025 PD class `ge_waveguide` (vertical p-i-n junction, fed by a ring drop waveguide), responsivity ref_plane
   unspecified. Receiver BER / sensitivity entered only as data_rate_gbps with the BER in the condition.
6. daudlin2025 fab AIM on the edge-coupler row too (all devices are on the AIM-fabricated photonic chip).
7. zhang2017f PD platform `other` (surface-illuminated III-V on an SOI grating, as merged arafat2024); responsivity
   ref_plane unspecified and polarization `both` (stated polarization-independent).
8. zhang2017f ring-modulator bw3db 15 GHz entered as measured (Fig. 6(a) measured in this paper, though described as a
   standard building-block value).
9. masood2014 three sibling rows by heater offset; offset w not entered as `heater_offset_um` because the paper defines
   it edge-to-edge (Fig. 2) while the registry parameter is centre-to-centre; Sec. 5 text and Fig. 2 caption disagree on
   the definition.

## Registry gaps (value skipped, locator, proposed definition)

- `rx_sensitivity_dbm` on photodetector (existing candidate): daudlin2025 -22.3 dBm OMA at BER 4e-10, 10 Gb/s (p.5).
  Definition: receiver sensitivity (average or OMA power, which in condition) at a stated BER and rate.
- `input_referred_noise_nw` on photodetector: daudlin2025 480 nW measured-derived, 300 nW simulated (p.5). Definition:
  RMS input-referred optical noise of a PD + TIA receiver.
- `energy_pj_per_bit` on photodetector (receiver front end): daudlin2025 70 fJ/bit at 10 Gb/s (p.5).
- `cutoff_wavelength_nm` on photodetector: zhang2017f absorber cut-off 1.37 um (p.3).
- `channel_spacing_nm` on modulator (ring arrays): daudlin2025 6.4 nm (p.9).
- `heater_edge_spacing_um` on phase_shifter: masood2014 w = 0.6 / 0.8 / 1.0 um, horizontal distance between the inward
  edges of heater line and waveguide (p.5, Fig. 2).
- `heater_resistance_per_length_ohm_per_um` on phase_shifter: masood2014 1.10 ohm/um, 0.6 um wide W line (p.5, Fig. 3(a)).
