# lit_610 batch report

Distilled 2026-12-13. Papers: lit:sakaguchi2012, lit:yao2020, lit:xu2014b, lit:li2018g, lit:yu2019. Totals: 8 components, 82 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_610 --dry-run`: +8 components, +82 metrics, 0 errors (the warnings are about rows already merged from other batches).
Page-1 titles checked: all five cached texts are the listed papers. yao2020 (Optics Express 2020) and yu2019 (Optics Letters 2019) are arXiv v1 preprints; their component notes say values could differ from the journal version. sakaguchi2012, xu2014b and li2018g are publisher PDFs.

## lit:sakaguchi2012 (JLT 31(4), 2013; 19-core MCF transmission): 3 components, 24 metrics

- `cmp_lit_sakaguchi2012_mcf1_19core` waveguide_platform.straight, platform other (fiber; birks2012 multicore-fibre precedent). 11 rows:
  - attenuation mean 0.227 dB/km (Table II) and per-core range 0.207-0.251 dB/km, both stored in dB/cm (`derived`, x 1e-5);
  - Aeff mean 71.5 um2 and range 70.4-74.7 um2 (Table II, `measured`);
  - neighbouring-core crosstalk: mean -32 dB (measured, 10.4 km, R 90 mm), single-neighbour range 27.5-36.8 dB and sum-of-neighbours range 22.8-27.6 dB (Fig. 4 reads, +/- 0.5 dB), centre core from inner cores about -31 dB, from outer cores < -50 dB; design < -30 dB after 10 km at 35 um pitch (simulated);
  - core diameter 7.6 um of the simulated trench profile (Fig. 1(c) label, `derived` for the unit change).
- `cmp_lit_sakaguchi2012_mcf2_19core` (37 um pitch, 210 um cladding). 5 rows: attenuation mean 0.221 dB/km, Aeff 73.9 um2, crosstalk about -42 dB after 6.2 km, plus Fig. 15 single-neighbour range 38.5-44.8 dB and sum range 33.0-37.3 dB.
- `cmp_lit_sakaguchi2012_sdm_mux_19ch` fiber_interface.fan_out, platform other (free-space lens + two prism layers + 19 SMF collimators; kept in scope as a fiber-in / fiber-out passive part, as the merged 19-channel free-space MUX rows of another paper). 8 rows:
  - IL 1.3 dB mean `fiber_to_fiber` for MUX - 2 m MCF - DEMUX (includes connector and two uncoated MCF facets), C+L band inferred (measurement wavelength not printed);
  - il_nonuniformity 0.4 dB (`derived` from the printed +/- 0.2 dB);
  - crosstalk: total 49.4-54.3 dB and mean-neighbour 56.4-64.2 dB (Fig. 9 reads), conclusion bound > 54 dB;
  - n_channels 19, collimated centre beam about 500 um, assumed fMFC 2 mm (`author_estimate`).
- Not entered:
  - Table II / III cable cutoff, dispersion (ps/nm/km), dispersion slope, PMD: no parameter.
  - Macrobending loss 0.3-0.5 dB/turn at R = 5 mm: a full fiber loop; not converted to bend_loss_db_per_90 (registry gap below).
  - Table I crosstalk per length -42 dB/km: no parameter.
  - System-level aggregated crosstalk -23 dB at 1550 nm / -17 dB at 1610 nm into channel 1 (Fig. 12(b)): measured through MUX + the 10.1 km transmission fiber + DEMUX. The paper does not identify that 10.1 km sample as MCF #1 (which was characterized over 10.4 km); not entered on either row, noted on MCF #1.
  - MUX loss-budget terms (connector spec, facets, AR surfaces 0.2-0.3 dB estimated, mode-mismatch 0.4 dB calculated): partial terms.
  - Simulated excess loss of the outer cores (< 0.001 dB/km): a leakage term, not total loss.
  - Calculated mean XT dashed line in Fig. 4: about -33 dB, same model as the entered design row.
  - OSNR penalty, BER, spectral efficiency: system results.
- Fab / facility: empty on all three rows. The abstract says "we fabricated" the fiber and the MUX/DEMUX, with authors at NICT, Furukawa Electric (Fitel Photonics Laboratory) and Optoquest. No sentence names a single org. The acknowledgment thanks Agilent for an instrument loan only.

## lit:yao2020 (Opt. Express 2020, arXiv v1): 1 component, 14 metrics

- `cmp_lit_yao2020_fiber_taper_ln_ridge` fiber_chip_coupler.other (tapered-fiber interface): a 1.4 um FIB-cut SMF-28e taper butt-coupled to a Ta2O5-clad X-cut LNOI ridge facet. Platform is empty: the paper says "ridge" but does not state whether a slab remains after the CMP etch.
  - Measured at 1550 nm: 1.32 dB TE (printed as the lowest, `best`) and 1.88 dB TM.
  - Fig. 5 ranges over 1520-1570 nm: TE 1.32-1.36 dB, TM 1.90-1.93 dB (+/- 0.01 dB reading).
  - Scope is `unspecified`. The paper never says how the output side was accounted for: the output is collected by a 0.35 NA objective, and the paper attributes the excess over simulation to Fresnel loss at the uncoated input and output facets.
  - Simulated (3D FDTD, AR coating assumed, `per_coupler`): 0.32 dB / 93 % (TE) and 0.86 dB / 82 % (TM) at a 1.4 um taper; TM 0.76-1.04 dB over taper diameters 1.0-2.0 um.
  - Waveguide MFD about 2.5 um (`author_estimate`, origin not stated).
  - Geometry: taper tip 1400 nm (SEM), LN film 700 nm, ridge top 1000 / bottom 3200 nm (SEM, `derived` for the unit change).
- Not entered:
  - Propagation loss 0.042 and about 0.04 dB/cm: from the authors' earlier papers, refs. 6-7.
  - Taper transmittance > 98 %: fiber-puller capability, refs. 32-33.
  - "Coupling loss deviation less than 0.02 dB" over 1520-1570 nm: the definition is not stated, and the Fig. 5 TE points spread about 0.04 dB.
  - Simulation cladding indices 2.05 / 1.444 and LN indices 2.211 / 2.138: simulation inputs whose origin is not stated (the SiO2 and LN values look like textbook values), so they are not entered.
- Printed-text conflict, kept in notes: abstract and conclusion call 0.86 dB the "minimum" TM loss, while Fig. 3(c) and the text show TM falling to 0.76 dB at 2.0 um. The 1.88 dB TM value at 1550 nm reads about 1.91 dB in Fig. 5.

## lit:xu2014b (JLT 2014, simulation-only): 1 design component, 15 metrics

- `cmp_lit_xu2014b_slot_pbs_amw` polarization.pbs, `row_kind: design`, platform soi_slot. All performance values are `simulated` (FDFD + 3D FDTD):
  - at 1550 nm: IL 1.37 dB (TE) / 0.81 dB (TM), ER 16.6 / 20.9 dB;
  - ER bandwidths 59 nm (TE, ER > 15 dB, 1526-1585 nm) and 73 nm (TM, ER > 20 dB, 1500-1573 nm);
  - width tolerances: wM -37 / +38 nm (793-868 nm window for ER > 15 dB) and corner cut wA +/- 100 nm.
  - Geometry `design_target`: h 250 nm, slot 100 nm, rails 200 nm, AMW 830 nm (`derived`, printed 0.83 um) x 2.3 um, output width 300 nm, taper 1.0 um.
- Not entered:
  - Length tolerance +/- 0.1 um (ER > 14.5 / 19.5 dB, IL < 1.8 / 1.0 dB): no length-tolerance key.
  - TM-optimal 2.0 um sweep point (ER 24.5 dB, IL 0.86 dB): one point of a design sweep.
  - HS > 1.3 um criterion.
  - Reflection -28.5 / -36.9 dB (-25.4 / -29.5 dB without the corner cut): back_reflection_db is not allowed for polarization (registry gap).
  - Beat lengths.
  - Cited Si / SiO2 indices (ref. 34).
- Fab: none (design only).

## lit:li2018g (JLT 2018): 1 component, 20 metrics

- `cmp_lit_li2018g_adc3_pbs_340nm` polarization.pbs, fabricated, platform soi_rib (340 nm Si, 80 nm slab), fab org_zhejiang_university.
  - Measured:
    - ER > 10 dB (TM) and > 20 dB (TE) over 1535-1610 nm (abstract). The body says about 12 / 20 dB over 1530-1610 nm, the conclusion about 10 / 20 dB; both are in notes.
    - TM cross-port loss 2-3 dB (`per_component`, normalized to a straight reference waveguide). No wavelength is printed with it; the Fig. 11 span 1520-1610 nm is entered as inferred.
  - Simulated:
    - EL < 0.5 dB over 1510-1570 nm;
    - il_er_bw 60 nm (EL < 0.5 dB and ER > 15 dB, 1510-1570 nm);
    - ER > 20 dB for both polarizations at L0 = 13 um (1550 nm inferred);
    - width tolerance +/- 10 nm (with etch +/- 5 nm: TM EL < 1 dB over 80 nm, ER > 10 dB over 60 nm).
  - Geometry:
    - design: 340 / 80 / 260 nm etch (printed as rib height), w1 280, w2 745, gap 217 nm, Lc 4.7 um, length about 38 um, footprint 133 um2 (`derived` from 38 x 3.5), 2 um PECVD cladding;
    - SEM labels: w1 ~290, w2 ~740, gap ~220 nm (`extracted_from_figure`).
- Not entered:
  - TE through-port loss: only "low-loss" in the text, and the Fig. 11(a) render is too coarse to read.
  - The 80 nm EL < 0.5 dB band: edges not printed. Only the abstract 1510-1570 nm window is entered.
  - Pleft < -40 dB design step.
  - S-bend Lz / Lx and L0 offset: no key. They are in core_material.
  - Cited 220 / 250 nm PBS and 570 um MMI PBS numbers in the introduction.
- Fab: "In this paper, we design and fabricate a compact PBS" (p.1), and both authors are at Zhejiang University (liang2005 "we design, fabricate" pattern). No facility is named.

## lit:yu2019 (Opt. Lett. 2019, arXiv v1): 2 components, 9 metrics

- `cmp_lit_yu2019_ln_wg_800x800` waveguide_platform.straight, lnoi_rib (800 nm film, 450 nm etch), air clad.
  - Propagation loss 3 dB/m "estimated", stored as 0.03 dB/cm. Basis `author_estimate`, band unspecified (no wavelength or method printed).
  - power_handling 68.45 dBm `gt` (`derived` from "no material damage up to 7-kW peak power", Fig. 3 caption).
  - Geometry `design_target`: 800 nm film, 800 nm top width, 450 nm etch, 60 deg sidewall, 2 um BOX; length 5000 um (`derived`).
- `cmp_lit_yu2019_input_facet` fiber_chip_coupler.edge (facet; the input coupling optics are not described). Coupling loss 8.5 dB `per_facet`, `measured` (stated directly), 1506 nm pump inferred, TE.
- Not entered (registry gaps, listed below): supercontinuum span 400-2400 nm (2.58 octaves, 630 THz) at 185 pJ; f_CEO beat SNR 30 dB at 1 MHz RBW. Also not entered:
  - Pulse energies (input conditions).
  - Raman features.
  - Simulated GVD curves (Fig. 1(b)): plot only, at low render resolution; not read off.
  - The 800 x 1300 and 800 x 2300 nm waveguides: no own values, not rows.
  - Cited 2.7 dB/m loss (ref. 34) and material n2 / r33 (cited).
- Fab org_harvard_university and facility org_center_for_nanoscale_systems: "Device fabrication is performed at the Harvard University Center for Nanoscale Systems (CNS)" (p.4), a stated place. Film supplier NanoLN is in notes.

## Missing fab / facility orgs

- None needed. Orgs named but not entered as fab, since no fabrication statement names a single one: sakaguchi2012 NICT (`org_national_institute_of_information_and_communications_technology`), Furukawa Electric (`org_furukawa_electric`) and Optoquest (`org_optoquest`); all three are in the registry.

## Judgment calls for the auditor

1. sakaguchi2012 MUX/DEMUX: the 1.3 +/- 0.2 dB IL and the Fig. 9 crosstalk format match the merged klaus2012 19-channel free-space MUX rows (same NICT / Optoquest group). sakaguchi2012 does not cite klaus2012 and presents the values as its own, so they are entered here. Should the two rows carry a cross-note as one physical device reported twice?
2. sakaguchi2012 conclusion "MUX/DEMUX pair crosstalk less than -54 dB" conflicts with the Fig. 9 totals (-49 to -54 dB). It is entered as printed (`gt` 54, `measured`) with the conflict in notes. Alternative: drop it and keep only the figure reads.
3. sakaguchi2012 IL band: the measurement wavelength is not printed. `cl_band` is inferred from the device's 1533-1615 nm use in the paper. Alternative: band unspecified.
4. yao2020 fab org_zhejiang_university is borderline. It rests only on staff thanks for FIB milling, which cut the taper and smoothed the facets (staff-thanks-for-fabrication precedent). The LN waveguide process is not attributed to any org.
5. yao2020 class fiber_chip_coupler.other (tapered-fiber interface) rather than `edge`. Merged bauters2013a filed a tapered-fiber butt coupling as `edge`, but there the mode conversion sits on chip. yao2020 platform is left empty (rib vs strip not stated).
6. yao2020 measured coupling loss scope `unspecified` (input-coupling loss as named by the paper; output-side handling not described). Alternative: `per_coupler`.
7. yu2019 power_handling_dbm on the waveguide row: 7 kW peak, with no statement of in-waveguide vs input plane.
8. li2018g measured ER: the abstract bounds (> 10 / > 20 dB, 1535-1610 nm) are entered rather than the body's "about 12 / about 20 dB, 1530-1610 nm".

## Registry gaps (skipped value + locator, proposed definition)

- Fiber macrobending loss per turn (`bend_loss_db_per_turn`, dB per full 360-deg loop at a stated radius): sakaguchi2012 0.4 dB/turn at R = 5 mm (all-core average, MCF #1, p.3 Table II), 0.3 dB/turn (MCF #2, p.7 Table III).
- Crosstalk per length (`crosstalk_db_per_km`): sakaguchi2012 -42 dB/km at 1550 nm (p.1 Table I).
- Fiber cable cutoff wavelength (`cutoff_wavelength_nm`): sakaguchi2012 1392 nm average, 1528 nm maximum (p.3 Table II); 1449 nm average (MCF #2, p.7 Table III). This gap is already listed in earlier days.
- back_reflection_db for polarization devices: xu2014b -28.5 / -36.9 dB (TE / TM, simulated, p.6).
- Supercontinuum span (repeat gap): yu2019 400-2400 nm at 185 pJ (p.3, Fig. 3).
- f_CEO beat SNR (repeat gap): yu2019 30 dB at 1 MHz RBW (p.3, Fig. 5).
