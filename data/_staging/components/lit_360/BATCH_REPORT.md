# lit_360 batch report

Distilled 2026-11-30. Papers: lit:doerr2015, lit:geng2009, lit:belt2013, lit:novoselov2004.
Totals: 27 components, 153 metric rows (geng2009 13 / 121, belt2013 14 / 32, doerr2015 0, novoselov2004 0).
Validator: `merge_component_staging.py data/_staging/components/lit_360 --dry-run` -> +27 components, +153 metrics,
0 errors (the two WARN lines name rows of other batches). verified_on 2026-11-30.

Page-1 titles match the source rows for all four texts; no correction / erratum, no garbled text layer.
novoselov2004 is the arXiv version (cond-mat/0410550) of the Science 2004 paper of the source row: kept as the same work
(D433 precedent); it has no in-scope component (below).

| paper | components | metric rows |
|---|---|---|
| doerr2015 | 0 | 0 |
| geng2009 | 13 | 121 |
| belt2013 | 14 | 32 |
| novoselov2004 | 0 | 0 |

## lit:doerr2015 (Silicon photonic integration in telecommunications, Front. Phys. 2015, review): 0 components

- Review article, single author (Acacia Communications). Every device figure and value comes with a citation: SSC
  (Fig. 8, ref. [9]), polarization splitters (Fig. 9, refs. [10-13]), modulation isolator ~3 dB (Fig. 12, ref. [35]),
  sparse-FDTD PBS (Fig. 13, ref. [39]), 8-channel CWDM receiver with responsivity plot (Fig. 15, ref. [41]), InP DP
  modulator (Fig. 17, ref. [42]), single-chip coherent transceiver < 5 W, -5 to 80 C (Figs. 25-27, ref. [4], the author's
  own OFC 2014 paper, D259 / D408). Rule 3: not entered.
- Generic statements not entered: "coupling losses less than 1.5 dB are readily achievable" (p.4), typical propagation
  losses per waveguide family in Fig. 6 (~2 / ~1 / ~0.2 / ~0.1 / ~0.008 / ~0.003 dB/cm, p.4; no specific device),
  typical VpiL 2 / ~0.2 V-cm (p.5; EO modulator values, rule 2, and not own devices).
- Fig. 16 PAM eyes from "a silicon photonics modulator" (no citation) is a modulator result (EO atlas scope, rule 2)
  with no printed metric.
- No fab / facility orgs.

## lit:novoselov2004 (Electric Field Effect in Atomically Thin Carbon Films, arXiv cond-mat/0410550 of Science 2004): 0 components

- Graphene field-effect transistor transport paper (carrier density, mobility, ballistic transport). No optical
  component, no wavelength, no waveguide or detector: out of the atlas scope (D411). Nothing entered.

## lit:geng2009 (Four-channel ROADM based on photonic wire waveguide, Opt. Express 2009): 13 components, 121 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_geng2009_roadm_4ch | wdm.mrr | 57 |
| cmp_lit_geng2009_ti_heater | phase_shifter.thermo_optic | 6 |
| cmp_lit_geng2009_ssc_inverse_taper | fiber_chip_coupler.edge | 4 |
| cmp_lit_geng2009_direct_crossing | crossing.other | 1 |
| cmp_lit_geng2009_si_wire_300 | waveguide_platform.straight | 5 |
| cmp_lit_geng2009_mrr_test_gap280 ... gap420 (8 rows) | resonator.ring | 6 each |

- Fab: org_institute_of_semiconductors_chinese_academy_of_sciences on all rows: "We designed and fabricated" (p.1
  abstract), all authors at that institute (rule 12). Process described as 8-inch SOI, 248-nm DUV lithography, ICP etch
  (p.7): no named process, `process_name` empty. Acknowledgments list grants only: no facility.
- ROADM (wdm.mrr): Table 1 (p.13) entered as conditions of one device (rule 9): 13 3-dB bandwidths, 13 "minimum
  insertion loss" values (scope fiber_to_fiber, statistic best), 8 interband crosstalks, 5 minimum through crosstalks;
  plus measured FSR ~17 nm, simulated FSR ~17 nm (3D FDTD), tuning range ~17 nm at 103.9 mW, tuning efficiency
  161.6 pm/mW (derived from the printed 6.187 mW/nm), design through-crosstalk 9-12.5 dB and drop loss 1.3-3 dB
  (simulated, S-matrix with assumed 3 dB/cm), drop loss ~3.7 dB (loss-budget term, author_estimate), through-crosstalk
  range ~4-14 dB over the four rings (Fig. 10), geometry (R = 5 um, gaps 380-420 nm, 300 x 300 nm core, 2 um BOX,
  1.2 um SL cladding, ~4 mm length, ~1 x 0.5 mm2 footprint).
- Heater row (D396 cross-note): rise / fall 21.5 / 19.5 us (Fig. 13; definition not stated), Ti 200 nm, 1.2 um
  heater-to-core gap.
- SSC 2.9 dB per coupler, direct crossing ~3.5 dB, waveguide 3.0 dB/cm (1.2 dB / 4 mm): all `author_estimate`
  (loss-budget terms of unstated origin, rule 4); SSC tip 180 nm, length 200 um.
- Test MRRs (gap 280-420 nm, "fabricated using the same process", p.8): `resonator.ring` (D400 / D420 test series),
  one row per gap; drop-port 3-dB bandwidths for TE 1543 / 1561 nm and TM 1538 / 1555 nm read from the experimental
  markers of Fig. 8 via the PDF vector paths (+/- 0.01 nm, `extracted_from_figure`).

Not entered (and why):
- Simulated 3-dB bandwidth curves of Fig. 8 and Figs. 2-3 (design curves; the ROADM design ranges are entered).
- Fig. 7 drop-port spectra of the test rings: per-ring insertion-loss peaks not printed, axis includes fiber coupling.
- "Minimum polarization shift of the resonant wavelength about 5.5 nm" (p.8): series-level, not tied to one ring, and
  `pd_wavelength_shift_nm` is wdm-only (registry gap 3).
- Design coupling coefficient 0.09-0.11 (printed "0.9 to 0.11", p.6) and Fig. 2 coupling coefficients: amplitude
  coupling per round trip, no registry parameter.
- "Tuning speed about 24.4 kHz" (p.12): equals 1 / (21.5 + 19.5 us), not a 3-dB bandwidth (bw3db_khz).
- Thermo-optic polarization rotation (Fig. 14, TE peak ~11 dB above TM at 1.2 V): no component parameter.
- Effective index 2.127 vs separate-layer thickness (Fig. 5(b), 3D BPM): design-study value of a waveguide-metal
  stack, not of a fabricated component (could be `effective_index` simulated on the heater row if the auditor wants it).
- Introduction values of other works (4.18 nm, 26.6 mW/nm, ref. [8]) and the heater design of ref. [47] (rule 3).
- Missing orgs: none.

## lit:belt2013 (Sidewall gratings in ultra-low-loss Si3N4 planar waveguides, Opt. Express 2013): 14 components, 32 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_belt2013_si3n4_wg_100nm | waveguide_platform.straight | 6 |
| cmp_lit_belt2013_sg_l200_dw1p2 / dw2p0 / dw2p8 | reflector.bragg | 2 each |
| cmp_lit_belt2013_sg_l1000_dw0p4 ... dw4p0 (10 rows) | reflector.bragg | 2 each |

- Fab: org_aurrion on all rows, borderline (D84b): "The authors thank Aurrion, Inc. for their assistance in fabricating
  the samples" (p.8). The process sentence names only "a CMOS foundry using 248 nm stepper lithography on 200 mm
  silicon substrates" (p.2), foundry not named: `process_name` empty. All authors at UCSB, passive fabrication wording,
  no facility.
- Waveguide: TE loss "monotonically decreased from 5.5 to 2.7 dB/m" over 1540-1570 nm, OBR on a separate 2 m spiral
  (p.2): two rows 0.055 dB/cm at 1540 nm and 0.027 dB/cm at 1570 nm (`derived`, dB/m / 100, method ofdr); core 100 nm,
  width 2.8 um, 15 um lower oxide, 2 m length.
- 200 um gratings (Fig. 3, p.4): stopband centres 1558.3 / 1557.8 / 1556.8 nm for 1.2 / 2.0 / 2.8 um width difference
  (`measured`). The fourth Fig. 3 grating (0.4 um) has no stated value: no row.
- 1000 um gratings (Fig. 5, p.6), one row per width difference 0.4-4.0 um: kappa read from the "Measured Data"
  markers (`extracted_from_figure`, +/- 2 cm-1: 16, 26, 72, 99, 141, 180, 224, 262, 311 cm-1); the 1.2 um grating keeps
  the printed 43.2 cm-1 of the Fig. 4 legend (`derived`: coupled-mode fit with a constant-index assumption; the Fig. 5
  marker reads ~44). Set ranges (kappa 13-310 cm-1, bandwidth 87 GHz-2.0 THz) are in notes (D552 / D592).

Not entered (and why):
- Grating bandwidths in GHz / THz (Fig. 5 right axis, 87 GHz-2.0 THz): no frequency-width parameter for reflector
  (registry gap 1); not converted to nm.
- Width difference per grating (0.4-4 um): `sidewall_corrugation_depth_nm` forbids halving a full wide-minus-narrow
  difference; kept in label / core_material (registry gap 2).
- Periods 520 / 530 nm (family-level, per-grating period not stated), duty cycle ~0.81 (SEM of Fig. 1(b), grating
  identity not stated, D159) and 0.84 (fit), Fig. 6 measured average effective index vs width difference (grating length
  not stated, D159): component notes.
- Absolute reflectivity, grating loss and fiber coupling loss: the paper states it could not measure them (p.4); the
  25 dB excess-loss split (12 dB system, < 1 dB waveguide, 13 dB remainder) is not separable per component.
- 0.8-0.3 dB/m with a 40 nm core (ref. [11], rule 3); prior-art values in the introduction (0.12 nm, 4.5 cm-1, ref. [10]).
- Missing orgs: none (the CMOS foundry is unnamed).

## Judgment calls for the auditor

1. belt2013 fab org_aurrion from an acknowledgment of "assistance in fabricating the samples" (D84b borderline) while
   the foundry itself is unnamed.
2. belt2013 per-design Fig. 5 reads (10 rows) with the 0.4 um conflict: marker ~16 cm-1 vs the text range start
   13 cm-1 / 87 GHz (kept as read, D417 note). Alternative: enter 13 on the 0.4 um row as the printed endpoint.
3. belt2013 kappa 43.2 cm-1 basis `derived` (theory-curve parameter in the Fig. 4 legend) vs `measured`.
4. belt2013 loss endpoints assigned to 1540 / 1570 nm from "monotonically decreased from 5.5 to 2.7 dB/m" (two rows
   instead of one range row).
5. geng2009 Table 1 "interband crosstalk" (taken at the 1.6-nm channel interval) entered as `crosstalk_adjacent_db`;
   "minimum through crosstalk" as `crosstalk_db` (statistic best) with the type in condition.
6. geng2009 input-to-output minimum IL: Table 1 16.2 dB entered; text says about 21 dB and Fig. 10 baseline is ~-21 dB
   (D417 conflict note). Alternative: delete (D159-style) or enter the text value.
7. geng2009 insertion-loss / crossing / SSC / waveguide rows carry `band c_band` with `wavelength_inferred true`
   (spectra 1540-1565 nm, "half C-band" p.14).
8. geng2009 separate `phase_shifter.thermo_optic` heater row for rise / fall times (not allowed on wdm), D396 cross-note.
9. geng2009 test rings as `resonator.ring` (D400 / D420); simulated Fig. 8 curves not entered.

## Registry gaps

1. Reflector bandwidth in frequency: belt2013 grating bandwidth 87 GHz to 2.0 THz (p.5; per-grating values on the
   Fig. 5 right axis, p.6). Proposed `stopband_width_ghz` (reflector): full reflection / stopband width in frequency at
   the stated level (level, or "definition not stated", in condition); or allow `bw_3db_ghz` for reflector when the
   width is a 3-dB width.
2. Sidewall-grating width difference: belt2013 0.4-4 um per grating (p.3, p.6 Fig. 5). Proposed `width_difference_nm`
   (reflector, wdm, laser): full wide-minus-narrow lateral width difference of a sidewall / rectangular grating, as printed
   (per-side depth stays `sidewall_corrugation_depth_nm`).
3. Polarization-dependent resonance shift of a resonator: geng2009 test MRRs "minimum polarization shift about 5.5 nm"
   (p.8, series-level). Proposed: allow `pd_wavelength_shift_nm` for resonator (TE / TM resonance separation, which ring
   and statistic in condition).
