# eo_gf_01 batch report (EO re-ingestion pilot, DevLog-021)

Date: 2026-12-02. Patch: `patch.yaml` (applied to `data/_staging/components/eo_mod`). Papers: eltes2023, gong2026,
li2026a, lin2026, lin2026b, sayem2026c, tobing2026, valdez2022, zhang2023. All texts read in full (li2026a from the OFC
extracted text W1A.5); figure renders checked where values come from figures (eltes2023 p.1-2, gong2026 Fig. 4,
sayem2026c Fig. 1 and 3, tobing2026 p.3). Page-1 titles match the source rows.

## Totals

| | count |
|---|---|
| metrics added | 64 |
| metrics changed | 91 |
| metrics deleted | 0 |
| components added / deleted | 0 / 0 |
| component field changes (fab, facility, process, platform, notes) | 12 |
| attributes added / deleted | 0 / 0 |
| pending values resolved / left out | 18 / 2 (all li2026a) |
| basis conflicts resolved | 1 (valdez2022, unchanged) |

Check (2026-12-02): `eo_gf_check.py patch.yaml --papers <9 ids>`: run 1 282 changes, run 2 0 changes, errors 0 for
this batch (13 errors elsewhere in eo_mod belong to other papers).

## Per paper

| paper | added | changed | comp. changes | notes |
|---|---|---|---|---|
| eltes2023 | 7 | 4 | 0 | net rates 212 / 200 / 117 Gb/s, symbol rates 112 / 106 GBd, 3 Vpp drive, footprint |
| gong2026 | 10 | 9 | 1 | eye ER 3.2 dB, lot std / median rows, 160 / 200 / 200 Gb/s eyes, 2.65 / 1.92 Vppd; bias_v set |
| li2026a | 20 | 0 | 1 | all metrics from pending (rows had none) |
| lin2026 | 1 | 3 | 1 | fab imec + process iSiPP200, platform soi; 200 Gb/s eye |
| lin2026b | 0 | 0 | 0 | review paper, no own device results: nothing to enter |
| sayem2026c | 2 | 40 | 4 | fab Nokia Bell Labs; geometry basis -> design_target; stated wavelengths; 1551 nm bandwidth rows |
| tobing2026 | 0 | 6 | 1 | Vpi / VpiL basis -> measured; geometry basis; process name PHI |
| valdez2022 | 10 | 9 | 1 | on-chip IL -> author_estimate; 110 mW bandwidth, theory 156 GHz, max ER, FSR, phase-section IL, Z0, Si geometry |
| zhang2023 | 14 | 20 | 3 | fab SJTU + facility AEMD; other detunings, per-format data rows, photon-lifetime limit; geometry basis |

### eltes2023 (OFC 2023 Th4A.2)
- Added on mod_a: net 212 Gb/s (112 GBd PAM-4, 3 Vpp, p.2 Fig. 2(b)), net 200 Gb/s (106 GBd PAM-4 driver-less,
  p.1 Abstract, p.2), net 117 Gb/s (128 GBd OOK driver-less, Fig. 3(b)), symbol rates 112 and 106 GBd, drive 3 Vpp
  (p.2 Sec. 3), footprint 640000 um2 (derived from 0.4 mm x 1.6 mm, p.3 Table 1).
- Changed: m3-m6 wavelength now stated (laser at 1550 nm, p.2 Sec. 3), format / criterion moved into condition; m6
  locator fixed (abstract is p.1, not p.3).
- Not entered: DC tuner power < 100 uW (registry gap); BER 3.5e-3 (in condition / notes); Fig. 2(c) points up to
  128 GBd PAM-4/6 (not stated as results); Fig. 3(d) swing axis (OOK swing not stated).
- Fab: none named ('manufacturing process we have established at a 200 mm SiPh-compatible line', p.3; authors at
  Lumiphase and McGill). Left empty.

### gong2026 (OFC 2026 W1A.2)
- Added on mod_a: VpiL std 0.016 V cm, prop loss std 0.15 dB/cm (10 lots, Fig. 2), bandwidth median 61 / std 3 GHz
  (Fig. 3(c)), eye ER 3.2 dB (Fig. 4(f), previously only in notes), data rate 160 Gb/s (TDECQ 1.3 dB) and 200 Gb/s at
  3.2 Vppd (TDECQ 2.9 dB) and at 2.65 Vppd (TDECQ 1.6 dB), drive 2.65 and 1.92 Vppd (Fig. 4 panel labels).
- Changed: bias_v -1 V on the -1 V rows and -2 V on mod_b-m1 (bias was only in labels / notes); m2 statistic mean
  ('average'), m4 statistic median; conditions for ER type, swing definition, TDECQ.
- Not entered: 120 GBd for 240 Gb/s (arithmetic, not stated); TDECQ as a metric (registry gap).
- Fab: empty. Title / abstract place the MZM 'in a 300-mm CMOS silicon photonics foundry'; all authors at
  GlobalFoundries, but no sentence names the fabricating org (D80b). Coordinator may want the affiliation rule in
  config. process_name left empty (no node or flow name printed).

### li2026a (OFC 2026 W1A.5, text only, locators p.~N)
- Pending resolved (18): Vpi 1.56 V / VpiL ~2.8 V cm at 1550 nm (mod_a) and 1.28 V / ~2.3 V cm at 1300 nm (mod_b), all
  at 100 Hz (p.~1 Sec. 2, p.~2 Sec. 4); bandwidth 67 GHz (p.~1); symbol rate 208 GBd PAM4 (p.~2); line rate 552 Gb/s
  (p.~2 Sec. 4); net 437 Gb/s (p.~2 Sec. 3 and 4; also in the abstract, pNA); length 18000 um, film 600 nm, etch depth 400 nm, slab 200 nm, width
  2000 nm on both rows (p.~1 Sec. 2).
- Also added: symbol rates 192 GBd PAM6 and 184 GBd PAM8 (p.~2).
- Pending left out (2): electrode_gap_um 5 um on both rows. The text states only a 1.5 um metal-to-waveguide spacing
  and a 2 um waveguide width; the gap needs an assumption about symmetric placement and the T-segment geometry. Not
  entered; spacing kept in component notes (registry gap below).
- Bandwidth method left `unspecified`: the text names the VNA only for the microwave line.
- Fab: empty (first-person bonding, process from earlier work, authors at EPFL, KIT and LUXTELLIGENCE). Fig. 2 values
  (RF loss, n_rf, wafer map) unavailable in the text-only source. Output fiber power 3.7 dBm at quadrature with a
  17.8 dBm laser: no IL stated, not entered.

### lin2026 (OFC 2026 Th2A.14)
- Component: fab `org_imec`, process_name 'imec iSiPP200 (220 nm Si device layer, two-metal interconnect)', platform
  `soi` (p.1 Sec. 1 'fabricated on the imec iSiPP200 platform'; rib / strip not stated).
- Added: 200 Gb/s PAM4 eye (TDECQ 1.58 dB, p.3, Fig. 2(g)).
- Changed: m4 Cj 19.3 fF derived -> author_estimate (a listed equivalent-circuit parameter, extraction not described;
  no arithmetic on stated measurements); m7 220 nm device layer measured -> design_target (foundry nominal, D402); m3
  conditions.
- Not entered (registry gaps): ring radius 5 um (radius_um not allowed for modulator), photon lifetimes 8.7 / 9.01 ps,
  round-trip amplitude / coupling coefficients 0.95305 / 0.95105, outer OMA 5.63 mW, SER 4.8e-4, n_eff at -2 / -0.5 V.
  Simulated equivalent-circuit values (Lint 130-350 pH, R1, L, C, G) not entered (model parameters).
- TSRI (authors' org, an MPW broker) is not named for fabrication: not added.

### lin2026b (Appl. Phys. Rev. review)
- Review of thin-film BTO devices; every device value is cited from other works (rule 3). No EO rows, no side
  components; nothing entered. 'this work' passages refer to the reviewed papers.

### sayem2026c (arXiv 2604.09825)
- Components (4 rows, one physical device): fab `org_nokia_bell_labs` (p.4 Author contribution: four named authors
  fabricated the devices; all authors at Nokia Bell Labs). Wafer from NanoLN stays a note.
- Changed: geometry on all four rows (32 rows: film, slab, width, gap, signal width, electrode thickness, buried oxide
  -> design_target; length notes now say design_target). Caption dimensions are design values, film / oxide are the
  commercial wafer's nominal values (D402). Wavelength stated: Vpi 2.4 V and ER ~30 dB at 1071 nm (p.2 'All these
  measurements are performed at 1071 nm'), VpiL markers labelled per wavelength (Fig. 2(c)), bandwidth / roll-off at
  1071 nm (Fig. 3(d) legend) -> wavelength_inferred cleared; Vpi condition '100 Hz triangular drive'.
- Added on mod_d (1551 nm): bandwidth > 50 GHz and roll-off < 2 dB at 50 GHz (p.3, Fig. 3(d)); the 1551 nm points sit
  near -2.0 to -2.1 dB at 48-50 GHz, noted.
- Not entered: DC-bias stability (> 1 h, ~0 dBm on chip; no parameter), S11 trace, directional-coupler / heater
  dimensions (no performance), heater power for ER (map only).
- Note: the text calls the VpiL panel Fig. 2(b) while the caption labels it (b) and the plot is the right panel;
  locators kept as Fig. 2(c).

### tobing2026 (OFC 2026 Th1D.1)
- Changed: m1 Vpi 4.14 V extracted_from_figure -> measured (printed annotation in Fig. 4(e), not a curve reading);
  m2 VpiL 2.9 V cm derived -> measured (printed result of the own dc measurement, abstract / Sec. 3 / caption); m4
  length note design_target; m5 film 350 nm and m6 gap 4 um -> design_target; m3 note on the Fig. 4(f) span.
- Component: process_name 'PHI (...) 200 mm' as printed; fab stays empty ('our in-house 200 mm BEOL fabrication
  facilities', authors at NSTIC and A*STAR IME, org not determined), same ruling as the merged side components.
- Not entered: unbalanced TFLN MZI with up to ~40 dB fringe extinction (Fig. 4(d)): not stated to be the 7 mm
  modulator and not clearly electrode-loaded; no fitting class (passive single MZI) -> left out, coordinator question 3.
  No IL or ER stated for the 7 mm modulator.
- Side components (merged) lack the process_name; suggest the coordinator add the same PHI process name there.

### valdez2022 (arXiv 2210.14785)
- Basis conflict `cmp_valdez2022_mod_a-m4` (IL 12.2 dB fiber-to-fiber; evidence measured, row derived): decision
  measured, unchanged. p.7 states the measured fiber-to-fiber IL of 12.2 dB of the device (Fig. 4(a)); the converted
  row already carries basis measured.
- Changed: m3 on-chip IL 1.8 dB derived -> author_estimate, method loss_breakdown (the breakdown uses the hybrid loss
  cited from earlier work, the transition loss from a cited cutback paper and an assumed 0.1 dB per LN edge, p.10;
  same ruling as the merged edge-coupler row); m2 now the 4 mW CW point with 1550 nm stated (abstract); m5 statistic
  mean; m8 note aligned with the gt qualifier (registry 'stable up to X -> gt'); geometry m10-m12 -> design_target;
  m13 electrode thickness printed in nm -> derived (D256).
- Added: bandwidth 110 GHz at 110 mW quasi-CW (Fig. 5(b)); simulated linear-model bandwidth ~156 GHz (p.8); max ER
  31 dB at 1560 nm; FSR 2.3 nm; phase-section IL 0.4 dB (test minus reference device, derived, p.10); Z0 42 ohm
  (author_estimate, origin not stated, p.8); Si width 275 nm, Si thickness 150 nm, BOX 3 um, CMP oxide ~0.04 um.
- Not entered: transition loss 0.8 dB/cm (cited cutback ref. 57) and hybrid loss 0.6 dB/cm (cited) (rule 3);
  additional nonlinear IL < 1 dB at 20.4 dBm vs 6 dBm (no parameter); slot loading 5 x 4 um, period 25 um (no
  modulator parameter); Table 1 rows of other works.
- Fab: empty ('we designed and fabricated', authors at UCSD and Sandia; SOI process passive with no org). No
  acknowledgment section in the arXiv text.

### zhang2023 (Light Sci. Appl. 12:206)
- Components (3): fab `org_shanghai_jiao_tong_university` (p.10 Author contributions: Y.Z., J.S., J.X., M.L., Y.W.
  'designed and fabricated', all SJTU), facility `org_center_for_advanced_electronic_materials_and_devices` (p.9
  acknowledgment of support in device fabrication).
- Added: bandwidth 37 / 67 / 87 GHz at -3 / -4.5 / -6.5 dB detuning (p.6, Fig. 3(d)); photon-lifetime limit 35 GHz
  (derived from Q 5400, p.6); PAM-4 100 Gb/s (50 GBd) and 80 Gb/s (40 GBd), PAM-6 77 Gb/s (30 GBd), PAM-8 90 Gb/s
  (30 GBd) (p.8, Fig. 4(d)-(g)); PAM-4 symbol rate 50 GBd; footprint 224 um2 (1.6 x 140 um2) on rows a and b; SiN
  thickness 300 nm on a, b, c.
- Changed: tuning 11 pm/V basis restored to measured (printed in pm/V, p.5; D1008); electrode length 150 um (printed
  in um) -> design_target; film, buried oxide, SiN width -> design_target; electrode thickness printed in nm ->
  derived; energy 5.4 fJ/bit stored basis note -> author_estimate (rests on the calculated capacitance); b-m4 split:
  NRZ only, PAM-4 100 Gb/s now m16; detuning, swing and FEC conditions.
- Not entered: simulated max Q 18400, mode volume 1.98 um3, simulated ER 33.8 dB (design sweep, Supplementary S3);
  RC-limited bandwidth > 1.1 THz (Supplementary S6, not in this text); 3-dB linewidth 0.172 nm, period 420 nm,
  170 cells, hole sizes, photon lifetime 4.5 ps (registry gaps); NRZ 80 / 90 Gb/s BER points and 70 / 80 Gb/s eyes
  kept in the NRZ condition / notes.
- Facility not added: National Information Optoelectronics Innovation Center (in registry) is thanked for high-speed
  measurements (p.9), not fabrication; coordinator question 4.

## Judgment calls
1. One data row per format / rate result; lower rates of the same format (zhang2023 NRZ 80 / 90, eltes2023 PAM-4 at
   128 GBd in Fig. 2(c)) are condition text, not rows.
2. Figure panel labels and annotations (gong2026 2.65 / 1.92 Vppd, tobing2026 4.14 V) are printed values: basis
   measured with the figure locator, not extracted_from_figure.
3. Geometry rows of converted EO rows carried basis measured for caption / design dimensions; corrected to
   design_target (sayem2026c, tobing2026, valdez2022, zhang2023); values printed in another unit stay derived with the
   'basis of the stored value' note.
4. li2026a geometry entered on both rows (one physical device, C- and O-band rows), mirroring the pending list.
5. valdez2022 on-chip IL changed to author_estimate although the paper says 'measured' (rule 4 by origin).

## Missing orgs
- None. All fab / facility orgs used are in the registry (`org_imec`, `org_nokia_bell_labs`,
  `org_shanghai_jiao_tong_university`, `org_center_for_advanced_electronic_materials_and_devices`).

## Registry gaps (value, locator, proposed parameter)
| value | locator | proposal |
|---|---|---|
| DC tuner (bias) power < 100 uW | eltes2023 p.2, p.3 Table 1 | `bias_tuner_power_mw` (modulator): electrical power of the operating-point tuner |
| TDECQ 1.3 / 2.9 / 1.6 / 3.1 dB; 1.58 / 2.94 dB | gong2026 p.3; lin2026 p.3 | `tdecq_db` (modulator): TDECQ of the stated eye (rate, format, equalizer in condition) |
| outer OMA 5.63 mW | lin2026 p.3 | `oma_dbm` or `oma_mw` (modulator) |
| ring radius 5 um | lin2026 p.2 | extend `radius_um` classes to modulator |
| photon lifetimes 8.7 / 9.01 ps; 4.5 ps | lin2026 p.2; zhang2023 p.6 | extend `photon_lifetime_ns` to modulator (or a ps parameter) |
| 3-dB linewidth 0.172 nm | zhang2023 p.5 | extend `bw_3db_nm` / `linewidth_pm` to modulator |
| period 420 nm, 170 cells | zhang2023 p.4 | extend `period_nm`, `n_periods` to modulator |
| mode volume 1.98 um3 (simulated) | zhang2023 p.4 | `mode_volume_um3` (modulator, resonator) |
| metal-to-waveguide spacing 1.5 um | li2026a p.~1 | `electrode_wg_spacing_um` (modulator): edge of electrode to edge of the optical waveguide |
| additional nonlinear IL < 1 dB at 20.4 dBm vs 6 dBm | valdez2022 p.10 | `power_penalty_db` (modulator): excess IL at the stated power vs a reference power |
| bias-drift stability > 1 h at ~0 dBm | sayem2026c p.3, Fig. 4(a) | `bias_stability_h` (modulator): duration without observed bias drift, power in condition |
| slot loading 5 um x 4 um, period 25 um | valdez2022 p.6 | `electrode_period_um` (modulator, slow-wave / T-rail period) |

## Coordinator questions
1. gong2026: fab empty although all authors are at GlobalFoundries and the title says 'in 300-mm ... Foundry'.
   Recommendation: keep empty (D80b) and let the config affiliation-foundry rule place it.
2. lin2026 m7 and similar: a Si device-layer thickness sits in `eo_film_thickness_nm`; `core_thickness_nm` fits Si
   modulators better. Recommendation: move Si / InP rows to core_thickness_nm in a later sweep.
3. tobing2026 unbalanced TFLN MZI (~40 dB fringe extinction, Fig. 4(d)): no class for a single passive MZI.
   Recommendation: leave out unless a `splitter.other` / `wdm.other` interferometer row is wanted.
4. zhang2023: measurement support from National Information Optoelectronics Innovation Center (p.9) as facility?
   Recommendation: no (not fabrication, not a shared facility statement).

## Brief issues (pilot)
1. eo-gapfill.md lists `eo_mod/*.csv` as inputs but the converted rows are also already merged into
   `data/components/components.csv` (the SKILL 'side components' check returns the modulator rows too); say so and
   tell the distiller to filter `_mod_` rows.
2. No rule for geometry basis of converted rows: many EO geometry values carry basis measured for design / caption
   dimensions; the brief should say to correct them under rule 4 / D402 (this batch did so, 50+ rows).
3. Condition text for low-frequency Vpi: the converter writes 'at 1e-07 GHz' for 100 Hz; the brief should fix a
   convention (e.g. 'at 100 Hz').
4. Converted performance rows carry the EO row wavelength even for RF quantities (z0_ohm, n_rf); the brief should say
   whether to clear it.
5. The 'wavelength_inferred' note text in the brief ('device operating wavelength') differs from the converted rows
   ('wavelength from the device's operating wavelength'); state the exact sentence to drop.
6. Data-result granularity is ambiguous ('one row per format or rate result'): say whether lower rates of the same
   format and per-format symbol rates get rows.
7. OFC p.~N locators: the brief allows `pNA` for text before the first `_page_K_` reference (the abstract), but the
   validator rejects an `eo:` locator that does not start with `p.N` / `p.~N`. This batch puts the body locator first
   and the abstract last ('p.~2 Sec. 3; p.~2 Sec. 4; Abstract (pNA)'). The brief or the validator should be aligned.
8. Pending geometry derived from unstated assumptions (li2026a electrode gap) should be allowed to stay out; the
   brief reads as if every pending value must be entered or explained, which is fine, but an example helps.
9. `eo_gf_check.py` took several minutes per run in this worktree (two patch applications plus full checks); the brief
   says 'seconds'.
10. Registry gaps for common modulator quantities (TDECQ, OMA, radius, photon lifetime, linewidth, tuner power) recur;
    adding them before the next batches would avoid per-batch gap lists.
