# lit_403 batch report

Distilled 2026-12-02. Papers: lit:xue2019a, lit:shang2022, lit:matsuo2014. All three cached texts match their source
rows (page-1 titles checked); none is a correction or another paper. xue2019a has a garbled text layer (pages 14, 18,
20-24): values were taken only from clean passages (pages 5, 7, 10-11, 25, 27-29) and the page-28 render. Figure
values checked on renders: shang2022 Fig. 6 (page 8, PDF clip), matsuo2014 Fig. 6-8 (pages 7-8, PDF clip of Fig. 7(a)).

Validation: `merge_component_staging.py data/_staging/components/lit_403 --dry-run` -> +6 components, +38 metrics,
0 errors (the three warnings are on unrelated merged rows: guo2024a, ni2025b, yang2018c).

| paper | components | metric rows |
|---|---|---|
| xue2019a | 2 (design) | 9 |
| shang2022 | 2 | 9 |
| matsuo2014 | 2 | 20 |
| total | 6 | 38 |

## lit:xue2019a (Nature Photonics 2019, arXiv v3 with supplement)

Rows (both `row_kind: design`, `laser.comb`, all values `simulated`):
- `coupled_ring_comb_lossless`: Fig. 5 main-text simulation, two mutually coupled microrings with zero intrinsic loss:
  pump-to-comb efficiency 94.2 % (pump 20 mW), FSR 200 / 192.6 GHz (cavity 1 / 2), soliton FWHM ~24 fs (p.10-11).
- `coupled_ring_comb_qi1e7`: Supplementary Section 7, intrinsic Q 1e7, cavity 1 external Q 0.5e6: efficiency 81.6 %,
  soliton FWHM 26 fs, retrieved repetition rate 200.0013 GHz, FSR 200 / 192.6 GHz (p.27-29).

Not entered and why:
- The whole experiment (Figs. 2-4, Supp. Sections 5-6): mutually coupled bench-top fiber ring cavities built from G.652
  SMF (75.3 m and 1.8 m round trips) with discrete 95/5, 89/11, 90/10, 99/1 couplers, an isolator, polarization
  controllers and piezo fiber stretchers, in a cabinet. Out of scope as a bench-top fiber cavity (D411 / D642;
  boyraz2004 ~8 m fiber ring precedent in the lit_330 audit). Values skipped: finesse 30 / 24, round-trip loss 18.7 % /
  23.1 %, FSR 113.8 / 2.7 MHz, pump 0.27 W vs 2.47 W equivalent single-cavity pump, 21 dB pump depletion at port T,
  > 99 % pump transfer, 68 % intrinsic dissipation, conversion efficiency 4.6e-5, soliton duty cycle 6.2e-6, 9.6 dB /
  9.1-fold intracavity pump enhancement, 2.3 ps soliton width (3.1 ps autocorrelation), thermal response sub-second.
- Simulation inputs: GVD -100 / +100 ps2/km (cavity 1 / 2; `gvd_ps2_per_km` not allowed on `laser`), Kerr
  coefficient, coupling rates, ring length 1.499 mm and detunings from the garbled Methods / Supp. parameter lists.
- Analytic Eq. (S37) estimates 96.1 % and 83.3 % (p.25), internal efficiency 96.1 % (p.11), port shares
  98.0 / 2.0 % and 86.6 / 1.8 / 11.6 % (p.10, p.28), single-lossless-resonator comparison 1.0 % at 1.9 W (p.11,
  another hypothetical device), 70 % deterministic single-soliton probability (p.29, Fig. S8). All in component notes.

Orgs: none (design rows). Authors at Tsinghua University only (header, not distiller output).

## lit:shang2022 (Light Sci. Appl. 2022, arXiv v1, CC BY)

Rows (`laser.other`, platform `iii_v_on_si_epi`, feng2024 / koscica2025 precedent for UCSB in-pocket QD lasers):
- `qd_fp_laser_max_power` (Fig. 6(a) device): double-side output 126.6 mW, threshold 47.5 mA, series resistance
  3.5 ohm, double-side WPE 8.6 % at 214 mA, all CW at 20 C (p.7).
- `qd_fp_laser_2mm` (2 mm devices, Fig. 6(b)-(c)): maximum lasing temperature 60 C CW and 70 C pulsed (derived to K),
  lasing peak 1300 nm at 20 C, length 2 mm (derived), ridge 4.5 um (Fig. 6(c) device only).

Not entered and why:
- Fig. 6(b) output powers per temperature (single- / double-side not stated), threshold of the Fig. 6(c) device (not
  printed), Fig. 6(a) single-curve readings.
- 3.5 um ridge in a ~20 um pocket (Fig. 5(d) SEM device, p.7): not tied to any measured device (D159); in notes.
- Material values: TDD 1.5e7 cm-2 and 98 % filtering efficiency (STEM), PL peak near 1300 nm with 32 meV FWHM and
  70 meV GS-ES separation, 30 C growth-temperature offset, 45 C overheating bound (p.5-6). Not component metrics.

Orgs: fab empty, facility `org_ucsb_nanofabrication_facility` ("diced into rectangular coupons for processing at UCSB
Nanofab facility", p.6). First-person processing ("We developed a wet etch", "We deposited", p.6-7) but the authors
sit at four orgs (UCSB, IQE, RF SUNY Polytechnic Institute, NAsPIII/V), so no unambiguous own org (rule 12, D80b);
facility owner not made fab (D634). IQE (300 mm MBE growth, p.6) and NAsPIII/V GmbH (MOCVD seed, p.3) are growth steps,
notes only (feng2024 precedent). No missing orgs.

## lit:matsuo2014 (Optics Express 2014)

Rows:
- `bh_dfb_laser` (`laser.heterogeneous`, `inp_membrane`, fab `org_ntt`): threshold 1.8 mA, max output 1.57 mW,
  differential resistance 90 ohm, WPE ~9 % (author_estimate: rear facet assumed equal), SMSR 40.4 dB at 10 mA, lasing
  peak ~1525.7 nm (read off Fig. 7(a), +/-0.2 nm), kappa 150 /cm (design, author_estimate), lasing at 100 C (ge,
  derived), confinement factor 14.5 % (calculated, simulated), 25.8 Gb/s NRZ BER < 1e-12 at 25 C and 50 C, energy
  0.5 / 0.644 pJ/bit (fJ -> pJ, derived; matches DC bias power / line rate), bias voltages 1.61 / 1.75 V, geometry
  (120 um cavity, 0.8 um mesa, 250 nm active layer, 1 um thermal oxide; design_target).
- `facet_smf_coupling` (`fiber_chip_coupler.edge`, cross-note D396): 7 dB laser-facet-to-SMF coupling loss without SSC,
  per_facet, author_estimate (origin not stated), wavelength inferred from the lasing peak.

Not entered and why:
- Eye extinction ratio > 5 dB (Fig. 8(b), (c)): no laser extinction parameter (see registry gaps).
- kappa L = 1.8 (design; kappa and length rows carry it), Fig. 7(b) output powers at 50 / 75 / 100 C, Fig. 5(d)
  simulated confinement vs width, Fig. 7(a) stopband / side-mode positions (not stated).
- Material tests: PL degradation after annealing 68 / 31 / 8 % for 850 / 500 / 250 nm bonded films (Fig. 3), 2.7x PL
  ratio of BH on SiO2/Si vs on InP (Fig. 4(c)), doping concentrations (C-V), thermal-expansion coefficients.
- Intro values of other works (12.5 Gb/s, 160 mA, 27 pJ/bit, ref. [11]; 4.4 fJ/bit LEAP, ref. [8]): cited (rule 3).

Orgs: fab `org_ntt` from the first-person fabrication sequence ("we fabricate a SiO2 surface grating and deposit the
contact metals", "we grew an InP layer", "we doped", p.3-6) with all authors at NTT Photonics Laboratories (p.1;
matsuo2012 / matsuo2013 precedent). Acknowledgment thanks three named people for fabricating the device (no org; not a
facility). No missing orgs.

## Judgment calls for the auditor

1. xue2019a: the two simulated coupled-microring designs entered as `laser.comb` `row_kind: design` with platform
   `sin`, based on "Typical parameters of silicon nitride microring resonators are employed" (p.10, Fig. 5 caption).
   Alternatives: platform empty (D422 / D423, no geometry given), or no rows at all for an idealized (lossless) model.
   The lossless row is a theoretical limit the paper says cannot exist; kept because it is the paper's headline
   simulated value and clearly marked design / simulated.
2. xue2019a: the bench-top fiber ring experiment treated as out of scope (0 rows), following the boyraz2004 ruling;
   a reviewer could argue the passive fiber cavities are fiber-only passive parts (D80f).
3. shang2022: one row for the "2 mm long device" of Fig. 6(b) and the "2 mm long device with 4.5 um ridge" of
   Fig. 6(c); the paper does not say they are the same device. The ridge row carries the Fig. 6(c) condition.
4. shang2022: 126.6 mW double-side output kept `measured` as printed; the Fig. 6(a) power axis peaks above 60 mW but
   is not labelled single- or double-side, so a facet-doubling assumption (author_estimate, D462 / D520) cannot be shown.
5. matsuo2014: subtype `laser.heterogeneous` (bonded membrane DFB on SiO2/Si, NTT precedent aihara2026 / yamaoka2024)
   rather than `laser.dfb`; the 7 dB facet-to-SMF loss as a separate `fiber_chip_coupler.edge` row rather than a note
   or a laser-row metric.
6. matsuo2014: 100 C lasing entered with qualifier `ge` (highest temperature shown, no higher one reported) and CW not
   restated for Fig. 7(b).

## Registry gaps

- Laser directly-modulated eye extinction ratio: matsuo2014 "> 5 dB" at 25.8 Gb/s NRZ, 25 C and 50 C (p.8, Fig. 8(b),
  (c)). Proposed: `modulation_extinction_db` (laser; dB; eye / static ER of a directly modulated laser at the stated
  line rate and bias, qualifier as printed). Only one value here; for the D81 rule's count.
- `gvd_ps2_per_km` not allowed on `laser` (comb sources): xue2019a cavity 1 / 2 GVD -100 / +100 ps2/km (p.10),
  simulation inputs; not proposed on this evidence alone.
