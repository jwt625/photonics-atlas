# lit_409 batch report

Distilled 2026-12-02 (contract v7). Papers: lit:bogaerts2020a, lit:alexander2018, lit:pernice2012c, lit:wang2019d,
lit:li2013e. All five cached texts match their source rows (page-1 titles checked); none is a correction or another
paper. alexander2018 and pernice2012c are arXiv preprints of the journal papers (noted on the rows). Values were checked
against the page renders (alexander2018 p.2, p.7, p.9 with Fig. S3 panels enlarged; pernice2012c p.7-8; wang2019d p.2,
p.4).

Validation: `merge_component_staging.py data/_staging/components/lit_409 --dry-run` -> +10 components, +65 metrics,
0 errors (the three warnings are on unrelated merged rows: guo2024a, ni2025b, yang2018c).

| paper | components | metric rows |
|---|---|---|
| bogaerts2020a | 0 | 0 |
| alexander2018 | 6 | 38 |
| pernice2012c | 2 | 9 |
| wang2019d | 2 | 18 |
| li2013e | 0 | 0 |
| total | 10 | 65 |

## lit:bogaerts2020a (Programmable photonics, JSTQE 2020, invited) - 0 rows

Perspective / techno-economic paper. Device numbers are cited (Si waveguide loss < 1 dB/cm refs. [30]-[32]; heater /
MEMS / LC time constants 10-100 us; refs. throughout). Own content is the cost model (Tables I-III, Eq. 1-3, Figs. 5-7:
NRE, wafer and packaging cost assumptions, 80 % yield assumption) and qualitative application discussion: no component
values. No registry proposal.

## lit:alexander2018 (PZT-on-SiN Pockels modulators, Nat. Commun. 2018; arXiv v2 with SI) - 6 components / 38 metrics

- `cmp_lit_alexander2018_pzt_sin_wire_cband`: PZT-covered SiN wire spirals (1400 nm, PZT about 125 nm, RIE/HF planarized):
  5-6 dB/cm measured cutback at 1550 nm (p.9, 'estimated' quoted); before-PZT 1.3 dB/cm read off Fig. S3(c); PZT
  confinement 23 % (simulated); width, PZT thickness (layer2_thickness_nm), SiN 330 nm, BOX 3.3 um.
- `cmp_lit_alexander2018_pzt_sin_rib_cband`: rib set (220 nm partial etch): no printed loss, Fig. S3(b) reads 6.3 dB/cm
  after / 1.3 dB/cm before PZT at 1550 nm; confinement 23 %; geometry.
- `cmp_lit_alexander2018_pzt_sin_wg_oband_cmp`: CMP-planarized O-band sets (800 nm, PZT 150 nm, 3 samples): about
  1 dB/cm best (p.1 / p.2 / p.9 statements, one row, 1260-1360 nm), per-sample Fig. S3(e) reads at 1310 nm (0.55 / 1.4 /
  0.8 dB/cm); confinement 30 %; width, PZT thickness.
- `cmp_lit_alexander2018_sin_wg_oband_nopzt`: separate no-PZT sample of Fig. S3(e), about 0.36 dB/cm at 1310 nm
  (figure read), platform sin.
- `cmp_lit_alexander2018_pzt_ring_r100_cband` / `_pzt_ring_r40_oband` (resonator.ring): loaded Q 2230 / 1820, FSR
  about 1.7 / 3.27 nm, DC Pockels tuning -13.4 (and stabilized -13.5 after poling, Fig. 2) / -10 pm/V (D643 precedent:
  tuning stays on the ring row), radius 100 / 40 um, SEM-labelled widths and SiN thickness.

Not entered: all modulator metrics (rule 2; EO-atlas candidate, alexander2018 is in the EO atlas candidates.csv but not
in devices.csv): VpiL 3.3 / 3.19 / 4.76 V cm, Vpi 47.6 V (MZI), r_eff 61 / 67 / 70 pm/V, EO 3-dB bandwidth about 33 GHz
(rings) / 27 GHz (MZI), 40 Gb/s eyes, 3.1 dB extinction at 10 Gb/s (and the 3.4 dB ball-park estimate), Fig. 4 / Fig. S5
optimization (simulated alpha, VpiL, VpiL alpha about 2 V dB). The MZI modulator (1 mm electrodes) has only modulator
values: no row. 'Before PZT deposition as low as 0.5 dB/cm' (p.9): not entered, rib vs wire set not stated (D159),
bound in component notes. Grating couplers: no values. Poling field and intermediate-layer thickness in notes only.

Fab / facility: none. The SiN was patterned with 193 nm DUV 'in a CMOS pilot line' (p.1-2) without an org; PZT and
contacts in the passive voice; the acknowledgment thanks a person for overseeing the SiN chip fabrication (no org).
`process_name` empty ('CMOS pilot line' names no node or flow).

## lit:pernice2012c (Photonic non-volatile memories using PCMs, APL 2012; arXiv preprint) - 2 components / 9 metrics

Design-only proposal (CMT, FDTD, COMSOL mode and heat-transfer simulations): both rows `row_kind: design`, platform sin.

- `cmp_lit_pernice2012c_gst_sin_ring_r10` (resonator.ring): Q 9400 (CMT, critically coupled, 1546 nm), linewidth
  160 pm, FSR 48.2 nm (all simulated), R 10 um, 700 x 330 nm.
- `cmp_lit_pernice2012c_gst_cell` (phase_shifter.phase_change, D396 cross-note): > 10 dB state extinction (0 -> 90 %
  transmission, simulated, 1546 nm inferred from Fig. 2(c)), thermal ringdown 547 ps (thermal_time_constant_us
  0.000547, simulated, 5 nm GST), GST section 0.5 um.

Not entered: 3 dB/cm SiN loss (model input cited from ref. [18], rule 3); crystallization write energy < 5.4 pJ (optical
600 fs pulse at 700 nm; `switching_energy_pj` excludes optical pump-pulse energy: registry gap); 'multi-GHz' operation
(no number); multi-level count (not printed); Fig. 3(c) thickness sweep (no printed values).

## lit:wang2019d (Low-voltage Si-Ge APD, JLT 2020, HP Labs) - 2 components / 18 metrics

- `cmp_lit_wang2019d_apd_w4_l10` (photodetector.apd, soi from the Fig. 2 schematic): breakdown -10 V (Fig. 4, sign as
  printed); dark current < 1 uA at <= 9 V reverse (derived, uA -> nA); gains 5.2 / 6.9 / 10.4 at -5 / -7 / -9 V; 60 Gb/s
  PAM4 open eyes at the three biases; 50 Gb/s PAM4 with the BER / sensitivity in the condition; k = 0.08
  (author_estimate, model fit with assumed TIA / ECP inputs; huang2016b precedent); Rs 10 ohm (S11 fit, measured);
  unity-gain responsivity 0.75 A/W (Table I model parameter, author_estimate, ref_plane unspecified); no gain
  saturation below 0 dBm (saturation_power_dbm 0, qualifier ge); absorber 4 x 10 um (device naming), Ge 400 nm and n+ Si
  220 nm (Fig. 2 labels).
- `cmp_lit_wang2019d_input_gc` (fiber_chip_coupler.grating): about 12 dB insertion loss, per_coupler, author_estimate
  (origin not stated), platform empty (D422).

Not entered: 25 GHz bandwidth at gains 5-10 and 276 GHz GBP, 25 Gb/s NRZ, -25 dBm at 12.5 Gb/s (attributed to the
authors' ref. [5], D259 / D408; that paper is lit:huang2016b); tau_m 0.58 ps (from the cited GBP); punch-through about
-2 V (no parameter); Table I circuit elements other than Rs (Cd, Ca, Cp, Rd, Rl, Ra, La, Lp: model elements, not a
device capacitance); receiver sensitivities as standalone values (D851) and the Sec. IV-V analyses (assumed RIN, ER,
TIA, CMOS coefficients; Tables II-III, Figs. 11-13); RIN -137.6 dB/Hz and 6 uA thermal noise (setup); 25 GHz MZM
(~6 dB IL), EDFA, filter (setup, rule 13).

Fab / facility: none stated in this paper (D80b; lit:huang2016b names A*STAR IME for the same device, not carried over).

## lit:li2013e (Diode-pumped wideband TDFAs, 1800-2050 nm, OE 2013) - 0 rows

Fiber amplifier (purchased OFS TmDF200 gain fiber, core-pumped by two FP laser diodes): out of scope (D80f). Gain up to
36 dB, NF 4.5-7 dB, > 100 mW, 40 % / ~55 % slope efficiency, OSNR not entered. The 1570 / 2000 nm filter-based WDM
couplers and isolators (unnamed vendor) stay out by the li2013c precedent (D855): they are build parts of the
out-of-scope amplifier; the isolator + WDM pair at the input is quoted as 'a total insertion loss of ~1.5 dB in the
1840-2050 nm region' (p.4) and the WDM coupler's signal loss is plotted in the Fig. 3(a) inset (rising steeply below
1840 nm). Seed sources, pumps, power meter and OSA are setup (rule 13).

## Judgment calls for the auditor

1. alexander2018 platform `other` for PZT-covered SiN (PZT carries about 23-30 % of the mode, no registry value; BTO has
   `bto_on_sin`). The C-band before-PZT loss reads are conditions on the same spiral rows (cheung2022 / tobing2026
   precedent), while the separate no-PZT O-band sample is its own `sin` row.
2. alexander2018 figure reads (Fig. S3(b), (c), (e)): rib after / before PZT, wire before PZT, three O-band samples and
   the no-PZT sample, all at the caption wavelengths (1550 / 1310 nm), uncertainty in notes.
3. alexander2018 geometry conflicts kept with notes (D417): C-band ring width SEM 1 um vs 1200 nm in the Fig. 1
   schematic caption; O-band ring SiN 350 nm (Fig. S1f label) vs 330 nm (text).
4. pernice2012c FSR 48.2 nm with R 10 um at 1546 nm implies n_g about 0.8 (printed conflict kept, D417).
5. wang2019d platform `soi` from the Fig. 2 schematic (220 nm n+ Si on SiO2) although the text never names the wafer
   (D422 asks for a stated platform; the labelled figure is taken as the statement).
6. wang2019d `saturation_power_dbm` 0 with `ge` from 'gain saturation ... less than 0 dBm was not observed': gain
   saturation, not photocurrent compression; drop if the coordinator reads the parameter as photocurrent saturation only.
7. wang2019d grating coupler about 12 dB (author_estimate, scope per_coupler): like the huang2016b GC row (owner list,
   D683 / D933), a candidate for `exclude_values` in `config/benchmark.yaml`.
8. li2013e WDM coupler and isolator kept out (D855) although the WDM loss spectrum is plotted (Fig. 3(a) inset). If
   wanted: `wdm.other` + `nonreciprocal.isolator`, 1.5 dB approx combined (scope device_total, 1840-2050 nm,
   author_estimate) cannot be split between the two parts; the inset would give figure reads for the WDM alone.

## Missing orgs

None needed (no fab / facility statement in any paper of this batch).

## Registry gaps

- Optical write (pump-pulse) energy of an all-optical PCM cell: pernice2012c < 5.4 pJ (p.3), simulated. Proposed
  `optical_switching_energy_pj` (phase_shifter, switch_fabric): optical pulse energy delivered per state change, pulse
  width / wavelength in condition.
- `punch_through_voltage_v` (photodetector): wang2019d about -2 V (p.2, Fig. 4); already listed in D683.
- Electrode gap of an EO / Pockels ring or phase shifter (`electrode_gap_um` on resonator / phase_shifter):
  alexander2018 4.4 um (C-band ring, p.2, Fig. S1b) and 5.0 um (O-band ring, Fig. S1e); kept in core_material.
