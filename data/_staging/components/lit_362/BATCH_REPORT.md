# lit_362 batch report

Distilled 2026-11-30. Papers: lit:borselli2005, lit:keyvaninia2012a, lit:bock2010a, lit:obrien2007. Totals: 10
components, 61 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_362 --dry-run` -> +10 components, +61 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all four papers (no erratum, no other paper). obrien2007 is the arXiv version
(0803.1554v1) of the Science 2007 paper listed in the source row: kept as the same work (task note).

## lit:borselli2005 (high-Q Si microdisks beyond the Rayleigh limit, Opt. Express 2005): 7 components, 34 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_borselli2005_disk_r30 | resonator.disk | 8 |
| cmp_lit_borselli2005_disk_r25 | resonator.disk | 4 |
| cmp_lit_borselli2005_disk_r20 | resonator.disk | 4 |
| cmp_lit_borselli2005_disk_r15 | resonator.disk | 7 |
| cmp_lit_borselli2005_disk_r10 | resonator.disk | 4 |
| cmp_lit_borselli2005_disk_r5 | resonator.disk | 5 |
| cmp_lit_borselli2005_disk_series | resonator.disk (array-level row, D165) | 2 |

One row per disk radius (rule 9) plus one series row for values fitted over all radii (D165 / D513). Every radius row
carries its Fig. 4 intrinsic-Q range (8 modes: four highest-Qi doublets in 1410-1500 nm, read off the log axis,
+/- 5 %), radius, 344 nm device layer and 2 um BOX (design_target, purchased wafer). All modes TM-like, radial order 1
(p.4-5).

Values not entered and why:
- Normalized doublet splitting Q_beta = lambda0 / delta-lambda: 2.8e6 (R = 30 um, Fig. 2), 6.1e5 (R = 15 um, Fig. 3
  inset) and the per-radius Fig. 3 points: no dimensionless splitting parameter; `mode_splitting_ghz` (used for
  backscatter doublets in dirani2019 / dmitriev2022) would need lambda0 of each mode, which is not printed (only the
  1410-1500 nm range). Registry gap below.
- Roughness fit sqrt(Lc sigma_r) = 2.7 nm^(3/2) (p.6): no parameter for the product; sigma_r is not separated.
- Modelled Q_ss and Q_sa curves (Fig. 4): no printed numbers.
- Q_r >~ 1e8 for R > 1.5 um (p.4): private communication, ref. [17] (rule 3).
- R = 5 um pedestal rmax ~2.5 um, rmin ~1 um, hped ~1.2 um (p.8): no pedestal parameter; in component notes.
- Fig. 5 absorbed-power cubic fit coefficients (TPA, FCA terms): not printed; only Q_lin is entered.
- Comparison with the authors' earlier APL work (stars in Figs. 3-4, "factor of 2.5", "factor of 6"; ref. [9]): rule 3.
- Wafer resistivity 1-3 ohm cm (manufacturer data): in core_material text only.

Judgment calls (for the auditor):
1. Headline Q = 5e6 and alpha ~0.1 dB/cm placed on the R = 30 um row: the abstract / conclusion do not name the disk,
   but Fig. 4 puts the highest circle (about 5.0e6) at R = 30 um; the highest R = 25 um circle reads about 4.7e6
   (about 5 % lower, near the reading uncertainty). Wavelength 1410-1500 nm `wavelength_inferred` through that tie.
   If the auditor rules the tie too weak (D159), move both rows to the series row.
2. Headline Q entered as `q_intrinsic` `measured` (Fig. 4 caption "measured intrinsic quality factor") rather than
   `q_loaded` (the abstract prints an unqualified Q). D403: the coupling regime is not discussed for this point.
3. Fig. 2 Qc / Qs (3.4e6 / 4.5e6, "unloaded quality factors") `q_intrinsic` `measured`: dip only 3-4.5 %, so loaded and
   unloaded linewidths coincide on the under-coupled branch, but the text does not state the regime (D403 flag). The
   Fig. 3 inset Qc / Qs (1.8e6 / 1.7e6, 14 dB coupling depth) `author_estimate` (deep loading, regime unstated).
4. Fig. 3 inset tied to R = 15 um by the figure's dashed pointer lines.
5. R = 25 um row: the text series list (p.4) is R = 5, 10, 15, 20, 30 um, but Figs. 3 and 4 both plot a 25 um column;
   radius `extracted_from_figure` with a conflict note. Delete the row if the auditor prefers the text list.
6. Q_lin = (1.5 +/- 0.3)e6 (R = 5 um) and Q_b ~8.5e6 (series) as `q_absorption` `author_estimate`: Q_lin rests on the
   cited dn/dT (ref. [16]) and a calculated thermal resistance; Q_b on a model decomposition with cited indices. The
   Q_b upper limit "(3.7 - 8.8) x 10^6" entered as a range with qualifier `le` (vendor resistivity + cited data).
7. Fab `org_caltech` on all 7 rows: "we have fabricated" (p.9) plus the first-person process account (p.3); all three
   authors at Caltech Applied Physics (rule 12, D72; lee2012 / D425 precedent). No facility named.

Missing orgs: none (org_caltech exists). Wafer "Unibond" SOI: manufacturer not printed (note only).

## lit:keyvaninia2012a (ultra-thin DVS-BCB adhesive bonding of III-V to SOI, Opt. Mater. Express 2013): 0 components

Bonding-process paper. Reported quantities are process / material results with no optical component performance:
DVS-BCB bonding-layer thickness statistics (Tables 1-2: 35-36.5 nm full wafer, 43-48 nm quarter wafer, STD,
non-uniformity 8-16 %, bonded area 99-100 %; 29 +/- 3 nm FIB-SEM; 50 +/- 5 nm over six dies; 113 / 130 / 1050 nm thick
variants), bonding pressure 200-400 kPa, die placement accuracy 500 um, XRD rocking curves and PL FWHM of the MQW epi
(48 nm before, 52 nm after bonding), shear stress ~2 MPa (cited earlier work, ref. [8]). No laser, waveguide or
coupler is characterized (lasers using the process are only cited, refs. [7, 19-21]). Nothing entered (rule 9: no
performance metric of a component).
Org mentions for the record (no rows, so no fab field): SOI waveguide circuits fabricated in a CEA-LETI CMOS pilot line
(p.7, p.10, p.12; org_cea_leti exists); III-V epitaxy delivered by III-V lab (p.5, p.12; material supplier).

## lit:bock2010a (subwavelength grating waveguides in SOI, Opt. Express 2010): 3 components, 27 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_bock2010a_swg_wg_loss | waveguide_platform.straight (shared loss row) | 10 |
| cmp_lit_bock2010a_swg_wg_p300 | waveguide_platform.straight | 11 |
| cmp_lit_bock2010a_si_wire_ref | waveguide_platform.straight | 6 |

Values not entered and why:
- Wire-to-SWG adiabatic transformer "approximately 0.5 dB" (p.10): cited to ref. [33], the authors' earlier paper
  (rule 3 / D259); no transformer row (its 50 um length is geometry only).
- Fig. 6(b) / 6(c) total test-structure losses (about -22 to -31 dB vs length, Lambda 400 nm): the slope for this
  pitch is not printed; a fit of figure reads would be my own arithmetic.
- Duty cycle 50 % design / 33 % SEM and segment length a = 150 nm design: `fill_factor` is not allowed for
  `waveguide_platform` (registry gap below).
- Simulated mode overlaps (56 % / ~90 % / 96 %), wire confinement factors (< 5 % at 160 nm, 48 % at 300 nm wire width;
  wires that are not fabricated components here) and effective uniform-core indices 2.46 / 2.52 (effective-medium
  values are excluded by the `effective_index` definition).
- SU-8 index ~1.577 at 1.55 um and Si / SiO2 indices used in simulation: origin not stated or textbook (refractive_index
  takes only measured or source-set film values); in cladding text only.
- Fig. 8 MPB theory points for the SEM dimensions (about 1.5-1.65): not read; the text gives the measured ~1.5 and
  "excellent" agreement.
- Lambda 400 nm SWG: no row; its only data (Fig. 6(b)) have no printed loss value (see above).
- Earlier-work loss figures in the introduction (1-1.7 dB/cm wires, 4.1-8 dB/cm photonic-crystal waveguides;
  refs. [8, 9, 14-16]): rule 3.

Judgment calls (for the auditor):
1. Shared loss row (D159 / D513 precedent): the printed 2.1 dB/cm (best, TE), 2.6 dB/cm (typical), < 3.0 dB/cm (laser,
   C band) and PDL < 0.5 dB cannot be tied to one pitch: the test structures are described with Lambda 300 nm, 400 nm
   SWGs "were also included", and the Fig. 6(b) cutback data are captioned Lambda 400 nm; the 0.61 cm Fig. 6(a)
   waveguide pitch is not stated either. The row is labelled as the loss test-structure family.
2. Best 2.1 dB/cm: wavelength 1530-1560 nm `wavelength_inferred` (ASE source band; the Fig. 6(a) TE trace reads about
   2.1-2.3 dB/cm there). Typical 2.6 dB/cm: polarization left empty (not stated; ASE wavelength average).
3. Fig. 6(a) reads added: TE ~2.2 and TM ~2.5 dB/cm at 1550 nm, both ~3.2 dB/cm at 1480 nm (+/- 0.15 dB/cm trace
   width). PDL < 0.5 dB kept as printed with a note that the per-cm TE / TM gap reaches ~0.6 dB/cm near 1580 nm, so
   the bound fits the 0.61 cm device (D417 note).
4. Measured group index ~1.5 (TE and TM, one row `both`) `author_estimate`: the formula adds the mode-solver wire group
   index (rule 4). Placed on the Lambda 300 nm row: Sec. 3 names Lambda 300 nm for the MZI arm and the Fig. 8 theory uses
   that SWG's SEM dimensions; the Fig. 4(c) caption mentions 300 and 400 nm.
5. MPB group indices of the nominal 50 % design (TE 2.0-2.2, TM 1.8-2.0) `simulated` on the same fabricated row (D80e),
   condition says nominal, not the fabricated 33 % duty.
6. Si wire reference row kept with only simulated group indices (4.1 TE / 4.2 TM, mode solver) plus design / SEM widths
   and the 20 um U-bend radius (D80e); platform `soi_strip` (photonic wire, 450 x 260 nm2 cross-section; D434 / D459).
   Delete if the auditor treats it as an analysis input only.
7. SWG rows platform `soi` (segmented Si core, neither strip nor rib).
8. Fab empty on all 3 rows: "We used inductively coupled plasma reactive ion etching" (p.8) is first-person, but the
   authors are at National Research Council Canada and the University of Ottawa (first author at both), so the
   fabricating org is not unambiguous (D154, D83c). If the auditor reads the NRC Institute for Microstructural Sciences
   as the fabricating org, `org_national_research_council_canada` exists in the registry.

Missing orgs: none needed (no fab / facility set). "Institute for Microstructural Sciences, National Research Council
Canada" (p.1 affiliation) would map to `org_national_research_council_canada` if a fab is ruled.

## lit:obrien2007 (Optical quantum computing, Science 2007; arXiv version): 0 components

Perspective / review. No device of the author's own is characterized; the only numbers are cited or general
(single-photon counting modules ~70 % efficiency, thresholds 1 %, 2/3, 1e-3 to 1e-4, > 10,000 entangled pairs; all from
cited works or theory). Nothing entered (rule 3, rule 9).

## Registry gaps

| proposed parameter | classes | definition | skipped values (locator) |
|---|---|---|---|
| `q_beta` (unit 1) | resonator | normalized backscatter doublet splitting Q_beta = lambda0 / delta-lambda (total splitting of the cw / ccw standing-wave doublet), as printed; frequency form stays `mode_splitting_ghz` | borselli2005 2.8e6 R = 30 um (p.5 Fig. 2), 6.1e5 R = 15 um (p.6 Fig. 3 inset), per-radius points about 6.5e4 to 2.8e6 (p.6 Fig. 3) |
| widen `fill_factor` to waveguide_platform | waveguide_platform | SWG duty cycle = Si segment length / period (tooth fraction, D253) | bock2010a 0.5 design (p.5, p.8), 0.33 SEM (p.9) |
