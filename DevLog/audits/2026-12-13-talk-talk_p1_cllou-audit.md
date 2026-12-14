# Audit: talk_p1_cllou (2026-12-13)

Talk `repp2026_3_2_cllou`: Choon-Leong Lou (STAr Technologies), "Silicon Photonics Components and Modules Reliability - A New Paradigm for High-Volume Manufacturing", IEEE REPP 2026, 41 slides. The talk was audited by two fresh-context auditors working in parallel. Every in-scope row was checked against text.md and the slide PNGs, and charts were checked on high-dpi renders of the PDF that were deleted after use. Neither auditor edited the repo.

- Auditor A: findings on slides 1-22 (f01-f59), all citations, and the summary.
- Auditor B: findings on slides 23-41 (f60-f132).
- The brief miscounted the split as 68 / 64. The true split is 59 / 73, and both auditors covered their full ranges.

## Counts

| Part | in scope | ok | imprecise | wrong | removed | added |
|---|---|---|---|---|---|---|
| Findings, slides 1-22 | 59 | 49 | 10 | 0 | 0 | 3 (f201-f203) |
| Findings, slides 23-41 | 73 | 47 | 19 | 3 | 4 | 0 |
| Citations | 32 | 29 | 3 | 0 | 0 | 1 (r33, split from r25) |

- The audited batch holds 131 findings and 33 citations, merged with 0 errors.
- No number was wrong on either half.
- The slide 36 repeatability values match the native chart image.

## Findings changes, slides 1-22 (auditor A)

- **f06:** adds germanium photodiodes (slide 8 prints 56-400 Gb/s for the Ge PD too); families modulator;photodetector.
- **f08:** the grating-coupler value moves out of the condition into a new row, f201 (< 2 dB).
- **f21, f23, f24, f40, f44:** acronyms written out (FMEA, EO, FEOL, BEOL, TDDB, TSV, CPO, CTE).
- **f52:** conditions stated in full, so the row reads on its own.
- **f55:** test list matches the printed list (ALT, HTS, THB, UBDH, TC, HTOL, ESD).
- **f57:**
  - Before: an end-of-life threshold sat inside a stress_test row.
  - After: the row holds "stress temperatures 2-3", and the threshold moved to f203.
  - f203 is the JESD264 photodiode end of life: +100 % dark current, and < 10 % photocurrent change for the high-power and APD tests.
- **f202 (added):** TSMC assembly-flow test points, relayed from Yeh et al., IEDM 2024.
- **standard_ids filled** from the new standards rows: f19-f27, f45, f46, f53, f55-f59.

## Findings changes, slides 23-41 (auditor B)

- **f61-f63 (wrong):**
  - Slide 23 prints no standard for the submount laser rows, and §12 is the fiber-attach clause.
  - Fix: basis changed from standard to speaker_statement and standard_printed emptied. f61 and f62 moved to package level.
  - Notes point to JESD264 §11 (slide 16).
- **f60:** standard_printed is now what the slide prints: "FAU attach (§12)".
- **f65, f108:** near-verbatim slide text paraphrased. f108's note no longer calls the slide 29 charts illustrative (only slide 27 says that).
- **f73, f75, f80, f86, f114, f131:** acronyms written out.
- **f74:** the end-of-life rule now keeps the slide's meaning: +100 % dark current, with photocurrent change below 10 %.
- **f76:** test list corrected to high-temperature storage plus biased and unbiased damp heat.
- **f79:** wording matches the pass rule and the `lt` qualifier.
- **f87:** adds family resonator (ring lock and free-spectral-range wrap).
- **f110:** "narrowly best" (4.10 vs 4.05).
- **f119-f121:** "Insert N" now reads "test insertion N".
- **f125:** the four slide 36 repeatability exercises are merged into one row (end-to-end measurement as the value, the other three in condition). f122-f124 were removed.
- **f117 (removed):** generic prober mechanics (positioner repeatability, stage travel).
- **f130:** wording ("harsh environments").

## Citation changes (auditor A)

- **r04:** route changed from lit_queue to none. "IEEE JLT (2023)" has no title or authors, so it cannot be identified.
- **r24:** adds the slide 26 locator.
- **r25:** split into r25 (JESD61) and r33 (JESD63), one row per cited work.
- **r12, r23, r24, r26-r29, r31, r32:** notes now name the standards table row.

## Coordinator rulings (D1552)

1. **Slide 23 laser rows:** keep basis speaker_statement, with the JESD264 §11 link in notes only. A clause printed on another slide does not make these rows a restated standard.
2. **Slide 36 merge** into f125: accepted.
3. **Slide 23 L-I chart and the slide 17 laser thresholds:** not added. They are idealized curves with no device named.
4. **Standard-basis rows link to their standard citation:** f66 to r28 (MIL-STD-883 M2019.7) and f75 to r29 (JESD92).
5. **standard_ids on f60-f82** are filled from standard_printed:
   - JESD264 on f60 (§12 is a JESD264 clause, per slides 16 and 24), f66-f72, f74-f81 and f82;
   - JESD92 on f75; MIL-STD-883 on f66; GR-468 and JESD47 on f82.
   - JEP001-1A (f77) stays unlinked; it is not in the standards table (D1551).
6. **r04 route none** and the **r25/r33 split:** accepted.
7. **f42 stays without a citation:** slide 40 lists two COUPE sources and does not say which one prints the numbers.
8. **Slide 8 platform numbers** (f06-f08, f201) keep basis speaker_statement and never become component metrics.
9. **Personal names:**
   - Author names of cited works stay, since they identify the work.
   - The name of a person quoted in a press piece (r14) is removed from the merged row, from the staging copy and from the extractor report.
10. **f13 cited field** kept, linked to r06.
11. **f84 at 247 characters:** left as is.

## Citation resolution

- **r09 (Reed et al., Nature Photonics 4, 2010):** DOI 10.1038/nphoton.2010.179 confirmed with one Crossref request (title "Silicon optical modulators", pp. 518-526). Status set to resolved, and the paper is queued in `config/literature/curation/talks_repp2026.yaml` (class modulator, subtype other).
- **r06 (Yeh, IEDM 2024) and r10 (Lipson, JLT 2005):** already in the registry.
- **Chambers r02-r06 (NVIDIA failure-analysis papers):** routed to the packaging atlas TODO; left unresolved here.
