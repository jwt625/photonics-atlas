# lit_664 batch report

Distilled 2026-12-19. Papers: lit:roberts2005, lit:rakowski2018, lit:rao2017a. Result: 7 components, 28 metric rows,
12 attribute rows. Page-1 titles match the source rows for all three; none is a correction or erratum. Values in rakowski2018 were read from 200-400 dpi page renders
(two-column text layer interleaved with figure text). `merge_component_staging.py data/_staging/components/lit_664
--dry-run`: 0 errors (the 5 warnings concern merged rows of other papers).

## lit:roberts2005 (Optics Express 2005, hollow-core photonic crystal fibre loss limit)

Components: 3 (`waveguide_platform.straight`, platform `other`, fibre rows as in the birks2012 / johnson2001a
precedents). Metric rows: 3.

- `cmp_lit_roberts2005_hcpcf_19cell_20um` (fibre of Fig. 1(a), 20 um core, 19 cells, 3.9 um pitch): m1
  prop_loss 2 dB/km -> 2e-5 dB/cm, `derived`, method `indirect`, 1550 nm; integral of the angular-resolved side-scatter
  measurement (p.6 Sec. 3.2, Fig. 3).
- `cmp_lit_roberts2005_hcpcf_19cell_1p2db` (best fibre, "very similar" to Fig. 1(a)): m1 1.2 dB/km -> 1.2e-5 dB/cm at
  1620 nm, `statistic best`, `derived`, method `unspecified` (p.2, p.8 Sec. 4.2, p.9).
- `cmp_lit_roberts2005_hcpcf_7cell_550nm`: m1 700 dB/km -> 0.007 dB/cm at 550 nm, cut-back (>= 50 m), `derived`
  (p.7 Fig. 4 caption).

Values not entered and why:
- 1.7 dB/km at 1565 nm (cut-back) of the Fig. 1(a) fibre and the earlier 13 dB/km: cited (refs. 5 and 3, the authors'
  own earlier work); in component notes only.
- Fig. 4 points of the other 7-cell fibres (about 20 to 1300 dB/km over 450-1600 nm): unlabelled plot points of several
  fibres with no identity per point; fitted log-log slope -3.07 has no registry parameter.
- Fig. 5 / Sec. 4 projections (0.75 dB/km at 1960 nm for a 21 % larger fibre, ~0.2 dB/km at 1620 nm and 0.13 dB/km at
  1900 nm for a plausible design, ~0.03 dB/km with higher surface tension, factor-2 technological improvement): model
  extrapolations for fibres not made, no design specified; not entered (noted on the 1.2 dB/km row).
- AFM roughness spectrum, fitted surface tension ~1.0 J/m2, 0.7 J/m2 from capillary drawing, ~0.1 nm rms (theory):
  material / process properties, no registry parameter.
- Calculated fraction of light in air (99.5 % / 99.8 %) and F-factor scalings: model quantities; 99.5 % kept in
  core_material text only.

Fab / facility: empty. Authors at BlazePhotonics Ltd and the University of Bath (p.1); "our fibres" with two orgs is
not one unambiguous fabricating org. Missing org (only if a fab is ever assigned): "BlazePhotonics Ltd" as printed,
p.1 affiliation line (not in organizations.csv / org_aliases.csv).

Judgment calls:
- Transmission-fibre scope: kept under the birks2012 / johnson2001a precedent (fibre rows as
  `waveguide_platform.straight`, platform `other`); the km-length fibre scope question is already on the owner list.
  If the coordinator rules fibres out, delete all three rows.
- 2 dB/km scatter integral entered as a propagation loss (the paper equates it with the net attenuation and compares it
  with the cut-back value); method `indirect`.

Registry gaps: fibre core diameter / cladding pitch for `waveguide_platform` (20 um core, 3.9 um pitch, p.6 Sec. 3.2;
proposal `core_radius_um` already raised in lit_590), attenuation wavelength-scaling exponent (-3.07, p.7 Fig. 4; not
proposed, single use).

## lit:rakowski2018 (VLSI Technology 2018, imec hybrid 14nm FinFET / SiPh optical I/O)

Components: 5. Metric rows: 25. Attribute rows: 12.

- `cmp_lit_rakowski2018_si_rm_r7p5` (`modulator.ring`, soi): 14 rows. Radius 7.5 um `design_target`; 45 fF and 30 GHz
  `author_estimate` (printed as device properties, origin not stated); 40 Gb/s NRZ (PRBS31, 0.8 V) data rate, dynamic ER
  4.2 dB, IL 3.9 dB (scope `unspecified`), 0.154 pJ/bit (`derived` from 154 fJ/bit); 52 Gb/s (PRBS7, 0.9 V) data
  rate, ER 4.7 dB, 0.195 pJ/bit (Fig. 4 table); fiber-coupled OMA -4.2 dBm (32 Gb/s loop-back, 13 dBm laser); static
  dip depth 20-23 dB and 1 Vpp static ER ~9.6 dB read off Fig. 2(c).
- `cmp_lit_rakowski2018_si_rm_wdm4` (`modulator.ring`, 4 cascaded rings): 5 rows. 40 Gb/s per channel at 1332-1338 nm;
  heater tuning 11 mW/nm stored as `tuning_power_mw` 11 (power per nm, condition); static dip depths 14.5-20 dB,
  off-resonance level ~12 dB (scope `unspecified`), FSR ~9.1 nm read off Fig. 7.
- `cmp_lit_rakowski2018_ge_wpd` (`photodetector.ge_waveguide`, soi): 4 rows. 0.9 A/W, 50 GHz, 30 fF
  `author_estimate`; 40 Gb/s NRZ with the FinFET TIA `measured`.
- `cmp_lit_rakowski2018_gc_vgroove` (`fiber_chip_coupler.grating`, soi): 3 rows. 4.5 dB fiber-to-chip coupling loss
  `per_coupler`, method `unspecified`, `measured`; V-groove array pitch 250 um and 12 channels `design_target`.

Values not entered and why:
- Transmitter penalty 9 dB (40 Gb/s) and ~11 dB minimum at 1 Vpp (Fig. 2(c)): no registry parameter (registry gap;
  proposal `transmitter_penalty_db`, modulator: OMA-based TP = OMA/(2 Pin) at the stated rate and swing).
- Receiver OMA sensitivity -10.3 dBm (40 Gb/s, SNR > 9, waveguide-referred; p.1 Results, Fig. 5, Table I) and RX OMA
  -6.2 dBm in the loop-back: no registry parameter (registry gap; proposal `rx_sensitivity_oma_dbm`, photodetector:
  OMA at the stated rate and criterion, reference plane in ref_plane).
- TIA power 75 fJ/bit, TIA gain 1.6 kOhm / 26 GHz (design), driver design swing 1.6 VDD, microbump pitch 50 um / 30 um
  pads / < 30 fF, electrical jitter and SNR values, link margin 2 dB, I/O bandwidth density 1.6 Tb/s/mm2: electronics,
  assembly or link-level quantities, no component row.
- TX / RX unit-cell areas (0.015 / 0.01 mm2) and the 0.1 mm2 WDM transmitter: cell / transmitter areas including
  microbump interfaces, not the device footprint; in notes.
- Ge PD dimensions "15x2 um2": length / width assignment not printed; in core_material only.
- Fig. 2(c) dc resonance shift versus bias (about 90 pm from -2.0 V to +0.5 V by eye): not printed; a pm/V value would
  be our own figure arithmetic.
- Fig. 4 ER 5.2 dB at 40 Gb/s: conflicts with the 4.2 dB in the text, Table I and the Fig. 6 table; 4.2 dB kept, 5.2 dB
  in the row note.
- Table I comparison columns [3]-[7]: other works (rule 3).

Fab / facility: empty on all rows. "manufactured on 300mm SOI wafers in an R&D CMOS fab [2]" names no org (passive,
no org); all authors at imec (one now at GlobalFoundries). process_name "28nm SOI" as printed in Table I for this work's
SiPh technology (node wording without a foundry, kept with a note). The 14nm FinFET CMOS chips (GlobalFoundries 14LPP)
are electronics, not component rows; 14LPP appears only in the driver attribute. No missing orgs.

Judgment calls:
- WDM transmitter as its own `modulator.ring` row (four cascaded rings on one bus, own data and tuning results; ring
  dimensions not printed, so not merged into the single-ring row).
- Fig. 7 FSR: the two dips that move with heater H5 are taken as adjacent orders of one ring (~9.1 nm); drop the row if
  the auditor reads the trace differently.
- Grating-coupler loss scoped `per_coupler` because the paper prints it as the fiber-to-chip coupling loss of the
  assembly; isolation method not stated.
- Attributes: drive `differential` (Fig. 2(a) anode / cathode stages), integration `foundry_native` (`derived`); no
  `electrode_type`, `vpi_convention` or `temperature_class` (not stated).

## lit:rao2017a (IEEE JSTQE 2018, invited review "Compact Lithium Niobate Electrooptic Modulators")

Components: 0. Metric rows: 0. Attribute rows: 0.

The paper is a review. Every device value is cited: propagation losses (Sec. II-B, Table I), the summary charts of OER,
loss, Vpi / VpiL, tunability, bandwidth, OOK rates and SFDR (Figs. 9, 11-13, 15-17) and the reproduced figures
(Figs. 3-7, 10, 14), including the authors' own CREOL work (refs. [73], [84], [92], [97], [99], [102]; rule 3 and the
own-earlier-work ruling). The authors' own content is design illustration: COMSOL effective index / LN confinement
versus rib index (Fig. 18), bend loss per 90 deg versus radius for two rib-loaded guides (Fig. 19, curves only; rib
height not fixed), field per volt versus electrode gap (Fig. 20) and EO S21 roll-off maps for generic 2 cm / 10 cm
electrodes (Fig. 21). No modulator design with a stated geometry and performance is given, so no `design` row and no
attributes (zhu2021 and kovach2020 review precedents). No orgs, no registry gaps.

## Privacy and rights check

No e-mail addresses, postal addresses or download stamps copied; facts and locators only.
