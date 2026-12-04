# Batch lit_425: distill report

Date: 2026-12-04. Papers: lit:godey2014, lit:winkler2024a, lit:olsson2018a, lit:delhaye2011, lit:park2005. Page-1 titles
checked: olsson2018a and park2005 are the listed journal papers; winkler2024a is the arXiv preprint 2404.05325v1 (same
title) of the listed Optics Express paper; delhaye2011 is the arXiv preprint 0912.4890v1 "Octave Spanning Frequency Comb
on a Chip" of the listed PRL 107, 063901 (2011); godey2014 is the arXiv preprint 1308.2539v1 "... Part I: Case of Normal
Dispersion" of the listed PRA 89, 063814. Values come only from the cached texts; the preprint status is stated in the
component notes. No `garbled_text_layer` / `low_text` flags; Fig. 1(a) of winkler2024a read from the page render (upper core
48 nm, lower core 22 nm).

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_425 --dry-run` ->
+10 components, +71 metrics, +0 attributes, 0 errors (the 3 warnings name rows of other batches).

| paper | components | metric rows |
|---|---|---|
| godey2014 | 0 | 0 |
| winkler2024a | 6 | 47 |
| olsson2018a | 0 | 0 |
| delhaye2011 | 2 | 7 |
| park2005 | 2 | 17 |
| total | 10 | 71 |

No modulator rows, so no `component_attributes.csv`.

## godey2014 (arXiv preprint of PRA 89, 063814; theory)

0 rows. Stability / bifurcation analysis of the Lugiato-Lefever equation in the normal-dispersion regime; no device is
fabricated or measured. The "orders of magnitude" paragraph (p.3: mm-size WGM resonators, intermodal frequency ~10 GHz,
Q ~1e9, linewidth ~100 kHz, pump 10 mW-1 W) is generic, not a device result (miller2012 / robinson2008 theory precedent).

## winkler2024a (arXiv preprint of Optics Express 2024; hybrid 637 nm Vernier ECDL)

Components:
- `double_stripe_wg` (waveguide_platform.straight, sin): 0.3 dB/cm at 637 nm and 0.23 dB/cm best at ~725 nm (47 cm spiral
  vs short straight, `reference_structure`), width 800 nm, cores 48 / 22 nm (`core_thickness_nm` upper, `layer2_thickness_nm`
  lower), 100 nm spacing (`gap_nm`), min bend radius 100 um.
- `fiber_ssc` (fiber_chip_coupler.edge, sin): 2.1 dB (low-coupling chip) and 1.6 dB (high-coupling chip, "estimated"),
  scope `loopback_half`, method `loopback`; 8 deg facet angle.
- `vernier_rings_k13`, `vernier_rings_k1p6` (resonator.ring, sin; rings inside the laser cavity, one row per ring pair):
  radii 100-103 um, kappa^2 13 / 1.6 % (design, `author_estimate`), peak FWHM 14 / 2 GHz (`linewidth_mhz`,
  `author_estimate`, origin not stated), single-ring FSR ~0.35 nm (mode-hop step).
- `laser_high_coupling`, `laser_low_coupling` (laser.tunable, platform other): threshold, slope (fiber), fiber and on-chip
  power, intrinsic linewidth and white-floor frequency noise, coverage 8.6 / 7.7 nm and centre wavelength, mode-hop-free
  ranges (97 / 55 / 43 GHz converted to nm, `derived`), heater power of the automatic sweep, Vernier FSR 14 nm, ASE-SNR
  (`osnr_db`), round-trip propagation loss 0.9 / 3.8 dB (`author_estimate`), gain-chip HR > 95 % (`specification`).

Not entered:
- Bend loss <= 0.01 dB/cm for radii down to 100 um (p.2): design constraint of the mode-solver optimization; no per-length
  bend-loss parameter (`bend_loss_db_per_90` is per 90 deg).
- Effective optical round-trip lengths ~26 / ~114 mm (p.4): no parameter (registry gap below).
- Minimum achievable intrinsic linewidth ~1 kHz (p.2): projection from the loss. Gain bandwidth ~9 nm (p.3): gain-chip
  property, not characterized here. Max specified currents (70 mA, lower for the other chip): conditions only.
- Butt coupling gain chip to feedback chip (lateral-taper SSC, p.2): no value printed, no row. Tunable coupler and phase
  section: no own performance value; heater powers only in the tuning-power condition.
- Setup instruments (OSA, power meter, AOM, oscilloscope) are not rows.

Fab / facility: empty everywhere. "fabrication was carried out using DUV stepper lithography" (p.2) names no fabricator;
authors at University of Twente, TOPTICA, LioniX International and PHIX (affiliations only). Gain chip printed as
"EXALOS, custom device" (p.2): purchased part inside the assembled laser, not characterized on its own; named in notes,
not set as fab (siddharth2022 / fan2020 precedent: vendor as fab only on a row for the purchased part itself). No missing
org (org_exalos exists).

## olsson2018a (Optics Express 2018; PS-4096-QAM transmission experiment)

0 rows. A system / transmission experiment built from purchased setup parts: 1 Hz OEwaves laser, Fujitsu FTM7961EX I/Q
modulator, NKT Koheras local oscillator, u2t coherent receiver front-end, EDFAs, Raman pumps, Vascade EX2000 fiber spans.
None is characterized at device level (the modulator has no Vpi, bandwidth, ER or loss of its own; the 700 mVpp swing is
the DAC output before filtering); linewidths are vendor specifications of setup lasers; all results (SE, NGMI, net rates,
OSNR 36 dB at the link input) are link-level (setup parts are not rows; zhou2022d / ghelfi2014 precedent). Auditor: confirm
that the commercial I/Q modulator does not qualify for a modulator row (no device-level result of its own).

## delhaye2011 (arXiv preprint of PRL 107, 063901; octave-spanning toroid comb)

Components:
- `toroid_octave_comb` (laser.comb, silica): comb span 1180 nm (990-2170 nm, `derived`, level not stated, 2.5 W at
  1560 nm), mode spacing 850 GHz (`channel_spacing_ghz`, no pulses characterized), comb tuning 8.4 nm (pumped resonance
  1561.8 -> 1570.2 nm, `derived`), > -10 dBm per comb line (printed > 100 uW, `derived`).
- `toroid_d80` (resonator.disk, silica; same physical toroid): Q ~2e8 (printed "measured"; unqualified -> `q_loaded`,
  wavelength inferred 1560 nm), radius 40 um (`derived` from the 80 um diameter), Aeff ~4 um2 (`author_estimate`, used in
  Eq. (1), origin not stated).

Not entered: minor radius 2.8 um (no parameter; registry gap); octave maintained over ~500 GHz pump tuning (printed only in
GHz / THz); mode-spacing and f_ceo tuning coefficients 4.83 and 153 GHz/THz (p.4, no parameter); centre-of-mass shift
220 GHz; calculated Kerr shift ~40 GHz, thermal shift 960 GHz and Delta T ~833 K (author calculations); Fig. 4 simulated
Aeff / GDD / mismatch curves (no printed values); setup ECDL / EDFA / OSAs.

Fab / facility: org_epfl + org_center_of_micronanotechnology on both rows: "The microresonator samples were fabricated in
the CMI cleanroom of the EPFL" (p.5; stated place of processing, herr2012 precedent). No missing org.

## park2005 (Optics Express 2005; optically pumped hybrid Si evanescent laser)

Components:
- `hybrid_laser` (laser.heterogeneous, platform other): pump threshold 30 mW (12 C) / 50 mW (20 C), T0 18 K, 1.4 mW
  fiber-coupled single facet, optical slope efficiency 3.2 % (single facet, fiber) and ~20 % total (both facets, 5 dB
  corrected, `derived`), 1538 nm, TE/TM > 20 dB (`per_db`), confinement 42.8 % Si / 3.6 % QW (simulated), HR ~80 %
  (`author_estimate`), cavity 600 um, Si rib W 1.3 um / H 0.97 um / etch 0.78 um, 0.5 um lower oxide.
- `facet_fiber_coupling` (fiber_chip_coupler.edge, soi): 5 dB per facet, measured (fang2006 precedent row).

Not entered: modal group index 3.85 measured / 3.81 calculated (p.4; no group-index parameter for lasers, Fabry-Perot mode
spacing not printed; registry gap already on record); pump-translation FWHM 6 um; slab-mode comparison (Fig. 4 inset);
QW / barrier thicknesses printed as "70 nm" / "100 nm" (p.2; implausible for quantum wells, left out rather than guessed);
superlattice and SCH layer thicknesses (no laser layer-stack parameters).

Fab / facility: empty. Processing in passive voice (p.3), no fabricating org named; all authors at UCSB (one now at NTT),
which is not a fabrication statement. Acknowledgment thanks a named person for SEM images only. No missing org.

## Judgment calls for the auditor

1. winkler2024a coupling losses: scope `loopback_half` with method `loopback` (loss "measured using on-chip alignment loops";
   the loop value and the split are not printed) vs `per_facet` (edge-coupler convention).
2. winkler2024a mode-hop-free ranges printed in GHz (97 / 55 / 43 GHz) entered as `tuning_range_nm` converted at the laser's
   maximum-power wavelength (639 / 639.3 / 638 nm), `derived`; the tuning wavelength of the manual ranges is not printed.
3. winkler2024a high-coupling ASE-SNR 39 dB `derived` (24 dB + "additional 15 dB" from the Fig. 6(c) caption), qualifier
   approx.
4. winkler2024a noise currents: the paper prints "70 mA and 55 mA" for the two gain chips; 55 mA assigned to the
   high-coupling laser (its chip has the lower rating, power measured only to 50 mA).
5. winkler2024a round-trip losses 0.9 / 3.8 dB assigned to high / low coupling by the 26 / 114 mm round-trip lengths
   ("respectively for the lasers described below").
6. park2005 3.2 % printed both as "single output differential quantum efficiency" and "single-sided slope efficiency" for an
   optically pumped laser: entered as `optical_slope_efficiency_pct`. The 20 % total is `derived` (x2 facets x 5 dB), which
   assumes equal output from both facets.
7. park2005 facet row platform `soi` (fang2006 precedent) although the calculated Si confinement is only 42.8 %; the paper
   states most of the mode sits in the Si waveguide.
8. delhaye2011 Q ~2e8 basis `measured` (printed "measured optical quality factor"), unlike delhaye2008 whose Q origin was not
   stated.
9. olsson2018a 0 rows (see above).

## Registry gaps

- `minor_radius_um` (resonator; toroid cross-section radius): delhaye2011 2.8 um, p.5. Proposed: "minor (cross-section)
  radius of a toroidal microresonator; major radius stays radius_um".
- `group_index` on laser (already a registry candidate): park2005 3.85 measured from the Fabry-Perot spectrum, 3.81
  calculated, p.4.
- `effective_roundtrip_length_mm` (laser): winkler2024a ~26 mm (high-coupling) and ~114 mm (low-coupling), p.4. Proposed:
  "effective optical round-trip length of a laser cavity including resonant ring enhancement, as stated (method in
  condition)".
- Comb tuning coefficients (laser.comb): delhaye2011 mode spacing 4.83 GHz/THz and f_ceo 153 GHz/THz of pump detuning, p.4.
  Proposed `rep_rate_tuning_coeff_ghz_per_thz`; low priority.
