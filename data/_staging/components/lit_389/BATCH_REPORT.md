# Batch lit_389 report

Distilled 2026-12-02. Papers: chin1998, pfeiffer2017, he2018a, notomi2008, ghelfi2014, doerr2005a. Each cached text
was checked against its source row (page-1 title): all six are the listed works. pfeiffer2017 is the arXiv v1 text
(1608.06607) of the Phys. Rev. Applied paper and ghelfi2014 a repository copy of the Nature letter: values come from
these texts only. Validation: `merge_component_staging.py data/_staging/components/lit_389 --dry-run` -> +16
components, +146 metrics, 0 errors (the two warnings printed are on merged rows of other papers).

| paper | components | metric rows |
|---|---|---|
| chin1998 | 1 (design) | 7 |
| pfeiffer2017 | 5 | 21 |
| he2018a | 4 | 92 |
| notomi2008 | 3 (design) | 6 |
| ghelfi2014 | 0 | 0 |
| doerr2005a | 3 (1 design) | 20 |
| total | 16 | 146 |

## chin1998 (JLT 1998, design and modeling of microring resonators)

- Theory paper (conformal-transformation model), no fabricated device. One design row:
  `cmp_lit_chin1998_ring_d5um_design` (resonator.ring, row_kind design): the Table I ring (w 0.3 um, R2 2.5 um,
  d 0.45 um, p.7): 4 FSR rows from the "This method" column (simulated, TE), radius / width / core thickness.
- Conflicts kept as printed (D417): FSR 49.96 nm for m 26-27 while the listed wavelengths give 46.96 nm; 41.72 nm for
  m 28-29 vs 41.82 nm from the wavelengths.
- Not entered: the Table I FDTD column (50.66 / 47.56 / 44.73 / 42.17 nm), which comes from ref. [5] (Hagness et al.
  1997, a co-author's earlier paper; rule 3 / D259); the general design curves of Figs. 12-16 and 18-19 (coupling
  coefficient vs gap, coupling factor vs length, radiation loss vs radius, substrate leakage vs buffer thickness,
  finesse / Q vs radius under assumed losses), which are not tied to one design; "FSR as large as 50 nm (6 THz)"
  restates Table I.
- Platform empty (D422): the Fig. 4 Type I example assumes GaAs / Al0.45Ga0.55As, but the material of the Table I ring is
  not stated.
- Fab / facility: none (no device).

## pfeiffer2017 (coupling ideality of Si3N4 microresonators; arXiv v1)

- 4 fabricated ring families (Fig. 2(a)-(d)) + 1 inverse-taper edge coupler:
  - `ring_1thz_mm_bus` (Fig. 2(a)): nominal FSR 1 THz, r about 23 um, 1.5 x 0.87 um, same-section bus (5 rows).
  - `ring_100ghz_mm_bus` (Fig. 2(b)): kappa_0/2pi about 50 MHz (mean) and < 30 MHz (best), author_estimate; nominal FSR
    100 GHz, r about 230 um, 2 x 0.87 um, bus width (7 rows).
  - `ring_1thz_sm_bus` (Fig. 2(c)): nominal FSR 1 THz, ring 1.5 x 0.87 um, single-mode bus 0.4 um (4 rows).
  - `ring_100ghz_pulley` (Fig. 2(d)): nominal FSR 100 GHz, 2 x 0.87 um, pulley bus of the same section (4 rows).
  - `inverse_taper` (fiber_chip_coupler.edge): < 3 dB per facet with lensed fibers, measured (D167), 1500-1630 nm span
    inferred (1 row).
- Not entered: the kappa_0/2pi = 100 / 50 / 50 MHz of the Fig. 2(b)-(d) caption (ideal-coupling model curves;
  pfeiffer2018a precedent); "GHz linewidth" of Fig. 2(a) (no number); K = kappa_ex,0 / kappa_0 > 9 and the coupling
  ideality I (no registry parameter, see gaps); the Table I FDTD coupled powers and ideality of designs No. 1-7 (I =
  0.161 / 0.259 / 0.163 / 1.00 / 1.00 / 0.968; listed in the matching component notes, no design rows because the
  quantities have no registry parameter); sidewall angle about 80 deg (process-level statement, p.5).
- Fab `org_epfl` + facility `org_center_of_micronanotechnology`: acknowledgment "SiN microresonator samples were
  fabricated in the EPFL Center of MicroNanotechnology (CMi)" (p.7; D448 stated place, gyger2020 precedent D830);
  process_name "photonic Damascene process" (p.3, own process ref. [35]).
- Judgment call: the p.4 sentence "resonance linewidths below kappa_0/2pi = 30 MHz and an average linewidth of
  kappa_0/2pi about 50 MHz" is entered as `kappa_intrinsic_mhz` (the printed symbol) with basis author_estimate,
  although it calls them linewidths; the auditor may prefer `linewidth_mhz` or dropping the < 30 MHz row.
- Not in conflict with merged rows: lit:pfeiffer2018 / pfeiffer2018a are different papers (no cross-note needed).

## he2018a (JLT 2018, silicon 11-mode (de)multiplexer)

- `cmp_lit_he2018a_swg_dc_mdm_11ch` (mode_converter.mdm_mux, MUX + 70 um bus + DEMUX): Table II insertion loss
  (11 rows, de_embedded, normalized to identical grating couplers, reference_structure) and crosstalk (11 rows,
  suppression magnitude) at 1545 nm; 1520-1570 nm bounds IL < 5.2 dB / XT > 10.0 dB; geometry: 220 nm Si, 3 um BOX,
  1 um cladding, SWG period 300 nm, 70 um bus, footprint < 2682.03 um2 (507 x 5.29, derived), 11 inputs / outputs,
  and the full Table I (W_bus, W_access derived um -> nm; gap, coupling length, taper length design_target per
  stage; 51 rows).
- `_wm20` / `_wp20`: tolerance devices with all widths -20 / +20 nm (Figs. 6 / 7): IL < 4.0 dB and XT > 10.4 dB at
  1545 nm, IL < 6.1 dB and XT > 7.3 dB over the C band, each (bound stated for both devices together; D465 / D552).
- `cmp_lit_he2018a_grating_coupler`: about 7.0 dB per facet (method not stated, D167), wavelength inferred.
- Not entered: SWG duty cycles 68 / 63 / 60 / 55 / 53 / 50 / 45 % (TE4-TE10; fill_factor not allowed for
  mode_converter), SWG bend radius 10 um (min_bend_radius_um not allowed for mode_converter), bus taper angle about
  0.8 deg, simulated TE9 IL change < 0.5 dB for duty cycle +/- 3 % (tolerance, no parameter), the Fig. 1(a) example
  (0.338 / 3.763 um phase matching, 94 nm bus change per 10 nm access change; a design argument), simulated Fig. 5
  curves.
- Fab empty, facility `org_center_for_advanced_electronic_materials_and_devices`: passive "were fabricated" with no org
  (p.5), acknowledgment "for the support in device fabrications" (p.7) = facility only (rule 12, D652 cheng2023a).
- Judgment call: crosstalk definition is not stated (Table II per input port); entered per channel with the wording in
  `condition`.

## notomi2008 (Opt. Express 2008, 1D photonic-gap nanocavity)

- Numerical design paper (3D FDTD); 3 design rows (resonator.photonic_crystal): 1D stack cavity (Q about 6.3e7,
  Veff 2.1 (lambda/n)^3), 1D ladder cavity (Q 2.0e8, Veff 1.4), ladder variant Wy = 1.0a with 25 % modulation depth
  (Q > 1e8, Veff 1.3; printed in the text, Fig. 5(a)). Q entered as `q_intrinsic` simulated (radiation-limited Q of the
  isolated cavity, takata2023 precedent); `band: unspecified`, no geometry (dimensions only in units of an unspecified
  lattice constant a).
- Not entered: the Fig. 1(a) 2D width-modulated W1 cavity Q 1.5e8 / Veff 1.5 (authors' earlier result, ref. [19];
  D259); the remaining Fig. 5 sweep points (plot only, not printed); Fig. 2 dispersion.
- Judgment call: platform `soi` for Si (n = 3.46) in air, following the takata2023 air-clad Si design rows; the paper
  names no substrate. The 1D stack is a model structure "unconcerned about how we fabricate it" (p.5); the auditor may
  prefer platform empty for that row.
- Fab / facility: none (no device).

## ghelfi2014 (Nature 2014, photonics-based coherent radar)

- 0 rows. System paper built from commercial parts (p.5): OneFive Origami passive MLL (400 MHz, about 8 nm at
  1560 nm; laser type not stated, a purchased bench source, not a chip-scale part: D411 / Contract v4), MZMs (EO
  atlas, rule 2), photodiodes and ADC boards (setup equipment, rule 13). The integrated 1 x 4 LiNbO3 switching matrix
  (three cascaded dual-output MZMs, developed in the EU NEXPRESSO programme) has only the extinction ratio > 25 dB,
  printed with "(ref. 29)" (cited work, rule 3 / D80i). All other numbers are system metrics (jitter, SNR, SFDR, ENOB,
  range / velocity resolution).
- Judgment call: the MLL is excluded because the paper does not state a chip-scale or fiber-coupled passive device;
  the auditor may check whether a `laser` row for a purchased module is wanted (precedent D870 fortier2011 kept a
  purchased photodiode as part of the demonstrated oscillator).

## doerr2005a (PTL 2005, curved PLC 2 x 2 coupler)

- `curved_dc_50` (fabricated): splitting-ratio variation about 5 % over C + L bands and both polarizations
  (coupling_variation 0.05, derived from %), fiber-to-fiber per-port transmissivity 3.6-4.3 dB read off Fig. 3(b),
  simulated 48 % split after -0.3 um width change (2D BPM, "similar parameters"), width 4.3 um, gap 3.9 um, Lc
  1178 um, coupling angle 2.50 deg (Lc / Rc, derived), R_io 10 mm, core 6.0 um.
- `straight_dc_50` (fabricated reference): variation about 20 % (0.20), Fig. 3(a) transmissivity 2.8-5.8 dB, width
  4.3 um, gap 3.95 um, Ls 620 um, R_io 10 mm, core 6.0 um.
- `asym_dc_design` (design): straight asymmetric coupler 4.3 / 5.1 um, Ls 1000 um; simulated 28 % after -0.3 um.
- Not entered: Rc = 27 mm as a radius (no splitter radius parameter; used for coupling_angle_deg), the Sec. II worked
  example (Ls 500 um -> 1300 um full coupler -> Lc 919 um; a numeric example), the Table I analytic errors, the
  ~37 % end-region coupling contribution (a typical-coupler statement).
- Fab `org_lucent_bell_labs`: "We made some 50/50 couplers" (p.2), all authors at Bell Laboratories, Lucent
  Technologies (rule 12, D72; doerr2005 precedent). No facility.
- Judgment calls: Fig. 3 per-port transmissivities entered as `insertion_loss_db` fiber_to_fiber ranges (include the
  3 dB split); platform `silica` on the simulated asymmetric design from the paper's PLC context (stack not restated
  for the simulation; D422 would leave it empty if read strictly).

## Missing fab / facility orgs

None: org_epfl, org_center_of_micronanotechnology, org_center_for_advanced_electronic_materials_and_devices and
org_lucent_bell_labs are in the registry.

## Registry gaps (skipped value + locator + proposed definition)

1. `coupling_ideality` (resonator, unit 1): I = kappa_ex,0 / (kappa_ex,0 + kappa_p), fraction of the resonator's
   external coupling that goes into the fundamental bus mode. pfeiffer2017 Table I (p.6): 0.161 / 0.259 / 0.163 / 1.00
   / 1.00 / 0.968 (simulated), "almost unity" measured for the Fig. 2(c) devices (p.4).
2. `coupling_parameter_k` (resonator, unit 1): K = kappa_ex,0 / kappa_0 (over-coupling ratio). pfeiffer2017 p.4 /
   abstract: K > 9 (Fig. 2(c) devices).
3. `fill_factor` for mode_converter (SWG duty cycle of SWG-assisted couplers): he2018a Table I (p.3): 68 / 63 / 60 / 55
   / 53 / 50 / 45 % for TE4-TE10.
4. `min_bend_radius_um` for mode_converter: he2018a SWG bend radius 10 um (p.3).
5. `bend_radius_um` (or radius_um allowance) for splitter: radius of a curved coupling section; doerr2005a Rc = 27 mm
   (p.2), currently only representable through coupling_angle_deg.
