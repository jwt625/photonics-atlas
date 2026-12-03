# Batch lit_401 report

Papers: lit:alibart2016, lit:shen2016a. verified_on 2026-12-02.
Result: 2 components, 4 metric rows. `merge_component_staging.py data/_staging/components/lit_401 --dry-run`:
+2 components, +4 metrics, 0 errors (the three WARN lines name merged rows of other batches: guo2024a, ni2025b,
yang2018c).
Identity: page-1 titles of both cached texts match their source rows; neither is a correction or erratum. Both are
arXiv copies (alibart2016: arXiv 1608.01100v2 of the J. Opt. review; shen2016a: arXiv 1604.02297v1 of the Nature
Photonics letter); values from these copies only.

## alibart2016 (J. Opt. review, LN waveguides for quantum photonics, Nice group): 1 component / 1 metric

| component | class | metrics |
|---|---|---|
| cmp_lit_alibart2016_ln_wg_fp_loss | waveguide_platform.straight | 1 |

- Review article ("In this review paper", p.1). Almost every device value carries a citation and is not entered
  (rule 3, D259 / D408):
  - the group's own earlier work restated from refs. [12], [113], [115], [116], [132], [133], [161], [162], [172],
    [210], [237]: e.g. quantum relay chip 9 dB device loss, 10 mm PPLN with 16.6 um period, 79 % HOM visibility
    (p.22, ref. [210]); 0.2 / 4 pm source bandwidths (p.13); heralded source P1 42 %, 2.1 MHz, g2 0.023 (p.16,
    ref. [161]); 4-source multiplexed device (ref. [162]); -1.83 dB squeezing (p.27, ref. [237]);
  - Fig. 7 (reproduced from ref. [72]), Fig. 15 4-cm PPLN/W spectrum (Ref. [12]) and "about 80 nm at 1540 nm"
    (ref. [154]), Fig. 19 lower panel (Ref. [161]), Fig. 22 (Ref. [173]);
  - other groups' devices: Paderborn 0.07 dB/cm and 96.5 % WDM (p.16, ref. [160]), Nanjing chip 29.2 / 31.4 dB pump
    suppression, 6.5 / 8.6 dB losses, 15.32 um period (p.23, ref. [137]), Geneva OPO 0.91 pm, Paderborn OPO 0.17 pm,
    101-waveguide array (ref. [25]), Paderborn photon-triplet chip (ref. [220]), Er / Tm memories, squeezers (refs. [234]-[236]).
- Platform-generic values not entered (langrock2006 / boes2023 precedent): Table I nonlinear coefficients, Table III
  index contrast and loss per technique (<= 0.1 dB/cm, >= 1 dB/cm), poling field about 21 kV/mm and periods 5-35 um
  (p.5), ridge "insertion losses over 6 dB" (p.6, refs. [57]-[60]).
- Entered: Fig. 5 (p.6) "home-made LN waveguide" Fabry-Perot transmission with the printed label "Loss: 0.033 dB/cm",
  no reference cited for the device (ref. [62] is cited for the method only). Stored as prop_loss_db_per_cm 0.033,
  qualifier `le`, method direct, basis measured (printed label, not a plot reading), wavelength 1550-1551 nm inferred
  from the plot axis.
- Fab / facility: fab `org_universite_cote_dazur` (judgment call 2); no facility (acknowledgment: funding and thanks
  for discussions only, p.28).
- Missing org (fab role): "Laboratoire de Physique de la Matiere Condensee" (LPMC, Universite Cote d'Azur / CNRS, Nice;
  p.1 affiliation, fab of the Fig. 5 waveguide via "home-made", p.6). Pre-2017 unit; `org_institut_de_physique_de_nice`
  is its successor and should not be used for a 2016 paper (D80d analogue). Not entered as an id; the parent university
  is used.
- Judgment calls:
  1. Qualifier `le` on 0.033 dB/cm: the paper says the Fabry-Perot contrast method "can only provide an upper bound"
     on the loss (p.7). Alternative: no qualifier with the statement in notes only.
  2. Fab from "home-made" (Fig. 5 caption): read as an in-house fabrication statement (D84a "our process" analogue)
     with a single printed affiliation; borderline under D80b. Alternative: fab empty.
  3. Platform empty (D422 / D423): waveguide technique not stated; a bulk-LN in-diffused or proton-exchanged
     waveguide would be `other` by merged practice.
  4. Kept although the paper is a review: the figure is the authors' own data with no attribution (D259 / D408 need an
     attribution to an earlier paper).

## shen2016a (Nature Photonics, optomechanically induced non-reciprocity, USTC): 1 component / 3 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_shen2016a_silica_microsphere_d36 | resonator.disk | 3 |

- Rows: loaded linewidth kappa/2pi 15 MHz near 780 nm (measured), radius about 18 um (derived from the printed
  diameter of about 36 um), radial breathing mechanical mode 88.5 MHz (measured; 88.54 MHz in the Fig. 2 calculations).
- In scope: fiber-coupled amorphous silica microsphere (D411 / D633; dong2015 same group, kim2015, ilchenko1999).
- Not entered:
  - non-reciprocal phase shift "approximately 40 degrees" (p.4, Fig. 3(d)): no registry parameter (gap 1 below);
  - non-reciprocal transmission: no isolation, extinction or insertion-loss number printed; Fig. 3(c) power ratios
    (co- vs counter-propagating at delta about 0) would be a computed isolation, not entered, so no nonreciprocal
    row (dong2015 / kim2015 precedent);
  - mechanical linewidth gamma_m/2pi 22 kHz (p.3): no parameter; mechanical Q not printed, not computed (kim2015
    precedent);
  - cooperativities (printed C_cw -0.8 to 1.9), C_ccw sweep, drive powers 2.5-12.5 mW and 0-18 mW, 18 us pulses (operating
    points; in component notes where relevant);
  - reflected light "bandwidth smaller than 100 kHz" in the two-drive mode-conversion experiment (p.4): width level not
    stated, no reflector parameter in frequency;
  - optical Q: not printed.
- Fab / facility: none. No fabrication statement for the sphere in the main text (Supplementary information not
  cached); acknowledgment thanks two people for discussions and lists grants only. No missing orgs.
- Judgment calls:
  1. kappa/2pi 15 MHz `measured`: origin not described, but the Fig. 2(d) counter-propagating spectrum is the bare
     Lorentzian and its curve uses 15 MHz. Alternative: `author_estimate` (dong2015 kappa_d precedent, where the
     value was only a calculation parameter).
  2. mech_frequency_mhz 88.5 `measured` with the method not described (dong2015 152.7 MHz precedent).
  3. No nonreciprocal or phase_shifter row for the 40-degree phase shift. Alternative under D396: a cross-class
     `phase_shifter.other` row with phase_shift_pi about 0.22 (derived, 40 / 180), which would stretch that class
     (an optically driven resonator response, not an actuator).

## Registry gaps

1. `nonreciprocal_phase_shift_deg` (deg, performance, classes nonreciprocal / resonator): phase difference imposed on
   counter-propagating signals by a non-reciprocal device at the stated drive and detuning, magnitude, as printed.
   Value: shen2016a about 40 deg (qualifier approx, best), co- vs counter-propagating signal at delta = +/- gamma_m,
   780 nm WGM (p.4, Fig. 3(d)).
2. `mech_linewidth_khz` (kHz, performance, classes resonator / mode_converter / phase_shifter): full width of the
   mechanical / acoustic mode the device couples to (method in condition). Value: shen2016a 22 kHz (p.3); also
   skipped earlier in kim2015 (16.9 / 17.8 kHz) and dong2015 (4 / 15 kHz).
