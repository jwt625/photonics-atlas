# Catalog B: ECTC 2016-2026 coverage (DevLog-043, D1760)

Built 2026-12-18. Whole program, metadata only. Pool files (git-ignored): `cache/literature/pool/conferences_ectc_<year>.jsonl`, lane `conferences`, litpool fields.

## Routes

- 2022-2026: imported from the advanced-packaging atlas caches (its Xplore enumeration, ToC-checked; abstracts from OpenAlex / Xplore; session from the ECTC final programs). Full author lists from its Xplore records; OpenAlex id and OA fields from its OpenAlex cache. Session number, session title, program committee and Xplore article number are kept in the record field `notes` (litpool has no session field). `discovered_via` = `import:advanced-packaging-atlas:ectc:<year>`.
- 2016-2021: `scripts/lit_harvest_crossref.py --config config/literature/venues_conf_b.yaml --stop-at-usd 0.05` (Crossref filter `container-title:<year> IEEE <nth> Electronic Components and Technology Conference (ECTC)`, every DOI of the proceedings; Crossref has no abstracts for these years, so OpenAlex DOI-batch enrichment filled abstracts and affiliations). OpenAlex cost of the run: about $0.003 (24 DOI-batch requests plus probes; shared all-agent total for 2026-12-18 UTC was $0.0208 at the end). Log: `logs/lit_harvest_crossref_conferences_20261218T230123.log`.
- Crossref ISSN 0569-5503 returns 0 items for 2016-2021 (not deposited); OpenAlex source S4363608088 holds 335-389 works per year 2016-2021 (cross-check only).

## Per year

Records = all pool records (proceedings items); papers = records minus front matter (title pages, copyright, committees, foreword / welcome, table of contents, author index, 2020 "Commentary" / "Breaker Page" items). Abstract, session and affiliation counts are over papers.

| Year | Records | Front matter | Papers | With abstract | With session | With affiliation | Expected | Expected source | Coverage | Route |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | 424 | 8 | 416 | 416 | 411 | 416 | 424 items in Xplore ToC (incl. front matter); program: "approximately 450 technical papers" | Xplore ToC https://ieeexplore.ieee.org/xpl/conhome/11561043/proceeding (checked by the advanced-packaging atlas); program via https://www.ectc.net/ectc-archive/ | 100 % of ToC | import |
| 2025 | 389 | 8 | 381 | 381 | 352 | 381 | 389 Xplore ToC; program: "approximately 400" | https://ieeexplore.ieee.org/xpl/conhome/11037936/proceeding | 100 % of ToC | import |
| 2024 | 391 | 9 | 382 | 382 | 363 | 382 | 391 Xplore ToC; program: "approximately 375" | https://ieeexplore.ieee.org/xpl/conhome/10564841/proceeding | 100 % of ToC | import |
| 2023 | 376 | 8 | 368 | 368 | 363 | 368 | 376 Xplore ToC | https://ieeexplore.ieee.org/xpl/conhome/10195193/proceeding | 100 % of ToC | import |
| 2022 | 369 | 8 | 361 | 361 | 351 | 361 | 369 Xplore ToC | https://ieeexplore.ieee.org/xpl/conhome/9816066/proceeding | 100 % of ToC | import |
| 2021 | 366 | 9 | 357 | 357 | 0 | 320 | "over 350 papers ... in 46 technical sessions" | https://ectc.net/wp-content/uploads/2025/09/71-ECTCPrgBrochure-Web.pdf | >= 100 % of the lower bound; exact N/A | Crossref + OpenAlex |
| 2020 | 360 | 12 | 348 | 348 | 0 | 317 | "around 380 technical papers" (advance program) | https://ectc.net/wp-content/uploads/2025/09/70-ECTCAdvance-Web.pdf | 92 % of the advance-program estimate | Crossref + OpenAlex |
| 2019 | 363 | 8 | 355 | 355 | 0 | 339 | "over 350 papers" | https://ectc.net/wp-content/uploads/2025/09/69-ECTCFinal-FINAL.pdf | >= 100 % of the lower bound; exact N/A | Crossref + OpenAlex |
| 2018 | 373 | 9 | 364 | 364 | 0 | 343 | "more than 370 technical papers"; program lists 252 timed oral + 118 interactive = 370 | https://ectc.net/wp-content/uploads/2025/09/68-ECTCFinal-Web.pdf | 98 % | Crossref + OpenAlex |
| 2017 | 342 | 10 | 332 | 332 | 0 | 315 | "selected 335 papers" | https://ectc.net/wp-content/uploads/2025/09/67-ECTCFinal-Web.pdf | 99 % | Crossref + OpenAlex |
| 2016 | 397 | 10 | 387 | 387 | 0 | 361 | "selected 391 papers" | https://ectc.net/wp-content/uploads/2025/09/66-ECTCFinal.pdf | 99 % | Crossref + OpenAlex |

Totals: 4150 records, 4051 papers, 4051 with abstract (100 %), 1840 with session (2022-2026 only).

## Problems and gaps

- Front matter stays in the pool files (the harvester and the Xplore ToC both count it); the prefilter or scoring step should drop it (titles listed above; no authors, no or boilerplate abstract).
- 2016-2021 session numbers are not mapped. The final programs (ECTC archive PDFs above) list every paper by session and could be joined by title later.
- 2016-2021 affiliations missing for 4-10 % of papers (OpenAlex had none for them); author lists come from Crossref and are complete where deposited.
- 2022-2026 papers without session: 5 / 29 / 19 / 5 / 10 (2026 / 2025 / 2024 / 2023 / 2022); the advanced-packaging atlas's fuzzy title join to the programs did not match them.
- Expected counts for 2019 and 2021 are lower bounds only ("over 350"); 2020 is an advance-program estimate. The Xplore ToC for 2016-2021 was not read (JavaScript page); the Crossref deposit per proceedings is taken as the ToC equivalent (assumption, not verified page by page).
- 2026: 416 papers vs the program's "approximately 450"; the Xplore ToC (424 items) is the reference, the program number is approximate.
- One 2024 record has no OpenAlex id (abstract present from Xplore).
