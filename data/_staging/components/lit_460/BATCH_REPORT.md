# lit_460 batch report (2026-12-05)

Papers: ashtiani2022, yerolatsitis2014, bellegarde2018, grillot2004, jiang2010. Page-1 titles match the source rows
(ashtiani2022 is the arXiv v1 text of the Nature paper, title "Single-chip photonic deep neural network for
instantaneous image classification"; same work, no stop). No modulator rows, so no `component_attributes.csv`.
Validation: `merge_component_staging.py data/_staging/components/lit_460 --dry-run` -> +22 components, +128 metrics,
0 errors (the three duplicate warnings belong to other, already merged batches).

| paper | components | metric rows |
|---|---|---|
| ashtiani2022 | 8 | 19 |
| yerolatsitis2014 | 3 | 21 |
| bellegarde2018 | 3 | 32 |
| grillot2004 | 5 (design) | 23 |
| jiang2010 | 3 | 33 |
| total | 22 | 128 |

## ashtiani2022 (photonic deep neural network chip, AMF 180 nm SOI)

Rows: pixel-array grating coupler (CE about 30 %, GC loss about 5 dB, pitch 30 / 35 um Fig. 3(d) labels, 30 pixels),
supply-light GC (CE about 40 %), Y-junction (excess about 0.5 dB), crossing (< 0.1 dB), routing waveguide (< 2 dB/cm
author_estimate, 500 x 220 nm, 2 um BOX), SiGe PD (about 0.8 A/W), PIN attenuator (about 20 dB at 80 mA read off
Fig. 2(c); 500 um; rib 500 / 220 / 90 nm Fig. 2(b) labels), ring tuning heater (about 1.9 kOhm -> 1900 ohm derived).
Fab `org_amf`, `process_name` "AMF 180 nm SOI process" on all rows (p.14 "fabricated in the AMF 180 nm SOI process").

Not entered:
- PD and ring-modulator 3-dB bandwidth > 30 GHz: p.10 attributes both to ref. 18 (the authors' earlier Optica 2019
  paper); p.14 restates it without the citation. Treated as a restated earlier-work value. With it out, the micro-ring
  ReLU modulator has no own-result value (Fig. 2(h) is a normalized ReLU transfer, not an extinction ratio), so no
  modulator row.
- Classification accuracies 93.7 % / 90.3 %, chip footprint 9.3 mm2, pixel non-uniformity < 5 %, 42 dB path loss and
  its aperture / fill-factor terms (14.5 dB, 23 dB): system-level or calculated, not component metrics.
- Ring dimension "16 um" in Fig. 2(a): radius or diameter not identifiable from the drawing (not entered).
Judgment calls: wavelengths inferred from the laser feeding each part (1532 nm image light for pixel GC, Y-junction,
crossing, attenuator; 1559.93 nm for the supply GC; `c_band` for PD and routing waveguide). Pixel GC kept as
`fiber_chip_coupler.grating` although it receives a collimated free-space beam, not a fiber. PD subtype
`ge_waveguide` (fed by the attenuator output waveguides, Fig. 2(a)); `other` is the fallback if the auditor reads the
coupling as not stated. Waveguide loss `author_estimate` (no measurement described; GC / Y / crossing / PD values
are explicitly "measured").

## yerolatsitis2014 (adiabatic fiber three-mode multiplexers)

Rows (`mode_converter.mdm_mux`, platform `other`, fab `org_university_of_bath`: "We made ...", own tapering rig, all
three authors at Bath): fiber-B three-core PCF device (cut-back losses 0.05 / 0.16 / 0.27 dB per input core at
1550 nm; LP11 mode purities near field 12.7 / 14.6 dB and far field 18.0 / 15.7 dB; BPM < 0.15 dB simulated; 4 cm
transition; < 20 um input spacing), fiber-A device (< 0.1 dB core 1, cut-back), SMF-28 capillary device (0.6-0.7 dB at
1310 nm, purities 8.2 / 11.1 NF and 17.3 / 19.1 dB FF).

Judgment calls: mode purity entered as `extinction_db` (precedent: leonsaval2014, eznaveh2018 mode selectivity) and
`author_estimate` (min/peak intensity ratio with stated assumptions, as leonsaval2014 image-valley selectivity); centre
/ right profiles mapped to cores / fibers 2 and 3 from the figure column order. Cut-back device losses scope
`per_component` (launch excluded by cut-back); SMF device 0.6-0.7 dB scope `unspecified` (referencing not stated).
The paper states its results were first reported at ECOC 2013 (refs. 6, 7, same authors): journal extension, values
kept. "The device made from fiber A behaved very similarly ... [6]" is not entered beyond its own < 0.1 dB statement.
Not entered: > 100 nm operating bandwidth (no level), 1650 nm "much the same", simulated mode effective indices
1.4386 / 1.4369 / 1.4361 (`effective_index` not allowed for mode_converter), Sec. 5 scaling theory (L = 1.56 mm ideal
taper for a generic fiber; not a device), fiber-A hexagonal-core variant (images only).
Suppliers in notes: Corning SMF-28; F-doped glass from Leibniz-Institut fur Astrophysik Potsdam; fiber A provided by
a colleague.

## bellegarde2018 (H2 plasma + H2 anneal smoothing of SOI strip waveguides)

Rows: one `waveguide_platform.straight` row per process (baseline, H2 plasma, H2 plasma + H2 anneal), each a width
series (mask CD 200-800 nm), platform `soi_strip`. Loss rows: printed figure labels (Fig. 2(a) 1310 nm, Fig. 3 1550 nm)
as `measured`, mean of 3 dies, with the CD read off the axis in the condition; text ranges / bounds (1-2 dB/cm BP above
500 nm; 0.8-1.2 dB/cm for 300-400 nm; < 1 dB/cm above 390 nm at 1310 and 1550 nm; < 0.5 dB/cm above 500 nm at 1310 nm).
LER 4.3 / 2.35 / 0.75 nm (3 sigma) -> `sidewall_roughness_rms_nm` 1.43 / 0.78 / 0.25 derived, correlation lengths
27 / 67 / 250 nm in condition. Stack geometry (310 nm Si, 0.8 um BOX derived from 800 nm, 1.1 um cladding, 30 um bends)
on all three rows; SEM labels 436 nm / 317 nm on the annealed row (`measured`).

Judgment calls for the auditor:
1. Fab `org_cea_leti` (borderline): first-person "We report the successful fabrication", all authors list a CEA-Leti
   affiliation (three jointly with LTM / CNRS / UGA); no site sentence. Empty is the conservative alternative.
2. RENATECH (`org_renatech`) appears only in the funding sentence ("supported ... by the French RENATECH network"):
   not entered as a facility.
3. One row per process holding a width series (sibling widths not split into 21 rows; range statements span widths).
4. Fig. 3 caption says 1310 nm = full lines, the legend says 1550 nm = lines; Fig. 2(a) data and the p.3 text
   (BP higher at 1310 nm at small CD, reversed after anneal) settle lines = 1550 nm. Noted on the rows.
5. Off-scale labels 20.2 (BP) and 14.5 dB/cm (H2 plasma) at 1310 nm entered with "smallest CD, not readable" in
   condition.
6. SEM-labelled width / height entered `measured` (merged precedents split between measured and
   extracted_from_figure for SEM labels).
Not entered: 40-50 % and 71 % relative reductions, 30 nm width loss (notes), Payne-Lacey model curves of Fig. 4
(model of the measured roughness, no printed values), substrate-leakage values cited from ref. 17 (grillot2004).

## grillot2004 (numerical roughness-loss study)

Five `row_kind: design` rows (500, 320, 260, 200, 150 nm square SOI strips; platform `soi_strip`, stated: silicon core
in silica), TM, 1550 nm, all `simulated`, assumed roughness (sigma, Lc) in condition: 500 nm 1.58 / 39.55 dB/cm,
neff 2.90; 260 nm 5.68 / > 140 dB/cm; 320 nm about 65; 200 nm about 30 (sigma 7), 0.1 and 30 (Lc 20, sigma 0.5 / 10),
< 5 (sigma 2, Lc 0-100); 150 nm <= 0.5 (sigma 2), about 18 (sigma 10, read off Fig. 1(a)), neff 1.44. Width and
height design_target. No fab (nothing fabricated); Alcatel-Opto+ is a funder.
Not entered: effective index 1.70 for 260 nm (sentence cites ref. 8), mode diameters 4 um / 0.4 um (no on-chip
mode-diameter parameter; 0.4 um cites ref. 8).

## jiang2010 (slab-modulated sidewall Bragg gratings)

Rows: `reflector.bragg` devices A and B (platform `soi_rib`), shared ridge waveguide row. Per device: measured
first-zero bandwidth 0.64 / 1.4 nm and CMT 0.75 / 1.49 nm as `stopband_width_nm` (level = first zeros of the central
lobe, the paper's definition, in condition); calculated kappa 1.74 / 3.15 per mm -> 17.4 / 31.5 per cm (simulated);
dip depths read off Fig. 6 (about 10 / 32 dB) and Fig. 4 (about 23.5 / 47.5 dB, simulated); measured dip centres
(about 1534.65 / 1549.75 nm); geometry (period 280 / 285 nm, L 2000 um, D 100 nm as grating_width 0.1 um derived,
W 1000 nm, 220 / 150 nm, 70 nm ridge, 2 um BOX). Waveguide loss about 2.5 dB/cm `author_estimate` (origin not
stated). Fab `org_imec` ("patterned ... on an SOI platform at the Interuniversity Microelectronics Center (IMEC)");
no `process_name` (only "193-nm deep-ultraviolet lithography" printed).
Not entered: grating-induced loss about 3 dB (stated once for "the grating", device not identified; in notes);
side-lobe levels -5 / -20 dB (generic uniform / apodized simulations); Fig. 2 / Fig. 3 design sweeps.
Judgment call: `stopband_width_nm` for a first-null width versus `bw_*` (no 3-dB level stated).

## Missing fab / facility orgs

None: University of Bath, AMF, imec, CEA-Leti are in the registry.

## Registry gaps

- Correlation length of sidewall roughness (bellegarde2018 27 / 67 / 250 nm, p.2 Fig. 1(c); grillot2004 inputs):
  proposed `roughness_correlation_length_nm` (nm, geometry; waveguide_platform, resonator, splitter; "correlation
  length Lc of the sidewall roughness, extraction method in condition"). Entered in condition for now.
- Ridge-to-grating offset of a slab-modulated / offset sidewall grating (jiang2010 d = 200 / 140 nm, p.2 Sec. III):
  proposed `grating_offset_nm` (nm, geometry; reflector, wdm; "lateral distance from the waveguide edge to the
  grating region"). In component notes.
- Simulated mode effective index on mode_converter (yerolatsitis2014 1.4386 / 1.4369 / 1.4361, p.7 Fig. 7): allow
  `effective_index` on mode_converter.
- Doping-to-rib spacing of carrier-injection devices (ashtiani2022 550 nm, p.4 Fig. 2(b)): proposed
  `doping_offset_nm` (phase_shifter, modulator). In notes.
