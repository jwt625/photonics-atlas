# lit_386 batch report

Distilled 2026-12-02. Papers: lit:hu2024, lit:huang2006. Totals: 1 component / 7 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_386 --dry-run` -> +1 components, +7 metrics,
0 errors (the two WARN lines concern guo2024a / ni2025b rows outside this batch).

## lit:hu2024 - Integrated electro-optics on thin-film lithium niobate (arXiv 2404.06398 v2)

- Identity: page-1 title and author list match the source row. Review article (43 pages: 15 pages text, Boxes 1-3,
  Fig. 1-5 captions, then references pp.27-43). No supplement in the cached file despite the brief's wording.
- Components / metrics: 0 / 0.
- Not entered, why:
  - Every device number is cited to earlier work (rule 3, D259 / D408; D793 zhu2021 precedent): e.g. MZM Vpi ~1 V,
    > 20 dB ER, > 100 GHz (ref. 5, p.7); 0.17 V cm at 450 nm (ref. 11, p.7); waveguide EO combs (refs. 48, 9, p.8);
    frequency mirror reflectivity > 0.9999 (ref. 13, p.9); coupled-cavity comb 30 % / 132 nm (ref. 6, p.9);
    frequency shifter > 99 % shift ratio, 0.45 dB on-chip IL (ref. 3, p.10); isolator ~40 dB at ~75 mW (ref. 7,
    p.10 and Fig. 4(j) caption); transducer 1.02 % (ref. 20, p.12); Nb MZM 42 mV / 230 mV / 17 GHz (ref. 146,
    p.12); timeline values 3 dB/cm and 0.03 dB/cm (refs. 41, 43, Fig. 1 caption p.21).
  - Modulator metrics would belong to the EO atlas in any case (rule 2).
  - Own content is formalism (Boxes 1-3) and schematics; Box 1 example numbers (Omega ~1-10 GHz, Q 10^6-10^7,
    0.5 GHz/V, k = 0.06 at FSR 10 GHz) are generic or cited (refs. 3, 6). Figure panels are adapted with permission
    from the cited works (Fig. 3-4 captions).
- Missing orgs: none (no fabrication or facility statement).
- Registry gaps: none.

## lit:huang2006 - An Ultracompact Optical Mode Order Converter (IEEE PTL 18(21), 2006)

- Identity: page-1 title, authors and DOI match the source row; 3 pages, clean text layer (symbols read from page
  renders).
- Components / metrics: 1 / 7 (`cmp_lit_huang2006_mzi_te0_te1_converter`, `mode_converter.converter`, platform `inp`).
  - m1 insertion_loss_db 0.4 dB, per_component, reference_structure (straight single-mode waveguide of the input
    width), measured; wavelength 1550 nm inferred (tunable laser, wavelength not stated), polarization left empty
    (launch polarization not stated; device designed for TE only). p.3 Sec. IV / V.
  - m2 coupling_efficiency_pct 94 % TE0 -> TE1, FDTD, simulated, 1550 nm TE. p.2 Sec. II, Fig. 3.
  - m3 / m4 width_nm 350 (W1, input and arms) / 750 (W2, multimode output), derived from printed um (D157).
  - m5 etch_depth_nm ~3000 (approx), derived from printed '~3 um' (D157; lit:ma2000 precedent from the same group).
  - m6 footprint_um2 < 54 (derived, 18 x 3), m7 length_um < 18 (design_target).
- Not entered, why:
  - Fig. 4 relative conversion efficiency vs wavelength (0.91-1.00 over 1.45-1.65 um): analytic cos^2 estimate
    normalized to the design point, no width criterion stated; a bw_1db_nm (> 200 nm) would be a derived reading of
    an analytic curve, left out.
  - Arc radius R 10 um, enclosed angle 13 deg, W_off 0.4 um, straight sections L1 6.56 um / L2 4.78 um, N_eff 2.66,
    core / cladding indices 3.2 / 1.54: no parameter allowed on mode_converter (in component notes).
  - 50 um facet up-tapers to 3 um: facet structures of the test chip, geometry only, not characterized (notes).
  - Quantum-well stack (10 x 5.5 nm wells, 12 nm barriers), > 100 nm intermixing blue shift, 120 um thinned
    substrate: no parameter / not a performance value (core_material and notes).
  - Mode purity / extinction of the converted mode: not measured (IR camera image only, Fig. 8).
- Fab / facility: fab `org_northwestern_university` (first-person 'we realized the nano-waveguides', p.2 Sec. III;
  all authors Northwestern EECS, p.1 footnote; borderline under D80b / D84a, same call as merged lit:ma2000);
  facility `org_cornell_nanoscale_facility` ('performed in part at the Cornell Nanofabrication Facility', p.1
  footnote). Wafer: 'commercially grown' epitaxial wafer, supplier not named (p.2).
- Missing orgs / aliases: alias "Cornell Nanofabrication Facility" (as printed, lit:huang2006 p.1 footnote,
  facility role) -> `org_cornell_nanoscale_facility` is not in `org_aliases.csv`; for the org round.
- Judgment calls for the auditor:
  1. 0.4 dB stored as insertion_loss_db per_component (paper: 'additional loss' vs a straight waveguide), not
     excess_loss_db; the majority mode_converter convention.
  2. Fab = Northwestern from first-person wording plus single-institution authorship while the work was performed
     in part at CNF (the JEOL9300 is not attributed to a site in the text).
  3. Which device of the phase-shift set centered on pi (p.3 Sec. III) yields 0.4 dB is not stated: one component
     row with a note (not D159-blocked since all variants share the design and the paper presents one result).
  4. Polarization of m1 left empty rather than TE.
- Registry gaps (proposed allowances on mode_converter):
  - `min_bend_radius_um` (R = 10 um arc radius, p.2 Sec. II): add mode_converter to its classes.
  - `effective_index` (N_eff 2.66, zeroth-order TE in W1 = 0.35 um, p.2 Sec. II): add mode_converter.
  - `refractive_index` (design core 3.2 InP / cladding 1.54 BCB, p.2 Sec. II): add mode_converter.
  - Branch / arc angle of an interferometric converter (13 deg, p.2 Sec. II): e.g. `branch_angle_deg`, "Y-branch
    opening or arc enclosed angle of a splitter / converter, as printed (which angle in condition)".
