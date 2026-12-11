# Batch lit_558 report

Distilled 2026-12-10. Papers: batten2009, li2015b, guo2016d, li2018e. Totals: 13 components, 108 metric rows,
3 attribute rows (one modulator design row). Validation: `merge_component_staging.py data/_staging/components/lit_558
--dry-run` -> +13 components, +108 metrics, +3 attributes, errors 0 (the 5 warnings printed belong to other merged
papers). Page-1 titles of all four cached texts match their source rows; no correction / erratum; no garbled text
layer flag. Two-column text read in order; units with a dropped micro sign (batten2009 "mm" for um) checked against the
p.3 render.

## li2015b (Optics Express 2015, in-resonator DSA photodetector for ring resonance stabilization)

- Components 3 / metrics 28.
  - `cmp_lit_li2015b_ring` (resonator.ring, soi_rib, 21 rows): Q ~3400, linewidth ~0.45 nm (450 pm derived), drop ER
    ~13 dB, resonance 1546 nm, Q ~3100 at VEO 1.2 V; EO tuner blue-shift ~0.58 nm at 1.2 V / ~2.0 mW and ~0.8 nm at
    1.45 V; TO tuner red-shift ~0.65 nm at 2.4 V / ~6.6 mW; tuning efficiencies 294 / 99 pm/mW (derived by inverting
    the printed ~3.4 / ~10.1 mW/nm); 80 pm/K (printed 0.08 nm/K "measured ... for our fabricated silicon waveguides");
    geometry (13 um arcs, ~177 um perimeter, ~450 x 180 nm rib, ~70 nm slab, 3 um BOX, design_target); BPM n_eff 2.65
    and n_g ~4.2 (simulated).
  - `cmp_lit_li2015b_dsa_pd` (photodetector.other): responsivity 2.7 / 3.3 / 3.9 mA/W at -1 / -2 / -3 V, 1546 nm,
    on_chip, `author_estimate` (input power = fiber-out power + ~13 dB with equal-facet and equal-bus-loss assumptions);
    dark current ~5 nA at -2 V; 40 um length.
  - `cmp_lit_li2015b_eo_tuner_diode_pd` (photodetector.other): the unimplanted EO-tuner PIN read out as a PD control,
    dark current ~0.12 nA at -2 V; ~550-fold lower peak photocurrent in notes (no responsivity printed).
- Ring row with the EO and TO tuning values (actuator in condition), following the merged poon2009 ring rows of the
  same group; no separate phase-shifter rows.
- Not entered: Sec. 2 model values (2 dB/cm loss and 10 mA/W are cited inputs, refs. [10, 11]; the modeled 1.6 dB
  drop-port loss, 72 % photocurrent drop, 0.42 nm linewidth, delta n_eff ~8e-3, ~155 dB/cm FCA rest on them, rule 3 /
  model inputs); system results (~0.07 nm alignment tolerance, transmission fluctuation within 2 dB, 14 K range,
  ~0.2 / ~1.32 mW/K, < 50 ms response, eye ER variation ~0.3-0.6 dB at 10-30 Gb/s; the data were encoded by an
  external 40 Gb/s modulator); photocurrent-spectrum ER "~20" (unitless ratio) and ~0.43 nm photocurrent linewidth
  (in notes); leakage-block geometry and doping levels (notes); Table 1 rows of refs. [3]-[5].
- Fab / facility: fab `org_the_hong_kong_university_of_science_and_technology` (first-person "We fabricate the
  microrings", p.6, both authors HKUST) and facility `org_nanoelectronics_fabrication_facility` (acknowledged "for the
  device fabrication", p.13; geng2014 precedent sets both). `process_name` as printed (i-line 365 nm lithography, RIE).

## guo2016d (IEEE PTL 2017, laser-trimming-assisted alignment of Si micro-donut resonators)

- Components 2 / metrics 21.
  - `cmp_lit_guo2016d_regular_mrr` (resonator.ring, test_structure): Q 2160-4400 (range, n 9), resonance spread
    4.93 nm (n 9), R 3 um, 0.4 um ring / bus, 150 nm gap (derived from 0.15 um), 220 nm Si, 2 um BOX.
  - `cmp_lit_guo2016d_microdonut` (resonator.ring): Q 3530-6000 (range, n 8), spread 0.91 nm (n 8), FSR ~31 nm read off
    the Fig. 7(a) inset (extracted_from_figure, +/- 1.5 nm), laser-trimming shift ~0.46 nm (tuning_range_nm, best,
    measured), simulated bent-coupler kappa0 0.024 (2.4 %) and kappa1 3.42e-6 (TE1) at theta 80 deg, simulated TE0
    bending loss ~0.17 dB/cm, geometry (R2 3 um, w2 0.8 um, w1 0.4 um at R1 3.8 um, 200 nm gap, 220 nm Si, 2 um BOX).
- Q wavelengths: the plot spans of Fig. 6(a) / 7(a) with `wavelength_inferred` (no wavelength printed with the Q).
  Measurement polarization not stated (design for TE only): polarization left empty on measured rows.
- Not entered: alignment accuracy ~0.02 nm/min (no parameter); simulated ~1.2 nm shift per 1.0 nm of oxidized Si
  (no parameter; in notes); laser-trimming setup values (450 nm DPSS, 1.1 W max, 194.5 mW on chip, ~27 um spot,
  8.7e7 W/m2) are process conditions (in notes / condition); Fig. 1 / 3(a) / 4 simulation curves; the "6.1 nm"
  wafer-scale deviation (ref. [6]) and the 8.7 nm photonic-crystal trimming range (ref. [11]) are cited.
- Fab / facility: none. "regular processes for passive silicon photonic devices were carried out" (passive, no org);
  all authors at Zhejiang University is not a fabrication statement. `process_name` = "E-beam lithography (Raith II)
  and inductively coupled plasma etching" as printed.

## li2018e (IEEE PTL 2018, 2-um band grating coupler, bends and tunable ring on an IME MPW)

- Components 6 / metrics 51.
  - `cmp_lit_li2018e_gc_2um` (fiber_chip_coupler.grating, test_structure): peak -8.4 dB at 1950 nm (insertion_loss_db
    8.4, loopback_half, loopback, measured), center 1950 nm, 1-dB band ~25 nm (1941-1966 nm) and 3-dB band > 45 nm
    read off Fig. 2(a) (extracted_from_figure), simulated 31 % / -5 dB (2D FDTD), 10 deg, 130 nm etch, 220 nm Si,
    2 um BOX, apodized periods 859-964 nm and fill factors 0.209-0.504 (ranges), 20 periods (derived count),
    SM-1950 MFD ~8 um (specification).
  - Bends (waveguide_platform.bend, test_structure): `strip_bend_r20` 0.026 dB/bend mean (n 3 dies), `rib_bend_r20`
    0.095 dB/bend mean, `strip_bend_r4` 0.12-0.14 and `rib_bend_r4` 0.65-0.85 dB/bend read off Fig. 5 (three dies);
    600 nm width, 220 nm core, rib 130 nm etch / 90 nm slab, 2 um BOX, bend radius as min_bend_radius_um.
  - `cmp_lit_li2018e_tunable_ring` (resonator.ring): Q 1520 (through port, highest, 1967.6 nm; authors call it
    underestimated), ER > 20 dB at both resonances, FSR ~12 nm, resonances 1967.6 / 1979.5 nm, TiN heater ~0.17 nm/mW
    (170 pm/mW derived), largest plotted shift ~12.2 nm at ~72 mW (Fig. 7(c), extracted_from_figure), R 10 um,
    12 um coupling length, 200 nm gap.
- Not entered: Fig. 3 single-mode cut-off widths and Fig. 4 mode fields (waveguide design simulations, no component
  performance); 3D FDTD bend curves; drop-port peak level of Fig. 7 (normalization not stated); the "bend radius above
  8 um" conclusion (interpretive); the 1.3 / 1.5 um library ring of the design kit (not characterized here).
- Fab / facility: fab `org_astar_ime` on all six rows ("The grating is fabricated at Institute of Microelectronics
  (IME), Singapore", p.2; bends and ring "same process", p.3; acknowledgment "thank IME Singapore for the device
  fabrication", p.4). No facility. `process_name` "silicon photonic multi-project wafer (MPW) shuttle run, IME
  Singapore" (printed wording "silicon photonic multi-project wafer (MPW) shuttle run" plus the named fab).

## batten2009 (IEEE Micro 2009, many-core processor-to-DRAM network architecture)

- Components 2 (both `row_kind: design`, platform `other`) / metrics 8 / attributes 3.
  - `cmp_lit_batten2009_double_ring_filter` (wdm.mrr): static thermal tuning power 40-100 uW per double-ring filter for
    a 20 K range (thermal simulations; uW confirmed on the p.3 render), 60 GHz spacing, up to 64 and up to 128
    (interleaved) wavelengths per waveguide (author_estimate, "We estimate"), radius 5 um (derived from the 10 um
    diameter of the area study).
  - `cmp_lit_batten2009_ring_modulator` (modulator.ring): < 100 fJ/b and up to 10 Gb/s (device simulations, random
    data, advanced driver circuits included, carrier lifetimes 0.1-1 ns), radius 3-10 um (design range); attributes
    eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration foundry_native.
- Not entered (per the brief: only the paper's own measurements or design numbers): the Fig. 7 laser-power model
  inputs (1 dB coupler loss, 0.2 dB splitter loss, 1 dB nonlinearity at 50 mW, 0.01 dB through loss, 1.5 dB drop
  loss, 0.5 dB modulator IL, 0.1 dB photodetector loss, receiver sensitivity) are assumed network-model parameters
  (model-input precedent of the woods2020 and tsakyridis2020 rulings); the 0.05 dB optimized crossing loss credits
  ref. 12 (rule 3); link energy 100-250 fJ/b and the 250 / 100 fJ/b conservative / aggressive photonic link energies
  (link totals); receiver < 50 fJ/b (receiver circuit); 5 pJ/b electrical I/O (comparison); 50 mW per waveguide
  nonlinearity limit (assumption); poly-Si air-gap waveguide (0.5 um wide, 4 um pitch, > 5 um air gap, up to eight
  waveguides per air gap: geometry only, no performance, so no row); SiGe photodetector (~1200 nm, simulated
  < 1 fF/um and < 10 fA/um near zero bias: no per-length parameter, so no row, see registry gaps); 160-320 Gb/s/um
  bandwidth density; all network / area results.
- Fab / facility: none. The acknowledgment of "chip fabrication support from Texas Instruments" (p.12) covers the
  authors' test chips, not these 22 nm design rows (noted in the component notes). `process_name` gives the target
  22 nm bulk CMOS node as printed, with the 65 nm test chip / 32 nm feasibility-study basis.

## Judgment calls

(a) batten2009 modulator energy: entered as `energy_pj_per_bit` < 0.1 simulated with "driver included" in the
    condition (merged precedents enter driver-plus-modulator energies with the scope in condition); the parameter
    definition excludes totals with control electronics. Alternative: delete the row and keep the value in notes.
(b) li2018e grating coupler -8.4 dB: the paper measures a GC pair and prints -8.4 dB as the single-coupler efficiency
    without describing the split; entered `loopback_half`, `measured`.
(c) li2018e fill factors entered as printed; the paper does not define tooth vs etched fraction.
(d) li2018e bend losses: "dB / bend" with no stated bend angle (S-shaped meanders in the Fig. 5 insets), entered as
    insertion_loss_db per_component per bend (deng2024 precedent for non-90-degree bends), not bend_loss_db_per_90.
    One row per radius (R 20 um text values, R 4 um figure reads); the 6-15 um points of Fig. 5 not entered.
(e) li2015b responsivity `author_estimate` (equal-facet input-power estimate); the abstract says "at 1550 nm" while the
    measurement is at the 1546 nm resonance: entered at 1546 nm with a note.
(f) li2015b and li2018e rings and the guo2016d rings as `resonator.ring` (single filters / test arrays, not channel
    filters in a WDM path); batten2009 double-ring filter as `wdm.mrr` (channel filter of the DWDM ring-filter matrix).
(g) li2015b 80 pm/K: printed as measured for "our fabricated silicon waveguides" and used as the resonance shift per
    kelvin; put on the ring row.
(h) batten2009 rows kept as design rows (two components) rather than 0 rows; values are the paper's own simulations /
    estimates for its 22 nm design, nothing credited to cited device papers.

## Registry gaps

- Tuning power per kelvin for resonance stabilization: li2015b ~0.2 mW/K (EO) and ~1.32 mW/K (TO), p.12 Sec. 5 /
  Table 1. Proposed `tuning_power_mw_per_k` (mW/K, resonator / wdm / phase_shifter): electrical tuning power per kelvin
  of compensated temperature change.
- Resonance-locking tolerance: li2015b ~0.07 nm, p.1 abstract / p.9. Proposed `lock_tolerance_nm` (nm, resonator /
  wdm): residual resonance misalignment held by a stabilization loop.
- Trimming rate: guo2016d ~0.02 nm/min, p.4. Proposed `trimming_rate_nm_per_min` (nm/min, resonator / wdm):
  resonance shift rate of a post-fabrication trimming process.
- Photodetector capacitance and dark current per unit length: batten2009 < 1 fF/um and < 10 fA/um (simulated, near
  zero bias, SiGe source/drain PD at ~1200 nm), p.4. Proposed `capacitance_ff_per_um` and `dark_current_fa_per_um`
  (photodetector).
- Receiver energy per bit: batten2009 < 50 fJ/b (estimate, p.4). Proposed photodetector / receiver use of
  `energy_pj_per_bit` with what is counted in condition.

## Missing orgs

None. All fab / facility orgs used exist (`org_the_hong_kong_university_of_science_and_technology`,
`org_nanoelectronics_fabrication_facility`, `org_astar_ime`); Texas Instruments (`org_texas_instruments`) exists but is
not entered (see batten2009).
