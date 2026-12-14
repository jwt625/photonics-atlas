# Audit: talk_r25_latkowski (repp2025_3_3_latkowski, Sylwester Latkowski, TU/e, IEEE REPP 2025), 2026-12-14

Fresh-context auditor, read only; renders up to 1200 dpi. Counts (50): ok 36, imprecise 4, wrong 3, removed 7 (moved
to the packaging atlas), added 1 (f201). Merged 44 findings, 19 citations. The coordinator brief and the extractor
report quoted ids offset by two (pogo socket is f35 / f36, boards f37 / f38, RF lines f39 / f40, driver currents f48,
808 nm bonding f27); the auditor used the CSV ids.

| id | field | change | why | slide |
|---|---|---|---|---|
| f25 | statement, notes | mechanical / thermal ball groups removed | labels hidden in the render | 27 |
| f30 | statement | prism / micro-lens / InP PIC labels removed | labels covered by the image | 36 |
| f45 | statement, condition | six planes 400-15400 um, 3000 um apart | as printed | 46 |
| f16 | families | + chip_chip_coupler | laser-to-PIC coupling | 18 |
| f24 | families | - modulator | SiGe drivers are not modulators | 26 |
| f34 | statement | MDF / EDF not expanded | expansions not printed | 39 |
| f42 | standard_printed | "openEPDA-PDF; openEPDA-PMDF" | designations printed in the file headers | 45 |
| f201 | added | comms demo test list (test_method) | miss | 46 |
| f27, f36, f38, f39, f40, f48, f50 | removed | no optical part (laser-assisted bonding tool, pogo S-parameters, board BER, RF lines on glass, driver currents, generic die cracking) | mixed-route rule | 31, 40-42, 46, 47 |

Checked values: Fuchs cost chart (30 / 29 / 23 / 9 / 7 / 2 %, packaging + assembly about 53 %, test 29 %); 1280 pogo
pins, RF to 67 GHz; 8 lines at 29 GBd PAM4; PD peak about 111 uA; power decay and LIV readings at printed gridlines.
Component metrics: none (collected power through micro-optics, coupler not named). Citations: r19 registry match
pk:tcpmt.2025.3533388 confirmed, printed shortened; r16 printed record matches (DOI in notes); r17 locators 39, 45;
joint credits r01-r03 unlinked; the hidden slide 8 credit appears nowhere.

## Rulings (coordinator)

1. f50, f39, f40 move to the packaging atlas (no optical quantity). Accepted with the other removals.
2. No citation row for the "Semicon Europa, November 2025" label. 3. r04 Fuchs keeps route packaging_atlas.
4. openEPDA, IEEE SA P3112, JEDEC DR 4.14, DR-4.5: not added to standards.csv now (body, edition and the id pattern
   need checking, as for JEP001-1A); f42 keeps standard_printed; DevLog TODO.
