# lit_375 batch report

Distilled 2026-12-02. Papers: lit:liang2021a, lit:morton2018, lit:isaac2019, lit:yariv2007. Totals: 10 components, 42
metric rows. `merge_component_staging.py data/_staging/components/lit_375 --dry-run`: 0 errors (the two warnings it prints
are on merged rows of other papers). Page-1 titles match the source rows for all four papers; none is a correction or
another paper.

## lit:liang2021a (Light: Advanced Manufacturing review, 25 pages) - 0 components / 0 metrics

Review of heterogeneous III-V-on-Si integration (authors at Hewlett Packard Enterprise / UCSB). Every device value is
credited to a cited work, including the authors' own (Intel CWDM4 ref. [55]; 855 nm VCSEL refs. [72]-[75]; 900 nm
GaAs-on-SiNx laser refs. [76], [77]; 4.8 um QCL refs. [78], [82]; narrow-linewidth lasers refs. [96], [100], [102], [105],
[111]; QD comb / FP lasers refs. [130], [131]; QD APD refs. [140]-[142]; AlGaAs resonators refs. [25], [150]; MOS
devices refs. [156]-[165]; NTT membrane lasers refs. [185]-[193]; bonded-template epitaxy refs. [202], [203]). Rule 3 /
D259 / D408, as for the other reviews (D587 errandoherranz2019, D688 fontaine2022, D829, D855).

Values not entered (uncited sentences, for the auditor):
- "A minimal threshold current of 165 A/cm2 was recently measured" (p.11, QD-on-Si FP laser paragraph): no reference,
  no device identity (length, temperature, CW / pulsed); D159.
- QD APD dark current 1e-6 A/cm2 at -1 V, 0.1 A/W at -1 V (90 um device), avalanche gain up to 350 (TM) / 150 (TE) near
  -18 V, GBP 300, 20 Gb/s error-free (p.12): the paragraph opens with refs. [140], [141] and the GBP sentence carries
  ref. [142]; read as cited.
- alpha_H "> 3 in most of our devices" (p.9) and "approximately 1" for QD-on-Si (refs. [109], [110]): no parameter, and
  generic.

Missing orgs: none (no fab statements; review).

## lit:morton2018 (JLT 2018, invited) - 6 components / 20 metrics

Hybrid ultra-low-noise (ULN-HL) lasers: semiconductor gain chip lens-coupled to a fiber external cavity with a custom
FBG, hermetic butterfly package (Morton Photonics).

| component | class | metrics |
|---|---|---|
| uln_hl_1550_standard | laser.ecl | 101 mW at 490 mA (PM fiber, after isolator), SMSR > 70 dB, threshold ~45 mA (Fig. 3(a)), Lorentzian 64 Hz at 520 mA (derived 4.5^2 x pi), FN floor 20.25 Hz2/Hz (derived), RIN <= -165 dBc/Hz 1-20 GHz |
| uln_hl_1550_extended | laser.ecl | Lorentzian 15 Hz (measured), FN floor 4.84 Hz2/Hz (derived from the Fig. 16 label 2.2 Hz/rt(Hz)), > 100 mW and RIN <= -165 dBc/Hz (author_estimate, p.2 comparison only) |
| uln_hl_1550_fbg_tuned | laser.ecl | 12 pm/K, 0.71 nm over FBG 10-70 C, >= 100 mW SM throughout |
| uln_hl_1319_standard | laser.ecl | 184 mW at 590 mA (after spliced dual isolator), threshold ~40 mA (Fig. 18), Lorentzian 95 Hz, RIN <= -165 dBc/Hz 1-20 GHz |
| uln_hl_1319_extended | laser.ecl | Lorentzian 28 Hz |
| uln_hl_2um_bench | laser.ecl | population row (4 FBGs, 1940-2000 nm): up to ~10 mW (best), SMSR ~50 dB (typical) |

Fab `org_morton_photonics` on all six rows: "ULN-HL devices to date have been fabricated by MP in the C-Band, O-Band, and
at 2 microns" (p.2 Sec. I). Facility: none. Platform `other` (gain chip + fiber cavity; gain-chip material not stated).

Values not entered:
- Analog-link SFDR (114.6 dB.Hz2/3 at 1 GHz, 112.3 dB.Hz2/3 at 10 GHz, vs attenuation; p.5-6 Fig. 10-12): link with a
  LiNbO3 MZM, not a laser parameter. Fig. 13 RIN / noise calculations: system model.
- Low-frequency RIN (Fig. 14): equals the instrument floor (upper limit only). Mode-interaction RIN peaks "in most
  cases" below -155 dBc/Hz (Fig. 8(a)): not a bound, in notes.
- Linewidth ~3x higher at lower bias in the SM range (p.7): no values.
- Oscillator Q 13 x 10^12 (p.7): no laser Q parameter.
- Packages 65 / 125 mm long: package, not component geometry (notes).
- Product comparison values of RIO Planex, Pure Photonics, NeoPhotonics, Teraxion, DFB lasers (p.2) and the JDSU DFB
  RIN of Fig. 7 (a reference DFB measured by the authors, used only for comparison, setup-type part): not entered
  (other products; Fig. 7 laser is a purchased comparison device with no fab claim - see judgment call 5).
- '>= 250 mW' O-band and '2040 nm and beyond' (p.8): projections.
- No gain-chip or FBG row: no part-level value is given (reflectivity, bandwidth, gain chip length are not stated).

Judgment calls:
1. Scope (main one): the ULN-HL is a semiconductor gain chip + fiber Bragg grating external cavity, not a fiber laser
   (gain in the chip), packaged in a hermetic butterfly; kept as `laser.ecl` (both constituents are in scope under
   D411: chip-scale gain chip, fiber-coupled passive FBG). Contract v4 (fiber lasers out), D706 (bench-top free-space
   lasers with bulk gratings out) and D830 (fiber ring laser out) are the nearest exclusions; if the coordinator rules
   fiber-cavity ECLs out, all six rows go.
2. The 2 um row is an optical-bench alignment of chip and lensed fiber (no bulk optics); kept as a D165 population row
   with n_samples 4 and the 1940-2000 nm span; could be dropped under D706 if bench assemblies are out regardless of
   optics.
3. Extended 1550 power / RIN: only in the p.2 comparison sentence, no data shown -> `author_estimate`; alternative is
   to drop them.
4. Thresholds are figure readings (not stated in the text), `extracted_from_figure`, +/- 5 mA.
5. JDSU CQF935/5619H DFB (Fig. 7, RIN vs bias, about -155 dBc/Hz typical, -160 selected) is a purchased reference laser
   the authors measured for comparison; not entered (comparison device, values stated as typical for DFBs). Vendor
   would be JDSU if the auditor wants it as a rule-12 device under test.
6. Gain chip: "custom version of the SAF 1550 nm gain chip sold by Thorlabs" (p.3); maker of the custom chip not
   stated, so Thorlabs is in notes only, not fab.

Missing orgs: none (org_morton_photonics, org_thorlabs exist).

## lit:isaac2019 (JSTQE 2019) - 2 components / 7 metrics

InP monolithic FMCW LiDAR transceiver PIC (UCSB).

| component | class | metrics |
|---|---|---|
| sgdbr_laser | laser.tunable | threshold ~45 mA, 15 mW at 100 mA (on-chip, via reverse-biased SOA), SMSR > 37 dB over 1530-1570 nm, tuning range 40 nm (derived), FM efficiency 3 GHz/mA (locked loop, a-MZI chirp current) |
| amzi_discriminator | wdm.cascaded_mzi | FSR 60 GHz design (author_estimate), FSR 60 GHz from the half cycle in 30 GHz (derived) |

Fab empty on both (passive-voice fabrication section, no org named; all authors UCSB, D80b). Facility: none.

Values not entered:
- Free-running linewidth 6 MHz of identical SGDBRs (ref. [22]) and 570 kHz locked linewidth / 160 m range (ref. [24]):
  cited (rule 3).
- 4 cm-1 deep-ridge loss (refs. [23], [24], [26]): cited.
- 7:1 front-to-back split: design ratio, no parameter; the lower measured back power has no value.
- 30 GHz continuous FM excursion: no GHz tuning-range parameter (in the condition of the FM row).
- > 1 mW reference power into the receiver, ~1 nW minimum detectable echo (p.6, latter computed with ref. [33]): link /
  power levels, not component metrics. Receiver PDs, 2x2 MMIs, SOAs: no component values.
- PIC 8 mm x 2 mm: chip size.

Judgment calls:
1. The 3 GHz/mA FM efficiency is a locked-loop value whose actuator is the a-MZI chirp phase shifter, placed on the
   laser row (fm_efficiency is laser-only) with the actuator in the condition.
2. Single-stage asymmetric MZI used as a frequency discriminator classed `wdm.cascaded_mzi` (akiyama2022, bogaerts2010
   precedent); `wdm.other` is the alternative.
3. Band `c_band` with `wavelength_inferred` on rows without a printed wavelength (designed 1530-1570 nm).

Missing orgs: none needed (fab empty).

## lit:yariv2007 (Optics Express 2007, proposal and analysis) - 2 components / 15 metrics

Design-only supermode Si/III-V hybrid laser (Caltech), 2-D mode-solver results.

| component | class | metrics |
|---|---|---|
| supermode_laser (design) | laser.heterogeneous | Gamma_QW 26.8 % (W 0.75 um), Gamma_Si 89.2 % (W 1.35 um), Fig. 3 even-mode energy fractions III-V / Si at W 0.84 / 0.99 / 1.20 um (6 rows); mesa 3.34 um, Si H 800 nm, Si W 750 / 1350 nm |
| evanescent_reference (design) | laser.heterogeneous | Gamma_QW 6.7 %, Gamma_Si 75.7 % at fixed W 1.10 um; W 1100 nm |

All confinement and um -> nm values `derived` (fraction x100, unit rescale; D157 / D256, belt2017 precedent); mesa width
`design_target`. Band `unspecified`: the paper prints no wavelength (layer structure from ref. [2], not used to infer).
Fab empty (design only).

Values not entered:
- delta (-42.1 / -0.0544 / +41.4 mm-1) and kappa (32.0 / 33.0 / 34.7 mm-1): no parameter for a waveguide-waveguide
  coupling coefficient (`kappa_per_cm` is defined as the grating coupling coefficient).
- SiO2 gap 0.05 um: `gap_nm` is not allowed for class laser.
- Odd-supermode fractions (non-lasing mode); "18 %" higher output coupling; amplifier / modulator variants (no values).

Judgment calls:
1. Printed conflict kept in notes: Fig. 3 caption gives delta > 0 for W 0.84 um, the panel label prints delta = -42.1
   mm-1 (and the reverse at W 1.20 um). Values are entered by W, which both agree on.
2. The evanescent comparison is the authors' own calculation on the same stack, entered as a sibling design row.
3. Platform `other` (bonded-type III-V over Si; the paper does not say bonded or grown).

## Registry gaps

- Waveguide-to-waveguide coupling coefficient for supermode / evanescent couplers on laser (yariv2007 kappa 32.0-34.7
  mm-1, p.4 Fig. 3 labels): proposed `coupling_coefficient_per_mm` (or widen `kappa_per_cm` definition), classes laser,
  waveguide_platform, splitter.
- `gap_nm` on laser (yariv2007 SiO2 gap 50 nm between III-V and Si guides, p.5 Sec. 4).
- Laser oscillator Q (morton2018 13 x 10^12, p.7): low priority, derivable from linewidth.
- Locked-loop frequency excursion in GHz for lasers (isaac2019 30 GHz, p.6): proposed `tuning_range_ghz` on laser.

## Missing fab / facility orgs

None.
