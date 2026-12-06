# lit_463 batch report

Distilled 2026-12-05. Papers: lit:lin2023a, lit:szelag2019, lit:zhang2022j, lit:doerr2009a, lit:popovic2007.
Page-1 titles match the source rows for all five. Totals: 17 components, 82 metric rows, 16 attribute rows.
Validation: `merge_component_staging.py data/_staging/components/lit_463 --dry-run` -> errors 0 (warnings only on
rows of other batches). Helper: `build.py` in the batch scratch folder.

## lit:lin2023a (Cryogenic optical packaging using photonic wire bonds; 3 components / 18 metrics)

- `pwb_cryo_surface_taper` (fiber_chip_coupler.photonic_wire_bond, polymer): IL per PWB at 5 K 2.7 dB scrambled
  and 2.0 dB TE-equivalent (both `derived`, loopback_half: two-bond calibrated transmission halved; 2.0 = 2.7 - 0.7);
  "PDL" 0.7 dB per PWB (`derived`, supplement p.13); two-PWB + MRR loopback transmission 4.5 / 8.0 dB (300 K,
  1490 / 1640 nm), 5.2 / 8.0 dB (5 K), 5.3 dB C band at 5 K (fiber_to_fiber, unpolarized, setup calibrated out);
  power handling < 6 dBm in vacuum (300 K or 5 K) and > 13.5 dBm in air; fiber MFD about 10.4 um (specification);
  surface taper 65 um / 130 nm tip, Si 500 x 220 nm, bond span about 270 um (design).
- `pwb_rt_surface_taper` 1.3 dB, `pwb_rt_edge_coupler` 1.6 dB (best in-house RT bonds, 1550 nm TE, 293 K, Fig. 1,
  per_coupler "calibrated for one PWB", method unspecified).
- Not entered: 970 mK (paper says same as 5 K, no number); warm-up IL change < 0.2 dB and bake-induced +3 dB
  (1.5 dB per bond) (no parameter for an IL change; component notes); cladding IL reduction about 0.2 dB at RT
  (generic process statement); Table 1 bandwidth > 100 nm (definition not stated) and misalignment tolerance > 30 um
  (writing-tool placement tolerance, not a 1-dB tolerance); Table 1 values of other works; MRR: no Q, FSR or
  coefficient printed (resonance shifts 5.7 nm measured vs 12.5 nm simulated over cool-down, Supp. p.14, dn/dT values
  are material inputs) -> no ring row; thermal-contraction numbers (materials).
- Fab / facility: fab `org_university_of_british_columbia` (first-person "we use PWB to make ... connections",
  "in-house bonded"; all authors in UBC units: ECE, Stewart Blusson Quantum Matter Institute, Physics). Silicon chip
  maker not stated. SiEPICfab only in the funding list (not entered).

## lit:szelag2019 (Hybrid III-V/Si laser integration on CEA-LETI 200 mm platform; 2 components / 15 metrics)

- `dbr_laser` (laser.heterogeneous, platform other; population row of second-generation DBR lasers): SMSR > 25 dB
  fiber-coupled (Fig. 26(a)), > 30 dB typical after dicing + AR (Fig. 26(b)); up to 3 mW CW and 5 mW pulsed (six
  lasers, edge-coupled PD, Fig. 27); series resistance 3-4 ohm (two-level BEOL, Fig. 23); lasing near 1306 nm
  (figure read); gain region 500-700 x 5 um, grating pitch 200 nm, DBR etch about 10 nm, local Si 500 nm, BOX 0.8 um.
- `iii_v_si_taper` (waveguide_platform.transition): 99 % Si-to-III-V coupling (BPM simulation, Fig. 3); 100 nm SiO2
  gap; 500 nm Si.
- Not entered: first-generation DFB laser values (-10 to -3 dBm in fiber, SMSR up to 50 dB, Fig. 24; 700 x 5 um gain
  region): the value sentence ends "as depicted in the Fig. 24 [26]", and [26] is the authors' own IEDM 2017 paper
  (same precedent as the credited conference-version case); no DFB row (geometry only would remain). The abstract and
  conclusion repeat "SMSR up to 50 dB". Single-level BEOL series resistance (10 ohm in text vs 10-15 ohm on Fig. 23):
  laser type of the blue curves not stated, and the two printings differ -> not entered. Contact resistivities
  (Ni2P 4.3e-6, Ni 2.3e-5 ohm.cm2 on n-InP; TLM / cross-Kelvin structures, Fig. 18-19): process-level quantity, no
  component parameter. DFB grating etch about 50 nm (no DFB row). Thresholds (Fig. 27 knees vary per device).
- Fab: `org_cea_leti` ("fabrication platform available in CEA LETI's 200 mm line", all modules on that line);
  process_name "CEA-LETI 200 mm fully CMOS-compatible hybrid III-V/Si platform" (wording from title / text, p.1-2).
  Almae Technologies (co-authors, p.1) has no stated role; STMicroelectronics only as a second affiliation.

## lit:zhang2022j (Power-efficient integrated LN EO comb generator, arXiv v2; 6 components / 22 metrics / 16 attributes)

- `mod_quadrapass` (modulator.phase): RF Vpi 1.90 V at 24.95 GHz (sideband method), EO 3-dB bandwidth > 40 GHz,
  on-chip loss about 4 dB (de_embedded, `author_estimate` loss budget), length 1 cm (derived), film 500 nm, slab
  250 nm, etch 250 nm (derived 500 - 250), gap 5.5 um, signal width 43 um, electrode 0.52 um (derived), BOX 2 um.
- `mod_singlepass` (type I): DC Vpi 6.20 V and RF Vpi 7.56 V at 25 GHz, `author_estimate` (origin not stated).
- `crossing` (crossing.other): 0.18 dB (y) / 0.10 dB (z), cut-back average.
- `te0_te1_mux` (mode_converter.mdm_mux, test structure): < 0.4 dB for the cascaded pair and > 20 dB extinction over
  1530-1630 nm; coupling region 550 um, gap 500 nm.
- `rib_waveguide`: 0.2 dB/cm TE0, 0.4 dB/cm TE1 (`author_estimate`, ring Q on the same chip, Q / ng not printed).
- `facet` (fiber_chip_coupler.edge): about 5 dB per facet, lensed fiber (`measured`, stated directly).
- Attributes (both modulators): lithium_niobate, pockels, monolithic, tw_gsg, single_ended, per_arm_phase_shifter,
  x-cut, substrate.
- Not entered: comb line counts (15 / 25 / 27 / 47 lines; 7 / 16 / 47 vs RF power; > 45 lines at 20 / 30 GHz and
  1520-1610 nm), modulation indices (~1.05 / 2.1 / 4.2 pi), RF Vpi 3-dB tuning range 1.4 GHz (24-25.4 GHz), EO response
  period 4.6 GHz -> registry gaps below; type II / III devices (only comb line counts); simulated 87 lines at 36 dBm;
  Fig. 2(b) simulated Delta n_eff 0.01 and branch-width axes; Supplementary S1-S3 (not in the cached text); total
  waveguide loss 2.8 dB and crossing total 0.28 dB (arithmetic on the per-unit values, notes only); multiplexers < 1 dB
  in the budget (note).
- Fab / facility: fab `org_city_university_of_hong_kong` ("we design and fabricate", all authors CityU incl. its
  Dongguan / Shenzhen institutes), facility `org_nanosystem_fabrication_facility` (ASML stepper "NFF, HKUST"),
  following the chen2023b / xie2024 precedent. Wafer NANOLN in notes.

## lit:doerr2009a (Diplexer with integrated filters and Ge PD using Gamma-X / Gamma-M grating directions; 4 components / 20 metrics)

Text layer drops the math symbols; values read from the page renders (p.1-3).
- `2d_gc` (fiber_chip_coupler.grating): 5 dB at 1577 nm (Gamma-X, TE) and 5.5 dB at 1270 nm (Gamma-M), both
  `author_estimate` loss breakdowns; facet-to-grating fiber-to-fiber about 14 dB at about 1577 nm (measured); design
  fiber angle 8.7 deg; lattice constant 570 nm of the tested device (derived from 0.57 um); 20 periods; hole diameter
  285 nm (derived, radius a/4); etch 90 nm; Si 220 nm.
- `mzi_filter` (wdm.cascaded_mzi): 3.0 dB at 1270 nm (`author_estimate`, rough breakdown).
- `ge_pd` (photodetector.ge_waveguide): dark current about 100 nA at -1 V, bandwidth about 5 GHz (50 ohm, criterion not
  stated), fiber-referred net responsivity about 0.1 A/W at 1270 nm, 3.0 Gb/s polarization-scrambled reception (1.3 dB
  penalty at 1e-9), Ge 8 x 100 x 0.5 um.
- `diplexer` (wdm.other): isolation about 20 dB (crosstalk_db, Fig. 6), chip 0.8 x 2.1 mm (footprint derived),
  typical waveguide width 1.6 um (derived).
- Not entered: 10 dB receive-path excess loss and the 1.5 dB PD share (rough estimates; notes); 8 dB lensed-fiber
  mismatch and 1 dB Fresnel (setup-side terms); about 3 dB responsivity drop at the minimum-PDL fiber position (not a
  PDL value); MZI null 1577 / peak 1270 nm (design statement); design a = 0.59 um (note); n_s = 2.9 effective index
  used in the design equations (design input).
- Fab: empty, "fabricated on an 8-inch wafer at a commercial foundry" names no foundry (authors Bell Laboratories,
  Alcatel-Lucent).

## lit:popovic2007 (Low-loss Bloch waves, Si waveguide-crossing arrays, LEOS 2007; 2 components / 7 metrics)

- `bloch_crossing_array` (crossing.other, design): 0.045 dB / crossing (abstract), 0.484 dB for 10 crossings + tapers at
  1200 nm (Fig. 1(b) label), crosstalk 35-40 dB over 1100-1300 nm and 40.13 dB at 1200 nm, pitch 2.45 um; all 2D FDTD
  (`simulated` / `design_target`).
- `mismatched_crossing_array` (crossing.other, design): 0.65 dB / crossing at 3.7 um pitch (Fig. 2(b)).
- Not entered: bandwidth > 200 nm (no crossing bandwidth parameter); Fig. 2(a) 0.04 dB per crossing of the periodic
  structure without tapers (note on the array row); comparison values of earlier crossings (refs. [4]-[11]).
- Fab: none (design only, MIT RLE).

## Judgment calls for the auditor

1. szelag2019: first-generation DFB results (Fig. 24, SMSR 50 dB, -10 to -3 dBm) left out because the value sentence
   credits ref. [26] (authors' IEDM 2017 conference paper), following the credited-conference-version precedent; the
   abstract / conclusion claim "SMSR up to 50 dB" as this paper's result. Alternative: a DFB row with these values.
2. szelag2019: second-generation DBR values kept although the sentence cites [27] (a book chapter on the DBR design);
   the citation attaches to the laser design, the Fig. 26-27 data are new to this paper.
3. szelag2019: laser subtype `laser.heterogeneous` (bonded III-V/Si precedent, 66 rows) rather than `laser.dbr`; one
   population row for 6+ DBR lasers of different cavity lengths / mirrors (per-device values not separable).
4. lin2023a: 2.7 / 2.0 dB `derived` loopback_half (halving with negligible on-chip loss assumed); the 0.7 dB entered as
   `pdl_db` because the paper calls it PDL, although it is the scrambled-vs-TE-optimized excess loss per bond.
5. lin2023a: fab UBC from the first-person bonding sentences and "in-house bonded" (borderline; the chip maker is not
   stated). RT Fig. 1 bonds entered as separate rows (different assembly, cladding unknown).
6. zhang2022j: the "simple phase modulator" DC / RF Vpi 6.20 / 7.56 V placed on a type I row as `author_estimate`
   (could be measured; not stated). RF Vpi 1.90 V placed on the quadra-pass row although the measured device (comb chip
   or MZI arm) is not named.
7. zhang2022j: on-chip loss about 4 dB scoped `de_embedded` and `author_estimate` (loss budget that "matches" the
   measured spectrum); mode-mux loss scoped `device_total` for the cascaded pair.
8. doerr2009a: a whole-PIC `wdm.other` diplexer row created to hold the about 20 dB isolation (not a property of any
   single part); PD "bandwidth" entered as `bw3db_ghz` with the criterion-not-stated note.
9. popovic2007: platform `soi` from "silica-clad, Si-core waveguide" (stack stated; no substrate stated); class
   `crossing.other` rather than `crossing.mmi` (the paper contrasts its multimode-focusing array with MMI crossings).

## Registry gaps (skipped value + locator + proposed definition)

- `n_comb_lines` (count; modulator / laser.comb): number of comb lines within the stated power criterion.
  zhang2022j: 47 lines at 28 dBm, 24.95 GHz (p.2, Fig. 3(b)); 15 / 25 / 27 for types I-III; 7 / 16 at 14 / 23 dBm
  (Fig. 3(c)).
- `rf_tuning_range_ghz` (GHz; modulator): drive-frequency range over which RF Vpi stays within sqrt(2) of its minimum
  (definition in condition). zhang2022j: 1.4 GHz (24-25.4 GHz, p.3, Fig. 4(d)).
- `contact_resistivity_ohm_cm2` (laser / photodetector, process test structure): specific contact resistivity of the
  ohmic contact metallization. szelag2019: Ni2P 4.3e-6, Ni 2.3e-5 ohm.cm2 on n-InP (p.6, Fig. 18). Low priority
  (process-level, test structures).
- IL change after a stress (thermal cycle, bake) for fiber_chip_coupler: lin2023a < 0.2 dB after a 5 K cycle, +1.5 dB
  per bond after a 120 C / 166 h bake (p.4). Low priority.

## Missing organizations

None needed: all fab / facility orgs exist (`org_university_of_british_columbia`, `org_cea_leti`,
`org_city_university_of_hong_kong`, `org_nanosystem_fabrication_facility`). Printed names without a role here:
Almae Technologies (szelag2019 p.1, co-author affiliation), Dream Photonics (lin2023a p.6, disclosures only).
