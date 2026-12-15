# Audit: talk_r24_blattau (repp2024_31_blattau, Ansys, LED solder joints on IMS boards, 27 slides)

Date 2026-12-15, fresh context, read only. 28 findings, 5 citations, summary; slides 3-26 checked in the picture, dense ones at 300-500 dpi.
Counts: 13 ok (f02, f04, f16-f24, f27, f28), 13 imprecise and fixed (f01, f03, f05-f13, f25, f26), 1 wrong kind (f15), 1 removed (f14),
0 added. No wrong number.

| Row | Change | Slide |
|---|---|---|
| f03 | reads alone (solder life of LEDs on insulated metal substrate boards); notes: parallel branches, modulus recalculated only when the dielectric's glass transition lies in the operating range, life defined at 63.2 % failures | 7 |
| f05-f10 | "failed after N thermal cycles" -> "has a life of N thermal cycles" (statistic not printed) | 13 |
| f11 | notes: failure share of the life not printed; the 63.2 % belongs to the other method | 14 |
| f12, f13, f25, f26 | wording matched to the slide; f26 notes say the position of the 4 C difference is not given | 15, 16, 24, 25 |
| f14 | folded into f15 (ceramic expansion and modulus are model inputs) | 18 |
| f15 | stress_test -> test_method (simulated cycle), covers the whole comparison model | 18, 19 |

Checked: routed > thermal relief > plane in all six dielectric / copper combinations; life falls with copper weight in all six series; all 18
predicted lives correct; contact data absent from every output. Text range of f13 (20-40 % underprediction) kept, larger bar gaps in notes.

Rulings (coordinator, 2026-12-15, D1606): all changes accepted; f01 (LED share of automotive lighting, no source, no denominator) removed as
an intro tagline (D1561); f04 stays a design_rule. Aluminum nitride 5 ppm/C and 330 GPa (slide 18) go on the packaging list.
