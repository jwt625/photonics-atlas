# lit_436 batch report

Distilled 2026-12-04. Papers: lit:munoz2002, lit:doerr2011a, lit:deng2016a, lit:malik2013. Totals: 20 components / 103
metric rows / 0 attribute rows (no modulator in any paper). `merge_component_staging.py data/_staging/components/lit_436
--dry-run`: 0 errors (the remaining warnings are pre-existing merged rows of other papers). Page-1 titles checked against
the source rows: all four cached texts are their papers (doerr2011a title line break "1 / 2" only; printed in JLT vol.
30 no. 4, 2012, published online 2011). No existing component rows for these sources. None of the texts is
`garbled_text_layer` or `low_text`; doerr2011a's text layer drops most numbers (symbols and values missing), so every
doerr2011a value was read from the page renders `figures/page_02.png`-`page_06.png`. deng2016a equations and tables are
fragmented in the text; Table 1 / Table 2 values read from `page_06.png`. munoz2002 Table III read from `page_07.png`.

## doerr2011a (9 components / 34 metrics)

Journal version of the authors' OFC 2011 postdeadline paper (ref. [10], "we describe in further detail"): values kept
(journal extension of the authors' own conference paper).

- `cmp_lit_doerr2011a_wss_1x2` `switch_fabric.wss`, `si_sin_multilayer`: lowest fiber-to-fiber IL ~26 dB (best,
  measured), switch crosstalk ~20 dB, PDL 5-8 dB (range, full chip), 32 pixels, footprint 3.0 x 5.5 mm2 (derived).
- `cmp_lit_doerr2011a_mzi_switch_1x2` `switch_fabric.other`: Table II "MZI switch" 1 dB (both MMIs; author_estimate).
- `cmp_lit_doerr2011a_suspended_heater` `phase_shifter.thermo_optic`: P_pi ~5.3 mW (measured; "MZIs require ~5.3 mW to
  switch", 5.3 mW/pi), heater ~740 ohm, length 200 um (design).
- `cmp_lit_doerr2011a_sin_2d_gc` `fiber_chip_coupler.grating` (Si3N4 2-D): 7 dB per coupler (loss breakdown,
  author_estimate), pitch 1050 nm, 13 periods, 5 deg, Si3N4 400 nm.
- `cmp_lit_doerr2011a_sin_awg` `wdm.awg`: 4 dB (loss breakdown, author_estimate), crosstalk ~35 dB far from the
  passband (Fig. 10), AWG alignment within +/-0.13 nm (`wavelength_spread_nm`, le), pixel pitch 100 GHz / 0.8 nm
  (author_estimate), 40 arms, order 39, bend radius 50 um.
- `cmp_lit_doerr2011a_sin_si_taper` `waveguide_platform.transition`: 0.5 dB each (Table II; author_estimate), layer
  thicknesses.
- `cmp_lit_doerr2011a_sin_crossing` `crossing.other`: ~0.35 dB at 1515 nm, ~0.5 dB at 1535 nm per crossing (`derived`:
  the authors' own inference from the spectral tilt across 31 extra crossings), 90 deg, 1.4 um wide.
- `cmp_lit_doerr2011a_sin_waveguide` / `_si_waveguide` `waveguide_platform.straight`: ~3 / ~2 dB/cm at 1525 nm
  (author_estimate, origin not stated), thicknesses.
- Not entered: polarization-dependent wavelength shift ~0.16 nm (p.5 Sec. III-D; `pd_wavelength_shift_nm` is wdm-only,
  the value is a whole-WSS figure; registry gap below); minimum switchable channel spacing 200 GHz (derived from two
  pixels per channel; notes); Table II "Prop. loss in conn. w.g.s 2 dB" (in the Si3N4 waveguide notes, no length to make
  it per cm); Fig. 10 passband peak about -21 dB fiber-to-fiber through the Input to Test path (path content not
  stated, not separable); calculated over- / undersampled AWG responses (Fig. 5(c), illustrative); "~10 times larger"
  than the suspended Si wire of ref. [9] (cited comparison); WSS pixel pitch (no switch_fabric channel-spacing
  parameter; entered on the AWG row instead).
- Fab: `org_astar_ime` on all rows, borderline: the acknowledgment thanks two named IME staff "for discussions and
  fabrication" (p.6); the text has only passive "The chips were made using 248-nm lithography on an 8-inch
  silicon-on-insulator wafer" (p.3). All authors at Bell Laboratories, Alcatel-Lucent. `process_name` left empty (248-nm
  lithography is a lithography step, not a printed process name). No facility.

## deng2016a (7 components / 29 metrics)

Journal version of the authors' Group IV Photonics 2016 paper (ref. [26], "preliminary results"): values kept.

- `cmp_lit_deng2016a_athermal_flat_mz` `wdm.cascaded_mzi`, `soi`: thermal drift ~-5 pm/K around 1550 nm (25-45 C),
  1-dB bandwidth 5.5 nm (Ch.1) / 5.0 nm (Ch.2), FSR 14.7 nm, crosstalk ~13.6 dB, IL 0.4 dB (Ch.1) / 1.4 dB (Ch.2) scope
  `unspecified` (normalization not stated), footprint 170 x 580 um (derived), 2 stages.
- `cmp_lit_deng2016a_dc1` / `dc2` / `dc3` `splitter.directional_coupler`: fabricated kappa^2 0.38 / 0.25 / 0.08 entered as
  `split_ratio_pct` 38 / 25 / 8 (derived, x100; +/- in notes), coupling lengths 10.5 / 7.0 / 2.4 um.
- `cmp_lit_deng2016a_strip_wg` (`soi`) and `cmp_lit_deng2016a_strip_slot_wg` (`soi_slot`) `waveguide_platform.straight`:
  propagation loss 4.39 and 20.08 dB/cm `derived` from the printed field attenuation factors 0.98 +/- 0.01 over 400 um and
  0.88 +/- 0.03 over 553 um (-20 log10(a) / length; ring method of ref. [29]); widths 450 / 600 nm, slot 200 nm, lengths.
- `cmp_lit_deng2016a_mmi_strip_slot_converter` `mode_converter.converter`: 0.26 dB per converter (`derived`,
  -20 log10(0.97), cascaded converters), Wm 1.25 um, Lm 1.40 um, L 5 um, slot 200 nm.
- Not entered: relative attenuation factor a = 0.84 +/- 0.03 (a ratio of the above, notes); required coupling
  coefficients of Table 2 (calculated design targets); Fig. 3(b) simulated TO_g curves (no printed values); the ~80 pm/K
  of traditional MZ filters (comparison, not this device); Eq. (1)-(6) design theory; slab 90 nm (kept in
  core_material / condition text, no clean parameter for the slab under a partial slot).
- Fab: `org_astar_ime` from "The device fabricated by Singapore A*STAR Institute of Microelectronics (IME) Multi-Project
  Wafers (MPW)" (p.5); `process_name` "IME Multi-Project Wafers (MPW)" as printed. No facility.

## malik2013 (3 components / 27 metrics)

- `cmp_lit_malik2013_ge_awg_5x200ghz` `wdm.awg`, platform `other` (Ge-on-Si): IL 2.5 dB TE / 3.1 dB TM (Gaussian fit of
  the central channel, normalized to a straight reference waveguide with tapers: `de_embedded`, measured), side-lobe
  crosstalk ~20 / ~16 dB, polarization-dependent channel shift 51 nm, design spacing 200 GHz / 18 nm, FSR 146 nm, 5
  channels, 36 arms, Delta L 46 um, 4 um array waveguides at 5 um pitch, n_eff 3.52 / 3.49 and n_g 4.12 / 4.15
  (author_estimate), footprint 1 x 1 mm2, Ge 2 um.
- `cmp_lit_malik2013_ge_wg_2p2um` `waveguide_platform.straight`: cut-back 3.3298 (TE) / 3.7332 (TM) dB/cm at 5.4 um (fit
  slopes printed in Fig. 4), 2.5-3.5 (TE) / 3-4 (TM) dB/cm over 5.15-5.45 um (Sec. V; the abstract says 5.15-5.4 um,
  noted), width 2.2 um, Ge 2 um, 100 um bend radius (simulated as loss-free; design_target).
- `cmp_lit_malik2013_ge_taper_edge` `fiber_chip_coupler.edge`: ~7.5 dB fiber to tapered waveguide, both polarizations,
  `per_coupler` (the paper's wording names one interface; how the two facets were split is not stated).
- Not entered: TDD 1e7 cm-2, 850 C anneal, 400 um thinned substrate (process facts, notes); laser power 60 mW / 7.5 mW in
  fiber (setup, rule on measurement equipment); MMI-combiner 7 dB theoretical comparison; comparison to the SOI AWG of
  ref. [5]; TE / TM centre wavelengths of the channels (no printed value; Fig. 6 reading given only in notes).
- Fab: empty. The Ge film was grown "at imec on 200 mm wafers" (p.1 Sec. II; film supply, a note); patterning stated
  passively, no org named; authors at Ghent University (Photonics Research Group) and imec. No facility.

## munoz2002 (1 component / 13 metrics)

Modeling and design-procedure paper (Fourier-optics AWG model, design flowcharts); no fabricated device.

- `cmp_lit_munoz2002_awg_1x16_design` `wdm.awg`, `row_kind: design`, platform empty (only indices printed): the Sec. V /
  Table III design example, "Obtained" column of the real-mode simulation, all `simulated`: channel spacing 50.34 GHz,
  FSR 1.41 THz (1410 GHz), diffraction loss 3.125 dB (`insertion_loss_db` per_component, includes FPR-to-array coupling
  and diffraction to other orders, excludes fiber coupling and propagation), loss nonuniformity 0.831 dB, 3-dB bandwidth
  18 GHz, crosstalk 38.6 dB (chi_t definition in condition); geometry 200 arms, order 137, 1x16, L_f 20.85 mm, Delta l
  0.1464 mm, 4 um waveguides.
- Not entered: Target / HLR column of Table III (requirements); design graphs Figs. 3-8 (parametric curves, no device);
  gaps 22.61 / 25.959 um, mode-field radius 7.16 um, l0 26 mm, d_w ~30 um (no clean parameter; in notes).
- Orgs: none (no fabrication).

## Judgment calls for the auditor

1. munoz2002: one `design` row for the simulated 1x16 example instead of 0 rows (theory-paper precedents yariv2000 /
   miller2012 / lu1994 are 0 rows; design-example precedents komljenovic2017 / liu2017 keep rows). Delete the row if the
   coordinator treats a model paper's worked example as illustration. Design centre 193.1 THz converted to 1552.52 nm on
   the IL row.
2. doerr2011a fab `org_astar_ime` from the staff thanks "for discussions and fabrication" (borderline, staff-thanks
   precedent); alternative: fab empty.
3. doerr2011a loss-breakdown items (GC 7, AWG 4, transition 0.5, MZI switch 1 dB) entered as `author_estimate` with
   method `loss_breakdown` ("estimated loss breakdown", origin not stated); crossing loss as `derived` (authors' inference
   from the tilt over 31 crossings); waveguide losses ~3 / ~2 dB/cm `author_estimate` (origin not stated).
4. doerr2011a: switch crosstalk ~20 dB put on the WSS row (measured in the WSS spectra), P_pi on the phase-shifter row,
   and a separate MZI switch-element row carrying only the 1 dB estimate; the auditor may fold that row into the WSS row.
5. deng2016a: propagation losses and converter loss derived from field attenuation factors (power = a^2); assumes the
   attenuation of each section is pure propagation loss (stated as attenuation of that waveguide length). DC kappa^2
   entered as `split_ratio_pct` cross-port (derived x100). IL scope `unspecified`.
6. deng2016a converter: concept from the authors' refs. [27], [28] (merged lit:deng2016 is a different, EBL-made design
   with 100 nm slot); the 0.97 factor is printed as this paper's measurement on the IME-made converter, so kept.
7. malik2013: Fig. 4 fit slopes are labelled on a "dBV" lock-in axis; entered as dB/cm because Sec. V presents Fig. 4 as
   the waveguide loss and Fig. 5 (dB/cm) agrees at 5.4 um. Edge-coupler 7.5 dB scope `per_coupler` (wording) vs
   `unspecified`. Platform `other` for Ge-on-Si (no enum value).
8. malik2013 fab empty although imec (co-author org) grew the Ge film; patterning org not stated.

## Missing fab / facility orgs

None. All needed orgs exist (`org_astar_ime`; imec, Ghent University, Bell Labs / Alcatel-Lucent Bell Labs are in the
registry but not assigned as fab).

## Registry gaps

- `pd_wavelength_shift_nm` on `switch_fabric`: doerr2011a WSS polarization-dependent wavelength shift ~0.16 nm (p.5 Sec.
  III-D). Proposed: allow the existing parameter (definition "polarization-dependent shift of a channel / passband
  centre wavelength") for switch_fabric.
- `channel_spacing_ghz` on `switch_fabric`: doerr2011a WSS pixel pitch 100 GHz / minimum channel spacing 200 GHz (p.2
  Sec. II). Proposed: allow for switch_fabric.wss ("pixel / channel grid of a WSS, which in condition"). Entered on the
  AWG row meanwhile.
- Platform value for Ge-on-Si (malik2013, 3 rows `other`): proposed `ge_on_si` ("germanium waveguide core on a silicon
  substrate, mid-IR").
- Gap between arrayed waveguides (munoz2002 G_g 22.61 um, malik2013 1 um): proposed `array_gap_um` for wdm
  ("edge-to-edge gap between adjacent arrayed waveguides at the star coupler").
