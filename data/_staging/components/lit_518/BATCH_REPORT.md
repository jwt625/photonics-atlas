# lit_518 batch report

Distilled 2026-12-08 (verified_on). Papers: lit:witzens2018, lit:thomson2011a, lit:baehrjones2010. Page-1 titles match
the source rows for all three. Output: 6 components, 55 metric rows, 18 attribute rows
(`component_attributes.csv` holds the modulator categorical facts, as in earlier modulator lit batches).
`merge_component_staging.py data/_staging/components/lit_518 --dry-run`: 0 errors (the 5 warnings are on rows of
other, already merged papers).

## lit:witzens2018 (Proc. IEEE 2018, "High-Speed Silicon Photonics Modulators")

- 0 components, 0 metrics.
- Single-author tutorial review. Every device value (Vpi L, bandwidths, losses, energies, data rates) carries a
  reference to other work; Figs. 1, 2, 4-6, 8-11 are schematics, Fig. 3 plots phase shifters surveyed in ref. [21],
  Figs. 8(c) and 9(d) are adapted from refs. [107] / [108], Fig. 7 is a generic model curve (energy-per-bit
  enhancement versus f_alpha / f_RC). The only author-own content is analytical modelling of generic, unnamed
  designs (overlap integral, folded / slow-wave / ring-assisted enhancement limits, Eqs. (17)-(27)); no fabricated or
  designed device with its own performance. Nothing entered (reviews: rule 3, the reviews ruling in the modulator
  rules).

## lit:thomson2011a (Opt. Express 19, 11507 (2011))

- 3 components, 43 metrics, 18 attributes.
  - `cmp_lit_thomson2011a_mzm_3p5mm` (modulator.mzm): 22 metrics (Vpi L 2.7 V cm; phase-shifter loss 40 / 36 /
    45 dB/cm; static ER 10 dB at 1536.1 nm and 25 dB at 1536 nm; IL ~15 dB at the peak; eye ER 10 / 7 dB at 6.5 / 4
    Vpp; 40 Gb/s; drive 6.5 / 4 Vpp; 2.0 / 5.3 pJ/bit; length, rib / slab / core, electrode geometry, Z0 target).
  - `cmp_lit_thomson2011a_mzm_1mm` (modulator.mzm): 20 metrics (Vpi L; same phase-shifter loss rows; IL ~5 dB peak,
    8 dB at the below-quadrature point, 5.5 dB total on-chip; eye ER 3.5 / 7.5 dB; 40 Gb/s; 6.5 Vpp; 5.3 pJ/bit;
    geometry).
  - `cmp_lit_thomson2011a_mmi_2x1` (splitter.mmi): excess loss 0.5 dB per MMI.
  - Attributes on both MZM rows: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration
    monolithic, electrode_type tw_cpw, drive single_ended, vpi_convention per_arm_phase_shifter, electrode_metal,
    modulation_format, driver.
- Not entered, and why:
  - Modelled values (p.5): depletion widths 60 / 200 nm, Vpi L 2.5 V cm (0-6 V) and 2.2 V cm (0-3 V), phase-shifter
    loss 1.63 / 1.33 dB/mm at 0 / 6 V, intrinsic bandwidth > 47 GHz, theoretical series conductance 154 S/m, diode
    capacitance 200 pF/m. The Vpi L sentence cites ref. [14] (the authors' 2010 Opt. Express paper on the same
    self-aligned modulator) and p.8 says "according to our modelling data [14]"; the whole modelling paragraph is read
    as reproduced from that earlier paper (rule 3, D259 / D408). Auditor: check; if judged this paper's own
    simulation, the loss rows and the > 47 GHz bound could be added as `simulated`.
  - Diode series conductivity 160 S/m from the I-V curve (p.8): no registry parameter (series_resistance_ohm is
    photodetector / laser / amplifier only and per device, not per length). In component notes.
  - Loss change about 0.4 dB/mm between 0 and 6 V (p.7): no parameter for a bias-induced loss change; represented by
    the 40 and 36 dB/cm rows.
  - Passive waveguide loss < 0.5 dB/mm (p.7) and 0.5 dB/MMI, > 30 dB passive ER (p.4): from the authors' previous
    analysis (ref. [16]); not entered.
  - Asymmetric-MZI path difference 180 um, electrode-to-rib spacing 1.8 um, pad track 44 um / gap 16 um, p+ / n+
    offsets 450 / 500 nm, doping targets: no fitting modulator parameter (arm_length_increment_um is wdm only); in
    notes / core_material.
  - Fig. 3 MZI with 250 um phase modulators: microscope image only, no performance; not a row.
  - Grating couplers: used for I/O, no loss stated; not rows. No EO bandwidth measurement in the paper.
  - The comparison values of ref. [15] (4 dB, 4 V cm, 1 dB, 16 pJ/bit) are another paper's; not entered.
- Judgment calls:
  1. Phase-shifter Vpi L and loss per length are stated once for the phase shifter (extracted from both MZIs; Fig. 6
     label covers both lengths); entered on both MZM rows with the same locator rather than on one row.
  2. MMI 0.5 dB and phase-shifter 4 dB/mm: the authors' two-length extraction from the 5 / 15 dB peak losses; entered
     as `measured` with method `cutback` (printed results of a standard extraction, the 2 x 0.5 + 4 x L arithmetic in
     notes). dB/mm -> dB/cm conversions `derived`. The 4.5 dB/mm abstract value `author_estimate` (adds the cited
     passive loss).
  3. 3.6 dB/mm ("the remaining loss" after the 0.4 dB/mm decrease at 6 V) entered as the 6 V reverse-bias loss
     (bias_v -6); the comparison with the modelled 1.33 dB/mm at 6 V ("about three times") supports that reading.
  4. Energy per bit: the paper's Eq. (1) calculation from the nominal swing and 50 ohm, `author_estimate`. Conflict
     5.2 (sentence after Eq. (1)) vs 5.3 pJ/bit (comparison paragraph and conclusion): 5.3 entered (repeated reading,
     and Eq. (1) gives 5.28), 5.2 in notes. On the 3.5 mm row (2.0 and 5.3) and the 1 mm row (5.3, "for this
     device" in the 1 mm comparison).
  5. Peak IL 15 / 5 dB scope `de_embedded` with method `reference_structure` (spectra normalised to a same-length
     waveguide, removing couplers and passive loss). The 8 dB eye label (Fig. 10) assumes the same normalisation
     (noted). The 5.5 dB "total on chip loss" `author_estimate` (adds the cited passive loss).
  6. Dynamic ER from the text / captions (10, 7, 3.5, 7.5 dB) with the DCA readouts in notes; wavelength not printed
     for the eyes or for Vpi L: C band inferred from the 1530-1542 nm spectra. Drive swings `approx` ("approximately
     4V or 6.5V").
  7. Static ER 10 dB / 25 dB entered as `extinction_db` at the printed wavelengths (1536.1 / 1536 nm); the "4 V / 6 V
     differential" is read as the dc bias swing around quadrature.
  8. integration `monolithic` (no foundry or process named), electrode_type `tw_cpw` (coplanar waveguide electrodes
     with 50 ohm termination), drive `single_ended` (single-arm drive), vpi_convention `per_arm_phase_shifter`.
- Fab / facility: fab empty on all three rows: "fabrication was performed using a CMOS compatible process steps"
  (p.2) names no org; authors are at the University of Surrey and CEA-Leti, so the fabricating org is not
  unambiguous. No facility acknowledged (acknowledgments are funding only). No missing orgs.
- Registry gaps:
  - Diode series conductance per length: 160 S/m (p.8, from I-V), theory 154 S/m (p.5). Proposed
    `series_conductance_s_per_m` (unit S/m, classes modulator, phase_shifter): "series conductance per unit length of
    a lateral pn / PIN phase-shifter diode; method (I-V, model) in condition".
  - Junction capacitance per length: 200 pF/m theoretical (p.5). Proposed `capacitance_pf_per_m` (modulator): "diode
    capacitance per unit length of a phase shifter; bias in condition".
  - Bias-induced loss change: about 0.4 dB/mm decrease at 6 V reverse bias (p.7). Proposed
    `delta_loss_db_per_cm` (modulator, phase_shifter): "change of phase-shifter propagation loss between two stated
    bias states, signed as printed".

## lit:baehrjones2010 (Opt. Express 18, 12127 (2010))

- 3 components, 12 metrics.
  - `cmp_lit_baehrjones2010_sos_ridge_wg` (waveguide_platform.straight): 9 metrics (propagation loss 4.3 best chip,
    4.9 repeat series, 4.7 second chip, all at 4500 nm; 50 dB fiber-to-detector total for the shortest devices;
    width 1800 nm, height 600 nm; mode area ~1.1 um2 simulated; bend radius 40 um used and 10 um simulated).
  - `cmp_lit_baehrjones2010_sos_ridge_wg_no_piranha` (waveguide_platform.straight): 9.6 dB/cm (chip without piranha
    clean).
  - `cmp_lit_baehrjones2010_facet_taper` (fiber_chip_coupler.edge): ~18 dB simulated per-facet coupling loss
    including the 8 um -> 1.8 um taper; facet width 8000 nm.
- Not entered, and why:
  - Theoretical fiber-waveguide-fiber coupling loss ~36 dB (p.8): twice the per-facet prediction; in notes.
  - Ultimate loss ~0.1 dB/cm expected from material losses (p.9): an estimate of a possible future result, not a
    device value; in notes.
  - Free-space-to-fiber coupling ~12 dB, SNR 85 dB, noise floor ~20 dB below peak, pulse energy ~100 pJ, typical
    5 % measurement std (p.5-8): measurement setup (rule 13).
  - 1.2 um wide control waveguides: no transmission, no number; in notes.
  - Taper length: not stated. 5 mm facet-section length and 2.5 mm cleave distance: in notes (no parameter fits a
    coupler section length unambiguously).
  - Si resistivity 100 ohm cm (manufacturer specification, p.3): no parameter; in notes.
- Judgment calls:
  1. Platform `other` (silicon-on-sapphire has no platform value; precedent: AlN on sapphire and other sapphire
     stacks went to `other`). core_material names the stack.
  2. The non-piranha chip is a separate component row (same layout, different processing that the paper links to the
     loss), not a condition on the cleaned-chip row.
  3. Loss values entered as printed with the "+/- 0.6" (linear-regression uncertainty) in notes, not as a `std`
     row (it is a fit uncertainty, not a spread over devices). 4.3 dB/cm `statistic: best` ("best chip"), the
     others `single`.
  4. Polarization `te`: TE source and polarizer, TE measured at the non-PM fiber output; the paper says the state at
     the chip is not certain (noted on each row).
  5. The 50 dB total ("based on this", p.8) entered as `device_total`, `author_estimate`, method `unspecified`.
  6. 1.8 um / 0.6 um / 8 um design dimensions converted to nm: `derived` (unit conversion of a design value).
  7. Fab empty: passive "were fabricated" (p.5), authors at the University of Washington (EE and Applied Physics
     Laboratory) and the Cornell NanoScale Science and Technology Facility. Facility `org_cornell_nanoscale_facility`
     from the acknowledgment ("use of the facilities at the Cornell Nanoscale Facility for the device fabrication
     portion of this work", p.9; registry alias "Cornell NanoScale Science and Technology Facility" exists). Same
     treatment as earlier "fabrication utilized the facilities at X" acknowledgments (facility only). Auditor: the
     acknowledgment names CNF as the place of device fabrication, which could also be read as fab (the "stated place"
     reading); not applied because the other precedents keep such wording facility-only.
- Missing orgs: none (University of Washington, Applied Physics Laboratory not needed as fab / facility).
- Registry gaps: none.

## Stops

None. All three cached texts are the source-row papers (no correction / erratum, no garbled text layer).
