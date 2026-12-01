# Batch lit_354 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7, DevLog-007 rulings). Dry run:
`merge_component_staging.py data/_staging/components/lit_354 --dry-run` -> +11 components, +46 metrics, 0 errors
(the 2 warnings are on merged rows of other batches). Page-1 titles match the source rows for all four papers.

| paper | components | metrics |
|---|---|---|
| stadler2014 | 0 | 0 |
| kittlaus2016 | 3 | 14 |
| nehra2022 | 2 | 4 |
| shoji2016 | 6 | 28 |
| total | 11 | 46 |

## lit:stadler2014 (IEEE Photonics Journal review, magneto-optical materials and isolators): 0 rows

- Every device value is cited work (rule 3): e.g. 52 / 80 / 90 / 95 % TE-TM conversion, 35 dB Faraday isolator,
  25 dB / 3.2 dB silica-hybrid isolator, 21 dB / 8 dB Si MZI isolator at 1559 nm, 28.3 dB / 15 dB GaInAsP isolator,
  10 000 deg/cm Faraday rotation (p.4-9).
- Fig. 8 garnet ridge waveguides "< 1 dB/mm" (p.10) are credited to refs. [129], [130] (the first author's earlier
  work): not entered (D259 / D408).
- Fig. 9 (p.11) is the review's own FDTD design of an alternating YIG / Ce:YIG quasi-phase-matched waveguide (beat
  length 7.5 um, 45 deg rotation over 350 um, 0.8 um YIG film in 3.75 um strips; simulation by a thanked REU student).
  No registry parameter holds a Faraday rotation angle or a beat length, so only geometry would remain: not a row
  (rule 9). Registry gap below.
- Missing orgs: none needed.

## lit:kittlaus2016 (arXiv 1510.08495v1 of the Nature Photonics paper; kept, noted on every row): 3 components / 14 metrics

- `fsbs_amp_2p9cm` (amplifier.other, soi_rib; kittlaus2017 precedent): peak Brillouin gain 6.9 dB measured and net
  on-chip amplification 5.2 dB derived (gain minus total loss) at 62 mW; net-gain threshold 5 mW; anti-Stokes notch
  > 11.1 dB (extinction_db, Supp. S5); 62 % cascaded energy transfer (power_conversion_efficiency_pct, as kittlaus2017);
  length 29000 um derived; ridge 1.0 um design_target.
- `suspended_ridge_wg` (waveguide_platform.straight, test_structure true): 0.18 dB/cm cutback (9 test waveguides,
  Fig. S1(b)); Kerr gamma 110 1/W/m simulated (from cited bulk n2 / beta_TPA); width 1000 nm derived, ridge height
  80 nm and membrane 160 nm design_target.
- `grating_coupler` (fiber_chip_coupler.grating, soi): 6.5 dB scope `unspecified` (per coupler or pair not stated);
  power handling ~17.8 dBm derived from "limited to ~60 mW by the input coupling method".
- Fab `org_yale_university`; H.S. (co-fabricator) is at POSTECH, not in the registry (see missing orgs).
- Not entered: Brillouin frequency 4.35 GHz (sim. 4.41 GHz), Brillouin Q 680, GB 1152 +/- 54 / 1120 +/- 180 /
  1020 +/- 190 W^-1 m^-1, free-carrier lifetime ~2 / 2.2 / 2.3 ns, F = 5.2, xi = 0.71, notch FWHM ~7 MHz (no parameter
  on amplifier; registry gaps); projections (30 dB over 20 cm, xi ~3.8, Q > 4 million, 10 mW lasers); 150 mW guided
  power (cited ref. [12]); TPA / FCA coefficients; sibling lengths 0.5-5 mm (GB 1840, Q ~1019) and serpentine devices up
  to 8.7 cm (only GB / Q or no number: no rows).

## lit:nehra2022 (arXiv 2201.06768v1 of the Science paper; kept, noted on every row): 2 components / 4 metrics

- `squeezer_opa_2p5mm` (amplifier.parametric): gain ~36.7 dB at 6 pJ read off Fig. 2(e) (OPG points,
  extracted_from_figure, +/- 0.5 dB reading; 2090 nm inferred); length 2500 um derived.
- `adiabatic_coupler` (wdm.other, dean2025 dichroic-coupler precedent): signal-path loss ~30 % -> 1.55 dB derived
  (measured with a 2090 nm auxiliary signal, p.5); pump leakage ~20 % -> crosstalk 6.99 dB author_estimate (origin in
  the Supplement, not cached).
- Platform left empty: film, cut and cross-section are not stated in this version (D422 / D423).
- Fab `org_caltech` (author contributions: R.S. fabricated, L.L. poled; nanofabrication at KNI), facility
  `org_kavli_nanoscience_institute` (guo2023 precedent).
- Not entered: Measurement OPA (5.0 mm) has no printed performance value (no row); squeezing 4.9 / 4.2 / 3.8 dB at
  ~2200 / 2090 / 1950 nm, anti-squeezing 9.7 dB, inferred 10.6 dB (~11 dB) squeezing, squeezing bandwidth 25.1 THz and
  OPG bandwidth 36.4 THz (registry gaps); required gain "> 33 dB" and Fig. 1 "50 dB" (illustrative); simulated
  improved coupler (> 95 % / < 5 %, < 0.05 loss; proposed design); off-chip detection efficiency ~0.20 (setup).

## lit:shoji2016 (IEEE JSTQE): 6 components / 28 metrics

- `isolator_te` (nonreciprocal.isolator, soi): isolation 26.7 dB at 1553 nm (best); IL 33.4 dB fiber_to_fiber
  measured; 18.3 dB de_embedded derived (minus 9.0 + 6.1 dB facets); MZI excess ~0.5 dB on_chip_excess derived (Table I
  remainder); NRPS 400 um, total 3000 um, width 450 nm, Si 220 nm.
- `ceyig_bond_section` (waveguide_platform.transition, liu2023 / ghosh2012a precedent): Ce:YIG-related loss 9 dB
  measured (with / without Ce:YIG reference waveguide); its split ~7 dB boundary (transition_loss_db) and ~2 dB
  absorption (insertion_loss_db) author_estimate (split method not stated).
- `tetm_converter_l6um` (polarization.psr, D404): CE 90 % measured (best, L = 6 um, normalized to total output);
  97.6 % simulated for SEM dimensions; width tolerance ~10 nm simulated; design 630 / 285 / 95 nm and SEM
  688 / 322 / 118 nm; length 6 um.
- `tetm_converter_integrated` (polarization.psr): CE 21.5 % measured, 6.7 dB excess IL derived by the authors.
- `si_wire_wg` (waveguide_platform.straight): 7.8 dB/cm TE, 7.0 dB/cm TM (cutback on another device).
- `facet` (fiber_chip_coupler.edge): 9.0 dB/facet TE (input), 6.1 dB/facet TM (output), cutback.
- Fab empty on all rows (passive fabrication sentences, D80b); no facility.
- Not entered: 12 dB / 30 dB of the earlier TM isolator (ref. [13]); 17 dB TE extinction of the 3 x 2 coupler (Sec. II
  describes the design shared with ref. [13], sample ambiguous, D159; the 3 x 2 coupler then has no metric: no row);
  backward-TE transmittance "at most 20 dB lower" than TM (reference unclear); minimal NPS length ~260 um (calculated);
  half-beat lengths 10.2 / 5.5 um (no parameter); Table I propagation terms 0.2 / 1.9 dB (computed from the rates);
  ~3 dB / ~1 dB projections.
- Wavelengths of the Ce:YIG, facet, cutback and integrated-CE values are not stated: C band inferred (they make up the
  1553 nm breakdown), `wavelength_inferred` true.

## Judgment calls for the auditor

1. kittlaus2016 fab: D80b two fabricators at two orgs -> both; only Yale entered, POSTECH missing from the registry.
2. kittlaus2016 grating coupler 6.5 dB scope `unspecified` (could be per coupler); ~60 mW coupler limit entered as
   power_handling_dbm 17.8 approx (derived).
3. kittlaus2016 threshold 5 mW without qualifier (caption / abstract "5 mW", text "< 5 mW").
4. kittlaus2016 anti-Stokes notch > 11.1 dB as amplifier extinction_db; 62 % energy transfer as
   power_conversion_efficiency_pct (kittlaus2017 precedent) with the power at which it holds not printed beside it.
5. nehra2022 coupler class wdm.other (vs splitter.adiabatic); 30 % loss treated as measured (p.5 cross-check) ->
   derived 1.55 dB; pump leak as crosstalk_db author_estimate.
6. nehra2022 platform empty (TFLN not stated in this version).
7. shoji2016 standalone vs integrated converter as two rows (different chip, CE 90 vs 21.5 %); 17 dB 3 x 2 coupler TE
   extinction withheld (D159).
8. shoji2016 Ce:YIG section as waveguide_platform.transition carrying the absorption share as a second
   insertion_loss_db row.

## Missing orgs (name as printed + locator)

- "Pohang University of Science and Technology" (Department of Physics; KR) (lit:kittlaus2016 p.1
  affiliation; fab role via p.5 author contributions "E.A.K. and H.S. fabricated the waveguide devices").

## Registry gaps (skipped value + locator, proposed definition)

- `squeezing_db` (amplifier, frequency_converter, resonator): measured quadrature-noise reduction below the shot-noise
  level, positive dB; measured vs inferred and wavelength in condition. nehra2022 4.9 / 4.2 / 3.8 dB (p.5, Fig. 3),
  10.6 dB inferred (p.5); also `anti_squeezing_db` 9.7 dB (p.4 Fig. 2(b)).
- `squeezing_bandwidth_thz` / an amplifier gain bandwidth in frequency (`gain_bandwidth_thz`): nehra2022 25.1 THz
  squeezing, 36.4 THz OPG (p.5).
- `brillouin_gain_coefficient_per_w_m` (amplifier, waveguide_platform, resonator, laser): GB in W^-1 m^-1, method in
  condition. kittlaus2016 1152 +/- 54 / 1120 +/- 180 / 1840 +/- 130 W^-1 m^-1 (p.2, p.4).
- Allow `mech_frequency_mhz` and `mech_q` on amplifier (Brillouin-active phonon of a Brillouin amplifier):
  kittlaus2016 4350 MHz, Q 680 (p.2); same gap noted in kittlaus2017.
- `free_carrier_lifetime_ns` (waveguide_platform, amplifier, resonator): kittlaus2016 ~2 / 2.2 / 2.3 ns (p.3, p.7,
  p.10).
- Faraday rotation / beat length for nonreciprocal designs (`faraday_rotation_deg`, `beat_length_um`): stadler2014
  Fig. 9 design 45 deg over 350 um, beat length 7.5 um (p.11); shoji2016 half-beat length L_pi 10.2 / 5.5 um (p.3-4)
  would fit a `beat_length_um` on polarization rotators.
