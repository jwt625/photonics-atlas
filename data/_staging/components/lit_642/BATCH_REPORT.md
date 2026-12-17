# lit_642 batch report (2026-12-16)

| paper | components | metrics |
|---|---|---|
| fitsios2014 | 4 | 22 |
| subramani2010 | 2 | 22 |
| total | 6 | 44 |

Page-1 titles match the source rows. No modulator rows, so no attributes file. `merge_component_staging.py --dry-run`: 0 errors.

## fitsios2014

Rows: SOA array, SOA-to-SOI butt coupling (simulated losses only), SOA-MZI 1 and 2.

Judgment calls:
- (a) SOA gain 25 dB, saturation power 10 dBm, polarization sensitivity 12 dB: printed for a pre-fabricated chip with no measurement described; `author_estimate`. Only the gain recovery times are called measured.
- (b) SOA-MZIs as `switch_fabric.other`, following the merged tsakyridis2020 SOA-MZI. Their `extinction_db` is the output-eye extinction ratio, stated in the condition.
- (c) "> 10 dB" insertion loss increase from the 3 um offset per facet: `simulated`, because the paragraph says its insertion loss values were calculated. Per facet or total is not stated.
- (d) Platform of the MZI rows `soi` (guiding circuit), of the butt-coupling row `other`.

Not entered:
- Expected misalignment loss <= 0.25 dB in later runs (p.3): projection.
- SOA width 10 um (p.2): not clear whether ridge, mesa or pad.
- 15 mm x 58 mm silica device (p.1): cited.
- Chip area 1.48 cm2, trench and gold thickness: in notes or chip-level.

## subramani2010

Text layer drops symbols; numbers read from the page renders. Rows: Fabry-Perot waveguide laser, Er:Ta2O5 rib waveguide.

Judgment calls:
- (a) Launched threshold 14 mW and slope 0.3 % `measured` (conclusion: "measured"); absorbed-pump values 4.3 mW and 1 % `author_estimate` (modelled absorption 0.31).
- (b) The Fig. 3 line reaches zero near 14.9 mW, not 14 mW. Printed value kept, conflict in the note. Alternative: `author_estimate`, since 14 mW lies below the fitted data (15.0-15.8 mW).
- (c) Lasing range conflict, 1558-1562 nm (abstract) vs 1556-1560 nm (conclusion): not entered; the 1558.8 nm line is.
- (d) Propagation loss 0.65 dB/cm is an upper limit in the paper: qualifier `le`.

Not entered: 0.4 dB/cm slab loss at 633 nm and 2.3 ms lifetime (ref. 8); predicted 0.78 % slope (idealized model); 2.3 dB per mirror excess loss (note).

## Missing orgs

None needed. Fab empty on all rows:
- fitsios2014: no fabrication statement; VTT Technical Research Centre of Finland is an affiliation only.
- subramani2010: first-person deposition (p.1 Sec. II), but authors at the University of Southampton (3) and Universidad Politecnica de Valencia (1).

## Registry gaps

- Gain recovery time of an SOA: 156 ps (10/90) and 87 ps (1/e), fitsios2014 p.3. Proposed `gain_recovery_time_ps` (amplifier), definition in condition.
- Power penalty: 0.8 dB at 12.5 Gb/s, 2 dB at 10 Gb/s, fitsios2014 p.4. Proposed `power_penalty_db` (switch_fabric, amplifier, wdm), rate and error rate in condition.
- Data rate of an all-optical switch: 12.5 and 10 Gb/s, fitsios2014 p.4. Allow `data_rate_gbps` for switch_fabric.
- Emission and absorption cross-section: 4.4e-21 and 4.8e-21 cm2, subramani2010 p.1.
