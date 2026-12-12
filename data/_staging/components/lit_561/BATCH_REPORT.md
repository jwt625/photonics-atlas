# lit_561 batch report

Distilled 2026-12-11. Papers: lit:xue2021a, lit:chembo2013, lit:levy1996, lit:haus1998.
Totals: 3 components, 25 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings
are on rows already merged from other batches).

Page-1 title check: xue2021a, levy1996, haus1998 match their source rows. chembo2013: the cached text is arXiv
1210.8210 v1 titled "Spatiotemporal Model for Kerr Comb Generation in Whispering Gallery Mode Resonators"; the source
row carries the Phys. Rev. A title ("Spatiotemporal Lugiato-Lefever formalism ..."). Same authors and content (arXiv
version of the journal work); no rows taken from it either way.

## xue2021a (Phys. Rev. Applied 2021, PPLN-on-insulator energy-time entangled photon source)

Components 2, metric rows 13.

- `cmp_lit_xue2021a_ppln_spdc_waveguide` (`frequency_converter.shg`, `lnoi_rib`; 11 rows): SHG normalized efficiency
  2270 %/W/cm2 at 1471.52 nm (`derived`: single-point calculation; the printed 0.7 mW / 4 uW with the 6 mm poled
  length reproduce 2268 %/W/cm2, reference plane not stated); SH power 4 uW (`measured`); phase-matching fundamental
  1471.52 nm (`measured`); GVD about -60 ps2/km at 1475 nm (`simulated`; printed in fs2/mm, numerically identical);
  geometry `design_target`: poling period 4 um, poled length 6 mm, top width 1.4 um, etch 350 nm, film 600 nm, BOX
  2 um, sidewall angle 60 deg (Fig. 1(a) simulation parameter).
- `cmp_lit_xue2021a_output_taper_fiber_coupling` (`fiber_chip_coupler.edge`, `lnoi_rib`; 2 rows): about 25 %
  waveguide-to-fiber coupling at 1550 nm, `per_facet`, `author_estimate` (origin not stated); output width 4.5 um.

Values not entered and why:
- Photon-pair metrics (no registry parameter, D250 deferred): pair generation rate 2.79e11 Hz/mW (p.7), spectral
  brightness 1.53e9 Hz/nm/mW (p.7), CAR 599 (p.7), heralding efficiency 3.8 % (p.7), calculated rate 8.44e11 Hz/mW
  (p.13), Franson visibility up to 99.17 % (p.9). Kept in component notes.
- SPDC spectrum 130 nm FWHM measured (p.7, Fig. 3(a)) and about 200 nm calculated (p.13): `bw_fwhm_nm` /
  `bw_3db_nm` are not allowed for `frequency_converter` (registry gap below). In notes.
- Poling duty cycle about 50 % (p.5, Fig. 1(e)): `fill_factor` not allowed for `frequency_converter`. In notes.
- Bulk free-space grating WDM filter (3 dB IL, > 60 dB extinction, p.6), all-fiber Franson interferometer, CWDM,
  SNSPDs (70 %, 3500 Hz dark counts): setup equipment / bulk optics (rule 13, D411).
- Frequency-correlation rejection 32 dB adjacent / 40 dB non-adjacent (p.8): a joint-spectrum property measured
  through the bulk filter, not a component parameter.
- About 10 dB fiber-link loss to the detectors (p.7): setup.

Judgment calls:
- Class `frequency_converter.shg` (not `.other`): the only conversion efficiency the paper measures is SHG on the same
  waveguide; precedent cheng2024 / zhao2020 (SHG-tested SPDC waveguides).
- GVD conflict: text prints about -60 fs2/mm at 1475 nm (also the input of the App. calculation); the Fig. 1(b) red
  trace reads about -25 to -35 fs2/mm there. Printed value entered, conflict in notes.
- Fab empty: first-person fabrication ("We start from ...") with authors at three institutions and no org in the
  fabrication sentences (D80b, D395). Wafer supplier NANOLN in notes.
- Text layer: flagged garbled (page 12, appendix equations only). All values come from the clean prose of pp.4-9, 13
  and the Fig. 1 caption; Fig. 1(a) checked on the page render (p.17).

Missing fab / facility orgs: none (no fab or facility statement).

## chembo2013 (Phys. Rev. A 2013, LLE model of Kerr combs in WGM resonators)

Components 0, metric rows 0. Theory letter: every number (CaF2 disk a = 2.5 mm, Q0 = 3e9, FSR 13.36 GHz, 1560.5 nm,
soliton width about 500 fs, p.3-4) is an assumed simulation input or a simulated output for a hypothetical bulk
crystalline resonator (theory, and bulk crystal parts are out of scope, D411). Precedents: yariv2000, hjelme1991,
zhou2012, mcintyre1972 (0 rows).

## levy1996 (IEEE PTL 1996, Bi-YIG waveguide isolator with sputtered SmCo film magnet)

Components 1, metric rows 12.

- `cmp_lit_levy1996_biyig_isolator_smco_7p5um` (`nonreciprocal.isolator`, platform `other`): isolation up to 29 dB
  (`best`, 1520 nm from Fig. 2; printed over 1490-1560 nm); isolation >= about 23 dB over 1490-1560 nm and
  `isolation_bw_nm` >= 70 nm (both `extracted_from_figure`, span limited by the measured range); about 28 dB at
  1550 nm with no spurious field (Fig. 2 inset, `extracted_from_figure`); insertion loss 7 dB `device_total`
  (`measured`), about 1 dB waveguide absorption `de_embedded` (`author_estimate`, loss-budget term, split method not
  stated), < 0.5 dB magnet-added loss `on_chip_excess` (`measured`, before / after deposition); geometry
  `design_target`: length 3.5 mm, ridge 9 um wide, 0.5 um high, epilayers about 3.5 um, SiO2 buffer 0.25 um.

Values not entered and why:
- Facet reflections about 1.5 dB and coupling about 4.5 dB (p.3): end-fire butt coupling from a cleaved fiber into
  polished, uncoated facets; listed in the `includes` / `excludes` of the loss rows instead of a coupler row (the
  4.5 dB is the remainder of the budget, not a separate measurement).
- Forward-output ellipticity about 21 dB (p.2): `per_db` not allowed for `nonreciprocal` (registry gap below). In notes.
- Waveguide-layer index 2.19 (p.2): `refractive_index` not allowed for `nonreciprocal`; also likely a nominal
  material value. In core_material.
- Spurious-field tolerance 14 Oe (p.3) and calculated >= 47 Oe for a 1 mm device (rests on a 6 Oe saturation field from
  ref. [4]): no parameter; calculated value also rests on a cited input (rule 3). In notes.
- SmCo film magnet properties (8800 G, 6700 Oe, 16-18 MGOe): material properties of the magnet film, no parameter. In notes.
- 3.7 um SmCo film device: no performance value (did not saturate the waveguide). 22 um film result is ref. [4]
  (authors' earlier work, D259). "Losses as low as 0.5 dB/cm ... in similar films" is ref. [12] (rule 3).
- Footnote "commercially available pigtailed isolators ... > 42 dB, < 1 dB" (p.1): generic, not this work.

Judgment calls:
- "Up to 29 dB" entered as `statistic: best` (precedents bi2011, lira2012, song2025a), wavelength from the Fig. 2 peak.
- Insertion-loss rows have no printed wavelength: 1550 nm `wavelength_inferred` from the 1.55 um phase-matching design.
- Fab empty: passive fabrication with no org named; authors at Columbia University, Queens College (CUNY) and Lucent
  Technologies Bell Labs; the acknowledgment thanks one person for the SiO2 deposition (staff thanks, no org).

Missing fab / facility orgs: none.

## haus1998 (IEEE PTL 1998, noise-figure definition)

Components 0, metric rows 0. Definition / theory letter: no device or measurement (the "noise figure of 2" for an ideal
fully inverted high-gain amplifier and "about 50 photons per bit" are theoretical statements).

## Registry gaps (proposed)

1. Photon-pair source metrics on `frequency_converter` (and resonator / waveguide pair sources): pair generation rate
   (Hz/mW, on-chip, formula in condition), spectral brightness (Hz/nm/mW), coincidence-to-accidental ratio,
   heralding efficiency (%). Skipped: xue2021a p.7 (2.79e11 Hz/mW, 1.53e9 Hz/nm/mW, 599, 3.8 %). Already deferred in
   D250; recurring.
2. Phase-matching / SPDC spectral bandwidth on `frequency_converter` (allow `bw_fwhm_nm`, definition: FWHM of the
   generated or phase-matching spectrum, which wave in condition). Skipped: xue2021a 130 nm (p.7, Fig. 3(a)).
3. `fill_factor` for `frequency_converter` (poling duty cycle). Skipped: xue2021a about 50 % (p.5).
4. `per_db` for `nonreciprocal` (polarization extinction / ellipticity of the isolator output). Skipped: levy1996
   about 21 dB (p.2). Single value; low priority.
