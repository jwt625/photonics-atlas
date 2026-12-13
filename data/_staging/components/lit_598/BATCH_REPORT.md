# lit_598 batch report

Distilled 2026-12-12. Papers: lit:zhao2020a, lit:nah2015, lit:xiong2017, lit:baudot2014. Totals: 13 components, 70 metric rows, 0 attributes.
Validation: `merge_component_staging.py data/_staging/components/lit_598 --dry-run` -> +13 components, +70 metrics, errors 0 (the 5 WARN lines concern merged rows of other papers).
Page-1 titles of all four cached texts match their source rows; no correction / erratum files; clean text layers (values checked against page renders for baudot2014 p.2 and xiong2017 p.3).

## lit:baudot2014 (GFP 2014, ThD1): 6 components / 13 metrics

- `cmp_lit_baudot2014_spgc_1490_dsoi` (fiber_chip_coupler.grating, soi): IL 1.05 dB median and 0.85 dB best at 1490 nm (measured, wafer_prober, per_coupler); core 310 nm (design_target); BOX1 0.74 um (derived, TEM label 740 nm, Fig. 2(b)).
- `cmp_lit_baudot2014_spgc_1490_soi` (reference on standard SOI): IL ~1.65 dB, extracted_from_figure (Fig. 3(a), +/-0.05 dB), consistent with the stated 0.6 dB gain.
- `cmp_lit_baudot2014_spgc_1310_dsoi`: IL 1.37 dB median, 1.15 dB best at 1310 nm; core 310 nm.
- `cmp_lit_baudot2014_psgc_1490_dsoi` (2D PSGC): IL 2.2 dB at 1490 nm (statistic not stated); core 310 nm.
- `cmp_lit_baudot2014_psgc_1490_soi` (reference): IL ~2.8 dB, extracted_from_figure (Fig. 5).
- `cmp_lit_baudot2014_psgc_1310_dsoi`: IL 2.89 dB at 1310 nm (statistic not stated); core 310 nm.

Not entered and why:
- FDTD-predicted mean gain ~0.6 dB and the measured 0.6 dB gain: differences, no parameter (in notes).
- Calculated Bragg reflectivity spectra (Fig. 1, 8 deg off normal): part of the coupler's substrate; reflectivity_pct is not allowed for fiber_chip_coupler, and the paper prints no number.
- Poly-Si 86 nm and BOX2 290 nm layer thicknesses: no parameter for a reflector layer under the BOX (in core_material).
- Fig. 7 benchmark points: other works (rule 3).
- SOI reference thickness: not stated for the standard wafers (no core row on the two reference components).

Judgment calls:
- Scope per_coupler with method wafer_prober: the paper calls the values "grating coupler insertion loss" (axis "peak loss"; Fig. 5 axis "System peak loss"); how the coupler was isolated is not stated (note on every row; precedent: per-coupler rows with separation not stated).
- Wavelength = the design wavelength the text ties to each value (1490 / 1310 nm), not inferred; the Fig. 3(b) peak sits near 1485 nm (noted).
- SOI reference rows added as separate components (different substrate stack = different physical design) with figure-read values.
- Fab empty: "fabricated on DSOI substrates using 193nm lithography [2]" is passive with no org; the substrate steps are first person but the authors sit at STMicroelectronics, SunEdison and Luxtera (no single own org). process_name empty (only a cited process, ref. 2).

Missing orgs: none needed (no fab / facility statement). Registry gaps: none.

## lit:nah2015 (ECTC 2015): 1 component / 1 metric

- `cmp_lit_nah2015_flipchip_self_align_xyz` (chip_chip_coupler.butt, platform empty, test_structure true): placement_error_um < 1 (author_estimate, printed "submicron accuracy" in XYZ, p.4 Fig. 7, p.6).

Not entered and why:
- No optical measurement: test vehicles use silicon laser placeholder chips; no coupling loss.
- Re-alignment range > 25 um (intentional offset), chip motion > 100 um, alignment time ~1 s, cleave +/-15 um and pick-and-place +/-10 um tolerances: process / tool facts, no parameter (in notes).
- Modeled solder-gap process window ~+/-0.5 um (~5 % plating control), Fig. 9: model result, no parameter (in notes).
- YZ-only variant (edge butting + standoffs): qualitative only, no separate row (in notes).

Judgment calls:
- Class chip_chip_coupler.butt for a laser-to-PIC flip-chip self-alignment test vehicle with no optical result; scope kept because the paper's purpose is laser-to-waveguide butt alignment. The coordinator may prefer to drop it (only one bound, author_estimate; precedent urata2022 "sub-micron accuracy" entered the same way).
- Basis author_estimate: submicron accuracy is inferred from contact on the stops in IR and SEM images, no measured offset printed.
- Fab org_ibm_watson: first-person "we made three different types of samples" (p.2), all six authors at IBM T. J. Watson Research Center. Borderline (assembly, not wafer fab); flag for the audit. Staff thanks for electroplating and dicing are not a facility.
- Platform empty: the substrate waveguides are "dielectric stacks with embedded single-mode waveguides", materials not stated.

Missing orgs: none. Registry gaps: none proposed (process window of a solder gap is a one-off).

## lit:xiong2017 (Optica 4, 1098, 2017): 4 components / 43 metrics

- `cmp_lit_xiong2017_two_mode_switch` (switch_fabric.other, soi): 31 metrics.
  - IL per routing path at 1550 nm in bar (0.98 V) / cross (1.22 V) states: 3.5, 4.2, 2.6, 4.8 dB; idle (0 V): 4.5, 6.5, 5.1, 6.5 dB. Scope de_embedded (grating-coupler loss subtracted by the authors, multiplexer included), basis derived.
  - IL over 1530-1570 nm: bar < 3.5 dB, cross < 5.5 dB (derived, de_embedded).
  - Crosstalk over 1530-1570 nm: bar > 17.5 (TE0), > 27.5 (TE1), cross > 14.5 dB (measured; XT = Px/Pin as defined on p.2).
  - Switching ER at 1550 nm: TE0 bar 14.7, cross 21.7; TE1 bar 12.5, cross 23.1 dB (measured, Fig. 5(a)-(b)).
  - rise_time_us < 0.0025 (derived from "switching time (10%-90%) less than 2.5 ns").
  - power_consumption_w 0.0064 (bar) and 0.0268 (cross), derived from mW.
  - Simulated (EME, no propagation loss, no multiplexer): IL < 0.3 / < 0.2 dB, crosstalk > 36 / 33 / 26 dB, ER > 27 / > 32 dB over 1530-1570 nm.
  - Geometry: core 220 nm, branch width 500 nm, stem width 1200 nm (derived from 1.2 um), footprint 180000 um2 (derived, 0.3 x 0.6 mm incl. pads and multiplexer).
- `cmp_lit_xiong2017_pn_phase_shifter` (phase_shifter.other, soi_rib): v_pi_v 0.24 V (measured, at 0.98 V bias, from the switch transfer); length 267 um, core 220 nm, slab 90 nm (design_target).
- `cmp_lit_xiong2017_tdc_mode_mux` (mode_converter.mdm_mux, soi): IL ~1.5 dB per multiplexer over 1530-1570 nm (derived, half of the mux + demux test structure, per_component); widths 420-480 nm taper and 930 nm bus, gap 200 nm, coupling length 92.5 um (design_target).
- `cmp_lit_xiong2017_gc` (fiber_chip_coupler.grating, soi): IL ~6 dB per coupler at 1550 nm (measured: stated directly without method), 3-dB bandwidth ~30 nm, pitch 127 um.

Not entered and why:
- Y-junction 200 nm branch gap and its ~0.2 dB simulated added loss: gap_nm for switch_fabric is the gap of directional couplers; the loss is a sub-part estimate (in notes).
- MMI width 4.5 um, length 23.86 um, access tapers 500 nm -> 1.2 um over 10 um, S-bend radii 50 um: mmi_* / taper / bend-radius parameters are not allowed for switch_fabric or mode_converter bend radius (in core_material).
- Simulated ER / crosstalk vs phase-shifter loss (Fig. 6: 34 -> 10 dB, 21 dB degradation): model sweep of a hypothetical loss, in notes.
- BER power penalty < 0.5 dB at 1e-9, 10 Gb/s OOK, 200 kHz gating: link-level, no parameter (in notes).
- Heavily doped regions 750 nm from the waveguide edge, pad 80 x 80 um at 125 um spacing: no parameter / not optical.

Judgment calls:
- Carrier-injection mode switch as switch_fabric.other (single switch element; precedent for forward-biased p-i-n 2x2 switches), the PN phase shifter as a separate phase_shifter.other row (same chip, cross-noted) carrying Vpi.
- Basis derived for the de-embedded switch IL (authors' subtraction of their ~6 dB GC loss, arithmetic on own measurements); crosstalk and ER are ratios of the same normalized curves, kept measured.
- rise_time_us used for a "switching time (10%-90%)" that does not distinguish rise and fall (noted).
- Fab org_astar_ime + org_cmc_microsystems: acknowledgment names CMC for subsidizing and managing MPW fabrication at IME Singapore (MPW access provider + foundry). process_name "silicon photonics MPW, IME Singapore (via CMC Microsystems)".

Missing orgs: none. Registry gaps: none.

## lit:zhao2020a (JLT 2020, arXiv 2002.05885): 2 components / 13 metrics

- `cmp_lit_zhao2020a_apodized_gc_1d` (fiber_chip_coupler.grating, soi, design): CE 61.4 % simulated at 1550 nm TE; emission_rate_db_per_cm 1737-7817 (simulated, alpha 0.02-0.09 um^-1 field decay converted 2 x alpha x 10/ln10, Eq. 7 fixes field vs power); core 220 nm, BOX 2 um, etch 70 nm, minimum feature rule 80 nm, fiber angle 10 deg, grating length 17 um (design_target).
- `cmp_lit_zhao2020a_apodized_gc_2d_vortex` (fiber_chip_coupler.grating, soi, design): CE 57.6 % (3D FDTD) to an l = 1 Laguerre-Gaussian beam, 1550 nm inferred from the reused technology section; grating 20 x 20 um, core 220 nm, etch 70 nm.

Not entered and why:
- 62.4 % scattered upward (vortex design): fraction of the guided input power, which the directionality definition excludes; 92 % mode-matching efficiency: no parameter (both in notes).
- Theoretical efficiency upper bounds vs scattering-strength bounds, grating length and focusing-grating open angle (Fig. 6-8, 98-99 %): model curves, not a component.
- Focusing grating (Sec. VII): formalism only, no specific design or number.
- ~32 % vortex-beam efficiency of earlier work (refs. 17-18): cited (rule 3).
- Target Gaussian waist w0 = 5.2 um: design input of the target beam, kept in condition rather than as mfd_fiber_um.

Judgment calls:
- Pure theory / simulation paper: both rows row_kind design, fab empty.
- Method unspecified on the CE rows (the 1D post-verification simulation method is not named; the 2D one is FDTD, stated in condition).

Missing orgs: none. Registry gaps: none.

## Stopped on

Nothing; no other-paper or erratum files, no garbled text.
