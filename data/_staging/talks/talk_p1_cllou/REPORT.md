# talk_p1_cllou extraction report

Talk repp2026_3_2_cllou, IEEE REPP 2026 session 3 slot 2, Choon-Leong Lou (STAr Technologies), "Silicon Photonics Components and Modules Reliability - A New Paradigm for High-Volume Manufacturing"; 41 slides; route photonics. Dry run: 0 errors, 0 warnings (would merge to 157 findings, 33 citations).

## Counts
kind: test_method 22, performance_value 18, stress_test 18, qualification_rule 17, screening 16, failure_mechanism 15, end_of_life_criterion 11, field_data 7, lesson 4, design_rule 3, roadmap 1 (132).
basis: speaker_statement 81, standard 33, relayed 14, speaker_data 4.
Citations 32: lit_queue 4, standard 11, none 17; in the registry 2 (Yeh, IEDM 2024; Lipson, JLT 2005; title / year / DOI from the registry rows); 30 unresolved. Component rows 0.

## Slides skipped
1-2 organizer slides; 3 title (contact e-mail not copied); 4, 5, 6, 31, 37, 41 welcome, agenda, section dividers, Q&A; 10 third-party supply-chain picture (SemiVision), cited only; 12 textbook silicon facts (indirect bandgap, no Pockels effect, dn/dT) with figure credits: three citations recorded (Reed 2010, Lipson 2005, Purdue lecture), no findings, silicon dn/dT not entered (textbook; slide 17 ring drift carries the reliability argument); 34 test station photo; 40 references list (used for citation rows and locators).

## Values not entered and why
- Slide 7 chart (minutes to first link failure, 1k-1M GPUs, 5 / 10 / 20 year link MTTF): model curves without printed point values; only the 26 min anchor entered, relayed (SemiAnalysis via Cisco).
- Slide 17 example laser curves (threshold 5.3 / 8.0 / 16.9 mA at 0 / 25 / 70 C, again on slide 23): illustrative, no device named. Heater-headroom example (40 mW max, 33 mW needed at 0 C) entered as a design rule with "example" in the parameter and an illustrative note; laser-vs-multiplexer drift example (0.09 vs 0.075 nm/K, +/-0.6 nm passband) the same way.
- Slide 20 TDDB plot (4.2-4.8 V at 125 C, software screenshot): time axis unreadable, no device named.
- Slide 21 photodiode figure panels: schematic, no values. Slide 27 test-sequence timing: marked illustrative. Slide 29 bathtub curve and burn-in histogram: illustrative, one screening row without chart values. Slide 9 COUPE component-library icons: no data.

## Standards missing from data/supply/standards.csv
JESD264 (slides 15, 16, 19, 22, 24, 25, 26, 38, 39); JESD22-A108 (20); JESD61 and JESD63 (20); JESD202 (21); JESD92 (25); JEP001-1A (25); JS-050 (15, 16). Linked in standard_ids: Telcordia GR-468, JESD22-A104, MIL-STD-883, JESD47.

## Organizations
None needed by findings or citations; STAr Technologies has no org id in talks.csv. SemiAnalysis, SemiVision, Credo, TrendForce not checked against the registry.

## Judgment calls
1. JESD264 slides (15, 16, 22, 23, 24, 25): basis standard, clause numbers in standard_printed as printed; standard_ids empty (not in the standards table). Slide 23 (laser qualification) prints only the section sign 12: attributed to the JESD264 laser clause from the slide 16 structure, noted on each row.
2. Ring modulator and photodiode stress tables (slides 20, 21): the slides name a standard per test category but the conditions are the speaker's "typical" values: speaker_statement with standard_printed filled.
3. Burn-in conditions and post-burn-in limits (slide 28) and the "Insert 3 plan" limits: the speaker's company plan: speaker_statement.
4. Slide 36 gauge repeatability and reproducibility table, the only own measured data: STAr prober vs an unnamed reference setup, about 20 repeats; 4 speaker_data rows at system level; unit not printed (empty); test equipment, not a photonic device: no component rows.
5. Slide 33 prober specifications: speaker_statement performance rows (vendor specification, no data shown).
6. Slide 7 attributions "SemiAnalysis via Cisco", "Meta via Cisco", "Cisco" all link to the one Cisco article (Network World) listed on slide 40.
7. Slide 7 "Credo / OCP Summit 2025" linked to the Credo row although slide 40 dates that source December 2025; mismatch noted, match unconfirmed.
8. Slide 11 prints three sources together (Nvidia Semicon West 2026, IEEE JLT 2023, TrendForce) without saying which value is from which: three citation rows; the three energy-per-bit findings carry the combined attribution and no citation_id; the JLT title is not printed.
9. Slide 19 COUPE coupler numbers (insertion loss below 1.2 dB, center wavelength within +/-1.7 nm): relayed, printed citation "TSMC COUPE (2026)" from the slide heading, no citation_id (slide 40 lists two COUPE sources without mapping them); the COUPE mass-production roadmap row linked to the Bits&Chips article by its title.
10. Slide 9 COUPE qualification codes (TCT1000, HTST1000, THT1000, HAST96): units taken as cycles for temperature cycling and hours for the others from the usual meaning of the codes; notes mark this.
11. Slide 27 application classes: datacenter DSP, linear pluggable and external laser share 0-70 C: one row (6 rows in total).
12. Each standard printed in a slide table got its own citation row (route standard); JESD61 and JESD63 share one row (printed together).
13. Bibliographic author names on slide 40 kept as printed (Reed, Lipson, Yeh, Rashidinejad, Hsu); the name of a person quoted in a press piece was later removed; no contact data copied.

## Text-layer issues
Slides 9 and 10 have no text layer (read from the PNG). Chart and table values on slides 17, 20, 29, 30 and 36 missing from the text layer: read from 500 dpi renders (drift rates, dark-current factors, heater headroom, option scores and bars, the repeatability table). Slide 33 product callouts read from the render.
