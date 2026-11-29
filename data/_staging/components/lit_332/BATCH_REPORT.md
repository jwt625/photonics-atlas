# lit_332 batch report

Date: 2026-11-29. Papers: lit:qiang2018, lit:lu2019b, lit:guo2018, lit:chu2005. Totals: 16 components, 74 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_332 --dry-run` -> +16 components, +74 metrics, 0 errors
(the 2 warnings it prints are in other batches: guo2024a, ni2025b).

Page-1 check: qiang2018 = arXiv v1 1809.09791, same title as the source row. lu2019b = arXiv v1 1903.02598, same
title. guo2018 = arXiv v2 1704.02478, p.1 title "Mid-infrared frequency comb generation with silicon nitride
nano-photonic waveguides" (differs from the source-row title; same work and author group incl. H. Guo, same subject:
dispersive-wave mid-IR comb in Si3N4 waveguides). Accepted as the preprint of the journal paper (D430 / D433); journal
versions unread. chu2005 = Optics Express journal PDF, same title. No correction / erratum.

## lit:qiang2018 (5 components / 18 metrics)

- `si_wire_500nm` waveguide_platform.straight: 3 dB/cm (author_estimate, no method printed, D76), 500 x 220 nm, 2 um BOX.
- `mmi_2x2` splitter.mmi: ~0.3 dB printed as "insertion loss" of a 50:50 MMI, entered as excess_loss_db per_component
  (author_estimate, origin not stated); n_inputs / n_outputs 2 from the Fig. S4(a) schematic.
- `tin_heater_ps` phase_shifter.thermo_optic: P_pi 28.5 mW derived from the printed ~57 mW per 2 pi; resistance ~800 ohm
  (typical, I-V fit) and ~580 ohm (the 4 pump-filter heaters); MZI extinction up to 30 dB; TiN heater 180 x 2.5 um x 120 nm.
- `pump_filter_amzi` wdm.cascaded_mzi: pump extinction up to ~28 dB at 1550.8 nm; arm-length difference 54 um.
- `te_gc` fiber_chip_coupler.grating: 13 dB fiber_to_fiber (two GCs through a long straight reference waveguide,
  measured) and 6.5 dB loopback_half (derived).
- Fab: org_astar_ime ("fabricated using a 248 nm lithography at the IME foundry", p.13 App. C); process_name
  "IME foundry, 248 nm lithography". No acknowledgments section, no facility.
- Not entered: SFWM spiral photon-pair sources (photon-pair / coincidence metrics not registry parameters, D250);
  quantum process fidelities; chip footprint 7.1 x 1.9 mm (no row for the processor as a whole: no registry
  performance parameter); current for 2 pi < 10 mA (no parameter); phase-shifter loss "ignorable" (qualitative);
  MMI split "close to 50:50" (assumed); residual pump 0.475 mW after the filter (includes other path losses); fit
  coefficients phi1 / phi0; off-chip DWDM filters (1.89 / 2.88 dB, >= 45 dB isolation), EDFA, SNSPDs (setup, rule 13).
- Judgment calls: (1) MZI extinction "up to 30 dB" sits in a sentence citing ref. 16 (the authors' own 60 dB MZI
  paper) but says "we measured that such an independent MZI in our device"; entered as measured, flagged (D80i). (2)
  The 580 ohm heaters are kept on the phase-shifter row with a condition; the paper does not say whether their geometry
  differs. (3) Phase-shifter count: 58 (abstract, p.3) vs 62 (p.13-14), noted. (4) The ~28 dB filter extinction and
  the 30 dB MZI extinction use qualifier le for "up to".

## lit:lu2019b (4 components / 23 metrics)

- `sin_ring_r25_dfwm` resonator.ring: loaded Q 2.77e5 / 3.04e5 / 1.17e5 (visible / pump / telecom TE1 modes,
  Lorentzian fits, measured); intrinsic Q 1.13e6 / 8.32e5 / 5.29e5 author_estimate (D403: coupling regime stated "as
  designed", not shown to be determined from the data); geometry RR 25 um, RW 1150 nm, H 500 nm, 3 um BOX, pulley
  560 nm / straight 1120 nm buses, pulley length 33 um, gaps 170 / 425 nm (Fig. 2(c) parameters, which Fig. 3(a) says
  the device uses), all design_target.
- `dfwm_translator` frequency_converter.other (D396 function row, lu2019a structure): translation efficiency 30.1 %
  at 329 uW (photon-flux 12.8 %), 7.5 % at 165 uW (linear fit), 24 % in the effective-chi(2) re-expression, all derived
  (on-chip powers calibrated with measured facet / dichroic losses, stone2022 precedent); 274 % projected at 1 mW
  author_estimate (fit beyond the 414 uW data range, D435).
- `facet_pulley_wg` / `facet_straight_wg` fiber_chip_coupler.edge: 3.33 / 2.92 / 2.97 dB per facet at 669.8 / 939.5 /
  1572.7 nm (measured, D167).
- Fab empty: Methods use passive verbs and name no org (D80b); "Cooperative Research Agreement between the University
  of Maryland and NIST-CNST" is funding (D80c). No author-contributions section in the preprint.
- Not entered: ~40 dB isolation of 1572.7 nm in the pulley waveguide and > 16 dB suppression of adjacent pair-spectrum
  mode sets (no parameter); finesse 5000 / FSR 1 THz / effective area 0.18 um2 (Supp. estimate assumptions and
  simulation); simulated Qc curves and Fig. 1(d) efficiency ratios; Table I and Fig. 5 values (other works, rule 3);
  dichroic filter (setup).
- Judgment call: the visible-mode Q is tied to 665.8 nm as printed in the Fig. 3(b) caption (the shaded resonance in
  Fig. 3(a) also sits near 665.8 nm), while the translated light is at 669.8 nm; kept as printed with a note (D417).

## lit:guo2018 (2 components / 5 metrics)

- `sin_dw_wg_h087` frequency_converter.other (population row, D165): conversion into the mid-IR (> 2.5 um) "ca.
  1 - 10 %" for the 0.87 um-high, 1.3-1.7 um-wide, 5 mm waveguides (measured, range, approx); core height 870 nm,
  width range, length 5000 um (derived, mm -> um).
- `inverse_taper_lensed_fiber` fiber_chip_coupler.edge: insertion loss < 3 dB at 1.55 um, scope unspecified (the paper
  does not say per facet / input only / both).
- Fab org_epfl + facility org_center_of_micronanotechnology: "All samples were fabricated and grown in the Center of
  MicroNanoTechnology (CMi) at EPFL" (p.7 Acknowledgments; D448, D83c).
- Not entered: the 2.3 um-high, 0.9-1.1 um-wide large-cross-section waveguides (no registry performance value: mid-IR
  power ~100 uW after the edge filter has no frequency_converter output-power parameter; DW tuning 2.5-4 um is
  simulated phase matching; sidewall ~85 deg is geometry only) -> no row; spectral span 0.56-3.6 um (no span parameter,
  D81); beatnote linewidth ~50 kHz and SNR > 70 / > 20 dB (comb coherence, no frequency_converter parameter); simulated
  soliton number, compression point, coherence g(1); pump laser (setup).
- Judgment call: the 1-10 % efficiency is entered as measured (from the Fig. 3(b) measured spectra) although the
  integration method / reference plane is not stated; an audit may prefer author_estimate.

## lit:chu2005 (5 components / 28 metrics)

- `to_mzi_switch_1x1` switch_fabric.other (D158 / D407): IL 15 / 22 dB fiber_to_fiber (TM / TE), max ER 27 / 19 dB,
  P_pi ~90 mW (both polarizations), xt_bandwidth > 15 nm at ER > 20 dB (TM) / > 15 dB (TE) (extinction-ratio level,
  nikbakht2022 / zanzi2019 precedent), rise / fall ~100 us (typical; 10-90 % not defined), footprint 9100 um2 (derived).
- `to_mzi_switch_1x2` switch_fabric.other: IL ~15 dB, ER > 30 dB (TM), switching power 90 mW derived (170 - 80 mW,
  D80a), footprint 2550 um2 (derived).
- `si_wire_300nm` waveguide_platform.straight: ~20 / ~25 dB/cm (TM / TE; printed 2 / 2.5 dB/mm; loss-breakdown terms,
  author_estimate); 300 x 300 nm core, 1 um BOX, 1 um upper SiO2.
- `si_wire_bend` waveguide_platform.bend: < 0.1 dB per 90 deg (5 or 10 um radius, author_estimate).
- `facet_tapered_fiber` fiber_chip_coupler.edge: ~6 / ~8 dB per facet (TM / TE, loss-breakdown terms, author_estimate).
- Fab empty: "the 1 x 1 and 1 x 2 switches we fabricated" with authors at OITDA, NEC and the University of Tokyo
  (ambiguous own org, D72 / D80b). Acknowledgments name only funding programs (NEDO, MEXT): no facility.
- Not entered: 1x4 switch (only qualitative switching + footprint 190 x 75 um: geometry-only, no row); heater
  resistances 30 ohm (1x1) and 100 ohm (1x2 / 1x4) (heater_resistance_ohm not allowed for switch_fabric, in notes);
  Y-splitter (~7 um, angle > 4.8 deg) and DC (~5 um, 300 nm spacing) sub-components (no own performance values); MZI arm
  length 40 um (notes; length_um would mean device length); reduction projections (3 dB/cm, < 0.5 dB/facet, < 2 dB,
  10-30 mW, < 10 us: projections / cited); Espinola values (cited, rule 3).
- Wavelength: the loss-breakdown values (propagation, facet, bend) carry no own wavelength; 1550 nm entered with
  wavelength_inferred (paragraph of the 1550 nm measurement).

## Missing fab / facility orgs

None. All needed orgs exist (org_astar_ime via alias "IME"; org_epfl; org_center_of_micronanotechnology). chu2005
affiliations (OITDA, NEC, University of Tokyo NCRC) are not fab / facility roles.

## Registry gaps (skipped values)

- heater_resistance_ohm on switch_fabric: chu2005 30 ohm (1x1) and 100 ohm (1x2), p.3 (already on the owner list,
  DevLog-007 lit_76 / lit_253 rulings).
- Output power for frequency_converter (e.g. `output_power_mw`, on-chip / filtered generated power as defined by the
  paper): guo2018 ~100 uW mid-IR power after the 2.5 um edge filter, p.5 / p.6 Fig. 4(b) (stone2022 gap repeated).
- Comb / beatnote coherence for frequency_converter (repetition-beatnote linewidth, kHz): guo2018 ~50 kHz, p.5;
  candidate only, definition varies.
- Wavelength-selective port isolation of a multi-bus resonator (dB): lu2019b ~40 dB at 1572.7 nm in the pulley
  waveguide, p.5; candidate only.
