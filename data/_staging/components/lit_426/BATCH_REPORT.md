# lit_426 batch report

Papers: lit:papon2019, lit:notomi2004, lit:lukens2016, lit:buf2013, lit:binetti2009. verified_on 2026-12-04.
Totals: 30 components, 112 metric rows, 4 attribute rows (one modulator). Dry run
`merge_component_staging.py data/_staging/components/lit_426 --dry-run`: 0 errors, no warnings on this batch.

Page-1 titles checked: every cached text is its source row's paper. papon2019 is the arXiv v1 text (main text p.1-7,
supplement p.8-22) of the Optica paper; locators use the text.md pages with `Supp. Sec.` labels. Fab / facility orgs:
no row has a fab or facility org (no paper names a fabricating org or a shared facility); no missing orgs to report.

## lit:papon2019 (3 components, 20 metrics)

- `nems_dc_router` (switch_fabric.mems, suspended_gaas): QD single-photon routing extinction 23.4 dB (927.26 nm,
  10 K, 7 V); insertion loss < 0.67 dB (derived: router counts comparable to a 90 um tethered reference waveguide,
  7.5 dB/mm x 0.09 mm, 940 nm, room temperature) and < 0.26 dB for the 26 um coupling part (author_estimate: arithmetic
  not shown); mechanical resonances 1360 / 1378 kHz (vacuum), 1350 kHz (air), 1360 kHz FEM (MHz -> kHz derived);
  turn-off settling ~1 us (fall_time_us), turn-on settling ~1 ms (rise_time_us, derived ms -> us); gap at rest 116 nm
  (10 K) and 100 nm (room temperature) from model fits (derived); w 200 nm, t 160 nm, Lwg 26 um, etch ~1 um.
- `nanobeam_wg` (waveguide_platform.straight, test structure): cutback loss 75 dB/cm (printed 7.5 +/- 1.0 dB/mm,
  ~932 nm); group index 5.3 (author_estimate, origin not stated).
- `gc_shallow` (fiber_chip_coupler.grating): efficiency lower bound >= 12 % per grating (author_estimate, normalized to
  an assumed surface reflectivity 0.31); reflectivity ~10 % -> back_reflection_db 10 (derived).
- Not entered: > 60 % grating efficiency (cited ref. 31); projected < 0.05 dB/switch and ~0.1 us; g2(0) = 0.18 (source,
  not a component); splitting ratio 99.5/0.5 (same result as the extinction row; split_ratio_pct is splitter-only);
  'up to 23 dB' four-port splitting ratio (not tied to a wavelength); 70 nm tuning range (grating bandwidth, no
  parameter); grating bandwidth 930-970 nm (level not stated); Table S1 literature values; air ring-down 8 us
  (computed Qm/nu); x0,max 210 nm, spring constant 0.74 N/m, 30 nN force (calculated).
- Fab: passive process description (p.8 Supp. Sec. I), wafer grower not named; colleague thanked for assistance in
  fabrication (p.5) - not a fab statement.

## lit:notomi2004 (13 components, 24 metrics)

- PBG waveguides (waveguide_platform.slow_light, soi): SiO2-clad 15 dB/cm and air-clad 6 dB/cm (printed 1.5 / 0.6
  dB/mm, cutback Fig. 1(a), band unspecified); 1.0W 1 mm air-clad group-delay sample: group index 30-60 (derived from
  the delay, window ~1520-1580 nm read off Fig. 2(b)), length 1000 um.
- Designs (row_kind design, 3D FDTD): hexapole cavity r = 0.275a Q 2e6; L2-L5 short line-defect cavities Q 8.2e4 /
  1.57e5 / 2.34e5 / 3.45e5 and mode volumes (printed 7.06-10.56 (lambda/2n)^3, divided by 8 to (lambda/n)^3, stays
  simulated); three-port channel-drop filter ~100 % (FDTD).
- Fabricated filters (wdm.other): two-port L2 filter (air-clad): Q_V ~38500 (author_estimate) and design T ~70 %
  (author_estimate); mode-gap filters Nb = 2 / 3: measured Q 408 / 1350 and transmittance 86 / 12 %, FDTD 89 / 18 %;
  four-port slow-light channel-drop filter: drop efficiency > 80 % measured, ~100 % 2D FDTD. Resonance wavelengths
  (1491, 1485, 1537 nm) read off the figures as inferred conditions.
- Not entered: previous ~6 dB/mm (cited refs. 6, 7); > 100 dB/mm radiative loss and ~30 dB SMF connection loss
  (generic statements); adiabatic mode connector 3-4 dB per port (see judgment 1); hexapole r = 0.35a Q 5e5 and V
  7.2 (lambda/2n)^3 (judgment 2); Fig. 2(a) 0.65W group index (right-axis labels 4 / 6 / 8 / 10 are not evenly spaced,
  curve not readable reliably); Fig. 5(b) labels T = 70 % / Q = 7300 (judgment 3); group delay 100-200 ps (registry
  gap); earlier single-defect filter Q ~1000 / T a few % (cited ref. 22); lattice a = 400 nm, r = 0.275a, t = 0.5a
  ("typical", kept in core_material, not entered as metrics of any one row).
- Fab: passive ("is formed by electron-beam lithography ...", p.2); no org named.

## lit:lukens2016 (0 components)

Theory / protocol paper (spectral linear optical quantum computing with pulse shapers and electro-optic phase
modulators). No device of its own is fabricated or measured; all component numbers (pulse-shaper resolution, AWG
losses, modulator speeds) are cited from other works. Nothing entered.

## lit:buf2013 (11 components, 52 metrics, 4 attributes)

- PIC25G platform (process_name "PIC25G", fab empty: "Our Silicon Photonics platform (PIC25G)" with no fabricating org
  named; authors at STMicroelectronics and Luxtera; same handling as the merged buf2015 rows).
- Waveguides: MMW 0.17 / 0.25 / 0.55 dB/cm at 1310 / 1490 / 1550 nm; SMW 1310 (0.32 um rib, 1.6 dB/cm; Fig. 4(a)
  cross-section labels 306 nm rib height and 166 nm slab, measured); SMW 1490 (0.36 um, 1.38 dB/cm); SMW 1550 (1.2
  dB/cm, width not stated). 310 nm Si / 0.72 um BOX geometry rows.
- SPGC 1310 / 1490 / 1550 designs: median IL 2.15 / 1.5 / 1.9 dB per_coupler (method unspecified); within-wafer peak
  wavelength spread < 10 nm (on the 1310 and 1490 rows, both shown in Fig. 13); median peak wavelengths ~1307 / ~1481
  nm read off Fig. 13. PSGC 1310 / 1490: 3.8 / 3.2 dB.
- `hspm` (modulator.phase): 5.5 dB/cm at 2.5 V reverse bias (printed 0.55 dB/mm); VpiL 4.29 V cm derived from 10.5
  deg/mm at 2.5 V; bandwidth > 25 GHz (text) and 45 GHz (Fig. 15 label, method indirect); Fig. 14 readings at 0 V and
  5 V for 1310 / 1490 nm (loss 5.5 / 6.15 and 4.3 / 4.76 dB/cm; VpiL at 5 V 5.23 / 5.06 V cm from ~17.2 / ~17.8
  deg/mm). Attributes: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration foundry_native,
  vpi_convention per_arm_phase_shifter (derived).
- `hspd` (photodetector.ge_waveguide): 0.88 / 0.85 A/W at 1310 / 1490 nm, dark current 100 nA at 50 C, bandwidth
  > 20 GHz, all at -1 V (judgment 6); Ge width 1.6 um (Fig. 8 TEM label).
- Not entered: modulator capacitance 300 fF/mm at 20 GHz (registry gap); "suitable for 25 Gb/s" (no data result);
  SOI thickness distribution (Fig. 3) and 80 nm minimum trench (platform capability); Cu pillars (20 um, 40 um pitch)
  and RF inductors (Q 10-25, self-resonance 5-100 GHz): not photonic components; Fig. 12 loop spectra (not read).

## lit:binetti2009 (3 components, 16 metrics)

- `inp_membrane_pd` (photodetector.iii_v_on_platform, inp_membrane): responsivity 0.45 A/W and external QE 35 %
  (author_estimate: rest on the assumed 20 % grating peak and the cited 4-5 dB/cm Si loss; 1575 nm inferred from the
  stated grating peak, ref_plane on_chip); internal efficiency ~80 % (simulated); dark current ~1.6 nA at -4 V;
  bandwidth < 15 GHz (first run, long CPW) and ~33 GHz (later run, pads at the device), both 1550 nm LCA; absorber
  700 nm; footprint 50 um2 (derived from 5 x 10 um2).
- `si_inp_membrane_coupler` (waveguide_platform.transition, platform other): simulated 100 % coupling; InP 1 um x 250
  nm x 14 um over a 500 x 220 nm Si wire; 300 nm SiO2 spacing (Fig. 1 label, extracted_from_figure).
- `si_fgc` (fiber_chip_coupler.grating, soi): 20 % peak efficiency at 1575 nm, TE (author_estimate, origin not stated).
- Not entered: expected ~30 GHz (ref. 7); Si waveguide loss 4-5 dB/cm (cited ref. 9); fiber-connection loss 0.7 dB
  (setup).
- Fab: passive ("was grown", "were bonded", "were defined", p.2); no org named. Authors at COBRA / TU Eindhoven,
  CEA-LETI, TRACIT Technologies, Ghent University - IMEC (affiliations only, not fab).

## Judgment calls for the auditor

1. notomi2004 adiabatic mode connector "3-4 dB per port" (p.3): the sentence follows "we have reported the successful
   fabrication ... [9,10]" and reads as a restatement of the authors' earlier work; not entered (rule on own earlier
   values). Alternative: a fiber_chip_coupler.edge row, insertion_loss_db 3..4 per_coupler, measured.
2. notomi2004 hexapole r = 0.35a Q 5e5 / V 7.2 (lambda/2n)^3 not entered (optimization attributed to ref. 17); the
   r = 0.275a Q 2e6 ("we found that further improvement is possible", "highest ever reported") entered as a design
   row. L2-L5 FDTD values entered (no citation on the sentence; ref. 19 is cited only for the general scenario).
3. notomi2004 Fig. 5(b) "T=70%" / "Q=7300" labels beside the measured two-port curve equal the text's design numbers
   and the plotted peak is several dB below the reference waveguide: no measured value entered; design T 70 % and
   Q_V 38500 entered as author_estimate.
4. notomi2004 two-port resonant-tunneling filters classed `wdm.other` (wavelength filters, drop_efficiency_pct keeps
   the printed %), like the four- and three-port channel-drop filters (ashida2017 drop-filter precedent).
   Alternative: resonator.photonic_crystal with drop_loss_db (derived dB).
5. papon2019 router as `switch_fabric.mems` (single tunable-coupler switch element; quack2023 / han2015 precedents);
   settling times entered as fall_time_us (~1 us) / rise_time_us (~1 ms) with "not a 10-90 % time" notes.
6. buf2013 HSPD: dark current (100 nA at 50 C) and responsivities are printed without their own bias; the sentence
   ends "under 1V of reverse bias" and Fig. 16 / 17 agree at 1 V, so bias_v -1 entered on all PD rows.
7. buf2013 modulator: wavelength of the printed 0.55 dB/mm and 10.5 deg/mm not stated (band unspecified; Fig. 14 is
   closer to the 1490 nm curve but not conclusive); Fig. 15 label 45 GHz entered as measured / indirect next to the
   text's "> 25 GHz" - the plotted response follows the RC formula and may be a model.
8. buf2013 SPGC and PSGC: one row per design wavelength (the paper says "1310nm design" etc.); the merged buf2015 rows
   use one SPGC and one PSGC row with several wavelengths.
9. binetti2009 PD bandwidths of two chip runs kept on one PD row (same detector design, different RF pad
   metallization) with the run in condition; DC values not tied to a run. The coupler design values (1 um, 14 um,
   100 %) are entered although ref. 8 (the authors' coupler paper) holds the coupler details.

## Registry gaps (skipped value + locator, proposed definition)

- `mech_q` for switch_fabric: papon2019 Qm1 1295, Qm2 1375 (vacuum), Qm,air 11.5 (p.16-17 Supp. Sec. VI.A, Fig. S8).
  Proposal: widen mech_q classes to switch_fabric (mechanical Q of the actuator mode).
- `coupling_length_um` for switch_fabric: papon2019 Lc 18 um (p.10 Supp. Sec. II). Proposal: allow it for
  switch_fabric (coupled-section length of a tunable directional-coupler switch).
- `group_delay_ps` for waveguide_platform: notomi2004 1.0W, 1 mm PBG waveguide delay up to ~100-200 ps (p.4 Sec. 2-2,
  Fig. 2(b); abstract "> 100 ps"). Proposal: allow group_delay_ps for waveguide_platform (delay over the stated length).
- Capacitance per length for modulators: buf2013 HSPM 300 fF/mm at 20 GHz (p.3). Proposal: `capacitance_ff_per_mm`
  (modulator, phase_shifter; frequency in condition).
- `q_external` for wdm: notomi2004 design Q_H ~7300 (p.8 Sec. 4-2), design only (low priority).
