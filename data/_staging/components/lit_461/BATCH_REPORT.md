# lit_461 batch report

Distilled 2026-12-05. Papers: lit:winzer2011, lit:nguyen2012, lit:engin2013, lit:prabhu2009. Totals: 7 components,
63 metric rows, 13 attribute rows. `merge_component_staging.py data/_staging/components/lit_461 --dry-run`: 0 errors
(3 pre-existing warnings on other batches' rows). Page-1 titles of all four cached texts match their source rows; none is
a correction or another paper; no garbled text flags (prabhu2009 equation symbols are dropped in the text layer, values
read from the page renders).

## lit:winzer2011 (MIMO capacities and outage probabilities in SDM optical transport)

- 0 components, 0 metrics. Theory and numerical simulation of MIMO capacity, mode-average and mode-dependent loss in
  SDM links (scaling rules, outage at 1 dB per-segment MDL). No fabricated or designed integrated component with a
  reported value; nothing entered.

## lit:nguyen2012 (compact and fast photonic crystal Si MZMs)

Components / metrics:
- `cmp_lit_nguyen2012_dual_lspcw_mzm_50um` (modulator.mzm): 15 metrics (fiber-to-fiber IL 14.8 dB, on-chip IL 9.1 dB,
  phase-section loss 5.7 dB, ng 16.5 and 28, 10 Gb/s data at the main point and over 1544.9-1557.4 nm, dynamic ER
  1.2 dB, Vpp 4.5 V, geometry: L 50 um, a 400 nm, slab 210 nm, S width 10 um, G-S gap 19 um, electrode 0.75 um);
  attributes eo_material, eo_effect, integration, drive push_pull, electrode_type lumped, modulation_format, driver.
- `cmp_lit_nguyen2012_single_lspcw_mzm_90um` (modulator.mzm): 8 metrics (on-chip IL 6.2 dB, ng ~30 author estimate,
  10 Gb/s error-free at 1565.4 nm, dynamic ER 7.3 dB, 10 Gb/s over 1560.65-1562.72 nm, 40 Gb/s, Vpp 5.3 V, L 90 um);
  attributes eo_material, eo_effect, integration, drive single_ended, modulation_format, driver.
- `cmp_lit_nguyen2012_mzm_mmi` (splitter.mmi): 1 metric (excess loss ~1.2 dB per MMI, half of the printed ~2.4 dB for two).
- `cmp_lit_nguyen2012_lspcw_s95_200um` (waveguide_platform.slow_light, test structure): 3 metrics (ng 23 +/-10 % over
  16 nm, L 200 um, hole diameter 215 nm).

Not entered and why:
- Single-LSPCW MZM 10 Gb/s drive swing: text 4.5 V (p.8 Sec. 5.2) vs Fig. 7(a) label 4.3 V (p.9); source conflict, no
  figure settles it (Fig. 9 plots only the 40 Gb/s point of this device). Both readings in the component and metric notes.
- Dual MZM 10 Gb/s operating wavelength: text 1562.4 nm (p.7) vs Fig. 5(a) caption 1561.7 nm; rows carry `band c_band`
  only. The ng = 28 row keeps 1562.4 nm because the text prints the pair together.
- 12.5 nm (dual) and 2 nm (single) optical operating bandwidths of the eyes: no modulator parameter (registry gap below).
- "Excess optical loss" 11 dB at the device output during modulation, 4.2 dB after the saturated amplifier (p.7):
  setup-dependent, not a device loss.
- Hole diameter 215 nm and lattice shift s on the modulator rows (no modulator parameter; hole diameter entered on the
  stand-alone LSPCW row); G electrode width 100 um, heater lengths 240 / 150 um, delay line 643 um with ng 4.2 (notes).
- Single MZM lattice constant / hole / slab: only "similar to" the 50 um device (p.4 Sec. 2.2); not entered.
- Stand-alone LSPCWs s = 0 and s = 80 nm: no stated value with a parameter (s = 0 transmission band ~25 nm); not rows.
- Footprint < 3000 um2 is a projection (p.6). Fig. 9 points of other works (comparison) not entered.
- Spot-size converter: no coupler value stated; the 14.8 - 9.1 = 5.7 dB facet total was not converted into a coupler
  row (the split's origin is not stated).

Missing fab / facility orgs: none. Fab empty: "fabricated by CMOS-compatible process" (p.5 Sec. 4.1), passive, no org;
all authors at Yokohama National University (registry `org_yokohama_national_university` exists) but no first-person
fabrication statement. Acknowledgment names only the JSPS FIRST program (grant).

## lit:engin2013 (photon pair generation in a Si micro-ring with reverse-bias enhancement)

Components / metrics:
- `cmp_lit_engin2013_pin_racetrack_r10um` (resonator.ring, soi_rib): 11 metrics (Q 37,500 unqualified -> q_loaded,
  on-resonance extinction 13 dB, R 10 um, 5 um straights, gap 300 nm, circumference 73 um, width 450 nm, Si 220 nm,
  etch 170 nm, slab 50 nm from the inset label, oxide 0.09 um).
- `cmp_lit_engin2013_inverse_taper_ssc` (fiber_chip_coupler.edge): 5 metrics (3 dB per facet author estimate, ~10 dB
  total device IL fiber_to_fiber, taper 300 um, tip 100 nm, end width 450 nm).

Not entered and why:
- All photon-pair figures (CAR 602 +/- 37 at 827 kHz and 0.019 mW; 123 MHz with 8 V reverse bias at 4.8 mW, CAR 37;
  Table 2 FWHM and +/-3 sigma windows; pair generation coefficients 45 kHz/mW2, 0.91 kHz/mW2, 3.1 MHz/mW2; FCA beta
  0.04 W-2; 88-fold resonance enhancement; 2.1-fold bias enhancement; CAR upper limit 830): no registry parameters
  (photon-pair metrics deferred earlier); listed in the component notes.
- Fitted coupling model parameters t = 0.128, r = 0.991, tau = 0.992 (p.5): model parameters with the authors' own
  definitions; notes only.
- Channel collection efficiencies -27 / -34 dB (p.5, p.7): whole detection chain incl. setup; not a component value.
- SSPDs, DWDM, FBGs, EDFA: setup equipment, not rows. Table 1 rows of other works: comparison, not entered.

Missing fab / facility orgs: none. Fab empty: "The silicon device is fabricated using an SOI layer structure" (p.3),
passive, no org named; authors at Bristol, Heriot-Watt, TU Delft and Toshiba (not one org). Acknowledgments name
funders only (EPSRC, ERC, NSQI centre, FP7 QUANTIP, fellowships); no facility.

## lit:prabhu2009 (ultracompact SOI microring add-drop filter)

Components / metrics:
- `cmp_lit_prabhu2009_addrop_mrr_r1p5um` (wdm.mrr, soi): 20 metrics. Measured at the 1568 nm (m = 13) resonance:
  3-dB bandwidth 210 GHz (and 1.7 nm printed in the introduction), drop loss 2.9 dB, through-port extinction 24 dB,
  FSR 52 nm (6340 GHz derived from 6.34 THz), fitted kappa1^2 9.75 % / kappa2^2 5.46 % (derived), Q_i 3100 (derived).
  Simulated design values: Q_i ~9300, kappa^2 7.65 % at 180 nm gap, bandwidth 200 GHz, drop loss 1.9 dB, extinction 14 dB.
  Geometry: R 1.5 um, width 310 +/- 5 nm and gaps 180 +/- 5 nm (SEM, measured), Si 340 nm, BOX 1 um, footprint 9 um2.

Not entered and why:
- Fitted round-trip loss 5.9 % and tau1 = 0.95, tau2 A^1/2 = 0.94 (p.3): `roundtrip_loss_db` is not allowed for `wdm`
  and the value is a fraction (notes).
- Design round-trip bending loss 2 %, coupling loss 0.85 % per junction (1.7 % both), total 3.7 %, equivalent 95 dB/cm
  (simulated; no wdm parameter); "up to 30" channels per FSR (estimate); design-curve FSR 6.35 THz.
- Values of refs. [4], [5] in the introduction (cited work).

Fab: `org_university_of_alberta` ("We fabricated", p.3 Sec. III; all authors at the University of Alberta). No facility
named (Raith 150 e-beam and ICP-RIE named as tools only). Missing orgs: none.

## Judgment calls for the auditor

1. nguyen2012 platform `soi` for the SiO2-clad Si photonic-crystal slab (the paper says Si slab buried in SiO2 and Si
   wires, never "SOI wafer"); `core_thickness_nm` 210 for the PhC slab thickness (not `slab_thickness_nm`, which is the
   rib slab).
2. nguyen2012 on-chip ILs (9.1 dB, 6.2 dB) and the 5.7 dB phase-section and ~2.4 dB MMI loss-budget terms entered as
   `author_estimate` (separation method not stated); the 14.8 dB fiber-to-fiber value as `measured`.
3. nguyen2012 MMI row created from a single loss-budget sentence, value halved to per MMI (1.2 dB, approx); port count
   unknown, so `excess_loss_db` is assumed for an MZI splitter / combiner.
4. nguyen2012 Vpp conflict (single MZM 10 Gb/s: 4.5 V text vs 4.3 V figure) left empty; dual MZM eye wavelength
   conflict (1562.4 vs 1561.7 nm) entered as band only.
5. nguyen2012 single MZM 40 Gb/s row: wavelength 1565.4 nm with `wavelength_inferred` ("similar to the 10 Gb/s case").
6. nguyen2012 `bias_v` -4.0 / -5.0 V stored as the printed VDC (the paper does not name it reverse bias, but the sign is
   printed); `electrode_gap_um` 19 from "separated by 19 um" (edge-to-edge assumed).
7. nguyen2012 stand-alone s = 95 nm LSPCW as `waveguide_platform.slow_light` test structure; band `cl_band` inferred
   from the Fig. 2(b) axis.
8. engin2013 SFWM racetrack as `resonator.ring` (precedent: other SFWM source rings), not frequency_converter;
   q_loaded wavelength 1547.5 nm read off Fig. 1(b) (`wavelength_inferred`).
9. engin2013 ~10 dB total device IL placed on the SSC row with scope `fiber_to_fiber`; circumference 73 um from the
   Table 1 "this work" row (text "~70 um").
10. prabhu2009 as `wdm.mrr` (single add-drop channel filter designed for WDM, precedent bogaerts2006); fitted kappa^2
    `derived` (model-parameter extraction); Q_i 3100 `derived` (coupling regime fixed by fitting both ports of the
    add-drop ring, near critical coupling) rather than `author_estimate`.
11. prabhu2009 extinction 24 dB (results) entered; abstract "nearly 25 dB" and introduction "as high as 25 dB" kept in notes.

## Registry gaps

- Modulator optical operating bandwidth (span over which the data result holds): nguyen2012 dual MZM 12.5 nm (p.6
  Fig. 4; p.7), single MZM 2 nm (p.9). Proposed `optical_bandwidth_nm` (modulator): wavelength span over which the
  stated data / eye result is obtained, criterion in condition.
- `hole_diameter_nm` for modulator (photonic-crystal phase shifters): nguyen2012 215 nm target (p.4 Sec. 2.1).
- Photon-pair source metrics (CAR, pair generation rate, pair generation coefficient): engin2013 p.5, p.8 Table 2
  (earlier deferred; listed for the count).
- Round-trip power loss fraction for `wdm` rings (`roundtrip_loss_db` allowed for wdm, or a % parameter): prabhu2009
  5.9 % fitted (p.3).
