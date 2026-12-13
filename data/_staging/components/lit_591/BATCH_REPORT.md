# lit_591 batch report

Distilled 2026-12-12. Papers: lit:lukin2020, lit:soller2005, lit:gehl2017a, lit:malik2013b. Page-1 titles match the
source rows. Totals: 9 components, 43 metric rows, 25 attribute rows (`component_attributes.csv`, modulator rows of
gehl2017a only, per the modulator rules). `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings printed
concern merged rows of other papers).

## lit:lukin2020 (PRX Quantum 2020 Perspective, SiC quantum photonics) - 0 components, 0 metrics

- Perspective / review. Every quantitative device value is cited (Q = 6.3e5 PhC [33], < 0.5 dB/cm 4H-SiCOI waveguides
  and microrings [32, 34], 0.02 dB/cm absorption [34], 3C-SiCOI 1.5 dB/cm [101, 102], Smart-Cut > 5 dB/cm [97],
  Table I defect properties, 96 % fiber-waveguide interface [110], 68 % fiber cavity [141], 34 % pick-and-place
  transfer [112], 99 % interlayer taper [142], Purcell enhancements 120x / 53x of Fig. 4 [32, 107]). Refs. [32]-[34]
  are the authors' own earlier papers: cited values, not entered. Figures 2-5 are reproduced from cited work.
- No own device result; nothing entered.

## lit:soller2005 (Opt. Express 2005, Luna high-resolution OFDR) - 1 component, 3 metrics

- `cmp_lit_soller2005_fbg_1553nm` (`reflector.bragg`, platform `other`, fiber-only passive part as in the merged
  erdogan1997 / kim2005 FBG rows): peak reflectivity 0.89 % (Fig. 2 read at about -20.5 dB +/- 0.5 dB, converted),
  centre 1553.2 nm, 3-dB width 1.1 nm, all `extracted_from_figure`, method `ofdr`, reflectivity relative to the
  gold-plated reference termination (connector / lead losses not removed; simard2013 OFDR precedent for the % row).
- Not entered: the instrument figures (22 um resolution, -97 dB sensitivity, 35 m range; setup, rule 13); Fig. 2 group
  delay (absolute, includes the 25 m lead; a dispersion slope would be a noisy read the paper does not make); the
  strong birefringent FBG of Fig. 5 (length < 1 cm, impulse response 2.8 ns, beat length 0.16 m, birefringence 9.7e-6
  with an assumed n_g 1.5): no performance parameter fits, so no row (described in the component notes); PC fiber
  terminations of Fig. 4 (resolution test, no component value).
- Fab: gratings "supplied" by the Naval Research Laboratory and Semrock (p.9 acknowledgment); no statement of who made
  or sold this grating, so fab empty (note). Semrock is not in the registry (name as printed, p.9; supplier, not entered
  as fab); NRL is `org_united_states_naval_research_laboratory`.
- Judgment call: Fig. 2 grating (at about 25.4 m, Fig. 3) and the Fig. 5 grating (delay about 119 ns, about 12 m) are
  different devices; only the Fig. 2 grating has a reflection spectrum.
- Registry gap: fiber / waveguide birefringence (proposed `birefringence` (unit 1), "modal birefringence |n_x - n_y| of
  the stated waveguide or grating section; method in condition"), value 9.7e-6, p.9 Sec. 3.4 (basis would be
  author_estimate: assumed n_g 1.5). Beat length 0.16 m would go with it.

## lit:gehl2017a (Optica 2017, Sandia cryogenic Si micro-disk modulators) - 5 components, 24 metrics, 25 attributes

- `cmp_lit_gehl2017a_mdm_3x_long_p_path` (`modulator.ring`, main device: 3.5 um disk, 3x doping, Fig. 3(a) layout):
  19 rows: Q about 4100 (300 K, 0 V, measured) and about 3900 at 4.8 K (derived from the printed 5 % drop);
  resonance-shift efficiency 35-50 pm/V at 300 K and 4.8 K, about 70 pm/V at 0.35 V (300 K) and nearly 200 pm/V at
  0.85 V (4.8 K); 3-dB EO bandwidth 4.5 GHz at 4.8 K (Fig. 8(b), wire-bonded) and > 20 GHz at 300 K (Fig. 7(b), RF
  probes); data rates 10 Gb/s at 4.8 K and 300 K, 5 and 1 Gb/s at 4.8 K (BER 1e-9 passed); 1.8 Vpp drive at -1.8 V;
  eye ER 3.9-4.7 dB; FSR about 86 nm (simulated); optical heating onset about -10 dBm (`power_handling_dbm`,
  reference plane not stated); radius 1.75 um (derived), 250 nm Si, 3 um BOX (design).
- `cmp_lit_gehl2017a_mdm_3x_long_n_path`, `_mdm_2x`, `_mdm_1x`: preliminary devices of Fig. 8(a) near 4 K with the
  opposite dopant layout: 3-dB bandwidths 1.7 GHz, 350 MHz, 330 MHz. Sibling designs (doping / layout) with their own
  result, so separate rows; disk diameter not stated for them (no geometry rows).
- `cmp_lit_gehl2017a_si_taper_edge` (`fiber_chip_coupler.edge`): 6 dB per taper (`loopback_half`, derived from the
  printed 12 dB total "equivalent to 6 dB per taper", UHNA fibers) and 6-8 dB per taper (Methods, scope
  `unspecified`, author_estimate: isolation method / origin not stated). C band inferred from the resonances (about
  1538-1551 nm, Fig. 5).
- Device identity: Figs. 5, 6, 8(b) ("the device from Fig. 6(b)") and 7(b) / 9-11 ("the device of Fig. 7(b)") are one
  device; p.7 ties the 4.5 GHz cutoff to the 10 Gb/s operation. Q wavelengths (1551.0 / 1538.2 nm) read off Fig. 5
  axes, `wavelength_inferred` true.
- Not entered: 12.8 nm resonance blue-shift on cooling (thermal_drift_pm_per_k is not allowed for modulators and the
  shift is not linear; notes); forward-current turn-on 0.35 / 0.85 V and the about 20 % turn-on reduction of the 3x
  device (no modulator parameter); BER power penalties 0.5 / 0.9 / 4.3 dB (no parameter; notes); pad capacitance of
  the order of 100 fF and wire-bond 1-2 nH (pads, not the device; notes); Q of "similar" standard-doped devices about
  75 % higher (device not identified; note on `_mdm_1x`); resonance dip depth from the Fig. 5 colour maps (too coarse
  to read); doping concentrations and the 150 nm depletion depth (finite-element estimates, notes only); leakage
  current "of the order of 1 nA or less" (general statement); 300 K / 100 K cutoffs of Fig. 8(b) (not printed).
- Fab: `org_sandia_national_laboratories` on all 5 rows: first-person fabrication ("we fabricated modulators with
  three different doping levels", p.3; "we fabricated devices with different offsets", p.5) in "our unmodified silicon
  photonics process", all authors at Sandia. No process name printed (unlike lit:gehl2017, which names MESA), so
  `process_name` empty; no facility.
- Attributes: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration monolithic (derose2012
  Sandia precedent), temperature_class cryogenic, substrate, electrode_metal on all 4 modulator rows; modulation_format
  on the main row. electrode_type and drive not entered (not stated).
- Registry gaps: (1) resonance shift between two temperatures for modulators, 12.8 nm 300 K -> 4.8 K, p.4 Sec. 4
  (proposed: allow `thermal_drift_pm_per_k` for modulator, or a `temperature_shift_nm` with the temperature pair in
  condition); (2) diode turn-on voltage for modulators / photodetectors, 0.35 V (300 K) and 0.85 V (4.8 K), p.4
  Fig. 6 (proposed `turn_on_voltage_v`: forward voltage at which current starts to flow, criterion in condition);
  (3) BER power penalty, 0.9 dB (5 Gb/s) and 4.3 dB (10 Gb/s) at BER 1e-9 on cooling, p.6-7 (proposed
  `power_penalty_db`, reference condition in condition).

## lit:malik2013b (IPC 2013, Ge-on-Si mid-IR waveguides and MZI) - 3 components, 16 metrics

- `cmp_lit_malik2013b_ge_wg_2um`: 2.9764 dB/cm at 5.3 um TE (slope printed in Fig. 3(b)), 3-4 dB/cm over 5.2-5.4 um
  (text), width 2.25 um, Ge 2 um.
- `cmp_lit_malik2013b_ge_wg_1um`: 7.7683 dB/cm at 3.74 um TE (Fig. 3(a)), 7-8 dB/cm over 3.7-3.8 um, width 2 um,
  Ge 1 um. TE is stated in the one sentence that gives both losses; applied to both rows.
- `cmp_lit_malik2013b_ge_mzi_dl130um` (`wdm.cascaded_mzi`, single unbalanced MZI as in the merged adar1994a /
  arafat2024 rows): ER about 20 dB at 5321 nm (text + Fig. 4), FSR about 25 nm (Fig. 4 read), n_stages 1, path
  difference 130 um, MMI width 25 um, lengths 235 / 930 um (1x2 / 2x2), port width 10 um (FIMMWAVE design).
- Not entered: MZI insertion loss ("within the measurement accuracy"); Fig. 1 SEM widths 2.59 / 2.68 um (which Ge
  thickness the SEM shows is not stated; notes); MMI devices alone (design-only geometry with no own performance; on
  the MZI row); threading dislocation densities (material, notes).
- Fab empty (same reading as merged lit:malik2013): Ge grown "at imec on 200mm wafers" (film growth, note), patterning
  passive with no org. The text's "1x1 MMI" in the MZI sentence is noted as printed.
- Judgment call: the MZI Ge thickness is not stated; core_material says so (the 5.2-5.4 um waveguides are 2 um Ge).
  Platform `other` (no Ge-on-Si enum value), as for lit:malik2013.

## Missing orgs

- Semrock Corporation (lit:soller2005 p.9 acknowledgment): supplier of the Bragg gratings; not a fab role under the
  rules (supply statement only), listed for the org round only if wanted.
- No missing fab / facility orgs otherwise.
