# Batch lit_535 report (2026-12-09)

Papers: lit:littlejohns2020, lit:wei2025, lit:kiyat2005. Page-1 titles match the source rows. Outputs:
`components.csv` (47), `component_metrics.csv` (193), `component_attributes.csv` (25, modulator rows only; the
modulator rules keep categorical facts there). `merge_component_staging.py --dry-run`: 0 errors, no warnings on
this batch.

| paper | components | metrics | attributes |
|---|---|---|---|
| littlejohns2020 | 43 | 160 | 18 |
| wei2025 | 2 | 9 | 7 |
| kiyat2005 | 2 | 24 | 0 |

## lit:littlejohns2020 (CORNERSTONE platform review, Applied Sciences 2020)

Entered (values printed without a reference marker only):

- Table 2 PDK typical values (p.4), 22 rows: 220 nm SOI (rib 120 nm etch, strip, rib / strip 90 deg bends, uniform
  and apodized GC, 2x1 / 2x2 MMI), 340 nm SOI (rib 140 and 240 nm etch, strip, bends, uniform / apodized GC, MMIs),
  500 nm SOI (rib 300 nm etch, rib bend, uniform GC, MMIs). Basis `author_estimate`, statistic `typical` (no
  measurement, method or sample count shown; rahim2019 / siew2021 precedent). Width 450 nm from the Table 2 caption,
  slab 100 nm on the 220 nm rib from Fig. 1. GC taper 350 um and 10 um coupler width (p.5) on the uniform GC rows.
- Rib-to-strip taper, 50 um (0.07 dB) and 10 um (0.12 dB), from one printed range (p.5); `waveguide_platform.other`
  (bogaerts2011 precedent), two sibling rows by length.
- Inverse-taper edge coupler, about 2 dB per coupler, 200 nm tip, measured over 1265-1355 nm (p.5).
- TiN thermal phase shifters, strip and rib configuration: P_pi 8.4 / 19.4 mW, 3-dB response 54 / 69 kHz (printed as
  "switching speed", Fig. 4(c) marks the -3 dB point), heater 200 um x 600 nm x 50 nm (p.6-7).
- 1550 nm carrier-depletion MZM (1.8 mm): VpiL 1.35 / 1.9 V cm at -1 / -9 V, IL about 5 dB at quadrature, 3.9 dB ER
  and 40 Gb/s eye at 6 V single-side swing, -8 V; Fig. 5(a) thicknesses (p.7-8).
- 2 um MZM (2 mm, "fabricated ... within the CORNERSTONE MPW active device run", p.8): VpiL 2.89 V cm at -4 V
  (1950 nm), ER 12.7 / 10.3 / 6.25 dB at 10 / 20 / 25 Gb/s (1956.5 nm), IL 4.96 dB (p.9).
- U-shape 2.47 mm MZM with a flip-chip CMOS driver: ER > 3.6 dB at 40 Gb/s, > 6 dB at 64 Gb/s with 3-tap FFE
  (p.22; the earlier wire-bonded version ref. [150] is not entered).
- Tyndall apodized focusing GCs (e-beam, about 55 nm features): 220 H-Fb 2.5 dB (56 %), 340 H-Fb 0.8 dB (83 %),
  340 V-Fb 0.7 dB (85 %) at 1550 nm (p.10).
- Phutung / Manchester azimuthally apodized circular focusing grating: 10 um focal spot at z = 310 um, period
  636 -> 500 nm, 50 % duty cycle, 70 nm grating etch, 220 nm SOI on 2 um BOX (p.11-12).
- Ge-on-Si rib waveguides: 2 um Ge, 3 dB/cm over 2-3.8 um (p.17); 3 um Ge, 0.58 +/- 0.12 dB/cm at 3.8 um (p.18).
- Suspended Si (Table 6, p.21, "experimental performance", TE): 3.8 um straight 0.82 dB/cm, S-bend 0.01 dB,
  90 deg bend 0.02 dB, 2x2 MMI < 0.3 dB excess and < 0.3 dB imbalance; 7.7 um (1.4 um Si) straight 3.1 dB/cm,
  S-bend 0.06 dB, 90 deg bend 0.08 dB. Basis `measured`, statistic `typical`.

Not entered and why:

- Table 3 (AMF, CEA-Leti, imec public data, refs. [11], [12], [14]): other foundries' published numbers (p.5).
- Fig. 3 bidirectional AMMI (reprinted from ref. [52]); PhC Q 600 000 (ref. [53]); FP / ring Q (refs. [54], [55])
  (p.6).
- GC 1 dB bandwidth "typically about 35 nm" for "both types of grating coupler design" (p.5): the platform and which
  two GC types are not named; ambiguous identity, left in the uniform-GC notes.
- 50x heater improvement (ref. [61], p.7); MEMS 3 pi phase shift (ref. [79], p.13).
- Bristol MEMS microdisk phase shifter (p.13-14): only an FEM result (50 nm deflection at 50 V, 250 nm gap,
  Fig. 13(a)) and a 200 nm minimum feature; no registry performance parameter, so no row (registry gap below).
- Process tolerances (p.14): Si thickness +/- 10 nm, etch +/- 10 nm, width +/- 20 nm, alignment +/- 20 nm, put in
  the notes of the Table 2 waveguide rows.
- SiN (Sec. 3.1, p.15-16): Table 4 is introduced by a sentence ending in ref. [116] (authors' earlier SiN paper);
  the AMMI sentence (IL < 2 dB, crosstalk below 20 dB, < 10 pm/C) repeats the Table 4 row and its device figure is
  reprinted from ref. [95]; apodized SiN GC 1.5 dB / 60 nm (ref. [117]); 11 pm/C (ref. [86]). No SiN rows.
- Ge-on-Si (Sec. 3.2): Table 5 devices are introduced as MMIs [141], angled MMIs [142] and racetracks [143]; MMI
  0.21 / 0.37 dB per MMI carry [141], 2.5 dB/cm at 7.575 um carries [144]; the 1x2 MMI at 7.9 um (0.23 dB),
  racetrack (1 dB, 17.46 dB ER) and angled MMI (3 dB, -10 dB crosstalk) rows sit in the same referenced table: all
  treated as cited. XAM ER 8.1 dB (refs. [137], [138]); PIN EAM > 35 dB and VpiL 0.47 V cm (ref. [140]); TPA
  coefficient > 1e3 cm/GW (no parameter; sentence compares to bulk refs. [135], [136]). Ge GC (2 um period, 0.5 duty,
  1.7 um etch) and the MMI dimensions (p.18): geometry only, no row.
- Receiver (Sec. 3.4.2, "In this work [151]", Fig. 18 reprinted from [151]): 54 Gb/s, OMA -8.6 dBm, 0.55 / 0.98
  pJ/bit, 64 Gb/s PAM-4 at -8.2 dBm: cited.
- III-V flip-chip coupling 1.1-1.5 dB (refs. [176]-[178]) and 2.1 dB on SiN (refs. [183]-[188]) (p.24).
- GC alignment tolerance +/- 2.5 um at 1 dB (refs. [70], [71]); the Tyndall GCs' 0.3 / 0.1 dB above "theoretical
  values reported in literature" (comparison to literature).
- Non-apodized circular grating (p.12): only a 15 um penetration depth, no parameter, no row. Focus height 310 um
  and penetration 50 um of the apodized grating: no parameter (focal_length_um excludes focus height above a grating
  emitter); in notes.
- Fig. 10 1-dB bandwidths and Fig. 6 intermediate VpiL points: not printed, not read.
- 2 um MZM: undoped MZI 1.25 dB in notes; the 3.71 dB difference (doping and metal) not derived into a row.
- Driver power 315 mW: `driver` attribute text (not a modulator metric).

Missing fab / facility orgs: none (org_cornerstone, org_university_of_southampton exist). Partner orgs printed as
designers only (not fab): Tyndall National Institute (p.9 Sec. 2.4.1 heading), Phutung Research Institute and
University of Manchester (p.10 Sec. 2.4.2 heading), University of Bristol (p.13, post-processed MEMS devices; no row).

## lit:wei2025 (arXiv v2 copy of the Nature Communications 2025 paper)

Entered: TFLN MZM (RF Vpi 3.5 V at 5 GHz, VpiL 3.5 V cm derived, 14 dB fiber-to-fiber chip IL, 1 cm electrode,
500 nm film / 250 nm etch / 250 nm slab / 4.7 um BOX) and one MZI-assisted ring row (FSR 44 GHz). Fab
City University of Hong Kong + University of Twente (author contributions "designed and fabricated", authors at both;
site not stated). NANOLN wafer supplier in notes (registry org_jinan_jingzheng_electronics; not a fab org).

Not entered: link / system metrics (rejection ratio 60 / 80 dB, link gain -7 / 0 dB, noise figure about 35 dB, SFDR
101 / 110 dB Hz^2/3, IMD3 suppression 34 dB, interference suppression 56 / 41 dB, notch 3-dB width 1.3 GHz, tuning
1.5-21.5 GHz, calculated minimum RF power 20.2 dBm): circuit-level, no component parameter. Table I: other works.
Heater, directional coupler, MMI and ring Q / extinction data are in the Supplementary Information, not cached. 16.8 dBm
on-chip optical input is an operating condition (notes).

Missing orgs: none.

## lit:kiyat2005 (IEEE PTL 2006 issue, published online 2005)

Entered: SOI rib racetrack R = 400 um (Q 38 000, 40 pm FWHM, FSR 248 pm, finesse 6.2, 11 dB notch, 1.57 dB fitted
round-trip loss, 19 dB fiber-to-fiber IL, full geometry) and its Ni heater as `phase_shifter.thermo_optic`
(57 mW per FSR, 17 mW switching, 4.35 pm/mW derived, 210 kHz 3-dB response, 170 ohm incl. pads, heater 3 um x 0.12 um
on 0.3 um SiO2); cross-noted.

Not entered: coupling factor 0.45 (fit output; field vs power not stated; notes); minimum switching temperature change
4.19 C (computed, no parameter); Si thermo-optic coefficient (ref. [9]); bend-loss statements for R >= 150 / 300 um
(ref. [12]); intrinsic bandwidth "several tens of GHz" (estimate, no parameter). Fab empty: passive fabrication text,
authors at Bilkent University and UC Santa Barbara.

Missing orgs: none.

## Judgment calls for the auditor

1. littlejohns2020 fab `org_cornerstone` on the Section 2.1-2.3 rows (Table 2, rib-strip tapers, edge coupler, TiN
   heaters, 1550 nm MZM) rests on the section framing (p.3: results "from the various SOI platforms that CORNERSTONE
   currently offers via its MPW service", 248 nm DUV line) and "standard CORNERSTONE components" (p.4), not on a
   per-device fabrication sentence. Explicit statements exist for the 2 um MZM (p.8), the circular grating (p.11),
   the U-shape MZM ("modified CORNERSTONE PDK modulator", p.22) and, via the p.3 cross-reference, the Tyndall GCs.
   The edge-coupler paragraph is generic (coupler types in general); its 2 dB "measured" value may not be a
   CORNERSTONE device at all: candidate for fab removal or row deletion.
2. Ge-on-Si rows fab `org_university_of_southampton` from "We used two different thicknesses of germanium for device
   fabrication" (p.17) plus the Section 3 partner framing (p.15) and Southampton-only Section 3.2 contributors;
   suspended-Si rows left without fab (passive "were fabricated using an SOI wafer").
3. Basis split: Table 2 `author_estimate` + `typical` (PDK list, origin not stated) vs Table 6 `measured` + `typical`
   (caption "Experimental performance").
4. SiN Table 4 / AMMI and the whole Ge-on-Si Table 5 (except the 0.58 dB/cm waveguide, whose sentence carries only
   comparison refs. [125]-[127]) treated as cited because their introducing sentences attribute them to refs.
   [116], [95], [141]-[144]. The 2 um Ge 3 dB/cm sentence has no reference (entered; the thickness sentence cites
   ref. [134]).
5. MMI "insertion loss" (Table 2, Table 6) entered as `excess_loss_db` per_component.
6. Platform `other` for Ge-on-Si and suspended Si (no enum value).
7. Tyndall GC IL / CE scope `per_coupler`, method `unspecified` (isolation not stated).
8. 1550 nm MZM attributes: `electrode_type` tw_gsg (travelling-wave electrode, GSG probe), `drive` single_ended
   ("single side RF signal"), `vpi_convention` per_arm_phase_shifter (derived: Fig. 6(a) 2.7 rad at 9 V over 0.18 cm
   gives 1.9 V cm).
9. wei2025: fab on both universities (contributions name fabricators at both, site not stated); `electrode_type`
   cl_twe from the printed "slot electrode structure" and Fig. 1(c) periodic segments (`extracted_from_figure`); FSR
   `author_estimate` (origin not stated); the 14 dB whole-chip fiber-to-fiber IL is on the modulator row; ring as
   `resonator.ring` (sideband filter of an RF link, not a WDM channel filter); wavelength 1550 nm inferred from the
   Fig. 3(a) carrier.
10. kiyat2005: "spectral side lobes of 11 dB down" read as the resonance notch depth (`extinction_db` 11); Q
    `measured` (standard fitted-linewidth Q) but finesse `derived` (FSR / FWHM); round-trip loss `author_estimate`
    (coupling regime set by the BPM-seeded fit); "fiber-to-fiber" 19 dB kept as printed although the output was a
    microscope objective.
11. `component_attributes.csv` written although the brief named only the two metric tables: the modulator rows carry
    their categorical facts there, as in earlier lit batches.

## Registry gaps

- MEMS actuator displacement: littlejohns2020 p.14 Fig. 13(a), 50 nm deflection at 50 V for a 250 nm starting gap
  (FEM, simulated). Proposed `actuator_displacement_nm` (phase_shifter, switch_fabric): displacement of a MEMS
  actuator at the stated drive voltage, gap and basis in condition.
- Focus height of a focusing grating emitter: littlejohns2020 p.12, focal spot about 310 um above the chip. Proposed
  `focus_height_um` (free_space_emitter): distance from the chip surface to the focal spot of a focusing grating
  emitter (medium in condition).
- Grating penetration length: littlejohns2020 p.12, 50 um apodized vs 15 um non-apodized. Proposed
  `penetration_length_um` (free_space_emitter, fiber_chip_coupler): propagation length into the grating before the
  guided power has decayed to the stated level (criterion in condition).
- Two-photon absorption coefficient: littlejohns2020 p.17, beta_TPA > 1e3 cm/GW over 1.9-2.3 um in Ge-on-Si
  waveguides. Proposed `tpa_coefficient_cm_per_gw` (waveguide_platform): TPA coefficient extracted from the
  waveguide's nonlinear transmission (wavelength range and method in condition).
