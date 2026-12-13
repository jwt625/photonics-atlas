# lit_596 batch report

Distilled 2026-12-12. Papers: lit:englund2005, lit:leviton2006, lit:xiao2008b, lit:kim2021c. Result: 14 component
rows, 78 metric rows, 0 attribute rows. Page-1 titles match the source rows for all four; none is a correction or
erratum. kim2021c is the arXiv v1 preprint (2021-04-30, title "Synchronization of non-solitonic Kerr combs") of the
listed Science Advances paper: kept, and the component notes say the values come from the preprint. No garbled or
low_text flags. xiao2008b's text layer drops every inline math symbol (values, kappa, units), so all xiao2008b values
were read from page renders of source.pdf (pages 3-8 at 150-400 dpi); englund2005 Table 1 / Fig. 3 and kim2021c
Fig. 1 / Fig. 3 were also checked on renders. `merge_component_staging.py --dry-run`: 0 errors (the remaining
warnings concern merged rows of other papers).

## lit:englund2005 (Optics Express 2005, inverse design of PhC cavities; simulation only)

Components: 6 (all `resonator.photonic_crystal`, row_kind design, platform empty). Metric rows: 14.

- `gaussian_cavity_design`: q_intrinsic 1.4e6 (FDTD, frequency filter) and 1.6e6 (the paper's Eq. (7) light-cone
  integral), mode volume 0.85 (lambda/n)^3, n_periods 9 (modulated periods along x). p.12 Table 1, p.11.
- `sinc_cavity_design`: q_intrinsic 4.2e6 / 4.3e6, V 1.43, n_periods 29.
- `l3_boe_design` (unmodified three-hole defect): q_intrinsic 6.6e3 / 6.4e3, V 0.63 (Fig. 3 prints 6641 for the same
  mode; noted, not a second row).
- `l3_boo_design`, `l3_bee_design`, `l3_beo_design`: q_loaded 14921 / 306 / 1737 from the Fig. 3 table (unqualified Q
  of the isolated cavity -> q_loaded with a note; the neighbour-hole resizing is not printed).
- All Q / V rows `simulated`, band `unspecified` (dimensionless design, only a/lambda printed), TE.

Values not entered and why:
- Normalized frequencies a/lambda (0.248, 0.247, 0.251, 0.291, 0.281, 0.278; waveguide band edges 0.324 / 0.316 /
  0.271 / 0.251): no registry parameter for a normalized frequency. Proposed `normalized_frequency_a_per_lambda`
  (unit 1, classes resonator, reflector, waveguide_platform: resonance frequency a/lambda of a dimensionless PhC
  design). Kept in conditions and notes.
- Hole radius 0.3a, slab thickness 0.6a / 0.65a, defect-hole radii lists: only in units of a, no absolute size;
  `hole_diameter_nm` / `core_thickness_nm` need nm. In core_material / notes.
- Q_par / Q_perp values for the two simulation-domain sizes (p.11): convergence checks of the simulation, in notes.
- Fig. 4 Q-versus-shift curves (L3 and X-dipole cavities of refs. 3 / 4, recomputed to validate Eq. (7)) and Fig. 5(g)
  Q_perp(sigma_x) of idealized fields: parameter sweeps, no printed values; not entered.
- "Measured Qs bounded to about 1e4 ... up to 6e5" (p.8): cited (refs. 9, 11, 13, 14).
- Fab / facility: none (no fabrication). Platform: the paper names no material (n = 3.6 only), left empty.

## lit:leviton2006 (SPIE 2006, cryogenic absolute refractive index of Corning 7980 fused silica)

Components: 0. Metric rows: 0.

- Prism-based bulk index measurement (CHARMS minimum-deviation refractometer) of bulk fused silica specimens from 30 to
  310 K, 0.4-2.6 um; Sellmeier fit coefficients, dn/dT tables. No integrated or fiber-coupled component: bulk optical
  material, out of scope. `refractive_index` exists only for a named film of a component, so nothing to enter.
- Registry gap (owner list, already open from ikeda2008 / belt2017): bulk-material refractive index and dn/dT tables
  have no home; a material-property table would be needed if these benchmark sources are to carry data.

## lit:xiao2008b (JLT 2008, SOI microring add-drop filters with FSR > 30 nm, Purdue)

Components: 7. Metric rows: 54.

- `mrr1_g200_w600` (`wdm.mrr`, first-order, R 2.5 um, ring 600 / bus 500 nm, gap 200 nm, Fig. 5 / 6): FSR 32 nm,
  -3 dB bandwidth 0.8 nm, drop loss 1.5 dB, add-drop crosstalk 16.5 dB, through extinction 18.5 dB, drop-port
  contrast about 30 dB (all measured), kappa^2 6.9 % (derived), geometry (radius, width, bus width, gap, 250 nm Si,
  3 um BOX).
- `ring_r2p5_w600` (`resonator.ring`, the same physical ring entered a second time for the loss extraction, with a
  cross-note; `prop_loss_db_per_cm` is not allowed on `wdm`): 45 dB/cm (printed 4.5 +/- 0.5 dB/mm), 0.07 dB per round
  trip, intrinsic Q 20,000.
- `ring_r2p5_w550` / `w500` / `w450` (`resonator.ring`, width series): 75 / 130 / 310 dB/cm (printed 7.5 / 13 / 31
  dB/mm), round-trip 0.12 / 0.21 / 0.5 dB and intrinsic Q 12,000 / 7,000 / 3,000 (Fig. 7 labels), W500 kappa^2 7.3 %.
- `mrr1_g100_w600` (`wdm.mrr`, gap 100 nm, Fig. 8): -3 dB bandwidth 2.0 nm, crosstalk 21 dB (measured), through
  extinction about 23 dB (`extracted_from_figure`, Fig. 8 minima; the text calls 23-24 dB a model prediction verified
  by Fig. 8), kappa^2 19 % (derived).
- `mrr2_second_order` (`wdm.mrr`, two coupled rings, bus gaps 100 nm, ring-ring gap 300 nm): FSR about 32 nm, -1 dB
  bandwidth 1.0 nm, -3 dB 1.3 nm, drop loss < 1 dB, crosstalk about 25 dB, out-of-band rejection 30-40 dB, calibrated
  (SEM) gaps and widths.
- Fab `org_purdue_university` on all rows: first-person fabrication steps ("we deposited", "we used ... ICP"), all
  authors at Purdue's Birck Nanotechnology Center at the time (p.1-p.3). Facility `org_birck_nanotechnology_center`:
  EBL "installed in the Birck Nanotechnology Center" used for all filters (p.2). SOI wafers from SOITEC: note only.

Judgment calls:
- Ring extraction basis `derived`, not `author_estimate`: kappa^2 / kappa_p^2 come from the symmetric add-drop model
  (Eq. (1)-(2)) fitted to the measured through extinction, bandwidth and FSR; for a symmetric add-drop ring this
  model has a unique solution and the drop-port data fix the coupling regime, so the D403 ambiguity does not arise
  (model extraction with stated assumptions, D80a; xue2015 Purdue precedent D805). Auditor may prefer
  `author_estimate` (the symmetric-gap assumption is a design assumption).
- First-order filter dimensions 600 +/- 10 / 500 +/- 10 / 200 +/- 10 nm entered `measured`: printed with a tolerance
  in the sentence describing the Fig. 5 SEM, and the second-order filter uses the same form explicitly as "calibrated".
  The paper does not name the method for the first-order device; if the auditor reads them as design values, switch
  to `design_target`. Width-series widths (550 / 500 / 450 nm) are `design_target` (no tolerance printed).
- Fig. 7 labels "(0.12 dB, 12000)" etc. are printed numbers, entered `derived` (same extraction), not figure reads.
- One physical ring in two classes (D396): the filter metrics on `wdm.mrr`, the loss extraction on `resonator.ring`.
- Model-predicted drop loss 0.8 dB / crosstalk 20 dB for the 200 nm gap filter: in notes only (a second drop-loss row
  would show the model value next to the measured one).

Values not entered and why:
- Drop -20 dB bandwidth about 4.0 nm of the second-order filter (p.7): no `bw_20db_nm` parameter. Proposed
  `bw_20db_nm` (unit nm, classes wdm, reflector: full width at -20 dB of the passband). In notes.
- Group index about 4.5 at 1.55 um (p.4): stated for a generic 500 x 250 nm waveguide with HSQ, not tied to a built
  component, and with no method; not entered.
- Second-order design couplings (kappa^2 0.19, kappa_2^2 0.0106, 0.07 at g = 200 nm), Fig. 10 / 11 simulations,
  Fig. 14(b) fit (kappa_2^2 0.01, 0.1 nm resonance mismatch): design / fit inputs, in notes.
- FSR and drop loss of the gap-100 filter: not printed (Fig. 8 shows about 32 nm resonance spacing; not entered).

## lit:kim2021c (arXiv preprint of Science Advances 2021, synchronization of normal-GVD Kerr combs)

Components: 1. Metric rows: 10.

- `coupled_ring_200ghz` (`resonator.coupled_rings`, sin, Si3N4 730 x 1000 nm2, oxide clad, Pt heaters): FSR 200 GHz
  (main) and 206 GHz (auxiliary) `author_estimate`; model inputs from Materials and Methods, all `author_estimate`
  because the paper lists them as "rounded experimental values and the COMSOL mode solver" without saying which is
  which: bus-main coupling 1.074 %, main-aux coupling 0.6816 %, loss 0.375 dB/cm (main) and 0.188 dB/cm (aux)
  converted from alpha = 8.643 and 4.321 1/m (power attenuation per Eq. (3), x 10 / ln 10), beta_2 40 ps^2/km
  (40 fs^2/mm), gamma 1.229 1/W/m, cavity lengths 699 / 678 um.
- Fab `org_columbia_university`: "X.J. fabricated the devices under the supervision of M.L." (author contributions,
  p.6), X. Ji at Columbia Electrical Engineering. Facility `org_cornell_nanoscale_facility`: "performed in part at the
  Cornell NanoScale Facility" (p.6).

Judgment calls:
- No `laser.comb` row: the paper shows only combined spectra of the two combs (Fig. 3(b) uncoupled, 3(c) coupled), no
  single-comb span, power or efficiency; the "> 30 %" pump-to-comb efficiency and "~1 %" soliton efficiency are cited
  (refs. 18-20). Pump 220 mW at 1559.79 nm is in component notes.
- Cross-section 730 x 1000 nm2: the paper does not say which number is the thickness, so no width / thickness rows
  (text in core_material).
- Wavelength of the loss rows 1559.79 nm `wavelength_inferred` (the model is built at the pump); beta_2 is stated
  "about the pump frequency" (not inferred).

Values not entered and why:
- Synchronization (locking) range -2.9 to 3.6 MHz at 0.3 % coupled power, heater 7.8-9.2 mW (p.4, Fig. 4(a)), and
  the Arnold-tongue curve (Fig. 4(b)): registry gap. Proposed `locking_range_mhz` (unit MHz, classes laser,
  resonator: full frequency range over which injection / mutual locking holds, coupling strength in condition).
- Repetition-rate tuning by the main-ring heater (2.36 MHz beat note at 9.07 mW, Fig. 4(a) slope): registry gap.
  Proposed `rep_rate_tuning_mhz_per_mw` (unit MHz/mW, classes laser, resonator: comb line-spacing shift per mW of
  heater power).
- Simulated round-trip phase detunings phi_1 / phi_2 and Fig. 2 simulated spectra: model operating points, not entered.
- Line-power differences -23 to 3 dB between coupled and uncoupled spectra (Fig. 3): interference of two combs, not a
  component property.

## Missing fab / facility orgs

None: Purdue, Birck Nanotechnology Center, Columbia University and Cornell NanoScale Facility are all in the registry.

## Registry gaps (summary)

- `normalized_frequency_a_per_lambda` (englund2005, p.12 Table 1, p.6 Fig. 3).
- `bw_20db_nm` (xiao2008b, p.7: about 4.0 nm).
- `locking_range_mhz` (kim2021c, p.4: -2.9 to 3.6 MHz at 0.3 %).
- `rep_rate_tuning_mhz_per_mw` (kim2021c, p.4 Fig. 4(a)).
- Bulk-material refractive index / dn/dT (leviton2006; open owner item).
