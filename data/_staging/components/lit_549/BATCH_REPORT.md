# lit_549 batch report (yu2021, karpov2019, aflatouni2015a, wang2016f, davies2013)

All five cached texts match their source rows (page-1 titles); none is a correction or erratum. yu2021 is the arXiv v1
preprint (2002.12502) of the Nature Photonics paper and karpov2019 the arXiv v2 preprint (1903.07122) of the Nature
Physics paper: kept, preprint status in every component note. davies2013 is the ECOC 2013 (IET) paper Th.1.B.3 from
its Xplore copy. No text layer was garbled; figure values (yu2021 Fig. 2(C) legend, karpov2019 Fig. 1(f) axis) were
read from the page renders.

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_549 --dry-run`
-> +15 components, +51 metrics, +0 attributes, 0 errors, no warnings on this batch. No modulator rows, so no
`component_attributes.csv`.

## Per paper

### lit:yu2021 (Ta2O5 edge-less photonic-crystal ring resonators, NIST / CU Boulder): 3 components / 11 metrics

| component | class | metrics |
|---|---|---|
| phcr_ta2o5 | resonator.ring | 7: loaded Q about 4e5 (1550 nm band), D2/2pi 69.0 MHz -> 69000 kHz (derived), damage threshold > 1 W -> > 30 dBm (derived, typical), tantala 570 nm and BOX 3 um (design_target), ring width 1.3-1.5 um (derived), nanopattern amplitude 2.5-6.5 nm (Fig. 2(C) legend) |
| phcr_soliton_comb | laser.comb | 3: repetition rate about 1 THz (author_estimate, exact value not printed), RIN < -140 dBc/Hz to 1.8 GHz, heterodyne repetition-rate beat about 50 kHz wide |
| inverse_taper_facet | fiber_chip_coupler.edge | 1: about 25 % per facet, typical (measured, C band inferred) |

Not entered: mode shift epsilon_PhC (only in half-linewidth units; GHz only as Fig. 2(C) plot points); sech2 fit
bandwidth parameters of Fig. 3 (1.90 / 3.74 / 4.99 THz for RW 1.3 / 1.4 / 1.5 um, 4.21 THz two-pulse state; no
parameter, see registry gaps); near-octave spectrum of Fig. 4(D) (no span printed) and its F^2 = 8.7; pump powers
(36 mW on chip, 38-136 mW) kept as notes; breather tone 878 MHz; ring radius and nanopattern period not printed;
Fig. 1 / Supp. LLE simulations (theory, no component value).

### lit:karpov2019 (soliton crystals in Si3N4 microresonators, EPFL): 5 components / 8 metrics

| component | class | metrics |
|---|---|---|
| ring_100ghz | resonator.ring | 4: FSR about 100 GHz (nominal, author_estimate), loaded Q about 1e6, linewidth 150-200 MHz, D2/2pi about 1.2 MHz -> 1200 kHz (derived) |
| comb_100ghz | laser.comb | 1: single-soliton repetition rate 95.78 GHz (Fig. 1(f) axis offset, extracted_from_figure) |
| ring_20ghz / ring_200ghz / ring_1000ghz | resonator.ring | 1 each: nominal FSR (author_estimate) |

Not entered: critical pump power about 0.25 W for deterministic perfect-soliton-crystal formation and the 0.15 / 0.20
/ 0.25 / 0.80 W sweep statistics (no parameter; a state-formation threshold, not an oscillation threshold); supermode
contrast >= 60 dB and the almost 40 dB supermode enhancement of the 87-soliton crystal (no parameter); supermode
spacings (X x FSR) not printed as numbers; stability-chart simulations; cross-sections of all rings not printed.

### lit:aflatouni2015a (silicon nanophotonic coherent imager, Caltech): 3 components / 7 metrics

| component | class | metrics |
|---|---|---|
| pixel_gc | fiber_chip_coupler.grating | 2: 40 % average coupling efficiency (author_estimate, origin not stated), 16 pixels |
| ge_pd | photodetector.ge_waveguide | 1: responsivity 0.7 A/W (measured, 1550 nm inferred, bias not stated) |
| si_wg_500x220 | waveguide_platform.straight | 4: 1.8 dB/cm average (measured), 500 nm, 220 nm, BOX 2 um |

Not entered: pixel effective area 17 x 17 um (aperture, not a grating dimension); pixel pitch (only implied by the
50 um lateral resolution); reference grating coupler, 1-to-16 Y-junction tree, Y-junction combiners, thermal phase
modulator (no values); system results (15 um depth resolution, 0.5 m range, index contrast) are imaging-system
values. The same group's projector paper (lit:aflatouni2015, merged) prints the same 1.8 dB/cm on the same IME
platform; this imager paper was published first and cites neither, so the value is kept here as its own statement.

### lit:wang2016f (drop-port study of a single-soliton Si3N4 microcomb, Purdue): 3 components / 19 metrics

| component | class | metrics |
|---|---|---|
| sin_ring_r100 | resonator.ring | 13: R 100 um, 2 um x 800 nm, gaps 500 / 1000 nm, beta2 about -61 ps2/km measured and -52 simulated, FSR about 228 GHz, bus / drop power coupling 0.046 / 0.0016 % per round trip (derived from 4.6e-4 / 1.6e-5), intrinsic round-trip loss 0.0074 dB (derived from 1.7e-3), Q_i about 3e6 at 1551.25 nm (derived) and about 2.5e6 at 1560.49 nm (author_estimate) |
| soliton_comb | laser.comb | 5: overall pump-to-comb about 0.5 % (through port), intracavity comb fraction about 75 % (1551.27 nm) and 85 % (1560.49 nm) in the soliton state, 46 % in the chaotic state (all derived, Table 1 checks in notes), pulse about 74 fs (author_estimate: bandwidth-limited assumption) |
| facet_coupling | fiber_chip_coupler.edge | 1: fiber-to-fiber loss about 6 dB |

Not entered: per-facet 3 dB (authors' equal-split assumption); intracavity powers in W; pump-to-adjacent-line ratios
(39 / 37 dB through, 11 / 8 dB drop); through / drop coupling contrast 14.6 dB (ratio of entered values, in notes);
CW background about 0.5 % of the soliton peak; pump phase offset about -0.42 rad; total cavity power drop to about
16 % on entering the soliton state.

### lit:davies2013 (Oclaro DSDBR laser, ECOC 2013): 1 component / 6 metrics

| component | class | metrics |
|---|---|---|
| dsdbr_laser | laser.tunable | 6: Lorentzian linewidth < 200 kHz, fiber-coupled power > 16 dBm (module), SMSR > 48 dB (abstract > 40 dB, in notes), tuning range 40 nm, module power dissipation < 3 W (75 C ambient), rear-DBR comb spacing 5 nm as intracavity-filter FSR (author_estimate) |

Not entered: supermode suppression ratio > 43 dB (registry gap); effective linewidth about 20 % above Lorentzian for
an earlier design iteration (cited, ref. 8); modeled DBR reflectivity spectra (Fig. 3); per-channel values of Figs.
4-7 (the text bounds were entered instead).

## Fab / facility orgs

- yu2021: fab `org_national_institute_of_standards_and_technology`, facility `org_boulder_microfabrication_facility`
  (acknowledgment p.6 names the facility as where the devices were fabricated; first-person fabrication p.3).
- karpov2019: fab `org_epfl` (author contributions p.9), facility `org_center_of_micronanotechnology` (p.9).
- aflatouni2015a: fab `org_astar_ime` (p.7 'fabricated in IME silicon-on-insulator technology node') and
  `org_optoelectronic_systems_integration_in_silicon` (p.9 OpSIS foundry thanked for the fabrication), as in the merged
  lit:aflatouni2015 rows.
- wang2016f: none (no fabrication or facility statement; Birck Nanotechnology Center only as affiliation).
- davies2013: none (no fabrication statement; all authors at Oclaro).
- Missing orgs: none.

## Judgment calls

(a) yu2021 PhCR classed `resonator.ring` (a microring with an azimuthally uniform inner-wall nanopattern; ring modes
    except the shifted pump mode), not `resonator.photonic_crystal`; one row for the PhCR family of the paper
    (devices differ in nanopattern amplitude, gap and ring width; per-device geometry not printed).
(b) yu2021 fab NIST although authors carry mixed affiliations (CU Boulder dual, JQI): the acknowledgment names NIST's
    Boulder Microfabrication Facility as the place of fabrication.
(c) yu2021 the ~50 kHz heterodyne between +/-17th EO sidebands of adjacent comb lines entered as `rf_linewidth_hz`
    (down-converted repetition-rate beat), width definition not stated.
(d) karpov2019 20 / 200 / 1000 GHz rings kept as rows with only a nominal FSR (author_estimate); they could be dropped
    if nominal-FSR-only rows are unwanted.
(e) karpov2019 single-soliton repetition rate 95.78 GHz from the Fig. 1(f) axis offset (extracted_from_figure);
    the 100 GHz ring keeps the nominal "~100 GHz" FSR.
(f) aflatouni2015a receive pixels classed `fiber_chip_coupler.grating` (free-space illuminated, ashtiani2022-style),
    whereas the merged transmit pixels of lit:aflatouni2015 are `free_space_emitter.grating_emitter`; 1.8 dB/cm is
    `measured` here ("was measured") while the merged aflatouni2015 row is author_estimate ("about").
(g) wang2016f intracavity comb fractions entered as `pump_to_comb_efficiency_pct` ("power transfer from the pump to
    the comb", condition says intracavity) including the chaotic-state 46 %; Q_i 3e6 `derived` (regime fixed by the
    joint through / drop fit), Q_i 2.5e6 `author_estimate` (extraction not described).
(h) davies2013 rear phase-grating DBR peak spacing 5 nm entered as laser `fsr_nm` (intracavity filter FSR,
    author_estimate); temperature 50 C applied to linewidth, power, SMSR and tuning rows from the abstract.
(i) yu2021 nanopattern amplitude 2.5-6.5 nm from the Fig. 2(C) legend as `sidewall_corrugation_depth_nm`
    (peak-to-peak on one wall), `extracted_from_figure`.

## Registry gaps

1. `sumsr_db` (laser): supermode suppression ratio of a sampled / phase-grating / DSDBR laser, suppression of the
   strongest longitudinal mode within a non-selected peak of the reflection comb relative to the lasing mode,
   positive dB, OSA RBW in condition. Skipped value: davies2013 > 43 dB, p.3 Fig. 5 (RBW 0.1 nm).
2. `comb_envelope_bw_thz` (laser, comb): spectral width of a soliton comb envelope from a sech2 fit, with the fit
   form in condition (the paper's BW parameter of 10 log(sech2((x - x0) / BW)), not a FWHM). Skipped values: yu2021
   Fig. 3 1.90 / 3.74 / 4.99 THz (RW 1.3 / 1.4 / 1.5 um) and 4.21 THz (two-pulse state), p.4 Fig. 3. Low priority:
   comb_span_nm covers level-based spans only.
