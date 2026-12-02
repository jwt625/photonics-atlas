# lit_399 batch report

Distilled 2026-12-02. Papers: lit:xu2021f, lit:zheng2010, lit:he1998, lit:dwivedi2015. Totals: 20 components,
168 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_399 --dry-run` -> +20 components, +168 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all four papers (no erratum, no other paper). No merged or staged rows existed
for these papers. Text layers were clean; he1998 Table I and the core bandgap (lambda_g 1.0 um) were read from the page
renders (p.2-3); figure values come from the page renders and, for xu2021f Fig. 8(b), an enlarged crop of the embedded
raster. Values from the comparison tables (xu2021f Tables 3-4 rows of other works) and the cited earlier work of the
authors were not entered (rule 3).

## lit:xu2021f (4-ch CWDM filter, dispersion-engineered MZIs, Opt. Express 2021): 5 components, 46 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_xu2021f_cwdm4_dispersion_eng_mzi | wdm.cascaded_mzi | 34 |
| cmp_lit_xu2021f_tsc1 / tsc2 / tsc3 | splitter.other (test structures) | 2 each |
| cmp_lit_xu2021f_dc_3db | splitter.directional_coupler | 6 |

- Filter: measured per-port IL (4), crosstalk at channel centers (4, `crosstalk_db`, type not stated), worst crosstalk
  over the 1-dB band (4, `crosstalk_adjacent_db`: the paper calls it "adjacent-channel isolation"), BW1dB 14 / BW3dB
  19 nm, two measured width-tolerance windows (-30..+40 nm for IL < 1.5 dB and XT < -20 dB; -40..+50 nm for
  XT < -13 dB); simulated XT (4), IL < 0.1 dB, BW 20 / 14 nm, width tolerance -20..+50 nm; design FSR 40 / 80 nm,
  channel spacing 20 nm, stack and phase-shifter widths.
- TSC rows: measured |k|^2 0.49 / 0.26 / 0.10 (`split_ratio_pct`, derived x100) and simulated targets 0.5 / 0.29 /
  0.08. DC row: simulated |k0|^2 0.34-0.68 over 80 nm and design geometry (exists on the chip, D80e).
- Fab: org_applied_nanotools ("fabricated at Applied Nanotools", p.9); process_name empty (no process name printed).
- Not entered: BW-20dB about 9 nm (registry gap below); feature size > 200 nm (Table 3 own row; `min_feature_nm` not
  allowed on wdm); Table 3 "Size 950 um" (dimension meaning not stated); measured / calculated TSC coupling-ratio
  variations (< 0.06; 0.05 / 0.045 / 0.039; < 0.07 over -30..+50 nm: no parameter); simulated width-bias variant
  (-35..+35 nm with a 15 nm offset) and XT about -15 dB over -40..+50 nm (bias condition unclear); random-phase error
  analysis (< 0.08 rad, Fig. 3); phase-shifting lengths (Tables 1-2).
- Judgment calls: (1) port-to-wavelength mapping. Fig. 1(b) and the Fig. 8(b) labels place O1 / O2 / O3 / O4 at 1311 /
  1271 / 1331 / 1291 nm; the measured IL / XT indices 1-4 in the text match the port numbers (XT1 -23.4 dB sits at
  1311 nm in Fig. 8(b)), while the calculated XT1-4 (p.8) follow wavelength order (Fig. 6(a) labels). Measured rows
  carry the port and its wavelength; the 1-dB-band XT bounds use the same port reading. (2) TSCs as `splitter.other`
  (three-DC lattice coupler), test_structure true.

## lit:zheng2010 (tunable 1x4 Si CMOS ring mux/demux, Opt. Express 2010): 5 components, 47 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_zheng2010_ring_adddrop_r12 | wdm.mrr | 13 |
| cmp_lit_zheng2010_mux_1x4 | wdm.mrr | 16 |
| cmp_lit_zheng2010_coupling_test_ring_r10 / r20 / r30 | resonator.ring | 6 each |

- Single filter element: FSR ~8.2 nm, 3-dB passband ~0.4 nm, isolation > 16 dB at 1.6 nm offset (`crosstalk_db`),
  drop loss 0.84 dB / |S31|^2 0.824 and K = 0.128 (all `author_estimate`: rest on the stated equal-GC-loss assumption),
  design K ~0.15, through-notch ~20 dB (Fig. 5 read), geometry (R 12 um, gap 325 nm, rib 360 x 300 nm, 150 nm slab).
- Mux: 4 tuned centers 1554.13-1558.98 nm, IL < 1 dB (`author_estimate`, GC loss excluded), 3-dB > 0.4 nm,
  isolation > 16 dB, FSR ~8 nm, ~90 pm/mW, 500 um ring pitch, 26 x 40 um ring area, design 200 GHz / 1.6 nm grid.
- Coupling test rings: Fig. 3 coupling ratio K at five gaps per radius (15 `extracted_from_figure` rows, gaps read off
  the axis about 180 / 300 / 400 / 500 / 750 nm), C band inferred.
- Fab: org_freescale_semiconductor on all rows ("Luxtera-Freescale 130nm SOI CMOS platform for device development",
  p.4; Fig. 4 "using FreeScale 130nm SOI CMOS process"); krishnamoorthy2011 precedent (Luxtera not entered).
- Not entered: heater resistance about 200 ohm (registry gap); 0.6 dB power penalty at 10 Gb/s and the detuning
  attenuation series (no parameter); Fig. 2 model curves (assumed 10 dB/cm, a = 0.999); "no observable thermal
  crosstalk" (no number).
- Judgment calls: (1) separate element and mux rows (the single filter may or may not be one of the four rings; same
  design, D459 hsu2023 precedent). (2) "channel isolation" entered as `crosstalk_db` (type not stated). (3) Fig. 3
  caption says "10um, 20um, and 20um" while the legend says 30 um: third ring entered as R 30 um with a note. (4) K
  read as a power coupling ratio ("coupling ratio K").

## lit:he1998 (InGaAsP/InP Rowland-circle grating demux, JLT 1998): 9 components, 54 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_he1998_echelle_sample_a | wdm.eg | 12 |
| cmp_lit_he1998_echelle_sample_b | wdm.eg | 11 |
| cmp_lit_he1998_echelle_sample_c | wdm.eg | 8 |
| cmp_lit_he1998_echelle_sample_d | wdm.eg | 8 |
| cmp_lit_he1998_turning_mirror | waveguide_platform.bend | 2 |
| cmp_lit_he1998_curved_mm_wg_r500 | waveguide_platform.bend | 3 |
| cmp_lit_he1998_input_ridge_sm | waveguide_platform.straight | 2 |
| cmp_lit_he1998_output_mm_test_wg | waveguide_platform.straight | 3 |
| cmp_lit_he1998_echelle_patterning_error_model | wdm.eg (design) | 5 |

- Samples A-D (Table I): on-chip loss 18 / 14 / ~10 / ~14.5 dB (D from the Fig. 7 dashed peak, text: 4 dB above C),
  adjacent-channel crosstalk ~20 dB (A) and ~25 dB (C), A 3-dB passband ~1.1 nm and 2 nm spacing, B 0.5-dB flat top
  ~0.8 nm and < 1 dB throughput variation, C grating diffraction loss 3-4 dB (`author_estimate`, loss budget resting
  on the estimated 1.4 dB facet term); 12th-order geometry (order 12, period ~3.64 um, 470 facets, output separation
  18.8-19.6 um) on A, B, D; order 24 on C; stack / output width / etch depth on all four.
- Waveguide rows: turning mirror 0.4 dB typical, 500 um quarter-circle 4-5 dB, SM input 0.6 dB/cm (Fabry-Perot), MM
  output 1 dB/cm (10 mm test guide).
- Design row: simulated crosstalk vs pixel size (0 / 25 / 100 nm: ~50 / ~32 / 20 dB), 2.6 dB throughput penalty at
  100 nm, random stitching 15-25 dB adjacent crosstalk.
- Wavelength: no wavelength printed with any value; 1550 nm inferred from the stated 1.55 um design band on the loss
  rows (rule 8).
- Not entered: calculated 5.6 dB flat-facet reflection loss; TE-TM shift 0.3-0.4 nm "typically" and the ~0.5 nm
  polarization-independent passband (stated for the chips in general, D254); calculated 0.4 nm design shift; TE / TM
  loss difference (< 0.5 dB realignment error, not a PDL value); lab-wide crosstalk -15 to -25 dB; expected 5-6 dB
  combined design; Rowland radii / 5.2 mm input-to-pole distance (fpr_length_um not entered, D444 caution); grating
  1 x 1.4 mm2 and chip 1.5 x 8 mm2 sizes (notes); B crosstalk (not printed).
- Fab: org_national_research_council_canada (exists) entered BORDERLINE on Samples B, C, D and the turning mirror: the
  grating was patterned by "in-house FIB direct writing" (p.5), all authors NRC IMS; Sample A (photomask "made by a
  commercial source"), the curved guide and the straight test guides have fab empty (D80b). Auditor: confirm or empty
  all four.
- Judgment calls: on-chip loss scoped `de_embedded`, method `unspecified`, basis `measured` (no subtracted number
  printed, D441); Sec. IV defines crosstalk as adjacent-channel, so `crosstalk_adjacent_db`; "number of periods 470"
  entered as `n_arms` (echelle facets, horst2009 precedent); curved-guide 4-5 dB entered as `bend_loss_db_per_90` for
  the whole quarter circle (includes ~0.8 mm of 1 dB/cm guide).

## lit:dwivedi2015 (4-ch cascaded-MZI CWDM demux on SOI, GFP 2015): 1 component, 21 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_dwivedi2015_cwdm4_cascaded_mzi | wdm.cascaded_mzi | 21 |

- Mean IL < 2.5 dB (reference GC normalization, `de_embedded`), cumulative crosstalk (paper's definition: total power
  from the other channels) > 22 dB ch1 / > 14 dB ch4 / > 16 dB mean, BW1dB > 12 nm, mean BW3dB 17.4 nm, mean BW10dB
  21.38 nm, design FSR 40 / 80 nm, 20 nm spacing, five Fig. 1 design coupling coefficients (0.5 / 0.13 / 0.12 / 0.5 /
  0.25), footprint 550 x 650 um2, 220 nm Si / 2 um BOX / 380 nm wires / 150 nm gap.
- Fab: org_imec ("fabricated in IMECs standard passive platform"); process_name "IMEC standard passive platform
  (200 mm SOI)".
- Not entered: abstract "band flatness of 13 nm" (= Fig. 2 simulated "Channel width 13 nm", level not stated);
  100 C temperature-handling statement (design argument); n_stages (two stages of two four-MZI blocks: ambiguous for
  the parameter).

## Missing fab / facility orgs

None: org_applied_nanotools, org_freescale_semiconductor, org_national_research_council_canada and org_imec exist. No
facility acknowledgments in any of the four papers.

## Registry gaps

- `xt_bandwidth_nm` (or a crosstalk-criterion bandwidth) on wdm: xu2021f BW-20dB about 9 nm, crosstalk below -20 dB
  per channel (p.10, Table 3). Proposed: widen `xt_bandwidth_nm` to wdm (full width over which crosstalk stays below
  the stated level).
- `min_feature_nm` on wdm: xu2021f feature size > 200 nm (Table 3 own row, p.12, "minimum dimension in the pattern").
- `heater_resistance_ohm` on wdm: zheng2010 doped-slab ring heater about 200 ohm (p.7).
- Coupling-ratio variation over a band on splitter: xu2021f TSCs |k|^2max - |k|^2min < 0.06 measured (p.10) and
  0.05 / 0.045 / 0.039 calculated (p.7). Proposed: `split_ratio_variation_pct` (max minus min cross-coupling fraction
  over the stated band, in percentage points).
- Link power penalty on wdm: zheng2010 0.6 dB at 10 Gb/s, BER 1e-12 (p.8-9); D851 kept receiver metrics out, listed
  for the census only.
