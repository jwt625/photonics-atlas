# lit_430 batch report

Distilled 2026-12-04. Papers: lit:li2021c, lit:liu2019e. Totals: 5 components / 34 metric rows / 0 attribute rows (no
modulator rows). `merge_component_staging.py data/_staging/components/lit_430 --dry-run`: 0 errors (the 3 warnings are
pre-existing merged rows of other papers). Page-1 titles checked: both cached texts are their source rows' papers. No
existing component rows for either source.

## li2021c (0 components / 0 metrics)

PhotoniX 2021 review ("REVIEW" on p.1; 35 pages incl. 271 references) of subwavelength (SWG / hybrid plasmonic)
silicon devices. Every device value is credited to a reference, including the authors' own group's papers, so nothing
is entered (rule 3; reviewed values and the authors' earlier work reproduced in a review, D259 / D408; review precedents
D649, D688, D793, D795, D855).

- Text: polarizers (refs. [24], [26], [28], [31], [32], [37], [38], [48]), PBSs ([61], [65], [75], [82], [83], [88]-[90]),
  PRs / PSRs ([99], [102], [117]), 2x2 splitters ([133], [138], [140]), SWG edge coupler ([173]), mode (de)multiplexers
  and couplers ([174], [187], [190], [191], [193]), mode converters / exchangers ([203]-[205], [207], [213], [214]),
  dual-mode splitter ([220]), multimode bends ([233], [237]-[239]), multimode crossings ([248], [251]), Bragg / add-drop
  filters ([253]-[256]), sensors ([258]-[260]), EO-polymer SWG modulator ([261]), VO2 switch ([262]), slow light
  ([263], [264]), delay line ([265]), spectrometer ([270]), phase shifter ([271]).
- Tables 1-4 (p.4, p.11, p.13, p.14): comparison tables of cited works (rule 3).
- Figs. 1-13: every caption ends with the source reference (reprinted figures of cited work).
- Judgment call (auditor): p.25 "More recently, a silicon SWG microdisk sensor for mid-infrared was also proposed and
  demonstrated" (R = 6 um, FSR 40.3 nm, 390.4 nm/RIU) carries no reference number in that sentence. It is reviewed as
  earlier demonstrated work in a review section that cites [258]-[260] around it, not presented as a new result of this
  paper; not entered (D80i reading: not clearly the paper's own result; review precedent D649 / D793).
- Platform-level numbers (HPWG ~0.01 dB/um, SSWG ~2 dB/cm, p.2 / p.23-24) are cited ([6]-[13]); not entered.
- Fab / facility: none (no fabrication by the authors in this paper). No missing orgs.

## liu2019e (5 components / 34 metrics)

Optics Express 2019, submicron-radius add-drop microring filter (Zhejiang University with Hewlett Packard Labs).
Restricted source: facts and locators only.

- `cmp_lit_liu2019e_mrr_4ch_r0p8` `wdm.mrr` (four-channel add-drop filter, rings R 0.80-0.83 um on one bus; channel
  filters in a WDM path, D400), platform `soi_strip` (Fig. 1(b) strip with SiO2 cladding, D824). Measured: drop excess
  loss ~1.8 dB `de_embedded` / `reference_structure` (straight-waveguide normalization), 3-dB bandwidth ~0.8 nm, FSR
  93 nm (MRR #4). Figure-read: four resonance wavelengths ~1584 / 1594 / 1605 / 1615 nm (Fig. 5(b), +/- 1 nm).
  Derived: channel spacing ~10.3 nm (31 nm / 3). Simulated (design R1 0.8 um, theta 20 deg): FSR 94 nm (3D-FDTD),
  resonance 1597.3 nm, kappa0 1.36 % (TE0-TE0) and kappa1 0.0946 % (TE0-TE1). Design geometry: radii 0.80-0.83 um,
  w1 850 nm, w2 325 nm, gap 212.5 nm, Si 400 nm, BOX 1 um, cladding 0.8 um, 4 channels. 18 metrics.
- `cmp_lit_liu2019e_mrr2_r0p81` `resonator.ring`: the paper's spectral fit of MRR #2 (Fig. 5(c)): round-trip loss
  ~0.4 dB `measured` (standard fit of own data, jin2018 precedent), power coupling ~1 % `derived` (0.01 x 100), radius
  0.81 um. 3 metrics.
- `cmp_lit_liu2019e_ring_bend_r0p8` `waveguide_platform.bend` (ring waveguide, R 0.8 um, w 850 nm): 0.006 dB/90 deg
  `simulated`, plus radius / width / thickness. 4 metrics.
- `cmp_lit_liu2019e_bus_bend_r1p575` `waveguide_platform.bend` (bent bus, R 1.575 um, w 325 nm): 0.009 dB/90 deg
  `simulated`, plus geometry. 4 metrics.
- `cmp_lit_liu2019e_bus_bend_w220_design` `waveguide_platform.bend`, `row_kind: design` (phase-matched w2 = 0.22 um bus
  not adopted): ~4 dB/90 deg `simulated`, plus geometry. 3 metrics.

Not entered, and why:

- Higher-order-mode (TE1) resonance suppression of the coupling-angle series (Fig. 6, all R = 0.8 um): 18 dB
  (theta 0 deg), 17 dB (15 deg), 17 dB (20 deg), 20 dB (30 deg) labels; text p.5 "-20 dB lower ... when theta = 30 deg".
  No registry parameter for the suppression of a spurious (higher-order-mode) resonance relative to the main
  resonance (see registry gaps). Without it the four coupling-angle rings have no performance metric, so they are not
  rows (rule 9); the angle series is described in the filter row notes.
- TE1 sub-peak about 20 nm blue of each main peak (p.5): qualitative offset, in notes only.
- Resonance shift ~+31 nm per 30 nm radius increase (p.5): no parameter for resonance shift per radius change
  (wavelength_sensitivity_width_pm_per_nm covers lateral widths only); used only for the derived channel spacing.
- Fig. 2 design curves: FSR over 120 nm at R1 = 0.7 um / w1 = 0.5 um (p.3), and "less than 0.01 dB per 90 deg bend,
  FSR larger than 90 nm" for the intermediate choice R1 = 0.8 um / w1 = 800 nm (p.3): design-sweep statements superseded
  by the w1 = 0.85 um example used everywhere after; not entered as separate design rows.
- Group-index curves (Fig. 2(a)) and n_eff R curves (Fig. 3(a)): curves without printed values.
- nSi 3.476 / nSiO2 1.455 (p.2): standard material indices used in the design (not measured, not the paper's own
  determination; refractive_index requires a measured or own-design value of a named film).
- Grating couplers (Fig. 4(b)): no value printed (only that their 3-dB bandwidth limits the measured span).
- Table 1 rows [9]-[12]: cited comparison values (rule 3); intro values for [9]-[12], [14] likewise.

Judgment calls for the auditor:

1. One `wdm.mrr` row for the four-channel filter (one loss and one bandwidth printed for all four rings; feldmann2019 /
   geng2009 precedent) rather than four ring rows; per-ring resonances as condition rows.
2. MRR #2 fit on a separate `resonator.ring` row (D396 one row per class; rule 10 "ring for loss extraction") because
   `roundtrip_loss_db` is not allowed on `wdm`; cross-noted both ways in plain words.
3. Design-stage simulated values (FSR 94 nm, resonance 1597.3 nm, kappa0 / kappa1 at theta 20 deg) placed on the
   fabricated filter row (D80e); the paper says the designed filters were fabricated but never states the coupling
   angle of the four-channel filter rings, and p.3 gives w1 = 800 nm while p.4 / Fig. 3 give 0.85 um. The design
   geometry is entered as `design_target` with this conflict in the notes (alternative: D159, geometry only in notes).
4. Drop-port loss entered as `excess_loss_db` (the paper's term in the abstract and text; Table 1 heads the column
   "Insertion loss"); xu2017a (same group, same straight-waveguide normalization) precedent. Could equally be
   `insertion_loss_db` `de_embedded`.
5. Wavelengths of the measured drop values: none printed; entered as 1584-1615 nm `wavelength_inferred` from the Fig.
   5(b) resonances (L-band region) rather than the stated "around 1550 nm" design wavelength. Simulated bend losses use
   the stated design wavelength around 1550 nm with `wavelength_inferred: true`.
6. Bend rows with simulated values only on the fabricated chip kept `fabricated` (D80e; liu2021c_aem_bend,
   cheung2019 precedents); the 0.22 um bus is `design` (not adopted).
7. Measured polarization not stated (devices designed for TE, p.2): measured rows leave polarization empty;
   simulated rows carry TE / TE0 as stated.

Fab / facility: fabrication sentence names only the process (248-nm DUV stepper, ICP dry etching, PECVD cladding,
p.4 Sec. 3) and no org; authors at two orgs, so fab is empty (D80b); `process_name` empty (generic process words). No
facility named; funding only. No missing orgs.

## Registry gaps

- `higher_order_mode_suppression_db` (proposed; classes wdm, resonator): suppression of a higher-order-mode (spurious)
  resonance peak relative to the fundamental-mode resonance peak in the drop or through response, positive dB, mode
  pair and port in condition. Skipped values: liu2019e Fig. 6 (p.5), R = 0.8 um rings at coupling angle 0 / 15 / 20 /
  30 deg: 18 / 17 / 17 / 20 dB (figure labels), p.5 text "-20 dB lower" at 30 deg.
- `resonance_shift_per_radius_nm_per_nm` (low priority; resonator, wdm): resonance shift per nm of ring-radius change.
  Skipped value: liu2019e p.5, about +31 nm per 30 nm radius increase (about 1.03 nm/nm), Fig. 5(b).
