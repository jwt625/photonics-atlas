# lit_490 batch report

Papers: lit:lin2007, lit:moille2019. verified_on 2026-12-07. Totals: 9 components, 44 metric rows, 0 attribute
rows. `merge_component_staging.py data/_staging/components/lit_490 --dry-run`: 0 errors (3 duplicate warnings belong
to merged rows of other papers: guo2024a, ni2025b, yang2018c).

Source identity: page-1 titles match both source rows. No correction / erratum.
- lin2007: the cached file is the Optics Express article (OE 15(25) 16604, 2007, DOI 10.1364/oe.15.016604, OSA footer
  on every page), not an IEEE copy as the dispatch note said; source.json also says venue Optics Express, route
  optica_browser, `institutional_stamp: false`. Text layer clean; equations garbled as usual, no values taken from
  them.
- moille2019: arXiv preprint 1907.11002v2 of the Optics Letters paper (OL 44, 4737, 2019; the preprint prints the
  journal DOI on p.1). Kept as the source per the dispatch note; values are from the preprint text and figures.

## lit:lin2007 (3 components / 10 metrics)

Modeling and review paper (Lin, Painter, Agrawal). No device is fabricated; every experimental number is cited.
Only the authors' own calculations not attributed to an earlier paper are entered, as `row_kind: design` rows:

| component | class | metrics |
|---|---|---|
| cmp_lit_lin2007_soi_strip_600x400 | waveguide_platform.straight (design, soi, air-clad) | beta2 -1520 ps2/km TE0 at 1550 nm (printed -1.52 ps2/m, FEM, simulated); width 600 nm, height 400 nm (design_target) |
| cmp_lit_lin2007_soi_strip_1750x400 | waveguide_platform.straight (design, soi, air-clad) | beta2 +590 ps2/km TE0 at 1550 nm (printed 0.59 ps2/m, FEM, simulated); width 1750 nm, height 400 nm |
| cmp_lit_lin2007_soi_strip_600x300 | waveguide_platform.straight (design, soi, air-clad) | modal (effective) index 2.76 TE0 / 2.32 TM0 at 1.55 um (simulated, method not stated); width 600 nm, height 300 nm |

Not entered:
- Every value the paper cites: n2, TPA coefficient, NFOM about 0.3, rho 1.27, Raman shift 15.6 THz, Raman FWHM
  105 GHz, phonon lifetime 3 ps, gR 4.3-76 cm/GW, free-carrier formulas (Soref), carrier lifetimes, measured Raman
  gains (6 / 6.8 / 2 / 3.1 / 13 dB), Raman laser threshold 20 mW, 0.22 dB/cm and 25 ns waveguide, 4 ps delay,
  150 nm conversion, CAR 25 (rule 3).
- Figs. 3-10 are all "After Ref." reproductions of the authors' own earlier or submitted papers (refs. 16, 17, 21,
  68, 73, 137): the 1551 nm ZDWL design of Figs. 7-8 (lin2006, already in the atlas), the about 9 dB CARS gain
  (Fig. 8, ref. 68), the 1.8 x 0.4 um mid-IR design with ZDWL 2349 nm (Fig. 9, ref. 137, submitted), the 3-mm
  supercontinuum (Fig. 6), soliton figures and the photon-pair waveguide (Fig. 10). Values the paper attributes to
  another paper of the authors are cited values.
- Generic estimates on assumed parameters (not components): Ep << 125 pJ and Ep about 20 pJ for an assumed mode area
  of 0.5 um2; FCA << 0.4 dB/cm at 0.2 GW/cm2; 35 / 50 MW/cm2 thresholds; carrier lifetime < 60 ns for an assumed
  0.2 dB/cm; < 100 ps for parametric gain; FCI-induced beta2 -0.02 ps2/m and beta4 for "a typical silicon
  waveguide"; |rFWM| values; 0.4 GW/cm2 in a 5-cm waveguide.
- Zero-dispersion wavelengths of the Fig. 2 designs (TE0: 1328 nm for 0.6 um, 1577 nm for 1.0 um, 2322 nm for
  1.75 um; ZDWL tunable from 1.2 to beyond 3 um): no registry parameter (see gaps). The 1.0 x 0.4 um design has no
  other printed value, so it is not a row. Fig. 2 curves (TM beta2 minima etc.) not read: no printed values beyond
  the text.
- Free-carrier enhancement 26 % (TE) / 50 % (TM) for the 600 x 300 nm waveguide: no parameter (in component notes).

Judgment calls:
- Fig. 2 (FEM beta2) carries no "After Ref." in its caption, unlike Figs. 3-10, so it is treated as this paper's own
  calculation, although the dispersion-tailoring idea is credited to refs. 13 / 149 (ref. 13 is the authors' own
  2006 letter). If the coordinator reads Fig. 2 as a restatement of ref. 13, drop the two GVD rows (and their
  components).
- erdogan1997 (lit_488) left tutorial design examples out; here the designs are specific waveguide cross-sections
  with printed simulated numbers, the dispatch note asked for own simulated design results as `simulated`, so they
  are kept as `design` rows. The coordinator may drop all three lin2007 rows if review-paper design examples should
  stay out.
- beta2 printed in ps2/m converted x1000 to ps2/km, basis kept `simulated` (arithmetic on a simulated value stays
  simulated); a merged precedent (chen2025a) used `derived` for the same conversion.
- Modal index ni = c beta / omega entered as `effective_index` (calculated mode index; method not stated ->
  `simulated`).
- Platform `soi` (the paper says SOI; Fig. 2 inset: Si on SiO2, air top cladding).

Missing fab / facility orgs: none (design only; acknowledgement lists funding only).

## lit:moille2019 (6 components / 34 metrics)

Si3N4 (780 nm, SiO2-clad) microrings, R = 23.3 um, with straight vs pulley bus coupling for octave-comb extraction.

| component | class | metrics |
|---|---|---|
| cmp_lit_moille2019_ring_straight | resonator.ring | Qc 1.9e6-1.7e7 pump band (Fig. 4(a)); R 23.3 um, 780 nm |
| cmp_lit_moille2019_ring_pulley_lc15 | resonator.ring | Qc 1.8e6-4.2e7 pump band (bulk 1.8e6-3.3e6, one outlier), 2.1e7-4.2e7 near 280 THz; Lc 15 um; R, thickness |
| cmp_lit_moille2019_ring_pulley_lc17 | resonator.ring | Qc 1.1e6-2.4e6 pump band, 1.8e7-2.3e7 near 280 THz; Lc 17 um; R, thickness |
| cmp_lit_moille2019_ring_pulley_lc40_rw1400 | resonator.ring | Qc 1.3e5-3.7e6 over 182-207 THz (Fig. 3(a)); G 800 nm, W 750 nm, RW 1400 nm, Lc 40 um, R, thickness |
| cmp_lit_moille2019_ring_pulley_lc40_rw1500 | resonator.ring | Qc 1.7e5-2.4e7 over 182-207 THz; same geometry, RW 1500 nm |
| cmp_lit_moille2019_ring_pulley_lc40_rw1600 | resonator.ring | Qc 1.8e5-4.3e7 over 182-207 THz; same geometry, RW 1600 nm |

All Qc rows are min-max ranges of the plotted fit results read off log axes (pages re-rendered at 6-10x in the scratch
folder; axis calibrated on the decade ticks; reading uncertainty about +/-0.1 decade, noted in each row).
Wavelengths: pump band 1550 nm (laser "centred around 1550 nm", points about 179-204 THz); short band 1050 nm (laser
"centred around 1050 nm", points about 282-291 THz); Fig. 3 rows 1448-1647 nm (printed 182-207 THz scan range,
converted, conversion noted in condition).

Not entered:
- Measured short-dispersive-wave extraction gain of the Lc 15 um pulley over the straight bus: "> 20 dB" (p.4, Fig.
  4(b)) / "about 20 dB" (abstract, conclusion): no registry parameter (component notes; see gaps).
- Anti-phase-matched (zero-coupling) frequencies of the Lc 40 um devices (Fig. 3(a) Qc peaks, Fig. 3(b) MI comb
  dips; no printed values): no parameter.
- Intrinsic Q about 3e6 "as measured in other bands" (p.4), also the assumed Qi of the eta curves: device and
  wavelength not identified (ambiguous sample identity); in component notes.
- Simulated: Fig. 1(b) / Fig. 2 Qc and overlap curves (design R 23.3 um, RW 1600 nm, W 550 nm, G 700 nm, Lc 15 / 17 /
  26 um; Lc 26 um design-only); "> 100 x" Qc difference between the 280 / 155 THz dispersive waves (p.2); anti-phase
  frequency shift about 5 THz per 10 nm bus width vs 50 nm ring width (p.4); extraction efficiency eta curves (assume
  Qi 3e6). No printed point values or no parameter.
- RW 1450 / 1550 / 1650 nm Lc 40 um devices: MI comb spectra only (Fig. 3(b)), no metric -> not rows.
- MI comb pump power 200 mW (Fig. 3(b)): measurement condition, not a component metric.
- Bus width / gap / ring width of the fabricated Fig. 4 devices: not stated (the Fig. 2 simulation values are not
  stated as the fabricated ones); left empty, noted.

Judgment calls:
- Qc basis `author_estimate` (not `extracted_from_figure`): the values come from single-resonance fits with intrinsic
  loss, coupling and backscattering, and the paper does not say how the under- / over-coupled ambiguity was resolved
  (same treatment as merged Q_c / Q_int fit rows, e.g. gao2022, yasui2026). Figure reading and its uncertainty are in
  the notes. Coordinator may prefer `extracted_from_figure`.
- `q_external` with `statistic: range` over all plotted points, including the one Lc 15 um outlier near 188 THz
  (about 4.2e7); the bulk range is in the note.
- Class `resonator.ring` (single rings characterized for coupling; not channel filters).
- Fig. 3 bus width: design 750 nm printed; the matching simulations use 723 / 733 nm (noted on the bus-width row),
  no measured width stated.
- Pulley Lc entered as `coupling_length_um` with "constant-gap arc wrapped around the ring" in condition.

Missing fab / facility orgs: none. No fabrication statement (author D. Westly is at the NIST Microsystems and
Nanotechnology Division, but the paper does not say who fabricated the rings); acknowledgement names programmes only
(DARPA DODOS / ACES, NIST-on-a-chip, UMD-NIST cooperative agreement). Fab and facility left empty.

## Registry gaps

1. `zero_dispersion_wavelength_nm` (waveguide_platform, resonator): wavelength where beta2 = 0 for the stated mode.
   Skipped: lin2007 1328 / 1577 / 2322 nm TE0 (p.19-20, Fig. 2, simulated). Earlier audits list the same gap
   (lit_268, lit_297, lit_347, lit_411, lit_438).
2. `extraction_enhancement_db` (resonator): increase of the out-coupled power of a comb line / band from the
   resonator to the bus relative to a stated reference coupler, positive dB, band and reference in condition.
   Skipped: moille2019 > 20 dB (about 20 dB) at the short dispersive wave, pulley Lc 15 um vs straight bus (p.4,
   Fig. 4(b), measured).
3. `zero_coupling_frequency_thz` (resonator): frequency of the anti-phase-matched (coupling null) point of a
   pulley / wrapped coupler. Skipped: moille2019 Fig. 3 (only plotted, no printed values).
