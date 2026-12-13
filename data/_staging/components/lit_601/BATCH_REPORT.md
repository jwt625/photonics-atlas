# lit_601 batch report

Distilled 2026-12-12. Papers: lit:poon2004a, lit:eaton2005, lit:sheng2007, lit:dumon2005. Totals: 12 components, 66
metric rows, 0 attribute rows (no modulators). `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings are
on rows of other batches). All four cached texts match their source rows (page-1 titles checked); no erratum or
wrong-paper cache.

## lit:poon2004a (Matrix analysis of microring CROWs, Opt. Express 2004): 0 rows

- Pure theory paper (transfer-matrix analysis of coupled-ring CROWs). Its numerical cases are illustrations of the
  formalism with idealized inputs (lossless rings, constant n_eff = 1.5, coupling -0.5i / -0.3i, m = 100; R = 16.4 um
  20-ring and R = 164.5 um 10-ring chains; a 2-ring FDTD check with R = 5 um and a dispersive n_eff), not a fabricated
  or proposed device with a material stack: no component rows (pudo2008 precedent for model families with no fixed
  design). Agreement with experiment is credited to ref. [22] (the authors' polymer MZI paper): not entered.
- Judgment call for the audit: the 2-ring FDTD case (p.13 Fig. 10) is the closest to a design row, but it is a
  validation of the method and reports only pulse shapes, no component performance number.

## lit:eaton2005 (heat accumulation in fs-laser-written waveguides, Opt. Express 2005): 1 component / 7 metrics

- `cmp_lit_eaton2005_af45_waveguide_1mhz` (waveguide_platform.straight, platform `glass`): fiber-to-fiber IL 2 dB
  (measured), propagation loss <= 0.3 dB/cm (author_estimate, calculated Fresnel term), 0.2 dB/cm from scattered-light
  decay (measured, method `direct`, lin2026a precedent), coupling loss 0.3 dB/facet (author_estimate, D163 /
  amorim2017 precedent), MFD 10 um, guiding-region diameter 4 um and length 5 cm (unit conversions, derived).
- Not entered: index contrast 0.007 (BeamPROP step-index fit to the MFD; no parameter for an index change of a
  written waveguide: `refractive_index` is a film's material index); "> 0.5 dB/cm" at low repetition rate (no specific
  waveguide); 0.8 dB/cm fused-silica waveguides at 522 nm (authors' own other paper, ref. 14: D259); static-exposure
  and melt-radius data (process, not component); 1737F waveguides (no numbers).
- Fab empty: first-person "we were able to write" but authors split between the University of Toronto and IMRA America
  (both may hold the laser setup; not stated). No facility. Glass vendor Schott and Corning (notes only).
- Registry gap (proposal, one value): `index_contrast` (waveguide_platform, unit 1, "core-cladding refractive-index
  difference of a written / diffused waveguide, method in condition"); skipped value 0.007, p.8 Sec. 3.3.2, simulated
  (model fit). Check whether earlier fs-written rows (camus2020 delta n in core_material) would also use it.

## lit:sheng2007 (Si-nanowire AWG with dual-tapered auxiliary waveguides, JLT 2007): 1 component / 13 metrics

- `cmp_lit_sheng2007_awg_12ch_dual_taper` (wdm.awg, row_kind `design`, platform `soi`, air cladding): simulated
  nonuniformity 0.44 dB (central 12 channels, TM, 1550 nm); envelope IL about 0.8-0.9 dB and channel spacing about
  0.8 nm read off the simulated Fig. 6 (basis `simulated`, D454, reading uncertainty in notes); gap-width tolerance
  +/-20-30 nm as `width_tolerance_nm` (simulated; condition names the gap); geometry: 12 channels, 50 arms, 50 um FPR,
  1.7 um output pitch, 120 nm gap (derived from 0.12 um), taper lengths 2.5 / 10 um, 500 x 300 nm core.
- Not entered: far-field ripple (~0.3 / 0.23 / 0.7 dB) and far-field 10-dB / 0.5-dB widths in um (image-plane
  quantities, no parameter); 2.5 dB nonuniformity for 16 channels (a different channel count of the design; notes);
  W0.5dB envelope widths in Fig. 6(b) (envelope, not a channel passband); taper-I tip width 0.1 um (`tip_width_nm` not
  allowed for wdm; notes); arrayed-waveguide end separation 1.1 um (not a channel pitch; notes); the comparison
  designs (single-tapered auxiliary waveguides, conventional AWG) have no AWG-level number beyond "no more than 8
  channels": no rows.
- Judgment call: `width_tolerance_nm` used for a gap width (definition says lateral dimension; the gap is the lateral
  dimension the paper toleranced). Alternative: notes only.

## lit:dumon2005 (Basic photonic wire components in SOI, GFP 2005): 10 components / 46 metrics

- Rows: 540 nm wire (2.6 dB/cm from 0.26 dB/mm, derived); 90-degree bends R 1-5 um (< 0.004 dB at R 5 um from text;
  R 1 / 2 / 3 um read off Fig. 1, one row with radius in condition, bogaerts2006 precedent); elliptically tapered
  crossing (< 0.65 dB at 1540 nm, crosstalk > 30 dB over 1500-1585 nm, crossing.other as bogaerts2007); 1x2 MMI 3 x 7.6
  um (< 1 dB measured, < 0.1 dB simulated, both as `excess_loss_db`); compact Y-splitter (imbalance < 0.13 dB,
  author_estimate); MZIs with 50 um, 1 mm and 20 um delay (wdm.cascaded_mzi, bogaerts2010 precedent; IL ~4 dB
  de_embedded, ER > 25 dB, FSR 11 / 0.55 / 27 nm); all-pass racetrack R 5 um in an MZI arm (coupling > 4 %, 20 dB/cm
  ring loss, 0.1 nm 3-dB width and 5-9 dB extinction of the MZI output, FSR ~14.3 nm read off Fig. 6); grating coupler
  (7.5 dB per coupler and 60 nm 3-dB bandwidth, author_estimate).
- Not entered: Y-splitter "around 1.5 dB" (stated for several Y-splitter types as a group; which type sits in the MZIs
  is not said: D254 / D159, in notes); Fukazawa et al. crossing values (cited, rule 3); optimal straight-bend offsets
  (no parameter); "very good balance" of the MMI (no number).
- Judgment calls for the audit:
  1. Fab empty on all rows: "we fabricated" plus thanks to named CMOS pilot line staff for "definition of the
     processing jobs, help and fabrication" (p.3) without naming the org; authors at Ghent University - IMEC (Photonics
     Research Group) and IMEC Silicon Process Technology Division. Same handling as dumon2004 / bogaerts2007;
     bogaerts2004 / bogaerts2006 got `org_imec` only because those papers name IMEC's CMOS environment / P-line. If the
     coordinator reads the pilot-line thanks as D84b staff thanks at IMEC, all 10 rows get fab `org_imec`.
  2. Wavelength: values without a stated wavelength get `c_band` inferred (spectra span 1500-1600 nm, crossing / MZI
     values quoted at 1540 nm), as bogaerts2006; MZI and ring rows carry the figure spans with `wavelength_inferred`.
  3. MMI "<1dB insertion loss" entered as `excess_loss_db` (balanced 1x2; the simulated "<0.1 dB insertion loss" in the
     same paragraph can only be excess loss).
  4. Grating coupler -7.5 dB / 60 nm: stated for "these couplers" in the sentence after the citation of the coupler
     design paper, no measurement shown: `author_estimate` (D80i borderline). Alternative: not entered.
  5. Imbalance < 0.13 dB `author_estimate`: the paper calls its wire-loss input "known" without saying which value.
  6. 20 um MZI FSR 27 nm `author_estimate` (no spectrum; measured or calculated not said); 1 mm FSR 550 pm `derived`
     (pm to nm), confirmed by the Fig. 4 fringe spacing.
  7. Crossing `length_um` 10 from the Fig. 2 inset dimension arrow labelled 10 um, which spans exactly the elliptical
     section (read as a labelled dimension, not a scale bar).
- Missing orgs: none needed (no fab / facility org stated by name).

## Registry gaps

- `index_contrast` for waveguide_platform (eaton2005, see above). No other gap with a skipped value.
