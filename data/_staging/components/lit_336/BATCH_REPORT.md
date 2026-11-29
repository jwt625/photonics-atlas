# Batch lit_336 report

Papers: lit:subbaraman2015, lit:lu2013, lit:liu2019d. Verified 2026-11-29.
Totals: 15 components, 90 metric rows. `merge_component_staging.py data/_staging/components/lit_336 --dry-run`:
+15 components, +90 metrics, 0 errors (2 warnings, both on rows of other batches: guo2024a, ni2025b).

Page-1 checks: all three cached texts are the papers of their source rows. subbaraman2015 ("Recent advances in
silicon-based passive and active optical interconnects", Optics Express 23(3) 2487) and lu2013 ("Nanophotonic
computational design", Optics Express 21(11) 13351) are the journal PDFs. liu2019d is arXiv:1812.06904 v1 with the
journal title on page 1 ("Arbitrarily routed mode-division multiplexed photonic circuits for dense integration");
only the preprint's own text and figures were used (the SI it refers to is not in the cached file). None is a
correction or erratum.

## lit:subbaraman2015 (review, Omega Optics / UT Austin) - 0 components / 0 metrics

- Review article. Every device value carries a citation (rule 3); the group's own devices are restated from their
  earlier papers with the reference attached (D259 / D408): SWG grating coupler 59 % / 60 nm 3-dB BW and 72 %
  calculated ([25], p.12), 1x12 MMI < 1 dB output variation ([53], p.14), 0.94 um two-mode-interference polarization
  splitter > 15 dB over 50 nm with its geometry ([67], p.15), index-engineered MMI crossing 0.019 dB / < -40 dB and
  the 101 x 101 array spectrum ([79], p.17, Fig. 7), PCW thermo-optic MZI switch 20 us / 80 mW ([125], p.19),
  PCW modulators ([157], [200]; also EO atlas scope, rule 2).
- Only uncited own content: the numerical 10 x 10 MIMO dense-waveguide-array study (p.24: 250 nm spacing, -18.1 dBm
  for BER 1e-12, 73.5 deg phase tolerance, 13.33 Gbit/um/s). System / link-level quantities with no registry
  parameter and no characterized component: not entered.
- Fab / facility orgs: none (no fabrication in this paper).

## lit:lu2013 (inverse-design method, simulation only) - 12 components / 64 metrics

All rows `row_kind design`, basis `simulated` (3D FDFD), platform `soi` (Si 250 nm slab completely surrounded by
silica, p.4 Sec. 4; fujisawa2017 / chen2015c precedent), core thickness 250 nm `design_target` on every row. No fab
or facility org (no fabrication; the acknowledgment is a grant, D80c).

- TE and TM fundamental-to-second-order mode converters (`mode_converter.converter`): 86.4 % / 76.9 %
  `coupling_efficiency_pct`, residual fundamental 0.7 % / 1.0 % as `crosstalk_db` 21.55 / 20.0, footprint
  1.6 x 2.4 um (3.84 um2, derived).
- Spatial mode splitter (`mode_converter.mdm_mux`): 88.7 % / 77.4 % per output arm, rejection 0.27 % / 0.20 % as
  `crosstalk_db`, 2.8 x 2.8 um.
- TE/TM splitter (`polarization.pbs`): 87.6 % (TE, upper) / 88.8 % (TM, lower) as `insertion_loss_db` 0.575 / 0.516,
  2.8 x 2.8 um.
- Wavelength splitter 1550 / 1310 nm (`wdm.other`): 83.2 % / 78.7 % as `insertion_loss_db`, rejection 0.49 % /
  1.66 % as `crosstalk_db` (type not stated), 2.8 x 2.8 um.
- Broadband wavelength splitter (`wdm.other`, sibling design): Fig. 24 reads (about 0.84 at 1550 nm, 0.82 at
  1310 nm, +/- 0.02) as `insertion_loss_db`; stable operating points >= 80 % at 1336 / 1554 nm over 0-905 K
  temperature shift (`le` 0.969 dB, Fig. 26); > 70 % at both central wavelengths under 8 nm over- / under-etch
  (`lt` 1.549 dB, one row, band unspecified per rule 7).
- 3x3 and 4x4 hubs (`crossing.other`): per-input efficiencies as `insertion_loss_db`, n_inputs / n_outputs.
- 2x2x2 hub (`wdm.other`): bar at 1550 nm, cross at 1310 nm, four efficiencies as `insertion_loss_db`.
- Compact, mode-splitting and wavelength-splitting normal-incidence fiber couplers
  (`fiber_chip_coupler.grating`): 51.5 %; 32.6 % / 22.7 %; 31.6 % / 28.6 % as `coupling_efficiency_pct`
  `per_coupler`, model fiber in condition, fiber angle 0 deg, etch depth 125 nm (derived: half of 250 nm).
- Conversions: printed % efficiencies are kept as `coupling_efficiency_pct` where the class allows it
  (mode_converter, fiber_chip_coupler); for polarization / wdm / crossing they are entered as
  `insertion_loss_db` = 10*log10(1/eta), and rejection % as `crosstalk_db` = 10*log10(1/r); arithmetic on simulated
  values stays `simulated` (D83f), printed % and formula in notes.
- Wavelengths: taken from the text or, where the text gives none, from the printed field-plot labels (TM converter
  Fig. 4, spatial splitter Fig. 6, TE/TM splitter Fig. 8, hubs Figs. 12 / 14, compact coupler Fig. 18,
  mode-splitting coupler Fig. 20 = 1310 nm); noted on each row.
- Not entered: TE/TM-splitter rejection powers 1.06 % / 0.58 % (p.8 Fig. 8; no crosstalk parameter for
  polarization, see registry gaps); the 905 K temperature span and the 8 nm etch tolerance as stand-alone values
  (no parameter); Fig. 27 labels 73 % / 78 % (curve they mark not stated, D159); Fig. 23 broadband curve of the
  narrowband splitter (no printed value beyond Fig. 10); performance specifications (>= 90 %, <= 1 %; targets, not
  results); pixel size 40 nm (no parameter; component note); hub / coupler footprints (not printed, scale bars only).

## lit:liu2019d (arXiv preprint of the Nat. Commun. paper) - 3 components / 26 metrics

- `cmp_lit_liu2019d_3mode_meta_bend` (`waveguide_platform.bend`, soi): measured 90-deg bend loss 0.78 / 0.8 /
  0.9 dB (TE0 / TE1 / TE2, reference-structure normalization, 1500-1580 nm), simulated 0.56 / 0.76 / 0.81 dB;
  effective radius 3.9 um and inner radius 2.75 um, width 2.3 um, Si 220 nm, BOX 2 um, etch 220 nm.
- `cmp_lit_liu2019d_3mode_meta_crossing` (`crossing.other`, soi, test structure): measured per-crossing loss
  0.3 / 0.56 / 0.7 dB from cascaded crossings (method cutback), CT about -30 dB average (`approx` 30, mean);
  simulated 0.22 / 0.55 / 0.6 dB and CT < -30 dB; footprint 8 x 8 um (64 um2), I/O width 1.4 um, Si 220 nm,
  etch 220 nm.
- `cmp_lit_liu2019d_te_gc` (`fiber_chip_coupler.grating`): ~6 dB per grating (`approx`, `per_coupler`, method
  unspecified, C band inferred), fiber tilt 10 deg.
- Not entered: inter-mode crosstalk of the bend (measured < -20 dB 1500-1580 nm, p.2; simulated < -20 dB, Fig. 1)
  because `crosstalk_db` is not allowed for waveguide_platform (registry gap below); the meta-structure MUX / DEMUX
  (3.4 x 3.9 um2, p.2) has no performance value in the main text (SI only), geometry-only -> no row; MDM circuit 1
  (~8 dB average IL, CT < -25 dB, p.4) and circuit 2 (13 dB average IL, CT "lower than 30 dB", p.4) are
  multi-component circuits whose IL is not isolated per component (and the circuit-1 text says "two times cross
  connect" while the circuit has one crossing); 3 x 100 Gbit/s DMT routing, SNR / bit loading, BER (system level);
  "efficiency drops less than 2 %" without three holes (simulated sensitivity, no parameter); DBS run times.
- Fab: empty. The paper says "we fabricated an MDM circuit" (p.2) and the Methods are passive (p.6), but the authors
  are at three institutions (Harbin Institute of Technology (Shenzhen); Shanxi University collaborative center; SJTU)
  and the preprint has no author-contributions statement, so the fabricating org is ambiguous (rule 12, D80b).
  `process_name` empty (EBL; the "90 nm CMOS" remark on p.6 is a feasibility statement, not the process used).
  No facility statement. No missing orgs to report (HIT Shenzhen exists as `org_harbin_institute_of_technology_shenzhen`
  if the coordinator rules otherwise).

## Judgment calls

1. lu2013 hubs (fixed port permutations) typed `crossing.other` (the paper calls them "general cross-connect
   structures", p.8); the wavelength-dependent 2x2x2 hub typed `wdm.other`. Alternative: switch_fabric.other is not
   apt (passive, not switchable).
2. lu2013 normal-incidence inverse-designed couplers typed `fiber_chip_coupler.grating` (surface diffractive coupler,
   the paper cites a grating-coupler reference for the device type, p.11); `other` would also fit.
3. lu2013 mode-splitter arm assignment: efficiencies are per output arm; which input mode goes to which arm is not
   printed, so `mode` says so.
4. liu2019d bend values entered as `bend_loss_db_per_90` with the printed "The bend is measured to have ILs of ...";
   the test circuit has two cascaded bends and the paper does not say whether the normalized circuit loss was
   halved (note on each row). Per-crossing values kept `measured` with method cutback (extraction arithmetic not
   stated).
5. liu2019d IL values carry the 1500-1580 nm range (the text gives one value per mode for the 80 nm measurement,
   statistic not stated).

## Registry gaps

1. `crosstalk_db` for `waveguide_platform` (multimode bends): skipped liu2019d inter-mode crosstalk < -20 dB measured
   (p.2 Results, Fig. 2(d)-(f)) and simulated (p.2, Fig. 1(e)-(g)). Proposed: allow `crosstalk_db` for
   waveguide_platform with the definition "inter-mode crosstalk of a multimode waveguide element (bend, taper), mode
   pair in condition".
2. `crosstalk_db` (or a rejection parameter) for `polarization`: skipped lu2013 TE/TM-splitter rejection 1.06 % /
   0.58 % (p.8 Fig. 8). Proposed: allow `crosstalk_db` for polarization ("power into the wrong output port relative to
   input, positive dB").
3. Temperature-shift operating span: lu2013 905 K with efficiency >= 80 % (p.16 Fig. 26). Proposed
   `athermal_span_k` ("temperature-shift span over which the stated performance criterion holds"); low priority
   (single simulated case).
4. Fabrication (etch-bias) tolerance: lu2013 +/- 8 nm over- / under-etch with > 70 % (p.16 Sec. 4.5.2); D81 deferred
   tolerances, listed for the same queue.
