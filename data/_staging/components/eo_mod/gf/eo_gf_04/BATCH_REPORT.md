# eo_gf_04 batch report (DevLog-021 re-ingestion), 2026-12-02

Papers: arabjuneghani2022, cai2025, chen2023, heidari2022, liu2026c, mohl2025, qi2024, shamsansari2021, wang2018, xu2026a.
Patch: `patch.yaml` (built by a scratchpad helper). Totals: 49 metrics added, 104 metrics changed, 0 deleted; 14 component
rows changed (fab / facility / notes), 1 component added (arabjuneghani2022 D = 0 sibling), 0 deleted; 7 attributes added.
Pending values: none listed for this batch. Basis conflicts: none listed for this batch. Check: `eo_gf_check.py ...
--papers <10 ids>` 0 errors; second patch run 0 changes. Supplement text cached only for cai2025 (inside text.md, p.12-17).

## Per paper

| paper | metrics added | metrics changed | components changed | components added |
|---|---|---|---|---|
| arabjuneghani2022 | 13 | 24 | 1 | 1 (+7 attributes) |
| cai2025 | 8 | 18 | 2 | 0 |
| chen2023 | 5 | 4 | 1 | 0 |
| heidari2022 | 4 | 3 | 0 | 0 |
| liu2026c | 5 | 16 | 0 | 0 |
| mohl2025 | 3 | 1 | 1 | 0 |
| qi2024 | 0 | 5 | 1 | 0 |
| shamsansari2021 | 2 | 0 | 1 | 0 |
| wang2018 | 3 | 25 | 6 | 0 |
| xu2026a | 6 | 8 | 1 | 0 |

### arabjuneghani2022 (TFLN MZMs with offset waveguides, Adv. Photonics Res.)
- Added: data rates 100 Gb/s OOK, 106.25 Gb/s PAM-4 (error free) and 200 Gb/s PAM-4 (p.5, Fig. 8); 81 fJ/bit energy at
  106.25 Gb/s (derived unit conversion of an author estimate); buffer Tb 0.2 um and cladding Tc 0.8 um on both rows
  (Table 1); modulator #2: extrapolated 3 dB bandwidth 170 GHz (author_estimate, method indirect, D435), Zm 49-52 ohm
  range over 0-67 GHz (measured, Fig. 4).
- New component `cmp_arabjuneghani2022_mod_b_d0`: modulator #2 layout with centred waveguides, measured Vpi 12.6 V
  (p.3 Sec. 3.1, Fig. 3(c)); length and gap from Table 1; attributes copied from modulator #2.
- Changed: 1550 nm stated for the EO response (p.4 Sec. 3.3) on bandwidth, roll-off and RF VpiL rows; RF loss and n_rf
  derived -> measured (TL extraction of own S-parameters, Contract v4); all Table 1 / Sec. 2 geometry measured ->
  design_target; length rows -> design_target with Table 1 (printed in um); data-row conditions (format, BER).
- Not entered: Vrms 656 mV / 1.23 V (no parameter, gap); RF loss 0.44 dB/cm/GHz^0.5 (gap); D offsets 0.6 / 2.6 um and
  ground width Wg 40 um (gaps); predicted bandwidths for 0.75-2 cm devices (Fig. 7, design predictions without values);
  Fig. 3(c) Vpi at other D values (plot only). Fab: passive "were fabricated", no org named (empty).

### cai2025 (LiTaO3-on-Si3N4, arXiv v2 with supplement)
- Components: fab `org_epfl`, facility `org_center_of_micronanotechnology` on both rows (p.8 author contributions:
  three authors fabricated the PICs; acknowledgments: PICs fabricated in the EPFL CMi; D448, as the merged side rows).
  LTOI wafers from NSIT and SIMIT-CAS recorded as a supplier note.
- Added: mean Vpi 6.1 V over 1 Hz-100 kHz at 1550 nm (p.16 Supp. Sec. 4, Fig. S5(c)); simulated VpiL 5.5 V cm and
  metal-induced loss 0.1 dB/cm (p.3); PAM4 line rates 320 Gb/s (7% HD-FEC) and 384 Gb/s (15% SD-FEC) (p.6); IQ
  16QAM symbol rate 176 GBd (p.6); Si3N4 strip height 500 nm on both rows.
- Changed: 1550 nm stated for Vpi / VpiL (p.3); width condition "Si3N4 strip width" and design_target; film, CPW gap /
  signal width, electrode thickness -> design_target; supplement locators to `p.N Supp.` form; data-row conditions.
- Not entered: MZM output -10 dBm, AIR 349 Gb/s, S11 below -15 dB, CSNR values (no parameters). IQ electrode rows
  (derived from the MZM design, "MZMs such as the one in Fig. 2(a)") kept as converted. Fig. S5(a) RF-loss reading
  (6.3 dB/cm) not re-read.

### chen2023 (slow-light Bragg-resonator TFLN MZM)
- Component: fab `org_zhejiang_university` (p.9: three Zhejiang University authors carried out the fabrication; same
  ruling as the merged side rows); NanoLN wafer as supplier note.
- Added: 64 Gb/s OOK (KP4-FEC, FFE); length about 370 um (design_target; Table 1 lists 360 um, in notes); simulated
  VpiL 1.25 V cm and EO bandwidth 160 GHz (p.4); Bragg period 461 nm.
- Changed: bandwidth row at the stated 1557.43-1565.24 nm; tuning efficiency 15.7 pm/V derived -> measured (printed
  in pm/V, linear fit, D1008); eye-ER and 80 Gb/s conditions.
- Not entered: sidewall corrugation depth 0.24 um (no modulator parameter, gap); MZM IL and static ER (not reported).

### heidari2022 (graphene EAM in DBR cavity, arXiv v2)
- Added: static ER about 5 dB at 1545 nm and about 1.2 dB at 1530 nm (Fig. 3(a) reading, +/-0.3 dB); a-Si thickness
  445 nm; 20 nm Al2O3 interlayer (buffer_oxide_um, as gui2022).
- Changed: 1550 nm stated for the S21 (DFB at 1550 nm, p.3) and for the 13 dB ER (Fig. 3(a) legend); energy note: the
  printed 2.25 fJ/bit rests on assumed C and V (stated-value basis author_estimate; row stays derived per D1008).
- Not entered: modulation depth 5.2 dB/V and >4 dB/um (gaps); 0.57 V swing (a computed requirement, not a data
  result); resistance 50 / 100 ohm; footprint 6 um2. Fab: none named.

### liu2026c (OFC 2026 Th2A.11, tabbed-electrode Si MZM)
- Added: 64 GBd NRZ eye ER 5.08 dB and 2.4 Vpp drive; 256 Gb/s PAM4 data rate; TDECQ 0.33 dB (128 Gb/s PAM4) and
  2.88 dB (256 Gb/s PAM4).
- Changed: bias -3 V on all bandwidth / roll-off rows (Fig. 2(c)); 1310 nm stated for the large-signal rows (Fig. 3(a)
  setup label, checked on the page render); SOI / ridge geometry measured -> design_target; data-row conditions.
- Not entered: doping levels (no parameter); static ER and IL (not reported). Fab: none stated.

### mohl2025 (BaTiO3 photonic-molecule EO transducer, arXiv v2)
- Component: fab `org_ibm_research_zurich`, facility `org_binnig_and_rohrer_nanotechnology_center` (p.11; as the merged
  side rows).
- Added: cryogenic dc tuning efficiency 1.24 pm/V (magnitude, derived from 2pi x 145 MHz/V at 1603.5 nm, p.25-26) and
  post-cooldown room-temperature 3.39 pm/V (from about 2pi x 395 MHz/V vs tuning voltage, p.26); cladding 1.5 um.
- Changed: r_eff 13 pm/V derived -> author_estimate (from g0 via the simulated g0(r) relation, rule 4).
- Not entered (gaps): off-chip transduction efficiency 1e-6 (-60 dB, p.10), efficiency per pump power -73 / -72 dB/mW,
  g0/2pi 406 Hz, microwave resonance 6.82 GHz with Qb,0 700 / Qb,ex 950 and kappa_b rates (p.4), electrode coverage 91 %.

### qi2024 (silica-rib-loaded TFLN MZM, arXiv v4)
- Changed: "CW light near 1550 nm" (p.5) set as the stated wavelength on the three bandwidth rows and the 12.917 mm Vpi /
  VpiL rows (D393).
- Not entered: best ER 10.73 dB and best IL 18.3 dB "among all the available devices" and the NRZ 128 Gb/s / PAM-4
  130 Gb/s data results (device / length not identified, D159); electrical S21 above -6.41 dB to 110 GHz (no
  parameter); silica rib height 400 nm (gap, below). The data results are recorded in the qi2024-d component notes. Fab: passive "was fabricated", no org; customized wafer, supplier
  not named.

### shamsansari2021 (flip-chip DFB on TFLN transmitter, arXiv v2)
- Component: fab `org_harvard_university`, facility `org_center_for_nanoscale_systems` (p.3: device fabrication
  performed at CNS at Harvard University; D448, as lit wang2018 D462).
- Added: VpiL 2.15 V cm (derived, 4.3 V x 0.5 cm, not printed); cladding 0.8 um.
- Not entered: static ER (Fig. 4(c) only, normalized), IL (not reported).

### wang2018 (nanophotonic LN modulators, arXiv v1)
- Components: all six rows fab `org_harvard_university`, facility `org_center_for_nanoscale_systems` (p.5
  acknowledgments, D448 / D462).
- Added: MZI eye ER 8 dB (Fig. 4 caption, p.5); MZI 22 Gb/s open eye with the chip heated by 20 C (Fig. 4(e));
  photon lifetime about 6 ps of the Q ~8,000 racetrack (author_estimate).
- Changed: waveguide w / h / s and gap g measured -> design_target on all rows (p.3 "we design ..."); MZI energy 1.6
  pJ/bit derived -> author_estimate (printed in pJ/bit, rests on the about 0.2 pF estimate); Q 50k tuning 7.0 pm/V
  derived -> measured (printed pm/V, linear fit); eye / data conditions.
- Not entered: racetrack IL about 1 dB (device not identified); intrinsic RC limit over 100 GHz (device not identified,
  estimate); on-chip resistance below 10 ohm (no parameter).

### xu2026a (OFC 2026 W1A.4, TFLT O-band MZM)
- Component: fab `org_university_of_michigan` (p.2 "in-house fabricated MZM", all four authors at the University of
  Michigan, rule 12; see question 2). NANOLN wafer as supplier note.
- Added: Vpi 1.045 V at 10 Hz and range 1.045-1.166 V over 10 Hz-10 kHz; VpiL 1.57 V cm at 10 Hz; simulated VpiL
  1.6 V cm and loss 0.01 dB/cm; RF loss 3.2 dB/cm at 70 GHz.
- Changed: average Vpi 1.089 V derived -> measured with statistic mean; 1310 nm stated for Vpi / VpiL (Fig. 4(a)) and
  for IL / ER ("around 1310 nm", p.2); film, etch, electrode thickness, BOX -> design_target.
- Not entered: S11 below -20 dB, BW/Vpi^2 100.7 GHz/V^2 (no parameters).

## Registry gaps (value, locator, proposed parameter)

1. Transduction efficiency: mohl2025 1e-6 off-chip (p.10) -> `transduction_efficiency_db` or linear, off-chip / on-chip in
   condition; and per pump power -73 dB/mW (p.10) -> `transduction_efficiency_per_mw_db`.
2. Vacuum EO coupling rate: mohl2025 g0/2pi 406 Hz (p.7, Table V) -> `g0_hz`.
3. Microwave resonator of transducers: mohl2025 6.82 GHz, Qb,0 700, Qb,ex 950 (p.4) -> `mw_resonance_ghz`,
   `mw_q_intrinsic`, `mw_q_external` (modulator.cavity).
4. Modulation depth per volt: heidari2022 5.2 dB/V (p.4 Fig. 3) -> `modulation_depth_db_per_v`.
5. Drive amplitude as rms: arabjuneghani2022 Vrms 656 mV / 1.23 V (p.5) -> `drive_vrms_v` (or allow drive_vpp_v with a
   condition "rms").
6. Waveguide-electrode offset and ground width: arabjuneghani2022 D 0.6 / 2.6 um, Wg 40 um (Table 1) ->
   `waveguide_offset_um`, `ground_width_um`.
7. Loading-rib height of rib-loaded TFLN: qi2024 SiO2 rib 400 nm (p.4) -> allow `layer2_thickness_nm` for modulator or
   `rib_height_nm`.
8. Sidewall corrugation of slow-light modulators: chen2023 0.24 um (p.6) -> allow `sidewall_corrugation_depth_nm` for
   modulator.
9. Electrical S11 / electrode S21 bounds: xu2026a S11 below -20 dB to 110 GHz, cai2025 below -15 dB, qi2024 S21 above
   -6.41 dB to 110 GHz -> `rf_return_loss_db`, `electrode_s21_db`.
10. RF loss per sqrt(GHz): arabjuneghani2022 0.44 dB/cm/GHz^0.5 (p.4) -> `rf_loss_db_per_cm_sqrt_ghz`.

## Missing orgs

None: every fab / facility org needed in this batch is in `organizations.csv` (EPFL, CMi, Zhejiang University, IBM
Research Zurich, BRNC, Harvard University, CNS, University of Michigan). Wafer suppliers (NanoLN / NANOLN, NSIT,
SIMIT-CAS) are notes only.

## Coordinator questions

1. D448 on the merged side rows: shamsansari2021 and wang2018 side rows carry facility CNS without a fab org, while this
   patch sets fab `org_harvard_university` + facility CNS on the modulator rows ("device fabrication was performed at
   CNS at Harvard University", as lit wang2018 D462). Recommendation: add fab `org_harvard_university` to the 3 merged
   side rows (cmp_shamsansari2021_dfb_tfln_butt, cmp_shamsansari2021_output_facet, cmp_wang2018_facet_coupling; the
   flip-chip DFB laser stays without fab, its maker is not named) in a fix batch.
2. xu2026a "in-house fabricated" with all authors at one university: entered as fab University of Michigan (first-person
   equivalent, rule 12). Recommendation: keep; if the coordinator reads "in-house" as passive (D80b / D1012), drop it.
3. arabjuneghani2022 new D = 0 component (Vpi 12.6 V only): added as a sibling design with its own measured value.
   Recommendation: keep (the D sweep is a measured design variant); alternative is to fold it into notes.
4. mohl2025 tuning efficiencies entered as pm/V magnitudes derived from MHz/V although the EO row had left them empty
   for the sign ambiguity (convention y). Recommendation: keep (sign reading in notes); a GHz/V parameter could replace
   the conversion later.
5. qi2024 ER 10.73 dB, IL 18.3 dB and the 128 Gb/s NRZ / 130 Gb/s PAM-4 data results are not tied to a length (D159).
   Recommendation: keep out; they are in the qi2024-d component notes.
