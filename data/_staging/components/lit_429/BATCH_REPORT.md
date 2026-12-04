# lit_429 batch report

Distilled 2026-12-04. Papers: lit:farmakidis2019, lit:shi2019, lit:beling2016, lit:sparacin2005. Totals: 10 components /
92 metric rows / 0 attribute rows (no modulator rows). `merge_component_staging.py data/_staging/components/lit_429
--dry-run`: 0 errors (the 3 warnings are pre-existing merged rows of other papers). Page-1 titles checked: all four
cached texts are their source rows' papers (farmakidis2019 is the arXiv version of the Science Advances paper; same
title apart from "phase change" vs "phase-change"). No existing component rows for these sources.

## farmakidis2019 (1 component / 3 metrics)

- `cmp_lit_farmakidis2019_gst_nanogap_cell` `phase_shifter.phase_change` (amplitude-only PCM memory kept as a
  phase-change actuator, li2018 precedent from the same group), platform `plasmonic_mim`, fab `org_oxford`.
- Metrics: endurance ~75 cycles optical and ~75 cycles electrical (Fig. 3(d) / 3(e) cycle axis, `extracted_from_figure`);
  nanogap width ~50 nm (`width_nm`, SEM, `measured`, p.4 Fig. 1 caption).
- Not entered, and why:
  - Optical switching threshold 16 +/- 2 pJ (5 ns pulse; p.4 Fig. 1(g), p.5, Table 1): optical pump-pulse energy is excluded
    from `switching_energy_pj` by its definition (registry gap, below).
  - Electrical pulse energies: never computed in the paper (only 350 mV and the pulse shapes are printed; no current).
  - Optical write pulse 1.3 nJ / 408 ns (p.9): an optical energy, same gap.
  - Transmission contrast about 4 % (optical) and about 0.5 % (electrical) as Delta T in % (Fig. 2(b), 2(d), 3(d), 3(e)):
    the paper does not define the baseline, so no conversion to an extinction (li2018 precedent).
  - Resistance states (about 40-160 kOhm), multilevel traces (Fig. 3(a)-(c): 80 erase pulses per cycle, no number of
    distinguishable levels stated), photocurrent of a few hundred nA at 100 mV (Fig. 3(f); no responsivity stated and
    the laser power reference plane is not given).
  - Simulated field enhancement and FDTD transmission spectra (Fig. 1(e)-(f)): no stated values; % transmission off a
    simulated plot not converted.
  - Active area 0.05 x 0.05 um2 (Table 1): not a footprint; in notes.
  - GST endurance above 1e12 cycles and 10-year retention: cited from refs. 9, 35, 36.
- Fab / facility: author contributions (p.11) "NF and NY led the design, fabrication and testing"; both are at the
  Department of Materials, University of Oxford (affiliation 1) -> `org_oxford`. No facility named. No missing orgs.

## shi2019 (4 components / 40 metrics)

Design-only paper (Lumerical FDE / EME, FDTD check), so every row is `row_kind: design`, class
`waveguide_platform.transition` (III-V nano-ridge and Si waveguide monolithic on the same SOI substrate), platform
`iii_v_on_si_epi`, fab empty.

- `cmp_lit_shi2019_dc_nanoridge_si`: directional coupler; CE 100 % at 1310 nm, ~63 % at 1260 nm ("drops by 37%" + Fig. 10
  reading), nano-ridge TE n_eff 2.64 at 1310 nm, WSi 295 nm, gap 240 nm, Lc 45 um, Si stack 350 / 300 / 50 nm.
- `cmp_lit_shi2019_linear_taper_gap240`: linear taper; CE ~98 % at 1310 nm, 95.5-98 % over 1260-1360 nm (Fig. 10 read),
  ~80 % at a 30 nm nano-ridge height deviation, gap 240 nm, W1 275 / W2 315 nm, L2 310 um, L1 10 um, stack.
- `cmp_lit_shi2019_linear_taper_gap150`: narrow-gap counter-example; CE ~80 % at L2 150 um, gap 150 nm, W1 235 / W2 370 nm.
- `cmp_lit_shi2019_advanced_adiabatic`: CE > 99 % at 1310 nm, > 97 % over 1260-1360 nm, ~80 % at 30 nm height deviation,
  L 200 um, width 280 / 295 / 310 nm (start / centre / end), gap 150 nm centre and 850 nm ends, stack.
- Not entered: coupling-length range 63-40 um over 1260-1360 nm and its sensitivities 6.2 um/nm (width) and 0.354 um/nm
  (gap) (p.5); "less than 0.3 %" entry-segment loss for L1 > 5 um (p.7); width-tolerance statement "decreasing by ~20 %"
  for 10 nm (p.12; Fig. 11(b) is asymmetric, so no single value); "variation only ~4 % / ~2 %" over 100 nm (p.11; the
  linear-taper range is entered from Fig. 10, the advanced coupler is covered by the > 97 % bound); Table 1 W1 / W2
  windows per gap (design criteria, not a design); the nano-ridge laser itself (earlier work, ref. 20).
- Conflicts noted in rows: W1 printed 270 nm on p.8 vs 275 nm in the Fig. 7 caption, p.9 and p.11 (275 entered); end gap
  850 nm on p.10 vs 820 nm in the Fig. 9 caption (850 entered).
- Orgs: none needed (no fabrication). Acknowledgment names an imec industry-affiliation program (funding, not a facility).

## beling2016 (0 components / 0 metrics)

Optica Review Article ("This paper reviews the performance of modified uni-traveling carrier photodiodes", p.1): every
section restates the authors' group's published devices (MUTC-LF [53], MUTC-HF [52], [57], [58], heterogeneous MUTC on SOI
[63], pulsed [69], HD-MUTC [81], graded absorber [85], links [86], [89]) and other groups' results ([59]-[61], [74]-[80]).
Distilled as 0 rows (review, all data reprinted; wang2020 / errandoherranz2019 precedents). For the auditor: values whose
own sentence carries no reference number, which a strict sentence-level reading would keep:
- p.3: responsivities 0.75 A/W (MUTC-LF) and 0.5 A/W (MUTC-HF) (structure paragraph opened with refs. [52], [53]).
- p.3: 50 um MUTC-LF on diamond 1.86 W at 10 GHz; RF power gains 22.7 / 78.4 / 35.5 % at 15 / 20 / 25 GHz (40 / 34 / 28 um).
- p.4: MUTC-HF 14 / 20 um saturation 55 / 95 mA and 20.3 / 15.9 dBm; power conversion efficiency 42 / 37.7 / 37 % at
  10 / 20 / 25 GHz (class A) and 60 / 52 / 51 % at 6 / 8 / 10 GHz (clipped).
- p.4: balanced pairs (40 um MUTC-LF: 8 GHz, 320 mA, 1.5 W, CMRR > 30 dB to 11 GHz; 10 um MUTC-HF: > 40 GHz, 16 dBm,
  CMRR > 40 dB to 20 GHz); antenna-integrated MUTC-HF (60 GHz, 16.7 dBm at 50 GHz, ERP 20 +/- 1 dBm; Fig. 8 cites [62]).
- p.5: 4 x 1 arrays 26.2 / 21.0 dBm at 35 / 48 GHz (Fig. 9 cites [53]).
- p.6: pulsed 33.5 V peak / 50 ps FWHM at -35 V; 41.5 dBm (1 GHz) and 40 dBm (10 GHz) peak RF power (Fig. 13 cites [69]).
- p.8: graded-bandgap MUTC OIP2 up to 75 dBm (-5 V, 38 mA), OIP3 > 45 dBm at -6 V (Fig. 18, no reference).
Heterogeneous MUTC-on-SOI values (p.5-6, 48 / 31 / 18 GHz, 16.6 / 15.8 / 13.5 dBm, 60 mA, 12 dBm) are introduced with
"Xie et al. have reported ... [63]". Acknowledgment thanks Aurrion Inc. and UCSB for wafer bonding (would matter only if
the SOI PD rows were kept: Aurrion = wafer bonding supplier, org not checked further).

## sparacin2005 (5 components / 49 metrics)

Rows `waveguide_platform.straight`, platform `soi` (etch depth and upper cladding not stated), fab / facility empty
(passive "were fabricated", p.1; authors at MIT DMSE and MIT Lincoln Laboratory; Lincoln Laboratory named only for
funding). Widths 630 / 830 / 1130 / 1330 nm are separate rows; the four oxidation recipes and the as-fabricated state are
metric conditions on each width row.

- `..._si_wg_630nm` (12): Table III experimental loss 10.1 -> 3.4 dB/cm (5x RCA), sidewall loss 9.2 -> 1.9 dB/cm,
  sidewall sigma 1.4 -> 0.7 nm; Fig. 3 readings for 5x SC1 / 50 min SC1 / 5x Piranha; geometry.
- `..._si_wg_830nm` (7) and `..._si_wg_1130nm` (8): Fig. 3 readings (as fabricated, 5x RCA, 5x SC1, 50 min SC1 where
  visible, 5x Piranha); geometry.
- `..._si_wg_1330nm` (18): Table IV 3.0 -> 2.9 dB/cm, sidewall 2.7 -> 2.1 dB/cm, sigma 1.4 -> 1.0 nm; Fig. 3 readings;
  Table II top-surface AFM sigma 0.14-0.37 nm after 0-5 RCA cleans; geometry.
- `..._si_wg_500nm_optimal` (4): "optimal as-fabricated waveguides with a 500-nm width and less than 3 dB/cm" (p.4),
  `lt` 3, `author_estimate`, 1550 nm inferred.
- Not entered: Fig. 4 losses after 1-4 RCA cleans (630 / 1330 nm; endpoints are Table III / IV); 830 nm 50 min SC1 point
  (hidden behind two markers in Fig. 3, never guessed); modelled loss terms of Tables III / IV (top surface 0.1 / 0.7 and
  0.1 / 0.6 dB/cm, substrate leakage 0.8 and 0.2 dB/cm) and Table II top-surface loss estimates 0.08-0.56 dB/cm and
  correlation lengths 125-87 nm (no parameter); Fig. 5 Payne-Lacey fit (sigma 1.4 nm with assumed Lc 50 nm; the sigma is
  in the Table III / IV rows); ~10 nm post-RCA shrinkage (SEM, p.3; in notes); "4-dB/cm" and "1-dB/cm" recipe
  differences (p.4; the Fig. 3 readings carry them); 3-30 dB/cm range for as-fabricated Si waveguides (cited, ref. [4]).

## Judgment calls for the auditor

1. beling2016 0 rows (review). The uncited-sentence values listed above are the alternative if the auditor applies the
   sentence-level reading of the reproduced-values rule instead of the review precedent.
2. farmakidis2019 platform `plasmonic_mim` (light focused into the Au-GST-Au gap; Si3N4 rib only delivers it) instead of
   `sin`; fab `org_oxford` from the author-contributions sentence naming two Oxford authors for the fabrication.
3. farmakidis2019 endurance ~75 cycles read off the Fig. 3(d) / 3(e) cycle axes (data fill 0-75); no count in the text.
4. shi2019: the narrow-gap linear taper (gap 150 nm, ~80 %) kept as its own design row (a sibling design with a stated
   result); Lc 45 um stored as `length_um` `simulated` (a simulated coupling length that sets the design length); the
   ~80 % height-tolerance value entered on both adiabatic rows from the shared sentence ("for both couplers").
5. sparacin2005: Fabry-Perot losses `author_estimate` (facet reflectivity from 3D FDTD, not measured; chen2021b /
   densmore2009 precedent), `method: direct`; Fig. 3 readings `extracted_from_figure` with that caveat in notes.
6. sparacin2005: sidewall-only loss stored as `prop_loss_db_per_cm` with the two modelled terms in `excludes`,
   `method: loss_breakdown`, `author_estimate`. Alternative: leave the sidewall share out and keep only total losses.
7. sparacin2005: Table II top-surface AFM roughness put on the 1330 nm row (Table II ties its loss estimates to that width;
   AFM "on the larger waveguides"); the surface is the unetched top face common to all widths. Alternative under the
   ambiguous-sample rule: component notes only.
8. sparacin2005 platform `soi` rather than `soi_strip`: Fig. 2 mode-solver outlines show rectangular cores without a slab,
   but no text states the etch depth.

## Registry gaps (skipped value + locator + proposed definition)

- Optical (pump-pulse) switching energy of a PCM cell: farmakidis2019 16 +/- 2 pJ (p.4 Fig. 1(g), p.5). Proposal
  `optical_switching_energy_pj` (phase_shifter, switch_fabric): optical pulse energy in the waveguide at the cell for one
  state change, pulse width and reference plane in condition. (Earlier rejection noted; restated with a new value.)
- Transmission contrast of an amplitude PCM cell in %: farmakidis2019 ~4 % / ~0.5 % (Fig. 2(b), 2(d)). Proposal
  `transmission_contrast_pct` (phase_shifter): Delta T between two states as printed, definition (relative / absolute) in
  condition.
- Nanogap / slot width on phase_shifter: farmakidis2019 50 nm stored as `width_nm`; allowing `slot_width_nm` for
  phase_shifter would place it in the right key.
- Roughness correlation length: sparacin2005 Table II 125-87 nm (p.5). Proposal `roughness_correlation_length_nm`
  (waveguide_platform, resonator): Lc of the stated surface, method in condition.
- Modelled loss terms of a waveguide loss breakdown (top-surface scattering, substrate leakage): sparacin2005 Tables
  II-IV. Proposal: allow `prop_loss_db_per_cm` rows with `method: loss_breakdown` and the term named in condition, or a
  `loss_term_db_per_cm` key.

## Missing orgs

None (org_oxford exists; shi2019 and sparacin2005 name no fab or facility; beling2016 has no rows).
