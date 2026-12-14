---
title: Audit of talk batch talk_p1_chambers (repp2026_1_1_chambers, Chambers, NVIDIA keynote, IEEE REPP 2026)
date: 2026-12-13
mode: read-only
patch: data/_staging/talks/talk_p1_chambers/audited/ (corrected copies of the batch CSVs)
---

# Audit: talk_p1_chambers

Every finding checked against text.md and its slide PNG; slides 17 and 18 re-rendered from source.pdf page 9 at
300 dpi for the charts; every skipped slide looked at (1-10, 12-15, 21-37, 39-46). Corrected batch: 14 findings,
6 citations (unchanged), summary fixed; `talk_merge_staging.py --dry-run` 0 errors.

## Verdicts (20 staged)

| verdict | n | findings |
|---|---|---|
| ok | 7 | f01, f02, f13, f15, f18, f19, f20 |
| imprecise (fixed) | 7 | f06, f08, f09, f12, f14, f16, f17 |
| wrong: out of scope under the route rule (removed) | 6 | f03, f04, f05, f07, f10, f11 |

Summary imprecise (fixed). Citations 6 / 6 ok (printed, locators, route). All 20 locators correct. After the patch:
14 findings (roadmap 5, lesson 4, test_method 3, performance_value 2; speaker_statement 12, relayed 2).

## Rulings on the four questions

- (a) Slide 17 non-optical rows (NVLink 5/6/7 electrical bandwidth, Spectrum5 51T, CX8 800G, CX9 1600G): not this
  atlas as standalone rows; the slide marks none of them optical. Removed; the baseline is carried in the CPO rows
  (f06 notes, f08 statement and notes).
- (b) Slide 18 MTBF: right chart, 1 / 10 / 100 / 1000 dppm per year points sit exactly on the 1E+00 / 1E-01 / 1E-02 /
  1E-03 day gridlines ("about 1 day at 1 dppm/year" exact). Left chart: "1 year / 1 month / 1 week" are axis reference
  ticks, not gridlines; 10 dppm/year at the 1-year tick height (about 360 d measured vs 365 d for MTBF = 1 / (100,000
  x rate)), 500 dppm/year at the 1-week tick, 100 dppm/year slightly above the 1-month tick. Values right, wording
  fixed. Basis speaker_statement right (charts labelled "Theoretical", no source line).
- (c) Slide 19 relayed (printed source line, Hammersley, Kinetic 2026); slide 20 has no source line but repeats the
  same 7-8x figure and 4 -> 32 -> 236 -> 1,713 sequence: numeric fields cleared on f16, number kept in the text, note
  says it repeats the cited model (entered once, on f15).
- (d) "102T / 204T" as Tb/s correct (aggregate switch capacity; printed form in notes; values stay as printed, not
  102.4 / 204.8 from outside knowledge).

## Changes

| finding | field | old -> new | why | slide |
|---|---|---|---|---|
| f03, f04, f05 | row | removed | NVLink 5/6/7 electrical bandwidth, not optical; folded into f06 notes | 17 |
| f07 | row | removed | Spectrum5 51T without CPO; folded into f08 as the baseline | 17 |
| f10, f11 | row | removed | CX8 / CX9 network adapter speeds, not optical, not reliability context | 17 |
| f06 | statement / notes | baseline contrast (Blackwell NVLink 5, Rubin NVLink 6 / 7 switches carry no CPO mark; no NVLink 8 bandwidth printed); notes list the printed baseline (1800 GB/s; 3600 GB/s; per GPU or per switch not printed) and "Feynman is dated 2028 on the speaker's platform timeline (slide 16)" | baseline after the removals; years given | 17, 16 |
| f08 | statement / notes | "double the 51T of the Blackwell-generation Spectrum5, which is shown without co-packaged optics"; notes: printed 102T read as Tb/s, Rubin generation 2026 / 2027 on slide 16 | baseline in the CPO row | 17, 16 |
| f09 | notes | printed 204T read as Tb/s; Feynman dated 2028 (slide 16) | years given | 17, 16 |
| f12 | statement / notes | "about a week at 500" (was "under a week at 1000"); ticks vs gridlines explained | reading of the chart | 18 |
| f14 | statement | "the defect rate of every component in the system matters as much as that of the silicon" | slide says "just as important"; old wording overstated | 18 |
| f16 | numbers / statement / condition / notes | numeric fields cleared; DVS left as printed, HTOL expanded; note on the repeated model | same number as the relayed slide-19 model; DVS expansion not on the slide | 20 |
| f17 | statement / notes | "a sketch shows a focused ion beam (FIB) hole cut to one die"; note: the FIB path targets the 3D-stacked die, not the photonics die | "FIB trenches" is a separate sample-prep bullet | 38 |
| summary | summary | backside power and die stacking block optical fault isolation; crowded packages (HBM, stacked dies, co-packaged optics) block backside access | the slides never say CPO blocks optical fault isolation | 23, 26, 38 |

## Misses added

None (slide 7 chart blank, embedded video; 14 GPU-count chart without printed values; 15 power context only; 25-26
and 42 optical fault isolation of silicon and packaging). The extractor's packaging-atlas list is accurate.

## Coordinator questions (rulings in DevLog-034)

1. Accept ruling (a)? Recommended: yes.
2. Renumber after removals? Recommended: keep the gaps (ids stay in slide order and traceable to this table).
3. f16 basis: speaker_statement with the number only in text (applied). Recommended: as applied.
4. DVS left unexpanded as printed. Recommended: keep unless a source expands it.
5. Citation types r05 "CAM 2026" (conference) and r01 "Kinetic 2026" (other): leave for the resolver.
6. f18 (slide 43, test-insertion Paretos): keep as system-level reliability context. Recommended: keep.
7. f01 (slide 11) prints "Co-Packaged" without "optics": keep; the statement says "co-packaged integration".
8. "Ethernet switch" in f08 / f09 identifies the product family, not printed on slide 17: keep.
9. REPORT.md counts stale after the patch (14 findings): noted here; the extractor's report stays as written.
