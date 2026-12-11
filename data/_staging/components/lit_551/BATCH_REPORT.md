# lit_551 batch report (pham2016, yang2014b, chen2015f, davanco2012, song2019b)

Page-1 titles match the source rows for all five papers (pham2016: the source-row title prints "26 µm" for the paper's
"2.6 um", an encoding artifact of the registry title, same paper). None is a correction or erratum. davanco2012 is the
arXiv preprint (1201.2659) of the APL paper: kept, said so in every component note. song2019b is the IET / ECOC paper
from its Xplore copy (3 pages). No text layer was garbled; formula blocks in chen2015f / pham2016 / song2019b are
scrambled but no value was taken from them. chen2015f Fig. 6(a) was read from the page render.

Validation: `merge_component_staging.py data/_staging/components/lit_551 --dry-run` -> +25 components, +144 metrics,
+10 attributes, 0 errors, no warnings on this batch.

## Per paper

| paper | components | metrics | attributes |
|---|---|---|---|
| chen2015f | 2 (Ge vertical-PIN waveguide PD without / with wire bond) | 20 | 0 |
| yang2014b | 4 (Cu-electrode MZM, 1x2 MMI, nano-taper edge coupler, undoped waveguide) | 29 | 10 |
| pham2016 | 4 (GeSn DHS normal-incidence PDs: 7 / 10 % Sn x 250 / 500 um) | 28 | 0 |
| davanco2012 | 3 (35-ring Si CROW, polymer overlay coupler, 2.63 cm Si wire) | 4 | 0 |
| song2019b | 12 (9 SiN 850 nm bends, SiN platform waveguide, 2 Si 1550 nm design bends) | 63 | 0 |

### chen2015f (Ge PD with wire-bond inductive peaking, OE 2015)

- Rows: `ge_vpin_pd` (before bonding) and `ge_vpin_pd_wirebond` (after): dark current 64 / 61 nA at -0.5 V,
  responsivity about 1 / 0.85 A/W at 1550 nm and -3 V (ref_plane unspecified), 3-dB bandwidth < 30 / > 60 GHz at
  -4 V (measured, printed bounds) plus the Fig. 6(a) 3-dB marker positions about 16 / 66 GHz (extracted_from_figure,
  +/- 2 GHz), Cpd 25 / 17 fF and Rpd 140 ohm (equivalent-circuit fit, author_estimate), 32 Gb/s NRZ eyes, Ge 500 nm,
  Si 220 nm, BOX 2 um.
- Fab `org_astar_ime`, process "0.18 um CMOS technology (IME)": "fabricated using 0.18 um CMOS technology at the
  Institute of Microelectronics (IME) in Singapore" (p.5 Sec. 3). Wire bonding passive, no org: fab of the bonded row
  stays the PD foundry only.
- Not entered: simulated S21 (Fig. 3), Cload 13 fF / Rload 50 ohm (load, not the PD), wire Lind 450 pH / Cind 8 fF /
  Rind 0.9 ohm (no parameter; in notes), intrinsic-region width 0.4 um "usually adopted" (generic, cited refs. 16-17),
  grating coupler (70 nm etch depth only, no performance; not a row).

### yang2014b (Si MZM with Cu travelling-wave electrode, OE 2014)

- Modulator `mod_cu_tw_mzm_3mm` (26 metrics): Vpi 6.0 V dc (one arm), VpiL 1.85 V cm (printed 18.5 V mm) and 1.11 /
  2.15 V cm at -2 / -10 V, EO 3-dB bandwidth at 0 to -5 V (9.8 to 37 GHz, Fig. 7(a) labels, eo_s21 to 40 GHz),
  dynamic ER 7.08 dB at 50.5 Gb/s NRZ, Vpp 3.5 V, static ER about 28 dB at 0 V, FSR 1.85 nm, fiber-to-fiber IL
  about 9 dB, implantation-induced loss 13 dB/cm (author_estimate, loss breakdown), geometry (3 mm, 500 nm rib,
  100 nm slab, 220 nm Si, 2 um BOX, 2 um Cu, signal 10 um / gap 6.4 um / 50 ohm from the HFSS CPW model).
  Attributes: eo_material, eo_effect, integration monolithic, electrode_type tw_cpw, drive unspecified, vpi_convention
  per_arm_phase_shifter, electrode_metal, substrate, modulation_format, driver.
- Side rows from the p.7 loss breakdown, all author_estimate ("origin not stated"): MMI 0.3 dB per MMI (0.6 dB for
  two), edge coupler 1.6 dB loopback_half (3.2 dB double coupling), undoped waveguide about 2 dB/cm (0.2 dB/mm).
- Fab empty: passive fabrication sentences, no org named (p.4-5); authors at IME (A*STAR) and NTU; no
  acknowledgment section in the text.
- Not entered (see registry gaps): Cu-induced waveguide loss < 0.25 dB/cm for Cu-to-waveguide distance > 1 um
  (Fig. 5(b)); electrode EE S21 6.4-dB bandwidths vs bias (Fig. 5(a), Cu 11.6 GHz at 0 V to about 40 GHz beyond
  -18 V; Al 9.7 to 21.1 GHz); Cu / Al sheet resistance and Cu-Si contact resistivity (Table 1), contact resistances
  15 / 19 mohm; simulated electrode S21 / S11 (Fig. 2); dynamic insertion loss inset (Fig. 6(a), figure only); doping
  levels (notes). Table 2 rows of other works: cited, not entered; the "This work" row repeats entered values.

### pham2016 (GeSn photodiodes on Si, 2.6 um cutoff, OE 2016)

- Four `photodetector.vertical` rows (platform other, no enum for Ge/GeSn on Si; precedent su2011 / zhou2020):
  absorber (mesa) diameter, GeSn thickness 200 nm (measured, Table 1 TEM / XRD), series resistance at 77 / 300 K
  (Table 2, derived: diode-equation intercept extraction) on all four; on the 250 um rows also responsivity at 1.55 um,
  300 K, -0.1 V (peak) and -1 V (0.3 / 0.15 A/W for 7 % Sn, 0.19 / 0.07 A/W for 10 % Sn; ref_plane chip, normal
  incidence, no AR coating) and dark current at -0.2 / -1 V, 77 / 300 K (Table 3, A -> nA derived).
- Fab empty: growth tool named ("ASM Epsilon 2000-plus"), not where the growth was done; two authors at ASM; mesa
  steps passive (p.3-5). No facility named.
- Not entered (no parameter): shunt resistance and R0A, reverse saturation current I0, activation energy, surface
  leakage current density per perimeter (2 / 40 mA/cm at 77 K, 18 / 100 mA/cm at 300 K), spectral cutoff wavelength
  (7 % Sn 2.0 / 2.2 um, 10 % Sn 2.3 / 2.6 um at 77 / 300 K), absorption-edge exponent m, noise currents (Table 4),
  specific detectivity D* (4e9 / 2.4e9 cm Hz^0.5 / W at 77 K), photocurrents of Table 3 (laser power not printed per
  row). Fig. 6 / 7 temperature curves only in figures. Previous-work responsivity 2.85 A/W (photoconductor, ref. 2-3)
  cited, not entered.

### davanco2012 (heralded single photons from a Si CROW, arXiv preprint of APL 2012)

- `si_crow_35ring` (resonator.coupled_rings): group index (slowing factor) 5-12, author_estimate (stated without
  method; the same CROW was characterized in the authors' ref. 23). `polymer_overlay_coupler`
  (fiber_chip_coupler.edge, platform polymer): 5 dB per coupler (stated directly, measured). `si_wire_2p63cm`
  (waveguide_platform.straight): 2.6 dB/cm, length 2.63 cm.
- Fab empty (no fabrication statement; IBM, NIST, UMD, UCSD, Politecnico di Milano authors). The CNST / Maryland
  NanoCenter cooperative agreement is a funding line, not a facility.
- Not entered: gamma_eff about 4100 1/W/m and the +16 dB FWM enhancement over > 10 THz (cited from ref. 23);
  "loss = 0.21 dB/ring" (no definition of per round trip vs per ring passage); photon-pair metrics (CAR, pair rate,
  g2(0), heralding rate; registry gap); 120 / 150 dB pump rejection and SPAD settings (setup equipment).

### song2019b (advanced waveguide bends, ECOC 2019, IET)

- Nine SiN bends at 850 nm (conventional / Euler / advanced x R = 5, 10, 20 um): bend_loss_db_per_90 from Table 2
  (cutback over four bend counts, TE; Fig. 4 fit slopes in notes), defined radius as min_bend_radius_um, width 600 nm,
  SiN 300 nm, under cladding 3.3 um, top cladding 2 um (design). Advanced-bend k1 / k2 (Table 1) in notes.
  `sin_platform_wg_850`: about 0.5 dB/cm at 850 nm (measured, method not stated). Two Si design rows (R = 2 um,
  450 x 220 nm, 1550 nm): 0.05 (conventional) and 0.02 dB/90 deg (advanced), simulated.
- Fab empty: "fabricated by PECVD method" (passive, no org); all authors at imec.
- Not entered: Fig. 3 simulated SiN curves (R = 5-20 um, figure only), Fig. 5 Si R = 1 / 3 um and Euler simulations
  (figure only), index contrasts (generic).

## Missing fab / facility orgs

None: every fab / facility statement maps to a registry org (`org_astar_ime`) or there is no statement.

## Judgment calls

1. chen2015f: one physical PD before and after wire bonding entered as two rows (the bond changes the electrode
   circuit, like a sibling design), cross-noted.
2. chen2015f: printed bandwidth bounds (< 30 / > 60 GHz, measured) plus the Fig. 6(a) marker positions (about 16 /
   66 GHz, extracted_from_figure) on the same rows; the 16 GHz reading is much tighter than the printed bound.
3. chen2015f: Table 1 Cpd and Rpd entered as capacitance_ff / series_resistance_ohm with basis author_estimate
   ("obtained by simulation and measurement", origin mixed); Rpd is the junction resistance in series with the load.
4. yang2014b: implantation-induced loss (1.3 dB/mm) entered as prop_loss_db_per_cm 13 with "implantation-induced only"
   in condition and the undoped loss in excludes; it is an excess loss, not the total phase-shifter loss.
5. yang2014b: signal width 10 um, gap 6.4 um and 50 ohm come from the HFSS CPW model; entered as design_target on the
   modulator (the fabricated electrode is not dimensioned separately).
6. yang2014b: integration `monolithic` (authors' own SOI flow, no foundry named) rather than `foundry_native`.
7. davanco2012: CROW as resonator.coupled_rings (not waveguide_platform.slow_light) with only the group-index row;
   0.21 dB/ring not entered.
8. pham2016: in scope as Si-based chip-scale vertical PDs (GeSn on Si for SWIR focal-plane arrays), platform other.
9. song2019b: the defined bend radius R entered as min_bend_radius_um for all three shapes (for Euler / advanced
   bends R is the smallest radius, reached at 45 deg).

## Registry gaps (value skipped, locator, proposed definition)

- `excess_prop_loss_db_per_cm` for waveguide_platform / modulator: yang2014b Cu-induced loss < 0.25 dB/cm at Cu
  distance > 1 um (p.6 Fig. 5(b)); "propagation loss added by a nearby metal electrode / implant relative to the bare
  waveguide".
- Electrode EE (electrical) 6.4-dB bandwidth for modulators: yang2014b Cu 11.6-40 GHz vs bias, Al 9.7-21.1 GHz (p.6
  Fig. 5(a)); "electrical S21 6.4-dB bandwidth of the travelling-wave electrode".
- Photodetector `shunt_resistance_ohm`, `r0a_ohm_cm2`, `activation_energy_ev`, `cutoff_wavelength_nm`,
  `specific_detectivity_jones`: pham2016 Table 2 (p.7), R0A 300 / 11 ohm cm2 at 77 K (p.6), cutoff 2.0-2.6 um (p.8),
  D* 4e9 / 2.4e9 cm Hz^0.5 / W (p.11, p.13).
- Photon-pair source metrics (CAR, pair rate, heralded g2(0)): davanco2012 p.3-4 (already listed as deferred in
  earlier batches).
- Bond-wire inductance for packaged PDs: chen2015f 450 pH (p.4); probably out of scope (assembly parameter).
