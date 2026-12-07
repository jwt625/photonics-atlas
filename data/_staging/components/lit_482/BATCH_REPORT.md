# Batch lit_482 report

Distilled 2026-12-06. Papers: lit:miroshnichenko2010, lit:greenberg2005, lit:tran2016. Totals: 4 components, 27 metric
rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (3 pre-existing duplicate warnings in other
batches). Page-1 titles match the source rows for all three papers.

## lit:miroshnichenko2010 (Reviews of Modern Physics 2010, "Fano resonances in nanoscale structures", 42 pages)

- 0 components / 0 metric rows.
- Review article. Section V (photonic devices, p.14-24) discusses waveguide-cavity systems, PhC waveguide defects,
  sharp bends, add-drop filters, bistable switching, overlapping resonances, PhC slab guided resonances, Mie / plasmonic
  scattering and extraordinary transmission. Every device figure and value is attributed to cited work ("From Fan
  (2002)", "From Fan et al. (1998)" incl. the add-drop Q > 10^3, "From Yanik et al. (2003a)", "From Mingaleev et al.",
  "Adapted from Miroshnichenko et al. (2009)", "From Galli et al. (2009)", ...). Values restated from the authors' own
  earlier papers are cited values too (D259 / D408). The remaining content is generic theory (Fano formula,
  Fano-Anderson model, Green's function formalism) with no component design.
- No fab / facility orgs; no registry gaps.

## lit:greenberg2005 (Optics Express 2005, adiabatic mode add/drop)

- 2 components (both `row_kind: design`) / 8 metric rows.
  - `cmp_lit_greenberg2005_madm_te3_design` (mode_converter.mdm_mux, soi_rib): crosstalk > 30 dB (BPM, p.7 Fig. 5(b));
    crosstalk > 20 dB (analytic design, p.6); length 1470 um; minimum spacing 200 nm; bus width 4 um, add width ~1.2 um
    and rib height 0.5 um as labelled in Fig. 3(a) (`extracted_from_figure`).
  - `cmp_lit_greenberg2005_madm_full_length_design`: simulated ~1.5 dB loss of the full-length device before
    shortening (p.6), `insertion_loss_db` scope per_component, approx.
- Not entered: the initial crosstalk (2X)^-2 = -26 dB (an intermediate of the analytic design; mentioned in the
  condition of the -20 dB row); the RWA(dbeta) and K(WS) fitted design relations (Fig. 4, no parameter); gamma 0.05 and
  X(L) = 10 (design inputs, in notes); RWA-change loss "less than 1 %" (stated as neglected, not a device value);
  five-mode bus (no parameter on mode_converter for supported mode count).
- Wavelength and polarization are not stated anywhere in the paper: `band: unspecified` with a note on every
  performance row.
- No fabrication (design paper); no fab / facility orgs.
- Judgment calls: (1) The full-length device is a sibling design (different length, rule 9) and got its own design
  row with only the loss value; alternative is to fold the 1.5 dB into the notes of the 1470 um row. (2) Two
  crosstalk_db rows on the 1470 um design (BPM > 30 dB and analytic > 20 dB), both `simulated`; condition says which.
  (3) `etch_depth_nm` 500 from the "0.5u" vertical arrow in Fig. 3(a) read as rib height above the slab; the Si slab /
  total thickness is not labelled. (4) Platform `soi_rib` (ridge on a Si slab, SiO2 below, air above).

## lit:tran2016 (IEEE Photonics Conference 2016, adiabatic-coupler MZI switch; IEEE copy)

- 2 components / 19 metric rows.
  - `cmp_lit_tran2016_adiabatic_3db_coupler` (splitter.adiabatic, soi_rib, test_structure true): split ratio cross
    48-55 % and bar 45-52 % over about 1521-1594 nm read off Fig. 3 (p.1, from a 6x vector re-render of the PDF
    page, +/- 1 %); geometry: Lc 500 um, total 1100 um (derived 300 + 500 + 300), widths 500 / 700 / 600 nm, gap
    300 nm (Fig. 1 label only), Si 500 nm, etch 200 nm, BOX 1 um.
  - `cmp_lit_tran2016_mzi_switch` (switch_fabric.other, single 2x2 element, soi_rib): ER > 15 dB both ports over
    1460-1580 nm (measured); extinction_bw_nm 120 (qualifier ge: equals the full plotted window); response time about
    10 us (`rise_time_us`, approx, 10-90 % definition not stated, measured from Fig. 6); geometry Si 500 nm, etch
    200 nm, BOX 1 um, SiO2 top 1 um, arm width 600 nm.
- Not entered: insertion loss of the coupler and of the switch (Fig. 3 / Fig. 5 are normalized; reference not stated);
  on-state heater power / voltage (not stated; Fig. 6 amplitude in a.u.); the 4.5 um waveguide separation at the
  coupler input / output (Fig. 1 label, no fitting parameter); per-wavelength ER read-offs from Fig. 5 (the printed
  bound covers the claim); Ti/Pd heater thickness (not stated); the 15-switch ring network (no values). FIMMPROP mode
  simulation (Fig. 2) has no printed value.
- Fab: "The MZI switches were fabricated ..." in the passive voice, no org named; acknowledgment thanks two named
  people for help with fabrication and testing, no org: fab and facility empty (all authors at UCSB, not inferred).
- Judgment calls: (1) The Fig. 3 coupler cladding is taken from the Fig. 1 schematic (SiO2 drawn around the Si); the
  1 um deposited SiO2 is printed for the switch chip only; whether the standalone coupler shares the switch chip is not
  stated. (2) `wavelength_inferred: true` on the split-ratio rows because the span is read off the plot axis. (3) The
  coupler etch depth 200 nm is printed for the switch waveguides (p.2) and labelled 0.2 um in the coupler Fig. 1
  cross-sections, entered on both rows. (4) Rise time `measured` (value printed for the measured trace of Fig. 6),
  unlike the author_estimate precedent for response times of unstated origin.

## Missing fab / facility orgs

None (no fab or facility statement naming an org in any of the three papers).

## Registry gaps

- greenberg2005: number of guided modes supported by a multimode bus (five) has no parameter on mode_converter;
  value is in core_material. Low priority, no proposal.
- tran2016: none.
