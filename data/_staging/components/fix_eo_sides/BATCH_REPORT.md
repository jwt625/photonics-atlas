# fix_eo_sides: batch report (2026-12-02)

Fix batch for side components (couplers, tapers, rings, waveguides, heaters) of EO modulator papers that are already merged
in `data/components`: fab / facility / `process_name` aligned with the modulator rows of the same papers (eo_mod after the
`eo_gf_*` patch.yaml, audit_patch.yaml and coordinator_fix.yaml), and plain-word rewrites of every EO side-row note that
carried a decision, rule, contract or audit reference (item 24). Every item was checked at the paper
(`references/eo/<paper_id>/text.md`, figure render for khalil2026). Nothing in `data/`, the registry or any DevLog was edited.

## Files

- `components.csv` (181 rows), `component_metrics.csv` (716 rows, all metric rows of those components),
  `component_attributes.csv` (header only: none of the 181 components has attribute rows in `data/components`). Copied from
  `data/components` with the repo CSV writer; pristine copies in the session scratchpad `fix_eo_sides_orig/`.
- `patch.yaml`: 102 component ops, 208 metric ops; every op has a `why` with a page locator.
- Patch run: 370 changes (62 `fab_org_ids`, 9 `process_name`, 91 component notes, 208 metric notes; no value, unit, basis,
  scope, condition or facility field changed); second run 0 changes.
- `merge_component_staging.py --replace --dry-run` was NOT run: its dry run copies all of `data/` into a temp directory
  (`shutil.copytree(ROOT / "data", ...)`), which the disk rule forbids. Run it before the merge.
- Merge note: `--replace` replaces all three tables for the 181 ids; their attribute set is empty in `data/components` too,
  so nothing is lost.

## Items applied

| # | paper | components | change | evidence |
|---|---|---|---|---|
| 1 | shamsansari2021 | dfb_flipchip, dfb_tfln_butt, output_facet | fab `org_harvard_university` (facility CNS kept) | p.3 acknowledgments: "Device fabrication was performed at" Harvard CNS |
| 2 | wang2018 | facet_coupling | fab `org_harvard_university` | p.5: "Device fabrication was performed at" CNS |
| 3 | didier2026 | tops, wg_lnos_1p5um | fab `org_eth_zurich` | p.9 contributions "P.J. fabricated the modulator" (ETH); p.2 "our fabrication process"; p.6 one chip process |
| 4 | li2026aa | ssc, adiabatic_splitter | fab `org_huazhong_university_of_science_and_technology` | p.9 "A.P. and C.S. fabricated the modulator" (both HUST); SSC / SiON steps in the p.7 process |
| 5 | lotkov2024 | facet_sm15, photonic_plasmonic_junction, sin_wg_tm | fab `org_fmn_laboratory` (facility kept) | p.6 "Samples were fabricated and studied at the BMSTU Nanofabrication Facility (FMN Laboratory)" |
| 6 | churaev2023 | all 7 side rows | fab + `org_center_of_micronanotechnology` (EPFL, IBM Research Zurich kept) | p.8 "Silicon nitride substrates were fabricated in the EPFL ... (CMi)" |
| 7 | taghavi2024 | strip_to_fls_converter | fab `org_university_of_british_columbia` | p.21 "S.J., K.M.A., D.W., and I.T. built the organic Si phase shifters" (all UBC); p.12 EBL patterning |
| 8 | li2025b | gc_focusing, racetrack, y_splitter | fab `org_university_of_bristol` | p.3 "we also fabricate racetrack ..."; all four authors at Bristol (p.1) |
| 9 | xie2024 | adddrop_ring | fab CityU -> `org_nanosystem_fabrication_facility` (facility kept) | p.6 Methods: all devices patterned with the stepper "(NFF, HKUST)"; CityU only in staff thanks (p.6) |
| 10 | hu2026a | mmi_1x2, mmi_tree_1x8, ssc_sion (not dfb_butt) | `process_name` "femtosecond-laser-assisted chemical mechanical polishing (PLACE)" | p.8 "The waveguides are fabricated using ... (PLACE)" |
| 11 | berman2026 | 6 side rows | fab `org_northwestern_university`; NUFAB stays facility only | p.10 S.B. "fabricated the devices", all authors Northwestern; "made use of the NUFAB facility" is use, not place of fabrication |
| 12 | xu2020 | gc_asi_ln, tops_bias, wg_ln_single_mode | fab `org_sun_yat_sen_university` | p.10 LN fabricators at SYSU; p.7-8 first-person a-Si GC and heater steps |
| 14 | celik2022 | dc_5050, gc_780, ring_r120um | fab `org_stanford_university` | p.4 "We fabricate the device"; p.5 "we fabricate" (8 of 9 authors Stanford) |
| 15 | he2019 | vac_si_ln | fab `org_sun_yat_sen_university;org_south_china_normal_university` | p.9 contributions: LN / Si fabrication (SYSU) and bonding (SYSU + SCNU) |
| 16 | wang2024b | 8 side rows | fab `org_epfl;org_center_of_micronanotechnology;org_epfl_institute_of_physics_cleanroom` | p.9 "The samples were fabricated in the EPFL ... (CMi) and the ... (IPHYS) clean-room" |
| 17 | zhu2022 | lensed_fiber_facet | fab `org_hyperlight;org_center_for_nanoscale_systems` | p.6 "Device fabrication was performed at the Harvard University Center for Nanoscale Systems" |
| 18 | eltes2020 | wg_si_bto, wg_si_ref, wg_sin_bto, wg_sin_ref | fab `org_ibm_research_zurich` | p.6 "F.E. designed all photonic circuits and fabricated them with support from D.C." (both IBM Research - Zurich by p.1 superscripts; the old note's "not mapped" was wrong) |
| 19 | wang2022 | gc_soi | fab `org_chongqing_united_microelectronics_center`; process_name stays empty (none printed) | p.4 Supp.: silicon circuits incl. grating couplers "patterned through a CMOS SOI foundry (CUMEC, China)" |
| 19 | wang2022 | si_taper_tfln (check) | fab stays empty; note says why | CUMEC made only the Si side (p.4 Supp.); TFLN bonding / later steps have no sentence naming an org (as the modulator rows) |
| 20 | kohli2025 | gc_cband, vdc_sin_bto_cband | fab `org_ligentec` | p.10 "The SiN wafers were fabricated by Ligentec"; bto_waveguide_cband and both ppc rows untouched |
| 21 | tobing2026 | 4 side rows | `process_name` = modulator wording ("PHI (...), 200 mm") | p.1 Sec. 2 PHI flow (SiN passives, D2W bonding, post-bond TFLN), p.2 Sec. 2.3 |
| 22 | akazawa2026 | mzi_mesh_4x4 | fab `org_the_university_of_tokyo` | p.8 "T.A. performed the III-V integration onto the Si photonic circuits" |
| 23 | lee2026 | wg_nonsuspended_4um, wg_suspended_4um | fab `org_john_obrien_nanofabrication_laboratory` | p.11 "Device fabrication was performed at the John O'Brien Nanofabrication Laboratory" |
| 25 | wang2024a | lensed_fiber_facet | fab + CMi + IPHYS cleanroom | p.6 "The samples were fabricated in the EPFL ... (CMi) and the ... (IPHYS) cleanroom" |
| 26 | kawahara2025 | tin_heater | `process_name` "AIST 300-mm Si-on-insulator process" | p.4 Sec. 4.A "fabricated using the 300-mm Si-on-insulator process of Advanced Industrial Science and Technology" |
| 27 | lu2020 | edge_lensed_fiber, y_junctions | fab `org_kyushu_university;org_nissan_chemical` | p.9 "S.Y. and T.K. fabricated the devices" (Kyushu; Nissan Chemical) |
| 29 | rakowski2026 | nisi_heater | fab `org_globalfoundries` | p.3 "We have demonstrated GlobalFoundries' second-generation micro ring modulators"; all 15 authors GlobalFoundries |
| 30 | zhang2026b | microring, mmi, ridge_wg_1um | fab `org_nstic` | p.1 "we design and fabricate ... TFLN devices directly on 8-inch TFLNoI wafers using a BEOL CMOS foundry"; all 12 authors NSTIC |
| 31 | han2023 | gc_cband | `process_name` "standard 90 nm lithography SOI process, one-to-one 200 mm wafer run" (word "standard" added, as the modulator rows) | p.7 "using a standard 90-nm lithography SOI process at CompoundTek Pte in a one-to-one 200-mm-wafer run" |

The fab / facility sentences in each touched row's notes were rewritten to match (old "fab empty / not stated / authors at
several orgs" wording removed).

## Item 24: plain-word notes

All 306 EO side rows (`source_id eo:*`, no `_mod_`) were scanned (notes, label, process_name, tags; metric notes and
conditions; attribute notes). Hits in 30 further component notes and 208 metric notes across 78 papers, besides the item
rows above, were rewritten: decision ids (most often unit-rescale, cross-note, Q-to-loss, origin-not-stated, design-value
rulings), "rule N", "Contract v7", "audit ..." / "Block B" / "audit miss" / "after the pilot audit", "ext audit Q1" were
removed or replaced by the plain statement already in the sentence (e.g. "D157: printed as 1 mm" -> "Unit rescale: printed
as 1 mm"; "basis derived per D82d" -> "basis derived because the stored value differs from the printed number"; "entered with
the D73 parameters" -> "entered as kappa_intrinsic_mhz and mode_splitting_ghz"). Facts, values and locators unchanged.
Kept as not ids: wafer / device names `D8812`, `D101_*`, "D101 photonic wafer", the physics symbol `Q0`, EO row id
`hillier2025-1mm-q1`. No EO lettered conventions were found in side rows. After the patch no decision / audit reference
remains in any note of the batch (checked by regex). The `why` of each plain-word op names the removed references.

## Items not applied

- 13 khalil2026 racetrack m1 (q_intrinsic measured -> author_estimate): dropped by the coordinator (eo_gf_20 audit: the
  Fig. 3(d) label prints Qi as the authors' result and the about 30 dB dip fixes near-critical coupling). Not patched; only
  the item-24 note rewrites of the component (fab sentence) and of m2 were applied.
- 28 lee2020a: no merged side rows in `data/components` (only `cmp_lee2020a_mod_a/_b`); nothing to do.

## Judgment calls

- shamsansari2021 dfb_flipchip (laser.heterogeneous): fab Harvard covers the trench, pad and flip-chip bonding performed at
  CNS (p.3); the DFB die maker is not stated, and the note says so. Alternative: leave this laser row empty.
- didier2026 wg_lnos_1p5um: "P.J. fabricated the modulator" extended to the cutback waveguides of the same chip process
  (p.6 Methods, p.2 "our fabrication process").
- akazawa2026 mzi_mesh_4x4: fab U. Tokyo from the III-V integration sentence; the maker of the 300 mm SOI waveguides is not
  stated (note says so), the same as on the taper and modulator rows.
- he2019: silicon fabricator "L.L." is ambiguous between two authors (one SYSU, one SCNU); SCNU is fab in any case via the
  bonding author.

## Open questions

1. tobing2026 (same NSTIC / A*STAR IME team as zhang2026b): its four side rows and the modulator row keep fab empty although
   p.2 Sec. 2.3 says "fabricated using our in-house 200 mm BEOL fabrication facilities". Unlike zhang2026b, not all
   authors are at NSTIC (p.1: three only at A*STAR IME, one only at NUS), so the in-house line's org is not unambiguous;
   recommendation: keep empty unless the coordinator rules that the NSTIC / IME majority suffices.
2. han2023 gc_cband: fab `org_compoundtek` already set; only process_name changed.

## Registry gaps and missing orgs

None. Every org id used exists in `data/registry/organizations.csv`; no new parameter needed.
