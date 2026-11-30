# Batch lit_350 report

Papers: lit:khilo2010, lit:dangel2015, lit:yuan2012. verified_on 2026-11-29. Validation:
`merge_component_staging.py data/_staging/components/lit_350 --dry-run` -> +9 components, +71 metrics, 0 errors
(two WARN lines belong to merged rows of other batches). Page-1 titles match the source rows for all three papers.

## lit:khilo2010 (6 components / 53 metrics, all `row_kind: design`)

Simulation-only paper (EME FIMMWAVE / FIMMPROP plus 3D FDTD checks); nothing fabricated.

| component | metrics | content |
|---|---|---|
| `cmp_lit_khilo2010_twostage_mfd4_si105` | 15 | 0.22 dB EME at 1550 nm (design criterion), 0.17-0.18 dB FDTD 1500-1600 nm (p.14, Fig. 10(a)); full geometry |
| `cmp_lit_khilo2010_twostage_mfd4_si220` | 16 | 0.22 dB EME TE; FDTD TE about 0.20-0.25 dB and TM about 0.26-0.36 dB read off Fig. 11(a) (D454); full geometry |
| `cmp_lit_khilo2010_invtaper_mfd4_si105` | 5 | reference pure inverse taper of Fig. 10(b): about 2.2-3.0 dB (figure reading) |
| `cmp_lit_khilo2010_invtaper_mfd4_si220` | 6 | reference pure inverse taper of Fig. 11(b): TE about 1.95-2.95 dB, TM about 0.85-1.8 dB |
| `cmp_lit_khilo2010_twostage_w10` | 6 | Sec. 3 worked example (W = H = 10 um, n 1.50): about 800 um at 5 % loss |
| `cmp_lit_khilo2010_invtaper_w10` | 5 | same example with an inverse taper only: about 6 mm at 5 % loss |

Not entered and why:
- Fiber-to-input mode mismatch 0.2-0.3 dB and the resulting "approximately 0.5 dB" total (p.7, p.17): stated for the whole design family, not for one design (D254). Recorded in component notes.
- Exit loss 0.09 dB (600 nm Si) / 0.04 dB (1 um Si) and inverse-taper scattering about 0.1 dB / 0.5 dB at an assumed 20 dB/cm (p.7, p.17): family statements / assumed input, notes only.
- Sweep curves of Figs. 2-9 (lengths vs index, height ratio, MFD 8.0 um designs, length-reduction factors 2x / 3x / 4.5x): parametric sweep points, no single design (michaels2018 precedent, D824). The MFD 8.0 um designs have no printed geometry or loss beyond the 5 % criterion.
- Introduction values (Shoji, McNab, Almeida, Fang and others): cited work (rule 3).
- Refs. [26], [27] are the authors' earlier conference versions; no value in this paper is attributed to them (D408: kept).

Judgment calls:
- Class `fiber_chip_coupler.edge`; mode-conversion loss as `insertion_loss_db` `on_chip_excess` with the facet mismatch excluded (papes2016 precedent, D824).
- Platform empty on all six rows: the low-index waveguide (facet layer, D82f) is defined only by its index n, the material is never named (D422 / D423). Coordinator may prefer `other`.
- Stage I / II geometry mapped as: W -> `overlay_width_um`, w -> second `overlay_width_um` row (condition "stage II"), H -> `overlay_thickness_um`, h -> `overlay_slab_thickness_um` (base section of the rib taper), Si tip -> `tip_width_nm`, Si output width -> `width_nm`.
- Fiber MFD 4.0 um as `mfd_fiber_um` `specification` (design-target fiber; papes2016 / cheben2006 precedent).
- Assumed low-index n as `refractive_index` `author_estimate` (fukuda2008 precedent).
- The "about 800 um" and "about 6 mm" lengths are optimization outputs at a loss criterion: `length_um` `simulated`, not `design_target`.
- The Sec. 3 example rows (w10) and the two FDTD comparison inverse tapers were kept as separate design rows because the text prints their own values; the coordinator may drop them as comparison-only.

Registry gaps:
- Rib-taper tip width (`w_rib^tip` = 0.5 um, p.7 / p.14 / p.16): proposed `rib_tip_width_um` (fiber_chip_coupler; width at which the overlay rib of a rib taper is terminated).

Missing orgs: none (no fab or facility statement; DARPA EPIC acknowledgment is a program).

## lit:dangel2015 (1 component / 4 metrics)

| component | metrics | content |
|---|---|---|
| `cmp_lit_dangel2015_sm_polymer_wg` | 4 | SM siloxane polymer waveguide: typical loss about 1 dB/cm at 1550 nm and about 0.5 dB/cm at 1310 nm (`author_estimate`, Table 1 + p.14; no measurement shown); core 6-8 x 6-8 um |

fab `org_ibm_research_zurich` (first-person statements p.7 "In our lab, we realize SM waveguide structures", p.8 "we demonstrated SM polymer waveguides"; all authors IBM Research - Zurich). Dow Corning is the polymer supplier (note only).

Not entered and why:
- Adiabatic SOI-to-polymer coupler (Sec. 5.2, Fig. 18, Table 2: 0.8-1.1 dB TE / 0.8-1.3 dB TM per coupler, misalignment penalties < 0.6 / 0.3 dB at +/- 2 um): the paper states these are a summary of its ref. [22] (lit:soganc2013, already in `data/components/`). D259 / D408.
- Fig. 19 temperature dependence (no significant change up to 70 C, normalized loss): same sample as ref. [22], and no registry parameter.
- Table 1 MM polymer (0.05 dB/cm at 850 nm) and SOI (3 dB/cm) columns: earlier work (refs. [6]-[11]) / generic comparison (rule 3).
- Table 1 "typical x/y-coupling tolerance" 1 um for SM butt coupling: loss criterion not stated (not a 1-dB tolerance).
- IBM Si photonics building blocks (Sec. 3, Fig. 7): cited refs. [13]-[15], no values.
- Core thickness control +/- 0.5 um, index contrast 0.005-0.008, 7 um / 50 um pitch test arrays: notes (no matching parameter for index contrast on waveguide_platform; pitch_um not allowed for waveguide_platform).

Judgment calls: the typical losses are entered with `statistic: typical`, `qualifier: approx`, `author_estimate` (D707 wang2023f: value stated, no measurement). Not attributed to dangel2013 (that paper's rows are MM 850 nm only).

Registry gaps: core-cladding index contrast (`index_contrast`, waveguide_platform; printed 0.005-0.008, p.7); `pitch_um` for waveguide_platform arrays (50 um, p.8).

Missing orgs: none.

## lit:yuan2012 (2 components / 14 metrics, both `row_kind: design`)

| component | metrics | content |
|---|---|---|
| `cmp_lit_yuan2012_psr_inp` | 12 | IL < 0.37 dB (TE0) / < 0.46 dB (TM0) and PER > 25 / > 27 dB over 1528-1612 nm; width tolerances +/- 140 nm (TE, 1570), +/- 120 nm (TM, 1570), +/- 80 nm (C + L); length 1350 um, width taper 900 um, core 370 nm, cladding 170 nm, etch 170 nm |
| `cmp_lit_yuan2012_au_te_polarizer` | 2 | integrated Au TE polarizer: ER about 18 dB in 30 um (`author_estimate`, no transmission shown) |

Not entered and why:
- Abstract bounds "IL below 0.5 dB, PER over 25 dB for both modes": coarser restatement of the per-mode p.7 values.
- Comparison tolerance +/- 0.05 um of ref. [21]: cited work.
- Section widths, Y-branch widths / separations, pre-converter dimensions: in component notes (no role-specific parameters for a three-section PSR; `width_nm` would not say which width).
- 95 % / 5 % split of the rotation and the effective-index curves (Figs. 2-3): design analysis, no device metric.

Judgment calls:
- Polarizer split into its own `polarization.other` row (D396 style, cross-note) since its ER is a separate stated value.
- Polarizer ER wavelength not stated: `cl_band` inferred (device designed for 1528-1612 nm).
- `etch_depth_nm` 170 `derived` from "etching through the InP upper cladding layer until reaching the InP/InGaAsP interface" with the 170 nm cladding.
- `insertion_loss_db` scope `per_component` (dai2011a precedent).

Registry gaps: none new.

Missing orgs: none (design-only; no fab or facility statement). Authors' affiliations (Mitsubishi Electric Research Laboratories, University of Notre Dame, Mitsubishi Electric Corporation) are header-batch data, not entered here.
