# Conference pool: gap fill and coverage audit 2016-2025 (catalog agent D)

DevLog-043, D1760. Run 2026-12-18/19 (UTC 2026-12-19). Metadata only: Crossref and OpenAlex counts (generic
User-Agent, shared rate limits), official Curran Associates proceedings tables of contents (webtoc PDFs, one fetch
each). Config: `config/literature/venues_conf_d.yaml`. Pool files: `cache/literature/pool/conferences_<key>_<year>.jsonl`
(git-ignored). Request log: `logs/litfetch_2026-12-19.jsonl`; run log: `logs/catalog_d_2026-12-19T0715Z.log`.

## 1. Gap harvest

ECOC 2016, 2022 and 2024 have no DOI in any registry: the papers sit in IEEE Xplore without DOIs (2016 VDE, 2022
Optica copyright, 2024 VDE ITG-Fachbericht 317). Crossref (IEEE, IET, Optica prefixes; container-title queries and
facets) and OpenAlex (source S4306418339 by year; title search for two known 2024 papers) return nothing for 2022 and
2024 and only 32 DOI-less works for 2016. These venue-years were built from the official Curran tables of contents
(route `api: toc`: title, authors, start page, paper code; no abstract, no DOI; uid `ecoc-toc:<year>:p<page>`).

| venue-year | key | harvested | expected (official) | route | source | notes |
|---|---|---|---|---|---|---|
| ECOC 2024 | ecoc_toc2024 | 516 | 516 | ToC | [Curran 078031](https://www.proceedings.com/content/078/078031webtoc.pdf) (ISBN 979-8-3313-1074-5, pp. 1-1988) | 2 entries print no page (uid by index); 13 titles lose symbol glyphs (lambda, Greek letters) in the ToC text layer; 507 with paper code |
| ECOC 2022 | ecoc_toc2022 | 456 | 456 | ToC | [Curran 066795](https://proceedings.com/content/066/066795webtoc.pdf) (IEEE CFP22425-POD, pp. 1-1818) | no paper codes in this ToC |
| ECOC 2016 | ecoc_toc2016 | 427 | 427 | ToC | [Curran 033392](https://www.proceedings.com/content/033/033392webtoc.pdf) (ISBN 978-1-5108-3574-0, pp. 1-1265) | titles in capitals as printed; 30 of the 32 OpenAlex records of `conferences_ecoc_2016` match by title (dedupe in S2) |
| GFP 2020 | - | 0 | 0 | - | Crossref container titles: 16th GFP = 2019, 17th GFP = 2021 ([Curran 062189](https://proceedings.com/content/062/062189webtoc.pdf), "2021 IEEE 17th International Conference on Group IV Photonics") | not held |
| GFP 2022 | - | 0 | N/A | - | no Crossref container, no OpenAlex works; the IEEE Silicon Photonics Conference (successor) starts 2023 | no edition found |
| ECOC 2017-2021 | - | - | - | - | all within 2 % of the official ToC count (table below) | nothing to fill |

Parser checks on every ToC: start pages strictly increasing, every page gap above 6 pages read by hand (long invited
talks), all entries carry authors. The ToC parser and the fetched PDFs are agent helpers outside the repo; if the ToC
route is adopted for more venue-years it should become a script.

## 2. Coverage audit 2016-2025

Pool records = lines in the pool files of the venue-year; unique = deduped by DOI (records without DOI counted once
each). Coverage = unique / official count where an official ToC count was found, else unique / Crossref deposit count
(marked "Crossref", publisher deposits of the container in that publication year, IEEE containers include front matter
items). Abstract % over unique records. Flag: below 85 % of the reference, or a structural issue.

| venue | year | pool lines | unique | with abstract | official count (source) | Crossref deposits | coverage | flag |
|---|---|---|---|---|---|---|---|---|
| OFC | 2016 | 679 | 679 | 100 % | N/A | 657 + 18 postdeadline | 100 % (Crossref) | |
| OFC | 2017 | 739 | 739 | 99.6 % | N/A | 708 + 29 postdeadline | 100 % (Crossref) | |
| OFC | 2018 | 735 | 735 | 99.7 % | N/A | 704 + 29 postdeadline | 100 % (Crossref) | |
| OFC | 2019 | 648 | 648 | 99.8 % | N/A | 623 + 21 postdeadline | 100 % (Crossref) | |
| OFC | 2020 | 666 | 666 | 100 % | 659 ([Curran 054167](https://proceedings.com/content/054/054167webtoc.pdf)) | 645 + 21 postdeadline | 101 % | |
| OFC | 2021 | 624 | 624 | 100 % | N/A | 624 | 100 % (Crossref) | |
| OFC | 2022 | 531 | 531 | 100 % | N/A | 531 | 100 % (Crossref) | |
| OFC | 2023 | 651 | 651 | 100 % | N/A | 651 | 100 % (Crossref) | |
| OFC | 2024 | 765 | 765 | 100 % | 707 ([Curran 074667](https://proceedings.com/content/074/074667webtoc.pdf)) | 765 | 108 % | |
| OFC | 2025 | 785 | 785 | 100 % | N/A | 758 + 27 postdeadline | 100 % (Crossref) | |
| CLEO | 2016 | 2108 | 2108 | 99.8 % | N/A | 2106 | 100 % (Crossref) | |
| CLEO | 2017 | 1736 | 1736 | 99.8 % | N/A | 1728 | 100 % (Crossref) | |
| CLEO | 2018 | 2011 | 2011 | 100 % | N/A | 2005 | 100 % (Crossref) | |
| CLEO | 2019 | 2712 | 2712 | 94.4 % | N/A | 1578 (Optica) | 100 % (Crossref) | duplicates: 1134 IEEE twin records (DOI 10.23919/cleo.2019.*) of the Optica papers; 1669 unique titles |
| CLEO | 2020-2025 | 1844, 1770, 1899, 1704, 1907, 1553 | same | 100 % | N/A | same (harvested from Crossref, count-checked) | 100 % (Crossref) | |
| ECOC | 2016 | 459 | 429 by title | 2.8 % | 427 ([Curran 033392](https://www.proceedings.com/content/033/033392webtoc.pdf)) | 0 (no DOIs) | 100 % (after this run; 7.5 % before) | no abstracts (ToC route) |
| ECOC | 2017 | 420 | 420 | 99.5 % | 418 ([Curran 039246](https://www.proceedings.com/content/039/039246webtoc.pdf)) | 421 | 100 % | |
| ECOC | 2018 | 475 | 475 | 99.6 % | 473 ([Curran 041819](https://www.proceedings.com/content/041/041819webtoc.pdf)) | 476 | 100 % | |
| ECOC | 2019 | 403 | 403 | 36.5 % | 405 ([Curran 056168](https://www.proceedings.com/content/056/056168webtoc.pdf)) | 415 (IET, 0 with abstract) | 99.5 % | abstracts 36.5 %: IET deposits none, OpenAlex has 147 |
| ECOC | 2020 | 303 | 303 | 99.3 % | 297 ([Curran 057762](https://www.proceedings.com/content/057/057762webtoc.pdf)) | 304 | 102 % | |
| ECOC | 2021 | 278 | 278 | 100 % | 278 ([Curran 061181](https://proceedings.com/content/061/061181webtoc.pdf)) | 278 | 100 % | |
| ECOC | 2022 | 456 | 456 | 0 % | 456 ([Curran 066795](https://proceedings.com/content/066/066795webtoc.pdf)) | 0 (no DOIs) | 100 % (after this run; 0 before) | no abstracts (ToC route) |
| ECOC | 2023 | 451 | 451 | 100 % | 441 ([Curran 074378](https://www.proceedings.com/content/074/074378webtoc.pdf)) | 451 (IET 2023 issue 34) | 102 % | |
| ECOC | 2024 | 516 | 516 | 0 % | 516 ([Curran 078031](https://www.proceedings.com/content/078/078031webtoc.pdf)) | 0 (no DOIs) | 100 % (after this run; 0 before) | no abstracts (ToC route) |
| ECOC | 2025 | 533 | 533 | 100 % | 533 ([Curran 083171](https://www.proceedings.com/content/083/083171webtoc.pdf)) | 533 | 100 % | |
| IPC | 2016 | 369 | 369 | 98.9 % | 369 ([Curran 033028](https://www.proceedings.com/content/033/033028webtoc.pdf)) | 374 | 100 % | |
| IPC | 2017 | 303 | 303 | 98.3 % | N/A | 323 | 94 % (Crossref) | |
| IPC | 2018 | 253 | 253 | 97.2 % | N/A | 255 | 99 % (Crossref) | |
| IPC | 2019 | 204 | 204 | 99.5 % | N/A | 208 | 98 % (Crossref) | |
| IPC | 2020 | 340 | 340 | 99.1 % | N/A | 348 | 98 % (Crossref) | |
| IPC | 2021 | 254 | 254 | 98.0 % | N/A | 255 | 100 % (Crossref) | |
| IPC | 2022 | 297 | 297 | 99.7 % | N/A | 302 | 98 % (Crossref) | |
| IPC | 2023 | 295 | 295 | 99.3 % | N/A | 299 | 99 % (Crossref) | |
| IPC | 2024 | 305 | 305 | 98.7 % | 301 ([Curran 077928](https://www.proceedings.com/content/077/077928webtoc.pdf)) | 308 | 101 % | |
| IPC | 2025 | 345 | 345 | 98.8 % | N/A | 348 | 99 % (Crossref) | |
| GFP | 2016 | 91 | 91 | 96.7 % | N/A | 94 | 97 % (Crossref) | |
| GFP | 2017 | 90 | 90 | 97.8 % | N/A | 96 | 94 % (Crossref) | |
| GFP | 2018 | 61 | 61 | 98.4 % | 72 papers with a proceedings page, 82 program entries ([Curran 041314](https://www.proceedings.com/content/041/041314webtoc.pdf)) | 63 | 85 % (84.7 %) vs ToC; 97 % vs Crossref | below 85 % of the ToC: IEEE deposited only 63 items, so the gap is at the publisher, not the harvest |
| GFP | 2019 | 134 | 134 | 95.5 % | N/A | 165 | 81 % (Crossref) | below 85 %: the OpenAlex source lacks 31 Crossref items of the container |
| GFP | 2020 | 0 | 0 | - | not held | - | - | |
| GFP | 2021 | 93 | 93 | 95.7 % | 89 papers + 15 talks without paper ([Curran 062189](https://proceedings.com/content/062/062189webtoc.pdf)) | 94 | 104 % | |
| GFP | 2022 | 0 | 0 | - | N/A (no edition found) | 0 | - | |
| SiPhotonics | 2023 | 77 | 77 | 96.1 % | N/A | 79 | 97 % (Crossref) | |
| SiPhotonics | 2024 | 129 | 129 | 99.2 % | N/A | 131 | 98 % (Crossref) | |
| SiPhotonics | 2025 | 84 | 84 | 96.4 % | N/A | 86 | 98 % (Crossref) | |
| APC | 2016 | 384 | 384 | 98.2 % | N/A | 384 | 100 % (Crossref) | |
| APC | 2017 | 329 | 329 | 97.3 % | N/A | 329 | 100 % (Crossref) | |
| APC | 2018 | 806 | 806 | 98.9 % | N/A | 807 | 100 % (Crossref) | |
| APC | 2019 | 168 | 168 | 100 % | N/A | 168 | 100 % (Crossref) | |
| APC | 2020-2025 | 465, 261, 693, 155, 361, 264 | same | 99.6-100 % | N/A | same (harvested from Crossref) | 100 % (Crossref) | 2023 (155) and 2019 (168) are small congress years at the publisher too |
| ACP | 2016 | 575 | 575 | 99.7 % | N/A | 575 | 100 % (Crossref) | |
| ACP | 2017 | 615 | 615 | 99.5 % | N/A | 615 | 100 % (Crossref) | |
| ACP | 2018 | 595 | 595 | 100 % | N/A | 596 | 100 % (Crossref) | |
| ACP | 2019 | 0 | 0 | - | N/A | 0 (no Optica or IEEE container) | 0 % | missing venue-year (held in Chengdu; published by OSA per a university record, not DOI-registered as far as Crossref shows) |
| ACP | 2020-2021 | 524, 497 | same | 100 % | N/A | same (harvested from Crossref) | 100 % (Crossref) | |
| ACP | 2022 | 562 | 562 | 99.6 % | N/A | 567 | 99 % (Crossref) | |
| ACP | 2023-2024 | 616, 637 | same | 100 % | N/A | same (harvested from Crossref) | 100 % (Crossref) | |
| ACP | 2025 | 669 | 669 | 100 % | N/A | 669 | 100 % (Crossref) | |
| CLEO-PR | 2017 | 525 | 525 | 99.6 % | N/A | 526 | 100 % (Crossref) | |
| CLEO-PR | 2018 | 737 | 737 | 99.9 % | 738 ([Curran 048326](https://www.proceedings.com/content/048/048326webtoc.pdf)) | 737 (Optica) | 100 % | |
| CLEO-PR | 2020 | 487 | 487 | 100 % | N/A | 487 | 100 % (Crossref) | |
| CLEO-PR | 2022 | 1465 | 1465 (829 by title) | 99.6 % | 805 (IEEE edition, [Curran 073153](https://proceedings.com/content/073/073153webtoc.pdf)) | 811 IEEE + 654 Optica | 103 % by title | duplicates: 636 titles in both the IEEE and the Optica container |
| CLEO-PR | 2024 | 547 | 547 | 98.7 % | N/A | 547 | 100 % (Crossref) | |
| CLEO-PR | 2019, 2021, 2023, 2025 | 0 | 0 | - | N/A | - | - | even-year cadence since 2018 (Optica news release 2018); a 2019 / 2021 / 2023 / 2025 edition was not checked further |
| IEDM | 2016-2018 | 235, 228, 235 | same | 98.7-99.1 % | N/A | 236, 229, 236 | 100 % (Crossref) | |
| IEDM | 2019 | 243 | 243 | 98.8 % | 239 ([Curran 052642](https://proceedings.com/content/052/052642webtoc.pdf)) | 245 | 102 % | |
| IEDM | 2020-2023 | 232, 223, 229, 231 | same | 98.7-100 % | N/A | 234, 223, 230, 231 | 99-100 % (Crossref) | |
| IEDM | 2024 | 277 | 277 | 99.6 % | 277 ([Curran 078855](https://www.proceedings.com/content/078/078855webtoc.pdf)) | 277 | 100 % | |
| IEDM | 2025 | 298 | 298 | 100 % | N/A | 298 | 100 % (Crossref) | |
| VLSI | 2016 | 98 | 98 | 98.0 % | N/A | 98 (Technology) | 100 % (Crossref) | Technology only, see Circuits row |
| VLSI | 2017 | 94 | 94 | 90.4 % | N/A (two-column program ToC, [Curran 035424](https://www.proceedings.com/content/035/035424webtoc.pdf), not countable reliably) | 99 (Technology) | 95 % (Crossref) | Technology only |
| VLSI | 2018 | 90 | 90 | 98.9 % | N/A | 90 (Technology) | 100 % (Crossref) | Technology only |
| VLSI | 2019 | 100 | 100 | 91.0 % | N/A | 108 (Technology) | 93 % (Crossref) | Technology only |
| VLSI | 2020 | 104 | 104 | 98.1 % | N/A | 108 (Technology) | 96 % (Crossref) | Technology only |
| VLSI | 2021 | 53 | 53 | 100 % | 107 (Technology, [Curran 060063](https://www.proceedings.com/content/060/060063webtoc.pdf)) | 0 (Technology papers have no DOI) | 50 % | below 85 %: no DOIs; the pool holds 53 DOI-less OpenAlex works |
| VLSI Circuits | 2016-2021 | 0 | 0 | - | N/A | 2019: 140, 2020: 125, 2021: 140 (2016-2018 not probed) | 0 % | separate symposium until 2022; not in the configured OpenAlex sources |
| VLSI | 2022-2024 | 214, 239, 249 | same | 96.7-100 % | N/A | 215, 241, 249 (joint Technology and Circuits) | 99-100 % (Crossref) | |
| VLSI | 2025 | - | - | - | - | - | - | catalog agent A's scope |

## 3. Venue-years below 85 % or otherwise in need of work, and how to re-harvest

1. VLSI Circuits 2016-2021 (0 records): Crossref unit with `crossref_filter_by_year` on the container titles
   ("2021 Symposium on VLSI Circuits", "2020 IEEE Symposium on VLSI Circuits", "2019 Symposium on VLSI Circuits", 2016-2018
   to be read off one DOI each) and `enrich: openalex` (IEEE deposits no abstracts).
2. VLSI Technology 2021 (53 of 107): no DOIs. Same ToC route as ECOC 2022 / 2024 from Curran 060063 (parsed: 107
   entries, pages monotonic), then dedupe against the 53 OpenAlex records by title; or OpenAlex title search per paper.
3. GFP 2019 (134 of 165 Crossref items): Crossref unit, container "2019 IEEE 16th International Conference on Group IV
   Photonics (GFP)", `enrich: openalex`, new key (e.g. `gfp_cr2019`).
4. ACP 2019 (0): no DOI registration found; find the official ToC (Optica or Curran) and use the ToC route.
5. ECOC 2016 / 2022 / 2024 abstracts (0 %) and ECOC 2019 abstracts (36.5 %): no API source has them; score these on
   title + authors, or fill abstracts only for the shortlisted papers at retrieval time.
6. CLEO 2019 and CLEO-PR 2022 (not low, duplicated): no re-harvest; the S2 dedupe must merge the IEEE twins
   (10.23919/cleo.2019.*, CLEO-PR 2022 IEEE container) with the Optica records by title.
7. Optional top-ups (94-95 % of Crossref): IPC 2017 (303 of 323), GFP 2017 (90 of 96), VLSI Technology 2017 / 2019
   (94 of 99, 100 of 108): Crossref container units with `enrich: openalex`; part of each gap is front matter.
8. GFP 2018 (61 of 72 ToC papers) is a publisher-side gap (63 Crossref items); nothing to re-harvest.

## Requests

Crossref: about 330 requests on 2026-12-19 UTC across all agents sharing the host (this agent: about 150, at most 1 per
second through the shared lock). OpenAlex: 5 requests by this agent (2 source searches, 2 title searches, 1 source
search for GFP); no enrichment run, so the `--stop-at-usd 0.05` cap was not reached (all-agent cost at hand-off
$0.022). Single-page fetches: 15 Curran webtoc PDFs, 1 Curran product page, 1 VDE page (redirect to TIB, not
followed), 1 VDE asset (HTTP 404); dblp answered with a bot challenge, so dblp was not used.

## Re-harvest 2026-12-19

Items 1-4 of section 3 run; optional top-ups (item 7) skipped. Config keys added to `config/literature/venues_conf_d.yaml`:
`vlsic_cr`, `gfp_cr2019` (Crossref container units, `enrich: openalex`), `vlsit_toc2021`, `acp_toc2019` (ToC route).
Harvester log: `logs/lit_harvest_crossref_conferences_20261218T231551.log`. OpenAlex enrichment ran with
`--stop-at-usd 0.05`; all-agent OpenAlex cost after the run: $0.0232.

| venue-year | key | records | expected | with abstract | route | notes |
|---|---|---|---|---|---|---|
| VLSI Circuits 2021 | vlsic_cr | 140 | 140 (Crossref "2021 Symposium on VLSI Circuits") | 136 | Crossref + OpenAlex enrich | 31 titles also printed in the VLSI Technology 2021 ToC (joint sessions) |
| VLSI Circuits 2020 | vlsic_cr | 125 | 125 (Crossref "2020 IEEE Symposium on VLSI Circuits") | 120 | same | |
| VLSI Circuits 2019 | vlsic_cr | 140 | 140 (Crossref "2019 Symposium on VLSI Circuits") | 131 | same | |
| VLSI Circuits 2018 | vlsic_cr | 113 | 113 (Crossref "2018 IEEE Symposium on VLSI Circuits") | 112 | same | |
| VLSI Circuits 2017 | vlsic_cr | 144 | 144 (Crossref "2017 Symposium on VLSI Circuits") | 137 | same | |
| VLSI Circuits 2016 | vlsic_cr | 108 | 108 (Crossref "2016 IEEE Symposium on VLSI Circuits (VLSI-Circuits)") | 106 | same | Crossref counts include front-matter items; no official program count fetched (N/A) |
| VLSI Technology 2021 | vlsit_toc2021 | 107 | 107 ([Curran 060063](https://www.proceedings.com/content/060/060063webtoc.pdf)) | 0 | ToC | all 53 DOI-less OpenAlex records of `conferences_vlsi_2021` match a ToC title (35 exact after normalization, 18 at similarity > 0.85: sub/superscript spacing); coverage 50 % -> 100 % |
| GFP 2019 | gfp_cr2019 | 165 | 165 (Crossref container "2019 IEEE 16th International Conference on Group IV Photonics (GFP)") | 128 | Crossref + OpenAlex enrich | superset of the 134 records of `conferences_gfp_2019` (all 134 DOIs included); 31 new, of which 1 is front matter ("Committees"); coverage 81 % -> 100 % of Crossref |
| ACP 2019 | acp_toc2019 | 574 | 574 ([Curran 052755](https://proceedings.com/content/052/052755webtoc.pdf), IEEE CFP1939B-POD, OSA copyright, pp. 1-1675) | 0 | ToC | not in Crossref (no ACP container in the 2019 Optica facet, no IEEE container) or OpenAlex; authors separated by ";" in this ToC; titles in capitals |

ToC route in the repo: `scripts/conf_toc_parse.py` (config venues with `api: toc`; checks the cached PDF's sha256,
runs `pdftotext -layout`, writes pool-format JSONL via a .part file, never overwrites). The five ToC PDFs are cached at
`cache/literature/conf_toc/` (git-ignored); URL and sha256 of each are in its config entry. Checks: ruff check and ruff
format --check pass (`uv run --offline python -m ruff ...`), mypy clean. Regeneration of ECOC 2024 / 2022 / 2016 with
the committed script into a scratch directory (`--harvested-on 2026-12-18`, the date of the first build) is
byte-identical to the three pool files (cmp). The pool files were not rewritten.

Updated status of the section 3 list: items 1-4 closed; item 5 (abstracts of the ToC-route venue-years, now also VLSI
Technology 2021 and ACP 2019) and items 6-8 unchanged.
