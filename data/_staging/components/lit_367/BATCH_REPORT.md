# Batch lit_367 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7, DevLog-007 rulings through D869).
Papers: lit:walker1990, lit:dory2019, lit:fang2011a, lit:kim2015a, lit:kiyat2004. Page-1 titles match the source rows
(dory2019 is the arXiv v4 text of the listed Nature Communications 2019 paper: same work, kept; no supplement in the
cache). IEEE download stamps ignored. No existing merged rows for these papers; none in the EO atlas.
Validation: `merge_component_staging.py data/_staging/components/lit_367 --dry-run` -> +26 components, +133 metrics,
0 errors (the two warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| walker1990 | 1 | 2 |
| dory2019 | 9 | 21 |
| fang2011a | 2 | 39 |
| kim2015a | 11 | 56 |
| kiyat2004 | 3 | 15 |
| total | 26 | 133 |

## walker1990 (Polarization control for coherent communications, JLT 1990)

1 component / 2 rows: `cmp_lit_walker1990_linbo3_pol_controller` (polarization.compensator, platform other, as the
merged noe2016 Ti:LiNbO3 transformer): packaged insertion loss 3.0-3.5 dB (range, scope device_total, band
unspecified: no wavelength with the value, p.9 Sec. III-C), overall length 40 mm (derived).

Not entered:
- LiNbO3 drive voltages (p.11 Sec. III-E): bias V_y 67 V, V_x 84 V for 2 pi TE-TM-TE mode conversion, V_y 46 V for
  2 pi phase shift, operating ranges, and the calculated voltage-length products 450 V mm (phase) / 954 V mm (mode
  conversion). Registry gap: no voltage parameter on `polarization`; `vpi_l_v_cm` / `v_pi_v` are phase_shifter /
  switch_fabric only and `vpi_l_v_cm` excludes EO effects. Values kept in component notes.
- Electrode geometry (18 mm, 5 um centre electrode, 6 um gaps, 250 nm SiO2 buffer): no fitting parameter on this
  class; in core_material.
- PM-fiber-on-piezo controller (Sec. II-C): 3.1 dB overall loss (0.5 dB PM-PM splices, 0.8 dB PM-SMF splices), 85
  turns per cylinder, 500 V per cylinder for +/- 2 pi, 20 kHz piezo bandwidth, about 1 s response, 15 ms acquisition
  time with a faster control unit, one SOP revolution per 70 s. Not entered: an actuated all-fiber device is neither
  chip-scale nor a fiber-coupled passive part (D411, Contract v4 scope). Judgment call J1.
- Four fiber squeezers (Sec. II-B), fiber-loop / fractional-wave controllers (Sec. IV, design rules with the cited
  bending constant), PLZT and Faraday schemes: theory, cited or no own values.

Fab / facility: fab empty. The acknowledgment (p.20) thanks four named people "for manufacturing the lithium niobate
polarization controllers" without naming their org; the authors are at British Telecom Research Laboratories. Not
inferred (D80b); judgment call J2 (D84b would give `org_bt_research` if the auditor reads the thanks as BT staff).

## dory2019 (Inverse-designed diamond photonics, arXiv v4 of Nat. Commun. 2019)

9 components / 21 rows. Fab `org_stanford_university` (p.7 author contributions: C.D. fabricated the sample);
facilities `org_stanford_nanofabrication_facility` + `org_stanford_nano_shared_facilities` (p.7 "performed at"; 2019,
pre-merger names, D80d). Platform `other` (suspended single-crystal diamond; diamond precedent hausmann2014).
- `..._inverse_vertical_coupler` (fiber_chip_coupler.grating, 7): measured peak efficiency about 21 % (PMF) and
  26.5 % (MMF) per coupler (p.3 Fig. 2(e); peak wavelength about 757 nm read off the plot, wavelength_inferred), mean
  24.2 % over 30 devices (p.4), simulated about 25 % at 737 nm after fabrication constraints (27.5 % before, notes),
  polarization dependence 7.0 dB from the printed five-fold reduction (derived), 1.0 x 1.0 um footprint, 400 nm
  waveguide.
- `..._nanobeam_phc_cavity` (resonator.photonic_crystal, 1): Q about 4000 (q_loaded, unqualified), resonances about
  754 / 757 nm read off Fig. 3(c).
- `..._circuit_nanobeam_pair` (resonator.photonic_crystal, 1): cavity detuning < 1 nm (wavelength_spread_nm).
- `..._inverse_splitter` (splitter.other, fabricated in the Fig. 4 circuit, 2): 50:50 design ratio and 95 % simulated
  efficiency -> excess_loss_db 0.22 (simulated, D83f).
- Five design rows `..._vc_design_*` (Fig. 5(a)-(e), row_kind design): simulated 44.7 / 51.0 / 67.9 / 72.4 / 86.6 %,
  60 nm feature constraint on (a), 10 deg beam tilt on (b)-(e).

Not entered: notch interface (only the cited about 1 % value, rule 3, and count ratios); ratios > 550-fold, 625-fold
(simulated), about 24-fold extraction (no parameter); measured bandwidths "> 70 nm (PMF)" / "> 90 nm (MMF)"
(criterion not stated, so neither bw_1db nor bw_3db); Fig. 2(f) 15-device mean / SD spectra (counts only); 85 deg
undercut (Fig. 2(b), not a sidewall angle); back-reflector distances 400 / 650 nm (no parameter on this class, notes).

## fang2011a (Mode-size converter with high coupling efficiency and broad bandwidth, OE 2011)

2 components / 39 rows.
- `cmp_lit_fang2011a_cantilever_ssc` (fiber_chip_coupler.edge, platform silica per D82f, 35): per-facet coupling loss
  at 1600 nm from Table 2 (TE / TM, with / without index-matching oil: 1.0 / 1.5 / 1.8 / 2.3 dB), spectral ranges over
  1520-1640 nm from the printed "1.2 +/- 0.2" style values (entered as ranges, derived), ~80 % / ~70 % efficiency
  (authors' conversion, derived; note: abstract says "higher than 80 %" while 1.0 dB = 79.4 %), PDL < 1 dB, coupling
  loss variation < 1 dB (wdl_db), 1-dB bandwidth > 120 nm, eight 1-dB alignment tolerances (Table 2, horizontal and
  vertical, D460), fiber MFD 10.5 um (specification), Table 1 geometry.
- `cmp_lit_fang2011a_asi_wire_wg` (waveguide_platform.straight, platform other, 4): 4.0 +/- 1.0 (TE) and 5.0 +/- 1.0
  (TM) dB/cm over 1530-1640 nm (ranges, derived), 220 nm / 500 nm.

Not entered: cleaved-fiber-to-cleaved-fiber reference row of Table 2 (setup, not a component); AFM roughness ~5.9 nm /
< 0.5 nm (statistic not stated, registry def requires rms); SiO2 beam width / length (no parameter); cited 1.5 dB/facet
of the earlier converters [17], [18].

Fab: first-person fabrication with authors at ISCAS, IME A*STAR and Jilin University; org not stated, fab empty
(D80b, D433). No facility statement.

## kim2015a (Planar-type PBS based on a bridged silicon waveguide coupler, OE 2015)

11 components / 56 rows. Facility `org_national_nanofab_center` on all rows (p.4 "at the National Nanofab Center").
- `..._bridged_dc_pbs_lc7p5_w500` (polarization.pbs, 13): measured PER 22.5 (TE) / 22.9 (TM) dB and IL about 2.1 /
  1.8 dB at 1550 nm (per_component, reference_structure: normalized to a strip waveguide of the same length; printed
  error range +/- 2.0 dB in notes), PER > 20 dB over the C band, simulated PER > 25 dB, simulated width tolerance
  +/- 10 nm for PER > 20 dB, geometry (250 nm Si, 3 um BOX, 450 nm cores, 500 nm bridge, 150 nm gap, 7.5 um Lc).
- Seven sibling PBS rows (Lc 5.5 / 6.5 / 8.5 um at 500 nm; widths 400 / 450 / 550 / 600 nm at 7.5 um): TE / TM PER
  read off Fig. 7 (300 dpi render, +/- 1 dB), plus their Lc and bridge width (4 rows each).
- `..._gc_te`, `..._gc_tm` (fiber_chip_coupler.grating, 6 each): 3.0 / 5.7 dB per facet (cutback, derived), fill
  factor 0.5, 70 nm etch, 15 um grating width, 500 um taper, 8 deg fiber angle.
- `..._strip_wg` (waveguide_platform.straight, 3): 2.5 (TE) / 4.3 (TM) dB/cm from 0.25 / 0.43 dB/mm (derived), cutback.

Not entered: grating periods (p.4 gives 600 nm TE / 950 nm TM, p.5 gives 600 nm TM / 950 nm TE: conflict in the
source, D159-style); Fig. 3 / 4 simulation maps beyond the stated bounds; Fig. 6 spectra (covered by the printed values).

Fab: "We have fabricated ... at the National Nanofab Center" with all authors at Inha University (D72 own org):
Inha University is missing from the registry, fab left empty.

## kiyat2004 (A compact SOI polarization splitter, PTL 2005)

3 components / 15 rows. Platform soi_rib (1 um rib waveguides on a 1000 nm Unibond wafer).
- `..._pbs_dc_g0p7_l120` and `..._pbs_dc_g1p4_l2450` (polarization.pbs, 6 each): measured ER 18.1 dB TM / 8.0 dB TE
  (gap 0.7 um, 120 um) and 20.8 dB TE / 9.7 dB TM (gap 1.4 um, 2450 um) at 1550 nm (per_db, output-port ratios as
  defined on p.3), gap, coupling length, width, top-Si thickness.
- `..._rib_wg_1um` (waveguide_platform.straight, 3): 5.5 dB/cm (method and polarization not stated; 1550 nm inferred
  from the only stated source).

Not entered: insertion loss ("relatively large", no number); Fig. 4 normalized-power markers at the other lengths
(100 / 110 um, 2500 / 2550 um; normalized powers only, no ER per sibling); simulated birefringence (Figs. 1-2).
Note: the 0.7 um design length is 110 um in the BPM section (p.2) but the ER values are quoted at "the designed
coupling length of 120 um" (p.3); entered at 120 um with the conflict in notes.

Fab: first-person fabrication, authors at Bilkent University (two) and UCSB (one): org not stated, fab empty. Wafer
supplier SOITEC (Unibond) in notes.

## Missing fab / facility orgs

| name as printed | role | paper / locator |
|---|---|---|
| Inha University (Department of Physics, Incheon) | fab (all authors there, "We have fabricated", D72) | kim2015a p.1 header, p.4 Sec. 3 |

Bilkent University is also missing from the registry (not needed as fab here: two-org author list).

## Judgment calls for the auditor

- J1 walker1990: PM-fiber piezo-stretcher controller left out as an actuated all-fiber device (D411). If it is in
  scope, its row would carry insertion_loss_db 3.1 (device_total, derived sum of splices as printed), tracking_time_us
  15000 (acquisition, derived from 15 ms) and per-element values in notes.
- J2 walker1990: fab empty despite the thanks for "manufacturing the lithium niobate polarization controllers" (people
  named, org not printed); D84b would allow `org_bt_research` (borderline).
- J3 walker1990: insertion loss scope `device_total` (packaged devices; pigtails not stated with the value) rather than
  `fiber_to_fiber`.
- J4 dory2019: vertical coupler classed `fiber_chip_coupler.grating` (free-space objective interface, collected into
  fiber); alternative `free_space_emitter.other`. pdl_db 7.0 from the five-fold ratio and the 24.2 % mean carry
  737 nm as inferred design wavelength; the splitter and Fig. 5 rows have band unspecified.
- J5 dory2019: one cavity row for the Fig. 3(a) / 3(b) cavities (Q about 4000 printed for both) and a separate
  circuit-pair row for the < 1 nm detuning (wavelength_spread_nm).
- J6 kim2015a: seven figure-read sibling PBS rows from Fig. 7 (+/- 1 dB) entered as separate designs (rule 9).
- J7 kim2015a: GC per-facet loss `derived` (cutback total minus measured propagation, split per facet, D80a).
- J8 fang2011a: "X +/- Y" spectral values entered as ranges X-Y..X+Y (derived); the a-Si cut-back waveguide platform
  `other` (deposited a-Si on PECVD oxide, called SOI by the authors).

## Registry gaps

- Drive voltage of a polarization controller element (walker1990 p.11: V_x 84 V for 2 pi mode conversion, V_y 46 V
  for 2 pi phase shift, bias 67 V). Proposed: allow `v_pi_v` (or a new `v_2pi_v`) on `polarization` with the
  element / function in condition.
- Voltage-length product of an EO polarization controller (walker1990 p.11: 450 V mm phase, 954 V mm mode
  conversion): `vpi_l_v_cm` excludes EO effects by definition (rule 2 is about modulators); proposed: allow it on
  `polarization` for EO polarization transformers not in the EO atlas.
- Criterion-free "broadband performance > N nm" (dory2019 p.3): no parameter without a stated level (not proposed).
