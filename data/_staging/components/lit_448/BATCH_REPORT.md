# lit_448 batch report

Distilled 2026-12-04. Papers: lit:barwicz2014, lit:zhou2019a, lit:heiblum1975, lit:wang2020c. Page-1 titles match
the source rows; no garbled flag; figures and tables read from the page renders (Table 1 / Table 2 of barwicz2014,
Fig. 7 / Fig. 10 of barwicz2014, Table I-III of zhou2019a, p.5 of heiblum1975). Dry run:
`merge_component_staging.py data/_staging/components/lit_448 --dry-run` -> +6 components, +43 metrics, 0 errors
(the three WARN lines printed are on merged rows of other papers).

Totals: 6 components / 43 metric rows; all rows `row_kind: design` (both contributing papers are simulation-only).

## lit:barwicz2014 (IEEE Photonics J. 2014, compliant polymer fiber interface, design study)

4 components / 23 metrics.

| component | class | metrics |
|---|---|---|
| cmp_lit_barwicz2014_compliant_interface | fiber_chip_coupler.other | 5 (sub-total 0.7 / 2.3 dB, total of the Fig. 1 concept 1.0 / 2.9 dB, wdl <= 0.1 dB over 200 nm) |
| cmp_lit_barwicz2014_fiber_polymer_coupler | fiber_chip_coupler.other | 5 (0.2 / 1.0 dB, 2.345 x 2.345 um core, cladding index 1.52) |
| cmp_lit_barwicz2014_polymer_taper_1500um | mode_converter.converter | 5 (0.1 / 0.2 dB, 1500 um, width 2.345 -> 5.915 um, height 2.345 um) |
| cmp_lit_barwicz2014_polymer_si_adiabatic_coupler | chip_chip_coupler.evanescent | 8 (0.4 / 1.1 dB, 1750 um, 1 um epoxy gap, polymer 5.915 x 2.345 um, Si 0.40 um x 190 nm) |

Values not entered and why:
- Fig. 2, 3, 5, 6, 7(e), 8, 9 maps and curves (transmission, reflection, bend loss, tolerance and bandwidth curves): no
  printed values; Table 2 summarizes the design point. Si taper tip width (Fig. 7(f) axis starts at 0.12 um) is a plot
  reading, not a label: not entered.
- "near 1 dB" polymer-to-Si transition loss for a 1-2 mm taper (p.16): rounded statement beside Table 2; in notes only.
- Routing waveguide (5.915 x 2.345 um, bend radius about 10 mm for negligible loss, p.16 / Fig. 10): no performance
  number of its own; the 0.3 / 0.6 dB pitch-conversion routing estimate is carried only in the total rows.
- Abstract / Sec. 5 comparison "typical two-polarization vertical coupler: 1 dB over 30 nm": general statement, not
  this paper's result (rule 3).
- Assumed propagation losses (0.4 dB/cm cited ref. [14], 2 dB/cm, doubled worst case) and the modelled SMF (8.3 um
  core, n 1.46, 0.33 %): inputs, in conditions / notes only.
- Ref. [3] (ECTC 2014 assembly, self-alignment better than 2 um): cited, not entered.

Fab / facility: none (design study; no fabrication or facility statement). Missing orgs: none.

Judgment calls:
1. Split into one whole-interface row plus three section rows (Table 2 gives a value per section; each is a distinct
   physical design). The whole-interface sub-total and the Fig. 1 total are both on the interface row, separated by
   `includes` / `excludes`.
2. Basis: fiber-to-polymer coupling rows `simulated` (pure eigenmode-expansion coupling, no propagation term);
   transition, sub-total and total rows `author_estimate` (they fold in the assumed / cited propagation losses of
   p.17). Alternative: all Table 2 rows `simulated`.
3. Class of the fiber-to-polymer butt coupler: `fiber_chip_coupler.other` (consistent with the whole interface; it
   couples the fiber to the off-chip polymer part, not to the Si chip). Alternative: `fiber_interface.other`
   (would lose `refractive_index`).
4. Polymer-to-Si coupler: `chip_chip_coupler.evanescent` (separate polymer part assembled to the die), platform
   `other` (polymer-on-Si hybrid; no registry value). Alternatives: platform `soi` (on-chip side) or `polymer`
   (the merged barwicz2016 interface row uses `polymer` for the whole path).
5. Table 2 prints no wavelength: 1550 nm `wavelength_inferred` (design centred at 1.55 um, p.17). Polarization `both`
   for "worst of TE and TM" (barwicz2018 precedent).
6. wdl_db span 1450-1650 nm computed as 1.55 um +/- 100 nm (printed: 200 nm bandwidth centred at 1.55 um).
7. Cross-reference to the same group's fabricated interface (lit:barwicz2016, merged) kept out of notes (internal id);
   the coordinator may add a plain-words cross-note.

## lit:wang2020c (J. Lightw. Technol. 2020, dual-polarization multimode Euler-SWG bend, design study)

2 components / 20 metrics.

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2020c_mwb_euler_swg_reff10 | waveguide_platform.bend | 16 (six per-mode excess-loss ranges 1500-1600 nm, crosstalk > 26.5 dB band / > 30 dB centre / > 20 dB with fabrication deviations, width 1010 nm, Si 340 nm, etch 50 nm, SWG pitch 230 nm, Reff 10 um, Rmin 5.78 um, smallest SWG segment 40 nm) |
| cmp_lit_wang2020c_arc90_r10 | waveguide_platform.bend | 4 (crosstalk as large as -8.4 dB, width 1010 nm, R 10 um, Si 340 nm) |

Values not entered and why:
- Fig. 4 crosstalk curves of the Reff 4 / 6 / 8 um designs (Rmin 2.21 / 3.36 / 4.55 um): curves only, no printed
  values; Rmin values kept in notes. "CT < -25 dB from 1550 to 1600 nm" for the chosen design (p.4) is implied by the
  stronger < -26.5 dB over 1500-1600 nm row: not duplicated.
- Fig. 2 / Fig. 3 mode-hybridization and coupling-model maps: no printed values.
- Rmax 60 um, duty cycle eta0 = 0.5, SWG feature sizes 135-190 nm / 95-40 nm: no matching parameter for a bend
  (see registry gaps); in notes.
- Arc-bend excess loss: not printed.

Fab / facility: none (simulation only; funding list only, no facility). Missing orgs: none.

Judgment calls:
8. The regular arc comparison is its own design row with one simulated crosstalk metric (jiang2018b precedent);
   whether the arc carries the SWG is not stated (note).
9. "< -30 dB at the central wavelength": entered at 1550 nm with `wavelength_inferred` (centre of 1500-1600 nm).
10. The fabrication-tolerance statement (< -20 dB under +/- 20 nm width, +/- 10 nm etch, +/- 20 nm SWG feature) is
    entered as an `intermode_crosstalk_db` row with the deviations in `condition`, because `width_tolerance_nm` is not
    allowed for `waveguide_platform`.
11. Platform `soi` (340 nm SOI; strip vs rib not stated).

## lit:zhou2019a (J. Lightw. Technol. 2020, invited, IM-DD vs coherent for > 1 Tb/s intra-DC links)

0 components / 0 metrics. Stopped on: no PIC component result. The paper is a system / DSP / modulation-format
study: Table I and Fig. 2 list transceiver generations (form factor, lanes, module power bounds such as < 15 W for
400G OSFP), which are module-level products, not a component class; Table II (MZM IL 4 dB, Tx / Rx path loss,
Mux + DeMux 1 / 4 dB, 16 dBm per laser) is a set of assumed link-budget inputs for a hypothetical silicon-photonics
link, not a fabricated or designed component (and the MZM term would be a modulator value); Figs. 3, 7-11 are link
simulations (receiver sensitivity, modulation loss, link budget). Judgment call 12: treat Table II as assumptions
(no rows) rather than `author_estimate` budget terms of a design.

## lit:heiblum1975 (IEEE J. Quantum Electron. 1975, conformal-transformation analysis of bends)

0 components / 0 metrics. Stopped on: analytic theory only. The only numbers are generic evaluations of the
minimum-radius formulas in units of the free-space wavelength (Rmin about 0.45 lambda0 for n1/n2 = 1.5; about
4200 lambda0 and 133 lambda0 for relative index differences 1e-3 and 1e-2, p.5 Eqs. (26)-(27)); no wavelength,
material or physical waveguide is specified, so no absolute radius exists to enter. Judgment call 13: no design row.

## Registry gaps

- `width_tolerance_nm` (and a general fabrication-deviation tolerance) not allowed for `waveguide_platform`:
  wang2020c p.5 Fig. 7, core width +/- 20 nm (also etch depth +/- 10 nm, SWG feature +/- 20 nm) at inter-mode
  crosstalk < -20 dB. Proposed: add `waveguide_platform` to `width_tolerance_nm` classes.
- No parameter for the maximum curvature radius of an Euler / clothoid bend (Rmax): wang2020c p.3-4, Rmax 60 um.
  Proposed `max_bend_radius_um` (waveguide_platform): largest curvature radius of a variable-curvature bend, at the
  straight-bend junction.
- `fill_factor` (SWG duty cycle) not allowed for `waveguide_platform`: wang2020c eta0 = 0.5 (p.3). Proposed: add
  `waveguide_platform` to `fill_factor` classes.
- No platform value for a polymer waveguide adiabatically coupled to SOI (barwicz2014 polymer-to-Si coupler, entered
  as `other`).
