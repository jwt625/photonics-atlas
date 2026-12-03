# Modulator back-fill queue (DevLog-021 U21-3, P6)

Built 2026-12-02 by `scripts/scan_modulator_candidates.py`. Until 2026-12-02 the component distill rule kept modulator
results out of the lit and OFC corpora (they lived in the EO modulator atlas, now the `modulator` family). This folder
queues the lit / OFC papers whose modulator results were never entered, for later back-fill batches. Nothing is
distilled here; counts are candidate signals, not values.

## Files

| File | Rows | Content |
|---|---|---|
| `queue.csv` | 273 | queued papers (priority high / medium / low), sorted by priority then score |
| `scan_all.csv` | 2,911 | every scanned paper (queued, not_queued) plus the 54 OFC rows covered by EO papers (`status` = `covered_eo`, `same_as` = `eo:...`) |
| `eo_candidates_status.csv` | 228 | EO atlas candidate index (`data/eo/candidates.csv` minus `data/eo/papers.csv`) with match against `sources.csv` |

Run log: `logs/scan_modulator_candidates_20261202T215822.log` / `.jsonl` (earlier logs of the same day are the
calibration runs).

## Inputs (read-only)

- lit: `references/<paper_id>/text.md` for every `lit:` row of `data/registry/sources.csv` (2,234 rows, all with a
  text). The text cache is local-only and not in a git worktree: pass `--lit-dir <main checkout>/references`.
- ofc2026: `ofc_text_dir` of `config/inputs.yaml` (677 extracted texts). Of 830 `ofc2026:` rows: 54 have
  `same_as` = `eo:...` (marked `covered_eo`, not queued), 153 have no cached text (skipped), 623 scanned.
- EO candidates: `data/eo/candidates.csv` (463) minus `data/eo/papers.csv` (235) = 228.
- `data/components/components.csv` for existing rows per `source_id`.

## Method

Per paper, the body (text before the last reference-list heading, when that heading is in the second half of the
text) is searched for result terms. A hit needs the term plus a value with unit within a window (80 characters
before, 120 after; a hyphen between number and unit is allowed, e.g. "3.1-dB"):

| Term | Term regex (summary) | Value | Context needed within 250 chars (150 for eo_bw) |
|---|---|---|---|
| `vpil` | V_pi L, VπL, V_pi x L; also any bare `N V·cm` / `N V mm` value | V cm, V mm | none |
| `vpi` | V_pi, Vπ, half-wave voltage (not followed by L) | V, Vpp | none |
| `eo_bw` | EO / E/O / electro-optic / 3-dB / modulation bandwidth, S21, bandwidth | GHz | modulator, MZM, EAM, MRM, EML, IQM |
| `er` | extinction ratio, ER | dB | as above |
| `il` | insertion loss, on-chip loss | dB | as above |
| `mod_eff` | modulation depth / efficiency, EO tuning rate, "N % modulation" | dB, %, GHz/V, MHz/V, pm/V | modulat, electro-optic |
| `datarate` | N GBd / Gbaud / Gb/s / Gbps / Gbit/s | PAM, OOK, NRZ, QAM, QPSK, BPSK, eye, BER | modulator terms |

When the title names a modulator (modulator, EO / optical / intensity modulation, MZM, EAM, EML, EA-DFB,
electro-absorption, transmitter; not when the title is a photodetector / receiver / directly modulated laser title
without a modulator word), the paper itself counts as the modulator context. For `eo_bw`, a hit is dropped when a
photodiode / photodetector / PD / O/E / receiver / TIA word is within 100 characters and no modulator word is.

Each hit is classified:

- `ref`: dropped; reference-list entry (et al., vol., pp., doi:, journal abbreviations, "(2019)." at line end).
- `setup`: weight 0; commercial / off-the-shelf / external modulator, acousto-optic / AOM, vendor names, within 150
  characters.
- `cited`: a citation marker (`[12]`, `Ref. 3`, `<sup>12</sup>`) within 60 characters of the value, or >= 3 markers
  within 300 characters (introduction lists, comparison tables).
- `own`: everything else.

Score = sum over terms of weight x min(own hits, 4) (weights: vpil, vpi, eo_bw 3; er, datarate, mod_eff 1.5; il 1)
+ 0.3 x min(cited hits, 10) + 0.1 x min(modulator mentions, 30) + 4 if the title names a modulator. Strong terms:
vpil, vpi, eo_bw.

Flags (paper level):

| Flag | Rule | Cap |
|---|---|---|
| `review` | title has review / advances / progress / roadmap / tutorial / perspective / overview / introduction to / challenges / status / outlook / prospects / survey, or "Review Article" / "Invited Review" in the first 3,000 characters, or >= 90 distinct bracket citation numbers | low |
| `tuner_not_eo` | thermo-optic / heater / piezo / PZT / MEMS / NEMS / liquid crystal / opto-mechanical / stress-optic / phase-change terms >= 2 x EO-mechanism terms (electro-optic, Pockels, carrier depletion / injection, plasma dispersion, electro-absorption, QCSE, Franz-Keldysh, r33, p-i-n, PN junction, MOS capacitor, EAM) | low |
| `title_pd_or_laser` | title names a photodetector / photodiode / receiver / PD / APD / directly modulated laser / DML and no modulator word | low |
| `no_fabrication_terms` | fewer than 2 fabrication words (fabricat-, foundry, wafer, micrograph, SEM, lithograph-, etch-, tape-out, deposit-, bond-) | low |
| `no_eo_mechanism` | fewer than 2 EO-mechanism terms and no modulator word in the title | low |
| `no_modulator_in_title_or_abstract` | no modulator word in the title and none in the first 3,000 characters of the body | medium (needs >= 3 own strong hits, else low) |

Priority (defaults; all thresholds are script arguments):

| Priority | Rule |
|---|---|
| high | no flag, and either (title names a modulator, own strong hits >= 2, score >= 12) or (own hits on >= 2 distinct strong terms, own strong hits >= 4, score >= 12) |
| medium | no flag, own strong hits >= 1, score >= 6; or only the `no_modulator_in_title_or_abstract` flag with own strong hits >= 3, score >= 6 |
| low | own hits >= 1 and score >= 3 (also every flagged paper that passes this) |
| not queued | below that |

Suggested subtypes: the up-to-3 most frequent subtype patterns with >= 2 matches in the body (iq_mzm, mzm, ring,
cavity, eam, phase, free_space, other; mzm dropped when iq_mzm is present); `other` when none. These are hints for
the distiller, not class assignments.

Locators: `p.N` from the `<!-- page N -->` markers of lit texts; `p.~N` for OFC from the nearest preceding
`_page_N_` image reference (0-indexed in the extraction, shown 1-indexed), so OFC pages are approximate.

## Counts (final run)

| Corpus | Scanned | Covered by EO | No text | High | Medium | Low | Queued | Not queued |
|---|---|---|---|---|---|---|---|---|
| lit | 2,234 | - | 0 | 37 | 31 | 154 | 222 | 2,012 |
| ofc2026 | 623 | 54 | 153 | 2 | 4 | 45 | 51 | 572 |
| total | 2,857 | 54 | 153 | 39 | 35 | 199 | 273 | 2,584 |

Queued papers with existing component rows: high 29 / 39, medium 29 / 35, low 127 / 199. Of those, rows whose class
is `modulator.*` or whose label / notes mention "modulat" (e.g. the ring of a ring modulator distilled as a
resonator): high 25, medium 15, low 46 papers. No lit / OFC paper has a `modulator.*` row yet.

Low-bucket caps: `no_modulator_in_title_or_abstract` 119, `no_eo_mechanism` 82, `tuner_not_eo` 64,
`no_fabrication_terms` 40, `title_pd_or_laser` 24, `review` 17 (a paper can carry several).

Suggested subtypes in the high bucket: mzm 21, ring 15, phase 9, eam 6, other 5, iq_mzm 2.

## EO candidate index (228 not distilled)

- Cached in this repo (DOI / arXiv id / normalized-title match against `sources.csv`): 11 (10 by DOI, 1 by title).
  217 are not in this repo.
- Lit text cached: 9 (`lit:wang2018b`, `lit:abel2019`, `lit:mercante2018`, `lit:rakowski2020`, `lit:starnault2026`,
  `lit:xu2005`, `lit:alexander2024`, `lit:siew2021`, `lit:zhang2021f`); their queue status is in `backfill_status`
  (4 high, 1 medium, 3 low, 1 not queued).
- `liu2021a` matches `eo:liu2021` by DOI: the candidate duplicates an already distilled EO paper under another id.
- `dai2026` matches `ofc2026:Tu3C.6` by title; that OFC row has no cached text, so it was not scanned.
- Access guess of the 217 not cached: unknown 120, open_access 74, paywalled 21, arxiv 2.

## Spot check and calibration

Opened 54 queued papers (30 high, 12 medium, 12 low) and 8 not-queued papers in the final-run state; verdict =
does the paper report its own modulator result (EO / EA / carrier-based device it made or measured).

| Paper | Priority | Verdict | Basis |
|---|---|---|---|
| lit:wang2018b | high | own | TFLN MZM, Vπ, EO bandwidth, data rates |
| lit:chen2022d | high | own | TFLN modulator, Vπ 0.7 V, 45 GHz, 100 GBd |
| lit:sun2018a | high | own | Si microring modulator, VπL 0.52 V·cm, 50 GHz, PAM4 |
| lit:liao2005 | high | own | Si MZM, bandwidth and data rate |
| lit:baba2013 | high | own | Si ring modulator, VπL in abstract |
| lit:green2007 | high | own | Si MZM, VπL 0.36 V-mm |
| lit:liu2004 | high | own | Si MOS modulator, > 1 GHz, VπL |
| lit:liu2007 | high | own | Si depletion modulator, ~20 GHz, 30 Gb/s |
| lit:thomson2012 | high | own | Si modulator, 50 Gb/s, ER |
| lit:ferrotti2016 | high | own | Si MZMs with hybrid laser, E/O bandwidth, ER |
| lit:desiatov2019 | high | own | visible TFLN modulator, Vπ, VπL, 10 GHz |
| lit:wang2025a | high | own | TFLN MZM / PMs, RF Vπ, EO bandwidth |
| lit:li2026b | high | own | LT MZM, VπL, EO bandwidth |
| lit:sia2022 | high | own | foundry Si MZM / ring modulator wafer data |
| lit:abel2019 | high | own | BTO ring / MZM, VπL, EO response |
| lit:starnault2026 | high | own | TFLN MZMs of a circulator, Vπ, bandwidth |
| lit:kwon2020 | high | own | EAM on DBR laser, 3-dB bandwidth, ER |
| lit:sysak2008 | high | own | hybrid Si EAM, bandwidth, DC extinction |
| lit:izutsu1977 | high | own | LiNbO3 traveling-wave modulator, bandwidth |
| lit:mercante2018 | high | own | TFLN modulator, Vπ |
| lit:youngblood2014 | high | own | graphene modulator, modulation depth |
| lit:dostart2020a | high | own | Si ring modulators of an isolator, bandwidth, IL |
| lit:cheung2022 | high | own | MOSCAP ring modulators, VπL, 25 Gb/s |
| lit:haffner2015 | high | own | plasmonic MZM, IL, bandwidth |
| lit:suzuki1987 | high | own | DFB + EA modulator, 3-dB bandwidth |
| lit:chen2014a | high | own | Si / LN ring modulator, 5 GHz, ER |
| lit:melikyan2014 | high | own | plasmonic phase modulator, 65 GHz flat |
| lit:rabiei2002 | high | own | polymer ring modulator, > 2 GHz |
| ofc2026:M1B.2 | high | own | MRM array, 73 GHz, 36 pm/V |
| ofc2026:M2A.4 | high | own | MRM, 45 GHz, 27 pm/V, ER |
| lit:souleiman2024 | medium | own | EAM on tunable laser, ER 16 dB, 38 GHz |
| lit:chrysostomidis2025 | medium | own | BTO phase shifters, VπL |
| lit:giewont2019 | medium | own | foundry PDK MZM bandwidth, ER |
| lit:hsu2023 | medium | own | MOS-capacitor tuned Si rings, VπL |
| lit:stokowski2023 | medium | own | TFLN phase shifter Vπ |
| lit:blaicher2020 | medium | own | SiP IQ modulators in assembled engine, data rate, loss |
| ofc2026:W2A.13 | medium | own | Si MZM bandwidth before / after irradiation |
| lit:xiong2012 | medium | own | AlN ring modulator, 4.5 Gb/s |
| lit:zheng2023a | medium | own | Si-LN EO phase tuning, measured VπL |
| lit:wu2023a | medium | own | LN EO phase shifters, Vπ, ER |
| lit:krishnamoorthy2009 | medium | not own | projected ring-modulator design values in a systems paper |
| lit:gardes2005 | medium | not own | simulation-only modulator bandwidth |
| lit:xu2005 | low | own | Si ring modulator, 15 dB modulation (ranked low: few value-near-term hits) |
| lit:yu2013 | low | own | ring in forward bias, ER at 0.3 Gb/s |
| lit:marpaung2019 | low | not own | review (cited values) |
| lit:komljenovic2018 | low | not own | review |
| lit:iseghem2022 | low | not own | liquid-crystal phase shifter (not EO scope) |
| lit:yu2023a | low | not own | LCOS wavelength selective switch |
| lit:gao2025a | low | not own | simulated PIN phase shifter in a switch |
| lit:xu2008a | low | not own | resonance optical bandwidth, not a modulator |
| ofc2026:W1I.4 | low | not own | PON experiment with a 40 GHz IQ modulator in the setup |
| ofc2026:Th2A.61 | low | not own | radar system, signal bandwidth |
| ofc2026:W4J.3 | low | not own | ADC reception experiment, setup modulator |
| ofc2026:M2D.6 | low | not own | optical switch tested with a transmitter |
| lit:kaminow1975 | not queued | own (missed) | 1975 LiNbO3 strip modulator; values in power per bandwidth units |
| lit:acoleyen2012 | not queued | not EO | NEMS phase modulator (mechanical, `tuner_not_eo`) |
| lit:lim2014 | not queued | not own | foundry review |
| lit:rao2019 | not queued | not own | periodic poling, modulators only cited |
| lit:yanikgonul2021 | not queued | not own | avalanche photodetector, EO modulator in setup |
| lit:cheung2014 | not queued | not own | AWG |
| lit:rakowski2020 | not queued | not own (in text) | platform paper without modulator numbers in the text |
| lit:ma2024 | not queued | not own | directly modulated laser array (was high in a calibration run; fixed by the DML title rule) |

Measured precision (final rules, paper level): high 30 / 30 = 100 %; medium 10 / 12 = 83 %; low 2 / 12 = 17 %; all
checked queued papers 42 / 54 = 78 %. Not queued: 1 of 8 is a missed own-result paper (kaminow1975).

Calibration steps taken from the spot checks (each re-run over all corpora):

1. Reviews and thermo / piezo / liquid-crystal / MEMS tuner papers reached high on own-looking V_pi hits (e.g.
   jin2018, grottke2020, zhang2021f, marpaung2019): added the `review` and `tuner_not_eo` caps.
2. OFC system papers (PON, radar, ADC experiments) reached medium through setup modulator specs: added the
   `no_fabrication_terms`, `no_eo_mechanism` caps and the >= 3 strong-hit rule for `no_modulator_in_title_or_abstract`.
3. Own results were missed when the value preceded the term with a hyphen ("3.1-dB extinction ratio") or the
   modulator word was far from the value: allowed hyphens and let a modulator title supply the context.
4. A directly modulated laser transmitter reached high through the "transmitter" title rule: added DML / directly
   modulated / PD to the non-modulator title rule.

Known limits: pymupdf flattens superscript citation numbers, so many cited values in Nature-style papers count as
own (mitigated by the review cap, not removed); hit-level own / cited classification is noisier than the paper-level
verdict (e.g. an introduction statement counted as own in wang2018b); old scanned papers (1970s-1990s) are
under-counted; simulated-only values count as own hits; the high bucket favors papers whose title names a modulator,
so platform / PDK papers sit in medium.

## Re-run

`env -u VIRTUAL_ENV uv run --offline python scripts/scan_modulator_candidates.py --lit-dir <main checkout>/references`
(`--dry-run` writes nothing; `--limit N` scans N papers per corpus as a pilot; thresholds via `--high-strong`,
`--high-score`, `--med-strong`, `--med-score`, `--capped-med-strong`, `--low-own`, `--low-score`).

## Not cached yet (from the EO re-ingestion, 2026-12-02)

Papers whose data an EO-corpus review quotes; they are not in any local corpus. Cache, then ingest as modulator rows.

| paper | cited by | why |
|---|---|---|
| OFC 2024, paper M3K.4 | yamaguchi2026 (review), Fig. 1, ref. [5] | the review's modulator data (rows deleted from the review, D1015) |
| OFC 2025, paper Th4D.4 | yamaguchi2026 (review), Fig. 2, ref. [6] | same |
| OFC 2025, paper Tu2J.7 (Okuda et al.) | ohata2026 (invited review), ref. 8 | the review's headline modulator values |
| ECOC 2025, paper W.01.02.3 (Masuyama et al.) | ohata2026 (invited review), ref. 10 | same |
