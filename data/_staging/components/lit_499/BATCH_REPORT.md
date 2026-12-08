# lit_499 batch report

Papers: lit:bahadori2017, lit:hughes2018a, lit:saeedi2015, lit:daldosso2004a, lit:chiles2018. verified_on 2026-12-07.
Totals: 18 components, 74 metric rows, 0 attribute rows. `merge_component_staging.py lit_499 --dry-run`: 0 errors
(warnings: 2 on cmp_lit_daldosso2004a_g3_channel, Table II TE1 / TM1 rows share value and wavelength with TE0 / TM0 and
differ only in `mode`; 3 others belong to merged rows of other papers).

Page-1 titles match the source rows for all five. bahadori2017 (JLT 36(3) 2018), saeedi2015 (JLT 34(12) 2016, invited)
and daldosso2004a (JLT 22(7) 2004; the source title's inline markup is "Si3N4") are IEEE copies with the institutional
stamp line (ignored). hughes2018a (arXiv 1805.09943 v1, Optica 5, 864) and chiles2018 (arXiv 1802.01006 v1, Optics
Letters 43, 1527) are arXiv preprints of the listed journal papers, kept with a note on the component rows; journal
versions not read. No correction / erratum. Tables and figure values were read from the page renders where the text
layer was fragmented (daldosso2004a Tables I-II are images: values from page_06.png).

## lit:chiles2018 (5 components / 23 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_chiles2018_ring_r180_w2p3 | resonator.ring | total Q 1.6e6 at 1552 nm (best), > 1.2e6 over 1510-1600 nm, loss <= 0.31 dB/cm (author_estimate, from Q with assumed ng 2.06), R 180 um, width 2300 nm, gap 2000 nm, film 920 nm, etch 430 nm, BOX ~3 um |
| cmp_lit_chiles2018_sind_wg_nd_band | waveguide_platform.straight | 5.2 dB/cm cutback peak at 2040 nm; film index 1.98 at 1548 nm |
| cmp_lit_chiles2018_edge_taper | fiber_chip_coupler.edge | 62 % end-to-end (device_total, typical), <= 1.0 dB per facet (loopback_half, derived), ~2 dB per facet with lensed fibers (C band inferred) |
| cmp_lit_chiles2018_ring_r23_w1p5 | resonator.ring | total Q 5.6e5 at 1558 nm, FSR ~1000 GHz (author_estimate), R 23 um, width 1500 nm, gap 750 nm, pulley ~15 um, bus 700 nm, film 860 nm |
| cmp_lit_chiles2018_comb_r23_w1p5 | laser.comb | comb span 550 nm (1350-1900 nm, derived; 440 mW on-chip pump) |

Fab `org_national_institute_of_standards_and_technology` (first-person fabrication, all authors at NIST Boulder, two
divisions), facility `org_boulder_microfabrication_facility` ("The fabrication work was performed at the Boulder
Microfabrication Facility at NIST", p.2); same construction as the merged chiles2017 rows. No process_name (none
printed).

Not entered:
- Parametric oscillation threshold "as low as 40 mW" (p.3): not tied to a named ring (several widths / gaps tested);
  in the comb row notes.
- 900-nm comb bandwidth / 1200-2100 nm (p.1 abstract, p.4): not tied to a named ring in the text (Fig. 2(f), 2.1 um
  width, appears to span it); comb spectra of the 1.6 / 2.1 um rings (Fig. 2(e)-(f)) have no printed values, so those
  rings are not rows.
- Soliton steps about 20 ns (Fig. 2(d)): no parameter; stable solitons not confirmed.
- Supercontinuum waveguides (widths 1.1-5.1 um, ~3.9-4 mm; folded W 2.6 um, 17.8 mm, bend radius 160 um; dispersive
  wave at 950 nm at 15 mW / 150 pJ): no performance parameter (comb_span_nm excludes supercontinua), so no rows. Fig.
  3(c) caption says 3.1 um wide, text says 2.6 um (conflict, not used).
- Film stress 191 MPa (568 nm film), 1.05 um crack-free film, ~2 % residual hydrogen: material facts, no parameter.
- Fig. 1(c) per-wavelength Q / loss points: only the printed bounds entered; peak-Q loss value is not printed.
- 0.47 dB/cm, n = 1.87 SiN:D of ref. [20] and the 2.5 dB/cm PECVD SiN:H of ref. [10]: cited (other groups).

Judgment calls:
1. Fig. 1(b) peak (1.6e6 at 1552 nm) and the Fig. 1(c) spectrum taken as the same resonator (W 2.3 um, gap 2 um):
   Fig. 1(c) peaks at 1.6e6 near 1552 nm. The paper calls the Q "weakly loaded total" -> q_loaded.
2. Loss from Q: author_estimate (simulated group index, total Q) per the merged brunetta2026 / evans2015 precedent.
3. N-D band cutback (Fig. 1(d)): the run is ambiguous (text in the first-run section, 3.9 mm length matching the
   second-run supercontinuum chips), so a separate waveguide row with "cross-section not stated". The film index
   1.98 +/- 0.01 is placed on that row (method not restated for SiN:D films; prism coupling named for the SiH4 trials).
   An auditor may prefer to drop the index row.
4. Edge coupler: the printed 1.0 +/- 0.1 dB is half of the end-to-end loss of a 4.6 mm waveguide (propagation not
   removed): scope loopback_half, qualifier le ("maximum"), derived. The ~2 dB lensed-fiber value is on the same row
   (same run, inverse tapers on every path), measured per a direct per-facet statement.
5. Comb as laser.comb (one physical ring in two classes, cross-noted); FSR "1 THz" is printed as the family property,
   entered once on the resonator row as author_estimate, not as a comb line spacing.

Missing orgs: none (NIST and the Boulder Microfabrication Facility are in the registry).

## lit:daldosso2004a (7 components / 37 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_daldosso2004a_g1_rib | waveguide_platform.straight | 2 dB/cm cutback, 1.8 dB/cm top-view (780 nm inferred); core 200 nm, BPSG 2 um |
| cmp_lit_daldosso2004a_g3_channel | waveguide_platform.straight | 0.2 cutback, 0.1 top-view (780 nm, Fig. 10); Table II at 632.8 nm TE0 0.2 / TM0 0.3 / TE1 0.2 / TM1 0.3 / TE10 0.8 / TM10 1.2 / TE14 1.0 / TM14 1.3 dB/cm; core, BPSG, TEOS 0.52 um |
| cmp_lit_daldosso2004a_g4_channel | waveguide_platform.straight | 0.3 cutback, 0.2 top-view; core, BPSG, TEOS |
| cmp_lit_daldosso2004a_g5_strip_bhf | waveguide_platform.straight | 2.5 cutback; edge angle ~45 deg (SEM); core, BPSG, TEOS |
| cmp_lit_daldosso2004a_g6_strip_plasma | waveguide_platform.straight | 1.5 cutback (780 nm, Fig. 9), 1.4 top-view; edge angle ~80 deg (SEM); core, BPSG, TEOS |
| cmp_lit_daldosso2004a_slab_symmetric | waveguide_platform.other | 1.4 dB/cm (method not stated, 780 nm inferred); core 200 nm |
| cmp_lit_daldosso2004a_slab_asymmetric | waveguide_platform.other | 2.0 dB/cm (same); core 200 nm |

All +/- values in notes. Top-view rows `method: direct`, `statistic: mean` ("The average of multiple measurements on
several waveguides are reported"). Platform `sin` (multimode ~10 um channels at 780 / 632.8 nm).

Not entered:
- Simulated mode properties (FIMMWAVE, 780 nm): TE0 effective index 1.723 (rib) / 1.755 (channel, strip-loaded),
  filling factors 75 / 72 / 58-60 %, guided-mode counts (40 / 47 / 23), slab filling factors: nominal-geometry values
  shared by sample pairs; not placed on one sample row.
- n = 2.010 (Si3N4) and 1.454 (SiO2) used in the simulation: cited (ref. [20], Palik).
- Etch rates (390 / 250 / 150 nm/min), over-etch depths (about 200 nm, about 50 nm SiO2), G6 30 +/- 10 nm Si3N4
  removal: process facts, kept in core_material text (G6 removal is not the strip etch depth).
- Width: "about 10 um" (p.2, p.3) vs mask lines "18 um wide" (p.2): conflict, no width row; noted on each row.
- State-of-the-art values 0.1 / 0.3 / 0.6 dB/cm at 632.8 nm (p.6): cited.

Judgment calls:
1. Table I prints no wavelength; the loss section uses the 780 nm laser diode (p.4) and Figs. 9-10 state 780 nm for
   the G6 cutback and G3 top-view values: those two rows 780 nm stated, the other Table I rows wavelength_inferred.
2. Planar slab losses entered as waveguide_platform.other (merged chiles2017 / evans2015 slab-film precedent);
   wavelength inferred 780 nm; method unspecified.
3. Fab empty on all rows: "fabricated ... within a CMOS fabrication pilot line" (pilot line not named); the
   first-person process account comes from authors at the University of Trento (Physics) and ITC-IRST (Microsystem
   Division), so no single fab org. If the coordinator reads the pilot line as ITC-IRST's, that org must be added (see
   missing orgs).

Missing orgs (for the org round, if a ruling places the fab): "Microsystem Division, ITC-IRST (Istituto Trentino di
Cultura - Istituto per la Ricerca Scientifica e Tecnologica)", p.1 affiliation footnote; candidate fab role (pilot line
not named in the text). No ITC-IRST row in organizations.csv / org_aliases.csv (checked); the name stays as printed.

## lit:bahadori2017 (4 components / 10 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_bahadori2017_allpass_ring | resonator.ring | resonance 1540.2 nm; thermal drift 73 pm/K (author_estimate, model) |
| cmp_lit_bahadori2017_allpass_heater | phase_shifter.thermo_optic | 1000 pm/mW (derived from 1 nm/mW), R_linear 850 ohm (derived, model fit), 3-dB thermal bandwidth 50 kHz (measured) |
| cmp_lit_bahadori2017_adddrop_ring | resonator.ring | thermal drift 67 pm/K (temperature chamber, derived from 0.067 nm/K), 72.9 pm/K (author_estimate, model) |
| cmp_lit_bahadori2017_adddrop_heater | phase_shifter.thermo_optic | 266 pm/mW (derived from 0.266 nm/mW), R_linear 161 ohm (derived), 3-dB thermal bandwidth ~350 kHz (measured) |

Ring + heater split follows the merged atabaki2010 precedent (heater row = phase_shifter.thermo_optic with
bw3db_khz / heater_resistance_ohm / tuning efficiency; ring row = resonator.ring). Rings are test devices, not WDM
channel filters -> resonator.ring.

Not entered:
- Device 2 resonance 1545.8 nm and optical 3-dB bandwidth about 0.7 nm (p.9): printed with ref. [35] (the authors'
  own Opt. Express 2017 control-plane paper), cited.
- Device 2 1-dB thermal bandwidth about 40 kHz: no 1-dB parameter for phase shifters (registry gap below).
- Model / fit parameters: Kv (0.2, 0.6 V^-2), alpha_H (1.7e-3, 6.6e-3 /K), f0 / nu (30 kHz / 2.223; 723.122 kHz /
  203), dneff/dT 2.1e-4 /K and the 450 x 220 nm strip neff / ng 2.35 / 4.39 (calculated, generic waveguide, no device).
- COMSOL heater model (5 um x 0.2 um heater 1 um above the waveguide, 132 kHz): simulation of a generic structure,
  not a component.
- PWM results: max ripple at 65 % duty (model + normalized data), branches merging at about 4 MHz, 1.8 nm measured vs
  2.3 nm predicted shift at 2 Vpp / 50 % duty, 3.8 us delay at 60 kHz: no matching parameter.
- Appendix V fits to Atabaki et al. (132 / 284.5 kHz) and Harris et al. (130 / 500 kHz): cited data.
- Appendix VII design bounds (Y0 < 4.46 um, d < 1.2 um, 0.67 nm/mW for 30 mW per FSR): design analysis.

Judgment calls:
1. Fab empty on Device 1: "designed by Analog Photonics as part of the AIM Photonics PDK and tested on a multi-project
   wafer run" names the designer and the PDK but not the run's fabricator; process_name "AIM Photonics PDK
   (multi-project wafer run)". If the coordinator reads the AIM PDK MPW sentence as naming AIM Photonics for
   fabrication, set `org_aim_photonics` on both Device 1 rows.
2. 3-dB thermal bandwidths `measured`: the 50 kHz is the measured 3-dB point (the model is fitted to the measured
   3-dB and 7-dB bandwidths inside the 5-150 kHz sweep; printed "estimated"); 350 kHz is printed as measured.
3. R_linear values `derived` (model-parameter extraction from the V-I curve, the 850 ohm from two points).
4. Platform `soi` on all four rows with a note: the paper states silicon rings in a silicon photonics platform and
   models a Si strip on BOX (Fig. 1(a)); test-device cross-sections are not stated. An auditor may empty it.
5. Thermal drift: both the measured (temperature chamber) and the model values of Device 2 entered as separate rows
   with different bases.

Missing orgs: none (no fab / facility named).

## lit:saeedi2015 (2 components / 4 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_saeedi2015_wg_pd | photodetector.other | capacitance < 8 fF (-0.5 to -2 V), 3-dB bandwidth > 18 GHz (50 ohm), responsivity 0.2 A/W at 1550 nm incl. GC loss (ref_plane fiber) |
| cmp_lit_saeedi2015_gc_2d | fiber_chip_coupler.grating | coupling loss 6 dB at 1550 nm (per_coupler, method unspecified) |

Not entered:
- Receiver results (sensitivity -14.9 dBm OMA at 25 Gb/s and -16.1 dBm at 21.2 Gb/s for the integrating receiver,
  -10.4 dBm at 21.2 Gb/s conventional; 170 / 171 / 226 / 260 fJ/b; current sensitivity 25 / 71 uA; 8 Gb/s crossover;
  0.0018 mm2): circuit / receiver results, not a photonic component; data_rate_gbps not set on the PD because the
  data rate is limited by the CMOS receiver, not the PD.
- Cu-pillar bond parasitics (< 25 fF, < 1 ohm, 40 um pitch): electrical interconnect, not an optical component.
- Table I comparison columns (40 / 65 / 90 nm receivers): other works.
- Simulated receiver sensitivity vs PD capacitance (Fig. 12, 135 / 115 fF crossovers): circuit simulation.
- Fig. 3 K factor assumptions (0.8 A/W, 15 % WPE, 3 dB coupling): assumed inputs.

Judgment calls:
1. Fab empty: "designed in Leti's advanced silicon photonic platform" names the platform, not a fabrication org
   (passive "fabricated" elsewhere; authors at Caltech and CEA-Leti), same reading as the merged szelag2017 rows;
   process_name "Leti advanced silicon photonic platform" as printed. If the coordinator reads the platform sentence
   as a fab statement, set `org_cea_leti` on both rows.
2. PD class `photodetector.other`: waveguide PD, absorber material not stated (not assumed Ge). Platform empty on both
   rows (stack not stated).
3. GC 6 dB scope per_coupler: the only coupler in the fiber-to-PD path, called "the coupling loss"; how it was
   isolated is not stated (method unspecified). The PD capacitance bound entered with the bias range in condition
   (bias_v empty).

Missing orgs: none.

## lit:hughes2018a (0 components / 0 metrics)

Training-method paper (time-reversal interference method for in situ backpropagation). All results are numerical: an
FDFD simulation of a 3 x 3 MZI-mesh optical interference unit (41 % total power loss and 5-10 % mode-dependent loss,
attributed by the authors to sharp bends and stair-casing of the simulation grid, p.6) and a matrix-model training
demonstration (Appendix B). No fabricated device and no component design meant as a device (the FDFD structure is a
compact toy for the gradient check), so no rows. Photonic ANN hardware values are from refs. [11, 26] (cited).

## Registry gaps

- `bw1db_khz` (phase_shifter): 1-dB thermal (small-signal) bandwidth of a heater-ring system; skipped value about
  40 kHz, bahadori2017 Device 2 (p.9 Sec. VII.B). Proposed definition: "small-signal 1-dB modulation bandwidth of a
  thermo-optic / MEMS actuator (drive and readout in condition)". Single value; low priority.
- Supercontinuum span (chiles2018 folded / straight SCG waveguides) remains without a parameter (comb_span_nm
  excludes supercontinua); no printed span value here anyway (figures only).
