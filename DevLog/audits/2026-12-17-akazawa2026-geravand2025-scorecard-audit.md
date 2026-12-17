---
title: "Scorecard audit: akazawa2026-ingaasp-si-mesh and geravand2025-si-mrm-iq-tx"
date: 2026-12-17
mode: fresh-context, read-only (skill step j2, eval step 2)
---

# Scorecard audit: akazawa2026-ingaasp-si-mesh and geravand2025-si-mrm-iq-tx (2026-12-17)

**Verdict: 13 of 14 scores agree.** The one disagreement is akazawa2026 placement: card 3, mine 4.

| Chip | Card | Mine | Above the 3.0 gate |
|---|---|---|---|
| akazawa2026 | 3.9 (27/7 = 3.86) | 4.0 (28/7) | yes, either way |
| geravand2025 | 4.0 (28/7) | 4.0 (28/7) | yes; 3.7 (26/7) if its scale were 3 |

Both overall values on the cards follow the rubric's formula. `scorecard check`: 17 valid.

I fixed my scores from the record and the 15 other scorecards before opening the two cards. I did not open a picture or a paper.
geravand2025 is scored as if N1-N6 of its final audit were done. Paths are relative to the chip folder unless they start with `DevLog` or `pic_layouts`.

## A. akazawa2026-ingaasp-si-mesh

| Aspect | Card | Mine | Evidence |
|---|---|---|---|
| Scale | 4 | 4 | One stated line located at both ends: the 500 um bar, 1.310-1.319 um/px. It reaches the range used, 1.314-1.328 (+-0.5 %). The 600 um length has an assumed extent, so it is a check (`config/scale.yaml`) |
| Placement | 3 | **4** | Final audit, 14289 samples on the original figure, see A1 |
| Geometry | 3 | 3 | Of the phase shifter's plan dimensions only the length is stated; the others are measured on the close-up. Coupler gap assumed |
| Optical | 5 | 5 | Equals the circuit drawn in the paper (fidelity F3); 125 core pieces, none cut; nothing listed as withheld. See A2 |
| Electrical | 4 | 4 | 59 metal islands one to one, 44 gates and 9 common lines traced. Inner edges of the contact openings are assumed, which the rubric puts at 4 |
| Completeness | 5 | 5 | 395 of 397 exact = 99.5 %. See A3 |
| Review | 3 | 3 | Three audits, 0 high; the last one 0 medium, 7 low. No owner review |

### A1. Placement: 4, not 3
The card scores 3 because the lower half rests on symmetry, as on doerr2015. The doerr2015 ruling (D1626) covers a mirrored region **with a known offset left as is**. No such offset is known here:

| | doerr2015 | akazawa2026 |
|---|---|---|
| Lower half against the picture | misses the photodiode bank by 1.5-2 px, not redrawn | y > 1400 px: one shift of -5.4 px, then rms 0.48 px, 95 % within 0.81 px |
| Cause | layout | stitching of the figure: the pad pitch is the same in both rows, the shift is the same at every x from 1400 to 6300 px, and the lower right shows two images, one of them within 0.4 px of the layout (final audit N1) |
| How it was placed | mirror of the upper half | `config/placement.yaml`: 68 pads and 14 edge guides measured in both halves, each lead the mean of both copies |

- **Anchor 4 holds.** The residuals stay below the lead width (14.8 px): 4.55 px at most, at the seam.
- **Not 5.** The seam zone (rms 1.96 px) and the doubled loops at the lower right cannot be confirmed more closely.
- **For 3:** that the 5 px belong to the picture is an inference, though both audits reached it. If the coordinator keeps 3, the note still needs a change, because "partly doubled" cannot be understood without the audit.

### A2. Optical: 5 holds, the note should name the picture edge
The edge couplers are drawn with tip and taper up to the picture edge; the facet is outside it. The chips at 4 (catalalahoz2026, fandino2016, ikeda2020, rombouts2024, rombouts2025) have
their edge or facet couplers withheld as whole components. The present note says "no part withheld", which a reader can take as "complete to the facet".

### A3. Completeness: 5 holds, and it is sensitive
- Counted per device, the contact layers would give 395 of 440 = 89.8 %, level 3. The basis says so.
- The rubric counts netlist components, and these layers are part of a device that is drawn.
- Precedent, missing in the basis: murakowski2024 has 5 with one entry for all phase shifters and one for all photodiodes.
- The note should say that the layers are missing on all 44 devices.

## B. geravand2025-si-mrm-iq-tx

| Aspect | Card | Mine | Evidence |
|---|---|---|---|
| Scale | 5 | 5, thin | Bar along x 1.923 (1.910-1.937), active-area band along y 1.92 (1.89-1.96), both stated and located; range 1.917-1.930 (+-0.3 %). See B1 |
| Placement | 3 | 3 | Three combiners and the guides between them lie under the authors' lines, +-2 px; fill between the arm steps, along the upper edge and at the right edge follows one lattice. As both rizzo2023 chips (3) |
| Geometry | 3 | 3 | Ring radius, gap and coupler length stated; everything else on the ring and all other devices measured, estimated or assumed |
| Optical | 5 | 5 | Every free port equals the circuit drawing (fidelity F2). The hidden links follow the light path the authors drew; their course is estimated, the connection is not assumed |
| Electrical | 4 | 4 | 22 d.c. and 12 RF pads traced. Hidden lower metal at the rings is assumed |
| Completeness | 5 | 5 | 189 of 189 exact |
| Review | 3 | 3 | Three audits, 0 high; N1-N6 checked by the coordinator only. No owner review |

### B1. Scale: 5 holds, but it depends on how the close-up bars are read

| Stated value | Carried to the die | Reaches 1.917-1.930 | Counts as a conflict |
|---|---|---|---|
| Arrow beside the strip, 100 um | about 1.60 | no | at most one; the die bar (x) and the band (y) outweigh it on either axis |
| Photodetector close-up bar | 1.81 | no | no, narrowly: only the arm spacing is measured on the die itself; the second length, the lead spacing, comes from the strip |
| Ring close-up bar | 1.76 | no | no: one length only (via to via) |
| Tunable-coupler close-up bar | 1.90 | yes, within about 1 px of reading error | no |

- **The risk:** if a length taken from the strip counted as measured on the die, there would be two conflicts. The exception covers "a single conflicting statement", so scale would be 3 and the overall 3.7.
- **Why 5 is still right:** the close-up bars disagree with each other by 8 %, so they give no common correction. rizzo2023 tx was ruled the same way (D1629). Part C proposes wording that settles it.
- **Weak point:** bar and band are both graphics drawn by the authors. The basis says this.

### B2. Placement: 3 does not depend on N1
The two guides of N1 (3.0 and 2.0 px off) are corrected in `config/placement.yaml` (1879.0 and 1874.0). The score rests on the hidden combiners and the lattice fill, which stay.

## C. Replacement text

### Notes

| Chip, aspect | Status | Replacement |
|---|---|---|
| akazawa2026 placement (4) | required | `Mostly within 1 px after taking out a 5 px stitch in the picture; up to 4.6 px off at the seam` |
| akazawa2026 placement (if 3 stays) | required | `Upper half within 1.5 px; lower half mirrored from it, the stitched picture shows it 5 px to the left` |
| akazawa2026 optical | required | `All 4 inputs reach all 4 outputs as in the paper; checks clean; edge couplers end at the picture edge` |
| akazawa2026 completeness | recommended | `395 of 397 components drawn (99.5 %); left out: dummy fill, contact layers of all 44 phase shifters` |
| geravand2025 scale | required, the rubric asks for the conflict by name | `100 um bar and 100 um wide active area agree: 1.922 um/px (1.917-1.930); arrow on the strip reads 17 % low` |

The other ten notes are true, plain and free of internal ids. All 14 present notes have 70-104 characters.

### Basis, akazawa2026
1. **If placement becomes 4**, replace the line "Placement scored 3: ..." with:
   `Placement scored 4: pads and edge guides measured in both halves, leads the mean of both copies; the lower half fits with one shift of 5.4 px (rms 0.48 px after it), which is the stitching of the figure (same pad pitch, same shift at every x, double image at the lower right with one image on the layout); residuals below the lead width (14.8 px), as catalalahoz2026 and hu2025a. Not 3 as doerr2015, which has a known miss in its mirrored half. Not 5: seam zone rms 1.96 px, maximum 4.55 px`
2. **If placement stays 3**, in that line replace "about 14 px" with `about 15 px` (19.6 um at 1.324 um/px).
3. **Completeness**, add: `as murakowski2024 (5), where single entries stand for all phase shifters and all photodiodes`
4. **Logs and open items** are out of date. Cite the runs `20261217-004010` (checks 0 in 9 classes, LVS 395 exact, negative tests and build guards pass) in place of `20261217-002647`, and replace "final audit N1-N6 being applied and taken as done here, not re-audited" with
   `final audit N1-N6 applied, layout unchanged, not re-audited`.

### Basis, geravand2025
1. **Scale scored 5**, replace "no close-up has two lengths measured on the die picture itself in the record" with: `the photodetector bar is carried by one length measured on the die (arm spacing; the lead spacing comes from the strip), the ring bar by one; the tunable-coupler bar (fill pitch and coupler height) gives 1.90 and reaches the range within reading error`.
   The present sentence is wrong for the tunable coupler: `config/cells.yaml` `axis_um` is also measured on the die (26.5 px).
2. **Placement, offsets**, replace "At scoring config/placement.yaml still had the old N1 values; rescore check needed if N1 is not in the published build" with: `N1 is in config/placement.yaml (1879.0 and 1874.0)`.
3. **Completeness**, replace "structures below the pads cut by the lower picture edge, belonging to another circuit" with: `structures below the pads, outside the picture, of which only the fill-free window shows`. `params.md` does not say whose they are.
4. **Tag counts and logs**, after the running fix pass: `config/cells.yaml` now has 107 measured and 15 assumed (card: 103 and 12), `config/placement.yaml` 38 measured (card: 36). Update both lines that quote them, and cite the last checks, LVS and negative-test runs. The LVS report on disk is still from 00:38, the GDS from 00:54.

## D. Rubric wording

| Topic | Proposed sentence | Effect on the other chips |
|---|---|---|
| Close-up bars | "Bars on several close-ups that disagree with each other once carried over are not conflicts; a length taken from a third picture does not carry a bar over." | none |
| Mirrored regions (ruling D1626, not yet in the rubric) | "A mirrored region counts as placed by symmetry when a known offset is left as is or it was not compared with the picture; when it was measured and fits after the picture's own distortion is taken out, it counts as measured." | none: doerr2015 has a known miss, rombouts2025 and murakowski2024 have regions that were not measured |
| Couplers at the picture edge | "An edge coupler drawn up to the picture edge is not withheld when only its facet lies outside; the note says so. A coupler left out as a whole is an end part withheld." | none |
| Collective entries | "Completeness counts netlist entries as they are, also when one entry stands for a layer or a part repeated in many devices; the note says what it covers." | none; a count per device would lower murakowski2024 |

"None" is judged from the 15 scorecards, not from a full rescore.

## Questions
1. akazawa2026 placement 4 or 3? Recommendation: 4 (overall 4.0), because the only offset is in the picture.
2. Adopt the close-up sentence? Recommendation: yes. Without it, geravand2025 scale rests on a narrow reading of "measured on both pictures".

## Not checked
- geravand2025 after its last rebuild: the fix pass was still running at 00:56, with no new LVS or check log. Rescore only if the component count or the withheld list changes.
- Pictures and papers, by the rule of step j2.
