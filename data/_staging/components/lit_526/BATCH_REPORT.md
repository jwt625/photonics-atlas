# lit_526 batch report

Distilled 2026-12-08 (verified_on). Papers: lit:zhu2016, lit:nagarajan2010, lit:wang2015f, lit:roelkens2010a,
lit:yamada2006. Page-1 titles match the source rows for all five (none is a correction or another paper).
Output: 15 components, 96 metric rows, 0 attribute rows (no modulator rows).
`merge_component_staging.py data/_staging/components/lit_526 --dry-run`: 0 errors (the 5 warnings are on rows of
other, already merged papers). Helper script: session scratchpad `lit_526/build.py`.

Three of the five are reviews of the authors' own earlier work (nagarajan2010 and roelkens2010a are marked
"Invited Paper"; yamada2006 is not marked but summarizes "devices that we have developed" and its device sections
cite the authors' own papers). Values reproduced from that earlier work are not entered (skill rule 3, D259 / D259a,
D408, and the D789 refinement for invited progress reviews).

## lit:zhu2016 (IEEE Photonics J. 8(5) 7102112, 2016)

- 3 components, 36 metrics.
  - `cmp_lit_zhu2016_sin_edge_100x900` (fiber_chip_coupler.edge, sin, fabricated): 18 metrics. Measured coupling
    efficiency 96 % at 1550 nm and > 90 % over 1450-1650 nm (per_facet, cutback over 5 / 10 / 15 mm samples, TE);
    simulated 98.4 % (Table I) and > 70 % over 1-2 um; tol_3db_lateral_um measured 1.9 / 1.8 um and simulated
    1.8 / 1.75 um (horizontal / vertical); UHNA3 fiber MFD 4.1 um (`specification`); simulated mode sizes (Table III,
    TE and TM, horizontal / vertical); geometry (100 nm core, 900 nm facet width, about 500 um converter, 5 um BOX and
    top cladding).
  - `..._200x450_design`, `..._300x330_design` (row_kind design): 9 metrics each (Table I efficiency, the stated
    common simulated tolerances, Table III mode sizes, thickness / width).
- Not entered: "typical propagation loss < 2 dB/cm" and the < 0.16 dB Part I + II estimate (p.4, assumed typical
  value, not a measurement of this device); propagation loss extracted by the cutback (not printed); Fig. 9 TE / TM
  efficiency curves (simulated, no printed numbers); cleaving tolerance +/- 200 um and Part I length 500 um (no
  parameter; in component notes); the SMF-28 splice loss of about 0.1 dB (cited, refs [20], [21]); the 0.62 dB GC of
  ref. [14] (other work).
- Fab / facility: none. Fabrication steps are passive with no org named (p.7 Sec. 3.1); no facility acknowledged
  (acknowledgment p.12 thanks individuals for discussions only). No missing org.
- Judgment calls:
  1. Alignment tolerance: the paper defines it as the full 3-dB width (FWHM) of efficiency versus offset (p.6), so
     the printed 3.8 / 3.6 um (measured) and 3.6 / 3.5 um (simulated) are halved into `tol_3db_lateral_um`
     (measured -> `derived`; simulated stays `simulated`, D83f). The vertical axis uses the same parameter with the
     axis in the condition (D460 practice).
  2. The 96 % per-facet value is the printed result of the authors' cutback extraction: `measured` (D167).
  3. Table III TM mode sizes are entered on all three rows with `polarization: tm` even though the coupler is
     characterized in TE; they are the paper's own simulated mode sizes of the same waveguides.
  4. The 200 x 450 and 300 x 330 nm geometries are entered as design rows (simulated only); the tolerance values are
     printed once "for all three waveguide geometries" and are entered on each design row (explicitly stated for
     each, not a single representative).

## lit:nagarajan2010 (IEEE JSTQE 16(5) 1113, 2010, Invited Paper)

- 0 components, 0 metrics.
- Invited review of Infinera's InP PICs ("we will review details of the most advanced InP PICs that we have built
  and reported to date", p.1). Each device section reproduces the authors' own earlier papers: the 40-channel
  transmitter PIC (Sec. III; ref. [18], named "40-channel transmitter [18]" on p.8; Fig. 1 places each PIC next to its
  reference), the 10- and 40-channel receiver PICs with SOA and AWG (Sec. IV; refs. [19], [20], [48]; SOA reliability
  ref. [28]; PD ref. [47]), and the 10-channel (D)QPSK transmitter with nested InP MZMs (Sec. V; ref. [49], "43-Gb/s
  total transmission rate per channel [49]"). Nothing entered (D259a; D789 invited-review refinement; heck2010 /
  derickson1992 precedent).
- Values left out (all Infinera InP, for the auditor): Tx PIC 50 GHz average channel spacing, about 16 nm span, EAM
  S21 down about 1.5 dB at the 20 GHz setup limit (-2 V), Tx SOA gain 13 dB and Psat 15 dBm, AWG 3-dB width 90 GHz,
  adjacent electrical crosstalk about 20 dB, 40 Gb/s eye ER 6-8 dB at 2.5-3.0 V swing and -1.7 V bias; Rx SOA 3-dB
  ASE width 53 nm at 250 mA, median gain 22.7 dB (300 channels, 900 um SOA), PDG < 0.8 dB (95 %), -3 dB Psat 16 dBm,
  intrinsic NF approaching 4 dB; Rx AWG median adjacent crosstalk -32.7 dB, < -29.5 dB (95 %, 900 channels), PDL
  < 0.4 dB (95 %); power flatness < +/- 0.75 dB over 40 channels; PD bandwidth > 10 GHz at -1 V and 20 GHz at -5 V;
  MZM full-swing switching voltage 4-5 V, ER > 20 dB, 20-80 % rise time about 15 ps.
- Judgment call (auditor / coordinator): the manufacturing distributions (Figs. 14, 15, 17, 18: 300 and 900
  channels) might be first published here; none of refs. [18]-[20], [28], [47]-[49] is in the corpus except
  nagarajan2005 (ref. [17], the earlier 10-channel PIC, not these devices), so this cannot be checked. Kept out under
  the invited-review section rule; if the coordinator rules them new, the Rx SOA (amplifier.soa, inp) and Rx AWG
  (wdm.awg, inp) rows above can be added from p.6-7 with fab `org_infinera` (all authors at Infinera, first-person
  "we have built"; the authors' own-process statement "We have used a conventional growth-etch-regrowth technique to
  fabricate our PICs [17]" p.2).
- Org: `org_infinera` exists in the registry.

## lit:wang2015f (IEEE Photonics J. 7(3) 2400110, 2015)

- 8 components, 43 metrics.
  - `cmp_lit_wang2015f_swgc_te_apodized` (fiber_chip_coupler.grating, soi, test_structure): 12 metrics. Measured
    3.2 dB (loopback_half, loopback), 1-dB bandwidth 36 nm, back reflection 24 dB from the 0.07 dB ripple (`derived`),
    centre wavelength about 1585 nm (Fig. 7(a), `extracted_from_figure`); simulated 2.1 dB, 42 nm, reflection > 20 dB,
    about 0.5 dB penalty from the 15 um fiber-chip gap (`misalignment_excess_loss_db`); angle -31 deg, apodized
    periods 480-560 nm (Table 2), 220 nm Si, 3 um BOX.
  - `..._te_uniform`: 7 metrics (3.8 dB `derived` = 3.2 + 0.6; simulated 2.7 dB and reflection > 20 dB; angle,
    period 556 nm, stack).
  - `..._tm_apodized`: 10 metrics (3.3 dB, 37 nm, 21 dB from the 0.15 dB ripple, centre about 1556 nm from
    Fig. 8(a); simulated 2.2 dB, 45 nm; angle 10 deg, apodized periods 895-917 nm, stack).
  - `..._tm_uniform`: 6 metrics (3.9 dB `derived`; simulated 2.9 dB `simulated` = 2.2 + 0.7; angle, period 960 nm,
    stack).
  - Four design rows (`..._{te,tm}_apodized_{box_opt,bottom_mirror}_design`): simulated 1.5 / 1.7 dB with an
    optimized BOX and 0.34 / 0.41 dB with a bottom mirror (p.7, Fig. 6), plus core thickness (2 metrics each).
- Not entered: the 10-device spreads of Figs. 7(b)-(d) / 8(b)-(d) (scatter plots only; described in component
  notes); corner-analysis bounds (Table 3 inputs, dashed lines); un-apodized TE 1-dB bandwidth ("similar"); TM 30 um
  gap (assumed in simulation, no loss printed); leakage-factor curves (Fig. 3); the 127 um pitch (test-structure
  layout); 23.2 deg fiber polish angle (setup, in condition).
- Registry gap: the per-period widths of the major grating line and of the subwavelength line of a fully etched SWG
  grating (Table 1: Grating_w 260 / 575 nm, Sub_w 78 / 140 nm; Table 2: Sub1-Sub8 71-120 nm TE, Sub1-Sub4 173-220 nm
  TM). No role-specific parameter (fill_factor does not fit a period with two Si lines; `subwavelength_period_nm` is
  a period). Proposed: `swg_line_width_nm` (fiber_chip_coupler, free_space_emitter; geometry) "width of the
  subwavelength Si line inside each period of a fully etched SWG grating, design or SEM; which period in condition",
  with the major line in `width_nm` + condition or a companion `grating_tooth_width_nm`. Values are in component
  notes.
- Fab / facility: `org_university_washington` fab ("fabricated using electron beam lithography at the University of
  Washington", p.8) and `org_washington_nanofabrication_facility` facility (acknowledgment p.10); same as the merged
  UBC / UW e-beam precedents (wang2014c, lu2015, zhong2014). process_name left empty (no PDK / process name printed).
- Judgment calls:
  1. Scope: the paper prints the 3.2 / 3.3 dB per coupler from an input / output pair without showing the split;
     `loopback_half` + `loopback` + `measured` as zhong2014 (same group and setup, D452).
  2. Wavelength of the measured values: none printed; the Fig. 7(a) / 8(a) peaks (about 1585 / 1556 nm) are entered
     with `wavelength_inferred: true` and the reading in notes. Simulated rows use the 1550 nm design wavelength
     (Table 1), also inferred.
  3. Back reflection from the ripple: `derived` (authors' conversion of their own measured ripple; the relation is
     not printed). An auditor could prefer `author_estimate`.
  4. Table 2 versus text conflict on the apodized periods (TE 480-560 nm table vs "556 to 505 nm" text; TM 895-917 nm
     table vs "960 to 872 nm" text): the table is entered, the conflict is in notes (D417).
  5. The un-apodized TM design (960 nm, 10 deg) matches the authors' 2014 uniform TM design (lit:wang2014c rows);
     its loss here is a new measurement on a new chip, not attributed to the earlier paper, so it is kept (D408).

## lit:roelkens2010a (IEEE JSTQE 17(3) 571, 2011, Invited Paper)

- 1 component, 7 metrics: `cmp_lit_roelkens2010a_shallow_gc_sim` (fiber_chip_coupler.grating, soi, row_kind
  design): simulated -5 dB coupling of the uniform 70 nm / 630 nm / 50 % grating at 10 deg (p.3, Fig. 3) and its
  geometry (220 nm Si, 2 um BOX).
- Not entered (each device is introduced with a citation of the authors' own paper, D789): gold bottom-mirror GC
  -1.6 dB (ref. [4]), a-Si DBR GC comparable (ref. [5]), Si-overlay GC -1.6 dB, 45 / 90 nm 1-dB / 3-dB widths and
  380 nm overlay teeth (refs. [6], [7]), 1-D grating duplexer about -2.5 dB with 55-60 nm 3-dB widths (ref. [12]),
  2-D GC PDL < 1 dB over 10 nm (ref. [13]), polarization-diversity circuit PDL 1.5 -> 0.15 dB and < 1 dB over 25 nm
  (ref. [14]), 1-D polarization-diversity grating PDL < 1 dB over 1240-1310 nm within a 50 nm 3-dB width (refs.
  [16], [17]), focusing / 2-D curved gratings (refs. [20], [21]), GC-coupled III-V PD (refs. [22], [23]), gold fiber
  probe 15 % with 20 nm Au stripes on 630 nm pitch (ref. [25]). Alignment tolerance +/- 1.5 um (-0.5 dB) and
  +/- 2.5 um (-1 dB) (p.4): device not named (D159) and within the cited high-efficiency section; not entered. The
  0.14 /um optimal field strength and about -1 dB mode-mismatch loss for a 10.4 um MFD (p.3) are generic theory, not a
  component. Inverted-taper < 0.5 dB (ref. [1], other work).
- Fab / facility: none (design row; no fabrication statement for it).
- Judgment call: the Fig. 3 simulation sentence carries no citation, so it is kept as this paper's own simulated
  design (kopp2010 simulated design rows kept under D789). The same basic grating appears elsewhere in the corpus
  (lit:bogaerts2010 "33 % (-5 dB)" author_estimate); if the auditor reads the Fig. 3 result as reproduced from the
  group's earlier work, delete the row (roelkens2010a then has 0 rows). row_kind `design` because the paper has no
  fabricated chip of its own; the grating itself is fabricated in the cited works.

## lit:yamada2006 (IEEE JSTQE 12(6) 1371, 2006)

- 3 components, 10 metrics.
  - `cmp_lit_yamada2006_si_wire_wg` (waveguide_platform.straight, soi): propagation loss 25.6 dB/cm (printed
    2.56 dB/mm, electric field parallel to the substrate = TE, `derived`), 300 x 300 nm, 1 um BOX, 1.0 um cladding.
  - `cmp_lit_yamada2006_facet_tapered_fiber` (fiber_chip_coupler.edge): 8 dB per facet (TE, cutback).
  - `cmp_lit_yamada2006_taper_ssc` (fiber_chip_coupler.edge): 2.0 / 2.9 dB per facet (TM / TE, `derived`:
    (7 - 1.89 x 1.63) / 2 and (10 - 2.56 x 1.63) / 2), tip 100 nm, taper 200 um.
- Not entered, and why (reproduced from the authors' earlier papers, D259a):
  - TM (electric field perpendicular) waveguide loss 1.89 dB/mm and 6.1 dB/facet, the 100-um DC (ER > 20 dB, IL about
    15 dB, 1549 / 1569 nm outputs), the short-DC coupling lengths 10 / 11 um and the 800-um DC 2.5 nm periodicity:
    the same sentences and values are in lit:yamada2005 (ref. [18], already merged with these rows); the OADM section
    itself credits the 10 um DC coupling length to ref. [18] (p.4).
  - Thermo-optic 1 x 1 and 1 x 2 MZI switches (IL 15 / 22 dB, ER 27 / 19 dB and > 30 dB, 90 mW, > 15 nm, about
    100 us, 30 / 100 ohm, 140 x 65 / 85 x 30 um): device-introducing sentence cites ref. [27] (lit:chu2005, already
    merged with identical values).
  - Bragg-grating OADMs (Sec. IV): the device paragraph cites ref. [21] (Yamada et al., APL 86, 191107, 2005, the
    authors' OADM paper; not in the corpus). Values left out: 358 nm period drop at about 1527 nm, 3-dB width 0.7 nm,
    through ER about 8 dB, IL 22 dB through / 24 dB drop (fiber to fiber), excess < 2 dB versus a straight waveguide,
    0.7 nm shift per 6 K, Fig. 12 drop wavelengths about 1502 / 1510 / 1518 / 1526 nm for 346 / 350 / 354 / 358 nm,
    10 nm fins, 500 um grating, 5 um 3-dB couplers.
  - Polymer-clad SSC < 1 dB (ref. [17], other NTT work). Bend loss (Fig. 3: "practically zero" above 5 um; scatter
    only; lit:chu2005 already holds < 0.1 dB at 5 / 10 um).
- Fab / facility: none. The process is first-person (p.1-2) but the authors sit at NEC / OITDA and the University of
  Tokyo (D154 / D395: not one org). No facility acknowledged.
- Judgment calls (auditor):
  1. The paper is not marked "Invited", so the strict reading (D408: only value sentences or figures attributed to the
     earlier paper) would keep the DC, switch and OADM values. They are left out because (a) the DC and switch values
     are verbatim duplicates of merged rows of the cited papers (lit:yamada2005, lit:chu2005), which would double them
     in the atlas, and (b) every device section is introduced with a citation of the authors' own paper (the D789
     invited-review reading). The OADM is the only device whose earlier paper is not in the corpus; if the
     coordinator keeps it under D408, the values above (p.4-6, Figs. 10-12, `wdm.bragg_cdc`, polarization: electric
     field perpendicular = TM) can be added.
  2. TE waveguide / facet values (2.56 dB/mm, 8 dB/facet) and the tapered-core SSC are kept: the earlier paper printed
     only "a little higher" for TE, and the SSC sentences cite nothing (the cited SSC of ref. [17] is a different,
     polymer-clad converter).
  3. Polarization mapped from the printed field orientation (parallel to the substrate = TE, perpendicular = TM),
     wording quoted in notes, as in the merged lit:yamada2005 rows.

## Missing orgs

None. All fab / facility orgs used exist (`org_university_washington`, `org_washington_nanofabrication_facility`);
`org_infinera` exists for the nagarajan2010 question.

## Registry gaps

- `swg_line_width_nm` (proposal above; wang2015f p.4 Table 1, p.5 Table 2).
