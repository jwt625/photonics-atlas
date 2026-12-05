# lit_443 batch report

Distilled 2026-12-04. Papers: lit:rahim2021, lit:ma2018a, lit:gao2023a, lit:huang2006a. Totals: 22 components, 156 metric
rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (3 pre-existing duplicate warnings on other
batches' rows). Page-1 titles checked: all four cached texts are the listed works (ma2018a is the arXiv preprint
1808.10823 of the ACS Photonics paper, preprint title "... featuring 100 GBd, high-responsivity and compact size").

## lit:rahim2021 (Advanced Photonics review) - 0 components / 0 metrics

- Review of SiPh modulators. Tables 1-6 compile other works (typical and best values credited to cited refs.,
  including the authors' own earlier Ghent / imec work); Figs. 1-5 are representative cross-section schematics with no
  values. No result is presented as new in this paper. Nothing entered (rule 3, D259; precedents beling2016,
  baba2008, li2021c, wooten2000).

## lit:gao2023a (JLT 2023, AMF) - 18 components / 118 metrics

- 14 thermo-optic phase-shifter designs A-N of Table I (Si channel A-F, Si slab G-K, PECVD SiN channel L-N), plus
  4 Design A siblings from the heater-dimension study (width 6 / 10 um, Fig. 2; length 50 / 400 um, Fig. 3). Design A
  itself is the 2 um / 200 um point of both studies (16.65 mW, 7.08 us in all places).
- Per design: `p_pi_mw` measured (Table I and Figs. 2-6), `thermal_time_constant_us` derived (the paper's tau =
  T_rise / 2.2 from its measured 10-90 % rise time; rise time itself not printed, not back-computed), geometry
  `design_target`: Si 220 nm / BOX 3 um (commercial 200 mm SOI wafer) on Si rows, heater 2 x 200 um ("we chose ... for
  further detailed study", p.3; SiN designs restated p.5), heater gap 2 um (Si) / about 1.5 um (SiN, Fig. 1 label
  about 1.35 um, noted), Design G slab 90 nm and width 10 um (rescaled to nm, derived), Design K slab 90 nm, Design I
  and K heater offset 2 um.
- Fab `org_amf` on all rows: "fabricated ... using AMF proprietary multi-layered SiN-on-SOI platform" (p.2) names the
  org with the process, all authors at AMF. `process_name` "AMF proprietary multi-layered SiN-on-SOI platform".
  Platform `soi` (Si channel / slab), `sin` (PECVD SiN single-layer guide). `test_structure` true (phase shifters
  measured inside unbalanced test MZIs).
- Not entered:
  - FOM = P_pi x tau (mW us) for every design: no parameter; derivable from the two entered values.
  - Breakdown current (Fig. 8): conventional / trenched / suspended 21.5 / 18 / 7.3 mA (p.6, Fig. 8(d) statistics),
    50 um and 200 um heaters both 20 mA (Fig. 8(b)), 10 um heater about 3x the 2 um heater (p.6). No parameter
    (registry gap below).
  - Thermal crosstalk (Fig. 7): phase induced in a waveguide by a TiN heater 4-15 um away. Si at P = 16.65 mW (Fig.
    7(b) labels; text prints 16.56 mW): 0.66 / 0.22 / 0.12 / 0.09 / 0.06 pi at 4 / 6 / 8 / 10 / 15 um; SiN at 116.22
    mW (Fig. 7(d)): 0.46 / 0.17 / 0.13 / 0.12 pi at 4 / 6 / 8 / 10 um; text "about 0.05 radians" for SiN at 10 um
    under 16.56 mW (Fig. 7(c)). No parameter (registry gap below).
  - Sheet resistances (TiN about 12, N++ about 60, P++ about 160 ohm/sq): component notes / core_material only.
  - Doped-Si 0.1 dB excess attenuation: cited (ref. [28]). Thermo-optic coefficients of SiN / Si: cited ([31], [32]).
  - Percentage improvements (45 % / 93 %, 26 % / 45 %, 32 %, 54 %, 60 %, 7 %): arithmetic on Table I values.
- Conflicts noted in notes (printed / table value entered): Design J P_pi Table I 24.00 vs Fig. 5 label 24.40 mW;
  Design L tau Table I / Fig. 6 7.55 us vs text "7 us"; Design L P_pi 117.22 (Table I, text) vs 116.22 mW (Fig. 7(d));
  50 um tau text 6.65 vs Fig. 3(d) label 6.56 us; FOM 50 um text 85 vs Fig. 3(d) 110.85 (not entered).
- Not entered on siblings: heater length of the width series and heater width of the length series (not stated).
- Design K heater dimensions not stated (doped region); no heater rows on K.

## lit:huang2006a (JSTQE 2006, UT Austin) - 2 components / 24 metrics

- `photodetector.vertical`, platform `other` (Ge on bulk n+ Si with SiGe buffers; jutzi2005 precedent): 20 um and
  40 um diameter backside-illuminated mesa p-i-n diodes.
- 20 um row: responsivity 0.62 A/W (1310 nm, AR-coated), 0.46 A/W (1310 nm, before AR coating), 0.28 A/W (1550 nm,
  AR-coated), all `ref_plane` unspecified; dark current 570 / 1250 / 2410 nA at -1 / -5 / -10 V (derived, uA -> nA);
  bandwidths 1310 nm: 21.5 GHz (-10 V) and 20.5 GHz (-5 V) `author_estimate` (3-dB point on the fitted curve just past
  the last data point near 20 GHz, D435), 18.3 GHz at -2 V measured, about 5 / 19.4 GHz at -1 / -3 V read off Fig.
  5(c); 1550 nm: 17 GHz (-5 V) and 16 GHz (-10 V) measured; C about 18 fF and total resistance about 90 ohm (S11)
  measured; diameter 20 um, Ge 1700 nm (derived from 1.70 um), Ge surface roughness 4.7 nm rms (AFM).
- 40 um row: 18.5 / 19.5 GHz at -5 / -10 V (1310 nm, inside the data range, measured), about 14 GHz at 1550 nm above
  5 V; diameter, Ge thickness, roughness.
- Fab `org_the_university_of_texas_at_austin`: "We have fabricated Ge photodetectors" (p.3 Conclusion), all authors at
  UT Austin's Microelectronics Research Center (affiliation only; acknowledgement thanks two people for UHV-CVD
  support: staff thanks, no facility).
- Not entered: RC-limited bandwidths 62 GHz (20 um) and 24 GHz (40 um), calculated from S11 values (notes only,
  D1023); bandwidth-efficiency product 12.6 GHz (no parameter; product of 21.5 GHz and the QE implied by 0.62 A/W);
  88 % AR transmission (estimate); doping 1e16 / 1e15 cm-3 and depletion width (C-V, Fig. 3; no parameter);
  capacitance density (Fig. 3, per area, no parameter); dislocation densities (notes); 40 um and 100 um dark currents
  (Fig. 2 curves only, no printed values; 100 um device has no other metric, not a row).

## lit:ma2018a (arXiv preprint of ACS Photonics 2018, ETH Zurich) - 2 components / 14 metrics

- `photodetector.graphene`, two rows: single-layer (headline) and double-layer graphene chips ("two identical chips",
  p.5), each a 6 um plasmonically enhanced metal-graphene-metal photoconductor on a buried Si waveguide.
- Single layer: 0.5 A/W at -0.4 V, 1550 nm, 80 uW (printed +/- 0.05); zero-bias responsivity about 4-11 mA/W over
  1480-1620 nm (Fig. 3(d), extracted); dark current 20 nA at 0 V; bandwidth > 67 GHz (setup-limited, -0.4 V);
  saturation onset -10 dBm (derived from "beyond 100 uW"); simulated absorption 46 % and IQE 87 %; 50 Gb/s PAM-2 and
  100 Gb/s PAM-4 (50 GBd) reception; length 6 um.
- Double layer: 0.4 A/W at -0.6 V (2 mW as printed; Fig. 3(b)-(c) conflict noted); bandwidth > 110 GHz at -1.0 V
  (setup-limited); 100 Gb/s PAM-2 (100 GBd) at BER 5.3e-4; length 6 um.
- Platform empty (Si photonic platform from an unnamed commercial foundry; SOI never stated; D422 / D423). Fab empty
  (passive fabrication, foundry unnamed, D80b). Facility `org_binnig_and_rohrer_nanotechnology_center` +
  `org_first_center_for_micro_and_nanoscience` ("This work was carried out partially at ...", p.9; flory2020
  precedent). The staff thanks (A. Olziersky, help with fabrication) set nothing.
- Not entered: "several hundred microamperes" dark current under moderate bias (no bias); absorption enhancement
  factor 8.5 (simulated, no parameter); field-effect mobility 1900 cm2/Vs (reference structure, no parameter); Raman
  2D FWHM / ID/IG / defect density (material characterization); "efficient photodetection from 1300 to 1650 nm"
  (simulation statement, no value); zero-bias inset of Fig. 4 (no printed bandwidth); Pd / Au thicknesses, 10 nm SiN
  and the gap size (no photodetector parameter; gap printed only as "nanometre scale"): core_material.
- Data-rate rows carry the printed bias ("0.4 V", "0.8 V", no sign) in the condition, `bias_v` empty; static rows
  keep the printed negative bias.

## Missing fab / facility orgs

None. All orgs used exist in the registry (`org_amf`, `org_the_university_of_texas_at_austin`,
`org_binnig_and_rohrer_nanotechnology_center`, `org_first_center_for_micro_and_nanoscience`). ma2018a's "FIRST lab
cleanroom facility at ETH Zurich" (p.9) mapped to `org_first_center_for_micro_and_nanoscience` (registry name "FIRST
Center for Micro- and Nanoscience"; same mapping as flory2020).

## Judgment calls for the auditor

1. huang2006a responsivity rows on the 20 um device: the measurement does not name the diameter (8 um spot smaller
   than all devices). Entered on the 20 um row because the paper combines 0.62 A/W with the 20 um bandwidth into its
   12.6 GHz bandwidth-efficiency product (p.3); the strict alternative is D159 / D254 (bound in notes on both rows).
2. huang2006a 1310 nm bandwidths of the 20 um diodes (21.5 / 20.5 GHz) as `author_estimate` (3-dB point on the fitted
   curve just beyond the last measured point near 20 GHz, D435); the 40 um values (18.5 / 19.5 GHz) and the 1550 nm
   values stay `measured`.
3. ma2018a dark current (20 nA) and the Fig. 3(d) wavelength scan are printed for "the device" and entered on the
   single-layer row (the paper names the double-layer device explicitly wherever it means it); strict D159 would put
   them in notes.
4. ma2018a saturation_power_dbm -10 dBm `derived` from "responsivity drops for input power beyond 100 uW" (an onset,
   not a defined compression point). Could be left to notes.
5. gao2023a tau `derived` (author arithmetic tau = T_rise / 2.2 on measured rise times, D80a) rather than `measured`.
6. gao2023a SiN designs L-N: P_pi wavelength 1550 nm `wavelength_inferred` (not stated in Sec. III-C / Fig. 6 / Table
   I; every other phase-shifter measurement is at 1550 nm).
7. gao2023a geometry restated on every row (Si 220 nm, BOX 3 um, heater 2 x 200 um, heater gap): the heater
   dimensions for B-J and L-N rest on "we chose the heater width of 2 um and length of 200 um for further detailed
   study" (p.3) and the p.5 SiN restatement; slab thickness only on G and K where printed.
8. ma2018a platform left empty although the cross-section (Fig. 1(b)) shows a Si core in SiO2 on a foundry wafer.

## Registry gaps (proposals)

- `breakdown_current_ma` (phase_shifter): heater current at electrical-overstress failure (statistic and heater
  dimensions in condition). Skipped: gao2023a 21.5 / 18 / 7.3 mA (conventional / trenched / suspended, p.6 Fig.
  8(c)-(d)), 20 mA (50 um and 200 um heaters, Fig. 8(b)).
- `thermal_crosstalk_phase_pi` (phase_shifter): phase shift induced in a neighbouring waveguide at a stated
  heater-waveguide distance and heater power (distance and power in condition). Skipped: gao2023a Fig. 7(b) / 7(d)
  values above.
- (low priority) a PD bandwidth-efficiency product parameter: huang2006a 12.6 GHz (p.1, p.3).
