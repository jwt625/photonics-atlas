# fix_facility_sweep: batch report (2026-11-29)

Fix batch for merged `lit` component rows: D448 stated-place fab / facility backfill (owner instruction 2026-11-29: use the
named cleanroom / shared facility org, Harvard's being the Center for Nanoscale Systems), facility ids that were registered
after the rows were written, and the Part C dedup of lit:bogaerts2004 vs lit:dumon2004 (DevLog-007 D841 cross-note).
Nothing in `data/components`, the registry or any DevLog was edited.

## Files

- `components.csv`, `component_metrics.csv`: current merged rows of the 60 touched components (59 changed + 1 deleted) and
  all 330 of their metric rows, schema column order, written with the repo CSV writer (LF line endings, the same as
  `data/components/*.csv`; those files are LF, not CRLF).
- `patch.yaml`: 59 component ops (fab / facility / notes, each with `why` + locator) and 1 `delete_components` op.
- Validation on a copy (session scratchpad `fix_sweep_check/`): patch 120 changes, re-run 0 changes;
  `merge_component_staging.py <copy> --replace --dry-run`: +59 components, +326 metrics, 0 errors (2 pre-existing
  duplicate-value warnings on guo2024a / ni2025b, unrelated).
- `merge --replace` does not drop a deleted component (DevLog-007 D255 practice): before merging, remove
  `cmp_lit_bogaerts2004_wire_w500_si_etch` and its 4 metric rows (m1-m4) from `data/components` by id.

## Rule applied

- Stated place (D448, Contract v7): an acknowledgment / methods sentence saying the devices or samples were fabricated /
  processed at a place -> fab = that place's org; a named shared facility there is also `facility_org_ids`. The author list
  does not change it (D839). D634 still applies: a facility's owner is not fab when a named fabricator sits at another org.
- "Performed (in part) at", "made use of", "use of the cleanroom", "support for fabrication" -> facility only (rule 12),
  no fab. Staff / operations-team / training thanks -> nothing (D84b, D72). Program or grant lines -> nothing (D80c, D83e,
  D611).
- Explicit fab / facility rulings made after D448 (lit_78 audit, 2026-11-04) were kept; pre-D448 rulings and silent
  omissions were fixed.

## Part A

| Paper | Rows | Change | Sentence (locator) | Rule |
|---|---|---|---|---|
| desiatov2019 | 4 (edge_coupler, pulley_ring, rib_wg, y_splitter) | fab "" -> `org_harvard_university`; facility CNS kept | p.4 Acknowledgments: LN devices "were fabricated in" the CNS at Harvard | D448; wang2014d / zhang2018a (D833, D839); lit_36 ruling 2026-10-29 predates D448 |
| shamsansari2022 | 4 (ring_sample_a/b/c, ring_zcut_aux) | fab "" -> `org_harvard_university`; facility CNS kept | p.4 Acknowledgement: "Fabrication is performed at" the Harvard CNS | D448; lit_11 ruling 2026-10-29 predates D448 |

Notes sentences that said "fab empty" / "not unambiguous" were rewritten on all 8 rows.

## Part B: rows changed

Fab added from a stated place (facility already present, kept):

| Paper | Rows | Change | Locator | Audit status |
|---|---|---|---|---|
| jankowski2020 | 1 | fab `org_harvard_university;org_stanford_university` | p.6 Acknowledgments (patterning / dry etch at Harvard CNS; electrode definition / poling at SNSF) | lit_45 (2026-10-29), no fab ruling; gundavarapu2018 two-place precedent (D448) |
| oz2023 | 2 | fab `org_technion_israel_institute_of_technology` | p.19 Acknowledgment ("were fabricated at" the Technion MNFU) | lit_03 (2026-10-22), facility only |
| qiu2025 | 3 | fab `org_epfl;org_helmholtz_zentrum_dresden_rossendorf`; facilities CMi + HZDR kept | p.2 Acknowledgments (samples "were fabricated in" the EPFL CMi and HZDR) | lit_13 (2026-10-29) endorsed HZDR as facility only; qiu2026 precedent (fab EPFL + HZDR) |
| zeng2026 | 9 (all alumina and Si3N4 rows with CNS) | fab `org_harvard_university;org_mit` | p.7 Acknowledgments (alumina and Si3N4 devices "were fabricated in" the Harvard CNS and MIT.nano cleanrooms) | lit_62 (2026-11-02) endorsed fab empty before D448; sio2_ta2o5 row unchanged (not named) |

Facility ids registered after the rows were written (the row notes said "not in the registry"; D934 pattern):

| Paper | Rows | Change | Locator | Basis |
|---|---|---|---|---|
| ledezma2022 | 1 | facility `org_kavli_nanoscience_institute` | p.5 Acknowledgments (nanofabrication "was performed at" KNI) | lit_12 audit open question 1; fab Caltech unchanged |
| reniers2019 | 14 fabricated (4 design rows untouched) | facility `org_nanolab_tu_e` | p.6 Acknowledgment (use of the NanoLab@TU/e cleanroom) | D454 org round |
| ye2021 | 4 | facility `org_myfab_chalmers` | p.6 Acknowledgments (Si3N4 samples "were fabricated at" Myfab Chalmers) | lit_33 audit open question 1 |
| zhao2025 | 5 fabricated (2 design rows untouched) | facility `org_myfab_chalmers` | p.7 Acknowledgments ("performed in part at") | lit_96 audit missing-org list |
| tian2021 | 3 | facility + `org_birck_nanotechnology_center` (CMi kept) | p.11 Acknowledgments (samples fabricated in CMi and Birck) | lit_12 audit open question 1 |
| lihachev2022 | 5 (aln_actuator_single, aln_actuator_dual_apodized, sil_190ghz, sil_2p45ghz, sil_9p87ghz) | facility + `org_birck_nanotechnology_center` | p.10 Acknowledgements (chip samples fabricated in CMi and Birck) | lit_64 audit (AlN actuator and SIL rows), D431 |
| wu2023 | 1 | facility `org_kavli_nanoscience_institute` | p.3 Acknowledgments (support provided by KNI) | lit_70 audit Q5, D430; borderline facility-support wording (D80c), noted; fab stays empty |

Part C note updates (no value change): bogaerts2004 wire_w500_deep_etch and wire_w600_deep_etch (pointer to the removed
Si-only row), dumon2004 wire_500nm (bogaerts2004 restatement recorded).

Total: 15 papers, 59 components changed (fab on 23 rows, facility on 33 rows, notes on all), 1 component + 4 metrics deleted.

## Part C ruling: lit:bogaerts2004 vs lit:dumon2004

- Earlier work: lit:dumon2004 (IEEE PTL 16(5), May 2004 issue; manuscript received 2003-12-03, revised 2004-01-27).
  lit:bogaerts2004 (Opt. Express 12(8), 2004-04-19; received 2004-03-01) cites it as ref. [7], "accepted for publication".
  By print date bogaerts2004 appeared about two weeks earlier, but it is the restating paper: it cites dumon2004 for the
  wire-loss extraction and the racetrack geometry.
- Duplicate, removed: `cmp_lit_bogaerts2004_wire_w500_si_etch` m1 (2.4 dB/cm). bogaerts2004 p.5 Sec. 3.2 and the Fig. 4(b)
  label print 0.24 +/- 0.16 dB/mm for the 500 nm Si-only-etched wire; dumon2004 p.2 Table I prints 2.4 +/- 1.6 dB/cm for the
  same width, same Si-only etch, same cleaved-facet Fabry-Perot length-series method. Identical value and identical fit
  uncertainty is one measurement, not an independent one; the preceding bogaerts2004 sentence attributes the extraction to
  [7]. Values a paper reproduces from the authors' own earlier work are removed (D259 / D259a); the remaining metrics
  (width, Si thickness, BOX) are geometry only, so the component goes (D49, D259a). dumon2004 keeps its row (note updated).
  Alternative if the coordinator reads D408 strictly (D841 kept the row because the value sentence itself is uncited, as in
  D470 mangal2020 / D800 fukuda): drop the delete op and keep the cross-notes; the value would then count twice.
- Not duplicates, kept: bogaerts2004 racetrack (Q 3000, drop efficiency > 80 %): its Fig. 5 is a different spectrum
  (log-scale raw pass / drop power, p.6) from dumon2004 Fig. 6 (dB, normalized, p.3), and the drop value differs from
  dumon2004's drop insertion loss of around 3 dB (about 50 %); the geometry sentence that cites [7] was already withheld.
  bogaerts2004 deep-etch wires (30 and 6 dB/mm), W1 photonic-crystal waveguide (7.5 dB/mm), grating coupler (21 %) and
  interference taper (> 70 %) are not in dumon2004: independent, kept. All dumon2004 rows kept.
- Not changed, for the record: dumon2004 rows keep fab empty (no place named; only wafer-exposure staff thanks), while
  bogaerts2004 carries `org_imec` from its own "research environment of IMEC" sentence (D841).

## Papers checked and left unchanged

Post-D448 rulings kept:
- franken2025 (lit_86, D460 round, 2026-11-06): fab empty with CNS facility although p.8 says the LN fabrication "was
  performed in" CNS. Under the current reading of D448 this would take `org_harvard_university` on the 4 TFLN rows; owner
  / coordinator decision (not changed here).
- su2017 (lit_90, 2026-11-06, "fab: endorsed"): p.4 says all devices were fabricated at SNF and SNSF; same open point as
  franken2025 (would take `org_stanford_university`).
- hamrouni2024 (lit_298 audit, 2026-11-27): fab empty, SNF + SNSF ("Fabrication was performed at", p.7) agreed by the
  audit; same open point.
- mohanty2020 (lit_331) and ji2017 (cited there as the same-group precedent): "partially fabricated at" CUNY ASRC and CNF
  (ji2017 p.5) kept fab empty; two partial places with dual-affiliation fabricators.
- cheng2023a, yi2024b (D652): "support in device fabrication" -> facility only.
- feng2024 (lit_193): UCSB Nanofab is facility, owner not fab (D634).
- shi2013a (D545): fab + facility wait for the 2013 UW user-facility org; wang2016a (D454): WNF as stated fabricator
  waits for the WNF org. Neither org is registered yet (see below); both remain empty.
- bolk2018, dagostino2015 (D934): facility only.
- he2026, li2017a (D634): named fabricator at another org.
- gao2026 (lit_27): ANPI company cleanroom not a facility; HUST fabricators named (D634 analogue).

Facility-only wording (performed in part / made use of / support), facility already set, fab correctly empty: almeida2003,
castro2025, cai2021, du2018, dutt2018, he2019a, hoessbacher2014, hsu2023, hu2020, javid2021, kim2019a, koscica2025,
liang2017, liu2017a, liu2019b, luo2017, ma2021, miller2017, miller2019, raghunathan2025, rivoire2009, shen2016, sheng2026,
skipper2025, song2021, stanton2017, stern2018, thiel2026, tiecke2015, wang2022c, white2022, xue2021, xue2022, yang2024c,
yu2016, zhang2016, zhang2016a, zhang2019f (D802 fab empty).

Not a facility basis:
- Staff / operations-team / training thanks (D84b): huang2026 (HKUST NFF technicians), lu2017 (WNLO CMFC engineers),
  mehta2016 (MIT MTL staff), mehta2020 (ETH FIRST cleanroom staff), wen2022 and iadanza2024 (BRNC Cleanroom Operations
  Team), ferdous2011 (CNST Nanofab staff), zhang2023b (UC Davis CNM2 / Marvell staff), gallacher2018, sinclair2020, sun2022,
  zhang2017 (James Watt Nanofabrication Centre staff), lischke2019 / 2020 / 2021 (IHP cleanroom staff), nejadriahi2021 /
  2024, obrzud2021, vivien2009, he2023, xu2021d, ye2019, tossoun2018a, carpenter2020, asch2025, pruessner2016.
- KNI named beside grants / generic thanks (D83e, D611, D802): chen2012b, lee2012, suh2016, suh2018, yi2015, fang2017,
  chen2026a. lee2012's 6 row notes still say "KNI not in the registry; org round, then facility_org_ids", which D611 now
  contradicts (stale note; not edited here).
- "Cornell Center for Nanoscale Systems" (an NSF center at Cornell named for funding, not Harvard CNS): almeida2003,
  turner2006, turnerfoster2010, foster2006, foster2007. Swiss National Science Foundation "SNSF" / "SNF" and JSPS "FIRST
  Program" acronym hits are grants (arabhavi2020, brunetta2026, guo2016b, gyger2020, iadanza2024, lihachev2024, nikolai2025,
  qiu2025, quack2019, riemensberger2012, siddharth2024, hatori2014, shinobu2010). li2017b / lu2019a / lu2019b / lu2020:
  NIST CNST named only for the Nanolithography Toolbox software and a cooperative agreement; yulaev2019 likewise.
- levy2012: CNF listed among funding sources ("supported ... in part by"), not a fabrication statement.
- zhang2019g: the Marvell / CNM2 sentence covers an interposer test chip that has no row.
- li2026b: "LT devices were fabricated in the cleanroom of" Wuhan ANPI (p.20) with "we fabricated" authors at three
  universities; a company cleanroom is not a facility, and making ANPI fab would follow D448 but not D634. Left empty
  (lit_37 endorsed empty); coordinator question.
- Per-component exclusions kept: lihachev2022 ring rows (Si3N4 by EPFL authors, CMi) and sil_100ghz_pzt (PZT actuator from
  Radiant Technologies; Birck not named in its notes); lihachev2024 ring / Vernier rows and siddharth2024 no-actuator rows
  (Birck only where the Purdue actuators sit); rizzo2023, shu2022, kramnik2024, thiel2026, wang2026g foundry rows.

## Facility (and fab) orgs missing from the registry

Name as printed + locator. "Queued" = present in an unmerged `data/_staging/org_curation/batch_1x/input.csv`.

| Printed name | Role | Papers (locator) |
|---|---|---|
| Washington Nanofabrication Facility (WNF) / "Washington Nanofabrication Facility / Molecular Analysis Facility" / "University of Washington Nanofabrication Facility" | facility (wang2016a also stated fabricator, D454) | wang2016a p.9, naghdi2016 p.10, chen2015 p.13, zhong2014 p.8, wang2014c p.11, zheng2018 p.11, eid2016 p.13, chen2022c p.17, fang2021 p.21, zheng2020 p.14, xu2019b p.9, dutta2025 p.28, lim2026 p.5, adya2024 p.10 (queued) |
| University of Washington Microfabrication/Nanotechnology User Facility | fab + facility (D545) | shi2013a p.6 (queued) |
| Southampton Nanofabrication Centre (one copy prints "Nanofabricaton") | facility | bucio2017 p.11, croce2026 p.8, nedeljkovic2014 p.2, perez2017 p.8, skandalos2026 p.8 (nedeljkovic2014 queued) |
| Melbourne Centre for Nanofabrication (Victorian Node of the Australian National Fabrication Facility) | facility | frigg2019 p.9, krasnokutska2019 p.6, wang2017 p.11, wu2018 p.13 (queued) |
| Nanolab at Swinburne University of Technology | facility | krasnokutska2019 p.6 (wu2018 p.13 characterisation only) |
| MIT.nano | facility | zeng2026 p.7, he2026 p.17 |
| Nanoscience Institute (NSI) cleanroom facility at NRL; Naval Research Laboratory | facility; fab (D448) | pruessner2007 p.7 (NRL queued as a new org) |
| OSC cleanroom at the University of Arizona; University of Arizona | facility; fab | chen2023d p.7 (both queued) |
| University of Western Ontario Nanofabrication Facility; University of Western Ontario | facility; fab (post-processing) | poulsen2025 p.10 (queued) |
| University of Delaware Nanofabrication Facility (UDNF) | facility | xiao2022 p.8; isti2025 p.1 (listed with funding, borderline) |
| Texas Nanofabrication Facilities | facility | chung2019 p.7 (queued) |
| University of Minnesota Nanofabrication Center | facility | youngblood2014 p.10 (queued); zhang2017 p.7 (thanked, borderline) |
| Toronto Nanofabrication Centre (TNFC) | facility | sun2017 p.10 (queued) |
| Munster Nanofabrication Facility (MNF; printed with an umlaut) | facility | pfister2025 p.5 |
| Yale SEAS cleanroom; Yale Institute for Nanoscience and Quantum Engineering | facility | guo2016 p.5, lu2019 p.5 (YINQE queued via poot2014) |
| University of Utah shared facilities of the Micron Technology Foundation; USTAR shared facilities | facility | shen2015 p.5 |
| Bertucci Nanotechnology Laboratory, Carnegie Mellon University | facility | sun2025a p.8 |
| MESA+ Nanolab (University of Twente) | facility | bonneville2024 p.2 (queued) |
| E6NanoFab, National University of Singapore | facility (assistance, borderline) | chen2021a p.9 |
| Nanoelectronics Fabrication Facility (NFF), HKUST (pre-rename name of the Nanosystem Fabrication Facility; time-correct org or alias, D80d) | facility | yang2014 p.12 |
| Tyndall fabrication facility | facility | muthuganesan2023 p.8 |
| Micro and Nanofabrication Platform of CEA-Leti MINATEC | facility | brun2014 p.11 (fab org_cea_leti already set) |
| TIA Super Clean Room of AIST | facility | ikeda2020 p.8 (fab AIST already set) |
| NTC-UPV clean room facilities | facility | zanzi2019 p.3 (fab UPV already set) |
| UCLA Nanolab; Molecular Foundry (LBNL) | facility | chang2026 p.13 (UCLA Nanolab queued) |
| James Watt Nanofabrication Centre (University of Glasgow) | facility | wessling2022 p.9 (facet-lens chip only, no row) |
| Caltech Microanalysis Center | facility (analysis) | wu2023 p.3 |
| Radiant Technologies Inc. | fab | lihachev2022 p.10 (pzt_actuator) |

Once these are registered, the rows above need the same backfill as this batch (and wang2016a / shi2013a / pruessner2007 /
chen2023d / poulsen2025 their fab orgs).
