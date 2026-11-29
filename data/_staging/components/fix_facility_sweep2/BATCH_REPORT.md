# fix_facility_sweep2: batch report (2026-11-29)

Second pass of the owner instruction 2026-11-29 ("find name of harvard cleanroom etc. and use that"): the rows that
`fix_facility_sweep` left waiting on a facility or fab org missing from the registry, now that org round 7 is merged, plus
the orgs that are still missing (org batch_18). Also li2026b (Wuhan ANPI fab) and the three post-D448 stated-place papers
(franken2025, su2017, hamrouni2024). Nothing in `data/components`, the registry or any DevLog was edited.

## Files

- `components.csv`, `component_metrics.csv`: current merged rows of the 278 changed components and all 1885 of their
  metric rows (repo CSV writer, LF line endings like `data/components/*.csv`; 0 differences by id against the merged
  rows).
- `patch.yaml`: 278 component ops (fab / facility / notes, each with `why` + locator). Metrics unchanged.
- Org batch `data/_staging/org_curation/batch_18/` (`input.csv`, `decisions.csv`, header as batch_9): 17 new orgs and
  10 alias rows that 16 of the new ids in this patch need. **Merge order: org batch_18 first, then this batch.**
- Validation on a scratch copy of the repo (session scratchpad `sweep2_check/repo`): `merge_org_curation.py` on the copy
  (decisions 2266 from 18 batches; +17 orgs, +10 aliases, nothing else changed in the registry), then
  `patch_component_staging.py` 620 changes (278 notes, 70 fab, 272 facility), re-run 0 changes;
  `merge_component_staging.py <copy> --replace --dry-run` (with the EO input root set): +278 components, +1885 metrics,
  errors 0 (only the 2 pre-existing duplicate-value warnings on guo2024a / ni2025b).

## Rule applied

As in the first pass: a stated place ("fabricated in / at", "fabrication was performed at", "carried out at") -> fab =
that place's host org, the named shared facility -> `facility_org_ids` (D448, Contract v7; the author list does not change
it, D839; D634 keeps a named fabricator at another org). "Performed in part at", "made use of", "use of", "support in /
for fabrication", "facility support" -> facility only (rule 12). Characterization facility support counts as facility
support (lit_37 audit Q2, CCMR precedent D934). Staff thanks and bare thanks -> nothing (D84b, D611, D802). Renamed
facilities are held under their printed name (D80d, R14 / D342). Fabricated rows only; design rows untouched.

## Org batch_18 (new orgs, all type facility, origin lit, no supply role D847)

| Org id | Name (basis) | Parent | Evidence |
|---|---|---|---|
| org_mit_nano | MIT.nano (printed) | org_mit | zeng2026 p.7, he2026 p.17 |
| org_molecular_analysis_facility | Molecular Analysis Facility (printed; no_name_match, lit-scoped alias) | org_university_washington | lim2026 p.5, chen2022c p.17, fang2021 p.21, zheng2020 p.14, xu2019b p.9, dutta2025 p.28 |
| org_university_of_delaware_nanofabrication_facility | University of Delaware Nanofabrication Facility (printed) | org_university_of_delaware | xiao2022 p.8, isti2025 p.1 |
| org_munster_nanofabrication_facility | Münster Nanofabrication Facility (printed) | none printed | pfister2025 p.5 |
| org_yale_seas_cleanroom | Yale SEAS cleanroom (printed) | org_yale_university | guo2016 p.5, lu2019 p.5 |
| org_micron_technology_foundation_microscopy_suite | Micron Technology Foundation Inc. Microscopy Suite (printed) | org_university_of_utah | shen2015 p.5 |
| org_bertucci_nanotechnology_laboratory | Bertucci Nanotechnology Laboratory (printed) | org_carnegie_mellon_university | sun2025a p.8 |
| org_e6nanofab | E6NanoFab (printed) | org_national_university_of_singapore | chen2021a p.9 |
| org_nanoelectronics_fabrication_facility | Nanoelectronics Fabrication Facility (printed; pre-rename name, not aliased to the Nanosystem Fabrication Facility) | HKUST | geng2014 p.6, yang2014 p.12 |
| org_micro_and_nanofabrication_platform_of_cea_leti_minatec | Micro and Nanofabrication Platform of CEA-Leti MINATEC (printed) | org_cea_leti | brun2014 p.11 |
| org_molecular_foundry | Molecular Foundry (ROR 01fdhpk75, US) | org_lawrence_berkeley_national_laboratory (ROR parent) | chang2026 p.13 |
| org_james_watt_nanofabrication_centre | James Watt Nanofabrication Centre (printed) | org_university_of_glasgow | zhang2017 p.7, wessling2022 p.9 (registered only: no row uses it) |
| org_caltech_microanalysis_center | Caltech Microanalysis Center (printed) | org_caltech | wu2023 p.3 |
| org_advanced_micro_nano_fabrication_center_of_huazhong_university_of_science_and_technology | Advanced Micro-Nano Fabrication Center of Huazhong University of Science and Technology (printed) | HUST | li2026b p.20 |
| org_materials_research_laboratory_at_mit | Materials Research Laboratory at MIT (printed) | org_mit | zhang2019 p.12 |
| org_mnf_facility_of_fondazione_bruno_kessler | MNF Facility of Fondazione Bruno Kessler (printed) | org_fondazione_bruno_kessler | samusenko2016 p.8 (resolves the held supply line, D850) |
| org_cell_sciences_imaging_facility | Cell Sciences Imaging Facility (printed) | none printed | hamrouni2024 p.7 |

Aliases: "University of Washington Nanofabrication Facility" -> WNF (eid2016, naghdi2016); "Washington Nanofabrication
Facility / Molecular Analysis Facility" -> joint WNF + MAF (lit-scoped); "Southampton Nanofabrication Centre" and
"Southampton Nanofabrication Center" -> org_southampton_nanofabricaton_centre (the registry name keeps the nedeljkovic2014
misprint); "University of California Los Angeles Nanolab" -> org_ucla_nanolab; "Swinburne Nano Lab" -> the Swinburne
Nanolab org (lit-scoped); "TIA Super Clean Room" -> org_tia_super_clean_room; "Wuhan ANPI Corporation" ->
org_wuhan_anpi_optoelectronics (see open item 4); "Nanoelectronics Fabrication Facilities (NFF)" -> the new NFF org.

Already in the registry after round 7 (no request): WNF, UW Microfabrication/Nanotechnology User Facility, Southampton
Nanofabrication Centre, Melbourne Centre for Nanofabrication, Nanolab at Swinburne, Micro Nano Research Facility,
Australian Microscopy & Microanalysis Research Facility, NRL Nanoscience Institute + NRL, OSC cleanroom + University of
Arizona, UWO Nanofabrication Facility + Western University, Texas Nanofabrication Facilities, University of Minnesota
Nanofabrication Center + University of Minnesota, Toronto Nanofabrication Centre, YINQE, University of Utah USTAR shared
facilities, MESA + Nanolab, TIA Super Clean-Room, Nanophotonics Technology Center (NTC-UPV), UCLA NanoLab, UCSD Nano3,
Radiant Technologies Inc., Fondazione Bruno Kessler, RMIT University, Carnegie Mellon University.

Not requested: "Tyndall fabrication facility" (muthuganesan2023 p.8: a descriptive phrase in a bare thanks next to a
grant, D802; no role); "Materials Characterization Facility" (sun2025a p.8) and "Characterization Facility" (youngblood2014
p.10): generic names that need the host to resolve; "Spin and Energy Lab" (chen2021a p.9): a research lab name.

## Rows changed (56 papers, 278 components; fab on 70 rows, facility on 272)

Fab and facility:

| Paper | Rows | Fab | Facility added | Locator |
|---|---|---|---|---|
| wang2016a | 4 | org_washington_nanofabrication_facility | WNF | p.9 "fabricated by the Washington Nanofabrication Facility" (stated fabricator, D454) |
| shi2013a | 3 | org_university_washington | UW Microfabrication/Nanotechnology User Facility (2013 name) | p.6 "Fabrication was conducted at" (D448, D545) |
| pruessner2007 | 4 | org_united_states_naval_research_laboratory | NRL Nanoscience Institute | p.7 "fabricated in the Nanoscience Institute (NSI) cleanroom facility at NRL" |
| chen2023d | 6 | org_university_of_arizona | OSC cleanroom | p.7 "Device fabrication is performed in the OSC cleanroom at the University of Arizona" |
| poulsen2025 | 3 | + org_western_university (AMF, CMC kept) | UWO Nanofabrication Facility | p.10 "post processed at" (D440 / D448) |
| krasnokutska2019 | 10 | org_rmit_university (D84a, waited only for the org) | MCN, Swinburne Nanolab, AMMRF | p.2 Sec. II; p.6 "performed in part at" |
| youngblood2014 | 3 | org_university_of_minnesota (D72 / D80b, waited only for the org) | UMN Nanofabrication Center | p.10 |
| sun2025a | 5 | org_carnegie_mellon_university (lit_99 audit) | Bertucci Nanotechnology Laboratory | p.2-3, p.8 |
| samusenko2016 | 19 | org_fondazione_bruno_kessler | MNF Facility of FBK | p.8 "for device fabrication" (stated place, as the row notes read it) |
| li2026b | 6 | org_wuhan_anpi_optoelectronics | HUST Advanced Micro-Nano Fabrication Center | p.20 "fabricated in the cleanroom of Wuhan ANPI Corporation"; "for facility support" |
| lihachev2022 | 1 (pzt_actuator) | org_radiant_technologies | - | p.10 "PZT actuators were fabricated at Radiant Technologies Inc." (D515) |
| lihachev2024 | 1 (pzt_actuator) | + org_radiant_technologies (Purdue kept) | - | p.7 "PZT layer was fabricated at Radiant Technologies Inc." (added: its note waited on the same org) |
| franken2025 | 3 (tfln_waveguide, to_phase_shifter, vernier_rings) | org_harvard_university | (CNS already set) | p.8 "Lithium niobate fabrication was performed in" CNS |
| su2017 | 1 | org_stanford_university | (SNF + SNSF already set) | p.4 "All devices were fabricated at" SNF and SNSF |
| hamrouni2024 | 1 | org_stanford_university | + Cell Sciences Imaging Facility | p.7 "Fabrication was performed at" SNF, SNSF and CSIF |

Facility only (fab unchanged):

| Facility | Papers (rows) |
|---|---|
| WNF | naghdi2016 (22), chen2015 (12), zhong2014 (2), wang2014c (2), zheng2018 (4), eid2016 (1), adya2024 (3 post-processed GST rows; foundry GC untouched) |
| WNF + Molecular Analysis Facility | chen2022c (5), fang2021 (5), zheng2020 (4), xu2019b (2), dutta2025 (3), lim2026 (1) |
| Southampton Nanofabrication Centre | bucio2017 (9), croce2026 (1), nedeljkovic2014 (8), perez2017 (3), skandalos2026 (4) |
| MNRF + AMMRF + MCN | frigg2019 (5) |
| MCN | wang2017 (4) |
| MCN + Swinburne Nanolab | wu2018 (16; Nanolab for characterisation support, borderline) |
| MIT.nano | zeng2026 (9; the sio2_ta2o5 row is not named), he2026 (2 rows that carry CNS; AIM switch tree untouched) |
| UDNF | xiao2022 (3) |
| Texas Nanofabrication Facilities | chung2019 (3) |
| Toronto Nanofabrication Centre | sun2017 (1) |
| Münster Nanofabrication Facility | pfister2025 (3) |
| Yale SEAS cleanroom + YINQE | guo2016 (1), lu2019 (2) |
| Micron Technology Foundation Inc. Microscopy Suite + USTAR shared facilities | shen2015 (2) |
| MESA + Nanolab | bonneville2024 (6) |
| E6NanoFab | chen2021a (4; borderline "assistances", D80c) |
| Nanoelectronics Fabrication Facility | yang2014 (6), geng2014 (2; borderline "technical support", D80c) |
| Micro and Nanofabrication Platform of CEA-Leti MINATEC | brun2014 (26) |
| TIA Super Clean-Room | ikeda2020 (6) |
| Nanophotonics Technology Center | zanzi2019 (8 generation-1 rows; ams AG rows untouched) |
| UCLA NanoLab + Molecular Foundry | chang2026 (3) |
| Caltech Microanalysis Center | wu2023 (1; same borderline support reading as KNI) |
| UCSD Nano3 | zamek2011 (2) |
| Materials Research Laboratory at MIT | zhang2019 (2) |

Notes: the "not in the registry / missing / reported / pending" org sentences were rewritten on all 278 rows (scan of the
patched notes: remaining hits are parameter gaps only). Quotes are a few words; no addresses.

## Post-D448 audits (franken2025, su2017, hamrouni2024)

D448 applied on all three: none of the audits gives a reason other than the named-fabricator / author-list reading that
D448 / D839 replace for stated places.
- franken2025 (lit_86, 2026-11-06): fab empty because "no named TFLN fabricator". Applied to the 3 TFLN component rows;
  the dual-gain ECL (assembly, D399) and the two PWB rows (D450) stay empty.
- su2017 (lit_90, 2026-11-06): "fab: endorsed" with "no named fabricator" in the row note. Applied.
- hamrouni2024 (lit_298, 2026-11-27): fab empty because the "We fabricate" authors sit at three orgs. D839 (same reading
  as desiatov2019) says the author list does not change a stated place. Applied.

## Open items

1. wang2016a fab: the facility itself is the fabricator in the text ("fabricated by" WNF), so fab and facility are both
   WNF (D454 "stated fabricator"; poulton2016 CNSE pattern). The other reading is fab org_university_washington with
   facility WNF (zhong2014 / zheng2018 pattern).
2. shi2013a fab: org_university_washington (host of the stated place, as desiatov2019 / zheng2018). The lit_117 audit
   read D448 as "the site fab and facility", which would put the facility org in both fields.
3. zanzi2019 (and larrea2018 / garciarodriguez2017, not in this batch): D533 / D625 said fab org_upv "until an NTC org
   exists", then re-point. NTC now exists (batch_16). Here fab UPV is kept with NTC as facility (first-pass instruction,
   D448 host reading); re-pointing fab to NTC is a coordinator decision.
4. "Wuhan ANPI Corporation" -> org_wuhan_anpi_optoelectronics ("Wuhan ANPI Optoelectronics Company Ltd", eo atlas): the
   same distinctive name, in the same city, with the same HUST groups, but no local source prints both forms together.
   If the alias is rejected, li2026b fab needs a new "Wuhan ANPI Corporation" org.
5. Borderline facility readings kept with a note: wu2018 Swinburne Nanolab (characterisation support), chen2021a
   E6NanoFab ("assistances"), geng2014 NFF ("technical support"), wu2023 Caltech Microanalysis Center (support).
6. Registry name `org_southampton_nanofabricaton_centre` / "Southampton Nanofabricaton Centre" keeps a misprint found in only
   one paper (nedeljkovic2014); four papers print "Nanofabrication". Renaming is a coordinator decision (aliases added).
7. Not changed: isti2025 (UDNF named in a funding footnote with staff, D80c), zhang2017 (JWNC staff thanks; Minnesota
   Nanofabrication Center bare thanks), muthuganesan2023 (Tyndall bare thanks), wessling2022 (JWNC chip has no row),
   lihachev2022 sil_100ghz_pzt (assembly). gao2026 keeps HUST fab (named fabricators, D634).
