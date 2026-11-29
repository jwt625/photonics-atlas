---
title: Fresh-context audit of component fix batch fix_facility_sweep (D448 stated-place fab / facility backfill, facility ids registered late, bogaerts2004 vs dumon2004 dedup)
date: 2026-11-29
mode: read-only audit subagent; patch validated on scratchpad copies of the batch (patch_component_staging.py 120 changes, re-apply 0 changes; merge_component_staging.py --replace --dry-run "+59 components, +326 metrics; errors 0", only the pre-existing WARNs on merged rows cmp_lit_guo2024a_exc02-m11 and cmp_lit_ni2025b_pimmwc-m18; patch.yaml then audit_patch.yaml on a second copy 120 + 6 changes, dry-run errors 0). patch.yaml, components.csv, component_metrics.csv not modified, nothing merged
patch: data/_staging/components/fix_facility_sweep/patch.yaml
---

# Audit fix_facility_sweep (2026-11-29)

Owner instruction 2026-11-29: use the named cleanroom / shared facility org (Harvard: Center for Nanoscale Systems) as
`facility_org_ids`, and the fab org a stated place implies, on rows that lack them. Rules checked: skill rule 12; Contract
v4 (D80b, D80c, D80d, D84b); Contract v7 stated place (D448, D470; D833 / D839 precedents); D634 (owner not fab when a
named fabricator sits elsewhere); D259 / D259a / D408 for Part C.

## Batch integrity

- Staged `components.csv` (60 rows) and `component_metrics.csv` (330 rows) are byte-for-byte the merged rows of
  `data/components` (0 differences by id).
- Patch effect on the copy: 59 notes, 23 `fab_org_ids`, 33 `facility_org_ids`, 1 component + 4 metrics deleted; no other
  field touched. 0 changed rows have `row_kind` other than `fabricated` (reniers2019 4 and zhao2025 2 design rows
  untouched).
- All org ids in the patch exist in `organizations.csv`: Birck, CNS, CMi, KNI, MNFU Technion, Myfab Chalmers, NanoLab@TU/e
  are `facility` with the correct parent; Harvard, MIT, EPFL, Stanford, Technion, HZDR, IMEC, Purdue, Chalmers are the
  right institutions. Time check: KNI founded 2003, all papers 2019-2026; no successor / predecessor mix-up (D80d).
- The deleted id is referenced nowhere else in `data/` or `config/` (no host_device_ids, showcase or exclude entry).

## Per-paper findings

| Paper | Op | Locator checked | Verdict |
|---|---|---|---|
| desiatov2019 (4) | fab Harvard | p.4 Acknowledgments: LN devices "were fabricated in" CNS at Harvard | ok (D448; D839 lists these 8 rows; lit_36 ruling 2026-10-29 predates D448) |
| shamsansari2022 (4) | fab Harvard | p.4 Acknowledgement: "Fabrication is performed at" Harvard CNS | ok (same; lit_11 predates D448) |
| jankowski2020 (1) | fab Harvard + Stanford | p.6 Acknowledgments: patterning / etch at CNS, poling at SNSF | ok (two stated places, gundavarapu2018 / D448; no named fabricator, so D634 does not apply) |
| oz2023 (2) | fab Technion | p.19 Acknowledgment: devices "were fabricated at" the MNFU | ok (MoS2 growth is a material step, already a note) |
| qiu2025 (3) | fab EPFL + HZDR | p.2 Acknowledgments: samples "were fabricated in" CMi and HZDR; Er implantation at HZDR (p.2) | fab ok (qiu2026 precedent, D83c). Imprecise, unchanged field: HZDR kept also as facility; see correction 1 |
| zeng2026 (9) | fab Harvard + MIT | p.7 Acknowledgments: alumina and Si3N4 devices "were fabricated in" the CNS and MIT.nano cleanrooms | ok; sio2_ta2o5 row correctly untouched (not named); MIT.nano confirmed absent from registry and aliases |
| ledezma2022 (1) | facility KNI | p.5 Acknowledgments: nanofabrication "was performed at" KNI | ok (fab Caltech unchanged) |
| reniers2019 (14) | facility NanoLab@TU/e | p.6 Acknowledgment: use of the Nanolab@TU/e cleanroom facilities | ok ("made use of"); 4 design rows untouched |
| ye2021 (4) | facility Myfab | p.6 Acknowledgments: Si3N4 samples "were fabricated at" Myfab Chalmers | ok (fab Chalmers already set) |
| zhao2025 (5) | facility Myfab | p.7 Acknowledgments: "performed in part at" Myfab Chalmers | ok; 2 design rows untouched |
| tian2021 (3) | facility + Birck | p.11 Acknowledgments: samples fabricated in CMi and Birck | ok (fab EPFL + Purdue unchanged) |
| lihachev2022 (5) | facility + Birck | p.10 Acknowledgements: chip samples fabricated in CMi and Birck; contributions p.10 (AlN actuators by a Purdue author) | ok; matches the lit_64 audit request (AlN actuator and SIL rows); ring rows (EPFL Si3N4) and the PZT pair excluded per component (D515) |
| wu2023 (1) | facility KNI | p.3 Acknowledgments: support provided by KNI, own sentence, separate from the DARPA funding line | ok, borderline (D80c "thanked for supporting"; D430 org round listed KNI for this row). Contrast suh2018 / yang2018a (KNI only beside grants or bare thanks, D611 / D802) |
| bogaerts2004 (2 notes, 1 delete) | Part C | below | ok |
| dumon2004 (1 note) | Part C | p.2 Table I | ok |

Notes: rewritten consistently on all 59 rows; stale "not in the registry" / "fab empty" phrases removed where the field
changed (scan of all patched notes; remaining hits are true statements: OEM Group, Plasma-Therm, MIT.nano, Caltech
Microanalysis Center). Quotes are a few words; no addresses.

### Part C: bogaerts2004 vs dumon2004

- dumon2004 p.2 Table I (image read): 500 nm, 2.4 +/- 1.6 dB/cm; method p.2: cleaved-facet Fabry-Perot cavities, wire
  lengths up to 1 mm, slope of cavity loss vs length. Manuscript received 2003-12-03.
- bogaerts2004 p.5 (render read): Fig. 4(b) label 0.24 +/- 0.16 dB/mm for the 500 nm Si-only-etched wire, wire lengths
  10 um - 1 mm; the sentence that introduces Fig. 4(b) ends "extract the propagation losses of the wires [7]" (ref. 7 =
  dumon2004, "accepted for publication"); next paragraph "we now measure 0.24dB/mm" (uncited). Received 2004-03-01.
- The same paragraph's 0.74 dB/mm (450 nm) and 3.4 dB/mm (400 nm) cite [7, 4] and equal Table I's 7.4 and 33.8 dB/cm:
  bogaerts2004 is restating the dumon2004 wire-loss table. Identical value and identical fit uncertainty, same process,
  same method: one measurement, reproduced. Fig. 4(b) is attributed to [7] through the sentence that presents it, so this
  is not the D408 case (value with no attribution). Delete endorsed (D259 / D259a; remaining m2-m4 are geometry only,
  D49). D841 kept the row expressly with cross-notes "for a later dedup"; this batch is that dedup.
- Racetrack kept, endorsed: bogaerts2004 Fig. 5 (p.6) drop peaks read near 1507, 1521, 1535, 1551, 1566, 1581 nm;
  dumon2004 Fig. 6(a) (p.3) resonances near 1501, 1516, 1530, 1543, 1557, 1572 nm. Different resonance comb, log-scale raw
  vs normalized dB, and > 80 % drop vs about 3 dB drop insertion loss: a different measurement (possibly another device of
  the same design). Both print Q "over 3000"; noted, not a duplicate by value + data.
- Deep-etch wires, W1 PhC, grating coupler, interference taper: not in dumon2004, kept. dumon2004 fab empty unchanged.

## Counts per op

| Op | Count | ok | imprecise | wrong |
|---|---|---|---|---|
| fab_org_ids | 23 | 23 | 0 | 0 |
| facility_org_ids | 33 | 33 (1 borderline: wu2023) | 0 | 0 |
| notes | 59 | 56 | 3 (qiu2025: "HZDR also kept as facility") | 0 |
| delete_components (+4 metrics) | 1 | 1 | 0 | 0 |

Correction (audit_patch.yaml, 3 ops, 6 field changes):

1. qiu2025 3 rows: `facility_org_ids` CMi + HZDR -> CMi only; notes rewritten. The acknowledgment names HZDR, the
   institute (registry `research_institute`), not a shared facility of it; once HZDR is fab, the facility entry is the
   owner-as-facility case (Contract v4) and duplicates the fab role. qiu2026 carries HZDR as fab only. The lit_13 endorsement
   rested on fab being empty. Replay order: patch.yaml then audit_patch.yaml (re-running patch.yaml alone flips the 3 notes
   back; the pair is stable).

## Spot-check of papers left unchanged (5)

| Paper | Text | Rows | Verdict |
|---|---|---|---|
| franken2025 | p.8 "Lithium niobate fabrication was performed in" CNS | 4 TFLN rows fab empty, facility CNS | Kept per lit_86 (D460, 2026-11-06); under D448 / D839 this is a stated place -> Harvard. Q2 |
| su2017 | p.4 "All devices were fabricated at" SNF and SNSF | fab empty, facilities SNF + SNSF | Kept per lit_90 ("no named fabricator"); stated place -> Stanford under D448. Q2 |
| hamrouni2024 | p.7 "Fabrication was performed at" SNF, SNSF | fab empty | Kept per lit_298 (multi-org "We fabricate"); D839 says the author list does not change a stated place. Q2 |
| li2026b | p.20 LT devices "were fabricated in the cleanroom of" Wuhan ANPI; HUST Advanced Micro-Nano Fabrication Center "for facility support" | 6 rows fab / facility empty | Batch left for the coordinator; lit_37 (2026-10-29) predates D448. Q3. HUST center still unregistered (lit_37 Q2) |
| cheng2023a | p.7 Acknowledgment: WNLO facility thanked "for the support in device fabrication" | facility set, fab empty | ok (rule 12 "support for the fabrication", no stated place, D652) |

## Misses

Scan of every cached `lit` text for the 55 registered `facility` orgs (names and aliases) on papers whose fabricated rows
lack that id (504 raw hits; 427 are "IEEE Xplore" / author-name false positives; the rest read in context), plus a scan of
all rows with a facility but no fab for stated-place sentences. No missed op on a registered org beyond the batch's
coordinator list. Report completeness gaps (missing-org table in BATCH_REPORT.md):

- zamek2011 p.9: "The fabrication was performed at" UCSB Nanofab and UCSD Nano3. UCSB facility set, fab UCSD (first-person,
  all authors UCSD: D634, owner UCSB not fab). UCSD Nano3 is missing from the registry (lit_197 audit, 2026-11-18; D634
  alias candidate for SDNI, but D80d argues for a time-correct org). Not in the batch's table.
- geng2014 (2 rows): p.6 acknowledgment thanks the Nanoelectronics Fabrication Facility of HKUST "for the technical support":
  facility (D80c borderline, the same reading as yang2014 and xue2022), same pre-rename NFF question as yang2014. Not in
  the table.
- li2026b: HUST Advanced Micro-Nano Fabrication Center (facility support, p.20) and zhang2019 MIT Materials Research
  Laboratory (lit_37 audit Q2) are still unregistered; not in the table.
- snigirev2023 / lihachev2024 SIL and ECL assembly rows: facility CMi (+ BRNC / Birck) with fab empty, the same pattern as
  the lihachev2022 SIL rows this batch touches (assembled rows, D399 / D450). Consistent; noted only.
- Checked and correctly excluded: KNMF / SNSF / SNF hits are grants; BRNC, CMFC, AEMD, Nano3, NFF-CWB, FIRST and Marvell /
  CNM2 hits are staff thanks (D84b); ASRC, Birck, MTL, KNI, AIM TAP hits in other papers are affiliations or bios;
  oh2023 "performed in part at" CNS already set.

## Coordinator questions

1. qiu2025 HZDR facility. Recommended: accept audit_patch.yaml (HZDR fab only, as qiu2026). Alternative: keep HZDR in both
   fields as the place of the implantation (then qiu2026 should get it too).
2. franken2025 (4 TFLN rows -> Harvard), su2017 (1 -> Stanford), hamrouni2024 (1 -> Stanford). Their post-D448 audits kept
   fab empty for first-person / named-fabricator reasons that D839 (same day) no longer accepts for stated places.
   Recommended: apply D448 in a follow-up op set (6 rows, fab only; facilities already set), for consistency with
   desiatov2019 / shamsansari2022 in this batch. The franken2025 dual-gain ECL is an assembly (D399): CNS facility kept,
   fab only if the coordinator reads the LN sentence as covering it (recommend TFLN component rows only: waveguide, phase
   shifter, Vernier rings).
3. li2026b Wuhan ANPI. "Devices were fabricated in the cleanroom of" a company with a first-person multi-org "We therefore
   fabricated" and no named fabricator: the desiatov2019 pattern, so D448 gives fab `org_wuhan_anpi_optoelectronics` (name
   match to "Wuhan ANPI Corporation" to confirm in the org round), no facility (company cleanroom, D404). gao2026 differs
   (contributions name HUST fabricators, D634). Recommended: fab ANPI on the 6 rows after the name match is confirmed.
4. Missing-org table. Recommended: add UCSD Nano3 (zamek2011), HKUST NFF pre-rename (geng2014 beside yang2014), HUST
   Advanced Micro-Nano Fabrication Center (li2026b), MIT MRL (zhang2019) to the next org round, each with the time-correct
   reading of D80d.
5. Part C. Recommended: accept the delete; the D841 cross-notes already anticipated it, and the [7, 4] citations on the
   neighbouring 450 / 400 nm values show bogaerts2004 restating the dumon2004 table. Remember the by-id removal from
   `data/components` before merging (D255 practice).
