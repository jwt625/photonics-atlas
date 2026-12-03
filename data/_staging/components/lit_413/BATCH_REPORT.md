---
batch: lit_413
papers: lit:burla2013, lit:liu2012a, lit:azzini2012, lit:ong2013
date: 2026-12-02
result: 10 components, 52 metric rows; merge_component_staging.py --dry-run 0 errors
---

# lit_413 batch report

Page-1 titles of all four cached texts match their source rows. No garbled flags; values in two-column ong2013 were
checked against the page render (p.3, Table I, Figs. 3-4); burla2013 Fig. 7 / Fig. 8 read from the page renders.

## lit:burla2013 (review + one own experiment): 2 components / 13 metrics

- `cmp_lit_burla2013_dps_wbg` (reflector.bragg, soi_strip, 10 metrics): notch depth 2.3 dB at 194.496 THz (21.1 C),
  fiber-to-fiber reflection loss ~23 dB, simulated reflection loss < 0.01 dB (3 dB/cm assumed), RF group delay
  25.7 ps at 1535.94 nm (relative to the 0 ps trace at 1536.33 nm), geometry (500 x 220 nm, 100 nm corrugation,
  325 nm period, 400 periods derived, ~130 um).
- `cmp_lit_burla2013_strip_wg` (waveguide_platform.straight, 3 metrics): 2-4 dB/cm, `author_estimate` (origin not
  stated), width / thickness.
- Fab: org_imec + org_cmc_microsystems + org_epixfab (p.17 "fabricated ... at the IMEC foundry"; p.28 "CMC
  Microsystems for enabling the fabrication of the silicon chips via ePIXfab"; D398 / D83d). No facility.
- Not entered: everything in Secs. 2-4, 6 and Table 1 other rows (other works, rule 3; the CDC / AR-CDC values of
  Sec. 6 are the co-authors' earlier papers, D259); in-band ripple < 2.5 dB and delay-dependent loss variation
  within 2.5 dB (no ripple parameter on reflector); ~300 deg over 80 GHz phase transition; 25 ps from the optical
  phase slope (the RF-measured 25.7 ps is entered); Fig. 7 labels 193.619 / 195.407 THz and 877 / 911 GHz (spacings
  from the notch to sharp dips near the band edges, not defined in the text; no reflection-band width entered);
  thermal tuning 9.44 GHz/C and > 500 GHz over 1-55 C (p.24): the sentence cites the authors' ref. [116] (D80i /
  D259), reflector has no thermal-drift parameter, and the Fig. 18 fit (195.0-195.5 THz) does not match the Fig. 7
  notch at 194.496 THz at 21.1 C; layout 1.1 mm x 44 um (whole circuit); Fig. 11 / 12 simulated sweeps (no numbers);
  Y-branch "minimum of 6 dB" (theoretical, Sec. 6).
- Judgment calls: (1) class reflector.bragg (characterized in reflection) vs resonator.bragg (phase-shifted Bragg
  precedents li2024 / wang2013 / shi2013 are transmission resonators); (2) the 2.3 dB is entered once as
  `extinction_db` (notch depth) although p.16 also calls it the "optical insertion loss in band"; (3) notch
  wavelength 1541.39 nm converted from 194.496 THz; (4) platform soi_strip from the text and Fig. 8, while the
  Fig. 9(c) caption says "rib waveguide"; (5) the RF experiment carrier (1535.94-1536.33 nm) is ~5 nm from the
  Fig. 7 notch, chip temperature for the RF run not stated (noted, not resolved).

## lit:liu2012a (2D simulation only): 2 components / 4 metrics

- `cmp_lit_liu2012a_phc_mode_converter` (mode_converter.converter, design): peak A -> D efficiency > 99 %,
  crosstalk / reflection < -45 dB.
- `cmp_lit_liu2012a_phc_optical_diode` (mode_converter.other, design): peak A -> D efficiency > 97 %, remaining
  conversions < -35 dB.
- Platform empty (idealized 2D Si rods eps 12 in air; D422 / D423, notomi2008 precedent). Fab / facility: none
  (no fabrication).
- Not entered: 0.176 % relative width at the 90 % efficiency threshold = 2.73 nm at 1.55 um (no criterion-bandwidth
  parameter); reflection < -45 dB as its own row (back_reflection_db not allowed on mode_converter; kept in the
  crosstalk condition); diode C -> C reflection > 97 % (no reflection-efficiency parameter on mode_converter);
  footprints in lattice units (4 x 10 cells; "2 wavelengths"); unoptimized candidate (Fig. 5(a)/6(a), no numbers).
- Judgment calls: (1) wavelength 1550 nm with `wavelength_inferred` true on all four rows: the design is in
  normalized frequency (0.4025 x 2 pi c / a) and the paper uses 1.55 um only to convert the bandwidth; (2)
  optical diode kept in mode_converter (reciprocal; kittlaus2018 / D513), not nonreciprocal; (3) whether pure 2D
  idealized designs should be rows at all (D411 scope is chip-scale parts; these are design rows with no stack).

## lit:azzini2012: 2 components / 13 metrics

- `cmp_lit_azzini2012_ring_r5um` (resonator.ring, soi_strip, 9 metrics): Q ~7900 (unqualified -> q_loaded, span
  1523-1558.35 nm), FSR ~20 nm, R 5 um, 125 nm gap, 500 x 220 nm ring and bus, 2 um BOX, footprint ~80 um2.
- `cmp_lit_azzini2012_ssc_polymer` (fiber_chip_coupler.edge, polymer, 4 metrics): chip total ~7 dB (device_total,
  measured), 3.5 dB per side (loopback_half, derived from "equally distributed"), 20 nm tip, 300 um taper.
- Fab empty: passive fabrication sentence, no org (D80b); authors at three universities. No facility acknowledged.
- Not entered: pair generation rate 0.2 MHz, CAR 250 / 280, coincidence rate (pair metrics, D250); field
  enhancement ~10^5 and vg 1.2e8 m/s (model); gamma 190 /W/m (from stimulated FWM in refs. [26, 27], one being the
  authors' own paper, D259); doublet 1523 / 1523.3 nm splitting (rounded positions; clemmen2009 precedent);
  polymer waveguide 1.5 x 2.0 um2 (width vs thickness not stated); setup filter / detection losses.
- Judgment calls: (1) Q not tied to one resonance: entered over the 1523-1558.35 nm span; (2) the 7 dB chip total
  as device_total (lens input, lensed-fiber output; on- or off-resonance not stated) and the halved 3.5 dB as
  loopback_half; (3) platform soi_strip (deep-etched 500 x 220 nm wire).

## lit:ong2013: 4 components / 22 metrics

- `cmp_lit_ong2013_5ring_filter` (wdm.mrr, soi_rib, 14 metrics): drop IL 1.4 dB near 1550 nm (de_embedded,
  couplers removed by test-site calibration), band-center IL std 0.96 dB over 11 passbands (1530-1610 nm), GDR < 3 ps
  over 125 GHz, FSR 7.3 nm, contrast 50 dB (crosstalk_db), heater tuning 10.0 pm/mW and ~0.40 nm range (derived from
  1.25 GHz/mW and ~50 GHz at 1550 nm), R 10 um, Lc 10 um, gaps 210 / 320 nm, heater 0.5 um x 70 nm, ~2 um offset.
- `cmp_lit_ong2013_10ring_cascade` (wdm.mrr, 3 metrics): contrast 100 dB (vs the smoothed floor), GDR < 5 ps over
  75 GHz, 3-dB bandwidth tunable 11.6-125 GHz.
- `cmp_lit_ong2013_rib_wg` (waveguide_platform.straight, 4 metrics): ~2 dB/cm (`author_estimate`, design value also
  used in the model), 0.55 x 0.22 um, 70 nm slab.
- `cmp_lit_ong2013_edge_coupler` (fiber_chip_coupler.edge, soi, 1 metric): 4.3 dB per coupler, mean over the
  wavelengths of interest, from calibration on separate test sites (measured, quote "estimated").
- Fab org_astar_ime on all four rows ("fabricated ... at the Institute of Microelectronics (Singapore)", p.1; IME
  staff thanked for help with fabrication, p.4). process_name empty (no named process). No facility.
- Not entered: 90 dB contrast vs the raw instrument floor (100 dB entered; both in notes); roll-off 119 dB/nm
  (visual guide); IL ripple < 3 dB over 100 GHz (text) vs 125 GHz (Fig. 3(c) caption): no ripple parameter, conflict
  noted; edge-to-edge passband width 1.69-2.39 nm (level undefined); |kappa| 0.366-0.464 (field coupling, model);
  0.28 dB per element and 0.9 THz FSR (Table I restatements); heater resistance 20 kOhm mean, std 4.3 kOhm
  (heater_resistance_ohm not allowed on wdm); > 100 GHz whole-chip TEC tuning; 9 dB chip-to-chip interconnection
  loss; Table I rows of other works.
- Judgment calls: (1) passband-to-stopband contrast as `crosstalk_db` (dong2010c precedent) rather than
  `extinction_db`; (2) one row per configuration: single 5-ring stage and the two-chip 10-ring cascade; (3)
  bandwidth as `bw_3db_ghz` because the Fig. 4(b) caption equates the 3-dB bandwidth with FWHM; (4) GHz -> pm
  conversions at 1550 nm (derived); (5) heater offset entered although the reference (edge or centre) is not stated.

## Missing fab / facility orgs

None: org_imec, org_cmc_microsystems, org_epixfab and org_astar_ime exist in the registry.

## Registry gaps (skipped value + locator + proposed definition)

1. In-band amplitude ripple on reflector / wdm: burla2013 < 2.5 dB over the reflection band (p.17, Fig. 7);
   ong2013 < 3 dB over 100 GHz (p.2 Sec. III-B). Proposed `il_ripple_db`: peak-to-peak insertion-loss ripple within
   the stated band (band in condition). Same gap as jeong2013 (0.4 dB in-band ripple).
2. Criterion bandwidth on mode_converter: liu2012a 2.73 nm at the 90 % conversion-efficiency threshold (p.5
   Sec. 2.3). Proposed `criterion_bw_nm` (open candidate since D539): full width where the primary metric stays above
   the stated criterion (criterion in condition).
3. back_reflection_db on mode_converter (open candidate): liu2012a reflection < -45 dB (p.5).
4. heater_resistance_ohm on wdm: ong2013 20 kOhm mean, std 4.3 kOhm (p.1 Sec. II).
5. Thermal drift in frequency units (GHz/K) or thermal_drift_pm_per_k on reflector: burla2013 9.44 GHz/C (p.24,
   Fig. 18; also blocked by the ref. [116] citation).
