# eo_gf_24 batch report (2026-12-02)

Papers: bankwitz2026, deng2026, giambra2021, han2023, li2026, tran2026, wang2024b, wu2022, xu2022, zhu2022.
Patch: `patch.yaml` (9 component changes, 47 metric changes, 53 metrics added, 1 component deleted with its 3
geometry metrics). Check: `eo_gf_check.py ... --papers <10 ids>`: run 1 179 changes, run 2 0 changes, 0 errors for
these papers (the 2 errors the filter shows are `cmp_li2026a_mod_a/b`, paper li2026a of batch eo_gf_01, matched by
the `li2026` prefix). The coordinator correction on arithmetic (2026-12-02) was received before the patch was written:
no converted `derived` row was deleted for being arithmetic (li2026 564 Gb/s kept), and new arithmetic rows are
`derived` (or `author_estimate` when an input is a model or approximate value).

## Per paper

| paper | metrics added | metrics changed | components changed | deleted |
|---|---|---|---|---|
| bankwitz2026 | 0 | 1 | 0 | 0 |
| deng2026 | 2 | 6 | 0 | 0 |
| giambra2021 | 12 | 8 | 0 | 0 |
| han2023 | 27 | 5 | 3 | 0 |
| li2026 | 4 | 13 | 1 | 0 |
| tran2026 | 1 | 6 | 1 | 0 |
| wang2024b | 0 | 5 | 2 | 1 component (3 metrics) |
| wu2022 | 2 | 2 | 1 | 0 |
| xu2022 | 3 | 1 | 0 | 0 |
| zhu2022 | 2 | 0 | 1 | 0 |

- bankwitz2026: Vpi wavelength stated (1550 nm, p.18). Nothing else stated for the modulator: no length, bandwidth,
  IL. The 'about 60 dB potential' (p.8 Fig. 3 caption) is a fit projection, not entered. Fab empty: TFLN 'foundry'
  never named (p.4, p.18). g(2), RIN and SNSPD results are system results, not modulator metrics.
- deng2026: VpiL 0.7 V cm printed as the result -> measured; simulated 0.73 V cm added; film, gap and electrode
  thickness `measured` -> `design_target` (no measurement stated); 260 nm Si3N4 strip-load thickness added
  (`core_thickness_nm`, as for cai2025 / zhang2023). Fab empty: first-person 'we fabricated', authors split over
  Tsinghua and Zhejiang University. SECUF ('technically supported by', p.9) not entered: no fabrication link stated
  (support may be for the STEM / film work). S11 about -15 dB not entered (registry gap).
- giambra2021: lengths restored to `design_target` (printed in um); width condition corrected to strip core; core
  260 nm, BOX 15 um, top cladding about 40 nm added per row. Fig. 7(b) settles the 90 / 120 um bandwidth conflict
  (120 um = 4 GHz, 90 um = 7 GHz; p.11 text '7.4 GHz for 120 um' is the outlier): converted values kept. 10/15/20
  Gb/s eyes not entered (device length of the eyes not identified). Fab empty (no naming sentence; authors split CNIT /
  IIT / Cambridge; Si3N4 wafer foundry not named).
- han2023: fab CompoundTek + process (p.7). All 11 pending values resolved: 10 entered (Vpi 78 V and VpiL 0.96 V cm
  as `author_estimate`: sinusoidal fit extended far beyond the 0-5 V data; prop loss 298 dB/cm from the printed 29.8
  dB/mm; energy 232.5 fJ/bit and capacitance 18.6 fF as `author_estimate` (model junction capacitance); n_rf 2.1;
  lengths 124 / 249 um; Device B IL 10.5 dB; 4 V bandwidth > 110 GHz on mod_c). 18.6 fF is not printed (1.5 pF/cm x
  124 um, model input -> author_estimate). Added: phase-shifter IL 5.4 dB (author_estimate) and the supplement's
  3.7 dB (derived, cutback-type difference) as two per_component rows with the conflict in notes; alpha-VpiL 286.1;
  eye ER at 100 Gb/s per wavelength (5) and per temperature (3); 100 Gb/s OOK eye, 98 Gb/s below 7 % HD-FEC, 116 Gb/s
  PAM4 eye; period 300 nm; SEM width 444.8 nm. Bandwidth basis `derived` -> `measured` (fit inside the 0-110 GHz trace).
  112 GBd symbol rate is printed (p.6): `measured`, locator p.6. Not entered: the text claim 'below SD-FEC up to 112
  Gb/s (about 93 Gb/s net)': Fig. 4(I) and Table S2 show the best 112 Gb/s BER near 1.6e-2 (figure settles it,
  conflict in notes); OMA / SNR of Table S1 (link values after an EDFA); out-of-band rejection 55 dB and 8 nm passband
  (no parameter); simulated design values (0.013 pi/V, 140 GHz optical, 200 GHz electrical bandwidth).
- li2026: wavelengths stated (1550 nm) on Vpi, VpiL, bandwidth, ER, IMDD rows; VpiL and net rate -> measured; optical
  group index -> simulated; film / etch / slab / electrode / BOX -> design_target; symbol rates for PAM6 192, PAM8 188,
  PAM4 KP4 176 GBd and 1.5 um cladding added. Facility CMi + IPHYS ('supporting sample fabrication', p.6) as on the
  merged side row; fab empty (no naming sentence; authors split EPFL / KIT). Not entered: CPW S21 -4.3 dB at 120 GHz and
  S11 < -20 dB, T-segment dimensions (P 35, LS 20, WS 1.5, LT 33, WT 1.5 um; no parameter), AIR 485 Gb/s.
- tran2026: fab Fraunhofer HHI + 'HHI InP platform' (p.1 'fabricated on HHI's InP platform'). Basis conflict VpiL 0.62
  resolved to `author_estimate` (printed in the intro, no length or method). Vpi 3.1 V kept (text p.2 + conclusion p.3)
  against the single Fig. 1 label 3.4 V. DC ER condition no longer claims 15 dBm (that is the system test). System rows
  set to 1310 nm and 40 C; 360 Gb/s (printed in Tab. 1) -> measured; 1.45 pJ/bit -> author_estimate with what is
  counted; 150 GBd result added.
- wang2024b: fab EPFL + CMi + IPHYS, facility CMi + IPHYS on mod_a / mod_b (p.9: samples fabricated in CMi and the IPHYS
  cleanroom; C.W. and Z.L., EPFL, fabricated the devices). Vpi / VpiL / bandwidth wavelengths stated; VpiL -> measured.
  `cmp_wang2024b_mod_c` deleted: only 255 / 510 MHz/V tuning at an unstated wavelength (no parameter, no pm/V
  conversion possible). ER 15 dB (Methods p.8) still not entered: wavelength / device row not identified (two rows of
  one MZM at 1310 and 1550 nm). Electrode gap not entered: only the 2.5 um waveguide-sidewall-to-electrode spacing is
  printed (registry gap). Note: film 600 nm vs 220 nm etch + 400 nm slab (620 nm) is a source inconsistency, already
  in notes.
- wu2022: process PLACE (fab empty); VpiL -> measured; bandwidth wavelength stated (1550 nm set-up); simulated VpiL
  2.2 V cm and design optical loss < 0.1 dB/cm added. Basis conflict on the 0.6 dB on-chip loss resolved: kept
  `author_estimate` (2.6 dB minus 2 x an estimated 1.0 dB/facet). EE S21 roll-off 4.9 dB of the 7 mm line not entered
  (frequency not stated; S-parameter gap).
- xu2022: simulated VpiL 2.4 V cm; derived VpiL 2.35 V cm (1 V x 23.5 mm, arithmetic now allowed); population optical
  loss 6.5 +/- 0.5 dB over more than five modulators as range 6.0-7.0 dB, scope unspecified; energy 1.04 fJ/bit basis
  `author_estimate` (printed without formula or scope). Model-extrapolated bandwidth > 140 GHz kept out (model limit,
  notes only). Fab empty (authors split SYSU / Huawei / ZJU, passive fabrication sentence).
- zhu2022: fab HyperLight + Harvard CNS, facility CNS (p.6: three HyperLight authors fabricated the modulator; device
  fabrication performed at CNS). Vpi range 2.3-2.8 V at phase-matched 10-40 GHz at 1550 nm added; on-chip IL about 2 dB
  (11 dB minus 2 x about 4.5 dB, author_estimate). Not entered: 2 cm active area (per pass or total not stated), drive
  levels in multiples of Vpi.

## Pending values

han2023: 11 of 11 resolved (all entered; capacitance as author_estimate). No pending rows for the other papers.

## Basis conflicts (basis_conflicts.csv)

- tran2026 m2 VpiL 0.62 V cm: evidence derived vs row author_estimate -> `author_estimate` (printed, no origin).
- wu2022 m4 on-chip IL 0.6 dB: evidence author_estimate vs row measured -> kept `author_estimate` (estimated facet loss).

## Coordinator questions

1. wang2024b and zhu2022: the modulator rows now carry the shared facility as fab next to the authors' org (stated
   place of fabrication, both fab and facility). The merged side rows (`cmp_wang2024b_*`: fab org_epfl; 
   `cmp_zhu2022_lensed_fiber_facet`: fab org_hyperlight) lack the facility as fab. Recommendation: post-merge fix adds
   org_center_of_micronanotechnology;org_epfl_institute_of_physics_cleanroom to the wang2024b side-row fab and
   org_center_for_nanoscale_systems to the zhu2022 side-row fab (or, if the coordinator prefers the side-row form, drop
   the facilities from the two modulator fabs).
2. han2023 phase-shifter loss: main text 5.4 dB (p.5) vs supplement 3.7 dB from the A / B difference (p.7 Supp.).
   Entered both as per_component rows with different `includes` text (they may count different parts: the 5.4 dB may
   include the unoptimized transitions). Recommendation: keep both; auditor checks the wording.
3. han2023 capacitance 18.6 fF: not printed; 1.5 pF/cm (model) x 124 um, entered `author_estimate` under the
   arithmetic correction. Recommendation: keep (model input stated in condition).
4. wang2024b mod_c deleted for lack of a frequency-tuning parameter (255 / 510 MHz/V). Recommendation: restore when a
   GHz/V (or MHz/V) tuning parameter is added, as for guo2026 / kari2025.
5. han2023 bias sign: reverse biases (3.5 V, 4 V) are kept in condition text, `bias_v` left empty (source prints
   positive reverse-bias magnitudes). Recommendation: accept, or set bias_v to -3.5 / -4 in a sweep if the atlas
   convention is signed junction voltage.

## Registry gaps (value, locator, proposed parameter)

- EAM modulation efficiency in dB/V: giambra2021 0.25 / 0.45 / 0.75 / 1.0 dB/V for 30 / 60 / 90 / 120 um (p.1 abstract,
  p.11, Fig. 7(a)); `modulation_efficiency_db_per_v` (static transmission change per volt of an EAM).
- Frequency tuning per volt: wang2024b 255 MHz/V single pair, 510 MHz/V both sections (p.5, Fig. 3(c)); already listed
  (GHz/V tuning).
- S11 / S21 of the electrode: deng2026 S11 about -15 dB (p.8); li2026 S21 -4.3 dB at 120 GHz, S11 < -20 dB (p.3);
  wu2022 EE S21 roll-off 4.9 dB (p.5); already listed (S11).
- Waveguide-to-electrode spacing: wang2024b 2.5 um (p.5); giambra2021 700 nm metal-to-core edge (p.10 Fig. 6(a));
  already listed.
- Gate dielectric thickness of a 2D-material capacitor: giambra2021 17 nm PECVD Si3N4 (p.13 Methods);
  `gate_dielectric_thickness_nm`.
- Optical passband width of a slow-light modulator: han2023 8 nm passband, 55 dB out-of-band rejection (p.5, Fig. 4(C));
  `passband_width_nm`.
- Grating corrugation depth: han2023 190 nm sidewall corrugation (p.5); `corrugation_depth_nm`.
- RF loss per sqrt(GHz): xu2022 simulated 0.21 dB/cm/GHz^0.5 (p.1); already listed.

## Missing orgs

None needed: all fab / facility orgs used are in the registry. Named but not entered (no fabrication role stated):
Synergetic Extreme Condition User Facility (SECUF), deng2026 p.9 acknowledgements ('technically supported'), not in
the registry; Shanghai Novel Si Integration Technology (NSIT) and SIMIT-CAS, wang2024b p.9 (LTOI wafer supply, note).
