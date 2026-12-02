# lit_380 batch report

Distilled 2026-12-02 under pic-component-distill (Contracts v4-v7). Papers: lit:krishnamoorthy2009, lit:robinson2008,
lit:mercante2018. All three cached texts match their source rows (page-1 titles checked). Dry-run
`merge_component_staging.py data/_staging/components/lit_380 --dry-run`: +2 components, +12 metrics, 0 errors (the two
warnings printed belong to other merged batches).

| paper | components | metric rows |
|---|---|---|
| krishnamoorthy2009 | 0 | 0 |
| robinson2008 | 0 | 0 |
| mercante2018 | 2 | 12 |

## lit:krishnamoorthy2009 (Proc. IEEE 2009, "Computer Systems Based on Silicon Photonic Interconnects")

0 rows. Vision / review paper (macrochip system concept, link budget, roadmap) with no photonic device of its own
measured; precedent D688 (fontaine2022), D781, D794 (shekhar2024).

Values not entered and why:
- OPxC 4 dB loss per hop with passive ball-in-pit alignment, 1 dB above active alignment (p.6 Sec. III-B): cited to
  ref. [37], the authors' own earlier paper (rule 3, D259 / D408).
- Table 3 expected link budget (modulator 4, waveguide 1 / 2 / 1, face-to-face coupler 1, mux 2.5, inter-layer coupler
  1.2, drop filter 0.1 / 1.5 dB; p.20) and 0.05 dB/cm "expected waveguide loss" (p.16): forecasts / requirements, no
  device (D781, D794). Table 4 energy-per-bit targets (p.20) and Fig. 23 roadmap: same.
- Ring modulator design (Fig. 18 / 19, p.16-17: radius ~5 um, doping > 1e18 cm-3, ~15 fF, ~100 um2, 2.9 dB loss,
  7.2 dB ER, > 11 GHz): simulated EO modulator, rule 2 (EO atlas); its ring is the modulator itself.
- Fig. 20 (p.18) simulated resonance shift vs width / Si thickness / etch-depth variation for a 0.4 x 0.3 um rib with
  0.2 um etch (up to ~5 nm for width and etch, ~14 nm for thickness over +/-10 nm): the ring of the modulator design;
  also `wavelength_sensitivity_width_pm_per_nm` is not allowed for `resonator` (see registry gaps).
- Generic statements without a specific design: FSR ~19 nm for a 5 um ring, total loss 0.05 dB for a 5 um ring with
  Q = 20000, carrier-injection tuning pi at ~1 mA / ~1 mW with ~2 dB extra loss (Fig. 21, a calculation for generic PIN
  diodes, plasma dispersion, i.e. EO domain), doped-Si resistor heater concept (Fig. 22) "on the order of 100 C/mW" and
  ~50 mW per pi "regardless of waveguide length" (p.19 simple thermal analysis, no dimensions). Not entered as
  generic, order-of-magnitude analysis (D794 "generic"); see judgment call J1.
- Metal-heater tuning > 100 mW for 6.4 nm (p.19): cited ref. [45]. Ring statistics sigma 0.4 nm (ref. [42]),
  1.3-4.0 nm spacing (ref. [43]), 7.5 nm 3-sigma width (ref. [44]); Ge PD responsivity / dark-current ranges (refs.
  [47]-[51]): cited (rule 3).
- Ge Franz-Keldysh modulator estimate (40 um x 0.5 um, ~7 dB ER, 3.5 dB IL, 30 fF, p.19) and QCSE device (p.20):
  modulators (rule 2) and hypothetical.
- Macrochip package demo (p.9): 4 x 4 bridge / island array placed within 3 um of ideal positions, microbump
  resistance < 100 mOhm, 18 um bumps on 45 um pitch: mechanical / electrical packaging of chips without optical
  components (no optical coupler measured); out of the component scope.

Missing fab / facility orgs: none (no rows).

## lit:robinson2008 (Opt. Express 2008, "First-principle derivation of gain in high-index-contrast waveguides")

0 rows. Theory paper (yariv2000 precedent in D781): confinement-factor derivation with mode-solver checks on
idealized index steps (n = 3.5 / 1.5, 3.48 / 1.46).

Values not entered and why:
- Optimized Si / SiO2 / Si horizontal slot design for a 10 nm slot: width ~940 nm, height ~340 nm, total confinement
  factor Gamma = 0.336 at 1.55 um (p.10 Sec. 6, Fig. 4(b)). Gamma here is the modal-gain / material-gain ratio
  (group index x energy confinement, Eq. (15)) that the paper says can exceed 1; the registry
  `confinement_factor_pct` definition excludes factors that can exceed 100 %. Without a performance metric the
  design is geometry-only (rule 9). Registry gap G1.
- Section 3 example (two 500 x 250 nm rails, 50 nm slot, 1.5 um): Gamma 0.4328 (Eq. (15)) vs 0.4368 (numerical)
  (p.7): same parameter issue (G1).
- Energy-density confinement gamma = 0.137 (p.10): for an infinitely wide slab of height 340 nm (limiting case, not a
  component design); could enter `confinement_factor_pct` 13.7 (derived) if the coordinator wants the slab limit as a
  design row (J2).
- Fig. 3 gamma peak near 60 nm slot width, Fig. 4(c)/(d) colour maps, +/-50 nm tolerance for < 5 % change: plot
  readings / tolerance statements of the same non-entered design.

Missing fab / facility orgs: none (no rows; no fabrication).

## lit:mercante2018 (Opt. Express 2018, "Thin film lithium niobate electro-optic modulator with terahertz operating bandwidth")

2 components / 12 metric rows:
- `cmp_lit_mercante2018_rib_wg` (waveguide_platform.straight, lnoi_rib): propagation loss ~7 dB/cm (cutback,
  measured, p.5), simulated group index 2.2608 (TE0, p.3) and ~2.24 with UV15 cladding (p.5, Fig. 2), top / base
  width 1100 / 1800 nm (derived from um), etch 160 nm, sidewall 24.57 deg (derived: printed, equals atan(160/350)),
  700 nm x-cut film, 2 um SiO2 bonding layer (design_target, D402).
- `cmp_lit_mercante2018_facet_butt` (fiber_chip_coupler.edge, lnoi_rib): two-facet coupling ~29.5 dB (derived:
  ~40 dB total minus 10.5 dB propagation, which the paper attributes to modal mismatch; scope device_total with
  includes / excludes, ayan2023 precedent; not halved), simulated rib spot size ~2 um lateral / ~0.7 um vertical as
  `mfd_chip_um` (definition not stated, noted).

Values not entered and why:
- Modulator metrics: DC Vpi 3.8 V measured (polarization rotation; abstract misprints "3.8 V.cm-1"), simulated DC Vpi
  3.4 V, interaction length 0.92 cm, EO response to 500 GHz with 19 dB roll-off, predicted 1 THz / 29 dB, ~40 dB
  total insertion loss of the 1.5 cm modulator, Fig. 4 Vpi(f) and S21 / S11, CPW electrode (1.8 um thick, 9.5 um
  signal, 5 um gap, ~30 ohm; launch 53 um / 10 um, ~50 ohm), simulated nRF 2.02 -> 2.26 at 110 GHz, index mismatch
  0.03 at 1 THz: rule 2. EO-atlas candidate (mercante2018 is not in `../eo-modulator-atlas/data/devices.csv`).
- 0.4 dB/cm comparison loss (ref. [30]): cited.
- 10.5 dB propagation term (p.6): 7 dB/cm x 1.5 cm, duplicate of m1.
- Slab thickness 540 nm: not printed (700 - 160), not entered.
- Fiber "Gaussian profile with an 8 um waist" (p.6): setup input; in condition (no designed coupler).

Missing fab / facility orgs: none entered. Fab empty: passive process description and "The design, fabrication, and
characterization of our broadband modulator" (p.1) name no org; authors at three orgs (D80b, Contract v7). No
facility in the acknowledgments (p.7). Film supplier NanoLN (p.3) in notes only.

## Judgment calls for the auditor

- J1 krishnamoorthy2009: the doped-Si resistor heater (Fig. 22, ~100 C/mW per 1 um, ~50 mW per pi, p.19) is the
  authors' own simple thermal analysis of a concept without dimensions; treated as generic (0 rows). Alternative: a
  `phase_shifter.thermo_optic` design row with `p_pi_mw` 50 approx `simulated`, band unspecified.
- J2 robinson2008: 0 rows because Gamma can exceed 1 (registry exclusion); the slab-limit gamma 0.137 was left out as
  not a component design.
- J3 mercante2018: two-facet coupling 29.5 dB entered as `derived` (arithmetic on the paper's own ~40 dB and 7 dB/cm
  values) although the split rests on the authors' attribution of the remainder to modal mismatch; `author_estimate`
  would also be defensible.
- J4 mercante2018: UV15-clad group index (2.24) kept on the same waveguide row as a condition (same rib, cladding only
  in the interaction region) rather than a sibling row.
- J5 mercante2018: polarization left empty on the cutback loss row (the rib is single-mode TE by design, p.3, but the
  cutback polarization is not stated); wavelength 1550 nm inferred on loss and coupling rows.

## Registry gaps

- G1 (robinson2008 p.10 Sec. 6, Fig. 4(b); p.7 Sec. 3): `modal_gain_confinement_factor` (unit 1; classes
  waveguide_platform, amplifier, laser): ratio of modal gain to bulk material gain of the stated region, Gamma =
  g_m / g_b, including the group-index (slow-light) enhancement, so values can exceed 1; region, mode and formula in
  condition. Skipped values: 0.336 (10 nm slot, 940 x 340 nm Si / SiO2 / Si, 1.55 um, simulated); 0.4328 analytic /
  0.4368 numerical (two 500 x 250 nm rails, 50 nm slot, 1.5 um).
- G2 (krishnamoorthy2009 p.18 Fig. 20): `wavelength_sensitivity_width_pm_per_nm` not allowed for `resonator`;
  skipped simulated resonance shifts of a rib ring (not entered anyway under rule 2 / design generality; low
  priority).
