# Batch lit_424: distill report

Date: 2026-12-04. Papers: lit:liu2022i, lit:yuan2022, lit:camatel2008, lit:jost2015, lit:park2020. Each cached text
matches its source row (page-1 title checked; liu2022i and yuan2022 are the arXiv texts of the Optica / Optics Express
papers, same works). None is flagged `garbled_text_layer` or `low_text`; values dropped by the camatel2008 text layer
(Greek symbols, exponents, confidence bounds) and the park2020 figure values were read from page renders (park2020 panels
re-rendered at 300 dpi from source.pdf in the scratch folder).

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_424 --dry-run` ->
+12 components, +51 metrics, +0 attributes, 0 errors (no warnings on this batch's rows). No modulators in the batch, so no
component_attributes.csv.

| paper | components | metric rows |
|---|---|---|
| liu2022i | 3 | 26 |
| yuan2022 | 4 | 7 |
| camatel2008 | 2 | 9 |
| jost2015 | 0 | 0 |
| park2020 | 3 (2 fabricated, 1 design) | 9 |
| total | 12 | 51 |

## liu2022i (Optica 2022, 36 Hz integral-linewidth laser with a 4.0 m Si3N4 coil)

Components: `coil_1550` and `coil_1319` (resonator.other, sin; heim2025 coil precedent): Q_L, Q_i, propagation loss, FSR,
4.0 m length, 6 um x 80 nm core, 15 / 6 um claddings, 9.0 mm minimum bend radius, 3.5 um bus gap; `ecl_coil_locked`
(laser.ecl, Morton Photonics fiber-extended-cavity semiconductor laser): 1/pi integral and beta-separation linewidths,
locked (36 / 345 Hz) and free running (1.3 / 91 kHz).

Not entered:
- Allan deviation 1.8e-13 at 10 ms, drift 2.3 kHz/s locked vs 193 kHz/s free running (p.4, Fig. 3(b)-(c)): no parameter.
- Mode volumes about 1.0e10 / 0.6e10 um3 (p.2): absolute volume, `mode_volume_lambda_n3` excludes um3.
- Coil waveguide spacing 40 um (p.3): `pitch_um` not allowed on resonator.
- Bus coupling length: main text p.3 says 3.0 mm (1550) / 0.5 mm (1319), supplement p.13 says the reverse; not entered on
  either row (identity conflict), noted.
- Thermorefractive-noise model values (8 Hz integral linewidth, ADEV 5e-14, 1.2 Hz2/Hz at 1 Hz), PDH detector and shot-noise
  equivalents (4e-3, 6e-4 Hz2/Hz), photothermal estimate, ~3 dB fiber-to-chip loss (p.14, an input of a noise estimate,
  origin not stated): model estimates / setup values.
- 1319 nm stabilized laser (Fig. 4): frequency-noise plot only, laser not identified.
- Fig. 1(a) 2.5 cm x 4.2 cm device picture: which coil it shows is not stated.
- Earlier-work values (422 M / 720 M Q, ref. [23] 292 Hz, comparison systems): cited (rule 3).

Fab / facility: fab empty on the coils (no org named; process referred to the authors' earlier paper; no facility
acknowledged). Laser fab `org_morton_photonics` ("developed by Morton Photonics", p.3; maker of the laser under test).

## yuan2022 (Optics Express 2022, correlated self-heterodyne frequency-noise method)

Components: `dfb_free_running` (laser.dfb): white frequency-noise level ~1.2e5 Hz2/Hz, 0.75 MHz Lorentzian linewidth;
`dfb_sil_7m` (laser.sil, same DFB self-injection locked): 0.041 Hz2/Hz at 100 kHz, 0.015 Hz2/Hz at 1 MHz (lowest);
`sil_resonator_7m` (resonator.other): Q_i 150 million (origin not stated, author_estimate), length 7 m; `ecl_rio_orion`
(laser.ecl, commercial 1550 nm module): ~130 Hz2/Hz at 1 MHz read off Fig. 5.

Not entered: the COSH setup itself (measurement system: 0.01 Hz2/Hz floor, 40.4 dBrad2 RIN rejection, 70 dB dynamic range,
22.9 dB SNR gain; rule 13); Fig. 3(b) simulations; Fig. 6 15 m delay traces (method comparison); the manufacturer test
data trace (Fig. 5, vendor data).

Fab / facility: all empty. DFB maker not printed; resonator maker not printed (authors at Caltech, UCSB, Anello
Photonics; not inferred). Missing alias: "RIO" (printed "RIO ORION 1550 nm laser module", p.5 Sec. IV-A; fab role) for
`org_redfern_integrated_optics` if the org round confirms it.

## camatel2008 (JLT 2008, phase-noise measurement methods for narrow-linewidth CW lasers)

Components: `agilent_81640a` and `anritsu_mg9638a` (laser.ecl, purchased lasers under test, two units each; fab
`org_agilent_technologies` / `org_anritsu`): Lorentzian linewidths by OPLL (mean of the pair), signal source analyzer
(Agilent only), Michelson interferometer, delayed self-heterodyne (FWHM/2), and the declared vendor linewidths
(< 100 kHz / < 700 kHz, specification).

Not entered: Anritsu signal-source-analyzer linewidth (text 1.4 kHz +/- 100 %, Fig. 7 caption 807 Hz, authors call it
inaccurate, p.5); flicker and random-walk coefficients (no parameter); setup parameters (loop filters, ESA settings,
photodiode 800 V/W, LiNbO3 phase modulator Vpi 5 V: setup equipment); wavelength not stated anywhere.

Conflicts kept as notes: Agilent OPLL 7.88 kHz (text) vs 7.8 kHz (Fig. 2 caption); Agilent Michelson 8.3 kHz (text) vs
7.7 kHz (Fig. 9 caption): text values entered; Anritsu OPLL random-walk coefficient 0 (text) vs 1e6 Hz3 (Fig. 3 caption).

## jost2015 (Optica 2015, self-referenced microresonator comb): 0 rows

The resonator is a polished crystalline MgF2 whispering-gallery resonator on a pillar "several millimeters" in diameter,
coupled by a tapered fiber (p.2, Fig. 1); broadening is in highly nonlinear fiber and the 2f-3f interferometer uses PPLN
crystals and fiber lasers (p.3). Bulk crystalline resonator and bulk / fiber parts: out of scope (D411; tebeneva2024 /
kondratiev2017 precedents). Values not entered for that reason: FSR 14.0939 GHz, loaded Q about 1e9, ~130 fs soliton,
~300 fs / ~150 pJ after recompression, 2 W EDFA output.

## park2020 (Optica Memorandum 2020, heterogeneous GaAs-on-SiN lasers)

Components: `gaas_sin_laser` (laser.heterogeneous, platform other): > 10 mW SiN-waveguide-coupled CW power, lasing around
990 nm, threshold ~180 mA read off Fig. 2(c); `transition_design2` (waveguide_platform.transition, the fabricated
first-generation transition): best coupling efficiency > 70 % (ratio of the two laser sides, derived), simulated loss
0.76-0.92 dB over 700-980 nm (Fig. 1(d)), SiN ~350 nm, III-V ~2 um; `transition_design1` (design row): simulated < 0.5 dB
over 400-1000 nm and > 90 % coupling efficiency.

Not entered: Monte-Carlo "illustrative" transition at 900 nm (> 80 %, < 0.2 dB variation within +/- 100 nm; not tied to
either design, D159-style, noted); Fig. 1(d) Design 2 points at 400-600 nm (GaN/InGaN active material, not this chip);
Fig. 2(d) design-group values (no axis numbers); on-chip GaAs monitor photodetector (no value: no row); lithographic
alignment "better than 100 nm" (tool statement).

Fab / facility: `org_nexus_photonics` on the laser and Design 2 transition ("fabricated in our wafer-scale process", all
authors at Nexus Photonics; D84a). No facility named. Process name not printed (generic "wafer-scale heterogeneous
photonics flow": not entered).

## Judgment calls for the auditor

1. camatel2008 scope: the two purchased instrument tunable lasers are entered as laser.ecl rows (9 metrics). The paper
   calls them "external cavity tunable lasers" and does not describe their construction; if the coordinator treats
   catalogue bench instrument lasers as out of scope (D411 / D706 analogue), delete both components.
2. liu2022i laser row: the Morton Photonics fiber-extended-cavity laser kept as laser.ecl (morton2018 ruling: packaged
   FBG-cavity lasers stay laser.ecl), fab `org_morton_photonics` as maker of the laser under test; platform empty.
3. liu2022i Q_i: 1550 nm `author_estimate` (dip ~0.15, Q_i / Q_L ~1.45, regime assignment not described); 1319 nm
   `measured` (dip ~0, Q_i = 2 Q_L exactly; puckett2021 / D463 analogue). Loss rows `author_estimate` (group index not
   printed). Core thickness 80 nm entered over the supplement's 40 nm deposition statement (noted).
4. yuan2022 frequency noise entered as printed "SSB" values (jin2021 precedent, convention in condition) rather than x 2:
   the paper's own pair 1.2e5 Hz2/Hz <-> 0.75 MHz implies linewidth = 2 pi S (two-sided). Rule on conversion if wanted.
5. yuan2022 `ecl_rio_orion` is a single figure-read value (Fig. 5, log axis); fab empty pending the "RIO" alias.
6. park2020: the "< 0.5 dB" and "> 90 %" statements assigned to Design 1 (the only design whose Fig. 1(d) points are all
   below 0.5 dB; Fig. 1 caption names Design 1 "fully optimized"); measured > 70 % entered as `derived` (two-side power
   ratio) with method reference_structure; wavelength 990 nm inferred from the lasing wavelength.
7. camatel2008 linewidths entered as `derived` (kHz printed, Hz stored; fits of own data otherwise measured); OPLL values
   `mean` with n_samples 2 (half the combined PSD of the pair).

## Registry gaps

- `allan_deviation` (laser): fractional frequency stability at a stated averaging time; liu2022i 1.8e-13 at 10 ms (p.4,
  Fig. 3(b)).
- `frequency_drift_hz_per_s` (laser, resonator): linear frequency drift rate; liu2022i 2.3 kHz/s locked, 193 kHz/s free
  running (p.4, Fig. 3(c)).
- `mode_volume_um3` (resonator): absolute mode volume; liu2022i about 1.0e10 / 0.6e10 um3 (p.2).
- `pitch_um` on resonator (coil waveguide spacing): liu2022i 40 um (p.3).
- Laser flicker / random-walk frequency-noise coefficients (Hz2, Hz3): camatel2008 p.3, p.5, p.6 (definition is
  model-specific; low priority).

## Missing orgs

- "RIO" (alias of `org_redfern_integrated_optics`?), fab role, yuan2022 p.5 Sec. IV-A ("RIO ORION 1550 nm laser module").
