# Fidelity audit: rombouts2024-inp-bs-switch (2026-12-10)

Read-only, fresh context. Paper read in full; Figs. 2, 9, 10, 11, 21 opened. Figures: chip `.scratch/audit_fidelity/`.

| id | sev | where | evidence | fix |
|---|---|---|---|---|
| F1 | medium | placement `mmi_loop2`, `t_mmi2_mmi` | Picture: one 14-17 px band from x 599 to 672 at y 277, splitting by x 680. Layout MMI: 628-710 (+35 px), fan 24 px instead of about 45 px (`cmp_mmi_loop2.png`). Labelled loop fits (620-712 vs 628-710) | Recentre at x about 636; lengthen the fan |
| F2 | medium | netlist l.492 | `t_1x8_mmia.o1 -> t_1x8_mmib.o1` leaves 2 MMIs in the chain; paper: 3 cascaded (p.3, p.9). Fig. 2 schematic (p.3) puts MMI, MMI, SOA on the lower row, so the missing MMI is on `w1`, not on the loop | Route the chain through `t_1x8_mmi3` (withheld) or note it on `w1` |
| F3 | medium | `*_ec` withheld reason, params | Every facet row widens from FWHM 6-7 px (x 680-710) to 12-13 px over the last 25-35 px (o2, o3, wg loop, i3): the extent is resolved, the taper shape is not | Keep withheld; replace "not resolved" with the measured extent (about 35 x 70-100 um) |
| F4 | medium | netlist `bbox_px`, conf L | Boxes come from anchors plus cell lengths, so IoU is 0.99 on every MMI and SOA; the check could not catch F1 | Measure band ends on the picture |
| F5 | medium | missing features | Not drawn: etched text "SPANKE 4X4" (220-410, 305-335), "Designed by:" (330-550, 700-735), metal text "SMP01 23C19" (330-410, 1145-1190); tick row on the south edge (x 0-180, y 1437-1447); inner frame (x 21/765, y 32/1427); round marks at about (177, 343) and (704, 605) | Draw at measured positions, or list each as withheld |
| F6 | low | scale.yaml `fabric_soa_lengths`, params l.29 | `[paper: p.5 Fig. 10]` on a sum of 12 rank-matched readings | Tag `[estimate]` |
| F7 | low | i2o3, i2o1, 1 x 8 200 um rows | Tan segments that look like SOAs (x 325-490 y 217; 335-497 y 269; 405-453 y 1284) are drawn as M3 traces; which segment is active is a choice | Record as an interpretation |
| F8 | low | manifest | "Metal trace, S7 to t_1x8_soa200" (S8, S9): internal ids | "1 x 8 test, 200 um SOA" |
| F9 | low | checks.yaml `smooth.cells '^route_'` | `fan_*` (44) and `loop_t_*` (25) skip the tangent-break check | Widen the regex |

## Independent checks

- **Scale.** Butt-joint dips: i3o1 600 um / 204.9 px = 2.93; i1o2 550 / 190.0 = 2.89; 1 x 8 1150 / 399.7 = 2.88. Tan ends: 2.83-3.02. **2.89 [2.83, 2.95] holds.**
- **SOA lengths.** Fig. 9(a) (length, gain) matches the Fig. 11 path gains for all 14 SOAs (500 um set 13.2/11.5/10.7/9.1/4.0 vs i3o2/i1o1/i3o3/i1o4/i2o4 13.0/11.4/11.2/8.3/5.2); only i2o2 and i4o2 could swap. Fig. 11 crossing bars equal 0.13 dB times the built counts.
- **Die size.** The PDF places the image isotropically (0.12018 / 0.12010 pt/px). Die edges show on all four sides: the whole die, not a crop. A 4.6 mm height needs a 10 % vertical stretch, and 2 mm is less than the 2.24 mm measured. My bend fits could not test 10 % anisotropy because shading biases them. The conflict stands; leaving the stated size out of the scale is right.
- **Placement.** Pads within 1-2 px; lanes, switch MMIs (comb1 656-738 vs 659-741) and SOA ends within 0.3-2.5 px. Page port labels fall on the facet rows.
- **Bends.** Corner extent about 35 px (tangent circle 34.7-38.3 px), against 49 px for a 100 um Euler bend: the circular exception holds. Fan and loop floors agree with the measured offsets.
- **Text.** chip.yaml and README are clean.

## Verdict

No high findings. Topology, counts, SOA lengths and scale are sound. Fix F1, F2, F3 and F5 before publishing. F4: IoU gives no independent placement check.
