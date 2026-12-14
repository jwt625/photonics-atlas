# Audit: talk_p2_reza (2026-12-14)

Talk `repp2026_2_7_reza`: Reza Ghaffarian and Alireza Azizi (JPL), "HALT of Opto-electronics Devices for Space Applications", IEEE REPP 2026, 20 slides, mixed route. One fresh-context auditor checked every row against text.md and the slide PNGs. Slides 12, 15 and 19 were also checked on 400 dpi renders, which were deleted afterwards. The auditor did not edit the repo.

**Counts:**

| Verdict | Rows |
|---|---|
| ok | 31 |
| imprecise | 8: f01, f02, f03, f05, f06, f32, f34, f41 |
| wrong | 2: f23, f33 |
| removed | 0 |
| added | 0 |

- No number was wrong.
- No over-split rows: the test-method table rows (slides 10 and 19) and the stress steps (slide 11) are separate lookups.
- The audited batch holds 41 findings and 8 citations and merged with 0 errors.

## Changes

- **f01, f02 (slide 7):** qualifier "approx" removed. The bar labels print exactly 0.15 and 0.34.
- **f03 (slide 8):** family waveguide_platform removed. The row is a package-level list of concerns.
- **f05 (slide 9):** linked to r04 (Telcordia), which it names.
- **f06 (slide 9):** the slide says "including" fiber coupling; it does not rank it first.
- **f23 (slide 16):** kind failure_mechanism -> lesson. The row names no mechanism, site or detection method.
- **f32 (slide 17):** the test is named (vHALT).
- **f33 (slide 18):**
  - The opto-MEMS and electro-optic types are targets of the method, not the types of the three passing switches.
  - "Drive voltage" -> "voltage", as printed.
- **f34 (slide 18):** neutral wording on foreign object debris; the slide does not say whether any was found.
- **f41 (slide 19):** adds the flowchart's loop: a missed requirement goes back to thermal vacuum.
- **Summary:** rewritten. Three switches passed; MEMS and electro-optic are the method's targets; the two vibration levels are named.
- **r02 (Sitaraman 2020 workshop talk):** route packaging_atlas -> none, since a talk is not a cacheable paper.

## Coordinator rulings (D1554)

1. **Extractor judgment calls:** all kept.
   - The switch count is 3, with the 5 from the slide 12 photo label in notes.
   - 14.1 and 14 Grms stay on their own slides.
   - 6 planned and 3 shown thermal-vacuum cycles are not combined.
   - "8739.11" is kept as printed, with no NASA prefix assumed.
   - The market figures are relayed, in billion USD.
   - The LIDAR rows keep an empty family.
2. **r04 "Telcordia standards" and r05 "MIL-STD":** kept as standard rows, since they are the printed basis of f05 and f07. No document number is printed, so they cannot be resolved.
3. **r07 (Steinberg):** stays routed to packaging_atlas, since an author is printed.
4. **f21 (switch mechanism, slide 14):** kept as performance_value without a value. "Milliseconds" is too vague for the value column.
5. **switch_fabric** is the family for discrete MEMS and electro-optic switches. It is the only switch class, and it has a mems subtype.
