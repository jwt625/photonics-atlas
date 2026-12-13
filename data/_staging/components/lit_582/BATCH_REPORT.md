# Batch lit_582 report

Distilled 2026-12-12. Papers: srinivasan2018, dimitropoulos2004, morichetti2007, lu2016c. Totals: 11 components,
55 metric rows, 0 attribute rows (no modulators). Validation: `merge_component_staging.py
data/_staging/components/lit_582 --dry-run` -> +11 components, +55 metrics, errors 0, no warnings on batch rows
(the 5 duplicate-value warnings printed are on already-merged rows of other papers). Page-1 titles of all four cached
texts match their source rows; no correction / erratum; no garbled text layer; no existing component rows for these
sources. Notes scanned: no component / metric ids, decision ids, rule numbers, e-mail or postal addresses.
Generator script: session scratchpad `lit_582/gen.py`.

## srinivasan2018 (OME invited review, magneto-optical garnets and waveguide isolators)

- Components 0 / metrics 0 (review; rule 3, D259 / D259a / D408, as wang2020 / fontaine2022 / kovach2020).
- Every device value is credited to cited work, most of it the senior author's group: patterned YIG waveguide 1 dB/mm
  at 1.55 um (p.3, ref. [28]); TE-mode Faraday-rotation isolators -8 dB (Ce:YIG / YIG, 500 nm SOI, 4.1 mm, Stokes angle
  0.74 pi) and -11 dB (Bi:TIG, 340 nm SOI, 3.4 mm, 0.83 pi) (p.9, Fig. 8(b) "Reproduced from [23]"); NRPS isolator /
  circulator values >= 30 dB, 19.5 dB, 22 dB (p.8, refs. [40], [20], [43]); 45 deg rotation in 360 um (Fig. 5(b), ref.
  [38], simulation). Faraday rotation values (-3700, -3200, -2600, +500, +200 deg/cm) are film material properties,
  also cited ([16], [34], [38], [39]).
- Fab / facility: none (no rows). The acknowledgment names the Characterization Facility and the Minnesota Nano Center
  (p.9) for "parts of this work", which is the reviewed earlier work.

## dimitropoulos2004 (Opt. Express, phase matching of CARS / FWM in Si waveguides; theory)

- Components 2 / metrics 6, both `row_kind: design`, `frequency_converter.other` (CARS Stokes <-> anti-Stokes
  conversion through the Raman resonant susceptibility).
  - `cars_converter_2cm_model`: printed peak Stokes-to-anti-Stokes conversion ~18 % at phase matching (2 cm, 4 um2,
    400 mW at 1434 nm, 10 MW/cm2; p.4, Fig. 1), `simulated`, plus length 2 cm (`derived` um). The sentence names both
    assumed losses (0.1 and 1 dB/cm) without saying which curve gives 18 %; Fig. 1 peaks read about -5 dB (~32 %) and
    -8 dB (~16 %), recorded in notes (D417-style conflict note).
  - `soi_rib_cars_pm_w2p3um`: phase-matched rib w = H = 2.3 um, slab h = 1.38 um, air cover; phase matching at Stokes
    ~1520 nm (`simulated`, p.9, Fig. 7); w / H / h rescaled um -> nm (`derived`, D157).
- Not entered: ~20 dB efficiency drop per 10 cm-1 mismatch (p.4), waveguide-dispersion contribution ~11 cm-1, minimum
  mismatch ~360 cm-1 for the H = 1.4 um family, Fig. 6 optimum w ~2.35 um (notes): no registry parameters; material
  susceptibilities (bulk Si, cited); the 1e-5 efficiency of the earlier experiment (ref. 4, cited).
- Fab / facility: none (design only; DARPA funding only).

## morichetti2007 (JLT invited, box-shaped Si3N4 / SiO2 TriPleX waveguides)

- Components 8 / metrics 37 (5 fabricated, 3 design), platform `sin`, process_name "TriPleX technology".
  - `bs_wg_t65_series` (fabricated, straight, hx 0.5-4 um, 6.25 cm): propagation loss 0.06-0.08 dB/cm TE, third
    telecom window, `author_estimate` (fiber-to-fiber IL minus BPM-simulated facet loss; abstract / conclusion
    "< 0.1 dB/cm" in notes); fiber-to-fiber IL < 1 dB (widths except 0.5 / 3.5 um), `measured`.
  - `bs_wg_t65_hx1um`, `bs_wg_t65_hx2um` (fabricated, straight): Fig. 10 IL (0.82 / 0.75 dB), Fig. 11 PDL (0.46 /
    0.58 dB), Fig. 13 measured TE / TM group index (1.5025 / 1.4985; 1.5125 / 1.4935), all `extracted_from_figure`;
    width, 65 nm Si3N4 layer thickness, 8 um lower cladding, >= 5 um top cladding.
  - `bs_bend_t65_hx1um`, `bs_bend_t65_hx2um` (fabricated, bend, TE): printed bound < 0.15 dB/rad for R >= 750 / 500 um
    stored as `bend_loss_db_per_90` < 0.24 dB (x pi/2, `derived`); smallest-radius points read off Fig. 14 (1.03
    dB/rad at 500 um -> 1.62 dB; 1.75 dB/rad at 250 um -> 2.75 dB, `extracted_from_figure`).
  - `bs_t150_hx0p6_design` (design, bend): simulated radiation loss < 0.01 dB/rad (-> 0.016 dB per 90 deg) down to
    R = 65 um TE / 85 um TM.
  - `ss_t150_w1p5_design` (design, straight): simulated n_eff TE 1.479 / TM 1.46 and TM bend loss > 0.1 dB/rad
    (-> > 0.16 dB per 90 deg) at R ~500 um.
  - `bs_t65_hx1p1_facet_design` (design, `fiber_chip_coupler.edge`): simulated coupling loss < 0.15 dB per facet and
    PDL < 0.05 dB to ~3.5 um MFD fibers, 1550 nm.
- Not entered: TM propagation loss "about 0.17 dB/cm more than TE ... independent of the waveguide width" (p.8; no
  per-length PDL parameter; conflicts with the conclusion "PDL (< 0.1 dB/cm)", p.9; both in notes); group / phase
  birefringence (Fig. 12; no parameter); bend PDL in dB/rad (Fig. 15; no per-angle PDL parameter); BPM bend points
  (asterisks) and BPM facet-loss curve (figure-only simulated values; the curve is summarized in a note);
  DS waveguide and A-shaped waveguide / coupler (Figs. 2, 6, 7: effective indices of a generic family and a
  polarization-insensitive coupler gap g = 0.79 um with no printed performance value, geometry-only, rule 9); t = 250
  nm "FSR up to 2 THz" ring capability (no specific design); effective index contrast equivalences (3 %, 20 %);
  single-mode width limits (notes); the other widths of Figs. 10-13 (only the two widths also used for bends got
  their own rows; series statements on the series row).
- Fab / facility: `org_lionix` (LioniX BV, 2007 entity) on the five fabricated rows, borderline: "an emerging
  technology named TriPleX and developed at LioniX BV was employed" for the prototypes (p.6) names the org with the
  process (Contract v7 "name the org with the process"), three authors at LioniX BV, and the acknowledgment thanks
  named staff "in the fabrication of the TriPleX waveguides" (p.10, org not named; D84b). No sentence states outright
  that LioniX fabricated them; an auditor may prefer fab empty (bauters2011a precedent: process named, no org). No
  facility. Missing orgs: none.

## lu2016c (Optica, heralded single photons from a high-Q Si microdisk)

- Components 1 / metrics 12: `si_microdisk_r4p5` (`resonator.disk`, `soi`, air-clad undercut disk on a silica
  pedestal; same layout and field use as the merged jiang2015 microdisk row).
  - q_intrinsic ~3.33e5 / 5.09e5 / 4.68e5 at 1497.1 / 1515.6 / 1534.4 nm, `author_estimate` (D403; extraction not
    described in the main text, Supplement 1 not cached).
  - FSR ~2437 GHz (`derived`, printed 2.437 THz).
  - q_loaded ~1.03e4 / 2.43e4 / 1.90e5 / 4.06e5 from the Fig. 4(b) caption, `measured` (fitted traces), one row per
    coupling condition with Tc and extraction efficiency in condition; wavelength 1534.4 nm inferred.
  - loaded photon lifetimes 41 / 36 ps (signal / idler), `author_estimate` (method not stated; jiang2015 / D256a
    precedent).
  - radius 4.5 um and thickness 260 nm `design_target`.
- Not entered: photon-pair / heralding metrics (Klyshko efficiency 48 % and 46 %, conditional self-correlation 0.049 /
  0.003, cross-correlation 2610 +/- 270 and 43 +/- 2, self-correlation 1.60, triple-coincidence ratio 72 %,
  extraction efficiency 13.2-97.8 %; no registry parameter, D250 / D812); FSR difference 0.35 GHz; loaded-linewidth
  bound > 0.77 GHz (a regime condition); tapered fiber (83.0 % transmittance), SNSPDs (78 % DE, 157 ps jitter),
  demultiplexer (77.3 %) are setup equipment (rule 13). All in component notes.
- Fab: `org_university_of_rochester` from the author contributions "W. C. J. fabricated the device" (p.7; W. C. Jiang
  at the Institute of Optics, University of Rochester; D80b). Facility: `org_cornell_nanoscale_facility` ("performed in
  part at the Cornell NanoScale Science and Technology Facility (CNF)", p.7; jiang2015 precedent). Missing orgs: none.

## Judgment calls (for the audit)

1. morichetti2007 fab `org_lionix` borderline (see above); flip to empty if the auditor reads "developed at" as the
   technology's origin only.
2. morichetti2007 box height: Sec. III-IV say hy = 1 um, Figs. 12-15 captions say hy = 0.6 um; no height row entered,
   conflict noted on every fabricated row.
3. morichetti2007 bend values: dB/rad converted to `bend_loss_db_per_90` (x pi/2), `derived` for printed bounds,
   `extracted_from_figure` for figure points, `simulated` for design rows (D1186); Fig. 14 shows the hx = 1 um point
   at 750 um about 0.19 dB/rad, above the printed < 0.15 dB/rad bound (printed bound kept, conflict in notes).
4. morichetti2007 wavelength: no wavelength is printed with the measurements; C band inferred from "third telecom
   window" (p.7) and the 1.55 um material indices; the series loss row carries the band as stated.
5. morichetti2007 "< 0.15 dB/facet" of the conclusion is placed on the simulated design row only (no measured
   per-facet value exists in the paper).
6. dimitropoulos2004 Fig. 1 model kept as its own design row (cross-section area only, no geometry), platform `soi`
   from the SOI scope of Sec. 2; the 18 % is entered as printed with the loss-curve ambiguity in condition / notes.
7. lu2016c q_loaded wavelength 1534.4 nm inferred (heralded idler; Q_L / (1 - eta_e) ~ 4.7e5 for all four traces
   matches that mode's Q_i). The same arithmetic suggests the coupling regime of that mode is fixed by the data
   (D403 exception); q_intrinsic kept `author_estimate` because the paper does not state the extraction.

## Registry gaps (proposals; skipped value + locator)

1. `birefringence` (waveguide_platform; group and phase birefringence n_TE - n_TM, kind in condition, sign as
   printed): morichetti2007 Fig. 12 (p.8), group ~4e-3 / phase ~0.6e-3 at hx = 1 um, ~0.019 / ~0.009 at 2 um; SS
   design > 1e-2 (p.3).
2. `pd_prop_loss_db_per_cm` (waveguide_platform; TM minus TE propagation loss per length): morichetti2007 "about
   0.17 dB/cm" (p.8) and "< 0.1 dB/cm" (p.9).
3. `bend_pdl_db_per_90` or a per-angle PDL convention for bends: morichetti2007 Fig. 15 (p.9), ~1.15 dB/rad (hx = 1
   um) and ~1.9 dB/rad (hx = 2 um) at R = 500 um.
4. `width_tolerance_nm` for frequency_converter (criterion in condition): dimitropoulos2004 width < 70 nm and etch
   depth < 10 nm for phase mismatch < 1.3 cm-1 (p.11).
5. Photon-pair source metrics (heralding / Klyshko efficiency, CAR or cross-correlation peak, conditional
   self-correlation): lu2016c p.1-6 (values above); previously deferred (D250), second paper in this group after
   jiang2015.
