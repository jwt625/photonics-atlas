# Talk extraction batch talk_p1_agnihotri
Date 2026-12-13. Talk repp2026_3_4_agnihotri (IEEE REPP 2026, session 3 slot 4, Pratishtha Agnihotri, Arizona State University; route photonics; 26 slides on 13 2-up pages). Slide PNGs 4-26 viewed; text layer read for all 26.
Validation: talk_merge_staging.py --dry-run: 0 errors, 0 warnings (27 findings, 1 citation, 1 summary).

## Counts
failure_mechanism 7 (slide 6, slide 7, five rows from the slide 8 aging table); design_for_test 13; test_method 3 (slides 9, 21, 25); performance_value 3 (slide 20, design values); lesson 1 (slide 26). Total 27.
Basis: all speaker_statement; no speaker_data (no measured data in the deck), no relayed, no standard.
Citations: 1 (Image Credit: OpSIS, slide 5; other / none / unresolved). Component rows: 0.

## Slides skipped
1 session title, 2 agenda, 3 speaker introduction (organizer); 4 title slide; 5 generic introduction (only its OpSIS image credit kept as a citation); 18 textbook phase-shifter mechanisms with no test or reliability argument.

## Values not entered
Slide 19 caliper example (0.3 + 0.07 = 0.37 cm) is an analogy. Slide 17: 0 V / -4 V are labels on a simulated carrier map; kept only as condition text. Slide 13: "X%" tap fraction is not given; the statement says "a fraction".

## Judgment calls
- Slide 20 radii (21.9 and 23.4 um), FSRs (4.7 and 4.4 nm), envelope period 67.19 nm, magnification 15 and mismatch 0.3 nm are design values without a measured spectrum. They became speaker_statement findings (one design_for_test row carrying the magnification, unit empty for the printed "15 x"; three performance_value rows), not component rows. Consistency check: 4.4/0.3 is about 14.7 vs 15 printed; 4.7x4.4/0.3 is about 68.9 nm vs 67.19 nm printed, which fits FSRs rounded to 0.1 nm. Entered as printed.
- Slide 8 table: one row per aging phenomenon; families by the device each cause acts on.
- Slide 11 figure is credited to AI image generation: the row describes the concept, with a note that the figure is an illustration. The AI credit is not a citation.
- Slides 14 and 16 titles ("resonance-based" with MZI-switch test points; "non-resonance-based" with ring add-drop test points) are read as the type of circuit under test, which matches the figures.
- Slide 9 (four challenges of testing co-packaged optics) is one package-level test_method row. Slide 24 is design_for_test, slide 26 is lesson.

## Missing standards / orgs
None; the deck names no standard, and the affiliation already maps to org_arizona_state_university.

## Text-layer issues
Slide 8 table cells are interleaved out of order (the PNG was used). Subscripts on slides 7, 14 and 16 (n_eff, S_1, lambda_o) come through as private-use glyphs. The speaker's title differs between slide 3 (assistant research technologist) and slide 4 (postdoctoral research scholar); not entered.
