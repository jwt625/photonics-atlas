# Audit: talk_r25_kari (repp2025_1_4_kari, Lakshmi Kari, Celestial AI, IEEE REPP 2025), 2026-12-14

Fresh-context auditor, read only; every row checked against text.md and the slide PNGs (slides 4, 8, 9 at 300-500 dpi).

Counts (38 rows): ok 21, imprecise 14, wrong 0, removed 3, added 0. Merged 35 findings, 1 citation.
Slide 4 labels all match (0.2628 %, 300 FIT, -0.0438 %, < 0.0088 %, 3 x < 0.001 %, 0.2308 %, < 50 FIT, about 60 %);
the arithmetic holds (300 FIT x 8760 h = 0.2628 % AFR; 0.2628 - 0.0438 + 0.0088 + 0.003 = 0.2308).

| id | field | change | why | slide |
|---|---|---|---|---|
| f03 | kind | test_method -> lesson | names a need, describes no method | 2 |
| f04 | statement | "DSPs of pluggable links" -> "digital signal processors (DSPs)" | slide does not say pluggable | 3 |
| f06 | basis, cited, statement, notes | speaker_statement -> relayed, cited set; notes: derivation of 300 FIT not shown | ruling (b) | 4 |
| f07, f09-f13 | kind | field_data -> performance_value | ruling (a); f07, f13 keep the r01 link with cited empty | 4 |
| f08 | statement, notes | "the speaker's analysis" -> "an analysis of the infrastructure"; no source or method named | wording | 4 |
| f15 | removed | | duplicates f19 and slide 11 | 4 |
| f17 | statement | "cites" -> "gives" | nothing cited | 5 |
| f28, f29, f31-f33 | kind | qualification_rule -> design_rule | ruling (d) | 9 |
| f30 | removed | | generic data-center practice | 9 |
| f35 | removed | | generic, repeats f34 | 10 |
| f36 | kind | design_rule -> lesson | co-design takeaway | 10 |

Citations: no change (r01 website, route none, unresolved). Misses: none.

## Rulings (coordinator, D1559)

1. Modelled or assumed failure-rate budgets are performance_value; field_data is for observed fleet or test
   statistics (Chambers f12 precedent). Accepted.
2. System operating targets (uptime, failover, MTTR, diagnostics coverage, hot-plug) are design_rule;
   qualification_rule only for targets that parts are qualified against (FIT / AFR allotments). Accepted.
3. A footnote naming the source of one input of the speaker's own model makes only that input's row relayed; rows
   derived from it keep the link with cited empty (D1553). Accepted.
