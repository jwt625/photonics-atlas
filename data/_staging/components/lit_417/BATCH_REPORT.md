# lit_417 batch report

Distilled 2026-12-02. Papers: lit:dai2018, lit:xiong2015, lit:watanabe2017, lit:yang2009.
Totals: 9 components, 79 metric rows. `merge_component_staging.py data/_staging/components/lit_417 --dry-run`: 0 errors
(the 3 warnings it prints are for rows of earlier batches, not this one).
Every cached text matches its source row (page-1 title checked). No paper has `garbled_text_layer`; the two-column
texts were read with the page renders where needed (watanabe2017 Table II and Fig. 11, dai2018 Fig. 14 and Fig. 26).
No existing merged rows for any of the four papers.

## lit:dai2018 (Proceedings of the IEEE 2018, single-author review)

1 component, 2 metrics: `cmp_lit_dai2018_mrr3_bentdc_r3um` (wdm.mrr, soi).

- Fig. 14(b): measured three-ring MRR filter with bent directional couplers, R about 3 um: FSR about 31 nm (figure
  label and p.12 text, `measured`), radius about 3 um (`design_target`).

Not entered (rule 3, D259 / D408 / D795): every other device value is attributed to a reference: PBS values
([106], [110], [126], [30] incl. the 126 / 97 / 70 nm ER bandwidths and Table 1), PR / PSR values ([138], [142], [113],
[122], [144], [149], [13], [160] incl. Fig. 12) and Table 2, MRR filters ([36], [173], [37], [179] incl. Figs. 15, 16,
19), mode (de)multiplexers ([183], [188], [189], [192]-[198], Fig. 18), hybrid multiplexers ([202]-[210]), switches
([35] Fig. 25, [221], [228], [36] Fig. 26(b) 35 dB / 27.1 mW / 0.1 nm/mW) and ROADMs ([45], [46], [47], [254], [257],
[259], [261]). Section II waveguide calculations (single-mode widths 0.45 / 0.65 um, birefringence about 0.7,
hybridization width 0.73 um; Figs. 1-4) describe a generic waveguide, not a component.
Fab / facility: none stated. Author at Zhejiang University (in the registry). No missing orgs.

Judgment calls:
1. Fig. 14(b) entered: the caption cites [36] for panel (a) only and the FSR sentence cites nothing, so no earlier
   paper is named for this device (D259 / D408 scope). Counter-argument: the paper is a review of the author's group
   (D795 precedent "every device value cited"); if the auditor rules it a reproduction, delete the component.
2. Fig. 6 abrupt-junction design (sidewall 8 deg, w1 0.5 / w2 0.78 um, simulated TM0-TM0 98.2 %, TM0-TE1 about 1.0 %,
   p.5) not entered: it is the "For example" of a paragraph built on the author's refs. [57] and [14] (ref. [14] is
   the angled-sidewall paper the paragraph closes with). Candidate parameters if ruled in: `intermode_crosstalk_db`
   20 (derived from 1.0 %, simulated) on a `waveguide_platform.other` row.
3. Fig. 24 bent DC (R 35 um, theta 22 deg, coupling 45:55 to 50:50 over 1518-1666 nm, calculated) not entered: the
   next sentence says "In [35], this 2x2 bent DC was used". The caption prints R = 30 um, the text and the figure
   label R = 35 um (inconsistency noted).
4. Fig. 26(a) single-ring thermo-optic switch (no reference; heater powers 0 / 10.5 / 23 mW labelled) not entered:
   no performance number is printed; a tuning efficiency would be a plot reading of the three resonance positions.

## lit:xiong2015 (IEEE Photonics Journal 2015)

2 components, 15 metrics.

- `cmp_lit_xiong2015_swg_te_polarizer` (polarization.other, soi, air upper cladding): measured average TE IL about
  0.4 dB and PER about 30 dB over 1470-1580 nm (normalized to straight reference waveguides, `reference_structure`);
  simulated PER about 35 dB at 1550 nm (L 50 um), ER-35-dB bandwidth > 200 nm (`extinction_bw_nm`), simulated TE IL
  about 0.3 dB over 1450-1650 nm; geometry W 1100 nm, H 220 nm, BOX 2 um, SWG pitch 300 nm, duty ratio 0.5,
  L 50 um, total 60 um, taper 5 um.
- `cmp_lit_xiong2015_swg_wire_taper` (mode_converter.converter, after the merged Si wire-to-SWG taper rows):
  simulated transition loss 0.1 dB at 1550 nm, taper length 5 um.

Not entered: theoretical taper loss limit about 0.04 dB (cited, ref. [17]); nSWG 2.4 (SWG effective-medium index);
TE-only design windows (nSWG 2-2.5, duty ratio 0.3-0.6, W 550-1200 nm; design ranges, no tolerance criterion);
10 um length sweep point with ER 20 dB (Fig. 3; in notes); all reflection values (simulated <= -15 dB for all L,
<= -16 dB TE / <= -20 dB TM at 1550 nm; measured about -30 dB, attributed to the chip facet): registry gap below.
Fab / facility: none stated ("The polarizer was fabricated", passive). Authors at National Research Council Canada
and Carleton University (both in the registry). No missing orgs.

## lit:watanabe2017 (Journal of Lightwave Technology 2017)

3 components, 38 metrics: `cmp_lit_watanabe2017_gc_periodic_110nm`, `_gc_periodic_70nm`, `_gc_apodized_70nm`
(all fiber_chip_coupler.grating, soi; fab org_eth_zurich, facility org_binnig_and_rohrer_nanotechnology_center).

- Measured peak coupling loss per coupler: 2.4 dB at 1522 nm (110 nm periodic), 2.2 dB around 1541 nm (70 nm
  periodic), 1.5 dB at 1533 nm (apodized); 3-dB widths 66 / 69 / 49 nm; peak wavelengths. Method `loss_breakdown`
  (propagation and back-to-back losses subtracted, subtracted values not printed; measured per D167 / D452).
- Simulated: 1.1 dB (78 %) at 1550 nm for "periodic gratings" (entered on both periodic rows), 0.6 dB (87 %) apodized;
  directionality 97 % and back-reflection < 1 % (> 20 dB) on the 110 nm row.
- Geometry: Table II periods 713 / 663 nm, shallow etch 110 / 70 nm, Si 220 nm, BOX 3.0 um, top cladding 1.7 um,
  grating waveguide width 14 um, fiber angle 0 deg, 200 um test taper; apodized coupler 20 periods.

Not entered: Table I (other works); Table II l1, l2, l3, s1, s2 (no parameters; in notes); Fig. 4-8 simulated
sensitivity sweeps (directionality vs l1 / l2, BOX < 1 % fluctuation, CE > 60 % for shallow-etch thickness errors
< +/-10 nm at 1550 nm, about 10 % top-cladding fluctuation); about 0.7 dB experiment-vs-estimate discrepancy;
Fig. 11 measured back-reflection diamonds (figure points; the 110 nm coupler only where > about 3 %); 500 nm
waveguide (no loss printed).
Fab: "We fabricated two chips" (first person, p.5), all authors at ETH Zurich IEF (D72 / D80b; watanabe2019 /
watanabe2020 precedent uses org_eth_zurich). Facility: "partially carried out at the Binnig and Rohrer Nanotechnology
Center" (p.7); IBM not entered (D82c). No missing orgs.

Judgment calls:
5. The Fig. 3 / Fig. 4 "optimized grating coupler" (97 % directionality, < 1 % back-reflection) is assigned to the
   ts = 110 nm design because the Fig. 4 optimum widths (l2 about 314 nm, l1 about 83 nm) match Table II's ts = 110 nm
   line; the text does not name the etch depth.
6. The simulated 1.1 dB "for periodic gratings" is entered on both periodic rows (Fig. 11(a) shows both "Opt." curves
   near -1 dB at 1550 nm); alternative: one row only, the other in notes (D159).
7. Method `loss_breakdown` for the measured per-coupler values (watanabe2019 merged rows use `reference_structure`
   for a similar subtraction); align if the auditor prefers.
8. `n_periods` 20 entered on the apodized row only; the sentence sits in the apodization section.

## lit:yang2009 (IEEE Photonics Technology Letters 2009)

3 components, 24 metrics.

- `cmp_lit_yang2009_zgdc_ps` (polarization.pbs, soi_strip): crosstalk between the output ports 16 dB for TE and for TM
  at 1550 nm and port extinction ratios about 18.2 dB (Port 3, TE) and 13.7 dB (Port 4, TM), all as `per_db`; 3-dB
  widths about 43 nm (TE) / 50 nm (TM), center 1550 nm; device-total IL 10.7 dB (TE) / 13.5 dB (TM) (includes
  lensed-fiber input, two mode size converters, about 2.3 cm polymer waveguide); simulated loss about 6 %
  (0.27 dB) and simulated ER 19.2 dB; geometry TMI 8.8 x 0.9 um, 450 nm wires, 230 nm Si, 2 um BOX, 5 um bends.
- `cmp_lit_yang2009_si_wire` (waveguide_platform.straight, soi_strip): 5.8 / 8.6 dB/mm TE / TM -> 58 / 86 dB/cm
  (`derived`), 450 x 230 nm.
- `cmp_lit_yang2009_polymer_wg` (waveguide_platform.straight, polymer): 2.4 / 3.2 dB/cm TE / TM, about 2.3 cm.

Not entered: measured / simulated / calculated fundamental coupling lengths (1.8 / 2.4, 1.89 / 2.23, 1.91 / 2.27 um;
no parameter, registry gap); the 2.08 um TMI design (900 x 333 nm, geometry only); the 236 nm polarization-independent
crossing point (design remark); Fig. 3 output powers of the 14 TMI-length devices (used only to extract coupling
lengths); mode-size-converter loss (not printed).
Fab / facility: none stated (passive "was fabricated", process cited to ref. [10]). Authors at KAIST and Jilin
University (both in the registry). No missing orgs.

Judgment calls:
9. The printed "crosstalk between Ports 3 and 4" (same input polarization, two output ports) is stored as `per_db`,
   following the polarization `crosstalk_db` definition ("an output-port ratio stays per_db"); the port extinction
   ratios (one port, TE vs TM input) are also `per_db`, as merged PBS rows. The condition column says which is which.
10. ER 18.2 / 13.7 dB at 1550 nm with `wavelength_inferred` (the paper pairs them with the 1.55 um crosstalk; Fig. 4
    is normalized at 1550 nm).
11. The 10.7 / 13.5 dB insertion losses are scoped `device_total` on the PS row (the paper calls them "insertion loss
    of the device"; output-side collection not described), not `fiber_to_fiber`.

## Registry gaps

- `back_reflection_db` for `polarization` (xiong2015 p.5 Fig. 5: simulated reflection <= -16 dB TE / <= -20 dB TM at
  1550 nm; p.5 Fig. 3: below -15 dB for all L; the low reflection of the blocked polarization is the paper's key
  claim against Bragg-type SWG polarizers). Proposed: allow `back_reflection_db` for polarization (reflection into
  the input port for the stated input polarization).
- `beat_length_um` (or `coupling_length_um` widened to performance use) for two-mode-interference / directional
  couplers (yang2009 p.3 Fig. 3: measured fundamental coupling lengths 1.8 um TE-like and 2.4 um TM-like). Proposed
  definition: measured or calculated beat (fundamental coupling) length L_pi = lambda / (2 delta n) of the stated
  mode pair, method in condition.
