# lit_395 batch report

Distilled 2026-12-02. Papers: halir2018, liow2009, doerr2009, kopp2011, wade2015. Totals: 11 components, 84 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_395 --dry-run` -> +11 / +84, 0 errors (the 2 warnings
are on merged rows of other batches). Page-1 titles match the source rows for all five papers; no erratum or wrong-paper
file. No text layer was garbled; figure values read from page renders (wade2015 Fig. 1-2, kopp2011 Fig. 5-7, doerr2009
Fig. 2-3 / 6 / Table I, liow2009 Fig. 10-13, halir2018 Tables 1-2).

## halir2018 (review): 0 components, 0 metrics

Proceedings of the IEEE review of SWG metamaterial devices. Every value is credited to cited works (Tables 1 and 2 list
only refs. [14]-[47]; text values carry references: GC efficiencies [54]-[71], edge couplers [72]-[78], filters
[79]-[88], mid-IR [90]-[93], rings [79]). Figures reproduced or adapted from cited works (Fig. 2(b) MMI of [14], Fig. 4(b)
[20], Fig. 5(a) [29], Fig. 6 [33] / [37], Fig. 7(b) [74], Fig. 8 concept of [82] incl. its simulated ~50 pm rejection
band, Fig. 9 [90], Fig. 10 [71], Fig. 11 [79]). Fig. 1 and Fig. 3 field plots are illustrative mode calculations with no
metric. Nothing entered (rule 3, D259 / D408; moody2021 precedent D890).

## wade2015: 1 component, 8 metrics

- `cmp_lit_wade2015_gc_csi_psi` (fiber_chip_coupler.grating): peak -1.2 dB / 75 % (loopback_half, derived, halving
  stated by the authors), 1-dB BW 78 nm (derived: fit of the halved spectrum), 3-dB BW 134 nm (author_estimate, D435: the
  fit's upper edge lies past the last measured point), simulated -1.1 dB, fiber angle 15 deg, period 650 nm (Fig. 1(b)
  label), target fiber MFD 5 um (specification).
- Not entered: Fig. 1(b) widths 280 / 370 / 170 / 150 / 330 nm (role of each arrow not unambiguous: c-Si vs poly-Si
  width vs offset); c-Si thickness (only "< 100 nm" generic for advanced SOI CMOS); simulated "better than -2 dB over a
  wide range" (no bounds); ~0.5 dB FP ripple; Table I rows [3] / [4] / [5] (cited).
- Wavelength: peak wavelength not printed; `o_band` inferred (design optimized near 1310 nm).

## kopp2011: 4 components, 31 metrics

- `cmp_lit_kopp2011_gc_mirror_w14` (GC with a-Si bottom mirror, bonded): per-coupler 1.6 dB / 69 % at 1540 nm (derived,
  loss_breakdown: fiber-to-fiber 4 dB minus ~1 dB waveguide from the own cutback, halved; printed value kept although
  (4 - 1) / 2 = 1.5), typical 1-dB / 3-dB BW 30 / 60 nm (derived), fiber-to-fiber 4 dB (measured), per-coupler
  polarization extinction ~18 dB as `pdl_db` (author_estimate), theoretical ~65 % (simulated), stack geometry.
- `..._w12`, `..._w10`: sibling grating widths, fiber-to-fiber peaks about 4.8 / 5.1 dB read off Fig. 5
  (extracted_from_figure, +/-0.2 dB), plus the shared stack geometry.
- `cmp_lit_kopp2011_strip_wg`: 2.6 dB/cm at 1540 nm and 2.5-3.3 dB/cm over 1500-1600 nm (cutback, measured).
- Not entered: mirror reflectivity "about 50 %" (registry gap below); a-Si mirror thickness 100 nm (no mirror-thickness
  parameter; in core_material); modelled +/-8 % sensitivity; Fig. 2 BOX-thickness sweep of a conventional mirrorless
  grating (simulated illustration); "lower than 2 dB" bound (superseded); Sec. II generic / cited statements
  (40-50 % state of the art [11], ~10 um MFD, +/-50 nm BOX tolerance [9]).

## doerr2009: 4 components, 23 metrics

- `cmp_lit_doerr2009_2d_gc`: Table I estimated 4 dB per coupler at 1544 nm (author_estimate, loss_breakdown), 3-dB BW
  54 nm of the fiber-to-PD responsivity (measured, attributed to the GCs), geometry (590 nm period, 90 nm hole etch, 0 deg
  fiber, 127 um GC spacing, 220 nm Si, 2.0 um BOX, ~2 um cladding).
- `cmp_lit_doerr2009_ge_pd`: dark current ~100 nA at -1 V, 3-dB BW ~5 GHz (50 ohm), capacitance ~480 fF (estimated),
  waveguide-to-PD ~0.75 A/W (author_estimate: origin not stated, it is the Table I "PD responsivity" term), fiber-to-PD
  ~0.05 A/W at 1544 nm from Fig. 6 (includes GC, waveguides, MMI and the 6 dB hybrid split), 8 x 100 um x 500 nm Ge.
- `cmp_lit_doerr2009_mmi_2x2`: Table I 1 dB as `excess_loss_db` per_component (author_estimate).
- `cmp_lit_doerr2009_routing_wg`: Table I waveguide propagation 1 dB, scope `device_total` (length not stated).
- Not entered: thermo-optic phase shifters (only drive voltages 2 / 4 V to set the hybrid phases, no Vpi / Ppi);
  "additional ~3 dB" for simultaneous two-polarization optimization (component note); CMRR > 10 dB (system level, D81);
  43 / 112 Gb/s PDM-QPSK BER / OSNR (receiver level); 1 dB improvement vs ref. [13] (comparison with own earlier paper).

## liow2009: 2 components, 22 metrics

- `cmp_lit_liow2009_ge_vpd` (vertical n-i-p, 8 x 100 um): ~260 nA at -1 V (p+-Si & anneal, measured), Fig. 13(a)
  25 C / ~82 C readings for the unannealed splits (2.8 / 16 uA) and the annealed split at ~82 C (5 uA), ~0.9 A/W at
  1550 nm, -1 V (VPD split not stated), geometry.
- `cmp_lit_liow2009_ge_lpd` (lateral p-i-n, 19 x 100 um): ~60 nA at -1 V (i-Si & anneal, measured), Fig. 13(b)
  readings (p / p+ unannealed 3.7 / 25 uA, p+ & anneal 1.4 / 19 uA, i-Si & anneal ~82 C 0.9 uA), ~0.6 A/W at 1550 nm,
  -1 V, geometry.
- Not entered: activation energies (Fig. 12; no parameter), Fig. 14 contour, Fig. 15-16 normalized photocurrents and
  the short-circuit threshold (no printed numbers), Fig. 17 frequency response (no bandwidth printed), Fig. 18 ratios.
- Modulator (EO-atlas scope, rule 2; EO-atlas candidate, no liow2009 row in `eo-modulator-atlas/data`): Vpi L
  2.56 V cm, ER 6.1 dB at 10 Gb/s (2 mm, single-ended, 5 Vpp, -3.75 V) and 5.1 dB at 3.125 Gb/s / 6.1 dB at 1.25 Gb/s
  (4 mm, differential 1 Vpp), jitter 4.2 / 13.5 ps, phase-shifter loss ~1 dB/mm, extra loss vs dMask (Fig. 4), series
  resistance 8.2 ohm, asymmetric-MZI FSR ~6 nm, rib w 600 nm, h/t 160 / 60 and 110 / 110 nm splits.

## Missing fab / facility orgs

None missing. Org ids used: `org_ibm` (wade2015), `org_astar_ime` (liow2009). Printed orgs not used as fab:
"CEA-LETI-MINATEC" (kopp2011 Fig. 4 SEM databar, p.3; `org_cea_leti` exists, not a fabrication statement); the unnamed
"research-and-development CMOS commercial foundry" (doerr2009 p.3 Sec. II-E).

## Judgment calls for the auditor

1. wade2015 fab `org_ibm` from "We employ the IBM 12SOI microelectronics process" in the Sec. II "Fabrication process"
   paragraph (abediasl2015 / D532 precedent). gentry2015 (same process name) has fab empty because its process name sat
   outside the fabrication statement; if the auditor reads wade2015 the same way, empty fab and keep `process_name`.
2. liow2009 fab `org_astar_ime` on both PD rows: first-person "we fabricated" names the modulator; the PDs are in the same
   monolithic flow on the same wafers but their own sentence is passive. Borderline (rule 12 / D80b).
3. liow2009 process splits (anode dose, anneal, substrate doping) as metric conditions on one row per PD structure (VPD,
   LPD) instead of one row per split, so the split-unspecified responsivities (0.9 / 0.6 A/W) are not orphaned (D159 /
   D254). Alternative: one row per split, with the responsivities in notes. LPD 0.6 A/W tied to the p+-Si & anneal LPD
   only by context (the only LPD in Fig. 15).
4. kopp2011 per-coupler polarization extinction ~18 dB stored as `pdl_db` (author_estimate); the printed totals give 16 dB
   per coupler. kopp2011 800 nm grating-to-mirror silica stored as `box_thickness_um` 0.8 (lower cladding after the flip).
5. doerr2009 waveguide-to-PD 0.75 A/W as author_estimate (Table I budget term, separation from coupler losses not
   described); 5 GHz bandwidth measured with bias not stated. Routing-waveguide 1 dB scope `device_total`.
6. wade2015 1-dB bandwidth derived (computed on the halved loopback spectrum), 3-dB bandwidth author_estimate (D435).

## Registry gaps

- `reflectivity_pct` for `fiber_chip_coupler` (bottom-mirror reflectivity of a GC): kopp2011 "about 50 %" for the 100 nm
  a-Si mirror (p.3 Sec. IV). Proposed: allow reflectivity_pct on fiber_chip_coupler, "reflectivity of an integrated bottom
  / back reflector of the coupler, which reflector in condition".
- Mirror layer thickness of a GC bottom reflector: kopp2011 100 nm a-Si (p.2-3 Sec. IV). Proposed `reflector_thickness_nm`
  (fiber_chip_coupler, free_space_emitter): "thickness of a bottom / back reflector layer, material in condition".
