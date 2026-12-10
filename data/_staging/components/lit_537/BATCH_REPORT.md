# Batch lit_537 report (2026-12-09)

Papers: lit:zhou2023d, lit:youngblood2015, lit:saynatjoki2011. Totals: 19 components, 122 metric rows, 0 attributes.
`merge_component_staging.py data/_staging/components/lit_537 --dry-run`: +19 components, +122 metrics, errors 0, no
warnings on this batch. Page-1 titles match the source rows for all three papers. No text layer was garbled.

## lit:saynatjoki2011 (Optics Express 2011, slot waveguides and strip-to-slot couplers): 13 components / 88 metrics

- 7 x `waveguide_platform.straight` (platform `soi_slot`), one per rail / slot width design of Table 2 (wr/ws 220/220,
  220/200, 220/180, 220/160, 200/200, 200/180, 180/180). Each has: cutback propagation loss (Table 2, measured, TE,
  wavelength 1530 nm = SLED centre with the 100 nm bandwidth in condition, +/- error in notes), rail width, slot width,
  220 nm Si, 2 um BOX (design_target). Table 1 simulated neff and gamma on 6 designs (simulation wavelength not printed:
  1530 nm inferred). The 200/200 row also has the SEM values (rails ~160 nm, slot ~240 nm, approx, measured, p.5) and
  the Table 3 neff / gamma for that estimated geometry (160/240).
- 6 x `mode_converter.converter` (platform `soi_slot`): strip-to-slot couplers of the Fig. 5 length series, L about 1,
  2, 5, 10, 20, 50 um. insertion_loss_db per_component, cutback over 2-10 coupler pairs. Text values: < 0.15 dB at
  10 um (abstract, measured, lt); ~0.11 dB for couplers >= 20 um (p.7, entered on both the 20 and 50 um rows, measured,
  approx). Fig. 5 readings (extracted_from_figure, +/- 0.01 dB): 0.52 (L ~1), 0.32 (L 2), 0.23 (L 5), 0.13 (L 10).
  Geometry per row: length, tip width 150 nm, strip-tip separation 200 nm, input strip 400 nm, slot 200 nm.
- Not entered: Table 1 row printed "wr 20 / ws 200" (a typo for 220/200 by table order and Table 2; not entered under
  the ambiguous-label rule, noted on the row); Table 3 rows other than 160/240 (the paper does not print which design
  each estimated geometry belongs to; the pairing would need my own inference from the 20 nm line-width loss);
  >99.9 % strip-to-coupler-start mode coupling and the < 2e-4 / < 2e-5 higher-order and radiation coupling (mode overlap
  at the tip junction only, not the coupler transmission); BPM lengths (qualitative per the authors); ~1.5 dB
  insertion-loss reduction by the Al2O3 facet AR coating ("estimated", chip-level); ~6 dB typical fiber-to-fiber chip
  loss (whole chip: inverse tapers, 3.4 mm strip, four 25 um bends, couplers; no component isolated); inverse-taper edge
  couplers and 25 um-radius bends (no isolated value); n2 values (cited); values from refs 9-12 (cited work).
- Fab / facility: empty. Fabrication is passive (p.5 Sec. 3.1, 248 nm DUV on 8-inch SOI, deep trench facets, ALD in a
  Beneq TFS500); authors at Aalto, IME A*STAR, VTT, UEF; no org named for any step. Acknowledgments thank individuals at
  VTT and Aalto for characterization help only (not entered). No missing orgs.

## lit:youngblood2015 (Nature Photonics 2015, arXiv copy 1409.6412, BP waveguide photodetector): 4 components / 18 metrics

- `photodetector.graphene` (2D subtype) 11.5 nm BP with graphene top gate, platform `soi` (110 nm SOI): intrinsic
  responsivity 0.135 A/W and extrinsic 0.0188 A/W at Vbias -0.4 V, VG -8 V; internal QE 10 %; dark current 220 nA at
  -0.4 V (measured); bw3db 2.8 GHz at VG -8 V and 0.0002 GHz (0.2 MHz, derived) at VG +8 V; 3 Gb/s open eye; BP
  absorption 1820 dB/cm (0.182 dB/um, derived; text prints "dB/m", caption and figure "dB/um"); absorbed fraction in BP
  13.8 % (derived 78.7 % x 17.5 %); BP length 6.5 um and thickness 11.5 nm (measured); 110 nm Si, 3 um BOX.
- `photodetector.graphene` 100 nm BP, no top gate: intrinsic responsivity 0.657 A/W and internal QE 50 % at +2 V;
  thickness 100 nm (author_estimate, method not in this copy; caption prints 101 nm).
- `fiber_chip_coupler.grating`: ~25 % per coupler (author_estimate, origin not stated).
- `splitter.other` MZI: fringe ER 26 dB of the planarized MZI before BP transfer (Fig. 1(d) label).
- Not entered: NPDR 85 /mW (no parameter), shunt resistance R_SD > 1 MOhm (no parameter), FET on-off ratio 500, electron
  density 1.6e13 cm-2, the 78.7 % total device absorption (graphene + BP; not the absorber's share), graphene-gate stack
  absorption 1.04 dB/um and pre-dielectric BP 0.203 dB/um (latter in notes), Fig. 3(e) negative-bias responsivity
  (~370 mA/W, not printed). Supplementary Information is not part of this cached copy.
- Fab: empty (Methods passive "were fabricated"; all authors at the University of Minnesota; no author-contribution
  statement in this copy, unlike the youngblood2014 precedent). Facility: `org_university_of_minnesota_nanofabrication_center`
  (p.9 "Parts of this work was carried out in"). Missing org (facility role, same sentence, p.9): "the Characterization
  Facility" (University of Minnesota, member of the NSF Materials Research Facilities Network); not entered, following
  the youngblood2014 precedent that left it out for its generic name.

## lit:zhou2023d (Nature Communications 2023, arXiv copy 2304.14302, electrically programmed GST weight cells): 2 components / 16 metrics

- `phase_shifter.phase_change` (amplitude-only PCM cell, platform `soi_rib`, 120 nm shallow etch of 220 nm Si),
  Ldope 3 um / LGST 2.5 um design: modulation depth 4.13 dB (extinction_db, switching contrast 158.5 %, measured,
  1570.4 nm TE); IL 1.78 dB of the doped section and 5900 dB/cm doped-Si excess loss (0.59 dB/um; both derived, wavelength
  inferred from the setup's CW probe since Supplementary Fig. 5 is not in this copy); total resistance 261.5 ohm;
  18 levels; Erase 6900 pJ and Write 5200-8800 pJ (author_estimate: how the energies were obtained is not stated);
  endurance 100 cycles; Ldope 3 um, LGST 2.5 um, 220 nm Si, 2 um BOX, 120 nm etch.
- `phase_shifter.phase_change` Fig. 1(d) device (measured Ldope 5.4 um, LGST 3.5 um): total resistance 238 ohm plus the
  two SEM lengths.
- Not entered (registry gaps / out of scope): energy per unit modulation depth 1.7 nJ/dB (Erase; p.1, p.3, p.14);
  post-excitation dead times 232 / 356 ns and operation times 282 / 556 ns for Write / Erase (p.7; not a 10-90 % rise
  time); multiplication error SD 0.0034, CNR >= 87.36, image-processing SDs, MNIST accuracies (system results);
  projected 7.3 TOPS/mm2, 10.0 TOPS/W, 0.2 pJ/MAC (hypothetical scaled chip); apodized grating coupler (8 deg fiber
  angle only, geometry without performance: not a row); Al pad thickness 300 nm, GST 30 nm / SiO2 50 nm thickness (in
  core_material / cladding text, no dedicated parameter); doping dose / anneal (process, in core_material).
- Fab / facility: empty. Methods (p.15) passive; authors at Oxford, Exeter, Muenster, Heidelberg (one with a current
  Pittsburgh address); no facility acknowledged. SOI wafer printed "SOITECH" (supplier, notes). No missing orgs.

## Judgment calls for the auditor

1. saynatjoki2011 coupler series: one row per length (deng2016 precedent). Lengths 1 and 5 um and 50 um are read from
   the Fig. 5 marker positions (extracted_from_figure; 1 um approx, reading +/- 0.5 um); 2 um is tied to the printed
   2-um coupler of Fig. 4. The ~1 um point could be dropped if the auditor considers its length not readable.
2. saynatjoki2011: the "~0.11 dB/coupler for couplers at least 20 um long" statement is entered on both the 20 and
   50 um rows (one value applied to each, ayan2023 precedent), basis measured.
3. saynatjoki2011: strip-tip separation 200 nm and input strip width 400 nm come from the coupler design simulation
   section (p.4) and the strip insertion waveguide (p.6); entered as design_target with that condition.
4. saynatjoki2011 propagation loss: wavelength_nm 1530 (SLED centre, stated) not flagged inferred; the value is a
   broadband average (condition says so). Table 1 / Table 3 simulations: 1530 nm inferred.
5. youngblood2015: responsivities and QE are author_estimate (power reference rests on a ~25 % coupler efficiency of
   unstated origin), as in youngblood2014. C band inferred from "telecom band (~1.55 um)" although the Fig. 1(d) MZI
   spectra span 1570-1580 nm (absorption rows carry 1570-1580 nm as plot-axis inferred).
6. youngblood2015: absorbed_fraction_pct 13.8 % derived from "78.7 % ... of which 17.5 % is absorbed by the BP";
   consistent with 0.182 / 1.04 dB/um = 17.5 % (my reading of "of which").
7. youngblood2015 100 nm device: platform `soi` from the Methods (which describe the paper's BP photodetectors on 110 nm
   SOI); the device's own details are in the SI (not cached).
8. zhou2023d: the multilevel (Fig. 2(b), "a device") and endurance ("our device", Supp. Fig. 7) values are put on the
   Ldope 3 um design row because the paper says it chose Ldope 3 um; the Fig. 1(d) device with measured Ldope 5.4 um is
   a separate row. Endurance printed "over 100 cycles" read as "across 100 cycles": value 100 without qualifier.
9. zhou2023d: modulation depth entered as extinction_db (phase_shifter amplitude contrast as stated).

## Registry gaps (skipped value + locator + proposed definition)

- `energy_per_modulation_depth_nj_per_db` (phase_shifter): zhou2023d 1.7 nJ/dB Erase (p.1, p.3, p.14). Proposed:
  "electrical switching energy divided by the optical modulation depth it produces (nJ/dB), transition in condition".
- `switching_time_ns` / dead time (phase_shifter): zhou2023d Write / Erase operation times 282 / 556 ns and dead times
  232 / 356 ns (p.7). Proposed: "time from pulse start until the optical transmission settles to the new state, as
  defined by the paper (definition in condition)".
- `npdr_per_mw` (photodetector): youngblood2015 85 /mW at Vbias -0.4 V (p.5, Fig. 3(a) inset). Proposed: "normalized
  photocurrent-to-dark-current ratio, responsivity / dark current, per mW".
- `shunt_resistance_ohm` (photodetector): youngblood2015 R_SD > 1 MOhm (p.5). Proposed: "dark (shunt) resistance of the
  detector at the stated bias / gate".
