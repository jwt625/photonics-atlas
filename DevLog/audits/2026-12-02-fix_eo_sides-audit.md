---
title: Fresh-context audit of component fix batch fix_eo_sides (fab / facility / process_name of EO-paper side components aligned with the modulator rows; plain-word notes)
date: 2026-12-02
mode: read-only on patch.yaml and the builder's report; audit_patch.yaml applied in place to the batch (patch_component_staging.py 10 changes, second run 0 changes). merge_component_staging.py not run (disk rule; its dry run copies data/). Nothing merged, nothing in data/ or the registry edited
patch: data/_staging/components/fix_eo_sides/audit_patch.yaml (apply after patch.yaml)
---

# Audit fix_eo_sides (2026-12-02)

Scope: 181 merged side components (couplers, rings, tapers, waveguides, heaters) of EO modulator papers, ITEMS.md items
1-27 plus the later items from DevLog-021 (rakowski2026 heater, zhang2026b three rows, han2023 GC process, wang2022 GC).
Rules checked: SKILL.md rule 12, Contract v4 / v7 (fab per component, stated place, process as printed), eo-gapfill.md
binding rulings (fab sentence or first-person with all or nearly all authors at one org; a facility named as where the
device was made is fab and facility; staff thanks and Si-only foundries not fab for non-Si rows; no decision, rule,
batch or audit ids in notes).

## Batch integrity

- Pristine copy vs `data/components`: all 181 component rows and all 716 metric rows byte-identical by id (0 differences).
  `data/components` gained rows from another merge while this audit ran (9401 -> 9423 components); the batch rows are still
  identical and no new metric row belongs to a batch component. Re-check just before the merge.
- Metric rows: `data/components` holds exactly 716 metric rows for the 181 components, all in the batch, same ids, no
  extra rows. Attribute rows: 0 in `data/components` for these components; the batch file is header-only, so `--replace`
  loses nothing.
- Pristine vs patched (before audit_patch): changed fields only `fab_org_ids` 62, `process_name` 9, component `notes` 91,
  metric `notes` 208. Every change is produced by a patch.yaml op with the same value; no patch op without effect. No
  value, unit, basis, scope, condition, wavelength, locator, facility, platform or host field changed.
- All org ids in fab / facility of the batch exist in `data/registry/organizations.csv`.

## Fab / facility / process ops checked at the paper and against the modulator rows

Modulator state = `eo_mod/components.csv` after every `eo_gf_*` patch.yaml, audit_patch.yaml and coordinator_fix.yaml
(applied in that order per batch). "Same as mod" = side value equals the modulator rows' value.

| Paper (rows) | Op | Paper evidence read | Verdict |
|---|---|---|---|
| shamsansari2021 (3) | fab Harvard | p.3 acknowledgement "Device fabrication was performed at" CNS at Harvard; trench, pad, flip-chip steps p.2-3 | ok, same as mod; dfb_flipchip borderline (Q4) |
| wang2018 (1) | fab Harvard | p.5 "Device fabrication was performed at the center for nanoscale systems" | ok, same as mod |
| didier2026 (2) | fab ETH Zurich | p.9 "P.J. fabricated the modulator" (P.J. ETH, p.1); p.6 one chip, p.2 "our fabrication process"; 9 of 11 authors ETH | ok, same as mod (judgment accepted, Q4) |
| li2026aa (2) | fab HUST | p.9 "A.P. and C.S. fabricated the modulator" (both affiliation 1, HUST); SSC / SiON steps in the p.7 process | ok, same as mod |
| lotkov2024 (3) | fab FMN | p.6 "Samples were fabricated and studied at the BMSTU Nanofabrication Facility (FMN Laboratory)" | ok, same as mod |
| churaev2023 (7) | fab + CMi | p.8 "Silicon nitride substrates were fabricated in the EPFL ... (CMi)"; all rows on the Si3N4 substrate | ok, same as mod |
| taghavi2024 (1) | fab UBC | p.21 S.J., K.M.A., D.W., I.T. "built the organic Si phase shifters" (all UBC, p.1); p.12 EBL | ok, same as mod |
| li2025b (3) | fab Bristol | p.3 "we also fabricate racetrack"; all four authors Bristol (p.1) | ok, same as mod |
| xie2024 (1) | fab CityU -> NFF | p.6 Methods: all devices patterned with the stepper "(NFF, HKUST)"; CityU only in staff thanks; eo_gf_19 audit answer | ok, same as mod |
| hu2026a (3) | process PLACE | p.8 "The waveguides are fabricated using femtosecond-laser-assisted chemical mechanical polishing (PLACE)" | ok, same as mod; dfb_butt (commercial DFB butt-coupled) correctly left out |
| berman2026 (6) | fab Northwestern | p.10 S.B. "fabricated the devices"; three authors, all Northwestern; NUFAB "made use of" = facility only | ok, same as mod |
| xu2020 (3) | fab SYSU | p.10 LN fabrication by M.H., J.J., P.Y. (SYSU); p.7-8 first-person a-Si GC and heater steps; 11 of 14 SYSU | ok, same as mod |
| celik2022 (3) | fab Stanford | p.4 "We fabricate the device", p.5 "we fabricate"; p.8 work performed at SNSF / SNF | fab ok, same as mod; author count in notes wrong (correction 1) |
| he2019 (1) | fab SYSU + SCNU | p.9 silicon fabrication (SYSU authors) and bonding (M.H. SYSU, Y.R. SCNU) | ok, same as mod |
| wang2024b (8) | fab + CMi + IPHYS | p.9 "The samples were fabricated in the EPFL ... (CMi) and the ... (IPHYS) clean-room" | ok, same as mod_a / mod_b (mod_c not: Q2) |
| zhu2022 (1) | fab + CNS | p.6 "Device fabrication was performed at the Harvard University Center for Nanoscale Systems"; fabricators HyperLight | ok, same as mod |
| eltes2020 (4) | fab IBM Zurich | p.6 "F.E. designed all photonic circuits and fabricated them with support from D.C."; both affiliation 1 (p.1) | ok, same as mod; old "not mapped" note was wrong, now fixed |
| wang2022 (1 + 1 check) | gc_soi fab CUMEC; si_taper empty | Supp. p.4 "silicon circuits, including grating couplers ... patterned through a CMOS SOI foundry (CUMEC, China)" | ok (Si part; per component, D1033 ruling); taper empty as mod |
| kohli2025 (2) | fab LIGENTEC | p.10 "The SiN wafers were fabricated by Ligentec"; BTO growth by Lumiphase kept a note (eo_gf_08 ruling) | ok, same as mod and the ruling; gc_cband a-Si overlay by authors at three orgs noted |
| akazawa2026 (1) | fab U. Tokyo | p.8 "T.A. performed the III-V integration onto the Si photonic circuits" (U. Tokyo); SOI maker not stated | ok, same as mod and the taper row (Q4) |
| lee2026 (2) | fab John O'Brien lab | p.11 "fabrication was performed at the John O'Brien Nanofabrication Laboratory" | ok, same as mod |
| wang2024a (1) | fab + CMi + IPHYS | p.6 same acknowledgment sentence as wang2024b | ok, same as mod |
| kawahara2025 (1) | process AIST | p.4 "fabricated using the 300-mm Si-on-insulator process of Advanced Industrial Science and Technology" | ok, same as mod (fab AIST already set) |
| lu2020 (2) | fab Kyushu + Nissan Chemical | p.9 "S.Y. and T.K. fabricated the devices" (Yokoyama Kyushu, Kashino Nissan Chemical, p.1) | ok, same as mod |
| rakowski2026 (1) | fab GlobalFoundries | p.3 "GlobalFoundries' second-generation micro ring modulators"; all 15 authors GlobalFoundries | ok, same as mod (D1030) |
| zhang2026b (3) | fab NSTIC | p.1 "we design and fabricate ... using a BEOL CMOS foundry"; 12 of 12 authors NSTIC (11 also IME) | ok, same as mod (D1031) |
| han2023 (1) | process + "standard" | p.7 "a standard 90-nm lithography SOI process at CompoundTek Pte in a one-to-one 200-mm-wafer run" | ok, same as mod |
| tobing2026 (4) | process PHI | p.1-2 PHI flow (SiN:D passives, D2W bonding, post-bond TFLN patterning), 200 mm | ok, same as mod; fab left empty (Q1) |

## Notes rewrite (item 24)

- Read: all 91 component-note diffs and all 208 metric-note diffs at word level, plus 22 component and 19 metric notes in
  full against the old text (more than the 60 / 80 sample asked).
- Grep of the patched batch for `D` + 2-4 digits, "rule N", "Contract vN", "audit", batch ids (`lit_`, `eo_gf_`,
  `fix_`), "Block X", "pilot audit", lettered EO conventions ("convention (y)", "EO (z)"), e-mail, street and postal
  text: no hit left. Remaining `D101` / `D8812` are wafer names, `Q0` the physics symbol, "pilot line" the IHP process
  name. EO side rows outside the batch (131 of 312): 0 hits in component or metric notes.
- Meaning: every metric change deletes a parenthetical decision id or replaces it with the plain reason already implied
  ("D157:" -> "Unit rescale:", "per D82d" -> "because the stored value differs from the printed number", "D255
  figure-label exclusion" -> "a figure label prints the stored unit", "Audit re-read" -> "Second reading"); no value,
  qualifier, locator or reasoning lost. Component notes: fab sentences rewritten to the new field values with paper
  locators; old "fab empty / not mapped / not stated" wording removed on every row whose fab changed (scan of all 181
  notes: the remaining "fab empty" phrases sit on rows whose fab is empty).
- One wrong fact added: celik2022 three notes "eight of the nine authors at Stanford University (p.1)"; p.1 lists ten
  authors, nine with the Stanford affiliation (McKenna also NTT Research), Sarabalis at Flux Photonics only. The error
  comes from the eo_gf_15 audit why on the modulator row (a `why`, not a served note). Correction 1.
- Style only, not changed: 32 metric notes now read "Unit rescale: printed as 1 mm ..., stored in um: unit rescale,
  basis derived" (the phrase twice); 11 metric notes still name the EO column `eo_film_thickness_nm` in a cross-note
  (not an id; the EO notes scrub list does not cover it either). Optional coordinator clean-up.

## Builder's judgment calls

1. shamsansari2021 dfb_flipchip fab Harvard. The stated place covers the device fabrication; the flip-chip bonding into
   the etched trench is part of the described process (p.2-3, Fig. 2), so the assembly was made at CNS (D399: authors
   built the assembly -> fab on the assembled row). The note says the DFB die maker is not stated. Accept (borderline).
   The benchmark places this laser row under Harvard; if the coordinator prefers the lihachev2022 / snigirev2023 pattern
   (assembled laser rows: facility only, fab empty), drop fab on this one row.
2. didier2026 wg_lnos_1p5um fab ETH from "P.J. fabricated the modulator". The cutback waveguides are on the same chip
   ("The chip was fabricated from a commercially available wafer", p.6) and first-person "our fabrication process"
   (p.2) with 9 of 11 authors at ETH Zurich. Accept.
3. akazawa2026 mzi_mesh_4x4 fab U. Tokyo. The mesh carries the InGaAsP / Si MOS phase shifters whose III-V integration
   T.A. performed (p.8); SOI waveguide maker not stated (note says so); same as mod_a and si_hybrid_taper. Accept.
4. tobing2026 fab empty. Counted from p.1: 24 authors, 20 with NSTIC (12 of them also IME), 3 IME only, 1 NUS only;
   p.2 "fabricated using our in-house 200 mm BEOL fabrication facilities". The builder's facts are right. See Q1.

## Misses found (in batch, corrected) and outside the batch (questions)

Scan: for every EO paper, side-row fab / facility / process vs the modulator rows (eo_mod after all patches).
Per-component differences that the rules require were left alone (wang2022 / wu2025 CUMEC Si parts, kohli2025 non-SiN
rows, niels2026, hsu2024 passive ring as delivered by Intel, singer2025 photonic wire bond, lin2026a separate film
wafer, kari2025 heater with unstated depositor, hu2026a DFB butt coupling).

In the batch, corrected in audit_patch.yaml:
- cai2025 ring_2um: fab lacked CMi. p.8 Acknowledgments "The PICs were fabricated in the EPFL Center of
  MicroNanoTechnology (CMi)" -> CMi is fab and facility, as cmp_cai2025_mod_a / mod_b (eo_gf_04 coordinator fix).
- wolf2018a gc, mmi, strip_slot_converter: process_name empty; p.4 "fabricated in a standard 248 nm deep ultra-violet
  (DUV) optical lithography process at A*Star IME"; these are IME-made Si parts -> same process_name as the three
  modulator rows (eo_gf_21 audit).
- song2026 gc, rx_mrr_filter: process_name empty; p.1 "photonic IC in a 65nm SiPh process", p.3 Fig. 23.1.6 "65nm SOI
  SiPh" -> same process_name as mod_a (eo_gf_10); fab stays empty.

Outside the batch (not patchable here): Q2 / Q3.

## Counts per op

| Op | Count | ok | imprecise | wrong |
|---|---|---|---|---|
| fab_org_ids | 62 | 62 (borderline: shamsansari2021 dfb_flipchip, kohli2025 gc_cband) | 0 | 0 |
| process_name | 9 | 9 | 0 | 0 |
| component notes | 91 | 88 | 3 (celik2022 author count) | 0 |
| metric notes | 208 | 208 (32 with a doubled "unit rescale", style) | 0 | 0 |
| misses in batch rows | 6 rows | | | corrected |

## Corrections (audit_patch.yaml, 9 component ops, 10 field changes)

1. celik2022 dc_5050, gc_780, ring_r120um: notes "nine of the ten authors list Stanford University (p.1; one at Flux
   Photonics, one also at NTT Research)".
2. cai2025 ring_2um: fab `org_epfl;org_center_of_micronanotechnology`, note rewritten (stated place, p.8).
3. wolf2018a gc, mmi, strip_slot_converter: process_name "standard 248 nm DUV optical lithography process at A*Star IME".
4. song2026 gc, rx_mrr_filter: process_name "65nm SOI SiPh (photonic IC of a 3D-stacked 7nm EIC / 65nm PIC)".

Replay order: patch.yaml then audit_patch.yaml (re-running patch.yaml alone would revert the celik2022 and cai2025 notes;
the pair is stable). Patch run on the batch: 10 changes, second run 0 changes.

## Coordinator questions

1. tobing2026 fab. "our in-house 200 mm BEOL fabrication facilities" with 20 of 24 authors at NSTIC, the same team and
   line as zhang2026b (fab NSTIC, D1031). Between the D1029 precedents (huang2026 6 of 7 set; chiang2025 6 of 8 empty),
   and "in-house" could also read as A*STAR IME (15 of 24 list IME). Recommended: set `org_nstic` on mod_a and the four
   side rows together (consistency with zhang2026b, same first-person statement); if not, keep all five empty. Do not
   change the side rows alone.
2. wang2024b mod_c (eo_mod, ring with gold electrodes, EO tuning) has fab and facility empty while mod_a / mod_b and the
   eight side rows carry EPFL + CMi + IPHYS from the same p.9 sentence ("The samples were fabricated in ..."). Recommended:
   eo_gf_24 coordinator fix setting the same fab / facility on mod_c.
3. Side rows outside this batch that miss the modulator value. Recommended: copy into this batch (or a small follow-up)
   and patch: cai2025 edge_coupler, taper_sin_lt (fab + CMi, p.8, same as correction 2); kari2025 gc (process
   "Luxtelligence open-source PDK"; fab Luxtelligence already set, "Samples fabricated at Luxtelligence with their PDK",
   p.4). Wording-only differences for the benchmark tooltip (choose one string per paper): gupta2023 three rows "HHI
   generic InP foundry (JePPIX MPW)" vs mod "HHI generic InP foundry platform"; larocque2024 "runs" vs "run"; li2026b
   gc "imec ISIPP50G" vs "imec ISIPP50G PDK"; wu2022 ssc_sion empty vs PLACE (check whether the SiON SSC belongs to the
   PLACE step before setting).
4. Judgment calls 1-3 above: recommended accept as patched.
5. Fab form for stated places differs between papers by ruling: shamsansari2021 / wang2018 fab = Harvard University
   (D1018), while zhu2022, lotkov2024, lee2026, xie2024, wang2024a/b, churaev2023 put the facility org itself in fab
   (D1017 "facility as both fab and facility"). Each side row matches its own modulator rows, so nothing is patched; a
   one-line ruling on which form the benchmark should see would settle later batches.
6. Before the merge: re-confirm the 181 rows still equal `data/components` (other merges ran during this audit) and run
   `merge_component_staging.py fix_eo_sides --replace --dry-run` when disk allows.

## Registry gaps and missing orgs

None. All org ids used exist; no new parameter needed.
