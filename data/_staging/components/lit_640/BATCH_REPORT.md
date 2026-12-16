# lit_640 batch report

Date 2026-12-15. Papers: sharma2021, okamoto2014, bogaerts2014. Total 1 component, 35 metric rows, 6 attribute rows. Page-1 title checked for each paper. Dry-run merge: 0 errors.

## lit:sharma2021: 1 component, 35 metrics, 6 attributes

- `mrm` (modulator.ring): ring design of the four-wavelength 112 Gb/s PAM4 transmitter. No row of this chip from another paper in `data/components`. Related Intel ring rows are other chips: fathololoumi2020 (R 10 um, DR4 engine), levy2024 (8 rings, 50 Gb/s NRZ), levy2026, hsu2024.
- Not entered:
  - Phase efficiency 0.56 V cm at 1.6 V reverse bias (p.3 Sec. II-A): the value sentence cites ref. [39], the authors' 2021 VLSI Symposium paper on the same transmitter (D259 / D408).
  - Transmitter energy 5.8 pJ/bit (p.9 Sec. IV, Table I): whole CMOS transmitter; the per-block shares of Fig. 22 come from simulation (levy2024 totals were also left out).
  - Ring-model results: Fig. 3(d) eye height, Fig. 4(b) OMA, Figs. 8-10 crosstalk eyes, minimum channel spacing 200 GHz; driver and driver-plus-ring bandwidths 38 / 17 / 30-32 GHz (p.3, circuit simulation).
  - Ring photocurrent against detuning (Fig. 11(b), arbitrary units), OMA and heater voltage over the temperature ramp (Fig. 21), bandwidth density 448 Gb/s/mm2 (circuit area), TDECQ penalty over 10 C (printed as < 0.05 dB in the abstract, < 0.1 dB on p.9).
  - Fig. 20 eye at 35 C (0.63 dB / 2.7 dB): repeats a Fig. 18 operating point, in the note of the 45 C rows.
  - Table I columns of other works.

## lit:okamoto2014: 0 components

Invited review. The only fabricated device described is the 14-channel 400 GHz silicon reflective AWG (p.6-8 Sec. IV, Figs. 17-21: on-chip loss 3.0 dB, crosstalk -20 dB, fiber coupling loss about 3.0 dB, centre wavelength spread about 0.6 nm over eight dies). The sentence introducing it (p.6) and the layout sentence (p.7) cite ref. [42], Okamoto and Ishida, Opt. Lett. 38, 3530 (2013), the authors' own paper on this device. Under the D789 refinement of D408 the section counts as reproduced although the value sentences are uncited.

- Table I crosstalk and all other filter values: cited.
- MMI mode filter (simulated about 0.04 dB / > 50 dB, p.7): part of the same device.
- Athermal reflective AWG with rib and slot waveguides (p.8-9, ref. [48], the author's patent application): proposal, path lengths and thermo-optic coefficients only, no performance.
- Index sensitivities of Figs. 9-10 and theoretical ring / lattice-filter responses (Figs. 12-13): illustrations, not devices.

## lit:bogaerts2014: 0 components

Design-automation review. Only general statements (about 1 nm resonance shift per nm width, 12 K per nm of fabrication error, 10 pm per 0.1 K; p.4-5), no device and no measurement.

## Judgment calls for the auditor

1. okamoto2014 reflective AWG left out (D789). Ref. [42] is not in the corpus, so whether the reversed-coupling (Fig. 20) and eight-die (Fig. 21) measurements are new here could not be checked. If the ruling is to keep them: class `wdm.awg`, 3.0 dB `de_embedded` (normalized to a straight waveguide), 20 dB crosstalk of unstated type, 0.6 nm spread over 8 dies, TE.
2. sharma2021 0.56 V cm left out on the strict reading of D408. The cited paper is the conference version of this article; if conference citations of the same work are accepted, add `vpi_l_v_cm` 0.56 at bias -1.6 V, p.3, and attribute `vpi_convention`.
3. sharma2021 platform empty: the paper never states SOI (D422 / D423); fathololoumi2020 and levy2024 carry `soi`.
4. sharma2021 insertion loss 4 / 5 / 6 dB entered as `measured`, scope `unspecified`: lock points set by the control loop, reference level not stated.
5. sharma2021 bandwidth (about 45 GHz), Q (about 5000) and FSR (6.4 nm) `author_estimate`: origin not stated. The printed full width (200 GHz = 3.33 widths, about 60 GHz) does not match Q 5000 (about 46 GHz); in the note.
6. sharma2021 drive swing 3.0 / 2.7 Vpp read from the simulated eye of Fig. 4(a) (`simulated`, +/- 0.1 V); no measured swing is printed.
7. sharma2021 tuning power 50 mW is the heater-driver limit (`author_estimate`), with the Table I tuning range 4.8 nm in the condition.
8. sharma2021 process name "Intel in-house SiPh process": printed as "our in-house SiPh process".

## Missing orgs

None for the entered row. "Intel Silicon Photonics Product Division" and "Intel Fab11x" (p.10, PIC fabrication) are covered by `org_intel`.

## Registry gaps

- Heater tuning range of a ring modulator, 4.8 nm (p.9 Table I): `tuning_range_nm` is not allowed for class `modulator`. Proposal: add `modulator` to its classes (heater tuning of the resonance, actuator in the condition); levy2024 has the same gap (11.5 nm).
