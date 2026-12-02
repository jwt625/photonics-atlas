# Batch lit_388 report (2026-12-02)

Papers: lit:marpaung2013, lit:takahashi2007, lit:taguchi2011. Totals: 5 components, 37 metric rows.
Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_388 --dry-run`
-> `batch lit_388: +5 components, +37 metrics; errors 0` (two pre-existing duplicate-value warnings in other batches,
guo2024a and ni2025b, unrelated).

Page-1 title check: all three cached texts are the source-row papers (marpaung2013 = arXiv 1211.4114 v1 of the
Laser & Photonics Reviews article "Integrated microwave photonics"; takahashi2007 and taguchi2011 = the Optics Express
papers). None is a correction / erratum.

## lit:marpaung2013 (review; garbled_text_layer, garbled page 12)

- Components: 0. Metric rows: 0.
- The paper is a review of integrated microwave photonics (InP, silica PLC, SOI, TriPleX platforms; FM
  discriminators, OPLL receivers, MWP filters, beamformers, delay lines, arbitrary waveform / UWB generation). Every
  device value in the text sits in a sentence or figure caption attributed to a cited work, including the co-authors'
  own Twente / LioniX / UPV results (TriPleX loss 0.045 dB/m [101], double-stripe 0.095-0.12 dB/cm [93], beamformers
  [86,87,89,90], ORR FM discriminator [134], InP RAMZI discriminator [140]): not entered (rule 3, D259 / D408).
- Considered and not entered: "integrated spot size converters ... commercially available with typical coupling
  efficiency ... better than 80 % (e.g. smaller than 1 dB)" for TriPleX (p.10 Sec. 4.4). No citation, but it is a
  generic product statement for a platform family (no specific device, no wavelength, no measurement in this paper),
  not a result of this source; review values stay out (rule 1).
- Figures are reproduced from the cited works ("from [N], courtesy of ..."); none is new data.
- Missing orgs: none (no fab / facility roles).

## lit:takahashi2007 (Kyoto University, Si 2-D PhC heterostructure nanocavity, 2.1 ns)

- Components: 4 (`resonator.photonic_crystal`, platform `soi`), one per excitation-waveguide separation design
  (4, 5, 6, 7 hole rows; same cavity design). Metric rows: 20 (4-row 3, 5-row 2, 6-row 10, 7-row 5).
- Entered: photon lifetimes 1.01 / 2.13 / 1.78 ns (Fig. 3) and 2.04 / 2.04 / 2.02 ns (Fig. 4(b), pulse widths
  4 / 6 / 8 ns); Q from omega tau as q_loaded (1.20 x 10^6 measured, 2.52 x 10^6 measured, 7-row 2.11 x 10^6 derived);
  spectral Lorentzian linewidths 1.6-2.0 pm and 0.4-0.7 pm with Qload 0.8-1.0 x 10^6 and 2.3-4.0 x 10^6; 4-row
  intrinsic Qexp 1.40-1.75 x 10^6 (author_estimate, D403); Qideal 1.5 x 10^7 and mode volume 1.4 (lambda/n)^3
  (simulated); slab 250 nm, hole diameter 230 nm (radius 115 x 2, derived), x lattice 410-420 nm, sidewall > 89 deg
  (tilt < 1 deg, derived).
- Not entered: sigma of hole radius / position 0.6-1.0 nm (current) vs 1.0-1.4 nm (previous) from the FDTD
  comparison of Fig. 5 (p.8; no registry parameter, model estimate); Fig. 5 curves (simulated, no labels to tie);
  measurement resolution 140 ps and wavelength-meter accuracy +/- 0.15 pm (setup, in condition); cited own earlier
  work (D259): Qexp ~10^6 of ref. [3], Qexp 2.0 x 10^6 and 1.7 ns of ref. [5] (p.2); the "Qideal 10^9" design
  "reported elsewhere" (p.8, D259 forthcoming paper).
- Fab / facility: fab `org_kyoto_university` (see judgment call 2). No facility; "Kyoto Nanotechnology Cluster" in
  the acknowledgments is a support programme (D80c). Missing orgs: none.

## lit:taguchi2011 (80 heterostructure nanocavities, average Q 3 million)

- Components: 1 array-level row (D165), `resonator.photonic_crystal`, platform `soi`, n = 80. Metric rows: 17.
- Entered: q_loaded best 3.87 x 10^6, range 2.30-3.87 x 10^6 (n 80), mean 3.04 x 10^6 (n 80); photon lifetime range
  1.92-3.23 ns; mean resonance 1574.37 nm, std 0.33 nm, max-min 1.90 nm; linewidths < 1 pm; thermal drift ~80 pm/K
  (author_estimate from "about 1 degree ... 0.08 nm"); simulated Qideal 1.4 x 10^7 at 1579.21 nm, Qfluc 6.0 x 10^5 -
  2.8 x 10^6 over 30 patterns (sigma_hole 1 nm), simulated mean 1579.32 nm and std 0.48 nm; slab 220 nm, hole
  diameter 220 nm (radius 110 x 2, derived), x lattice 410-420 nm (y 710 nm in condition).
- Not entered (no registry parameter / model estimates): Qloss 3.88 x 10^6 (Eq. (1), p.4); sigma_hole 0.58 / 0.36 /
  0.69 nm, constant Qloss 6.27 x 10^6, Qloss_fluc 9.98 x 10^6 and the fitted coefficients 7.73e-7 / 2.99e-7 per nm^2
  and 0.48 per nm (Eqs. (2)-(6), p.5-6); yield 100 % (p.4). Cited own earlier work (D259): Qexp ~2.5 million and
  2.0-2.5 million of refs. [2,18] (p.2).
- Fab / facility: fab empty (see judgment call 3); no facility (acknowledgments list funding programmes only).
  Missing orgs: none.

## Judgment calls for the auditor

1. takahashi2007 row split: one component per excitation-waveguide separation (4 / 5 / 6 / 7 rows), as sibling
   designs (rule 9; katsumi2018 / deotare2009 precedent). Design-level values shared by all four (Qideal, mode
   volume, slab, hole, lattice, sidewall) are entered once on the 6-row (headline) row with a cross-note on the
   others. The Fig. 2(b) spectral six-row cavity and the Fig. 3(b) time-domain six-row cavity are put on one row but
   the paper does not say they are the same physical cavity (noted). The Fig. 4(b) seven-row cavity from "a different
   process run" shares the 7-row design row (rows carry that condition).
2. takahashi2007 fab `org_kyoto_university`: first-person fabrication statements ("We have succeeded in fabricating",
   "we optimized the fabrication conditions", p.1, p.4) and all six authors list Kyoto University (Song also
   Sungkyunkwan University; D83c). The process sentence itself is passive and refers to ref. [2]. If the auditor reads
   D80b strictly, empty it.
3. taguchi2011 fab empty: "We fabricated 8 such samples" (p.3) is first person, but the corresponding author lists
   Osaka Prefecture University and JST PRESTO only, the other four Kyoto University (D154). Cladding left empty: the
   paper does not describe the air-bridge (process "described previously").
4. Qexp from photon lifetime (omega tau) entered as q_loaded in both papers although the authors call it Qexp
   (takahashi2007 argues Qload ~ Qexp because T0 ~ 1.0 for six / seven rows); katsura2023 / asano2017 precedent.
5. takahashi2007 7-row q_loaded 2.11 x 10^6 is not printed: derived as 2 pi c tau / lambda0 from the printed 1.78 ns
   and 1592.2 nm (the same formula reproduces the printed 2.52 x 10^6 and 1.20 x 10^6). Delete if computed Q values
   are unwanted.
6. takahashi2007 4-row and 6-row spectral rows take wavelength_nm from the Fig. 2 axes (1592.92 / 1593.49 nm,
   wavelength_inferred true); Qload from lambda0 / delta-lambda entered as measured (ashida2018 m1 precedent);
   Qexp = Qload / sqrt(T0) as author_estimate (D403; the paper also says T0 is overestimated).
7. takahashi2007 Qideal entered as q_intrinsic (simulated) on the measured 6-row resonance with wavelength_inferred
   (simulation wavelength not printed); taguchi2011 Qideal at its printed design wavelength 1579.21 nm. Whether the
   FDTD Q includes the excitation-waveguide load is not stated in either paper (noted).
8. taguchi2011 thermal_drift_pm_per_k 80 (approx, author_estimate): the paper states the correspondence between a
   ~1 degree temperature fluctuation and a 0.08 nm shift without saying how it was obtained.

## Registry gaps (skipped values, proposed definitions)

- Hole-disorder standard deviation sigma_hole (takahashi2007 p.8 Fig. 5: 0.6-1.0 nm; taguchi2011 p.5-6: 0.58 /
  0.36 / 0.69 nm; also ashida2018 0.57 nm, asano2017 0.25 nm in merged notes): proposed `hole_disorder_sigma_nm`
  (resonator, reflector; nm; standard deviation of air-hole radius / position variation estimated by comparing
  measured Q or resonance spread with disorder simulations; method and which quantity in condition; basis
  author_estimate). Several notes-only precedents now exist.
- Q_loss / Q_imperfection (taguchi2011 p.4: 3.88 x 10^6 from 1/Qexp - 1/Qideal): proposed `q_loss` (resonator;
  "1"; Q of the fabrication-imperfection loss alone, from 1/Q_meas - 1/Q_design; basis derived or author_estimate).
  Single value in this batch.
