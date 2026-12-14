# Audit: talk_p2_taoyang (2026-12-14)

Talk `repp2026_1_6_taoyang`: Yu-Tao Yang (MediaTek), "Reliability Barrier in AI-Scale Data Centers", IEEE REPP 2026, 22 slides, mixed route. Two fresh-context auditors checked every row against text.md, the slide PNGs and 300-400 dpi renders, which were deleted afterwards. Neither auditor edited the repo.

- **Auditor A:** slides 5-14 (f01-f26), all citations, and the summary.
- **Auditor B:** slides 15-22 (f27-f58).

## Counts

| Part | in scope | ok | imprecise | wrong | removed | added |
|---|---|---|---|---|---|---|
| Slides 5-14 | 26 | 17 | 9 | 0 | 0 | 0 |
| Slides 15-22 | 32 | 23 | 7 | 0 | 2 | 0 |
| Citations | 23 | | | | 1 (r23) | 0 |

- No number was wrong. All table values on slides 9 and 11-14, and the slide 19-20 chart labels, match the renders.
- The audited batch holds 56 findings and 22 citations, merged with 0 errors.

## Changes, slides 5-14 (auditor A)

- **f09-f11:** `standard_ids` filled with OIF-Co-Packaging-FD, whose standards row was added this session.
- **f11 notes:**
  - The printed < 1146 FIT system total is the constant rate that gives a 1 % annual failure probability.
  - The rows sum to 1060 FIT (AFR 0.89 %).
- **f16:** firmware, software and hardware are listed correctly. Only the hardware is the engine, fiber, laser and socket.
- **f17 and f26:** marked as one-failure bounds from zero observed failures: 66 FIT from 15M device-hours and 5.7 FIT from 175M device-hours.
- **f08:** notes say the slide prints two sources without saying which drawing each covers; the sketch geometry is corrected.
- **f22-f25:** the notes state the evidence for the attribution: device-hours and interruption times match the study on slides 13, 15 and 16.
- **Summary:** phase 2 of the study ran under data-center conditions, not stressed ones. The new summary adds the OIF targets and the JESD264 vs GR-468 scope.
- **Citations:**
  - r09 (OIF-Co-Packaging-FD-01.0) is linked to its registry copy and set to in_registry.
  - r21 (OFC'22, a venue-only label) is routed to none.
  - Notes on r08, r12 and r14 no longer assign slide 17 panels to venues.

## Changes, slides 15-22 (auditor B)

- **f56 and f57 removed.** The slide 21 JESD264 column is in the PDF text layer but covered in the rendered slide. The visible service-model text is kept as a note on f55.
- **f40-f43 (micro-LED):**
  - Family laser.
  - "Over 1000 h" added; the 168 h text conflict is noted.
  - Readings taken at axis ticks; the chart has no gridlines.
- **f42, f43:** linked to the SPIE'16 figure source (D1553).
- **f46:** qualifier ge, since the wafer passes a 20-year requirement.
- **f38, f39:** wording as printed: "optical-engine links", and 75 C or 85 C as two points, not a range.
- **f35:** auditor B linked OFC'25. The coordinator reverted this (ruling 1).

## Coordinator rulings (D1555)

1. **Slide 17:**
   - The slide credits OFC'25, ECOC'25 and OFC'26 jointly under four panels, none of them marked. f35-f39 get no citation link, the same as CL Lou f14-f16.
   - This leaves 4 relayed-without-link warnings (f36-f39). f34 keeps its single source (Herrick and Ueda).
2. **r23 (JESD264) removed.** Its only slide is the hidden column.
3. **Micro-LED rows use family laser** ("Laser / light source"), because no micro-LED class exists.
4. **Locators may include continuation slides** whose data the source fixes by matching numbers or a "(cont'd)" title: r06 and r13 list slides 8 and 14.
5. **System-scale failure-rate results are field_data**, whether stressed or not, with the stress in `condition`. This matches CL Lou f126.
6. **r09 stays in_registry** against its registry copy. The resolver confirms the title.
7. **Slide 20 printed temperatures stay**, although a plotted peak differs by eye.

## Citation resolution

The three DOIs printed on slide 17 were each confirmed with one Crossref request:

- **r15:** Hempel et al., physica status solidi RRL 2021.
- **r16:** Jimenez, Comptes Rendus Physique 2003.
- **r17:** Walker et al., IEEE Photonics Technology Letters 2002.

All three are marked resolved and queued in `config/literature/curation/talks_repp2026.yaml` (class laser, subtype other).
