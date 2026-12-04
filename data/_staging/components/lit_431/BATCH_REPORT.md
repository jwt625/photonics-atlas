# lit_431 batch report

Distilled 2026-12-04. Papers: lit:christiansen2020, lit:siew2018, lit:marpaung2015, lit:rasras2009. Totals: 16
components / 87 metric rows / 0 attribute rows (no modulator rows). `merge_component_staging.py
data/_staging/components/lit_431 --dry-run`: 0 errors (the 3 duplicate-value warnings are pre-existing merged rows of
other papers). Page-1 titles checked: all four cached texts are their source rows' papers (christiansen2020 is arXiv v4
of the JOSA B tutorial, same title). No existing component rows for these sources. Notes grepped for component ids,
decision / rule / batch references and e-mail addresses: none.

## christiansen2020 (0 components / 0 metrics)

Topology-optimization tutorial (DTU). Its own content is two 2D (TE / TM, material-invariant out of plane) COMSOL
model problems: cylindrical metalenses (Secs. VI-VIII) and a Si-in-air wavelength demultiplexer 1300 / 1550 nm
(Sec. IX, Tables IV-VII: absolute transmittance about 0.30-0.32, relative about 0.69-0.86 for the dilated / nominal /
eroded designs, p.16 Table VII). Nothing entered: these are 2D pedagogical model problems with no layer stack or
thickness (not a realizable component design), no fabrication or measurement; all other devices are cited (refs.
[10]-[20]). Judgment call for the auditor: the demultiplexer could alternatively be a `row_kind: design`
`wdm.other` row with simulated transmittance; I did not enter it because a 2D, unclad Si-in-air transmittance is not
comparable with any 3D component in the atlas.

## siew2018 (6 components / 43 metrics)

- Rows `cmp_lit_siew2018_ridge_w{1,2,3,4,5,7}um`, `waveguide_platform.straight`, platform `lnoi_strip` (z-cut 700 nm
  LN fully etched by Ar milling, the last 20 nm removed, p.5-6), one row per etch-mask width (Fig. 9 has data at 1, 2,
  3, 4, 5 and 7 um; no own point at 6 um).
- Propagation loss, method `direct` (Fabry-Perot fit of transmission + reflection, facet reflectance fitted), basis
  `measured` for the printed values: 7 um TE 0.268 dB/cm (p.8, Table 1; Fig. 8 at 1,550 nm), 7 um TM 1.3, 5 um TE 0.33,
  5 um TM 2.8 (Table 1). Widths 1-4 um TE / TM read off Fig. 9 (`extracted_from_figure`, +/- 0.1 dB/cm reading; high-DPI
  render of the vector figure): TE 4.1 / 3.8 / 2.7 / 1.8, TM 8.1 / 8.2 / 7.8 / 6.7 dB/cm.
- Per row: width (etch-mask width, `design_target`), film thickness 700 nm (`design_target`), sidewall angle about 45 deg
  (`author_estimate`: a process result with no stated measurement), film indices n_o 2.204 and n_e 2.155 at 1539 nm
  (prism coupling, `measured`, entered on every width row as the shared film, shared-stack precedent). 5 um row: AFM
  sidewall Rq 8.3 nm (`measured`, with the authors' accuracy caveat).
- Not entered: end-facet reflection 12.5 % of the 7 um fit (p.8; registry gap below); Ra 6.9 nm (only Rq is a parameter);
  r-square values; supplier indices 2.211 / 2.138 (vendor values); simulated effective indices (Fig. 3, no printed
  values); all Fig. 9 / Table 1 values of other works (refs. [5]-[7], [19]-[22]); Ti-diffused 0.086 dB/cm (cited).
- Wavelength: only the 7 um TE value has a stated wavelength (Fig. 8, 1,550 nm); the other loss rows carry 1550 nm with
  `wavelength_inferred` (abstract "at 1.55 um", method described at 1550 nm).
- Fab / facility: `fab_org_ids` = IEMN (`org_institut_delectronique_de_microelectronique_et_de_nanotechnologie`),
  borderline: the only site statement is the acknowledgment thanking a named IEMN staff member for help with focused
  ion beam etching (facet polishing, p.10; staff help with device fabrication kept as borderline fab). The first-person
  "we have fabricated" (p.1, p.3) names no org and the authors are at NUS (ECE and Physics), University of Hyogo and
  IEMN / University of Valenciennes, so NUS is not entered. No facility. No missing orgs.
- Judgment calls: (1) IEMN as the only fab org (borderline staff-thanks reading; the alternative is fab empty). (2)
  Fig. 9 own series carry no legend: TE = red squares / TM = blue circles assigned from the text (TM higher) and Table 1.
  (3) Whether the Fig. 9 / Table 1 losses are post-GCIB is not stated explicitly (note on each row).

## marpaung2015 (2 components / 12 metrics)

- `cmp_lit_marpaung2015_as2s3_rib_wg` (`waveguide_platform.straight`, platform `other`, As2S3 rib 4 x 0.85 um, 6.5 cm):
  chip insertion loss 9.5 dB typical (`fiber_to_fiber`, lens-tipped fiber, p.3) and 8.5-9.3 dB over the three later
  experiment sets (range, n = 3, p.4-5); length (derived from 6.5 cm), width 4 um and height 0.85 um (`design_target`).
- `cmp_lit_marpaung2015_as2s3_sbs_gain` (`amplifier.other`, same waveguide, one row per class; kittlaus2016 SBS
  amplifier precedent): SBS gain 0.8-11.6 dB (pump-power sweep, Fig. 3(b)), < 1 dB at about 8 mW (Fig. 2(d)), 4 dB at
  21 dBm pump at the facet (Sec. 5), 4 dB at 100 mW pump (Sec. 6); SBS loss as `extinction_db` 0.8-8.1 dB (sweep) and
  17 dB at 28 dBm pump at the facet (Sec. 5, Fig. 4(a) caption); length. Gain definition (on-off) not stated (noted).
  Probe wavelength not printed (pump 1550 / 1550.43 nm used, `wavelength_inferred`).
- Not entered and why: all microwave-photonic filter results (stopband suppression 55 dB / > 51 dB / > 50 dB, RF 3-dB
  bandwidth 32-88 MHz, 1-30 GHz tuning, interferer suppression 47 dB, RF insertion loss -37.7 / -31.3 / -30 dB, Q 375,
  fractional tuning 2900 %): system-level RF metrics of a link with an off-chip purchased DPMZM, EDFA and photodetector;
  no component class; kept in the amplifier-row notes. Brillouin gain coefficient 0.74e-9 m/W (printed with ref. [23],
  p.3; cited and no parameter). Brillouin linewidth 58 MHz (model input, no parameter). Abstract / intro "8-12 mW,
  1-4 dB" (does not match the per-experiment values). 400 mW facet power budget (operating choice, not a damage limit).
  Purchased DPMZM (EOSPACE; Vpi 5 V, IL 5 dB, 35 GHz) and photodetector (u2t; 0.6 A/W, 50 GHz): setup equipment.
  1.1 dB/facet inverse-taper coupling and the -2 dB projection (p.6): cited / projection. Table 1 other technologies.
- Fab / facility: no fabrication statement and no facility (funding only): fab empty. No missing orgs.
- Judgment calls: (4) SBS gain / loss of the waveguide entered as an `amplifier.other` row (as kittlaus2016), with SBS
  loss in `extinction_db`; alternative: no amplifier row and SBS values in notes. (5) the MWP filter itself gets no row.

## rasras2009 (8 components / 32 metrics)

Several numbers are missing from the text layer (glyph loss around "~" and minus signs); all values were read from the
page renders (p.3-4).

- `cmp_lit_rasras2009_pole_zero_notch_filter` (`wdm.other`, as the fandino2016 RAMZI filter; `soi_strip` buried
  channel waveguides): 3-dB notch width 0.625 GHz (single notch, Fig. 7(a)), 2 GHz (two-notch configuration, Fig. 7(b)),
  null depth 33 dB, FSR 43 GHz (measured-response section; Fig. 7(b) R2 notch period consistent), fiber-to-fiber IL
  ~12 dB TE, average tuning power 160 mW, footprint 1.75 mm2 (derived to um2), bend radius 7 um, 0.2 um Si / 3 um BOX.
- `cmp_lit_rasras2009_tunable_apf_ring` (`resonator.ring`): round-trip loss 0.18 dB (`roundtrip_loss_db`,
  `ring_extraction`, measured; abstract and p.4).
- `cmp_lit_rasras2009_taper_mode_converter` (`fiber_chip_coupler.edge`): ~4.5 dB/facet to SSMF (`per_facet`,
  measured, method unspecified).
- `cmp_lit_rasras2009_wg_w{0p5,1p0,1p5,2p0,3p0}um` (`waveguide_platform.straight`, test structures): propagation loss
  from the racetrack RTL-vs-length slope (`ring_extraction`): 3.0 um printed ~0.25 dB/cm (`measured`; "widths greater
  than 2 um", abstract 0.25 dB/cm); 0.5 / 1.0 / 1.5 / 2.0 um read off Fig. 6(b) (7.5 / 3.5 / 1.2 / 0.25 dB/cm,
  `extracted_from_figure`, raster render, +/- 0.15 dB/cm); widths from the Fig. 6(b) data positions
  (`extracted_from_figure`); 0.2 um Si / 3 um BOX.
- Not entered: RF-domain results (average RF 3-dB width 910 MHz, null depths > 30 dB, 2-15 GHz RF tuning, 25 MHz notch
  positioning; link with an off-chip LiNbO3 modulator, amplifier, detector, TIA; in filter notes); calculated Fig. 2 /
  Fig. 3 / Table I design values; < 1 dB/facet with lensed fibers (cited ref. [8]); 1.5-3 um cladding range and
  sidewall-smoothing results (cited ref. [5]); Fig. 7(b) intermediate notch depth (not printed; only a figure read of
  about 10 dB would be possible, left out as the configuration is a tuning illustration).
- Fab / facility: `org_bae_systems` on every row ("The device was entirely fabricated at BAE Systems CMOS foundry",
  p.3 Sec. IV-A); `process_name` "BAE Systems CMOS foundry, 248 nm DUV lithography" (guan2014b style). No facility. No
  missing orgs.
- Judgment calls: (6) 3-dB notch width conflict: 625 MHz in the results (p.4) and introduction (p.1) vs 0.6350 GHz
  in the abstract and 635 MHz in the summary (p.5): two mentions each; the results-section value 0.625 GHz is entered
  with a conflict note (lit precedent of keeping the printed value with an inconsistency note); the alternative is to
  leave it empty. (7) BAE fab also on the racetrack waveguide-loss test rows: the foundry sentence names "the device";
  the abstract ties the waveguide loss to the filter's waveguide design (borderline, noted). (8) The 2.0 um waveguide
  point is a figure read (the printed "~0.25 dB/cm for widths greater than 2 um" does not strictly cover 2.0 um); only
  the 3.0 um row carries the printed value as `measured`.

## Registry gaps

- Facet reflectivity of a straight waveguide (siew2018 p.8: 12.5 % end-facet reflection fitted for the 7 um TE
  waveguide). `reflectivity_pct` is allowed for reflector / wdm / laser only, `back_reflection_db` for waveguide_platform
  only for on-chip transitions. Proposed: allow `reflectivity_pct` for `waveguide_platform` with the definition "power
  reflectivity of a waveguide end facet or interface (which in condition; fitted vs measured in notes)".
- Brillouin parameters (marpaung2015, both not entered here for other reasons as well): Brillouin linewidth (58 MHz,
  model input) and Brillouin gain coefficient gB (m/W; cited). Same gap as kittlaus2016 (GB, Brillouin frequency); a
  `brillouin_gain_coefficient_per_w_m` and `brillouin_linewidth_mhz` pair for amplifier / waveguide_platform would hold
  them.
- Microwave-photonic filter metrics (RF notch suppression, RF 3-dB width, RF tuning range, RF insertion loss):
  marpaung2015 and rasras2009 both report them for links with off-chip modulators; no class or parameter. Not proposed
  for this atlas (system-level), recorded for the coordinator.

## Missing orgs

None (IEMN and BAE Systems are in the registry; no facility named in any paper).
