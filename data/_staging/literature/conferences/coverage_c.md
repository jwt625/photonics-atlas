# Conference catalog C: 2026 editions of the photonics conferences (DevLog-043, D1760)

Harvested 2026-12-18. Config `config/literature/venues_conf_c.yaml` (lane `conferences`, probe results in its header);
pool files `cache/literature/pool/conferences_<key>_2026.jsonl` (git-ignored, here named
`conferences_<key>_2026_2026.jsonl` because the keys carry the year). Harvest logs
`logs/lit_harvest_crossref_conferences_20261218T225906.log`, `logs/lit_harvest_openalex_conferences_20261218T225946.log`.
Metadata only; Crossref and OpenAlex through `litfetch` (generic User-Agent); expected counts from the Optica proceedings
pages (WebFetch, one page each) and Crossref container counts.

## Venue-year coverage

| venue | year | key | route | records | with abstract | with affiliation | expected | expected source | coverage |
|---|---|---|---|---|---|---|---|---|---|
| OFC | 2026 | ofc_2026 | Crossref, prefix:10.1364 proceedings, container "Optical Fiber Communication Conference (OFC) 2026" | 793 | 793 | 0 | 793 | Optica proceedings page "793 papers in 115 sessions", https://opg.optica.org/conference.cfm?meetingid=5&yr=2026 | 100 % |
| CLEO | 2026 | cleo_2026 | same Crossref pass, container "CLEO 2026" (DOI codes cleo_at 678, cleo_si 532, cleo_fs 364) | 1574 | 1574 | 0 | 1575 (unique) | Optica pages: A&T 678 (meetingid=123), S&I 945 (meetingid=124), FS 776 (meetingid=320); the 412 joint papers (DOI code cleo_at, sessions J*) are listed on all three pages, so unique = 678 + 945 + 776 - 2 x 412 | 99.9 % (1 S&I paper short: 532 vs 945 - 412 = 533) |
| ECOC | 2026 | ecoc_2026 | same Crossref pass, container "2026 European Conference on Optical Communications (ECOC)", DOI 10.1364/eceoc.2026.* | 673 | 673 | 0 | 673 | Optica page "673 papers in 93 sessions", https://opg.optica.org/conference.cfm?meetingid=143&yr=2026 | 100 % |
| Advanced Photonics Congress (BGPP, IPR, Networks, NOMA, NP, SOF, SOLITH, SPPCom) | 2026 | apc_2026 | same Crossref pass, container regex "Advanced Photonics" | 189 (IPR 29, BGPP 28 + 28 joint, SPPCom 26, NP 22, SOLITH 19, NOMA 17, Networks 10, SOF 10) | 189 | 0 | 189 (inferred) | Optica pages checked: IPR 57 (meetingid=116), SPPCom 54 (meetingid=112), NP 50 (meetingid=67); each = own papers + the 28 joint papers (DOI code bgpp, sessions J*), matching the pool exactly. BGPP, Networks, NOMA, SOF, SOLITH pages not fetched | 100 % of the checked sub-meetings |
| IEEE Silicon Photonics Conference | 2026 | siphotonics_2026 | OpenAlex S7407089019 | 74 | 74 | 72 | 74 | Crossref container "2026 IEEE Silicon Photonics Conference (SiPhotonics)" 77 = 74 papers + copyright page, front cover, title page | 100 % |
| ACP | 2026 | acp_2026 | OpenAlex S4363608265 (DOI 10.1109/acp70761.2026.*) | 651 | 544 | 615 | 651 | Crossref container "2026 Asia Communications and Photonics Conference (ACP)" 651 | 100 % |
| CLEO Pacific Rim | 2026 | cleopr_2026 | OpenAlex S7407089323 (DOI 10.1109/cleo-pr70283.2026.*) | 508 | 495 | 488 | 508 | Crossref container "2026 Conference on Lasers and Electro-Optics Pacific Rim (CLEO-PR)" 510 = 508 papers + author index, copyright page | 100 % |
| IEEE Photonics Conference (IPC) | 2026 | ipc_2026 | OpenAlex S4306418808 (0 works); Crossref container "2026 IEEE Photonics Conference (IPC)" 0 | 0 | - | - | N/A | official program https://ipc2026.exordo.com/programme (JavaScript app, no count readable); topics page https://ieee-ipc.org/program/topics | not indexed 2026-12-18 |
| ACP | 2025 | - | already in the pool (acp_ieee 2025, 669 records, `venues_conferences.yaml`) | - | - | - | - | - | not re-harvested |

Totals: 4,462 records harvested (Optica 3,229 via Crossref, IEEE 1,233 via OpenAlex), 4,342 with abstract (97.3 %).

## Problems and notes

- Optica deposits no affiliations in Crossref: OFC, CLEO, ECOC and APC 2026 records have 0 affiliations (same as the
  2020-2025 Optica records). Fill after the prefilter by OpenAlex DOI-batch lookups if needed.
- ACP 2026: 107 of 651 records without abstract in OpenAlex (IEEE deposits no abstracts in Crossref); CLEO-PR 2026: 13.
- ECOC 2026 moved to Optica (DOI code `eceoc`); OpenAlex source S4306418339 shows 674 works for 2026, the extra one is the
  proceedings volume itself (type book, no DOI).
- CLEO 2026: one S&I paper fewer in Crossref than the Optica page implies; not identified (would need the full session list).
- IEEE Xplore tables of contents not fetched (JavaScript pages); IEEE expected counts are Crossref container counts
  minus front matter, i.e. the deposited proceedings, not the conference program.
- IPC 2026: ieeephotonics.org now lists only the 2027 edition; the 2026 proceedings are not in Crossref or OpenAlex.
  `ipc_2026` stays in the config; a rerun of the OpenAlex harvester picks it up once indexed.
- No PDF, no browser. OpenAlex cost today (all agents) at the end of the runs: $0.0144.

## OFC 2026: pool vs local corpus

Mapping `data/_staging/literature/conferences/ofc2026_pool_map.csv` (columns doi, paper_code, ofc2026_source_id,
match). Paper code from the DOI suffix (`10.1364/ofc.2026.<code>`) compared case-insensitively with the corpus code
(`ofc2026:<code>` native ids in `data/registry/sources.csv`, 830 rows); title match as fallback (not needed).

| class | count |
|---|---|
| pool records (Crossref) | 793 |
| corpus presentations | 830 |
| matched by paper code | 793 (34 of them with a reworded title, e.g. M2B.6, Th1A.1, Th1C.1: final paper title vs program title) |
| pool-only | 0 |
| corpus-only (rows with empty doi, match `corpus_only`) | 37 |

Corpus-only: 10 withdrawn (title starts "(Withdrawn)"), 3 plenary talks (Tu1A.1-3), 5 symposium talks (Tu3I.2-4, 7, 8),
and 19 invited / panel / other presentations without a deposited paper (e.g. M1B.7, M2D.3, M2D.4, W3C.6, W3F.5, W4C.7).
The ofc2026 corpus and the registry were not changed.
