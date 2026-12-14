# Audit: talk_r25_vert (repp2025_3_2_vert, Alexey Vert, PsiQuantum, IEEE REPP 2025), 2026-12-14

Fresh-context auditor, read only; charts on slides 4, 14, 15, 16, 18 and the slide 10 table at 500 dpi; cited paper's
local text checked. Counts (27): ok 19, imprecise 8, wrong 0, removed 0, added 0. Merged 27 findings, 1 citation.

| id | field | change | why | slide |
|---|---|---|---|---|
| f01 | value | 0.05-0.1 -> 0.05 approx | marker on the 0.05 dB/cm gridline | 4 |
| f03 | notes | + paper value 1.8 +- 0.2 dB/m single-mode, 0.5 +- 0.3 multimode | context; bracket 1.5-2.0 kept | 4 |
| f11 | notes | arrow ties Ppi box to the "after full flow processing" micrograph; no wavelength / length printed | support | 10 |
| f12 | condition | cryogenic temperature not printed for this measurement (deck's only cryogenic number: 4 K stress) | precision | 10 |
| f14 | statement | contact bar is a drawn overlay; micrograph shows the metal contact region | precision | 12 |
| f16, f18, f19, f21 | basis | speaker_data -> speaker_statement (simulation / model curves) | ruling (b) | 14-16 |
| f22 | parameter, notes | three failed heaters; per-marker brackets in notes, envelope 10-1000 h kept | precision | 16 |
| f26 | notes | marker just above the 0.6 % gridline | precision | 18 |
| summary | | "heater power at 700 K cut from 240 mW to 17 mW" | condition | |

Citation r01: registry row lit:alexander2024 confirmed (arXiv 2404.17570, Nature 2025, 10.1038/s41586-025-08820-7);
first author Koen Alexander, printed inverted as "A. Koen"; the box plot matches the paper's waveguide-loss figure.
Asterisk on slide 4 attaches only to the box plot panel (f01 speaker_data without citation correct). Slide 10 table
reading confirmed. Slide 15 curve identity is printed by callout arrows. Component metric confirmed: slide 10 "Tuner
with open trench undercuts", Ppi 15 mW room temperature, 12.5 mW cryogenic (temperature not printed).

## Rulings (coordinator, D1560)

1. Model or simulation output is basis speaker_statement; speaker_data only for measured, test or field data. Added
   to the skill; merged talks scanned (no speaker_data row mentions simulation or a model); Tian f54 changed.
2. Gridline brackets stay in value / value_max when they are the honest reading; a marker on a gridline is approx at
   that gridline. Added to the skill.
3. f03 keeps the slide bracket (the locator is the slide); the paper's number stays in notes.
4. Summary trimmed to 231 characters.
5. Component metric: Ppi 15 mW (room temperature) and 12.5 mW (cryogenic, temperature not printed) staged through
   the pic-component-distill route (layer 4).
