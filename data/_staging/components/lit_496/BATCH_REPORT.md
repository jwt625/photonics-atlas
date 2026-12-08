# Batch lit_496 report

Papers: lit:wu2006, lit:ellis2009, lit:hill2003, lit:sinobad2018. verified_on 2026-12-07.
Totals: 10 components, 71 metric rows, 0 attributes. `merge_component_staging.py data/_staging/components/lit_496 --dry-run`: 0 errors
(the 3 WARN lines it prints concern merged rows of other sources, not this batch).

Page-1 title check: all four cached texts are their source rows' papers. ellis2009: the copy is the JLT issue print
(vol. 28 no. 4, 15 Feb 2010, p.423); the registry year 2009 is the online-first year (first published 2009-08-21, p.1).
The institutional stamp line on each IEEE page was ignored.

## lit:wu2006 (Optical MEMS for Lightwave Communication, invited review, 22 p) - 0 components / 0 metrics

- Every device value is cited to a numbered reference or reprinted from earlier papers, including the authors' own
  groups' work: MARS etalon modulator and first MEMS VOA (refs [5], [12]-[16]; Fig. 1, Fig. 3), OMM 2-D switch
  (refs [29], [36]; Fig. 6 reprinted), 3-D OXCs (Lucent [49], [50], Fujitsu [44], NTT [43]), WSS mirrors (Hah et al.
  [84], [86], two-axis arrays [87], [89], [90]), WSXC [94], hybrid PLC-MEMS WSS [152]-[155], monolithic SOI 1 x 4 WSS
  (Chi et al. [159]) and 4 x 4 WSXC with the 890 x 40 um 1 x 4 MMI and 24 dB fiber-to-fiber loss (p.16, attributed to
  [161]), MEMS microdisk (Lee and Wu [168], Fig. 30 reprinted), microring ROADM [169]. Not entered (cited values).
- Fab / facility orgs: none.

## lit:ellis2009 (Approaching the Non-Linear Shannon Limit, invited review, 11 p) - 0 components / 0 metrics

- Information-theory review of fiber transmission capacity: constellation BER calculations, XPM / FWM capacity
  bounds, compilations of other groups' transmission experiments (Figs. 2, 10, 11), modelled fiber types (Table III,
  parameters "estimated", "assumed" or "predicted" from cited fibers). No photonic component of its own; transmission
  fiber spans and system amplifiers are out of component scope. Nothing entered.

## lit:hill2003 (Optimizing imbalance and loss in 2 x 2 3-dB MMI couplers via access waveguide width, 9 p) - 4 components / 45 metrics

- Components: four fabricated paired-interference 2 x 2 3-dB MMI test couplers, deep-etched InGaAsP/InP (`splitter.mmi`,
  platform `inp`), access widths 2 / 3 / 4 / 5 um (Table I, Wa/W 0.106 / 0.164 / 0.230 / 0.314), each with
  `excess_loss_db` (per_component, reference_structure: power relative to straight reference waveguides) and
  `imbalance_db` per wafer-quarter set, at 1550 nm TE, read off Fig. 13 (`extracted_from_figure`), plus Table I / Sec. IV
  geometry (MMI width / length, access width, taper length, 2 um standard width, 500 um total length, 600 nm guiding
  layer).
- Figure readings: calibrated on the embedded Fig. 13 images (axis frame lines; marker centres, overlapping set 1 /
  set 3 symbols separated by the plus-sign bar). Excess loss (dB) sets 1 / 3: Wa 2: 4.27 / 2.08; Wa 3: 1.39 / 1.56;
  Wa 4: 1.10 / 1.05; Wa 5: 0.43 / - (uncertainty about +/-0.05 dB). Imbalance (dB) sets 1 / 2 / 3: Wa 2: 0.44 / 0.41 /
  0.45; Wa 3: 0.28 / 0.20 / 0.19; Wa 4: 0.33 / 0.47 / 0.56; Wa 5: 0.20 / 0.11 / - (about +/-0.01 dB).
- Not entered:
  - Set 2 excess losses (read about 6.0, 3.5, 1.9 dB at Wa 3, 4, 5; no symbol at Wa 2 inside the 0-7 dB axis): p.9 says
    the higher set 2 loss came from a fault in the input-side waveguides, so they are not the coupler's loss (values
    in component notes). Set 2 imbalances kept as plotted (judgment call, see below).
  - Set 3 at Wa 5: no symbol; p.9 says one set 3 coupler did not function.
  - Simulated maximum imbalance / excess-loss curves (sinusoidal-mode model Figs. 6-10, CAD tool Figs. 10-12,
    including the silica-on-silicon 108 x 7408 um design study): parametric sweeps versus normalized width, no single
    design point; the predicted curves drawn on Fig. 13 likewise.
  - Effective ridge index n_r = 3.286 (p.8; origin not stated, low value for the atlas).
  - Width tolerance better than +/-0.4 um (p.5; a process tolerance used as model input, no registry parameter).
- Judgment calls:
  - MMI width entered as the drawn width (Table I width minus 0.15 um, `derived`), since p.8 says the widths used were
    0.15 um smaller than Table I (Table I gives the effective design width); Table I value in notes.
  - One component per access width (sibling designs); the three sets are separate samples of the same design and are
    entered as separate metric rows (`statistic single`, set named in `condition`), not as a range.
  - Set 2 imbalance kept: the paper disqualifies only the set 2 loss level (input-side fault) and plots the set 2
    imbalance with the others; a reviewer may prefer to drop it.
  - `includes` names the access tapers and output bends (part of the measured coupler layout; the paper does not say
    they were subtracted).
- Fab / facility: fab empty. "The couplers were fabricated" (p.7) names no organization; all authors are at the COBRA
  Research Institute, Eindhoven University of Technology (p.1), but affiliation alone is not a fabrication statement.
  The acknowledgment thanks T. de Vries for processing advice (affiliation not printed; staff-style thanks, not entered)
  and JDS Uniphase, The Netherlands, for providing the antireflection coating (supplier, in notes). No facility.

## lit:sinobad2018 (Mid-infrared octave spanning supercontinuum generation to 8.5 um in SiGe waveguides, Optica, 7 p) - 6 components / 26 metrics

- Components (platform `other`, Si0.6Ge0.4 core on Si, air top cladding):
  - `waveguide_platform.straight` waveguide (1) 3.75 x 2.70 um (TE) and waveguide (2) 6.0 x 4.2 um (TM): cutback
    propagation loss (3 lengths, 2-7 cm; p.3 text, Fig. 2, Table 2), simulated gamma / effective area / core
    confinement (Table 1, finite-difference mode solver), geometry (unit rescales `derived`, length 7 cm); waveguide (1)
    also the measured -12.5 dB total chip transmission (`device_total`, 4 um inferred).
  - `fiber_chip_coupler.edge` facet rows for each waveguide (free-space chalcogenide-lens coupling): 4.9 dB per facet for
    waveguide (1) (`author_estimate`: total minus propagation, split equally by assumption) and about 5 dB for waveguide
    (2) (`author_estimate`, origin not stated).
  - `frequency_converter.other` supercontinuum rows for each waveguide (hickstein2017 / guo2018 pattern): on-chip SC power
    7.25 mW (Table 2, 2.35 kW peak / 16 mW coupled) and > 8 mW (32 mW coupled), 45 % conversion (16 mW coupled) for
    waveguide (1); 12.5 mW (25 mW coupled) and about 50 % for waveguide (2). All `author_estimate`: the coupled and
    on-chip powers rest on the assumed equal input / output coupling loss.
- Not entered:
  - Table 1 beta2 values (-5.1e-2 and 1.1e-1): the printed unit is "ps/m2", not a GVD unit; reading it as ps2/m would be
    a guess about a typo, so the values stay in notes only.
  - Zero-dispersion wavelengths (3.84 / 4.96 um; 4.5 / 7.7 um), mode cutoff wavelengths (6.0 / 9.3 um), Fig. 1 GVD in
    ps/nm/km (no registry parameter for ZDW / cutoff; D not converted).
  - Supercontinuum spans: 2.63-6.18 um (3.55 um at -30 dB) for waveguide (1); 3.0-8.3 um, -10 dB width 4.9 um, -30 dB
    width 5.3 um, edge 8.56 um at -35 dB for waveguide (2) (no supercontinuum-span parameter; `comb_span_nm` excludes
    supercontinua per the epping2015a precedent).
  - 3.85 mW measured on the detector for waveguide (2) (p.4): collection path not characterized; kept in notes.
  - Simulated 2 cm waveguide (14 mW at 30 mW, 67 % at 15 mW; p.5, Fig. 5): simulation of a hypothetical length only.
  - NLSE-fitted four-photon absorption coefficient 1.16e-6 cm5/GW3 and effective n2 2.5e-14 cm2/W (p.4): material
    values, no registry parameter (n2 already on the owner gap list).
  - Abstract "< 0.4 dB/cm" (summary of the entered cutback values); Table 2 rows of other platforms (cited works).
- Judgment calls:
  - One physical 7 cm waveguide per cross-section split into waveguide / facet / supercontinuum rows (one row per class
    with cross-notes in plain words, no component ids in notes).
  - Waveguide (1) 0.35-0.5 dB/cm range: lower wavelength 3.8 um from the text, upper end 4.9 um from the last Fig. 2
    data point (stated in notes).
  - "As low as 0.23 dB/cm around 4.75 um" entered `statistic best` at 4750 nm without qualifier on the value.
  - Supercontinuum rows carry `band mid_ir` without a single wavelength (broadband output; pump wavelength in
    `condition`).
- Fab / facility: fab empty. p.3 Sec. 2: "fabricated on a 200 mm CMOS pilot line, using regular processes" with no
  organization named (CEA-Leti authors on the paper; affiliation alone is not a fabrication statement; fabrication
  details are in Supplement 1, not in this copy). `process_name` empty ("200 mm CMOS pilot line" names no node or
  flow). No facility acknowledged (funding and an international associated laboratory only).

## Missing fab / facility orgs

None needed (all fab / facility fields empty by the statements above). For the org round only if a reviewer reads
fabrication differently: "COBRA Research Institute, Eindhoven University of Technology" (hill2003 p.1, affiliation);
"CEA-Leti, MINATEC Campus" (sinobad2018 p.1, affiliation).

## Registry gaps

- `supercontinuum_span_nm` (or a generic `spectral_span_nm` for frequency_converter / waveguide_platform with the level
  in condition): sinobad2018 2630-6180 nm at -30 dB (p.3, waveguide (1)); 3000-8300 nm, -10 dB 4.9 um, -30 dB 5.3 um
  (p.3-4, Fig. 6, waveguide (2)). Proposed definition: full spectral extent of a broadened continuum at the stated level
  below the peak, level and pump in condition.
- `zero_dispersion_wavelength_nm` (waveguide_platform / frequency_converter / resonator): sinobad2018 Table 1 (p.2)
  3840 / 4960 nm (waveguide (1), TE) and 4500 / 7700 nm (waveguide (2), TM), simulated.
- `cutoff_wavelength_nm` (waveguide_platform): sinobad2018 Table 1 (p.2) 6000 nm (TE fundamental, waveguide (1)) and
  9300 nm (TM fundamental, waveguide (2)), simulated.
- `four_photon_absorption_cm5_per_gw3` (material nonlinear loss; waveguide_platform): sinobad2018 1.16e-6 (p.4, NLSE fit).
