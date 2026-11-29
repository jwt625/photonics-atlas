---
title: Fresh-context audit of component fix batch fix_facility_sweep3 (third pass of the owner facility instruction; round-7 / batch_18 orgs set as fab / facility)
date: 2026-11-29
mode: read-only audit subagent; the batch's components.csv, component_metrics.csv, patch.yaml, BATCH_REPORT.md not modified, nothing merged. Validation on a scratchpad copy (data/ + config/ + scripts/ + src/, cache/ror linked; session scratchpad sweep3_audit/repo), see Validation
patch: data/_staging/components/fix_facility_sweep3/audit_patch.yaml
---

# Audit fix_facility_sweep3 (2026-11-29)

Owner instruction 2026-11-29 ("add the missing orgs"; "find name of harvard cleanroom etc. and use that"). Rules checked:
skill rule 12 and Contract v7 bullets; Contract v4 D80b / D80c / D80d / D84a / D84b; D83d / D398 (MPW access = fab next to
the foundry), D440 / D419 (foundry + post-processing authors), D448 / D839 (stated place), D399 / D450 (assemblies), D515 /
D463 (fab per component), D545 (LioniX BV time-correct), D634 (named fabricator elsewhere), D802 (bare thanks).

## Batch integrity

- 512 component ops on 136 papers, all `row_kind` fabricated; fields only `fab_org_ids` (318 changed), `facility_org_ids`
  (171 changed), `notes` (509; 44 ops notes only). Metrics: the staged 3460 metric rows are byte-identical to the merged rows;
  no metric op. Every org id used exists in `data/registry/organizations.csv` (0 unknown). The only removal is spencer2014
  `org_lionix_international` -> `org_lionix` (4 rows).
- Of the 318 fab changes, 119 rows had a non-empty fab before (25 papers); all of them only append an org, except spencer2014.
- **Stale base (imprecise, corrected).** The gf back-fill wave 1 (D851, gf_01-gf_08) was merged while this batch was being
  built. (a) The staged copy lags the merged tables on 4 components (clemmen2009 si_wire, fan2021 ta2o5_channel_wg, gao2026 psr,
  isti2025 bto_ridge_wg: notes) and lacks 13 merged metric rows (clemmen2009 m5-m7, fan2020 covega_gain_chip m4, fan2021 m6-m8,
  gao2026 m8-m12, isti2025 m8): a plain `merge --replace` of the staged files would delete those 13 metrics. (b) For 25 ops the
  `notes` value was written from the pre-back-fill text, so it reverts D851 sentences ("entered as pull_in_voltage_v (D851)",
  "hole_diameter_nm m3 (D851 back-fill)", etc.) to the old "no registry parameter" wording; 21 of these rows are already
  refreshed in the staged copy, so the coordinator's `notes3way.py` (base = the staged copy) would keep the batch's text and
  undo the back-fill. Correction 1 below.
- Notes otherwise change only the org sentences (sentence-level diff of all 509 notes against the 681d661 and the current
  merged text; the remaining non-org differences are split artifacts of the same org sentences). Quotes are a few words; no
  addresses or e-mail (grep).

## Locators checked

Every fab op on a row whose fab was non-empty before, every fab op on a foundry / MPW / company org, and every facility op were
opened at the locator in `references/<id>/text.md` (sentence read). Own-org fab and note-only papers: all but six read as well
(stratified sample far above 40; the six unread are note-only rewrites whose stated org has no role: anelli2024, mehta2026,
sato2008, gradkowski2023 link row, hakobyan2025, waldhausl1997, checked against the batch's locators only).

### MPW access providers (ePIXfab, ePIXnet, OpSIS): 101 fab rows, ok

| Paper | Sentence (locator) | Verdict |
|---|---|---|
| abdulla2011 | p.4 Sec. 3.1 "by the silicon photonics platform ePIXfab" | ok; sibling 60 um row missed (correction 2) |
| acoleyen2012 | p.7 Sec. 4 "at imec through ePIXfab" | ok |
| agazzi2010 | p.4 Sec. 2.2 "multi-user run of the epixfab CMOS line" | ok (facet row note only, D674) |
| bogaerts2011 | p.11 Ack. "the ePIXfab MPW and the imec pilot line for the fabrication" | ok |
| bogaerts2010 | p.10 Ack. "ePIXfab for the support in design and fabrication" + "IMEC p-line for the processing" | ok |
| cabezon2012 | p.1 "fabricated on the standard SOI technology of ePIXfab"; p.5 Ack. MPW services | ok |
| clemmen2009 | p.5 Sec. 3 "fabricated by the ePIXfab at IMEC" | ok |
| dasmahapatra2014 | p.3 Sec. III-A "by the ePIXfab foundry"; p.9 Ack. | ok |
| pathak2012a | p.7 Ack. "fabricated through ePIXfab" | ok (imec not named, not added) |
| pitris2018 | p.4 "imec-ePIXfab silicon photonics passives technology" | ok |
| romerogarcia2014 | p.6 Sec. III-A "within the ePIXfab Network in the ... IMEC CMOS pilot line" | ok |
| teng2009 | p.7 Ack. "done by CEA-LETI through ePIXfab" | ok |
| wang2013, zhang2015a | p.3 "accessed through the ePIXfab foundry service"; p.4 "at IMEC ... accessed via ePIXfab" | ok |
| lindenmann2012 | p.11 Ack. "waveguides were fabricated by ... ePIXfab" | ok |
| laere2007a | p.3 Sec. IV-A "fabricated through the ePIXnet Nanostructuring Platform" | ok (not the ePIXnet NoE funding line, p.1) |
| aflatouni2015 | p.11 Ack. "OpSIS foundry for the fabrication of the chips"; IME p.9 | ok |
| harris2017 | p.7 "in the Optoelectronic Systems Integration in Silicon foundry" | ok |
| ma2013 / zhang2014b | p.5 "IME/A*STAR through an OpSIS multi-project-wafer run"; p.5 "MPW run offered by the OpSIS foundry" | ok |
| shi2013 | p.10 Sec. 6 "fabricated by BAE Systems via the OpSIS foundry service"; p.18 Ack. | ok |

### Foundries and companies (BAE, LioniX, VTT, AEPONYX, vendors): 101 fab rows

| Paper | Sentence (locator) | Verdict |
|---|---|---|
| guan2014b (5) | p.4 "fabricated in BAE Systems CMOS foundry and Microlab/Marvell Nanolab facilities" | ok (D667) |
| ahn2007 (12) | p.6 Ack. two BAE Systems staff "for support of the CMP process"; all authors MIT; process passive (p.2-3) | ok per D721, borderline; see Q3 |
| a2011 (2) | p.7 Ack. "fabricated by LioniX BV"; p.4 TriPleX | ok |
| spencer2012 (2) | p.2 Ack. "The 45nm devices were fabricated at LioniX BV" | ok (100 nm rows Aurrion untouched) |
| tien2011 (7) | p.6 Ack. "LioniX BV for fabrication" | ok |
| zhuang2016 (2) | p.12 App. "TriPleX, proprietary to LioniX B.V."; p.13 chip provided by SATRAX and LioniX | ok (D545) |
| spencer2014 (4) | p.4 Ack. "partially fabricated at LioniX BV" (2014) | ok (D80d); benchmark side effect, Q4 |
| cherchi2013 (7) | p.8 "our standard double-masking multi-step process"; all authors VTT | ok (D84a) |
| marin2023 / shahwar2025 / wang2023e (10) | p.3 Sec. III "fabricated in an MPW run at VTT"; p.7 Sec. 6 same; p.4 "MPW run of the VTT 3-um SOI photonic platform" | ok |
| han2020 / sabri2024 / sharma2022 / barazani2023 (9) | p.4 Ack. "for fabricating the devices"; p.8 Ack. "support and fabrication of the prototype"; p.19 Ack. "device fabrication" (+ p.6 AEPONYX process "in a commercial foundry"); p.13 Ack. "for the fabrication of the devices" | ok; AEPONYX = org_active_ethernet_passive_optical_networks_over_multiplexing (ROR name, website aeponyx.com) |
| lindenmann2012 soi_gc | ePIXfab, as above | ok |
| yen2020 (2) | p.8 Ack. "chip fabrication support provided by OCP Asia, MOLEX" | ok, borderline (batch_16 Q8) |
| bundalo2022 (2) | p.5 "assembled at Cordon Electronics", "lasers ... from Eblana Photonics" | ok (D399; mob_laser vendor) |
| marinins2022 (3) | p.3 Sec. II-B "manufactured by Sivers Photonics on the InP100 platform" | ok; flip-chip rows are laser.dfb rows of the Sivers die, bonding org unstated (noted) |
| akritidis2026 (2) | p.13 FBH departments "for growth and processing of the III-V gain chips" (FBH co-author) | ok, borderline (lit_80 ruling) |
| coratozanarella2026 (1) | p.9 "M.L. packaged the PIC-based laser"; M. Lommel affiliation 2 = TOPTICA EAGLEYARD (p.1) | ok (D399) |
| dmitriev2022 (1) | p.11 "FP diodes manufactured by Seminex Corp." | ok (DFB row stays empty: p.8 wording ambiguous) |
| fan2020, lu2016, noe2016, scarcella2017, xiao2008, yang2021 | p.6 "(COVEGA, SAF 1126)"; p.4 VCSEL "from VERTILAS GmbH"; p.1 "commercial polarization transformer (EOSPACE)"; p.2 "uLens array from Axetris"; p.2 "OptoComb WTEC-01"; p.8 "DFB laser die (APPLIED OPTOELECTRONICS)" | ok (vendor of the part under test) |
| sundaram2025 (3) | p.3 PPKTP waveguides made "at AdvR Inc" | ok; input pigtail row borderline (attacher unstated, lit_66 list) |
| liu2019c, su2023, wang2025d, zeng2023, ma2024 | p.4 "(Shijia Photons Technology)"; p.2 "(Shijia Photons Technology Co., Ltd.)"; p.2 "(Shijia Ltd., CN)"; p.6 "PLC foundry, SHIJIA"; p.5 "fabricated in Henan Shijia Photonics Technology" | ok (three Shijia orgs kept as printed) |
| albert1999, menna2002, weng2021, shi2023, ren2025, hwang2007, mao2021, nejadriahi2024 rsoa | p.1 fn "Available from Photonic Integration Research Inc."; p.2 first-person DFB (all authors Princeton Lightwave); p.8 "manufactured by NTT Electronics" / "commercially available from Eblana"; p.3 "carried out by Reichle & De Massari", p.9 Optoweave "help on OPCB design and fabrication"; p.3-4 SPAD "provided by Yunnan University"; p.3 "Isu-Petasys Co. for the manufacture of optical PCBs"; p.11 "H-chip Technology Group for device fabrication"; p.2 "(Photodigm, Inc. 850SAF100)" | ok (Optoweave, Yunnan borderline, per D561 / D576) |
| zheng2013 (1), he2025 (2), margaria2025 (2) | p.2 Sec. 3 "We used a back side substrate removal technique"; p.8 contributions "X.Y.Z. designed and fabricated" (Xiaoyan Zhang, ISCE2); p.9 "F.P. implemented the pigtailing together with T.B." (Quandela) | ok |

### Universities / institutes (mostly the authors' own org): 116 fab rows (29 papers), ok

pruessner2016 p.7 "we fabricated and measured", p.11 A2 "We start with"; vines2019 p.9 "fabricated by J.K., D.C.S.D. and M.M.M.";
zhang2017 p.7 "P.D. undertook the fabrication ... of garnet material and C.Z. ... fabrication" (Glasgow + Minnesota on the 2
isolators only, D515); thomson2007 p.2 "to successfully fabricate"; bonneville2020 p.1-5 "We deposited", "we designed and
fabricated"; kiani2023 p.2 "We then used ... co-sputtering" after "transferred from the foundry for post-processing" (D440);
cai2019 p.4 "we etched the LNOI film"; jia2025 p.2; lin2024 p.1 / p.4 "We designed and fabricated"; lemieuxleduc2025 p.1 (lit_20
ruling); saghaei2026 p.8 "We fabricated"; ma2023 p.9 "Hansi Ma and Junbo Yang fabricated the devices"; suntsov2021 p.7;
kasztelanic2018 p.12 (elements by ITME-only authors; system by A.F. / P.S. / R.B., all ITME, two also Warsaw: ITME only is right);
serries2001 p.1; ilchenko1999 p.2-3; kittlaus2020a p.11 (E.A.K., W.M.J., R.E.M. all JPL, p.1); limongi2026 p.3; korcek2023 p.11
(R.K. Zilina, affiliation 1); fan2021 p.11 (H.-C.K. affiliation 5 NCTU); cezar2024 p.2 "our fabrication process"; pospischil2013
p.10; gu2020 / gu2021 p.5 (D640). Borderline per standing rulings: gallacher2018 p.8 and sun2022 p.4 (JWNC staff, D84b),
nejadriahi2024 p.4 (JPL cleanroom staff + "carried out at" JPL, D584).

### Facilities: 171 rows (40 papers), ok

chen2023c p.18 / chen2024a p.9 "Part of this work was conducted at the Washington Nanofabrication Facility/ Molecular Analysis
Facility"; logan2018 p.10; lu2015 p.10 / lu2015a p.12 "fabricated by Richard Bojko at the University of Washington WNF";
burla2015 p.3 "realized via electron beam lithography at Microfabrication Facility of the University of Washington"; poot2014 p.4
"Facilities used were supported by Yale Institute ..."; shang2015 p.9 "fabricated in Marvell Nanolab ... and North California
Nanotechnology Center"; kumar2025 p.10 "performed at the Cornell Nanoscale Facility and Integrated Nanosystems Center"; shiue2015
p.9 "partly carried out at the Center for Functional Nanomaterials" (one row, D515); kumar2026 p.9 FIB "used for fabri- cation ...
at the Center for Functional Nanomaterials" (use of a facility for fabrication: ok, not borderline); xie2024a p.7 "performed, in
part, at the Center for Integrated Nanotechnologies"; ros2022 p.13 "fabrication facility support by" MTL, "the Materials Research
Laboratory" (2022, time-correct); hossain2026 p.1 "at the Albany Nanotech Complex", piggott2020 p.4 "at the Albany NanoTech
fabrication facility" (D635); suzuki2017 p.9, suzuki2018 p.1, suzuki2020 p.1, matsumoto2018 p.6 "The device fabrication was
supported by" TIA SCR; konoike2020 p.1 + p.3 "fabrication was performed in AIST SCR"; hatori2014 p.7 "TIA-SCR Management Office,
AIST, for their technical support and device fabrication" (Si-side rows only, D518); gu2020 / gu2021 p.5, shui2026 p.7 "providing
facilities in EBL, ICP, AFM and SEM"; cheng2023b p.12 "for experimental and semiconductor devices fabrication support"; kim2021
p.4 "using the fabrication facilities at the National Nanofab Center"; rawat2023 p.10 "for the facility support"; priyadarshini2024
p.13 "in-house process technology developed at the Center for NEMS and Nanophotonics (CNNP), IIT Madras"; grottke2020 p.4
"fabricate the devices at the Münster Nanofabrication Facility"; douglass2018 p.9 "performed in part at the OptoFab node";
kasture2016 p.5 "performed in part at the Queensland node"; yan2016 p.10 "using the facilities and support of the" ANFF; cezar2024
p.4 "the use of the Multi-Foton facility"; moralesalvarado2026 p.15 Multi-Foton "for the infras- tructure availability"
(borderline, Q2); kiani2023 p.11 CEDT "for support with the reactive sputtering system" (Q2). Withheld correctly: lee2012 KNI
(p.5 "support from" DARPA programmes "and also the" KNI, D611), isti2025 UDNF (funding / staff line), dong2025 CINT (Sandia
boilerplate), suk2025 ANFF-ACT (one author "acknowledges", D802), cao2021 SSLS (XRD only), ashida2017, paredes2021.

matsumoto2018: the 3 SOA rows (InP SOA, maker not stated) also get the TIA facility. That follows the lit_14 audit ruling
("set facility_org_ids on the seven matsumoto2018 rows") and the paper's generic "The device fabrication" sentence; the hatori2014
rows of the same type were left out under lit_98 / D518. Not changed; listed for consistency (Q1).

## Counts per op family

| Family | Rows | ok | ok, borderline (standing ruling) | imprecise | wrong |
|---|---|---|---|---|---|
| fab: MPW access (ePIXfab 87, ePIXnet 2, OpSIS 12) | 101 | 101 | 0 | 0 | 0 |
| fab: foundries / companies (BAE 19, LioniX 17, VTT 17, AEPONYX 9, vendors 39) | 101 | 86 | 15 (ahn2007 12, yen2020 2, shi2023 1) | 0 | 0 |
| fab: universities / institutes (authors' own org, ren2025 supplier, FBH) | 116 | 90 | 26 (gu2020 / gu2021 14, gallacher2018 1, sun2022 3, nejadriahi2024 5, akritidis2026 2, ren2025 1) | 0 | 0 |
| facility | 171 | 145 | 26 (gu2020 / gu2021 14, moralesalvarado2026 3, kiani2023 6, matsumoto2018 SOA rows 3) | 0 | 0 |
| notes | 509 | 484 | 0 | 25 (stale base, correction 1) | 0 |
| misses (rows outside the batch) | 18 | - | - | - | 18 (correction 2) |

## Corrections (audit_patch.yaml; replay after patch.yaml)

1. **Notes rebased, 25 ops** (abdulla2011 1, acoleyen2012 1, agazzi2010 2, burla2015 1, cabezon2012 1, cao2021 1, chen2023c 1,
   cheng2023b 1, clemmen2009 1, fan2021 1, gao2026 1, grottke2020 3, gu2020 8, gu2021 1, isti2025 1): `notes` = the current
   merged text with the batch's org sentences substituted (sentence-level 3-way merge, base 681d661, ours = merged, theirs =
   patch.yaml; 22 clean, grottke2020 x3 resolved by hand: first sentence from the batch, the D851 VpiL sentence kept). Each
   result checked: the D851 sentences kept, the batch's org sentences present, no stale "not in the registry" clause left.
2. **Misses, 18 rows added** (`add_components` + unchanged copies of their 115 merged metric rows):
   - abdulla2011 `mems_racetrack_ring_60um`: fab + `org_epixfab` (p.4 Sec. 3.1, same wafer as the 40 um row, p.7 Sec. 4.1). The row
     came in with the D851 back-fill after the batch's scan; its note still said "ePIXfab not in the registry".
   - bauters2013, 5 sn40 rows: fab `org_lionix`. p.8 Ack. thanks "LioniX BV and Aurrion, Inc. for 40- and 100-nm-thick waveguide
     fabrication, respectively"; the note said "fab_org_ids left empty for the coordinator"; D545 lists bauters2013 for the
     re-point. The 100 nm rows already carry org_aurrion.
   - mu2016: `sin_wg` fab `org_lionix` (p.3 Sec. III "The Si3N4 chip is fabricated by LioniX B.V."; D545 list); the 4 vc rows
     (flip-chip assembled Si3N4-polymer couplers) note only, fab stays empty (D399 / D450).
   - konoike2022, 5 rows: facility `org_tia_super_clean_room` (p.6 Ack. "The samples used in this paper were fabricated in AIST
     SCR"; the same "AIST SCR" mapping the batch used for konoike2020 p.3; fab AIST already set).
   - hassan2020, 2 rows: fab + `org_vistec_electron_beam` (p.6 contributions "The fabrication was carried out by K.H., J.-A.D.,
     and P.B."; J.-A.D. at Vistec Electron Beam GmbH, p.1); the rows' notes held this "until the Vistec org exists" (D80b).
     Vistec is an e-beam tool maker, not a foundry column; no benchmark effect.
   The scan missed these because the batch ran only over its candidate list; the phrases ("not in the registry", "left empty for
   the coordinator") are present.

## Coordinator questions (recommendation for each)

1. **TIA SCR "The device fabrication was supported by"** (suzuki2017 / 2018 / 2020, matsumoto2018). Recommendation: keep as
   staged (facility on all; fab AIST only where already set). Rule 12 names "support for the fabrication" as a facility sentence,
   and D448's stated-place test needs a place where samples were processed; "supported by" does not say that. D666 set fab AIST
   on suzuki2018 also from "our ... pilot line", so the three rulings do not conflict. The lit_103 (suzuki2020) ruling was made
   after D448 and should stand; lit_14 (matsumoto2018, 2026-10-29) predates it but rests on D80b (switch described passively, SOA
   maker not stated), which D448 does not change. Benchmark effect of the alternative: the suzuki2020 (5) and matsumoto2018 (4)
   rows would become candidates for the AIST column (an existing foundry column), so the ruling matters. Contrast:
   konoike2020 p.3 and konoike2022 p.6 ("fabricated in AIST SCR") are stated places; fab AIST is already set there.
2. **Borderline facilities.** moralesalvarado2026 Multi-Foton "for the infrastructure availability": keep (D428 / D662 asked for
   it; a named shared facility thanked for its infrastructure, not staff; drop the 3 values only if the owner reads it as a bare
   thanks, D802). kumar2026 CFN: keep; this is a
   plain facility-use statement ("FIB system used for fabrication"), not borderline. kiani2023 CEDT: keep; it is an org-level
   acknowledgment of the deposition tool of the gain coating, not staff thanks (unlike bonneville2020 / anthony2019). konoike2020:
   keep (p.3 stated place). priyadarshini2024 CNNP: keep (stated place, typed facility). gu2020 / gu2021 / shui2026 NPU centre:
   keep (D640). rawat2023 MNCF "for the facility support": keep (rule 12). org_albany_nanotech: keep the facility; the registry row
   has org_type unknown with supply_roles foundry_service, so set org_type facility (parent SUNY Poly / NY CREATES only if a
   source prints it) and add the alias "Albany Nanotech Complex" (hossain2026 p.1, p.3) in the next registry pass.
3. **Borderline fab (D84b).** gallacher2018 and sun2022 (JWNC staff at Glasgow "for their assistance with the fabrication" / "for
   their help in fabricating the devices"): keep both; Contract v7 (D84b / D463 / D469) post-dates the lit_50 note on sun2022, and
   the sun2022 sentence nearly names the place ("at the University of Glasgow"). **ahn2007 BAE (12 rows): recommend reverting
   to fab empty**, against D721. The sentence thanks two BAE Systems staff "for support of the CMP process", one planarization
   step; the process is passive (p.2-3), Ge growth support is credited to a separately thanked colleague, and all authors are
   MIT. Contract v7 D84b covers "staff thanks for help with device fabrication at an org"; one planarization step by staff of
   another org does not make that org the fabricator of the photodetectors. If D721 stands, add the 12 rows to `exclude_values` (D933). BAE is not a benchmark column today,
   so the risk is the org hub and any future BAE column. akritidis2026 FBH (departments named for "growth and processing of the
   III-V gain chips", FBH co-author): keep. nejadriahi2024 JPL: keep (D584). shi2023 Optoweave (one person's "advice and help on
   OPCB design and fabrication"): weakest of the set; keep per D561, or drop if the owner wants D84b limited to staff of the
   fabricating org. yen2020, ren2025: keep.
4. **spencer2014 LioniX BV.** The change is correct (2014 print; LioniX International formed later, D80d / D545). Side effect: the
   benchmark `lionix` column lists only `org_lionix_international` (config/benchmark.yaml line 167), so the 4 spencer2014 rows
   leave it and the 17 + 6 (correction 2) LioniX BV rows never enter it. Recommend `orgs: [org_lionix_international, org_lionix]`
   (one column for both entities, as AMF + IME).
5. **kumar2025 / kumar2026 fab.** kumar2025: keep Rochester only (sibling CNF + Rochester rows carry Rochester
   only; adding Cornell by the strict D448 host reading would have to be done on all of them). kumar2026: keep fab empty; "we
   demonstrate single-step micro-machining" (p.1) is D80b-weak and the acknowledgment says "access to" the tool, not "fabricated
   at". Fab BNL is the alternative if the owner reads tool access as a stated place.
6. Other open items from the batch report. cohen2024 RIT TAP: keep empty until a source ties "testing and packaging (TAP)
   facilities at Rochester Institute of Technology" (p.4) to org_aim_photonics_test_assembly_and_packaging_facility. lu2016
   vcsel_on_pic: keep empty (D399 is the later rule). bundalo2022 mob_coupling Eblana "guidance": no fab. paredes2021 CTP:
   characterization only, so no facility even once registered; rewrite the note's "facility to be set after the org round". xie2022
   Maryland Nanocenter "engineering team ... for fabrication support": facility once registered (the facility's own team, D519).

## Consistency misses outside the batch scope (not patched; for a fourth pass)

These rows name a now-registered MPW access provider for the fabrication but were not in the batch's stale-note scan (their
notes did not say the org was missing). D398 / D83d (and the batch's own ma2013 / zhang2014b / aflatouni2015 ops) give OpSIS as
a second fab next to IME:
- harris2014 (2 rows): p.2 "fabricated in the OpSIS process"; ma2015 (2): p.6 "through an OpSIS-IME multi-project-wafer (MPW)
  run"; novack2013 (1): p.5 "as part of the OpSIS-IME MPW service"; simard2013 (4): p.11 "fabricated using the OpSIS service
  through IME A*STAR"; streshinsky2013 (1): p.6 "in a multi-project wafer run through the OpSIS foundry service"; sacher2014
  (rows from the "IME-OpSIS" process, p.1; check per row which run).
- keyvaninia2013 front_dbr: p.4 test gratings from "a separate run, fabricated using the ePIXfab multi-project wafer service"
  (fab CEA-Leti on the row; check whether the row is the ePIXfab-run grating).
- cherchi2014 (11 rows, fab empty): "based on the well assessed VTT silicon waveguide technology", all authors VTT; weaker than
  cherchi2013 ("our standard ... process"); decide under D84a.

## Validation (scratchpad copy)

Copy of data/ + config/ + scripts/ + src/ (cache/ror linked) at the current working-tree state; scripts run with the copy's
`src` first on PYTHONPATH (ROOT resolved to the copy; checked), inputs root set for the EO input.
- Staged files as delivered: `patch.yaml` 998 changes, re-run 0; `audit_patch.yaml` 158 changes (25 notes + 18 components +
  115 metrics), re-run 0; `merge_component_staging.py --replace --dry-run`: "+530 components, +3575 metrics; errors 0" (only
  the pre-existing WARNs guo2024a exc02-m11, ni2025b pimmwc-m18). 3575 = the 13 back-fill metrics short (stale staged copy).
- Batch copy refreshed from the merged tables first (as `refresh_merge.sh` does): `patch.yaml` 998, `audit_patch.yaml` 158,
  re-run 0; dry-run "+530 components, +3588 metrics; errors 0". Checks on the result: the 3588 metric rows are identical to the
  merged rows of the same 530 components; no row loses its D851 text; the only fields differing from the merged rows are
  `fab_org_ids`, `facility_org_ids`, `notes`.
- Merge path: use the refreshed path (refresh, `patch.yaml`, `audit_patch.yaml`). With `notes3way.py`, base = the delivered
  staged copy: the 21 rebased rows then keep the audit text (ours = base), the 4 stale rows merge onto it, the 18 added rows are
  outside the 3-way step. If more back-fill batches (the rows.csv of gf_09-gf_20 name 41 of the batch's papers) are merged first, re-run the
  rebase for any row whose merged notes changed after 681d661.

## Orgs still missing / registry gaps

Confirmed as in the batch report (grep of organizations.csv / org_aliases.csv): Europractice, Freescale, NTT-ATN, SUSS
Micro-Optics, InPhenix, PhotonX, C2N platform / RENATECH, Sandia MESA facility, Boulder Microfabrication Facility, CMSE,
Lincoln Laboratory Microelectronic Laboratory, Maryland Nanocenter, C2MI, USTC centre, ShanghaiTech core facility, the
historical orgs. Alias gaps: "TIA SCR" / "TIA-SCR" / "TIA Super Cleanroom" / "AIST SCR" -> org_tia_super_clean_room (now also
konoike2022 p.6), "Albany Nanotech Complex" -> org_albany_nanotech. Stale notes only (org registered, note-only role):
carpenter2020 Covesion (org_covesion), koscica2025 NAsPIII/V (org_naspiii_v).
