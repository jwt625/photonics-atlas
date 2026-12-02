# lit_396 batch report

Distilled 2026-12-02 under the pic-component-distill skill (Contracts v4-v7). Dry run
`merge_component_staging.py data/_staging/components/lit_396 --dry-run`: +26 components, +132 metrics, 0 errors
(the two WARN lines are on rows of other batches).

All five cached texts match their source rows (page-1 titles checked). No correction / erratum, no other paper.
Text layers were usable; equation symbols missing from the manolatou1999 text layer (a, x, y, d, Q values) were read
from the page renders.

| paper | components | metric rows |
|---|---|---|
| lit:manolatou1999 | 14 (all `row_kind: design`) | 42 |
| lit:saber2018 | 2 (design) | 11 |
| lit:vivien2006 | 5 (4 fabricated, 1 design) | 33 |
| lit:zhu2010 | 1 | 10 |
| lit:cardenas2014 | 4 (3 fabricated, 1 design) | 36 |

## lit:manolatou1999 (High-density integrated optics, JLT 1999)

2D FDTD design paper: generic waveguides of index 3.2 in air, width 0.2 um; bends, T-junctions and crossings with
resonant cavities at the intersection. Every row is `design`, basis `simulated`, platform empty (no material or
platform stated, D422 / D423). Transmission / reflection fractions converted to dB stay `simulated` (D83f), formula
in notes. Figure reads of simulated curves `simulated` with reading uncertainty (D454). Polarization empty; condition
says the E-field is perpendicular to the simulation plane.

- Bends (`waveguide_platform.bend`): plain bend (Fig. 2 reads), square resonator a = 0.62 um (about 70 % peak ->
  1.55 dB), quarter-octagon a = 0.72 / x = 0.42 um (98.6 % max -> 0.061 dB; > 98 % over > 120 nm -> < 0.088 dB;
  reflection ~1e-4 -> 40 dB), quarter-disk r = 0.68 um (Fig. 8(b) reads), larger cavities a = 1 / 1.2 um (Fig. 9(c)
  peak reads).
- T-junctions (`splitter.other`): plain T (Fig. 11 reads), resonant T (total transmission close to 99 % -> 0.044 dB),
  asymmetric T family d = 0-100 nm (total >= 95 % -> <= 0.223 dB; d = 100 nm split read off Fig. 16), branching tap
  (Fig. 17(c) reads).
- Crossings (`crossing.other`): plain crossing (nearly 10 % sideways -> 10 dB; Fig. 19 transmission read), resonant
  crossings with one / two / three pairs of cuts (two pairs: 96 % -> 0.177 dB, crosstalk < 1e-3 -> > 30 dB; one and
  three pairs from Fig. 22).

Not entered:
- Coupled-mode Q estimates: square bend Q_e ~13, Q_o ~30 (p.3); crossings Q_e / Q_o 10 / 130, 46 / 1000, 130 / 1000
  (p.10). No q_external / q_intrinsic allowance on waveguide_platform or crossing (registry gap below); in notes.
- Reflections of the T-junctions and branching structure (~1e-4 resonant T, p.7; < 3.1e-3 asymmetric T, Fig. 16;
  0.003-0.0075 branching, Fig. 17(c)): `back_reflection_db` not allowed on splitter (registry gap).
- Cavity dimensions a, b, x, y, d, l, g: no registry parameters; in labels / notes.
- Three-pair crossing crosstalk: the Fig. 22 trace varies about 4e-4 to 1e-3 over the band, no single level read.
- Plain-T equal split (follows from symmetry, no result).

Judgment calls:
- Rows kept for a pure 2D-simulation paper (khilo2010 / D611 / D857 precedent) because the paper reports specific
  dimensioned designs with quantitative responses; plain reference structures kept as rows (laere2007 reference
  precedent, D622).
- Resonant T dimension y: text 0.44 um (p.6) vs Fig. 14 caption 0.42 um (p.7): conflict kept in notes (D417).
- Wavelength of printed peak values (98.6 %, 70 %, 96 %) taken from the figures with `wavelength_inferred: true`;
  the resonant-T 99 % row uses band `c_band` inferred.
- No `statistic: best` on peak-over-wavelength values of a single simulated design (skill rule 7 keeps `best` for
  "as low as" statements; auditor may prefer otherwise).

Fab / facility: none (simulation only; the supercomputer-center acknowledgment is not a fabrication facility).

## lit:saber2018 (all-silicon TM-pass polarizer, OE 2018)

Simulation-only paper ("propose and analyze via simulation"). Two `polarization.other` design rows, platform
`soi_strip` from the Fig. 2(b) cross-section (full-height Si and p-Si strips, D824 style).

- N = 1e21 cm^-3 design: per_db 30.11 dB and IL 3.08 dB near 1550 nm (Eq. 3 / Eq. 4 definitions), extinction_bw
  21.05 nm (ER > 20 dB) and 48 nm (ER > 10 dB), geometry L 15 um, W_Si 260 nm, W_p-Si 600 nm, gap 200 nm, h 340 nm.
- N = 9e20 cm^-3 sibling: ER 37.91 dB at 1595 nm (p.6), the design the authors rejected for the C-band.

Not entered: Fig. 4 parameter sweeps (no printed values other than the chosen point; "ER > 20 dB for L > 10 um" in
notes); Fig. 7 tolerance deltas (+27.8 dB ER / +1.62 dB IL for a 10 nm narrower Si waveguide; +7.8 / +14 dB for gap
-10 / +10 nm): no window criterion that fits `width_tolerance_nm`, in notes; Table 1 values of other works (rule 3);
doping concentration (no registry parameter, in core_material).

Judgment call: the p.9 sentence names W_p-Si for the -10 nm ER jump, while Fig. 7 and the following text tie it to
W_Si = 250 nm; noted as a conflict, not entered either way.

Fab / facility: none.

## lit:vivien2006 (high-efficiency grating couplers, JLT 2006)

- `gc_200nm` (period 500 nm, 30 nm grooves, Si 200 nm, BOX / cladding 700 nm, 30 x 100 um): coupling efficiency
  about 56 % (free-space Gaussian input, injected power Pin - (Pr + Pt), per_coupler, direct), > 25 % over
  1300-1320 nm, FWHM ~20 nm, centre 1310 nm (derived for the um -> nm rescaling, D256), optimum incidence 13.9 deg,
  emission rate 3341 dB/cm derived from the measured Lc = 13 +/- 1 um (power decay, registry conversion rule),
  directionality ~75 % (Pdr / (Pdr + Pdt)), geometry.
- `gc_380nm` (period 430 nm, 70 nm grooves, Si 380 nm): ~60 %, directionality ~75 %, geometry.
- `gc_sim_p430_e30` (design): Fig. 2 study, ~85 % simulated for 200 and 380 nm Si on 700 nm BOX.
- `taper_rib` / `taper_strip` (`waveguide_platform.other`, 1 mm linear, 30 um -> 1 um / 380 nm): simulated 95 % /
  ~75 % (fabricated rows with simulated values only, D80e).

Not entered:
- Measured taper transmissions ~92 % (rib) / ~62 % (strip), p.4: cited to ref. [7] (authors' earlier work, rule 3).
- Headline "about 50 % of the input power coupled into rib and strip waveguides" (abstract, conclusion): rests on the
  cited taper values, and 60 % x 62 % would not reach 50 % for strip (rule 3 / D159).
- Angular acceptance 3 deg FWHM (measured, Fig. 5) and plane-wave 0.5 deg: no angular-acceptance parameter
  (registry gap).
- Optimum beam waist 16-19 um (computed setup input) and the 16 um waist used: setup condition, not a metric.
- 82 % generic Gaussian-exponential overlap limit (p.2-3, partly credited to ref. [24]).

Judgment calls:
- 56 % kept as printed although the Fig. 5 maximum plots about 51 % (D417 note); likewise "> 25 % from 1.30 to
  1.32 um" vs ~23 % plotted at 1.30 um.
- Directionality 75 % entered on both coupler rows: the sentence states it for each thickness (D465, not D254).
- Fab `org_cea_leti` borderline from "the staff of the 200-mm cleanroom of LETI for the fabrication" (D84b); no
  facility (staff thanks). SOITEC Unibond wafers as supplier note only.
- Taper platforms `soi_rib` / `soi_strip` from the paper's own rib (partial etch) / strip (complete etch) definitions
  (p.1); the Si thickness each taper uses is not stated.

## lit:zhu2010 (seven-core MCF for PON, OE 2010)

One `fiber_interface.fan_out` row: the tapered multicore fiber connector (TMC), two units in Table 2. Insertion loss
0.38-1.8 dB per core (printed range, n = 14), per-unit averages 1.48 / 1.17 dB, crosstalk < -38 dB (printed bound,
stored 38 gt) and per-unit averages 39.8 / 41.8 dB, 7 channels, 38 um pitch, MCF MFD 8.3 / 9.3 um at 1300 / 1490 nm
(`author_estimate`, origin not stated). Platform empty (fiber device, ji2022 precedent).

Not entered:
- The 7-core MCF itself (attenuation 0.39 / 0.30 dB/km center core and 0.41 / 0.53 dB/km outer average at 1310 /
  1490 nm; crosstalk < -38 dB / < -24 dB after 11.3 km, Table 1; cutoff ~1200 nm; dispersion): transmission fiber,
  no component row (zhang2022 precedent).
- MCF-MCF PM fusion splice ~0.10 dB average over 10 splices (p.5, Fig. 4(b)): process result, no splice component
  (ji2022 precedent: test-assembly splice not entered). Auditor may prefer a `fiber_interface.other` row.
- Link budget (Table 3), 1:64 splitter (21 dB, set value), DFB / APD transceivers, BER results: system level.
- Per-core Table 2 values (summarized by the printed range and averages).

Judgment calls:
- Wavelength of the Table 2 measurement is not printed: 1310-1490 nm with `wavelength_inferred` (rule 8; Table 3
  applies the same TMC losses at both wavelengths).
- Printed "crosstalk less than -38 dB" kept although TMC #1 outer core 1 prints -37.9 dB (D417).
- Printed averages kept; the population is unclear (TMC #1 1.48 matches all seven cores, TMC #2 1.17 matches neither
  the outer-core 1.15 nor the all-core 1.04; Table 3 restates 1.48 / 1.16 as outer-core averages).
- Fab `org_ofs_fitel`: "We design and fabricate" / TMC "designed and fabricated", all authors at OFS Labs (D72).

## lit:cardenas2014 (etched facet tapers, PTL 2014)

- `etched_facet_taper_gap2um`: 0.7 dB per facet (as low as, 1550 nm, cut-back, lensed-fiber loss subtracted),
  3.1 dB cut-back intercept (two tapers plus lensed-fiber losses, scope fiber_to_fiber), Table I simulated values for
  top oxide 1 / 2 / 3 um, geometry (tip 160 nm, taper 100 um, 500 nm x 250 nm, BOX 3 um from the Fig. 1 label,
  cladding 2.4 um).
- `gap4um` / `gap6um`: Fig. 3(b) measured points ~1.1 / ~1.2 dB per facet (`extracted_from_figure`), Table I values,
  geometry.
- `taper_gap0um_design`: Table I 0 um column (0.27 / 0.22 / 0.22 dB).

Not entered:
- Propagation loss: not printed (Fig. 3(a) slope only).
- "Theoretical value of 0.2 dB" (p.2): matches the 0 um Table I column but the sentence does not name the gap (D159),
  in notes.
- "Additional coupling losses due to the oxide gap < 0.3 dB" summary of Table I (values entered individually).

Judgment calls:
- 0.7 dB per facet kept `measured` (printed value, D167 / D656), although the paper describes the arithmetic
  ((3.1 - 1.6) / 2 = 0.75, printed 0.7); an auditor applying D80a strictly would set `derived`.
- Cut-back lengths printed in mm (0.69 / 2.78 / 4.37 mm, p.2) vs cm on the Fig. 3(a) axis: conflict noted.
- Simulated Table I values placed on the fabricated rows of the matching gap with the simulated top-oxide thickness
  in condition (fabricated cladding 2.4 um).
- Fab empty: first-person "we fabricate" but authors at Cornell University and Morton Photonics Inc. (not
  unambiguous, D154 / D395). Facility empty: Cornell NanoScale Facility only in the funding sentence (D80c / D83e,
  levy2012 precedent).
- Oxide gap has no `fiber_chip_coupler` parameter (`gap_nm` not allowed): in label and core_material.

## Missing fab / facility orgs

- "OFS Labs" (lit:zhu2010 p.1 affiliation, fab): mapped to `org_ofs_fitel` via the existing alias "OFS"; the printed
  string "OFS Labs" is not an alias yet (also listed as unmapped in D888). Alias request, no new id.
- None else (CEA-Leti, Cornell orgs present; Cornell NanoScale Facility not used, see above).

## Registry gaps

| gap | skipped value + locator | proposed definition |
|---|---|---|
| `q_external` / `q_intrinsic` on waveguide_platform and crossing | manolatou1999 Q_e ~13 / Q_o ~30 square bend (p.3); crossings Q_e / Q_o 10 / 130, 46 / 1000, 130 / 1000 (p.10) | coupled-mode external / radiation Q of a resonant junction cavity |
| `back_reflection_db` on splitter | manolatou1999 resonant T reflection ~1e-4 (p.7), asymmetric T < 3.1e-3 (Fig. 16), branching 0.003-0.0075 (Fig. 17(c)) | reflection back into the input port of a splitter / junction, positive dB |
| angular acceptance of a grating coupler | vivien2006 3 deg FWHM of coupled power vs incidence angle (p.4, Fig. 5) | `angular_bw_fwhm_deg`: full width at half maximum of coupling vs incidence angle (beam waist in condition) |
| facet gap of an edge coupler | cardenas2014 SiO2 gap 0-6 um between taper tip and etched facet (p.1-2, Table I) | `facet_gap_um`: distance from the taper tip to the chip facet |
| dopant / carrier concentration | saber2018 p-Si N = 1e21 and 9e20 cm^-3 (p.6) | `carrier_concentration_per_cm3` (design value, dopant in condition) |
