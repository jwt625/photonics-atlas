# REPORT: repp2026_2_7_reza (talk_p2_reza)

Extractor report, saved by the coordinator (D1549).

The batch holds 41 findings and 8 citations, and the summary was rewritten. The dry run reports errors 0. No statement, note, condition or printed citation shares 12 or more consecutive words with text.md, and the longest statement is 236 characters. Renders made in scratch were deleted after use.

## Counts

- **By kind:**
  - stress_test 13, test_method 11, lesson 7
  - failure_mechanism 4, market_figure 2, qualification_rule 2
  - performance_value 1, roadmap 1
- **By basis:** speaker_statement 32, relayed 5, speaker_data 4, standard 0.
- **Families:**
  - The rows on the switches use switch_fabric.
  - The slide 8 photonic-packaging mechanism row uses waveguide_platform.
  - The LIDAR rows (slide 19) have no family.
- **Citations:** 8, all unresolved and none in the registry.
  - r01: market web page, routed to none.
  - r02: Sitaraman 2020 workshop talk, routed to packaging_atlas.
  - r03-r06: standards: SAE CE-12 PIC guideline, Telcordia, MIL-STD, 8739.11.
  - r07: Steinberg, routed to packaging_atlas.
  - r08: "[24]", routed to none.

## Summary

Rewritten because the old summary had two errors:

- It placed the X-ray inspection between steps; the deck does it at the end of the sequence.
- It left out the LIDAR test plan on slide 19.

## Slides skipped

- **1-2:** organizer agenda and speaker introduction.
- **3-4:** title and outline.
- **20:** acknowledgement. It names a technician, who is not copied.
- **5:** packaging trend pictures, with no number or claim.
- **6:** a picture overview with no claim.

## Values not entered

- **Slide 7:** the 2024-2031 bars carry no labels. Only the labelled 2023 (0.15) and 2032 (0.34) bars are entered, in billion USD, as relayed values.
- **Slide 12, vibration screenshot:** it is dated 2009-10-23 and labelled as a demo, so it is not data from this test.
- **Slide 12, thermal chart:** entered only from its caption. The axis ticks are not readable.
- **Slide 18:** "power, ER, voltage" passed, but no measured values are shown.
- **Slide 15:**
  - The X-ray tube setting of 120 kV and 160 µA is in the condition column.
  - The stage coordinates were not entered.

## Missing standards

None of these is in the standards table:

- **SAE CE-12 PIC guideline:** no document number is printed.
- **"Telcordia standards":** generic. GR-468 is in the table but is not printed here.
- **"MIL-STD":** no number is printed.
- **"8739.11":**
  - It is printed without a prefix or issuing body.
  - It is probably NASA-STD-8739.11; that is not confirmed.
- **IPC and JEDEC:** named only as bodies, not as documents.

## Missing organizations

SAE International.

## Judgment calls

1. **Co-author:** the title slide prints co-author Alireza Azizi. The coordinator added him to the talk's speakers.
2. **Slide 9 rows:** these are speaker_statement, not standard, because the slide describes the absence of standards.
3. **Switch count:**
   - Slides 11 and 18 say 3 switches.
   - The slide 12 photo label says 5 switches in the thermal-vacuum chamber.
   - Both counts are recorded on f19.
4. **Vibration level:** 14.1 Grms on slide 10 and 14 Grms on slide 11, each entered on its own slide.
5. **Unit:** Grms throughout. Slide 19 prints "grms", which is noted on those rows.
6. **Thermal-vacuum cycles:**
   - Slide 11 plans 6 cycles.
   - The slide 12 chart shows 3 cycles labelled "second run".
   - The two were not combined into a total.
7. **Slide 18 debris wording:** it is ambiguous whether debris was found. Noted on f34. Slide 18 also says 3D X-ray, while slide 15 shows real-time 2D X-ray.
8. **Slide 17 roadmap row (f32):** relayed to "[24]". The deck has no reference list.
9. **Slide 16:** the Steinberg failure-cause split for electronics is not a finding of a mixed talk. It is listed under packaging-atlas items.
10. **Levels:** the commercial switches are device level, the LIDAR units are module level and the PIC qualification rows are chip level.

## Component-metric candidates

None. The deck gives no measured optical value for any named device; slide 18 is pass/fail only.

## Packaging-atlas items (no optical part)

- **Slide 8:** microelectronic packaging concerns, with no numbers (source: Sitaraman 2020 talk).
  - Brittle cracking of chips, dielectrics and mold compounds.
  - Fatigue cracking of solder, conductors and vias / TSVs.
  - Delamination.
  - Warpage.
  - Thermal management.
  - Electrical, chemical and radiation concerns.
- **Slide 16:** causes of electronics field failures, per Steinberg.
  - Temperature and thermal cycling 55 %.
  - Vibration and shock 20 %.
  - Humidity 20 %.
  - Dust 5 %.
- **Slide 16:** thermal cycling and vibration are the most effective accelerated tests for latent defects.
- **Slide 17:** vHALT, combined vibration and thermal-cycling HALT for Class P electronics.
- **Slide 17:** sequential stressing compared with power cycling of high-power electronics.

## Text-layer problems

- **Slide 13:** a stray footer date.
- **Slide 17:** "vHALT" is extracted as "νHALT".
- **Slides 7, 12 and 19:** content appears only in pictures; slide 19 was read from a 400 dpi render.
- **Slide 20:** split one word per line.
