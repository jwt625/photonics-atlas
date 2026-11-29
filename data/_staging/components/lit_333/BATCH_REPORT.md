# Batch lit_333 report

Papers: lit:xu2021e, lit:obrien2009, lit:harris2018, lit:xu2007a. Verified 2026-11-29.
Totals: 3 components, 17 metric rows. `merge_component_staging.py data/_staging/components/lit_333 --dry-run`:
+3 components, +17 metrics, 0 errors.

Page-1 checks: all four cached texts are the papers of their source rows. xu2021e is the arXiv v1 preprint (page-1 title
"11 TeraFLOPs per second photonic convolutional accelerator for deep learning optical neural networks", journal title
"11 TOPS photonic convolutional accelerator for optical neural networks"). obrien2009 is arXiv:1003.3928v1 (page-1 title
"Photonic quantum technologies"; the compile stamp prints "Dated: November 26, 2024", an arXiv rebuild artifact).
harris2018 (Optica review) and xu2007a (Optics Express) are the journal PDFs. None is a correction or erratum.

## lit:xu2007a (12.5 Gbit/s carrier-injection Si micro-ring modulator) - 1 component / 10 metrics

- `cmp_lit_xu2007a_ring_r5_pin` (resonator.ring, soi_rib): Q ~20,000 (q_loaded, measured, wavelength 1558.86 nm
  read off Fig. 1 and marked inferred), notch about 17 dB (extracted_from_figure, Fig. 1, +/- 0.5 dB), extinction
  > 10 dB held over > 50 nm gap variation (measured, p.3), resonance spread ~1 nm (wavelength_spread_nm,
  author_estimate), ng 4.3 (author_estimate, origin not stated), geometry R 5 um, width 450 nm (ring and bus),
  slab 50 nm, gap ~200 nm (design_target).
- Not entered: modulator values (12.5 Gbit/s, ~9 dB modulated ER, 58 uA at 1.8 V, 7.7 kOhm measured series resistance,
  ~1 fF estimated junction capacitance, simulated rise / storage times 192 / 114 / 110 ps): rule 2 / D250, EO-atlas
  candidate (the EO atlas has no row for this DOI). The ~10 C local heating needed to correct the ~1 nm spread is an
  estimate, not a measured tuning efficiency. Eq. (2) inputs (confinement 0.8, junction volume, nf) are model inputs.
- Fab / facility: fab empty ("this device is fabricated using the e-beam lithography", process "similar to" ref. [5];
  no org named, D80b). Acknowledgment names DARPA and ARO funding only; no facility.
- Judgment calls: (1) the strip height "200 nm on top of a 50-nm-thick slab" (p.2) is printed as the height above the
  slab; total Si thickness and etch depth are not stated as such, so `core_thickness_nm` / `etch_depth_nm` are not
  entered (core_material carries the printed wording). (2) Q wavelength from the Fig. 1 resonance (the Q sentence
  refers to lambda0 of Fig. 1). (3) Cladding SiO2 from the Fig. 1 inset schematic.

## lit:xu2021e (11 TOPS photonic convolutional accelerator, arXiv preprint) - 2 components / 7 metrics

- `cmp_lit_xu2021e_mrr_r592` (resonator.ring, glass): Q > 1.5 million (q_loaded, author_estimate: no Q measurement
  shown, the sentence carries refs. [22, 23] / [31], D80i borderline; C band inferred), FSR ~48.9 GHz (measured: Fig.
  3(f) label on this paper's measured comb spectrum), R 592 um (design_target), core 3 um x 2 um (SEM labels in Fig.
  3(b), um -> nm derived, D256).
- `cmp_lit_xu2021e_soliton_crystal_comb` (laser.comb, glass): channel spacing ~48.9 GHz (D83b: "spacing", no pulse
  characterization), > 90 comb lines over 1540-1570 nm. Cross-noted with the MRR row (D396).
- Not entered: D2/2pi ~70.83 kHz and the mode crossing at ~1552 nm (Fig. 3(c); no dispersion parameter, D81 / D250);
  comb optical bandwidth ~36 nm (no comb-span parameter, D81); "< 1 mm2" footprint (p.19; geometry-only and it
  conflicts with a 592 um radius, ring area about 1.1 mm2); ">100 mW" potential power consumption (rests on ref. [30],
  rule 3); WaveShaper "< 500 ms" reconfiguration time (purchased instrument, no measured value); 40 GHz iXblue
  modulator (rule 2), Finisar balanced PD, SMF delay lines (~17 ps/nm/km), pump laser and amplifier (rule 13). System
  values (TOPS, accuracy 88 %, baud rates) are not component metrics.
- Fab / facility: fab `org_city_university_of_hong_kong` + `org_xian_institute_of_optics_and_precision_mechanics` on both
  rows from the author contributions (p.9: "S.T.C. and B.E.L. designed and fabricated the integrated devices"; Chu at
  aff. 4 City University of Hong Kong, Little at aff. 5 Xi'an Institute of Optics and Precision Mechanics of CAS;
  D80b two-org precedent). No facility statement. No process name (only "CMOS-compatible doped silica platform").
- Judgment calls: (1) platform `glass` for the high-index doped silica (Hydex-type) core, following
  lit:chen2006a; the paper does not name Hydex. (2) Fab orgs also on the comb row because the comb is generated in the
  same MRR chip; the coordinator may prefer them on the MRR row only. (3) SEM-labelled 3 / 2 um entered as `derived`
  (unit conversion); figure renumbering: Methods says "Fig. 2b" for the MRR image that the render shows as Fig. 3(b).

## lit:obrien2009 (Photonic quantum technologies, review, arXiv preprint) - 0 components / 0 metrics

- Every device value is cited work (rule 3): squeezing records 6 / 7 / 9 / 10 dB (refs. 62-66), Si APD ~70 % at
  800 nm (generic commercial), QD source indistinguishability 81 % / 90 % (refs. 86, 98, 99), nanocavity pi/4 phase and
  50 % amplitude modulation (ref. 110), silica-on-silicon quantum circuits (ref. 84). Fig. 6 is credited "from
  Reference 87"; Fig. 5 is a schematic / simulation illustration with no values. No fab or facility statements.

## lit:harris2018 (Linear programmable nanophotonic processors, Optica review) - 0 components / 0 metrics

- Every device value belongs to cited or the authors' own earlier work (rule 3, D259 / D408): 26-mode 88-MZI PNP
  (ref. [1]), six-mode silica PNP and 0.4 dB fiber coupling (ref. [15]), vowel ONN 138/180 (ref. [2]), 4x4 meshes
  (refs. [26], [27]); phase-shifter bandwidths (refs. [29]-[32]), 2 um bend radius (ref. [28]), "limited to coupling
  losses of 3 dB" for SOI PNPs is a generic statement. Table 1 is phase settings (theory). Fig. 2 and Fig. 6 captions credit the cited papers; Fig. 4 illustrates ref. [26]
  (text p.4).

## Missing orgs

None: City University of Hong Kong and the Xi'an Institute of Optics and Precision Mechanics are in the registry.

## Registry gaps

No new proposals. Skipped values that would need parameters already rejected or deferred: integrated dispersion
D2/2pi ~70.83 kHz (lit:xu2021e p.12 Fig. 3(c); dispersion rejected D81 / D250), comb optical span ~36 nm (lit:xu2021e
p.4; comb span rejected D81), modulator series resistance 7.7 kOhm (lit:xu2007a p.4 / p.6; modulator metric, EO atlas).
