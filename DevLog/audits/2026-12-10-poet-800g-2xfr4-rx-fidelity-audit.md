# Fidelity audit: poet-800g-2xfr4-rx (2026-12-10)

Read-only, fresh context. Coordinates are px on the deskewed picture. Figures: `pic_layouts/chips/poet-800g-2xfr4-rx/.scratch/audit_fidelity/`.

| id | sev | where | evidence | fix |
|---|---|---|---|---|
| F1 | high | alignment marks | Two "+" crosses, none elsewhere. A: centre (1068.3, 117.0). B: centre (1068.3, 224.5). Each is 21 x 21 px (about 320 um) with 3 px (about 45 um) arms, light grey with a dark rim. A die-wide template search finds nothing else. | `gf.components.cross(length=320, width=45)` on a new ALIGN layer, tagged [measured] |
| F2 | high | lane fan | The picture lanes hold their y and converge late; the drawn lanes are straight diagonals from x 440. Picture minus layout at x 460: +6 to +15 px (lanes 2-8). At x 530: +11 px (lane 2) and +30 to +33 px (lanes 4-8). | Add waypoints on the measured tracks (x 460-620) |
| F3 | high | TIA gold pad ring | Missing on top: 13 gold pads at y 66-75 (three double width) and a bar at 102-145 x 67-74. Missing on the bottom: 13 pads at y 388-396 and a bar at 102-145 x 388-395. The left pads are drawn 5 x 7 px in grey; the picture shows gold pads of 7-8 x 8-10 px. | Draw them on M3 with a gold render class; resize the left pads |
| F4 | medium | TIA bumps | Five bumps are missing: (138.7, 89.4), (137.8, 371.7), and (118.9, 230.6), (131.3, 225.8), (131.2, 235.2). | Add them to tia_bumps |
| F5 | medium | AWG stars | The star blobs are 21-25 x 13-15 px on the picture; the drawn slab is about 19 x 5 px. At x 945 the arm band is 13-15 px wide on the picture against about 6 px drawn, and its centre is drawn 5-6 px low. | Larger array pitch or more arms; wider slab |
| F6 | medium | AWG 1 dummies | 6 lines are measured in the bundle but 8 are drawn, against the measurement. | 1 dummy per side, or ask the owner |
| F7 | medium | text labels | Neither drawn nor withheld: "2XFR4" (992-1075, 87-98); a rotated label at (802-818, 248-283); a label at (857-897, 185-194); labels at (1043-1075, 340-345) and (1043-1075, 356-361); a bottom-edge text line at (993-1077, 390-394). | Extent boxes on a marking layer, or withhold |
| F8 | medium | press sourcing | "polarization- and temperature-independent" has no URL or local record. The citations disagree (manifest "Lightwave 2022 and 2023", params.md "2023"). chip.yaml `source` has no `url`. | Cite the URL or drop the claim; make the citations agree |
| F9 | low | fill | The checkerboard grating tiles over the field are neither drawn nor withheld. | Withhold |
| F10 | low | teardrops | Each disc is bisected by a thin vertical line, which fits the bias reading. | Note in params.md |
| F11 | low | tags | The trench purpose is tagged [assumed] but is the owner's reading; the manifest desc reads "24 arms drawn [assumed]". | Retag; use plain words |
| F12 | low | photodiode-die bumps | They render dark grey; the picture shows them white. | BUMP render class |

Correct, within 1-3 px:
- inputs: three per AWG, two ending at gold blobs;
- trench;
- the extra AWG 2 port;
- loopbacks with two coupler kinds;
- the photodiode die, teardrops, TIA and pad rows.

Counts match the press: 8 lanes, 2 AWGs, the TIA, and 8 photodiodes withheld. The scale is right: 15000 / 986.6 = 15.20 um/px. Nothing is tagged [paper]. Bends: largest vertex turn 0.494 deg, minimum radius 486 um, no kinks seen. User text has no ids, paths or emoji.

Verdict: topology and the owner's observations are correct. Not ready to publish: F1-F3 need a fix pass, with F4-F8 in the same pass.
