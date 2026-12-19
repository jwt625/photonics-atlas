# Conference catalog coverage, group A: ISSCC 2016-2026, VLSI Symposium 2025-2026, IEDM 2026

Harvested 2026-12-19 (UTC) for DevLog-043 (D1760). Config: `config/literature/venues_conf_a.yaml` (probe results in its
header). Pool files (git-ignored): `cache/literature/pool/conferences_{isscc,isscc_cr,vlsi_2025on,vlsi_2025on_cr}_<year>.jsonl`,
`cache/literature/pool/conferences_iedm_2026_program_2026.jsonl`. Run logs: `logs/cat_a_openalex_20261219T070224Z.log`,
`logs/cat_a_crossref_20261219T070707Z.log`. OpenAlex cost: day total for all agents $0.0218 (UTC 2026-12-19) at the end of these runs.

Columns: harvested = records in the pool (whole program: papers, plenaries, session overviews, tutorials, short
courses, forums, some front matter); paper-like = harvested minus session overviews, tutorials, short courses, forums,
panels, front matter and committee items (title rules); expected = official accepted / presented regular papers
(excludes plenaries and invited extras, so paper-like above 100 % is expected). Coverage = paper-like / expected.

| Venue-year | Harvested | With abstract | Paper-like (with abstract) | Expected official | Source of expected count | Coverage | Route | Problems |
|---|---|---|---|---|---|---|---|---|
| ISSCC 2026 | 343 | 283 | 272 (269) | 257 accepted | organizers' briefing as reported by https://pc.watch.impress.co.jp/docs/column/semicon/2080647.html and https://sme.sustech.edu.cn/en/index/news/neiye/id/211.html (secondary) | 106 % | OpenAlex S4210210374 | 7 Crossref-only items are front matter |
| ISSCC 2025 | 328 | 297 | 259 (259) | 246 accepted | EE Times Japan, https://eetimes.itmedia.co.jp/ee/articles/2412/02/news047_2.html (secondary, via search) | 105 % | OpenAlex | 11 Crossref-only items are front matter |
| ISSCC 2024 | 319 | 297 | 245 (244) | 234 accepted | EE Times Japan, https://eetimes.itmedia.co.jp/ee/articles/2311/28/news061_2.html (secondary, via search) | 105 % | OpenAlex + 1 Crossref DOI (isscc_cr) | paper 15.4 (10.1109/isscc49657.2024.10454360) not in OpenAlex: no abstract |
| ISSCC 2023 | 281 | 264 | 211 (210) | N/A (Asia 99 -> 129 only) | press kit not found (404 at the press-kit URL pattern); EE Times Japan https://eetimes.itmedia.co.jp/ee/spv/2301/23/news088_2.html gives regional figures only | N/A | OpenAlex | expected count missing; Crossref container (288) fully contained apart from 7 front-matter items |
| ISSCC 2022 | 283 | 279 | 216 (213) | 200 accepted | EE Times Japan (same page, 2022 summary) | 108 % | OpenAlex | none |
| ISSCC 2021 | 280 | 276 | 206 (205) | 195 papers in 35 sessions | ISSCC 2021 press kit (https://brass-cello-lj3p.squarespace.com/s/isscc2021press_kit_110620.pdf) | 106 % | OpenAlex | 4 short courses carry a 2020 DOI stem (isscc42613.2020.*) but belong to 2021 |
| ISSCC 2020 | 276 | 249 | 212 (211) | 197 papers in 34 sessions | ISSCC 2020 press kit (https://brass-cello-lj3p.squarespace.com/s/2020-Press-Kit.pdf) | 108 % | OpenAlex | Crossref container holds only 260; OpenAlex has 27 more |
| ISSCC 2019 | 269 | 254 | 206 (204) | 197 papers in 30 sessions | ISSCC 2019 press kit (https://brass-cello-lj3p.squarespace.com/s/2019-Press-Kit.pdf) | 105 % | OpenAlex | 5 paratext works dropped by type filter |
| ISSCC 2018 | 275 | 273 | 209 (208) | 202 papers in 30 sessions | ISSCC 2018 press kit (https://brass-cello-lj3p.squarespace.com/s/2018-Press-Kit.pdf) | 103 % | OpenAlex | Crossref container holds only 231; 7 paratext works dropped |
| ISSCC 2017 | 273 | 269 | 211 (210) | 206 papers in 29 sessions | ISSCC 2017 press kit (https://brass-cello-lj3p.squarespace.com/s/2017-Press-Kit.pdf) | 102 % | OpenAlex | none |
| ISSCC 2016 | 268 | 264 | 210 (208) | 202 papers | ISSCC 2016 press kit (https://brass-cello-lj3p.squarespace.com/s/2016-Press-Kit.pdf; figure from the search snippet, file not opened) | 104 % | OpenAlex | 2 records without DOI are Japanese-title translations (openalex:W3115755141, W3162556835), likely duplicates |
| VLSI 2026 | 255 | 255 | 255 (255) | 237 accepted (technology 99 + circuits 138) | EE Times Japan https://eetimes.itmedia.co.jp/ee/spv/2605/08/news043_2.html (total); circuits 138: https://pc.watch.impress.co.jp/docs/column/semicon/2118509.html | 108 % | OpenAlex S4306421008\|S7407086820\|S4363605407 | Crossref container (255) identical |
| VLSI 2025 | 272 | 265 | 271 (265) | about 250 (circuits 146 + technology 104) | circuits 146: pc.watch page above; technology 104: Mynavi https://news.mynavi.jp/techplus/article/vlsi2026-3/ (search summary, page not opened) | about 108 % | OpenAlex + 2 Crossref DOIs (vlsi_2025on_cr) | the 2 Crossref-only papers have no abstract; the other 10 Crossref-only items are program / front matter |
| IEDM 2026 | 279 | 279 | 279 (279) | 276 papers + 3 keynotes in 41 paper sessions | official technical program PDF, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf ("as of November 24, 2026"); 275 + 1 late news per a post-event summary (search, secondary) | 100 % | program_only (PDF parse) | not in Crossref or OpenAlex yet; no DOIs |

## Notes

- Route choice. IEEE deposits no abstracts in Crossref for these proceedings, so OpenAlex source-years are the primary
  route (abstracts on 97-100 % of paper-like records). Each venue-year's DOI set was cross-checked against the Crossref
  container-title list (rows=1000 pages, 2026-12-19): ISSCC 2016-2017 and 2021-2026 and VLSI 2025-2026 Crossref sets
  are contained in the OpenAlex sets except front matter and 3 papers (filled by the Crossref keys `isscc_cr`,
  `vlsi_2025on_cr`; OpenAlex has no record for these DOIs, so they have no abstract). ISSCC 2018-2020 Crossref
  containers are smaller than OpenAlex (231 / 255 / 260 against 275 / 269 / 276): other container-title variants; the
  OpenAlex set covers the press-kit paper counts.
- ISSCC types kept: conference-paper and conference-abstract (the latter are tutorials, short courses and evening
  sessions, 1-18 per year); paratext (12 in 2018-2019) dropped. Front matter that OpenAlex types as conference-paper
  (session overviews, covers, committees, forums) stays in the pool; the prefilter should drop it by title (rules in
  the paper-like column).
- ISSCC 2023 has no official count found within the page budget (press kit URL pattern returns 404; dblp refused
  automated access with a bot challenge and was not retried). Given the Crossref containment and the 2022 / 2024
  ratios, the 2023 set is very likely complete, but this is not verified against an official count.
- IEDM 2026: Crossref (container "2026 IEEE International Electron Devices Meeting (IEDM)") and OpenAlex (source
  S4210168112, from 2026-01-01) return 0 on 2026-12-19. The official program PDF (one static document, 132 numbered
  pages) was parsed into 279 records (`uid` program:iedm2026:<session>-<n>, `program_only: true`, `paper_number`,
  `session`; title, authors, affiliations of all authors, abstract; no DOI, `publication_date` 2026-12-12 = first
  conference day). Per-session counts match a text grep of the same PDF exactly. Keynote records (1-1 to 1-3) carry
  speaker and company only. Known parse limits: a few title glyphs from the PDF font map (e.g. "cm⊃2]" for cm^2 in
  26-4); affiliation splitting relies on superscript indices. The file name does not collide with the harvester unit
  `conferences_iedm_2026_2026.jsonl`, so `lit_harvest_openalex.py --only iedm_2026` can be rerun once Xplore publishes
  the digest (usually some weeks after the meeting); then match program records to DOIs by title and retire the
  program file.
- Rerun note: run the OpenAlex harvester on this config with `--only isscc,vlsi_2025on,iedm_2026` (it does not skip
  `api: crossref` venues).
- Photonics-relevant content seen while checking (not scored): IEDM 2026 sessions 8 (Integrated Photonics and Single
  Photon Devices, 7 papers) and 26 (Emerging Photonic Devices, 7 papers); ISSCC has optical-transceiver sessions most
  years (e.g. 2024 session 18, High-Performance Optical Transceivers).
