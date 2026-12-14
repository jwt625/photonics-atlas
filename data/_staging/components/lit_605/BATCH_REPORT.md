# lit_605 batch report (2026-12-13)

Papers: lit:coldren2011, lit:yuan2020, lit:kobayashi2009, lit:fujioka2010. Page-1 titles match the source rows (all
four are the listed JLT papers; no correction or erratum). No existing component rows for these papers.
Dry run: `merge_component_staging.py data/_staging/components/lit_605 --dry-run` -> +21 components, +130 metrics,
+20 attributes, 0 errors. Helper scripts: session scratchpad `lit_605/` (build.py, crop.py, curve.py).

| paper | components | metrics | attributes |
|---|---|---|---|
| coldren2011 | 1 (design) | 9 | 0 |
| yuan2020 | 1 | 25 | 0 |
| kobayashi2009 | 7 (1 laser, 1 transition, 5 EAM incl. 3 test EAMs) | 27 | 20 |
| fujioka2010 | 12 (1 laser, 1 chip-chip coupler, 9 transitions, 1 waveguide) | 69 | 0 |

## coldren2011 (invited tutorial, 17 p.)

- Entered: `cmp_lit_coldren2011_mode_transformer` (fiber_chip_coupler.edge, row_kind design): the Fig. 11 lateral-taper
  mode transformer is the only quantitative item the tutorial shows without a citation to earlier work. Simulated
  peak coupling loss about 0.3 dB and 1-dB lateral tolerance about +/-1.3 um read from the Fig. 11 curve (pixel read
  of the page render), the figure label "propagation loss ~0.8 dB" (author_estimate, origin not stated), and the
  labelled taper geometry (0.4 um tip, 300 um and 50 um tapers, 3 / 4 / 1.3 um widths).
- Not entered (cited to earlier work, mostly the authors' own; rule on cited values): Fig. 10 waveguide-transition
  simulations [14]; Fig. 13 compact 3 dB MMI (2 um, 45 um) [37]; Fig. 18 QWI SGDBR-EAM transmitter (32 GHz, 20 dB/V,
  ER at 2.5 Vpp) [53]; Fig. 19 SOA-PIN / TW-EAM wavelength converter [12]; Fig. 20 PD-MZ wavelength converter [13];
  Fig. 21 lattice filter [37], [54]; MOTOR chip (2 W per channel, insertion loss, crosstalk, power penalty) [7], [14];
  Fig. 40 coherent receiver link (SFDR 122 dB Hz^(2/3)) [70], [71]; Fig. 42 OPLL offset locking [72]; Infinera and
  Bell Labs PICs (Figs. 24-25, 33-37) [57]-[67]; early-work figures (Figs. 2-6) and SGDBR linewidths 1-3 MHz.
- Not entered (no number or not a component value): Fig. 12 MMI design example (no labelled values); Fig. 14 variable
  coupler (only "nearly full extinction"; its origin is tied to refs. [38], [39]); Fig. 41 linewidth vs loop delay
  (theory); "coupling loss ~5 dB to <1 dB" sentence (generic, not tied to a device).
- Fab / facility: none on the design row. The acknowledgment footnote names "the UCSB nanofabrication facility"
  (`org_ucsb_nanofabrication_facility` exists) but no fabricated device of this paper carries values.

## yuan2020 (Si-Ge waveguide SACM APD)

- `cmp_lit_yuan2020_sige_sacm_apd` (photodetector.apd, soi; fab `org_astar_ime`: "fabrication process was finished
  by Institute of Microelectronics (IME), Singapore", p.7-8 Sec. III).
- Metrics: breakdown about 10 V (text; figure axis negative, range in condition), gain > 15 (bias read about -10 V
  from Fig. 2(a)), 3-dB bandwidth 26.0 / 24.6 GHz and GBP 282.4 / 241.1 GHz at 30 / 90 C, enhanced GBP 414.5 GHz at
  30 C, internal QE about 56 / 60 / 100 % at 23 / 30 / 90 C, responsivity 0.69 / 1.26 A/W (Fig. 7(b) read), dark
  current at -1 / -2 / -3 V at 23 and 90 C (Fig. 4(b) points, log-axis read +/-20 %), 64 Gb/s PAM4 and 32 Gb/s NRZ
  open eyes at 90 C, Ge mesa 4 x 10 um x 400 nm, SOI 220 nm, BOX 3 um.
- Not entered: TM grating-coupler loss about 15 dB (cited to ref. [13], the group's earlier paper); Table I and
  Fig. 3 values of other APDs (refs. [26]-[35]); Fig. 3(b)-(d) and Fig. 7(c) calculations; "~300 GHz" enhanced GBP
  (no temperature stated, Sec. II-D); Si charge 50 nm / multiplication 100 nm thicknesses (no parameter; in
  core_material).
- Registry gaps (values in component notes):
  - breakdown-voltage temperature coefficient 4.2 mV/C (p.2-3, Fig. 2(c), Table I) -> proposed
    `breakdown_temp_coefficient_mv_per_k` (photodetector): change of the avalanche breakdown voltage per kelvin,
    magnitude as printed, temperature range in condition.
  - bandwidth and GBP temperature coefficients -0.09 %/C and -0.24 %/C (p.5 Sec. II-D) -> proposed
    `bandwidth_temp_coefficient_pct_per_k` (photodetector), quantity (3-dB bandwidth or GBP) in condition.
  - dark-current activation energy 0.4 eV (p.5 Sec. II-C, Fig. 4(b)) -> proposed `activation_energy_ev`
    (photodetector), bias range in condition.
  - capacitance density about 0.8 fF/um2 at -10 V (p.3) -> proposed `capacitance_density_ff_per_um2`; not converted
    to capacitance_ff because the junction area is not stated.
  - impulse-response FWHM about 14.5 ps at 90 C (p.5) -> proposed `impulse_response_fwhm_ps` (photodetector).

## kobayashi2009 (uncooled 10 / 40 Gb/s InGaAlAs EML, butt joint)

- Fab `org_ntt` on all rows: "We fabricated the EML" (abstract p.1; Sec. III p.4) and all authors at NTT Photonics
  Laboratories (alias of `org_ntt`). No facility.
- `dfb_ld` (laser.dfb): threshold 18 mA and 18 mW at 150 mA (25 C), lasing 1540.7 nm (-30 C) / 1555.6 nm (110 C),
  0.106 nm/C as 106 pm/K (derived), SMSR > 40 dB, 450 um, ridge about 2.0 um.
- `ld_eam_butt_joint` (waveguide_platform.transition): calculated LD-EAM coupling efficiency 98.9 % (simulated).
- `eam_200um` / `eam_150um` (modulator.eam): bandwidth > 25 GHz / 39 GHz (Fig. 9), > 20 GHz from -25 to 100 C
  (200 um, Fig. 10 biases in condition), static ER > 14 dB (-30 to 100 C, 200 um), dynamic ER > 9 dB at 10 Gb/s
  (2.5 Vpp) and > 8.2 dB at 40 Gb/s (2.0 Vpp), data rates, drive swings, length, ridge width; attributes
  eo_material inp_mqw, eo_effect qcse, integration monolithic, drive not_applicable, temperature_class elevated,
  substrate n-InP, modulation_format.
- `test_eam_8qw_61mev` / `_170mev` / `_250mev` (modulator.eam, test structures): static ER about 17 dB (saturated) and
  > 20 dB (not saturated) at 100 nm detuning (Sec. II-B, Fig. 4).
- Not entered: Fabry-Perot test lasers (Figs. 2-3, curves only); calculated chirp (Fig. 6), Al content (Fig. 7),
  calculated capacitance / bandwidth vs length (Fig. 8); Fig. 11(a) efficiencies for other ridge widths; return loss
  (Fig. 9); measured chirp parameter about -0.5 at 40 C and Vb -2.6 V (in condition text only); power penalties
  (in condition text); per-temperature DER points of Fig. 20 (text bounds entered); butterfly-module coupling
  efficiency about 75 % (optics not described; in the laser notes).
- Registry gap: EAM chirp parameter (alpha) about -0.5 at Vb -2.6 V, 40 C (p.5 Sec. IV, Fig. 16) -> proposed
  `chirp_alpha` (modulator), bias and temperature in condition, sign as printed.

## fujioka2010 (hybrid SOA + Si two-ring tunable laser module)

- Fab `org_nec` on all rows (borderline, see judgment calls). No facility. SOA: commercial, vendor not named.
- `tunable_laser_module` (laser.tunable, platform other): +8 dBm fiber-coupled at 1 W module power (70 C module,
  40 C chip), SOA chip about 0.3 W at 200 mA, 25 mW heater power for the full C band, simulated about 23.5 mW per ring
  for 2 pi (Fig. 5 read), SMSR > 40 dB, ring FSRs 623 GHz (measured lasing spacing) and 564 GHz (design), tuning span
  about 35 nm (1531-1566 nm, Fig. 8 read), about 10.3 mW at 250 mA and threshold about 50 mA (Fig. 9(b) read),
  chip and Si-circuit footprints, SOA section lengths (specification).
- `soa_sion_butt` (chip_chip_coupler.butt, sion): 1 dB coupling loss (experiment) and 1 dB typical (passive flip
  chip), reflection < 10^-3 as > 30 dB (derived), SiON core 1.4 x 1.5 um.
- `sion_si_taper_h<H>_w<W>` (9 rows, waveguide_platform.transition, test structures): Table I spot-size conversion
  loss (TE, cutback fit) and tip reflectivity bound converted to back_reflection_db (gt, derived), tip size, 200 um.
- `si_wire_450x220` (waveguide_platform.straight): group index 4.19 (author_estimate, origin not stated), 5 um
  minimum bend radius, 450 x 220 nm.
- Not entered: module lens + isolator coupling (2 dB loss, 40 dB return loss; bulk optics, kept in the laser notes);
  Fig. 3 calculated reflection spectra (FSR about 500 GHz, Q 1000 are calculation inputs); full L-band tuning (no
  values); Fig. 10 curves beyond the printed 1 W and 0.3 W; SOA "about 2 um spot size" (vendor property; spot size
  vs MFD definition not given).

## Judgment calls for the auditor

1. coldren2011 Fig. 11 entered as a design row although the tutorial reuses the MOTOR-chip layer stack of ref. [14];
   the figure itself is not cited. Alternative: 0 rows for coldren2011.
2. coldren2011 Fig. 11 "propagation loss ~0.8 dB" entered as insertion_loss_db scope unspecified, author_estimate;
   alternative: notes only.
3. kobayashi2009 values kept although the same group published 10 Gb/s and 40 Gb/s uncooled BJ EML letters in 2009
   (refs. [20], [22]); this paper does not say its figures are reproduced from them (journal extension).
4. kobayashi2009 one DFB laser row shared by the two EAM-length variants (the paper does not say which variant gave
   the laser values); 200 um and 150 um EAMs as separate modulator rows.
5. kobayashi2009 three 8-well test EAMs entered as test-structure modulator rows (only static ER each).
6. kobayashi2009 eo_effect qcse (the paper describes MQW excitonic electroabsorption without naming QCSE);
   temperature_class elevated for operation from -25 to 100 C.
7. fujioka2010 fab `org_nec`: first-person fabrication, all authors at NEC Green Innovation Laboratories (two also
   with PETRA, one since moved to AIST); PETRA is the project association named in the funding footnote. Borderline.
8. fujioka2010 nine Table I tip sizes as nine transition rows (sibling designs); tip sizes `design_target` though the
   odd values may be measured; reflection bound converted to back_reflection_db gt with TE polarization per the
   table title (measurement used scrambled polarization, stated in condition).
9. fujioka2010 Vernier ring FSRs on the laser row (intracavity-filter FSR), group index on a separate Si wire row;
   no separate resonator.ring rows.
10. yuan2020 avalanche_gain bias -10 V read from Fig. 2(a) (the text gives no bias for "gain > 15").

## Missing orgs

None. Orgs used: `org_ntt` (alias "NTT Photonics Laboratories"), `org_astar_ime`, `org_nec`.
