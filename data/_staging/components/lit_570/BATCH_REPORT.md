# lit_570 batch report

Distilled 2026-12-11. Papers: wu2020d, nagai2018, chaisakul2014, mustieles1993. Totals: 19 components, 121 metric
rows, 12 attribute rows. `merge_component_staging.py data/_staging/components/lit_570 --dry-run`: +19 / +121 / +12,
0 errors (the five warnings printed concern rows already merged from other papers).

Files: `components.csv`, `component_metrics.csv`, `BATCH_REPORT.md`, plus `component_attributes.csv` for the two
chaisakul2014 modulator rows (SKILL.md hard rule 2: modulator categorical facts go in the attributes table; the merge
script treats it as an optional table).

Page-1 checks: all four cached texts are the listed papers. mustieles1993 p.1 opens with the last column of the
preceding article in the issue (Chino et al., photonic parallel memory); the letter itself starts mid-page and its
values are on p.2-3. chaisakul2014 is the typeset Nature Photonics version (journal layout, received / accepted /
published dates on p.6), not an accepted manuscript; the cached file holds no supplementary information, so nothing
from a supplement was entered.

## wu2020d (Optics Express 2020, stress-released Si3N4) - 3 components / 50 metrics

- `ring_r115` (resonator.ring, sin): TE00 / TM00 spectral averages over 1500-1620 nm (loaded Q, linewidth, finesse,
  intrinsic Q mean and std), five-die intrinsic Q range 1.48-1.88e6 (TM00, 1545-1570 nm), the two Fig. 7(a) inset fits
  (kappa_0 / kappa_e, ~300 MHz backscatter splitting), FEM FSRs of four mode families, measured FSR labels 198.6 /
  195.7 GHz, D2/2pi and beta2 for TE00 / TM00 at ~1565 nm, FEM A_eff 1.16 um2, ~10 dB chip insertion loss
  (device_total), geometry (R, width, thickness, bus width, cladding, BOX) and film RMS roughness (as deposited / after
  BOE).
- `ring_r115_opo` (frequency_converter.other, same physical ring; cross-note): threshold < 50.1 mW in the waveguide,
  pumped-mode loaded Q 9.3e5.
- `disk_r575` (resonator.disk): M1 intrinsic Q mean 4.0e6 / std 6.7e5 (175 resonances, 1548.3-1619.3 nm), finesse ~800,
  FSR ~40 GHz, D2/2pi ~0.6 MHz, geometry, roughness.
- Not entered: 345 um microdisk OPO (p.13, Fig. 11) - the sentence credits it to the authors' GFP 2019 conference paper
  (ref. [33]); values and figures assigned to the authors' earlier paper are removed. Film stress 1125 +/- 215 vs
  944 +/- 103 MPa, crack penetration statistics, 4725 mm2 crack-free area (process results, no registry key). OPO
  sideband offset 15 FSRs (~23.6 nm) and the authors' ~23 nm estimate (no key). Disk "no OPO under ~23 dBm" (a bound
  on a frequency-converter row for a device that did not oscillate; kept in notes). Disk loaded / external Q (plotted
  only, Fig. 10(b)). Film refractive index 1.98 at 1550 nm (refractive_index is not open to resonator classes; kept in
  core_material). ~400 nm lithography-limited coupling gap (not stated as this device's gap). Table 1 values of other
  processes (comparison table).
- Judgment calls: intrinsic / external Q and kappa values `author_estimate` because the fits adopt under-coupling by
  assumption (p.9, D403). Linewidth and finesse `derived` (printed as the conversion of the loaded Q / FSR / kappa).
  beta2 `derived` (paper's formula from its measured D2). OPO threshold `author_estimate` (in-waveguide power, method
  of obtaining it not stated). Inset i is on the TM trace near 1580.4 nm and inset ii on the TE trace near 1543.5 nm
  (box positions in Fig. 7(a)); wavelengths converted from the inset frequency axes. Measured FSR labels: mode family
  not labelled; nearest FEM family noted.
- Orgs: fab HKUST + Nanosystem Fabrication Facility (first-person fabrication, both authors HKUST, acknowledgment
  thanks NFF for device fabrication, p.14); facility NFF. No missing orgs.

## nagai2018 (Optics Express 2018, lateral adiabatic-coupler MEMS switch) - 3 components / 32 metrics

- `adiabatic_switch_1x2` (switch_fabric.mems, test cell without crossing): port extinctions 35.6 / 16.7 dB, port
  isolation ~16.7 dB at 109 nm gap and > 10 dB over 1522-1630 nm (crosstalk_db), insertion loss < 1 dB and ~0.4 dB
  mean (author_estimate, de_embedded via the OFF-state through path), 44.5 dB fiber-to-fiber OFF-state through path,
  rise / fall 36.7 / 21.4 us with UV and > 300 / > 150 us without, mechanical resonance 162.33 kHz measured and 198 kHz
  calculated, gaps (500 design, 533 SEM, 109 ON-state), widths (design and SEM), Si 250 nm, BOX 3 um, coupler length
  50 um, cell footprint.
- `matrix_8x8` (switch_fabric.mems): 8 inputs / 8 outputs, ~0.52 dB per passed cell (author_estimate, slope of the
  Fig. 10 fit), drop-port extinction range ~6-31 dB read off Fig. 10, 1 mm2 footprint.
- `cleaved_facet` (fiber_chip_coupler.edge): 15-30 dB per-port fibre coupling loss (author_estimate, origin not stated).
- Not entered: elliptical crossing < 0.1 dB (cited, ref. [23]); FDTD drop-port curves (Figs. 2-3, plotted only);
  actuator force / spring constant / mass / displacement and the 18.0 V switching voltage (no key; pull_in_voltage_v is
  explicitly not a drive voltage); bend radii 10 / 100 um (min_bend_radius_um not open to switch_fabric); 1e9-cycle
  durability (registry gap below); the rough single-cell total (0.52 + 0.4 dB, sum not printed); intercept 21.2 dB.
- Judgment calls: tapered-waveguide widths from the body and Fig. 1(e) (360 -> 440 nm); the abstract prints 400 ->
  500 nm (conflict noted on the row). ON-state gap 109 nm `derived` (= 533 nm SEM initial gap - 424 nm displacement at
  18.0 V). Matrix test wavelength not printed: 1550 nm `wavelength_inferred` from the single-switch tests. Fall-time
  definition taken from the rise-time sentence (noted).
- Orgs: acknowledgment "The fabrications were carried out in MNC of Tohoku University" (p.11). Mapped to
  `org_smart_system_super_integration_research_center_tohoku_university` (its ROR record lists the aliases
  "Micro/Nano-Machining Research and Education Center" and "MNC", parent Tohoku University) as fab and facility, plus
  `org_tohoku_university` as fab (both authors there). Alias gap: the printed string "MNC of Tohoku University" (and the
  bare abbreviation "MNC") is not in `org_aliases.csv`; proposed alias row to the same org.

## chaisakul2014 (Nature Photonics 2014, Ge/SiGe MQW interconnect on bulk Si) - 5 components / 23 metrics / 12 attributes

- `sige_rib_wg` (waveguide_platform.straight, platform other): cut-back loss < 5 dB/cm above 1410 nm and < 2 dB/cm
  above 1440 nm (TE), simulated n_eff 4.11, rib geometry.
- `mqw_pd_standalone` (photodetector.ge_waveguide) and `mqw_eam_standalone` (modulator.eam): the same stand-alone
  4 x 100 um diode in two classes (cross-noted). PD: responsivity 0.3-0.6 A/W, 4 GHz at -5 V / 1540 nm, 200 fF
  (author_estimate). EAM: static ER 3.5-4 dB and 2-3 dB loss over 1430-1450 nm (0-3 V), 6.3 GHz at -5 V / 1540 nm
  (eo_s21), 200 fF.
- `mqw_eam_integrated` (modulator.eam): insertion loss < 5 dB incl. in/out coupling and MQW background absorption
  (author_estimate, from the modulator / detector photocurrent ratio of about three).
- `mqw_pd_integrated` (photodetector.ge_waveguide): dark current 10 nA at -1 V.
- Attributes (both EAM rows): eo_material germanium_silicon_eam, eo_effect qcse, integration epitaxial_on_silicon,
  temperature_class room, substrate, electrode_metal Al. electrode_type and drive not stated (left out).
- Not entered: integrated-link photocurrent modulation 5 / 10 uA for 1 V / 3 V swings (no key; no ER printed for the
  integrated modulator; deriving one from Fig. 5(c) would be my arithmetic); 1540 nm modulation at -5 V (figure only,
  no printed number); exciton peak 0.888 eV, shot noise 2.5 pA/Hz^0.5 (no key); Fabry-Perot fringe period ~5 nm;
  Si0.1Ge0.9 absorption (cited, ref. 32); Schaevitz 5 dB / 3 dB figures (cited); dark currents of the ten Fig. 5(a)
  devices (curves only); propagation-loss curve points of Fig. 3(b) beyond the two printed bounds; XRD compositions.
- Judgment calls: responsivity printed with no wavelength; placed at the stated 1430-1450 nm operating window with
  `wavelength_inferred` (the biased Fig. 4(a) traces read ~0.3-0.6 A/W there), ref_plane unspecified (power reference
  not stated; the 0 V trace exceeds 1.1 A/W near 1380 nm, so it is not a fiber-referred value). The 2-3 dB EAM loss
  scope / method `unspecified` (reference level not stated). Integrated IL `author_estimate` with method `indirect`
  (rests on equal photocurrent conversion in the two devices). Effective index placed in the E band (inferred). The
  "50 V" and "21 V" / "25 V" in the text layer are 50 ohm, -1 V, -5 V on the page render (p.5-6). Epitaxy at L-NESS
  (Politecnico di Milano, Como) treated as grown film (note), not fab.
- Orgs: fab `org_institut_delectronique_fondamentale` (author contributions: first author designed and fabricated the
  devices; IEF affiliation). Missing facility org: "nano-center CTU-IEF-Minerve" (p.7 Acknowledgements, "The
  fabrication of the device was performed at the nano-center CTU-IEF-Minerve"; facility role; same string already
  reported for sarmientomerenguel2015). "French RENATECH network" (p.7, "partly supported by") not entered (support,
  as in the sarmientomerenguel2015 precedent).

## mustieles1993 (IEEE PTL 1993, theoretical S-bend profile) - 8 components / 16 metrics

- Eight `row_kind: design` waveguide_platform.bend rows: four S-bend profiles (optimal = analytic and numeric, cos(x),
  double circular arc, x - sin(x)) for each of the two LiNbO3 waveguides of Table I (C1 8.64 / C2 0.105 mm-1, L 4 mm;
  C1 10.83 / C2 0.231 mm-1, L 3 mm; h 0.1 mm). Per row: whole-S-bend pure bending loss (`simulated`, per_component,
  excludes transition loss, band unspecified) and length.
- Not entered: Fig. 3 accumulated loss and Fig. 5 iteration curves (plots in Np of the same totals); the validity
  bound of Eq. (3); experimental verification of profile III (cited, ref. [5]).
- Judgment calls: platform empty (only "LiNbO3 waveguides"; formation method and wavelength not stated, platform
  never defaulted); C1 / C2 and the 0.1 mm lateral offset in core_material / condition (no registry keys). Values
  `simulated` (model calculation) although the loss-model constants are inputs of unstated origin (noted on the rows).
- Orgs: none (theory; authors at Telefonica Investigacion y Desarrollo).

## Registry gaps

1. Switch cycle endurance: nagai2018 matrix, "no obvious changes of the output intensity after switching 1 billion
   cycles at a frequency of 2.5 kHz" (p.10). `endurance_cycles` is open only to phase_shifter; proposal: add
   switch_fabric (value 1e9, qualifier ge, degradation criterion and rate in condition).
2. MEMS switch drive voltage: nagai2018 switch-on at 18.0 V (gap 109 nm) and contact at 18.6 V (p.7). Proposal
   `drive_voltage_v` for switch_fabric / phase_shifter: actuation voltage for the stated switch state.
3. S-bend lateral offset: mustieles1993 h = 0.1 mm (Table I). Proposal `lateral_offset_um` for waveguide_platform
   (S-bend / offset displacement between input and output axes).
4. Film refractive index on resonator rows: wu2020d n ~1.98 at 1550 nm (ellipsometry, p.3). Proposal: open
   `refractive_index` to resonator (material index of a named film of the component).
5. OPO sideband offset: wu2020d 15 FSRs / ~23.6 nm from the pump (p.11). Proposal `sideband_offset_nm` for
   frequency_converter (offset of the first oscillating signal / idler pair from the pump).
