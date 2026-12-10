# lit_538 batch report

Distilled 2026-12-09 (verified_on). Dry run `merge_component_staging.py data/_staging/components/lit_538 --dry-run`:
+32 components, +129 metrics, +0 attributes, 0 errors (the 5 duplicate-value warnings are in other, already merged
papers).

Page-1 titles checked: aalto2019, chen2016f and dai2006a match their source rows. liu2021e is the arXiv v1 preprint
(2012.13496) titled "III-Nitride nanophotonics for beyond-octave soliton generation and self-referencing"; the source
row carries the Nature Communications title ("Aluminum nitride nanophotonics for ..."). Same work (same authors,
abstract, figures); accepted as a preprint of the listed paper, journal version unread. No cached file is another
paper or a correction. None of the texts is garbled; dai2006a and chen2016f lose most symbols and numbers in the text
layer, so their values were read from the page renders.

## lit:liu2021e (Nat. Commun. 2021, AlN octave soliton microcombs + on-chip SHG for f-2f): 10 components / 42 metrics

- `ring_r50_w2p3` (resonator.ring): Q_int about 1.6e6 (author_estimate), labelled width 1.55 pm, D2/2pi about
  6.12 MHz -> 6120 kHz (derived), R 50 um, width 2.3 um, AlN 1000 nm, film roughness 0.2 nm rms.
- `comb_r50_w2p3` (laser.comb): repetition rate about 433 GHz, span 1.05-2.4 um -> 1350 nm (derived).
- `ring_r100_w3p5` (resonator.ring): Q_int about 3.0e6, labelled width 0.95 pm, geometry, roughness.
- `comb_r100_w3p5` (laser.comb): repetition rate about 220 GHz.
- `comb_r60_w2p3` / `w2p4` / `w2p5` (laser.comb): repetition rate about 360 GHz, sech2 pulse durations about
  23 / 22 / 19 fs (derived), R 60 um, widths.
- `comb_r200_w5_design` (laser.comb, design): simulated 109 GHz, R 200 um, width 5.0 um.
- `shg_wg_w1p395` (frequency_converter.shg): 0.012 /W -> 1.2 %/W (derived, on-chip), off-chip SH > 50 uW, width
  1.395 um, length 6 cm, thickness, roughness.
- `shg_wg_facet` (fiber_chip_coupler.edge): about 7 dB/facet TM00 at 1970 nm (measured), about 15 dB/facet TM20 at
  985 nm (author_estimate).
- Fab org_yale_university on all fabricated rows: author contributions name X. Liu (Yale) as the fabricator (p.9).
  Facility empty: Yale cleanroom and YINQE appear only in staff thanks (p.9).
- Not entered: simulation inputs kappa/2pi about 120 MHz and kappa_e/2pi about 75 MHz (p.7; the printed "total"
  120 MHz equals the intrinsic rate of Q_int 1.6e6 near 194 THz and the 1.55 pm label matches 120 + 75 MHz, so which
  rate is which is ambiguous); spans in octaves (1.5 / 1.3 / 1.2, p.4-5; no parameter); 3-dB phase-matching bandwidth
  about 0.8 nm (registry gap below); TM20 loss about 6 dB/cm (model match, and no loss parameter on
  frequency_converter) and about 2 dB/cm at 780 nm (cited, ref. S8); f-2f beat SNR 10 dB at 1 MHz RBW and f_ceo near
  30.8 GHz (system results, Fig. 5); soliton lifetime 20 ns -> > 2 s (setup result); modelled phase-matching width
  about 1.38 um; noise-state comb siblings (R 50 um 2.4 / 2.5 um, about 440 GHz label, Fig. S2(c); R 100 um 3.3 um,
  Fig. S3(a)): no soliton, only a spacing label shared with the panel, no rows; f-2f setup RF parts (Fig. S6).
- Judgment calls:
  1. Q_int rows `author_estimate`: "extracted from a Lorentz fit ... at under-coupled conditions" states the regime
     but shows no data deciding it.
  2. `linewidth_pm` 1.55 / 0.95 pm `measured` from the figure labels on the fitted resonances; loaded vs intrinsic not
     stated in the paper (the arithmetic above suggests loaded).
  3. Repetition rates `measured` with `approx` ("estimated to be around 433 GHz", read from the measured spectra);
     `repetition_rate_ghz` rather than `channel_spacing_ghz` because the paper calls it the repetition rate and gives
     sech2 pulse durations.
  4. D2 stored on the ring row (resonator property), `derived` for the MHz -> kHz conversion.
  5. Film roughness (0.2 nm rms, AFM on the wafer) put on the two ring rows and the SHG row; not on the comb rows
     (parameter not allowed for laser).
  6. SHG output `ref_plane unspecified`: printed "off-chip", collection optics of the SHG path not stated.
  7. R 100 um Q wavelength 1533.85 nm `wavelength_inferred` (zoom axis only); R 50 um "around 1542 nm" is stated.

## lit:aalto2019 (JSTQE 2019, VTT open-access 3 um SOI platform overview): 15 components / 37 metrics

- Waveguides: `rib_wg_w3` 0.1 dB/cm and `strip_wg_w2` 0.15 dB/cm at 1550 nm (author_estimate, no data shown),
  widths, 3 um SOI.
- `awg_1x4_pi` (wdm.awg): average channel IL 3.5 dB, crosstalk 25 dB (Fig. 4), 4 outputs.
- `echelle` (wdm.eg): IL 1-2 dB, crosstalk 28 dB (Fig. 5).
- `to_switch` (switch_fabric.other): power about 25 mW (best), crosstalk > 25 dB over > 50 nm and > 40 dB over about
  5 nm, excess loss < 0.5 dB, typical response 30 us, heater 50-100 um (all prose, author_estimate except geometry).
- `pin_switch` (switch_fabric.other): power < 5 mW (author_estimate).
- `ge_lateral_pin` (photodetector.ge_waveguide): 0.9 A/W at 1510 nm (Fig. 9), about 1 uA -> 1000 nA dark at -1 V
  (derived), up to 40 GHz (author_estimate), width 1.5 um.
- `ge_apd` (photodetector.apd): 19 A/W at -44 V (best), 35 fF at -20 V (S11), 0.7 GHz.
- `mirror_54p7_al` (micro_optics.vertical_taper): about 1.8 dB (author_estimate), 20 deg fiber angle (schematic label).
- `tir_mirror_45` (micro_optics.vertical_taper): facet-in / mirror-out 1.1-1.5 dB fiber-to-fiber (Fig. 12), mirror
  coupling < 0.5 dB (derived, the authors' own difference conclusion).
- Edge coupling: `polished_facet_lensed` 1.0-1.4 dB per facet (loopback_half, derived); `facet_lensed_2p5` about
  1.5 dB incl. lensed-fiber loss; `taper_w11_ssmf` about 5 dB (+ 11 um facet width); `untapered_ssmf` about 7 dB (all
  three author_estimate).
- `interposer_12um_ssc` (fiber_chip_coupler.edge): SSMF -> interposer -> lensed fiber 2.6-4.1 dB over 1250-1650 nm
  (Fig. 16, extracted_from_figure +/-0.2 dB), pitch 250 um, length 3.8 mm.
- Fab / facility / process: fab org_vtt_technical_research_centre_of_finland on all 15 rows; facility
  org_micronova_nanofabrication_centre on the 14 rows of the 3 um platform ("All the individual processing steps and
  the whole process integration have been developed in the Micronova clean room facility", p.7); `process_name`
  "VTT 3 um SOI platform" (printed "3 um SOI platform that is openly available from VTT", "VTT 3 um SOI platform",
  p.1 / p.5), "VTT 3 um SOI platform, dedicated R&D run" on the Ge PD and mirror rows (p.7 states these came from
  dedicated R&D runs; the other results "mostly" from MPW runs, not stated per device).
- Not entered (cited, D259 / rule 3 style, attributed by the text to references): Euler bends with effective radii
  down to 1.3 um and TIR mirrors 0.1 dB/90 deg (refs. 4-7), 1.5 m spirals in about 4 mm2 (ref. 8), MMI ring Q up to
  2e4 and finesse 16 (ref. 21), lattice filters < 0.2 dB per MZI (ref. 23), Fig. 6 tapered-MMI responses (assigned
  to ref. 26), linewidth tolerance up to 200 nm (refs. 21, 23), grating-coupler values (refs. 34-36), lateral PD
  35 GHz expectation (refs. 31-32), Faraday rotation (ref. 39). Also not entered: power handling > 1 W (stated for the
  platform's waveguides in general, no single row), AR-coating facet reflectivity < 0.5 % / < 0.1 % (capability
  statement, no parameter on the edge class for a reflectance in %), simulated about 1 mW undercut heater, 2.5 MHz
  PIN switching speed (no parameter), APD punch-through about -10 V (no parameter), 5.5 dB interposer improvement (no
  parameter), echelle port count (1 x 4 in the Fig. 3 caption, 1 x 5 in the Fig. 5 caption).
- Judgment calls:
  1. Fab VTT on the platform rows from "VTT's foundry-enabled PIC platform" + "chips fabricated in MPW runs" /
     "dedicated R&D runs" of that platform (p.1, p.7) and the VTT-only author list; the interposer fab VTT is
     borderline (only "we are ... improving the 12 um SOI interposer fabrication process", p.7) and it has no
     facility (the Micronova sentence covers the 3 um SOI runs).
  2. Facility Micronova read from "developed in the Micronova clean room facility" (shared by VTT, Aalto University
     and companies) as the place where the processing is done.
  3. Basis split: values with a figure or an explicit "measured" sentence -> measured; prose capability statements
     ("demonstrated so far", "has been demonstrated", "reached up to", "approx.") with no data and no attribution ->
     author_estimate, origin not stated (velha2016 PDK precedent).
  4. The 40 GHz lateral-PD bandwidth sits on the 1.5 um lateral PIN row although the paper does not tie it to that
     device (only one lateral row exists); the note says so. Auditor may prefer notes only.
  5. Both mirrors as `micro_optics.vertical_taper` (deng2020 45 deg mirror precedent); the 12 um interposer as
     `fiber_chip_coupler.edge` (the paper calls it an SSC) rather than `fiber_interface.other`.
  6. Four separate edge rows: polished reference facets (Fig. 12), a lensed-fiber statement with unstated facet type,
     the 11 um tapered facet and the untapered facet (SSMF); merging them would assume facet identity.
  7. Wavelength of the AWG / echelle values inferred from the plot axes (1540-1560 / 1530-1560 nm).
- Registry gaps: none beyond those listed under the other papers; possible alias "Micronova clean room facility" for
  org_micronova_nanofabrication_centre (printed p.7).

## lit:chen2016f (PTL 2016, 8-channel thermally reconfigurable OADM on SOI): 5 components / 31 metrics

- `roadm_8ch` (wdm.other): on-chip loss about 15 dB express / about 7 dB add-drop (de_embedded, normalized to a
  straight waveguide), dropped-channel suppression > 20 dB, 8 channels, footprint 770 x 880 um (derived).
- `awg_8x8` (wdm.awg): center-channel excess loss about 7 dB (includes one switch, stated < 1 dB), crosstalk about
  12-18 dB, 1-dB bandwidth about 0.6 nm, design 3.2 nm / 400 GHz (author_estimate), order 30, L_FPR 100 um, I/O and
  array end separations 3.69 / 1.6 um, 8 x 8, footprint 190 x 440 um (derived).
- `mzs_bent_dc` (switch_fabric.other): excess loss < 1 dB and ER > 20 dB over 1553-1580 nm, switching power about
  18.5 mW (p_pi_mw), DC gap 110 nm, widths 510 nm, coupler length about 37 um, Ti heater 100 nm x 2 um.
- `strip_wg` (waveguide_platform.straight): about 2.2 dB/cm TE, 500 x 220 nm, 1 um cladding.
- `te_gc` (fiber_chip_coupler.grating): 4.5 dB per coupler at its (unprinted) peak wavelength.
- Fab / facility empty: passive fabrication sentences, no org named; all authors at Zhejiang University; funding only.
- Not entered: the expected switch performance over about 150 nm and the bent-coupler 50:50 over about 150 nm (from
  the authors' ref. 25); about 0.5 nm AWG-to-AWG misalignment and its estimated about 1.5 dB penalty (no parameter);
  bend radii R1 35 / R2 35.62 um, coupling angle 22 deg, arm separation 45 um (no allowed parameter on
  switch_fabric; in component notes).
- Judgment calls:
  1. ROADM as `wdm.other` (AWG-based reconfigurable add-drop multiplexer) with the AWG as its own `wdm.awg` row;
     precedents classed ring- and MZI-lattice ROADMs by filter technology (geng2009 wdm.mrr, vagionas2021
     wdm.cascaded_mzi), so `wdm.awg` for the ROADM is an alternative.
  2. AWG values come from AWG + switch paths; scope `per_component` with the switch in `includes`.
  3. Single 2x2 MZI switch element as `switch_fabric.other`; bent-coupler geometry (restated design of ref. 25) kept as
     geometry of this fabricated switch.
  4. Waveguide loss, GC loss and switching power have no stated wavelength: 1553-1580 nm (the measured band)
     `wavelength_inferred`; the switch ER / loss and the ROADM values are stated over that band.
  5. Channel spacing `author_estimate` (design statement, no measured spacing printed).

## lit:dai2006a (PTL 2006, polarization-insensitive Si-nanowire MMI design): 2 components / 19 metrics

- `mmi_1x2_pi` (splitter.mmi, design): excess loss about 0.25 dB TE / 0.22 dB TM at 1550 nm read off Fig. 5
  (simulated, +/-0.03 dB), PDL < 0.05 dB, width tolerance +/-45 nm TM / +/-34 nm TE (EL < 0.5 dB), MMI 3.86 x
  15.3 um, core 400 nm, taper 500 nm x 2 um, 2 outputs.
- `mmi_1x4_pi` (splitter.mmi, design): excess loss 0.12 dB TE / 0.23 dB TM, nonuniformity 0.054 / 0.02 dB, MMI 3.86 x
  7.65 um, core 400 nm, 4 outputs.
- Fab empty (simulation-only paper); platform soi (Si on SiO2 insulator, air cladding).
- Not entered: 0.5-dB bandwidths about 66 nm TE / 71 nm TM (registry gap); length tolerances +/-330 nm TM / +/-280 nm
  TE (registry gap); "thick (e.g., 2 um)" insulator (example only); Fig. 2 / 3 optimal widths for other core heights.
- Judgment calls:
  1. The 1x2 excess loss is not printed in the text; entered from the Fig. 5 curve at the stated 1.55 um design
     wavelength (simulated, reading uncertainty in notes).
  2. The 1x4 MMI width 3.86 um is taken from the text's statement that the same MMI section with a shorter length
     gives the 1x4 splitter.

## Missing fab / facility orgs

None: org_yale_university, org_vtt_technical_research_centre_of_finland and org_micronova_nanofabrication_centre
exist. Alias candidate: "Micronova clean room facility" (lit:aalto2019 p.7, facility role) ->
org_micronova_nanofabrication_centre. ePIXfab is named only as the historical launch channel of the platform's MPW
access (p.7), not for these chips: not entered.

## Registry gaps (skipped value + locator + proposed definition)

1. `bw_0p5db_nm` on `splitter`: dai2006a 0.5-dB bandwidth about 66 nm TE / 71 nm TM of the 1x2 MMI design (p.3).
   Definition as on wdm / fiber_chip_coupler: full width where the transmission / excess loss stays within 0.5 dB of
   its best value.
2. `length_tolerance_nm` (splitter, crossing, mode_converter, polarization, wdm): dai2006a MMI length window +/-330 nm
   TM / +/-280 nm TE for EL < 0.5 dB (p.3). Proposed: deviation window of a longitudinal dimension (MMI / taper /
   coupler length; which in condition) within which the stated criterion holds, +/- or asymmetric as printed.
3. `bw_3db_nm` on `frequency_converter`: liu2021e 3-dB phase-matching bandwidth about 0.8 nm of the 6 cm SHG
   waveguide (p.5, Fig. 4(b) inset). Proposed: full width at half maximum of the phase-matching (SH power vs
   fundamental wavelength) curve, fundamental wavelength axis.
4. `prop_loss_db_per_cm` on `frequency_converter` (mode in `mode`): liu2021e TM20 loss about 6 dB/cm from the model
   match of the SHG efficiency (p.15, author_estimate).
