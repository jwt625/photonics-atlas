# REPORT: repp2026_1_6_taoyang (talk_p2_taoyang)

Extractor report, saved by the coordinator (D1549).

The batch holds 58 findings, 23 citations and 1 summary (unchanged). The dry run reports errors 0 and no warnings for this talk. No text column shares 12 or more consecutive words with text.md (a stricter 8-word check is also clean). Renders made in scratch were deleted after use.

## Counts

- **By kind:**
  - field_data 21, lesson 9, qualification_rule 7
  - stress_test 6, performance_value 5
  - roadmap 3, failure_mechanism 3
  - end_of_life_criterion 1, screening 1, test_method 1, design_rule 1
- **By basis:** relayed 45, speaker_statement 8, standard 5, speaker_data 0. The speaker shows no data of his own: every chart or table carries a venue label.
- **Citation routes:** none 15, standard 4, lit_queue 4. All 23 are unresolved.

## Findings by slide

- **5:** lesson that field reliability data and standards are missing.
- **7:** optical links in the 24K-GPU cluster.
- **8:** network switch and cable interruptions, plus a lesson.
- **9:** failure breakdowns of 200G FR4 DML and 400G FR4 EML modules, plus a lesson on the light source and new co-packaged optics failure modes.
- **10:** roadmap from pluggable optics to 3D co-packaged optics.
- **11:** OIF-Co-Packaging-FD-01.0 Table 7 reliability targets and the OFC 2024 co-packaged optics target.
- **12:** five FIT rows and a lesson.
- **13:** three test setups (device-hours).
- **14:** five link FIT rows.
- **15:** failure shares by cause.
- **16:** interruption criterion, pre-FEC BER values and a lesson.
- **17:** diode laser failure modes, burn-in, wear-out model, laser FIT target, power and efficiency.
- **18:** micro-LED damp-heat results and two lessons.
- **19:** micro-VCSEL lifetime data, mechanism and thermal resistance.
- **20:** laser share of module failures, operating temperatures, VCSEL wavelength ranking and infant-mortality patterns.
- **21:** scopes of GR-468 and JESD264, and a serviceability lesson.
- **22:** conclusion.

## Slides skipped

- **1-4:** organizer, speaker introduction, title and company slide.
- **6:** textbook definitions of FIT, MTBF and AFR. Its example node FIT is listed under packaging-atlas items.
- **5:** the charts are not optical (energy, and the communication share of prefill and decode time).

## Values not entered

- **Slide 20:** infant-mortality bar heights, which are unlabelled and fall between gridlines.
- **Slide 16:** box-plot spreads; only the printed averages are entered.
- **Slide 18:** the wall-plug efficiency vs luminance chart, which is about display luminance.
- **Slide 9:** unlabelled bars.
- **Slide 10:** the "50u" label in the 3D sketch.
- **Slide 11:** the ELSFP drawing (described in a note).
- **Slide 5:** the diagrams.

## Missing standards

- **OIF-Co-Packaging-FD-01.0** (slide 11, Table 7): 5 standard-basis rows wait for its standards row.
- **OIF-ELSFP-01.0** (slide 11, cover image).
- **GR-468 and JESD264:** already in the table; linked.

## Missing organizations

None.

## Judgment calls

1. **Slide 21, JESD264 column:**
   - The text is in the PDF text layer as white text but is covered in the rendered handout.
   - f56 and f57 were entered with notes.
2. **Slides 8 and 14 print no source line:**
   - Both are marked relayed to the study cited on the adjacent slides.
   - Those slides were added to the citations' locators.
3. **Venue-only labels:**
   - One citation row per label.
   - "(ECOC'25, OFC'26)" is split into two rows.
   - "JECAS 2025" and "JEACAS, 2025" are merged into one row.
   - OFC'22 is routed lit_queue, because its figure captions may identify the paper.
4. **DOIs printed on slide 17:**
   - pssr.202100527, S1631-0705(03)00097-5 and LPT.2002.802080 are routed lit_queue.
   - The DOI is kept in `printed`; the `doi` column stays empty until it is confirmed.
5. **Reliability targets:** kind qualification_rule, as in CL Lou.
6. **Slide 11 arithmetic:**
   - The system total is printed as under 1146 FIT, while the rows sum to 1060.
   - Entered as printed, with a note.
7. **Slide 18 duration conflict:**
   - The chart says 1000 h; the observation text says 168 h. Both are noted.
   - The ~1 % voltage rise was read at the +1 % gridline.
8. **Slide 14 "ELSLP":**
   - Read as the external laser source module.
   - Its 5.7 FIT equals 1e9 / 175M h, i.e. zero observed failures; noted.
9. **Slide 17 burn-in row:** speaker_statement. The handwritten annotations sit over a cited bathtub curve.

## Component-metric candidates

None. All device data is from cited works.

## Packaging-atlas items (no optical part)

- **Slide 5:**
  - Energy-efficiency trend.
  - Communication share of prefill time up to 96.24 % (LLaMA) and 92.31 % (GPT-3) at 25 Gb/s.
  - Decode communication share up to 97.88 % / 94.52 % at 1000 µs latency.
- **Slide 6:** FIT, MTBF and AFR definitions; example node FIT of 41,900.
- **Slide 7:**
  - Compute about 11.2 MW peak: 16K H100 at 700 W.
  - Storage about 1.2 MW: 240 PB.
  - Network about 16.8 MW peak.
  - GPU utilization 38-43 %.
  - Oversubscription 1:7.
- **Slide 8:**
  - 54-day run.
  - GPU issues are 58.7 % of unexpected interruptions; about 78 % are hardware.
  - Breakdown by cause: faulty GPU 30.1 %, HBM3 17.2 %, software bug 12.9 %, and so on.

## Text-layer problems

- **Slide 21:** the JESD264 column is present in the text layer but hidden in the render.
- **Slide 21:** "Bellcre" is a typo for Bellcore.
- **Slide 6:** the formulas are images.
- **Slides 9, 15 and 20:** chart labels appear only in pictures.
- **Slides 12 and 14:** table columns come out reversed in the text layer; values were taken from the PNGs.
