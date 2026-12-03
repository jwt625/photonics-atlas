# lit_408 batch report

Distilled 2026-12-02. Papers: lit:kok2007, lit:wang2019c, lit:dehlinger2004. Page-1 titles checked: wang2019c and
dehlinger2004 match their source rows; kok2007 is the arXiv v2 preprint ("Linear optical quantum computing",
quant-ph/0512071v2, 2006) of the listed Rev. Mod. Phys. 2007 review, accepted as stated in the batch brief. None is a
correction. Values were checked on the page renders (wang2019c pages 2-6 incl. Tables I-III and Fig. 8 at 5x;
dehlinger2004 pages 1-3, Fig. 2 and Fig. 5 at 6x with a pixel scan of the Fig. 2 log axis).

Validation: `merge_component_staging.py data/_staging/components/lit_408 --dry-run` -> +7 components, +68 metrics,
0 errors (the three warnings are on unrelated merged rows: guo2024a, ni2025b, yang2018c).

| paper | components | metric rows |
|---|---|---|
| kok2007 | 0 | 0 |
| wang2019c | 1 | 23 |
| dehlinger2004 | 6 | 45 |
| total | 7 | 68 |

## lit:kok2007 (review, 0 rows)

Theory review of linear-optics quantum computing (KLM, cluster states, error correction). Every experimental value is
credited to cited work: CNOT gate demonstrations (Pittman et al. 2003, O'Brien et al. 2003, Gasparoni et al. 2004;
p.11-13, Figs. 12-17, bulk optics, also out of scope D411), detector efficiencies and dark counts (APD 85 % at 660 nm,
VLPC 88 % at 694 nm, TES > 88 %; Sec. IV.A), single-photon source emission efficiency (~8 %), Pockels-cell switch
rates, fiber loss 0.17 dB/km and fiber storage (Sec. IV.B-C). No component of the authors' own is characterized.
Rule 3 / D259 / D408; same outcome as the D793 / D812 / D837 reviews.

## lit:wang2019c (1 component, 23 metric rows)

`cmp_lit_wang2019c_sige_sacm_apd`, `photodetector.apd`, platform `soi`: 9 bandwidths over M = 1-17 (p.4-5),
GBP ~223 GHz (derived, = 15 x 14.9), Rs 10 ohm and 7 capacitance rows from the S11 equivalent-circuit fit
(Cp 9.5 fF; Cd 50.5 / 49.8 / 48.2 fF at M = 1-3, 42.3 fF at M = 5-15; Ca 89.5 fF at M = 1-15, 28 fF at M = 16-17;
Tables I-III), 25 Gb/s eyes at M = 2 and 5.9 (1550 nm), geometry 4 x 10 um and Ge 400 nm.

Not entered:
- Cited (rule 3 / D259): unity-gain responsivity 0.75 A/W and buildup time 0.58 ps ("from measurements [5]", p.3),
  GBP 276 GHz [5] (p.5), receiver sensitivity -16 dBm at 25 Gb/s, M = 4 [5] (p.6), k = 0.02 for bulk Si (p.1).
- Model-only / no parameter: omega_RC and Q of the transit-time RLC (Tables I-III), Rd, Rl, Ra, La, Rp 20.9 ohm,
  Lp 40 pH (p.3), electrical parasitic bandwidths with a 50 ohm load (> 50, ~60, > 95 GHz, p.3-5), Cd = 0 at M >= 16
  ("negligible"), Fig. 8 data circles without printed values.
- avalanche_gain: requires a bias, and no bias voltage is printed; gains are carried in `condition`.

Fab / facility: none stated (no fabrication sentence; all authors at Hewlett Packard Labs, D80b). No missing orgs.

## lit:dehlinger2004 (6 components, 45 metric rows)

Ge-on-SOI lateral (interdigitated) PIN photodiodes, top-illuminated, `photodetector.vertical`, platform `other`
(jutzi2005 / zhou2020 precedent for non-guided Ge PDs). One row per finger spacing S of the 10 x 10 um2 devices
(S = 0.4, 0.5, 0.6, 0.8, 1.0 um) plus the 30 x 30 um2, S = 1.3 um QE-spectrum device. Each row carries mesa side
lengths (design), Ge 400 +/- 10 nm (SEM, measured) and BOX 0.14 um (derived from 140 nm).

- S = 0.4: 3-dB bandwidth 29 GHz at -1 V (abstract), > 29 GHz at -2 V (Fig. 4), 25 GHz at 0 V (p.3); dark current
  80 nA at -1 V (printed 0.08 uA) and ~4000 nA at -2 V (Fig. 2); responsivity ~0.17 A/W at 822 nm (Fig. 2 / 125 uW).
- S = 0.5: only Fig. 5 (~27 GHz at -2 V, extracted_from_figure).
- S = 0.6: 27 GHz at -1 V and -2 V, 29 GHz at -4 V; EQE 34 % at 850 nm, 46 % at 900 nm; dark 20 nA at -1 V,
  ~350 nA at -2 V (Fig. 2); responsivity ~0.21 A/W at 822 nm.
- S = 0.8: 23 GHz at -2 V. S = 1.0: 19 GHz at -2 V, ~20 GHz at -4 V (Fig. 5, saturation point named in the text).
- 30 x 30, S = 1.3: EQE 38 % at 850 nm, 52 % peak at 895 nm, 3.4 % at 1300 nm.

Not entered: -6 dB bandwidth 36 GHz and impulse-response FWHM 14.9 ps (p.2-3, no parameter); bandwidth-efficiency
product 13.2 GHz (p.3, no parameter); calculated shadowing factor 0.87; model-fit Ge thickness 392 nm (note only);
QE cut-off near 1360 nm; second Fig. 3 QE peak near 1130 nm (figure only, not discussed); 20 x 20 / 30 x 30 bandwidths
(no values); dislocation density and Hall data (material, in notes); S = 0.3 um (in the stated range, no data).

Fab / facility: fab empty. "We have fabricated" (p.3) is first person, but the six authors sit at two orgs (first
author with Infineon Technologie, five at the IBM T. J. Watson Research Center; D154 / D80b). The acknowledgment thanks
named people for technical support only (no facility, D72). Registry has `org_ibm_watson` if the auditor rules the
fabrication org as IBM Watson. No missing orgs.

## Judgment calls for the auditor

1. wang2019c bandwidth basis `measured`: the text says the BWs come from the "FFT of impulse responses" without saying
   measured or fitted; Fig. 8 calls the data "measured", but at M = 1 the printed 11.1 GHz sits on the simulated curve
   while the nearest data circle reads ~14-15 GHz (noted on each row). Alternative: `author_estimate` (D76, origin not
   stated); the derived GBP would follow.
2. wang2019c `bw3db_ghz` for a "BW" whose 3-dB criterion is not printed (noted); band `c_band` inferred from the 1550 nm
   eye test because the impulse-laser wavelength is not stated (rule 8).
3. wang2019c platform `soi` from the Fig. 1 schematic (220 nm Si on SiO2, waveguide input) and the grating-coupled test;
   the word SOI is not printed (D422 / D423 alternative: empty).
4. wang2019c geometry (4 x 10 um, Ge 400 nm) describes the measured device, which is "the same structure as shown in
   [5]" (authors' earlier paper). Kept as a description of this paper's device under test; under a strict D408 reading
   the three geometry rows and the Fig. 1 stack in core_material would be removed.
5. wang2019c equivalent-circuit capacitances entered as `capacitance_ff` with the element (Cp, Cd, Ca) and gain in
   condition (jutzi2005 / arabhavi2020 precedent); the total device capacitance is not printed.
6. dehlinger2004 S = 0.6 at -4 V: printed 29 GHz (p.3) vs Fig. 5 ~28.5 GHz; entered as printed with the reading noted.
   S = 0.6 EQE values tied to the 10 x 10 um2 device by the abstract sentence order.
7. dehlinger2004 fab empty despite first-person "We have fabricated" (two author orgs); candidate `org_ibm_watson`.
8. dehlinger2004 responsivity rows (0.17 / 0.21 A/W) are derived from Fig. 2 photocurrent readings divided by the
   printed 125 uW (jutzi2005 precedent); the ~4000 / ~350 nA dark currents at -2 V are figure readings.

## Registry gaps

- Impulse-response FWHM of a photodetector (`impulse_fwhm_ps`): dehlinger2004 14.9 ps at -2 V, 850 nm, S = 0.4 um
  (p.2 Sec. IV). Proposed definition: full width at half maximum of the measured photodetector impulse response
  (de-embedding state and bias in condition).
- -6 dB electrical bandwidth (`bw6db_ghz`): dehlinger2004 36 GHz at -2 V (p.3, Fig. 4 inset).
- Bandwidth-efficiency product (`bw_efficiency_product_ghz`): dehlinger2004 13.2 GHz (29 GHz x 46 %, p.3).
