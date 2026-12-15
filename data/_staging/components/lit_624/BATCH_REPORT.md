# lit_624 batch report

Distilled 2026-12-14. Papers: chang2019b, nisar2016, xu2021g, song2022a. 12 components, 128 metrics, 20 modulator
attributes. Dry-run merge: 0 errors. Page-1 titles match the four source rows.

| Paper | Components | Metrics | Attributes |
| --- | --- | --- | --- |
| chang2019b | 3 (racetrack / microring, low-roughness ring design, lensed-fiber edge coupler) | 20 | 0 |
| nisar2016 | 2 (fabricated grating coupler, FDTD design) | 20 | 0 |
| xu2021g | 4 (comb, MZM, phase modulator, a-Si / LN grating coupler) | 48 | 20 |
| song2022a | 3 (2 x 2 switch, varied-width MMI, S-bend) | 40 | 0 |

## chang2019b (arXiv v2 of the Optica paper)

- Not entered: projected cooperativity (25, 35, 46, 536) and g/2pi (atom position and model); absolute mode volume
  about 523 um3 (no parameter, not converted); TE design Q about 8e6 (p.5, geometry not stated); fundamental-limit
  bending and absorption Q (p.13-14, order-of-magnitude bounds); trap parameters; roughness targets and Q values of
  cited papers; roughness correlation lengths (notes only).
- Judgment calls:
  - The measured resonance is a racetrack (Fig. 2(e)); the abstract gives one Q for microring and racetrack. One row.
  - `mode_splitting_ghz` 0.655 is the printed coupling rate beta/2pi, not the 2 beta doublet separation (aoki2006,
    dirani2019 precedents).
  - Wavelength 895.46 nm converted from 334.792 THz; simulated rows use 894 nm (Cs D1), inferred.
  - `mode_area_um2` 5.2 is a cavity-QED area normalized at the atom position, said so in the condition. Remove if the
    parameter should hold only guided-mode A_eff.
  - `mode_volume_lambda_n3` 63: n is the emitter host index as the paper defines it, not the nitride index.
  - Edge coupler 30 %: `measured`, isolation method not stated.

## nisar2016

- Not entered: abstract bound "less than 10 dB" over 1530-1565 nm (contradicted by about 11 dB at 1565 nm in the text
  and Fig. 9(b)); ridge waveguide (geometry only, no loss); slab thickness (wafer 450 nm vs SEM 524.6 nm film label).
- Judgment calls:
  - Measured loss scoped `loopback_half`, basis `derived`: the paper says "simple arithmetic"; the two spectra in
    Fig. 9(a) differ by about 19 dB and Fig. 9(b) shows half. The legend of Fig. 9(a) appears swapped.
  - Printed peak -9.45 dB at 1537 nm; Fig. 9(b) peaks near 1533 nm at about -9.5 dB. Printed values kept.
  - Two rows because the simulated stack (500 nm film, 3 um oxide) differs from the wafer (450 nm, 1.2 um).
  - Duty cycle 0.3 has no definition; SEM labels (tooth 287.8 nm, gap 684.8 nm) support tooth fraction. p.7 says 50 %.
  - Simulated maximum 54 %: etch depth 240 nm in the text, about 290 nm in Fig. 3.

## xu2021g

- Not entered: cited edge coupler 0.5 dB / facet and the about 3 dB fiber-to-fiber projection; Table I rows of other
  works; Fig. 6 calculations; line spacing 30 to more than 60 GHz (capability, only 31 GHz shown); 1 x 2 MMI (no value).
- Judgment calls:
  - Comb entered as `laser.comb` (hu2022, zhang2019b, zhang2025h precedents) next to one row per modulator.
  - On-chip loss 2.1 dB `author_estimate`: subtracts a coupler loss of unstated origin. It covers both modulators, so it
    is on the comb row only.
  - RF Vpi 5.7 V at 67 GHz `author_estimate`: measured markers in Fig. 4(b) end at 50 GHz; the 67 GHz end is the curve
    calculated from RF loss assuming velocity matching. Markers at 20, 30, 40, 50 GHz read from the figure.
  - VpiL 2.6 V cm (design section, origin not stated) `author_estimate`; 2.38 V cm derived from the measurement.
  - `drive` push_pull although p.2 says "single-drive series push-pull": one signal electrode between the arms, and the
    paper takes the phase modulator at twice the MZM Vpi.
  - `osnr_db` > 45: printed as "power contrast" between comb and background noise (zhang2019b SNR precedent). Delete if
    the wording is judged too far from OSNR.
  - `power_consumption_w` 1.8 is RF power at the phase modulator only; the abstract says below 2 W.
  - Shared values (cross-section, RF loss, 0.04 dB/cm, 50 ohm) are repeated on both modulator rows.
  - Grating coupler platform `lnoi_loaded_si` (a-Si on LN film).

## song2022a

- Not entered: conventional MMI 0.09-0.25 dB (cited); curves for R 20 and 40 um bends (Fig. 4, not chosen, no printed
  values); Fig. 5(c) loss curve of the MMI with S-bends (no printed value); simulated loss of tapers (none given).
- Judgment calls:
  - Pi power 25.48 mW derived: 26.3 mW (Q0 + Qpi) minus about 0.82 mW (Q0).
  - Heater-sweep wavelength not stated: 1550 nm inferred (song2021b precedent).
  - Split-ratio ports assigned from Fig. 2(b).
  - Fig. 9(c) band edges read from the figure (0.18 dB at 1530 nm, 0.14 dB at 1565 nm); the text gives 1550 nm only.
  - TE1 excitation of the MMI stored as `crosstalk_db` (song2021b precedent), of the S-bend as `intermode_crosstalk_db`.

## Fab / facility orgs

- Missing from the registry: none.
- Fab set on first-person wording with all authors at one org: org_purdue_university (chang2019b, p.1, p.3),
  org_huazhong_university_of_science_and_technology (nisar2016, p.2, p.6), org_sun_yat_sen_university (xu2021g, p.2).
  The first two rest on "we describe / report ... fabrication" wording (wang1998 precedent), weaker than xu2021g.
- song2022a: foundry not named (p.2, p.4), fab empty, `process_name` as printed.
- Not a facility: Birck Nanotechnology Center is thanked for a recharge grant only (chang2019b p.8).
- Wafer supplier in notes: NANOLN (nisar2016 p.4, xu2021g p.2).

## Registry gaps

| Value | Locator | Proposed parameter |
| --- | --- | --- |
| Random phase imbalance 0.03 pi; below 0.06 pi for 61 of 74 switches | song2022a p.5 | `phase_imbalance_pi` (switch_fabric, modulator): passive arm phase error of an MZI, units of pi |
| Phase imbalance per arm-width difference 0.011 pi/nm (about 0.2 pi/nm conventional) | song2022a p.4 Fig. 7 | same family, per nm; few examples, notes suffice |
| Phase-modulation index 8.4 rad at 31 GHz, about 1.8 W | xu2021g p.4 | `modulation_index_rad` (modulator) with frequency and RF power in condition |
| Flat comb bandwidth 403 GHz | xu2021g p.2, Table I | frequency form of `comb_span_nm` |
| Electrical 6.4-dB bandwidth about 67 GHz, S11 below -25 dB | xu2021g p.2 Fig. 3(a) | electrode transmission and return loss of a modulator line |
| Cooperativity about 25, g/2pi 170 MHz (projected) | chang2019b p.3 | none proposed (projection) |
