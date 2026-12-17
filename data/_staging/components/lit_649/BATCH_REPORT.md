# lit_649 batch report

Date 2026-12-16. Papers: hatakeyama2004, kazmierczak2005, wang2010a, ding2011. Total 15 components, 100 metric rows, 0 attribute rows (no modulators). Page-1 title checked for each paper. Dry-run merge: 0 errors.

## lit:hatakeyama2004: 6 components, 32 metrics

- Single-ring filters R 20 um and R 25 um, series-coupled double-ring filter, two multilevel crossings (simulated loss), in-plane crossing (simulated reference).
- Not entered:
  - In-plane crossing crosstalk -31 dB (p.1): cited from ref. [2].
  - Pass-band dip of about 2.5 dB of the double ring (p.2): no ripple parameter, in notes.
  - Bus spot size 0.55 x 0.95 um (p.1): property of the earlier bus guide, width definition not stated.
  - Planarization step heights and separation-layer control (< 0.1 um): process figures.

## lit:kazmierczak2005: 2 components, 18 metrics

- Cross-based two-microdisk add-drop filters with 200 nm and 100 nm gaps.
- Not entered:
  - Width of the 100 nm gap resonance (Fig. 9): described only as enlarged, and split by the Fano feature.
  - Drop level against through level: arbitrary units.
  - Crossing on its own: the 0.9 through level and about 4 dB are device-level values.

## lit:wang2010a: 4 components, 29 metrics

- Grating polarization splitter with Bragg reflector, simulated version without reflector, a-Si wire, width taper.
- Not entered:
  - a-Si material loss 1.5 dB/cm "in an optimal case" (p.1): general statement with a reference.
  - Typical grating efficiency 20-35 % (p.1): earlier work.
  - TE reference structure curve (Fig. 5, dashed): the paper only says it agrees with the main result.
  - Simulated upward / downward power (Fig. 3, "< 3 %" down): fractions of the input, not a directionality.

## lit:ding2011: 3 components, 21 metrics

- Asymmetric-coupler splitter-rotator, polarization-diversity ring filter, single-ring comparison device.
- Not entered:
  - Power penalties 4 dB and about 2.5 dB, BER curves: system results, in notes.
  - Path delay "less than 2 ps": estimate for the circuit layout.
  - SU-8 fiber couplers: dimensions only, no loss.
  - Simulated coupler (600 / 340 / 100 nm): field plots only.

## Judgment calls for the auditor

1. hatakeyama2004 Fig. 4 conflict: text and caption give R 20 um (FSR 10 nm, FWHM 0.23 nm), the label inside the plot gives R 25 um (8.4 nm, 0.49 nm). FSR x R is consistent within each set (200 and 210), so they are kept as two devices; drop loss and dip depth read from the plot go on the R 25 um row, core dimensions (caption) on the R 20 um row.
2. hatakeyama2004: multilevel crossings are `fabricated` rows with simulated loss only, because the crossings exist on the chips.
3. hatakeyama2004: fab `org_yokohama_national_university` from "we developed a new perfect planarization process" plus devices made with it; borderline, the device sentences are passive.
4. kazmierczak2005: fab `org_cea_leti` from thanks to a named staff member "for the realization of the devices"; borderline.
5. kazmierczak2005: microdisk add-drop filters in `wdm.mrr`. Insertion loss about 4 dB `device_total`: attributed to the crossing, removal of the fiber coupling not stated.
6. kazmierczak2005: simulated overlaps (0.97, < 1e-4) read as power fractions.
7. wang2010a: one `fiber_chip_coupler.grating` row (no extra `polarization.pbs` row); the extinction ratio is `crosstalk_db`, since `per_db` is not allowed for couplers. The printed bound is for the sum over both ports; Fig. 5 exceeds it near 1551 nm (about -17.5 dB), in the note.
8. wang2010a: per-coupler efficiency `loopback_half`, `derived` (halved fiber-to-fiber loss).
9. wang2010a: platform `soi` as the paper names it, though the stack is deposited amorphous Si. Fab `org_kth_royal_institute_of_technology` only; borderline.
10. wang2010a: TE loss printed as "6.2 + 0.64 dB/mm", read as +/-.
11. ding2011: polarization-diversity ring as one `wdm.mrr` row (as the fukuda2008 polarization-diversity ring filter).
12. ding2011: splitter-rotator extinction about 15 dB and the single-ring Q / FSR `author_estimate` (origin not stated).

## Missing orgs

None to add. ding2011: passive fabrication, no organization named; fab empty.

## Registry gaps

- Pass-band ripple / dip of a filter (hatakeyama2004 p.2, about 2.5 dB). Proposal: `passband_ripple_db`, dB, class `wdm`, maximum minus minimum transmission inside the pass band.
- Polarization extinction of a grating coupler used as splitter (wang2010a p.3): allow `per_db` for `fiber_chip_coupler`.
