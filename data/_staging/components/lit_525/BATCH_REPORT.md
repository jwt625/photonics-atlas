# Batch lit_525 report (2026-12-08)

Papers: lit:zhu2011a, lit:gilarlue2018, lit:hu2017b, lit:uematsu2014, lit:chen2009a. Totals: 55 components, 228 metric
rows, 0 attribute rows. Dry run (`merge_component_staging.py ... --dry-run`): 0 errors, no warnings for this batch.
Page-1 titles checked against the source rows: all five match (gilarlue2018 is the arXiv v2 copy of the listed journal
work, kept with a note on every row). No text looked fragmented; table and figure values were read from the page renders
(zhu2011a Table 1 p.7, chen2009a Fig. 5 p.7, uematsu2014 Figs. 8-10 p.7-8, hu2017b Figs. 3, 8, 9 p.5 / p.8,
gilarlue2018 Figs. 3, 7 p.6 / p.9).

## lit:zhu2011a (46 components / 151 metrics)

Horizontal metal / insulator / Si / insulator / metal plasmonic slot waveguides (IME A*STAR), five wafers (p.6, Table 1 p.7).

Components (one per wafer and Si-core width; the straight waveguide, its 1 um taper coupler and its direct bend are
separate physical parts, so separate rows):
- 16 `waveguide_platform.straight` rows (`cmp_lit_zhu2011a_pwg_<metal>_<insulator><nm>_w<width>`), wafers 2-5 x four
  widths: propagation loss at 1550 nm TE (cut-back fit, dB/um -> dB/cm, `derived`; Cu = mean of 4 sets, n 4; Al = one
  set), core width (approx, XTEM / Table 1), core height (Cu XTEM ~340 nm, the 21 nm Cu core ~278 nm; Al rows 340 nm SOI
  design_target), sidewall insulator as `slot_width_nm` (12 or 7 nm, XTEM, approx; same use as the huang2013 rows of this
  group), BOX 2 um.
  Simulated extras: Cu w50 0.99 dB/um and n_eff 2.46, Al(12 nm SiO2) w50 1.53 dB/um and n_eff 2.24 (p.5, 3D FDTD of an
  ideal 50 nm core, attached to the fabricated ~50 nm rows); Cu w80 0.90 / 0.86 dB/um at 1520 / 1620 nm (p.10).
- 16 `waveguide_platform.transition` rows (`cmp_lit_zhu2011a_taper_...`): 1 um taper coupling loss per facet from
  Table 1 (printed negative, stored positive), `per_component`, `reference_structure`, `derived` (the paper prints the
  formula: (T - loss x 3 um - T_ref) / 2, p.11); taper length 1 um.
- 12 `waveguide_platform.bend` rows (`cmp_lit_zhu2011a_bend_...`): pure loss per direct 90 deg bend from Table 1
  (Cu mean of 4 sets; Al printed "~", qualifier approx), `derived` (formula p.14); Cu w50 also the 3D-FDTD ~0.4 dB
  (simulated); core width.
- 2 design rows `cmp_lit_zhu2011a_pwg_cu_si_cu_w50_sim`, `..._al_si_al_w50_sim`: no-insulator comparison structures
  simulated in Sec. 2 (n_eff 5.04 / 4.48, loss 3.35 / 4.04 dB/um).

Values not entered and why:
- Wafer 1 (Cu/Si/Cu, cores ~139-26 nm): loss printed only as "very large" (about -55 dBm transmission beyond 5 um,
  parasitic mode, p.8); no row for the fabricated set (the simulated 50 nm structure is the design row above).
- Fig. 9 coupling loss versus taper length Lc 0.3-2 um and the family statements "~0.1-0.4 dB/facet for Lc 0.5-1 um",
  "~0.6-0.9 dB/facet for Lc 0.3 um", "91 %-98 %" (p.12, p.15, abstract): span several widths and taper lengths, not one
  design; the 1 um values per width are in Table 1 and entered. Fig. 9 points per (width, Lc) were not read off.
- Simulated Fig. 9 statements (reflection 20-69 % for Lc = 0 over Wp 200-20 nm; optimum ~-0.2 dB at Lc 0.3-0.5 um,
  p.11): design-space sweep, no single design.
- Wavelength dependence (Figs. 8(b), 10, 13, 1520-1620 nm): described as weak, no printed numbers; not read off the
  noisy spectra.
- Conclusion / abstract ranges (Cu 0.37-0.63 dB/um, bends ~0.6-1.0 dB, Cu ~2.6x lower loss than Al): restate the
  per-design table values.
- Al/SiO2/Si/SiO2/Al loss 1.07-1.63 dB/um and Al bends ~0.2-0.4 dB (p.3, p.15): the authors' earlier paper, ref. [22]
  (cited).
- PWG lengths Lp 1-50 um (cut-back set), 50 nm SiN etch stop, 1 um upper cladding: kept in condition / core_material.

Judgment calls for the auditor:
1. Fab `org_astar_ime` on all rows is borderline: passive "were fabricated" throughout, but the CD-trimming step is
   "as we previously developed" (p.6) and all authors are at IME (p.1); I read that as the authors' own process. Remove
   if the auditor reads it as insufficient. `process_name` left empty: only "standard Si CMOS technology" and "248-nm DUV
   lithography" are printed (no named flow).
2. Platform `other` (as the merged huang2013 rows from the same group), not `plasmonic_mim`: the mode sits in the thin
   sidewall oxide between metal and a Si core (metal / insulator / Si / insulator / metal).
3. Al-wafer widths (Table 1) entered `measured` (approx): XTEM insets show the 82 / 85 nm cores (Fig. 7); the other Al
   widths are printed with the XTEM discussion but not all imaged.
4. Al coupling and bend losses `derived` with the Cu-described formula (the paper describes the extraction only for Cu
   but uses the same Table 1 columns).
5. Simulated 50 nm (ideal rectangle) values attached to the fabricated ~50 nm rows, as the paper compares them in Fig. 6.

Missing orgs: none (org_astar_ime exists). No facility statement (grant acknowledgement only).

## lit:chen2009a (3 components / 33 metrics)

Single-etch nanohole-array grating couplers on 220 nm SOI, three transversal hole periods y = 400 / 450 / 500 nm
(sibling designs, one row each; fab `org_epixfab` from the acknowledgment "thank ePIXfab for the fabrication of the
devices", p.7; process_name "ePIXfab, 193 nm deep-UV photolithography, single etch to the buried oxide").
- y450: coupling efficiency 34 % at 1460 nm (statistic best, `loopback_half`, `measured`: printed directly; the authors
  assume equal couplers and neglect the 2 mm wire and 1 mm of tapers, noted in includes), 3-dB bandwidth 40 nm, centre
  1461 nm.
- y500: centre 1480 nm (measured), peak CE 32.8 % at ~1477 nm (Fig. 5, extracted_from_figure), 2-D EMT model n_eff ~2.6
  and centre 1450 nm (simulated).
- y400: centre 1435 nm `author_estimate` (curve fit outside the measured range, which starts at 1440 nm), CE ~30 % at
  1440 nm (Fig. 5 edge, not the peak).
- Geometry on each row (design_target): hole diameter 200 nm, period 610 nm, transversal period y
  (`subwavelength_period_nm`), grating width 10 um, fiber angle 8 deg, Si 220 nm, BOX 2 um, top oxide 0.75 um.

Not entered: Fabry-Perot fringe contrast 3.8 / 1.6 / 0.8 dB and ~0.1 nm FSR (p.6; cavity between the two couplers, not a
coupler parameter; a back-reflection value would need a model); simulated back-reflection spectra Fig. 3(b) and FDTD
centre wavelengths Fig. 4 (plots only); FDTD n_eff 2.64-2.55 over y 550-400 nm (no wavelength tied to each value); 2-D
model n_H 2.89 / shaded-region indices 2.18 / 1.76 (intermediate model quantities); transversal fill factor 0.35 (hole
fraction across, not the grating fill factor); 69 % with a metal mirror (cited, ref. [14]); 10.4 um MFD test fiber
(setup, in condition).

Judgment calls: CE `measured` rather than `derived` (paper prints the per-coupler value without the pair number); fab
ePIXfab only (imec not named in the paper).

Missing orgs: none.

## lit:hu2017b (2 components / 13 metrics)

Simulation-only graphene-silicon horizontal slot TM-pass polarizer (FEM). Two lengths are sibling designs:
`cmp_lit_hu2017b_graphene_slot_tm_polarizer_150um` (ER > 40 dB, IL < 3 dB over 1450-1650 nm; width tolerance +/-30 nm
with ER 42.62-44.05 dB at 1550 nm) and `..._100um` (ER > 26 dB, IL < 2 dB). Geometry design_target: width 450 nm, Si
150 nm each side, Si3N4 10 nm as `slot_width_nm` (horizontal slot), length.

Not entered: per-length TE / TM mode losses (0.29 / 0.019 dB/um at 0 eV, p.7; Figs. 3-4 sweeps 0.299-0.284 dB/um etc.):
no per-length loss parameter for polarization (a separate waveguide_platform row would duplicate the same device); Si
and Si3N4 thickness tolerances (+/-10 nm: ER 45.58-41.12 dB; +/-2 nm: 43.87-42.70 dB, p.9): no thickness-tolerance
parameter (`width_tolerance_nm` is lateral only); material indices (cited, ref. [24]); graphene permittivity model
(Fig. 1).

Judgment calls: platform `soi` (paper: "on SOI platforms"; guiding stack Si / Si3N4 / Si horizontal slot, details in
core_material) - auditor may prefer `other`. Internal inconsistency noted on the 150 um row: Fig. 9 gives ~43.3 dB at
450 nm / 1550 nm while Fig. 8 shows ~40.3 dB at 1550 nm; also Fig. 3 TM loss ~2e-3 dB/um vs 0.019 dB/um in Sec. 5 (not
entered either way). The printed ER is 10 log10(P_TE / P_TM) for a TM-pass device (stored as magnitude, noted).

Missing orgs: none (design only, no fab).

## lit:uematsu2014 (1 component / 10 metrics)

`cmp_lit_uematsu2014_winc_pbcs_design` (polarization.pbs, design, soi): 3D-FEM design of a WINC-based PBCS. TM
cross-port and TE through-port power > 0.9 / > 0.93 over 1450-1650 nm entered as IL < 0.46 / < 0.32 dB (simulated,
-10 log10 of the printed fraction); through / cross-port ER > 17 / > 13 dB; width tolerance +/-50 nm (cross-port power
> 0.94 at 1550 nm, Fig. 10(a)); geometry design_target (w 500 nm, h 240 nm, gap 400 nm, L 14.0 um, R0 2 um).

Not entered: delay-line bend radius R 7.2 um (no parameter; in core_material); R tolerance +/-0.2 um (> 0.77) and gap
tolerance (> 0.8; printed "+/-0.2 um" but Fig. 9 spans s 380-420 nm, i.e. +/-20 nm) - neither is a lateral width window
(`width_tolerance_nm`), and the gap window is self-inconsistent; height tolerance +/-20 nm (> 0.88; vertical); TE
coupling lengths 1089 / 500 / 240 um (no parameter); DC-based PBCS comparison curves (no printed values).

Missing orgs: none.

## lit:gilarlue2018 (3 components / 21 metrics)

arXiv v2 (1808.06781) copy of the Photonics and Nanostructures paper; kept, every component note says so. 2D COMSOL
simulations of photonic-crystal (rods n 3.4 in air, a 540 nm, r 0.185a) waveguide intersections through a Maxwell
fish-eye lens; all rows `crossing.other`, `design`, platform empty (2D model, no stack stated).
- Ideal MFE 4x4: at 1550 nm IL 0.58 dB, return loss 15.0 dB (`back_reflection_db`), crosstalk > 21.4 dB; 4 in / 4 out.
- GPC-MFE 4x4, R 7a: at 1550 nm IL 0.42, RL 23.3, crosstalk > 29.4 dB; C band mean IL 0.60 dB, crosstalk > 24 dB.
- GPC-MFE 6x6, R 10a: at 1550 nm IL 0.43 for both port cases, RL 32.7 (in5) / 39.2 (in1), crosstalk > 23.6 dB; C band
  mean IL 0.85 dB, crosstalk > 18 dB; 6 in / 6 out.

Not entered: Fig. 7 acceptable-band widths (ideal 23 / 43 / 58 / 66 / 81 nm; GPC 16 / 26 / 41 / 64 / 63 nm; criterion
transmission > -3 dB with linear phase): crossings have no bandwidth parameter (registry gap, see below); lens radii
7a / 10a and lattice constant (no crossing parameter; in core_material); per-port crosstalk labels of Fig. 3 (the
printed worst-case bounds are entered); "up to 256 um2" conventional 4x4 footprint (cited, ref. [9]).

Missing orgs: none (no fab).

## Registry gaps (proposals, with the skipped values)

1. `bw_3db_nm` (or a criterion bandwidth) for `crossing`: gilarlue2018 Fig. 7 p.9 band widths with transmission
   > -3 dB (e.g. GPC-MFE 4x4 64 nm across the C band). Proposed: allow `bw_3db_nm` for crossing, criterion in condition.
   (Earlier rejection was "simulated only"; this is again simulated only.)
2. Thickness / gap / radius tolerance windows (`thickness_tolerance_nm`, `gap_tolerance_nm`): hu2017b p.9 Si +/-10 nm
   (ER 45.58-41.12 dB), Si3N4 +/-2 nm (ER 43.87-42.70 dB); uematsu2014 p.7 h +/-20 nm (cross-port > 0.88), gap window.
   Proposed: a vertical-dimension tolerance parameter mirroring `width_tolerance_nm` (criterion in condition).
3. Per-length polarization-dependent mode loss for polarizers (`te_loss_db_per_um` / a polarization-allowed
   `prop_loss_db_per_cm` with mode in condition): hu2017b p.7 TE ~0.29 dB/um, TM 0.019 dB/um at 0 eV. Proposed: allow
   `prop_loss_db_per_cm` for `polarization` with mode / polarization in the row.
