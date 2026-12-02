# lit_374 batch report

Distilled 2026-12-02. Papers: lit:he2011, lit:wang2011a. Totals: 5 components, 18 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_374 --dry-run` -> +5 components, +18 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for both papers (no erratum, no other paper). Neither had merged or staged rows.
Figure values were read from 500 dpi crops of the raster figures (he2011 Figs. 4(a), 5(a)).

## lit:wang2011a (1.3 um InAs/GaAs QD lasers monolithically grown on Si, Opt. Express 2011): 1 component, 8 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2011a_qd_ba_laser_50x3000 | laser.other | 8 |

- Platform `iii_v_on_si_epi` (chen2016 precedent, same group). Entered: Jth 725 A/cm2 (pulsed 0.1 us / 0.01 %, RT =
  Fig. 4 label 20 C), threshold 1087.5 mA (derived: 725 A/cm2 x 50 um x 3 mm), 26 mW at 1.2 kA/cm2 (ref_plane chip;
  one or both facets not stated), lasing 1302 nm, T0 44 K (20-42 C), maximum lasing temperature 42 C = 315.15 K
  (derived), stripe 50 um and length 3 mm (design_target).
- Not entered: RT PL FWHM ~30 meV, QD density 4.3e10 cm-2, PL intensity ratio vs the GaAs-substrate reference, TEM
  defect confinement within ~50 nm (material / growth results, no component parameter); 900 A/cm2 of the 1.02 um QD
  laser on Si (ref. 7, rule 3); 35-60 K T0 range of 1.3 um QD lasers (ref. 17); T0 ~ infinity with p-doping (ref. 10).
- Fab / facility: none entered. Missing orgs: none (acknowledgment names funders only, p.6).
- Judgment calls: (1) fab empty. Growth and device processing are passive ("was then directly grown", "were then
  formed", p.2 / p.4 Sec. 3); the only first-person sentence is "we first optimized the growth temperature of the GaAs
  nucleation layer" (p.2), and all authors are at University College London. Under D80b / Contract v4 this is not an
  explicit fabrication statement; the alternative is `org_university_college_london` by the wang1998 precedent (D697:
  first-person growth plus all authors at one org). (2) Whether the Fig. 5 temperature series (T0, 42 C) is the Fig. 4
  device is not stated; same design, one row (noted). (3) RT taken as 20 C from the Fig. 4 label (temperature_k
  293.15 on the Fig. 4 values).

## lit:he2011 (single virus / nanoparticle detection with WGM microlasers, Nature Nanotechnology 2011; arXiv copy with SI): 4 components, 10 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_he2011_er_toroid_laser | laser.other | 4 |
| cmp_lit_he2011_er_toroid_cavity | resonator.disk | 2 |
| cmp_lit_he2011_yb_toroid_laser | laser.other | 2 |
| cmp_lit_he2011_yb_toroid_cavity | resonator.disk | 2 |

- Cached text is arXiv 1107.0868 (preprint of the listed work) with the Supplementary Information appended (pages
  15-40); accepted as the same work (D433 precedent). Supplement locators `p.N Supp. <label>`.
- Er-doped silica microtoroid lasers (20-40 um, in air): laser row = lasing lines 1549 / 1562 nm of the two-mode
  microlaser (Fig. 4(a) caption, pump 1443 nm) and their spectrum peaks about -42 / -31 dBm (extracted_from_figure,
  ref_plane unspecified); cavity row = Q ~6e6 (q_loaded, author_estimate: unqualified, no spectrum / method / wavelength,
  carmon2004 precedent; band unspecified because pump band vs lasing band is not stated) and radius 10-20 um (derived
  range from the printed 20-40 um diameter).
- Yb-doped silica microtoroid laser (~100 um, in water): laser row = 1029 nm lasing pumped at 971.5 nm (Fig. 5(a)
  caption) and line peak about -32 dBm (extracted_from_figure); cavity row = measured Q ~6e5 in water at the 970 nm band
  (p.33 Supp.) and radius ~50 um (derived).
- Not entered: all sensing results (15 nm PS / 10 nm Au / InfA detection, 816 counted particles, jump-height std
  0.383 / 1.344 MHz, Fig. S6 histograms, Fig. S12 delta ratio 0.22) - no component parameter; beat-frequency noise
  +/-100 kHz and Gaussian std 25 kHz about a 5.06 MHz beat (Fig. S7) - noise of the particle-induced splitting signal,
  not a laser linewidth; Schawlow-Townes 15 Hz - 1.5 kHz (p.18 Supp.) computed for assumed Q 1e6-1e7 and 10 uW, not this
  device; Hz-level / 4 Hz linewidth (ref. 17, rule 3); Er toroid Q in water "less than 1e5" (p.32-33, tied to cited
  S25, origin unclear); Er 5e18 and Yb 5e19 cm-3 doping (in core_material; no parameter); FEM statement that a silica
  toroid needs > 22 um major diameter for Q > 1e8 at 1550 nm and the Fig. S2-S5 / S8-S9 / S11 simulations (generic,
  assumed V = 300 / 400 um3 and f values, no design of this paper's devices); 42 um and 30 um Er toroids of Fig. S6
  (geometry only, sensing histograms only); pump powers and thresholds (not printed; "ultra-low threshold" only
  qualitative).
- Fab / facility: fab empty (toroids "fabricated from Er-doped silica" with the process cited to refs. 22-23, Yb toroids
  "follow the same procedure"; passive, all authors at one university, D80b). Facility empty because the org is missing.
- Missing org (facility): "NRF/NNIN (NSF award No. ECS-0335765) of Washington University in St. Louis" - "This work was
  performed in part at the NRF/NNIN ... of Washington University in St. Louis" (lit:he2011 p.12 Acknowledgements).
  Neither the facility (Nano Research Facility) nor Washington University in St. Louis is in `organizations.csv` /
  `org_aliases.csv`. Proposed role: facility on all 4 he2011 rows once the org exists.
- Judgment calls: (1) Scope: chip-scale silica microtoroids on Si (carmon2004 / delhaye2007 precedent) kept in scope
  although the paper is a sensing paper; the sensing figures of merit are not entered. (2) D396: laser and cavity rows
  per doped toroid type, with cross-notes. (3) The Er laser row is the 20-40 um device family; the Fig. 4 two-mode
  device's diameter is not stated (condition says so). (4) Output powers read off OSA-style spectra with unstated
  measurement plane and resolution (ref_plane unspecified, +/-1 to 1.5 dB); the auditor may prefer to drop these three
  rows. (5) Yb Q basis `measured` (paper: "The measured Q factor"), Er Q `author_estimate` (no measurement statement).

## Registry gaps

- None required. Possible candidate (not proposed for this batch alone): a dopant-concentration parameter for
  rare-earth-doped lasers / amplifiers (he2011 Er 5e18 ions/cm3 p.3, Yb 5e19 cm-3 p.33); the bradley2014 precedent keeps
  doping in core_material.
