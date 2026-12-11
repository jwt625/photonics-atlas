# lit_545 batch report

Distilled 2026-12-10. Papers: wu2025c, ishida2017, umeki2016, kato2019. Page-1 titles match the source rows (wu2025c
is the arXiv v2 preprint 2308.08937 of the listed Nature Photonics 2025 paper, same title and authors); none is a
correction or erratum; no `garbled_text_layer` flag. The ishida2017 text layer garbles the equations only; values
were taken from clean prose and checked against the Fig. 7 images (img_p09_1/2, no page renders in the folder).
kato2019 (ECOC 2019, IET proceedings, Xplore copy) has interleaved two-column text; read from the page renders.

Validation: `merge_component_staging.py data/_staging/components/lit_545 --dry-run` -> +4 components, +15 metrics,
+0 attributes, 0 errors (the 5 WARN lines belong to other, already merged batches).

| paper | components | metrics |
|---|---|---|
| wu2025c | 2 | 6 |
| ishida2017 | 1 | 8 |
| umeki2016 | 1 | 1 |
| kato2019 | 0 | 0 |
| total | 4 | 15 |

No modulator rows, so no `component_attributes.csv`.

## wu2025c (Vernier dual-microcomb optical frequency division, arXiv preprint of Nature Photonics 2025)

- Rows: two `laser.comb` rows, main comb (~896 GHz) and Vernier comb (~876 GHz), platform `sin`. Per row:
  `repetition_rate_ghz` approx `measured` (p.3, the paper says repetition rate, so not channel spacing);
  `comb_span_nm` 1000 approx `derived` from the printed "~1 um to ~2 um" window (Fig. 1 caption p.2, "octave-spanning
  ... in each" p.3), level not stated; `radius_um` ~25 `design_target` (one value printed for both rings).
- Fab / facility: `org_chalmers_university_of_technology` (author contributions: M.G. and Z.Y., both Chalmers,
  fabricated the microrings, p.12) and facility `org_myfab_chalmers` ("Si3N4 fabrication was done at Myfab
  Chalmers", p.12); same pairing as merged girardi2025 / helgason2023 rows. Process: ref. 22 cited (subtractive
  Si3N4), no process name printed, so `process_name` empty.
- Not entered: f_clock about 19.7 GHz, Vernier beat about -8 GHz near 1956 nm, f-2f and comb-LO beats (system
  beats, no parameter); ~235 MHz RF clock, Allan deviations, 30-40x noise suppression (system results); SFG power
  ~-36 dBm at 871 nm (measured at the photodetector after couplers, not at a component output); pump power, Q, ring
  cross-section (not stated); dispersive waves near 1 um / 2 um (design intent; line near 978.7 nm in Fig. 2(c), no
  parameter).
- Purchased fiber-pigtailed PPLN waveguide (HC Photonics, p.9) used for the SFG steps: setup part with no reported
  performance, no row (vendor usage is for the supply scan).
- No missing orgs.

## ishida2017 (a-Si:H on Ce:YIG TE-mode MZI isolator, Optics Express 2017)

- Row: `nonreciprocal.isolator`, platform `other` (a-Si:H on Ce:YIG / SGGG; du2018 GeSbSe-on-Ce:YIG precedent).
  Metrics: isolation 17.9 dB `best` at 1561.7 nm TE (p.8, Fig. 7; abstract prints 1561 nm); fiber-to-fiber
  maximum transmittance 40 dB (printed -40 dB; band C inferred from the 1530-1570 nm Fig. 7 axis, no wavelength
  printed with the value); about 10 dB isolator excess loss `de_embedded`, `reference_structure`, `derived`
  (-40 dB minus the ~-30 dB adjacent straight waveguide, shoji2008 precedent); NPS length 720 um, core widths 300 nm
  (NPS) and 450 nm (elsewhere), a-Si:H 240 nm, SiO2 overclad 2 um, all `design_target`.
- Not entered: designed FSR 15 nm / measured 9.1 nm (no FSR parameter for nonreciprocal); measured nonreciprocal
  phase about 0.35 pi (70 % of design) and simulated 0.37 pi (no NRPS parameter; zhang2019c precedent); the 1.6 nm
  spectral shift (field-on vs field-off for one direction; `nonreciprocal_shift_nm` is defined as the difference
  between the two directions or polarities, and the paper does not print that difference); RPS path difference
  36.2 um, calculated n_eq 2.58, 50 um tapers (no isolator parameter; in notes); 10 nm SiO2 interlayer and 250 nm
  Ce:YIG (in core_material; no parameter); Ce:YIG Faraday rotation -4500 deg/cm (cited, ref. 2); the ~-30 dB
  straight-waveguide transmittance kept only as the excludes of the excess-loss row (no separate coupler row,
  shoji2008 precedent); Sec. 4 polarization-independent design (536 um NPS length for a 240 x 260 nm core; geometry
  only, Fig. 10 curves without printed values).
- Fab empty: "We fabricated" (p.1) but authors at Tokyo Institute of Technology (two units) and Shibaura Institute
  of Technology, so not one org. No facility (funding only). No missing orgs.
- The 3-dB directional couplers have no own metric (no row).

## umeki2016 (PPLN guard-band-less CSI-OPC in 92 x 180 Gbit/s transmission, Optics Express 2016)

- Row: `frequency_converter.sfg_dfg` for the whole CSI-OPC subsystem (six PPLN ridge-waveguide modules, SH pumping +
  DFG in a polarization-diversity loop), platform `other` (ZnO:PPLN core with LiTaO3 cladding stated; merged
  umeki2010 / kazama2021 precedent), fab empty (passive "fabricated", no org; all authors NTT is not enough).
  One metric: `center_wavelength_nm` 1536.6 nm, the quasi-phase-matching fundamental wavelength (p.4, p.5).
- Not entered: 2000 %/W conversion efficiency (sentence cites ref. 15) and typical > 6 THz conversion bandwidth
  (cites ref. 18); 2.325 THz (93 x 25 GHz) spectral-inversion band (limited by the WSS operating bandwidth; no
  frequency-converter bandwidth parameter); SH pump "several hundred mW" (no number); 5 kHz ECL fundamental source,
  EDFAs, WSSs, BPFs (setup); PDL "minimized" (no number); all transmission results (Q2 gain > 0.4 dB, 5120 / 3840 km,
  13.6 Tbit/s, 5.84 bit/s/Hz); PSCF span parameters (transmission fiber).
- No facility; no missing orgs.

## kato2019 (S+C+L triple-band real-time transmission with wavelength converters, ECOC 2019)

- 0 rows. The C-to-L and C-to-S wavelength converters are four-wave-mixing polarization-diversity loops in highly
  nonlinear fibre (HNLF-1/2: 300 m, 20 /W/km, zero-dispersion 1577 / 1557 nm; HNLF-3: 100 m) with fibre PBSs, WDM
  couplers and polarization controllers (p.2, Figs. 2(a), 3(a)): fibre nonlinear subsystems, treated like the HNLF
  fibre OPAs already ruled out of scope (not integrated / chip-scale, not a passive fibre part). Their conversion
  efficiency is only plotted (Figs. 2(b)-(c), 3(b)-(c)), no printed value.
- Also not entered: pump frequencies and powers (+23.0 / +27.5 dBm), WSS / EDFA / TDFA / ITLA (setup); 40 km SSMF
  loss per channel (Fig. 4(d), transmission fibre); system results (240 x 200 Gb/s, 101.84 nm, ~2 dB OSNR penalty
  in the S band).

## Judgment calls

(a) kato2019 0 rows: HNLF FWM wavelength converters put out of scope by analogy with the HNLF fibre-OPA rulings
    (lit_373, torounidis2006). If the coordinator wants fibre nonlinear converters in, there is still no printed
    performance value (efficiencies only in plots), so at most figure readings would be added.
(b) umeki2016 1536.6 nm entered as `measured` (operating QPM wavelength of the experiment); the determination method
    is not described, `author_estimate` would be the stricter reading. One subsystem row (abe2025 precedent) because
    the split of the six PPLN waveguides between SHG and DFG roles is not stated.
(c) ishida2017 field-on / field-off shift 1.6 nm and the 0.35 pi nonreciprocal phase not entered (definition
    mismatch / no parameter); no separate `phase_shifter` row was made for the magneto-optic NPS section.
(d) wu2025c comb span entered on both comb rows from one printed window stated for both combs (merged R1 / R2
    soliton-comb precedent); spans not re-read from Fig. 2.
(e) wu2025c is the preprint of the listed journal work and no journal-version rows exist in the atlas, so all values
    are kept (said so in the component notes).

## Registry gaps (reported, not proposed for addition without more rows)

- `fsr_nm` for `nonreciprocal` (ishida2017 MZI FSR 15 nm design / 9.1 nm measured, p.5 / p.9).
- A nonreciprocal phase-shift parameter (rad/cm or pi) for `nonreciprocal` (ishida2017 0.35 pi measured, 0.37 pi
  simulated, p.9; zhang2019c had the same gap).
- A conversion-bandwidth parameter for `frequency_converter` (umeki2016 2.325 THz inverted band, p.4, system-limited).
