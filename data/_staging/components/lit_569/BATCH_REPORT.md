---
batch: lit_569
papers: lit:ctyroky2018, lit:nedeljkovic2017, lit:wang2018h
date: 2026-12-11
validation: merge_component_staging.py --dry-run -> +23 components, +182 metrics, 0 errors, no warnings on this batch
---

# lit_569 batch report

All three cached texts match their source rows (page-1 titles checked). None has the garbled flag; equations in
ctyroky2018 are fragmented in text.md, so values there were read from the page renders. No values cited from other
work were entered; comparison-table rows (wang2018h Table 1, other platforms) were skipped.

## lit:ctyroky2018 (Optics Express 2018, SWG metamaterial Bragg filters): 10 components / 90 metrics

Simulation-only paper (3D Fourier modal method + coupled-mode theory); every row is `row_kind: design`, no fab or facility.
Platform `soi_strip` (220 nm Si on 3 um BOX, full single-step etch stated p.15); polarization TE (fundamental TE Bloch mode, p.6).

| component | class | key values |
|---|---|---|
| swg_bragg_s250_series | reflector.bragg | kappa 205 /cm (printed 0.0205 um^-1, Fig. 4(b)); lambda_max 1556.3 nm (Fig. 4(a) label); 64-1024 periods |
| swg_bragg_s1000_n65536 | reflector.bragg | BWFN about 50 pm (0.05 nm, stopband_width_nm); centre about 1550.4 nm and peak about 100 % (Fig. 7(b) reads); L 31.8 mm |
| swg_bragg_dz_apod_s450_n2500 | reflector.bragg | peak about 99 %, centre about 1551.6 nm, 50 % width about 1.6 nm, SLSR about 20 dB, kappa max about 46 /cm (Fig. 8 reads); 2500 periods, 1210 um |
| swg_bragg_uniform_s514 | reflector.bragg | centre about 1550.2 nm, 50 % width about 1.8 nm, SLSR about 3.7 dB (Fig. 8(c) reads) |
| swg_bragg_s_apod | reflector.bragg | centre about 1551.3 nm, 50 % width about 1.6 nm, short-side SLSR about 3.6 dB (Fig. 9(c) reads) |
| swg_dbr_s250_n256 | reflector.bragg | peak about 97 %, centre about 1556.3 nm, first-null width about 10.2 nm (Fig. 11(a)); 256 periods, 124 um |
| swg_fp_dbr_s250 | resonator.bragg | Q 17500, width about 90 pm (p.13), resonance about 1555.9 nm, IL about 2.1 dB ideal / 7.4 dB with 4 nm jitter (Figs. 11(b), 14(b)) |
| swg_broadband_dbr_family | reflector.bragg | reflectance bandwidth > 120 nm (p.14), 8-32 periods |
| swg_fp_comb_2048 | resonator.bragg | FSR about 1 nm (p.14); cavity 496 um, 7-period mirrors |
| swg_bragg_s450_n2048 | reflector.bragg | peak about 98 % ideal / 86 % with 4 nm jitter, centre about 1551.5 nm, 50 % width about 1.65 nm (Fig. 14(a)) |

Each row also carries the paper-wide design geometry (SWG segment width 400 nm, loading segment 130 nm, Bragg period
484 nm, Si 220 nm, BOX 3 um).

Not entered (why):
- Fig. 4(b) reflectance maxima per period count (one family row; readings in notes), Fig. 5(a)/(b) lambda_max and
  kappa / kappa' versus s for s = 150-1000 nm (no rows for most s values; lambda_max readings in notes), Eq. (6)
  exponential fits (formula, not a value), Fig. 6 kappa(Delta z) and lambda_max(Delta z) curves, Fig. 7(a) CMT BWFN
  versus length, designs 1-6 of Fig. 3 (qualitative only).
- Fig. 13(a) plateau reflectances of the broadband mirrors (one family row; readings in notes); Fig. 13(b) comb peak
  heights (the paper attributes their unevenness to its wavelength grid).
- Self-coupling coefficient kappa' (no parameter); "minimum features > 100 nm" (no reflector parameter); the
  s = 450 nm / Delta z = 238 nm variant (stated to give a similar bandwidth, no spectrum).
- Fig. 2 Bloch-mode field maps (no value).

Judgment calls:
- Platform `soi_strip` from the full-etch statement (p.15); the merged wang2014i SWG Bragg design rows use `soi`.
- The 256-period s = 250 nm DBR is a member of the s = 250 nm series row and also its own row (Fig. 11(a) values,
  mirror of the FP filter); cross-notes on both.
- BWFN and 50 %-level widths entered as `stopband_width_nm` with the level in condition (jiang2010 / erdogan1997
  precedents); SLSR values computed from figure-read sidelobe heights stay `simulated`.
- DBR Fabry-Perot filters as `resonator.bragg` (chowdhury2024 / priyadarshini2024 precedent).
- Figure-read reflectivity / IL peaks carry `wavelength_inferred: true` (band centre read off the same figure).
- Q 17500 entered as `q_loaded` (unqualified simulated transmission Q).

## lit:nedeljkovic2017 (Optics Express 2017, Ge-on-Si waveguides at 7.5-8.5 um): 3 components / 28 metrics

Platform `other` (Ge-on-Si, no enum value), core_material gives the stack. Fab `org_university_of_southampton`:
first-person fabrication (p.6, p.11 "designed, fabricated"), all authors at the ORC Southampton (two with a second
affiliation). No shared facility named (acknowledgments only point to the data repository).

| component | class | key values |
|---|---|---|
| ge_rib_w4p3 | waveguide_platform.straight | 2.5 dB/cm best at 7575 nm, 3.0 dB/cm at 7500 nm, about 20 dB/cm at 8500 nm (cutback, measured); facet Sq 3.9 nm; simulated confinement 5.0 / 7.0 % in a 400 nm Ge/air-interface region; geometry |
| mmi_1x2 | splitter.mmi | 0.23 dB excess loss per MMI at 7900 nm (measured, MMI chain); 0.07-0.19 dB simulated over 7.5-9.0 um; 20 x 91.4 um, pitch 10.3 um, 9.7 um ports, 100 um tapers |
| gc_camera | fiber_chip_coupler.grating | upward fraction about 35-44 % over 7.5-9.0 um (simulated, Fig. 3(a)); back-reflection about 8.5 dB at the 7.53 um peak, about 20 dB elsewhere; 2.0 um period, 0.7 duty, 1.0 um etch, 400 x 35 um |

Not entered (why):
- Fig. 2 simulated material-absorption loss (computed at the single-mode cutoff width of each wavelength, not this
  waveguide) and the Sec. 6 loss-mechanism estimates (scattering about 0.30 dB/cm for an assumed 50 nm roughness,
  free-carrier 1.4 / 2.1 dB/cm for an assumed doping, GeO2 film 0.09 dB/cm, CZ vs FZ < 1 dB/cm): assumption-based
  component estimates, not the waveguide loss (in component notes).
- Individual Fig. 6(a) points and the Fig. 6(b) single-wavelength fit (no slope printed).
- Facet Sa 3.1 nm (registry keeps rms only); tensile strain 0.13 % (no parameter); 9 um lateral etch window,
  S-bend lengths / offsets of the 1x8 tree (geometry only; the tree has no own performance and is not a row).
- Fig. 1 and Fig. 5(a) are reprinted from the authors' ref. [11]; nothing taken from them.

Judgment calls:
- 3.0 dB/cm at 7.5 um equals the value of the authors' ref. [11] (3.0 +/- 0.8 dB/cm, JLT 2017); kept because this
  paper presents its Fig. 6(a) sweep as its own measurement (Fig. 6 is not marked as reprinted). Note on the row.
- MMI "insertion loss 0.23 +/- 0.04 dB/MMI" entered as `excess_loss_db` per_component (1x2 loss beyond the split).
- Grating "fraction of power radiated upwards" (camera collection) entered as `coupling_efficiency_pct` per_coupler
  with a condition saying it is not a fibre coupling; `directionality_pct` excludes input-referenced fractions.
  Alternative for the auditor: drop it and keep only the back-reflection rows.
- Measurement polarization `unspecified` (only the design is stated single-mode TE).

## lit:wang2018h (Optics Express 2018, PECVD SiN nonlinear waveguides): 10 components / 64 metrics

Platform `sin`. Fab empty on all rows: "We fabricated SiN waveguides" (p.3) with authors at Fuzhou University,
Ghent University-IMEC and Zhejiang University (no single org). No facility named; no process_name (generic PECVD /
contact-lithography flow, no named process).

| component | class | key values |
|---|---|---|
| sin_w1p2_as_fabricated | waveguide_platform.straight | 5.99 / 4.99 / 2.63 dB/cm at 1525 / 1550 / 1600 nm (cutback, TE); N-H absorption 3.36 dB/cm (derived difference); film index 2.01 at 1550 nm (ellipsometry) |
| sin_w1p2_annealed | waveguide_platform.straight | 1.29 / 1.27 / 1.08 dB/cm at 1525 / 1550 / 1600 nm; confinement 81 % TE / 76 % TM (simulated) |
| sin_w0p8 / w0p9 / w1p0 / w1p1 / w1p5_annealed | waveguide_platform.straight | Fig. 5 reads at 1550 nm: about 3.11 / 2.11 / 1.35 / 1.45 / 0.70 dB/cm (`extracted_from_figure`) |
| sin_w2p0_annealed | waveguide_platform.straight | 0.58 dB/cm best at 1550 nm; confinement 84 % TE / 79 % TM (simulated) |
| sin_fwm_w2p0_h720 | waveguide_platform.straight | gamma 2.62 /W/m (`author_estimate`); A_eff about 1.07 um2 (simulated); 2.0 um x 720 nm, 2.2 cm |
| cleaved_facet_lensed_fiber | fiber_chip_coupler.edge | about 9 dB per facet (`author_estimate`, origin not stated) |

Each loss row carries width, 580 nm thickness (Table 1), 5 um BOX, 3 um cladding (annealed rows) and the 100 um spiral
bend radius.

Not entered (why):
- n2 about 6.94e-19 m2/W (abstract, p.9): no registry parameter (registry gap below).
- 0.21 dB/cm post-anneal 1525-1600 nm difference and the 1.55 dB/cm reduction at 1600 nm (narrative differences; in
  notes); abstract "same loss level over 1500-1630 nm" (no value or spectrum for the 2.0 um width).
- FWM conversion efficiency (Fig. 8, about 3e-7 to 1.2e-6) and idler extinction about 10 dB (Fig. 9): no waveguide
  parameter; EDFA powers are setup values. Bandgap about 3.27 eV and Si content 51.2 % (no parameters).
- Table 1 rows of other works (cited values).

Judgment calls:
- Pre- and post-anneal states of the same 1.2 um waveguides are two rows (cladding and anneal differ; before / after
  bonding precedent chen2015f).
- gamma `author_estimate` (not `measured` as bucio2019 / dave2015): Eq. (1) uses the cut-back linear loss, which is
  printed only for 580 nm thick waveguides, not for this 720 nm one, and the about 9 dB per facet coupling with no
  method. Auditor may prefer `measured`.
- 3.36 dB/cm as `absorption_loss_db_per_cm` `derived` (difference of own measurements under the paper's stated
  assumption that other loss terms are nearly wavelength-independent).
- 9 dB per facet `author_estimate` (no measurement described, chung2023 ruling) rather than `measured` (shi2024).
- Width-series rows assumed annealed and SiO2-clad because the 1.2 um Fig. 5 point equals the post-anneal 1.27 dB/cm
  value; stated in notes.

## Missing fab / facility orgs

None. `org_university_of_southampton` exists; no paper names a shared facility, foundry or MPW service.

## Registry gaps (skipped value, locator, proposed definition)

1. `subwavelength_period_nm` on reflector / resonator: SWG period 242 nm of the SWG Bragg filters and FP cavities
   (ctyroky2018 p.6). Proposal: allow `subwavelength_period_nm` for reflector and resonator (period of the SWG core
   that a Bragg grating or cavity is built on).
2. `gap_nm` (or a new `loading_separation_nm`) on reflector: lateral separation s of loading segments from the SWG core
   edge, 150-1000 nm (ctyroky2018 p.8, Figs. 4-8). Proposal: allow `gap_nm` on reflector for the edge-to-edge
   separation of side-loading / side-coupled grating elements from the guiding core.
3. `min_feature_nm` on reflector: "minimum structural features > 100 nm" (ctyroky2018 p.1, p.7, p.15).
4. `n2_m2_per_w` (new): nonlinear refractive index 6.94e-19 m2/W of the PECVD SiN waveguide (wang2018h p.1, p.9).
   Proposal: Kerr nonlinear index of the core material as extracted by the source (from gamma and A_eff, Z-scan,
   ...), method in condition; classes waveguide_platform, resonator, frequency_converter, amplifier.
5. (low) self-coupling coefficient kappa' of a grating (ctyroky2018 Fig. 8(b), about 0.0084 um^-1); film strain
   0.13 % (nedeljkovic2017 p.10); FWM conversion efficiency on waveguide_platform (wang2018h Fig. 8).
