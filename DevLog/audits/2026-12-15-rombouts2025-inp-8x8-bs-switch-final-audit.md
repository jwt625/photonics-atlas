# Final audit: rombouts2025-inp-8x8-bs-switch

Date 2026-12-15, fresh context, read only, on the build of 01:37. Verdict: not yet; 1 high, 2 medium, 4 low.

Correct: 48 input-to-output paths, each once (42 with one gate, 6 without: 4-2, 4-3, 5-1, 5-4, 6-2, 6-3), two branches of input 1 that end on
the die, four unconnected gates; 54 leads, 54 amplifier sections, every contact on its guide; pads, text, die frame; publishable text; both
licence lines. Reruns: checks 9 classes 0, strict LVS 2087 exact / 44 withheld, nets 54 / 54, negative cases 18 and 2 build guards, two scratch
builds byte-identical.

| # | Severity | Finding | Ruling |
|---|---|---|---|
| N1 | high | Open inputs 1, 7, 8 of output 2 drawn across the die to x 546 px; on the picture they end at x 211-215 px and the slanted bundle shows five lines, not eight. 12 false crossings (531) | accepted, fixed before publishing |
| N2 | medium | Turn of path 8 to 3 is 5-6 px outside the guide on the picture | accepted, refit |
| N3 | medium | Wires run over crossing symbols they do not connect to in 45 schematic views (813 cases), 14 cases over other symbols in 6 views; readability, the netlist is correct | deferred to the harness list (router) |
| N4 | low | Guide ends that are estimates or hidden tagged as measured | accepted |
| N5 | low | Largest row / column offsets (3.91 / 3.56 px) not in params.md | accepted |
| N6 | low | Crossing count called measured; it comes from the drawn guides | accepted |
| N7 | low | Output 5 first combiner, upper arm 6 px off, under a lead | look once |

First round: F1, F2, F4-F12, S1, S2, S4-S8 fixed; F3 partly (N2); S3 partly (N3).
