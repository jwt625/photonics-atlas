# lit_512 batch report

Papers: lit:ladd2010, lit:kuramochi2010, lit:boeck2010. verified_on 2026-12-08.
Totals: 13 components (9 fabricated, 4 design), 110 metric rows, 0 attribute rows.
`merge_component_staging.py data/_staging/components/lit_512 --dry-run`: 0 errors (+13 components, +110 metrics; the
5 warnings belong to merged rows of other papers).

Page-1 titles match the source rows. ladd2010 is the arXiv copy (1009.2267, titled "Quantum Computing", dated
2009-06-15) of the Nature 2010 review "Quantum computers" (same work). kuramochi2010 and boeck2010 are the Optics
Express versions. No correction or erratum. Text layers are clean, but kuramochi2010 p.8 misses its last two lines in
the text layer (the best QL values of the RS / SS cavities, "1.8x10^5 and 2.2x10^5"); read from the page render
(`figures/page_08.png`); the sentence continues on p.9.

## lit:ladd2010 (0 components / 0 metrics)

Review of quantum-computing platforms (photons, ions, atoms, quantum dots, NV centres, superconducting circuits).
No result of its own: every number and device (silica-on-silicon waveguide circuits, integrated phase shifters,
detectors, sources, ion traps, superconducting qubits) is cited to other work (refs. 77-81 etc.). Fig. 1 (photonic
quantum computing schematic: beamsplitter, waveguide profile, silica-on-silicon structure, interferometer) is
illustrative with no values. Nothing entered.

## lit:kuramochi2010 (9 components / 70 metrics)

| component | kind | metrics |
|---|---|---|
| cmp_lit_kuramochi2010_soi_rs_design_a420 | design | Q 2.7e7, lambda_c 1720 nm, V 1.5 (3D FDTD); a 420, t 210 (0.5a), Wy 735 (1.75a) |
| cmp_lit_kuramochi2010_soi_ss_design_a420 | design | Q 1.8e7, 1798 nm, V 2.0; a 420, t 210, Wy 1680 (4a) |
| cmp_lit_kuramochi2010_soi_cs_design_a400 | design | Q 2.9e8, 1660 nm, V 0.78; a 400, Wy 540, hole diameter 240 / 176 nm (2 x 0.3a / 2 x 0.22a) |
| cmp_lit_kuramochi2010_soi_rs_ladder | fabricated | QL 1.8e5 best, FWHM 8.9 pm, resonance ~1610.39 nm (fig.), FDTD of the rescaled design Q 3.3e7 / 1586 nm / V 1.4; a 378, Si ~210, BOX 3 um, Wy 660 (fig. label) |
| cmp_lit_kuramochi2010_soi_ss_stack | fabricated | QL 2.2e5 best, FWHM 7.1 pm, ~1577.55 nm, FDTD 1.8e7 / 1597 nm / V 1.9; a 362, Si, BOX, Wy 1450 (SEM) |
| cmp_lit_kuramochi2010_soi_cs_m21 | fabricated | QL 3.6e5 best, FWHM 4.4 pm, ~1609.84 nm, V ~0.78; a 400, Si, BOX, Wy 490, hole diameter 260 (2 x SEM r0 130) |
| cmp_lit_kuramochi2010_soi_cs_m33 | fabricated | QL 3.1e5 best (wavelength not printed); a 400, Si, BOX, Wy 490, hole 260 |
| cmp_lit_kuramochi2010_air_ra_ladder | fabricated | QL 2.2e5 best, FWHM 6.9 pm, ~1521.02 nm, FDTD 2.4e8 / 1581 nm / V 1.4; a 386, Si ~210, Wy 670 (fig. label) |
| cmp_lit_kuramochi2010_air_ca | fabricated | QL 7.2e5 best, FWHM 2.2 pm, ~1583.66 nm; a 400, Si ~210, Wy 530 (fig. label), hole 260 |

Fab `org_ntt_basic_research_laboratories` on the fabricated rows: "We fabricated Si PhC cavities ... We used a
previously reported fabrication process" (p.6, first person), all six authors at NTT Basic Research Laboratories
(second affiliation CREST, JST = funding program); the acknowledgment thanks three people "for fabricating the samples"
(p.11), org not printed (consistent with NTT, not used as the basis). Same handling as the merged tanabe2010 rows. No
facility. Commercial SOI wafer, vendor not named. Design rows: fab empty.

Not entered:
- p.3 intro: earlier SOI stack cavity Q 8e4 (ref. 12), earlier record Q values 4e5 calc / 1.5e5 exp (refs. 3, 4),
  air-bridge ladder 2-7e5 and V 0.4 (refs. 10-12): cited.
- Abstract "theoretical Q higher than 10^9" for the air-bridge circular-hole cavity (CA): a sweep statement over the
  Fig. 5(b) design curves, no single design with its parameters printed; the text says CA is "about one order of
  magnitude higher" than CS. No CA design row.
- Fig. 5(a)/(b) Q, lambda_c, V sweeps vs m and Wy (curves; qualitative statements: Q > 1e7 at m >= 21 and Wy >= 500 nm,
  > 1e8 for Wy 540-620 nm, lambda_c tunable over >= 200 nm). Put in the CS design-row notes, not entered as rows.
- Fig. 8(c) QL of the other fabricated circular-hole samples (CS m 21 at Wy 450 about 1.5e5; CA m 21 / 33 at Wy 490 /
  530 about 5-7e5): one-point figure reads for designs without other data; not entered (the best of each type is in).
- Average transmittance vs Nmax (-5 to -20 dB normalized to a Si wire, error bar 10 dB, p.8): averages over many
  samples with mixed Nmax, no per-device value.
- Square-hole replacement test (Q about 1e6, V > 1, p.6): no design parameters beyond "side 1.8 r(i)".
- RA design Q 1e7-1e8 for the a 420 design: cited to ref. 9.
- Rung width Wx0 / side-beam width Dy / stack length (190 / 100 / 175 nm SEM; figure labels 188 / 111 / 180 / 176 /
  95 nm) and Nmax: no registry parameter for the ladder-rung width; in component notes.

Judgment calls:
- Calculated Q of a design (3D FDTD, no coupling waveguides stated) -> `q_intrinsic` `simulated` (asano2006 /
  ashida2017 precedent). The FDTD values for the rescaled designs (a = 378 / 362 / 386 nm) sit on the fabricated rows
  (component exists on the chip), with the condition "design rescaled to a = ..."; the a = 420 / 400 nm unscaled
  designs are separate `design` rows (different lattice constant).
- Wy on RS / RA / CA rows from the Fig. 6(b) / 8(b) labels of the best-QL sample (`extracted_from_figure`), with the
  text's SEM values in notes (RS text Wy ~675 vs label 660 nm). SS and CS Wy from the text SEM values (`measured`).
- Measured resonance wavelengths read off the Fig. 6(b) / 8(b) spectra (+/- 0.01 nm), used as `wavelength_nm` with
  `wavelength_inferred: true` on QL / FWHM rows; Q = lambda / FWHM checks out for all five spectra.
- RA QL 2.2e5: the paper says it "is the same as the previously reported value [12]". Entered as this study's
  measurement (Fig. 8(b) spectrum and parameters shown, Fig. 8(c) "obtained in this study"), with a note. Auditor:
  check against the reproduced-value rule; the alternative is to delete the QL / FWHM / wavelength rows of RA.
- CA sample m: Fig. 8(b) label m = 30, Fig. 8(c) legend CA m = 21 / 33 only; noted, m not entered.
- Si thickness ~210 nm and BOX 3 um `design_target` (purchased wafer). Hole diameter 260 nm `derived` from the printed
  SEM radius r0 130 nm (2 r0).
- Air-bridge rows: platform `soi`, cladding "air (air-bridge)" (deotare2009 / asano2006 precedent).

## lit:boeck2010 (4 components / 40 metrics)

| component | kind | metrics |
|---|---|---|
| cmp_lit_boeck2010_vernier_racetracks | fabricated, resonator.coupled_rings | extended FSR 35.96 nm; Q 2084; 3-dB BW 0.74 nm; interstitial suppression 9.11-17.11 dB; through-port ER 5.43 dB; drop peak ~1.4 dB (Fig. 4(b)); fitted kappa 36.65 / 2.485 % (derived); ng 4.5473 (mode solver); R 6.545 / 4.225 um; Lc 15 um; gaps ~410 / ~230 nm and fit 405-410 / 230-235 nm; width / bus 420 nm; Si 220 nm; BOX 2 um |
| cmp_lit_boeck2010_racetrack_r6p545 | fabricated, resonator.ring (test) | Q ~1091; coinciding resonances 1502.44 / 1538.24 nm; R, Lc, width |
| cmp_lit_boeck2010_racetrack_r4p225 | fabricated, resonator.ring (test) | Q ~1157; 1502.44 / 1538.24 nm; R, Lc, width |
| cmp_lit_boeck2010_vernier_design_m3_m2 | design, resonator.coupled_rings | interstitial suppression > 41.8 dB; extended FSR ~39 nm (Fig. 2(a) read); drop peak ~1.5 dB (Fig. 2(b) read); kappa 1.5 / 0.005 %; L1 42.637 / L2 28.425 um; width 500 nm |

Fab `org_imec;org_epixfab`: "ePIXfab at IMEC for the fabrication of our devices" (p.7 ack); process_name "ePIXfab at
IMEC, 193 nm lithography" (p.5 "fabricated using 193 nm lithography"). CMC Microsystems acknowledged "for supporting
this project" (p.7): not fab (CMC "support" without a fabrication statement, as in fard2016). No facility.

Not entered:
- ~20 dB/cm loss of 420 x 220 nm waveguides (p.5): cited (ref. 18). Prior multiplexers' FSR 16-19 nm, rejection 22 /
  32-40 dB (p.2), earlier conference extended FSR 36.2 nm and > 11 dB improvement (ref. 10, p.3): cited.
- Fig. 1 un-optimized design (m 9 / 7, L 127.91 / 99.487 um, kappa 0.35 / 0.1 / 0.35): illustration of twin peaks and
  peak splitting with no printed performance value; geometry-only, not a row (described in the design-row notes).
- 35.8 nm difference of the single-ring coinciding resonances (p.7): arithmetic on the two printed wavelengths; in
  component notes only.
- Grating couplers (1-D, 400 um tapers): no performance value. Fig. 4(c) straight-waveguide transmission (-18 to -28 dB
  fiber-to-fiber with two GCs): not described numerically, no per-coupler value; not entered.
- Ring total lengths of the fabricated pair (only the ratio L2 / L1 = 0.7953 printed); single-ring FSRs (not printed).

Judgment calls:
- Class `resonator.coupled_rings` (not `wdm.mrr`): a single Vernier filter, not a channel filter in a WDM path; same as
  merged catalalahoz2026a double-ring Vernier rows. Single racetracks `resonator.ring`, `test_structure: true`.
- Interstitial peak suppression stored as `extinction_db` with the definition in the condition (no `slsr_db` for
  resonators; ofc2026 th1d5 precedent "main resonance vs neighboring resonances"). Registry gap candidate below.
- Unqualified "quality factor" -> `q_loaded`. Vernier Q / BW wavelength 1542 nm `wavelength_inferred` (Fig. 4(b) zoom
  and 2084 x 0.74 nm = 1542 nm); single-ring Q band `unspecified` (resonance not stated).
- Fitted coupling factors (kappa1 = kappa3 = 0.3665, kappa2 = 0.02485) `derived` (model fit with stated assumptions);
  fit-derived gaps `derived`; ng 4.5473 `simulated`.
- Gaps "approximately 410 / 230 nm" entered `design_target` + approx: the paper says the fit gaps are close to "the
  values determined from the SEM images", so these may be SEM values (`measured`). Auditor: decide.
- Drop-port peak ~1.4 dB read off Fig. 4(b) (`extracted_from_figure`, +/- 0.2 dB), normalized to a straight waveguide;
  the other main resonance near 1506 nm in Fig. 4(a) is near 0 dB, noted.
- Design row kappa values `simulated` (optimization inputs of the model, catalalahoz2026a precedent); FSR ~39 nm and
  drop peak ~1.5 dB read off the simulated Fig. 2 curves (`simulated`).
- Polarization `te` on measured rows (TE grating couplers, p.5).

## Missing fab / facility orgs

None. All needed ids exist (`org_imec`, `org_epixfab`, `org_ntt_basic_research_laboratories`).

## Registry gaps

- Vernier / coupled-resonator interstitial (spurious) peak suppression: entered as `extinction_db` with the definition
  in the condition. Proposal: allow `slsr_db` for `resonator` (def: "suppression of the main resonance over the
  highest interstitial / spurious resonance within the extended FSR, positive dB"). Values: boeck2010 9.11-17.11 dB
  (p.5), > 41.8 dB design (p.4).
- Ladder-rung width / side-beam width of 1D PhC ladder cavities (kuramochi2010 Wx0 ~190 nm, Dy ~100 nm, p.7; stack
  length 175 nm): no parameter; proposal `rung_width_nm` (resonator, reflector: width along propagation of the Si rung
  / stack between holes at the cavity centre) and side-beam width via `width_nm` with condition. Left in notes.
