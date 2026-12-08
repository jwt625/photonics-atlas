# lit_498 batch report

Papers: lit:he2018b, lit:geis2009, lit:sun2009a, lit:srinivasan2020a. verified_on 2026-12-07. Totals: 14 components,
136 metric rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_498 --dry-run`: 0 errors
(3 duplicate warnings belong to merged rows of other papers).

Page-1 titles match the source rows for all four (he2018b arXiv 1812.09610v1 "A self-starting bi-chromatic LiNbO3
soliton microcomb", 19 pp incl. Supplementary Information; geis2009 OE 17(7) 5193; sun2009a OE 17(6) 4565;
srinivasan2020a JLT 39(5) 1409, IEEE copy with the institutional stamp line, ignored). No correction / erratum. Table
and figure values were checked on the page renders (cropped and enlarged in the scratch folder for figure readings).

## lit:he2018b (2 components / 19 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_he2018b_ln_microring_r100 | resonator.ring | Q_L 2.2e6 (C band inferred), FSR 199.7 GHz, D2/2pi 1760 kHz (derived from 1.76 MHz), beta2 -47 ps2/km (author_estimate), photon lifetime ~1.8 ns (author_estimate), n_eff ~2.0 @1555 (simulated); geometry R 100 um, W 2000 nm, film 600 nm, etch ~410 nm, sidewall 75 deg, BOX 3 um, pulley bus 1400 nm, gap 700 nm |
| cmp_lit_he2018b_soliton_microcomb | laser.comb | rep rate 199.7 GHz, 3-dB width 27.9 nm (33 mW) and 25.3 nm (23 mW), soliton-crystal spacing 6.4 nm, parametric threshold 4.2 mW on chip |

Fab `org_university_of_rochester` (p.7 author contributions: Y.H. fabricated, R.L. / H.L. / M.L. assisted, all
Rochester affiliations 1 or 3). Facilities `org_cornell_nanoscale_facility;org_cornell_center_for_materials_research`
("performed in part at", p.7). Platform `lnoi_rib`.

Duplicate-work flag (coordinator decision): he2018b is the arXiv preprint of the Optica 2019 paper that is already
merged as lit:he2019a (`cmp_lit_he2019a_ln_microring_r100`, `cmp_lit_he2019a_soliton_microcomb`: Q_L, FSR, radius,
rep rate, 27.9 nm, 6.4 nm). Per the dispatch note the preprint is kept with a version note on both rows. The
lorenzen2025 precedent (D607) gave a preprint 0 rows when every value was already merged; here the preprint adds
values the merged rows lack because the Optica supplement was not cached (cross-section geometry, D2 and beta2,
parametric threshold, photon lifetime, effective index, 25.3 nm point, and fab org from the author contributions).
Options: keep both sources' rows (as staged), or keep only the preprint-only values. Note: he2019a rows have fab empty;
the preprint's author contributions name the Rochester fabricators.

Not entered:
- Second-harmonic (bi-chromatic) comb near 780 nm, 3-dB width about 9 nm (~4.47 THz): no power / efficiency, weak
  out-coupling; no frequency_converter row (he2019a precedent).
- Heterodyne beat SNR > 40 dB (heterodyne ratio, excluded from `rf_beat_snr_db` by definition); two-soliton
  modulation period 12 nm; soliton self-frequency-shift data (Fig. 4); Raman shock time 6.3 fs (material).
- n2 = 1.8e-19 m2/W (material value from the threshold), photorefractive 3-dB response about 20 kHz / time constant
  about 8 us (Supp. p.15; no parameter), fitted photorefractive strength 8e-3 THz/W (model), simulated GVD curves
  (Fig. S1(a)), LLE simulation results (Figs. S4-S5).
- 800 GHz soliton-crystal repetition rate: in the 6.4 nm spacing row condition only (he2019a / D83b precedent).

Judgment calls:
- beta2 `author_estimate`: the printed -0.047 ps2/m reproduces from the measured D2 and D1 with n = 2.0, the simulated
  effective index; unit conversion ps2/m -> ps2/km.
- photon lifetime: supplement p.13 "~1.8 ns" vs main text p.4 "in this case ~1 ns"; entered 1.8 (it equals Q / omega)
  as author_estimate with the conflict in notes.
- Geometry from the Fig. S1(b) simulation cross-section (H, h, theta) and the Methods: design_target; um values
  rescaled to nm are derived.

## lit:geis2009 (8 components / 71 metrics)

Si+ implanted (defect-mediated) Si waveguide photodetectors near 1550 nm, MIT Lincoln Laboratory. All
`photodetector.other`, platform `soi_rib` (520 x 220 nm waveguide with 50 / 70 nm Si wings, Fig. 1(b)).

| component | metrics (besides geometry: width 520 nm, Si 220 nm, wing 50 / 70 nm, BOX 3 um, length where stated) |
|---|---|
| cmp_lit_geis2009_pin_a_1e13 | absorption 8-10 (L1) / 18-20 (L2) dB/cm; internal responsivity 0.5-0.8 A/W @-5 V (both states), 1-2 @-20 V (L1), 6-10 @-20 V (L2); leakage 0.5 / 10 nA (L1), 4 / 400 nA (L2) at -5 / -20 V |
| cmp_lit_geis2009_pin_a_1e14 | absorption > 100 dB/cm; internal responsivity 20 A/W @-20 V; bandwidth > 10 GHz |
| cmp_lit_geis2009_pin_b_1e13_100um | bandwidth > 35 GHz @-10 V (Fig. 5); absorbed fraction 4.5 %; structure-B absorption 13-15 dB/cm |
| cmp_lit_geis2009_pin_b_1e13_1mm | bandwidth 40 GHz "length-limited" (author_estimate); dark current ~3 nA @-5 V (Fig. 7 read) |
| cmp_lit_geis2009_nin_b_1e13_1mm | ~50 A/W @4.5 V; leakage 10 mA; bandwidth ~0.2 GHz; absorption 8-20 dB/cm (bound) |
| cmp_lit_geis2009_pip_b_1e13_1mm | ~5 A/W @8 V; leakage 0.15 mA; bandwidth ~1 GHz; absorption 8-20 dB/cm (bound) |
| cmp_lit_geis2009_nin_a_1e14 | 50 A/W @8 V; leakage 0.1 mA; bandwidth ~0.2 GHz; absorption > 100 dB/cm |
| cmp_lit_geis2009_pip_a_1e14 | 0.5 A/W @8 V; leakage 60 uA; bandwidth ~1 GHz; absorption > 100 dB/cm |

Fab empty on all rows: "fabricated on SOI substrates using standard IC processing, which is detailed elsewhere
[10,11]" (p.3), no org named (all authors at MIT Lincoln Laboratory; never inferred). No facility (staff thanks only).

Not entered:
- Structure-A bandwidth about 20 GHz and the post-change ">50 GHz" (p.5): device / implant / length not identified
  (ambiguous sample, bound in notes). Contact-pad capacitance "<0.06 pF" (p.5): reads as either the reduction or the
  new value. Wing resistance 0.5 -> 0.18 ohm cm-1 (unit as printed, no parameter). Output impedance 2 kohm at 15 V.
- Calculated limits: propagation-time bandwidth (Fig. 3, > 200 GHz for 100 um), RC about 100 GHz, transit about
  90 GHz; Fig. 3 trade-off curves; 1.5 mm / 22 GHz and 5 mm / 8 GHz design examples.
- Table 1 note a initial L2 values (about 20 A/W, < 10 GHz at 20 V): the note cites the authors' ref. [11] (the Fig. 6
  caption repeats it without the citation); zero-bias 0.5 A/W [11]; unimplanted absorption ~3 dB/cm [10,11,15];
  divacancy absorption ~100 dB/cm; IP3 28 dBm (private communication, ref. [25]).
- 3-dB absorption lengths (Table 1): no parameter; they follow from the absorption rows.
- Carrier mobilities (Fig. 10), flat-band voltages, push-pull heater-feedback concept (Fig. 11, ~35 mW electrical per
  mW absorbed, a proposal): no parameter / not a fabricated result.
- Fig. 2 / Fig. 7 photocurrents: no stated input power, so no responsivity.

Judgment calls:
- Rows by physical design (structure, implant dose, junction type, length where it differs); L1 / L2 are operating
  states of one diode (metric conditions). The structure-B absorption 13-15 dB/cm is stated for the structure and kept
  on the 100-um row only.
- Responsivity of pin diodes: internal (photocurrent per absorbed power, Fig. 6 definition), `ref_plane on_chip`,
  basis `author_estimate` because the absorbed-power determination is not described. Phototransistor "quantum
  efficiency" in A/W: Fig. 9 normalizes to about 1 mW incident light and their absorption was not determined, so
  `ref_plane unspecified`, basis measured.
- Table 1 leakage is "for 3 dB length": Fig. 9 dark curves of the measured 1e14 transistors read about 10x (nin) and
  3x (pip) above the table, consistent with values referred to the 3-dB absorption length; all Table 1 leakage rows are
  `author_estimate` with the column wording in notes. The `10 ma` entry is read as 10 mA (Fig. 7 consistent).
- 1e14 pin responsivity: Table 1 prints 20 A/W at 20 V; Fig. 6 reads about 12 A/W at 20 V (20 A/W near 23 V). Entered
  as printed with the reading in notes.
- Bias sign: pin diodes reverse (printed positive, entered negative); nin / pip are symmetric devices, bias entered
  as printed (positive; MSM precedent chen2018a).
- 1-mm pin 40 GHz "length-limited bandwidth": origin not stated (Fig. 8 flat to the 40 GHz probe rating), so
  `author_estimate`.
- Structure-A / structure-B assignment from Table 1 note b and the figure captions; Table 1 rows without note b taken
  as structure-A (title of the table).

## lit:sun2009a (2 components / 22 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_sun2009a_cantilever_coupler | fiber_chip_coupler.edge | IL 1.6 dB TE / 2.0 dB TM per coupler (cutback, derived pair / 2); simulated 0.35 / 0.74 dB fiber-cantilever coupling; WDL < 1.6 dB 1500-1560 nm (two-coupler path); simulated tip MFD 1.5 (TE) / 0.8 um (TM); tip 100 nm, taper 40 um, Si 450 x 250 nm, BOX 1 um, PECVD 1.1 um, cantilever 3.85 x 2.1 um (SEM), length 40 um |
| cmp_lit_sun2009a_si_strip_wg | waveguide_platform.straight | 9.5 dB/cm TE, 16.5 dB/cm TM (cutback slope); 450 x 250 nm, BOX 1 um, cladding 1.1 um |

Fab empty ("fabricated on a silicon-on-insulator (SOI) wafer by electron-beam and ion-beam lithography processes",
p.5, no org; both authors at The Ohio State University). No facility (NSF grant only). Platform `silica` for the
coupler (SiO2 cantilever at the fiber-facing end, chen2010b / chen2012a precedent), `soi` for the waveguide.

Not entered: 16 dB (TE) / 7.8 dB (TM) improvement over untapered waveguides (comparison); untapered waveguides
(no value printed for them, microfiber regime); cantilever deflection 2.6 um and tilt 4.7 deg as fabricated, 30 deg
after 800 C RTA (see registry gaps); strut 5 x 1.2 um; taper-tip-to-end-face distance 1-2 um; bending loss
(calculated negligible, no value); FDTD-consistent Fabry-Perot FSR of the 80-um structure (no value).

Judgment calls: per-connection loss `derived` (the paper describes extracting the pair loss from the intercept and
prints the per-connection value; Fig. 9 intercepts read about 3.2 / 4.0 dB). The 0.35 / 0.74 dB values are the
paper's "estimated coupling efficiency" from a BPM mode and an assumed fiber MFD: `simulated`, wavelength 1550 nm
inferred. Tip width 100 nm `design_target` (design text; the SEM caption restates it).

## lit:srinivasan2020a (2 components / 24 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_srinivasan2020a_apd_a_narrow_charge | photodetector.apd | @-10 V: R 6.8 A/W, dark 30 uA, gain 10.5, f3dB 22.7 GHz; f3dB ~31.8 GHz @-13 V (fig); k <= 0.25; 56 Gb/s NRZ (KP4-FEC), 50 Gb/s error-free; Ge 0.5 x 14.2 um, Si 220 nm, BOX 2 um |
| cmp_lit_srinivasan2020a_apd_b_wide_charge | photodetector.apd | @-11 V: R 5.5 A/W, dark 3.5 uA, gain 8, f3dB 17 GHz; f3dB ~23.7 GHz @-12 V (fig); k <= 0.25 (-11 V), 0.5 (-12 V); 50 Gb/s error-free; same geometry |

Fab `org_imec`, process_name "imec 200 mm SiPh platform": "the charge and multiplication regions were implemented in
the Si of imec's 200 mm SiPh platform" and poly-Si tapers "of the imec's silicon photonics platform" (p.1-2 Sec. II;
org named with the process, Contract v7 reading; note D433 szelag2017 left fab empty on a passive platform sentence
before Contract v7). Platform `soi`.

Not entered: OMA sensitivities as metrics (receiver-level; in the data-rate conditions), TIA input noise / power /
pJ/bit (TIA chip, not a component), Table III / V noise budgets, model optimum gains (17.7, 12.5), projected
-16 dBm, Table IV rows of other works, primary responsivity 0.65 A/W (cited from the authors' ref. [17]), low-bias
responsivity readings of Fig. 1 (log axis, not needed), charge / multiplication region widths 50 / 100 / 200 nm
(no role-specific parameter; in core_material and labels), TE grating coupler and poly-Si tapers (no values).

Judgment calls:
- Avalanche gain `author_estimate`: Table II gain = Table II responsivity / 0.65 A/W reproduces exactly (10.46, 8.46;
  spreads 2.77, 0.77), and 0.65 A/W is the primary responsivity taken from ref. [17]; the reference point is not
  stated in the text. If the coordinator reads this as a value computed from a cited input (skill rule 3), delete m3
  on both rows.
- k values `author_estimate` (BER-model fit with cited responsivity, assumed RIN and ECP). Device B -11 V k <= 0.25
  rests on "a similar result" plus the Table V caption (k = 0.25 for both devices).
- Responsivity wavelength 1310 nm inferred (O-band GC peaked at 1310 nm, 1310 nm receiver tests); statistic `mean`,
  n 17 dies, printed +/- spread in notes (definition not stated).
- Table IV prints f3dB 25 GHz for device A in the 50 / 56 Gb/s rows vs 22.7 GHz in Table II and text (noted).
- The receiver figures cite the authors' OFC 2020 paper [11]; this JLT paper is its journal extension, so the values
  are kept (D259 journal-extension exception).

## Missing fab / facility orgs

None. All ids used exist: org_university_of_rochester, org_cornell_nanoscale_facility,
org_cornell_center_for_materials_research, org_imec.

## Registry gaps

- Out-of-plane tilt / deflection of a released coupler from the chip plane (sun2009a: 4.7 deg as fabricated, 30 deg
  after 800 C RTA; deflection 2.6 um; p.6-7, Fig. 6(a), Fig. 7). `fiber_angle_deg` is the fiber tilt from the chip
  normal, so not used. Proposed: `coupler_tilt_deg` (fiber_chip_coupler; angle of the coupler end face / emission
  axis above the chip plane, state in condition).
- Photorefractive (non-thermal) response time / bandwidth of a resonator (he2018b: 3-dB bandwidth about 20 kHz,
  time constant about 8 us; p.15 Supp. Fig. S3). Single value; not proposed unless more appear.
- 3-dB absorption length of a waveguide photodetector (geis2009 Table 1: 3-4, 1.5-2, < 0.3, < 3 mm). Follows from
  absorption; not proposed.
