# Batch lit_553 report

Distilled 2026-12-10. Papers: takesue2007, liu2016d, debnath2017, masini2001. Totals: 10 components, 59 metric rows,
0 attribute rows (no modulators). Validation: `merge_component_staging.py data/_staging/components/lit_553 --dry-run`
-> +10 components, +59 metrics, errors 0. Page-1 titles of all four cached texts match their source rows; no
correction / erratum; no garbled text layer (masini2001 exponents and Fig. 5-7 values read from the page renders).

## takesue2007 (arXiv preprint 0711.2328v1 of the listed APL paper; kept, said so in both component notes)

- Components 2 / metrics 9.
  - `cmp_lit_takesue2007_si_wire_waveguide` (waveguide_platform.straight, soi): waveguide loss 3.1 dB (device_total,
    author_estimate, origin not stated), Aeff 0.042 um2 TM (simulated; printed "0.042 um"), gamma 870 1/W/m calculated
    (author_estimate: n2 from the authors' cited ref. 16), gamma 320 1/W/m from the pair-generation data (author_estimate),
    width / thickness / length / BOX.
  - `cmp_lit_takesue2007_fiber_coupling` (fiber_chip_coupler.other): "in- and out-coupling losses ... approximately
    4.5 dB" as insertion_loss_db 4.5 approx, scope unspecified, author_estimate.
- Layout follows the merged takesue2008 rows (same NTT 460 x 220 nm, 1.09 cm wire; the waveguide and the coupling as
  separate rows, c_band inferred for the unlabelled losses).
- Not entered: pair-source metrics (CAR 50.3, visibilities 80.8 / 73.2 % raw and 104.9 / 94.7 % subtracted, 120 mW
  coupled peak pump for 0.1 pairs, 1.0 Hz coincidences; no registry parameter, listed in notes); signal / idler channel
  losses 13.5 / 12.9 dB (mix of waveguide, out-coupling and PLC interferometer losses); AWG 25 GHz FWHM, FBG, PLC
  interferometers, InGaAs APD counters (setup parts; the PLC interferometers cite ref. 11).
- Fab / facility: none. Fab empty: passive "was fabricated on an SOI wafer" with cited process (refs. 15, 16); all authors
  at NTT is not a fabrication statement. No facility.

## liu2016d

- Components 2 / metrics 21.
  - `cmp_lit_liu2016d_trench_mzi_to_switch` (switch_fabric.other, row_kind design, soi_rib): ER ~14 dB, rise ~20 us,
    fall ~16 us, Vpi 0.35 V, P_pi ~26 mW, IL ~2.0 dB per_component (all simulated), footprint 1764 um2 (derived from
    42 x 42 um), heater 84 x 2.0 x 0.2 um, top SiO2 h 0.5 um, rib W 2 um / tSi 2 um / etch 1 um (design_target).
  - `cmp_lit_liu2016d_ftir_trench_coupler` (splitter.other, fabricated, test_structure, soi_rib): excess loss 0.56 dB
    (simulated, 10 log10(1/0.88) from the printed ~88 % total efficiency), 50 % split (simulated 3-dB design), trench
    width 110 nm design and ~120 nm SEM, trench depth 2 um, SEM-labelled rib widths 2.05-2.08 um
    (extracted_from_figure), footprint ~4 um2.
- Not entered: switching cutoff frequency ~50 kHz (Eq. 3 analytical estimate with an estimated 5 um thermal length; not
  a defined 3-dB bandwidth, so not bw3db_khz); FOM ~270; 49.5 C core rise / 1.6 % index change; LH = 166 um variant
  (temperatures only); Table 1 values of other works (rule 1 / 3).
- Fab / facility: fab empty. "we fabricated a key component of trench-coupler" (p.3) is first-person, but the authors
  are at Beijing University of Technology and George Washington University with no contribution statement. No
  facility acknowledged. Registry note (no row needs it now): Beijing University of Technology is not in
  `organizations.csv` / `org_aliases.csv`; George Washington University is (`org_george_washington_university`).

## debnath2017

- Components 2 / metrics 14.
  - `cmp_lit_debnath2017_srn_phc_w1_a580` (waveguide_platform.slow_light, sin, air-clad membrane): loss 53 dB/cm at
    1575 nm (ng 37, best) and ~138 dB/cm at 1582 nm (ng 100), cutback measured; ng 110 (max, wavelength 1584 nm read
    off Fig. 5(b)), ng 37 / 100 at the stated wavelengths (derived, Fabry-Perot fringe formula, dulkeith2006
    precedent); film 300 nm and n 2.54 (ellipsometry, measured); hole diameter 340 nm (derived from the printed 170 nm
    radius); rms roughness ~4 nm (AFM).
  - `cmp_lit_debnath2017_srn_phc_w0p7_a580`: loss 4.6 dB/cm (best, ng 7.4; wavelength ~1557 nm read off Fig. 5(d),
    wavelength_inferred), ng 34 max (~1586 nm read off Fig. 5(d)), film thickness / index / roughness.
- Not entered: PBG extinction ~20 dB (Fig. 4; extinction_db not allowed for waveguide_platform); band-gap cut-offs
  1585 nm (W1) / 1602 nm (W0.7) and transmission windows ~20 nm (W1) / > 70 nm (W0.7) (no band-edge or
  cutoff-to-cutoff window parameter for waveguide_platform; bw_3db_nm would mislabel them); lattice period 580 nm
  (period_nm not allowed for waveguide_platform, bogaerts2004 precedent); simulated 210 nm slab band gap and 20 / 90 nm
  design bandwidths; W1 a = 560 / 570 nm siblings (Fig. 4) have only band-edge / extinction information, so no rows;
  grating couplers (1100 nm period, 50 % duty) and SWG access waveguides (500 nm period) have no performance values.
- Fab / facility: fab empty ("we developed a fabrication process" + passive steps; all authors at the University of
  Southampton, two units, is not a fabrication statement; bucio2019 precedent). No facility.

## masini2001

- Components 4 / metrics 15 (photodetector.vertical, platform other, colace2007 precedent).
  - `..._ge_nip_on_p_plus_si` (headline device): R 0.3 A/W at 1300 nm and 0.2 A/W at 1550 nm short circuit (Fig. 7,
    measured), dark current density 20 mA/cm2 at -1 V (measured), internal collection efficiency 90 % at 1300 nm
    (author_estimate: assumed absorption coefficient 1e4 cm-1 and 36 % reflection), Ge ~1 um.
  - `..._ge_pin_on_n_plus_si`: R ~0.4 A/W at 1300 nm, -1 V (Fig. 6) and ~70 mA/cm2 at -1 V (Fig. 5(b)),
    extracted_from_figure; 90 % internal efficiency (stated for both p+ and n+ structures); Ge ~1 um.
  - `..._ge_nip_on_p_si` and `..._ge_pin_on_n_si`: Fig. 6 / Fig. 5 readings only (R ~0.5 and ~0.008 A/W at -1 V;
    ~10 and ~0.6 mA/cm2 at -1 V), Ge ~1 um.
- Not entered: 800 ps FWHM photoresponse to 100 ps pulses at 1.32 um (device not identified; no impulse-response
  parameter); ideality 1.2 and 2 mA/cm2 saturation current density at 0 V from the forward I-V (no bias, inferred);
  PC-1D simulated dark current / responsivity (Figs. 2-3, design studies); mesa areas 4e-4 to 0.1 cm2 (measured devices'
  size not identified).
- Printed inconsistency kept in notes: the text cites Fig. 5(b) for the p+ forward-characteristic inference, while the
  p+ curve and its caption values are in Fig. 5(a).
- Fab / facility: fab empty ("we fabricated a set of Ge diodes", p.3, covers Roma Tre University / INFM and MIT authors,
  growth site not stated; colace2007 precedent). Missing facility org: "MRSEC Shared Facilities" (MIT; printed "made
  use of the MRSEC Shared Facilities supported by the National Science Foundation"), facility role, `lit:masini2001`
  p.1 footnote. Not mapped to `org_materials_research_laboratory_at_mit` (the MRL name is later; time-correct facility
  naming), so `facility_org_ids` left empty on the four rows.

## Judgment calls

- (a) liu2016d trench coupler `row_kind fabricated`: one trench was etched (SEM Fig. 1(c)), but its values are FDTD
  results for the 110 nm alumina-filled design and the backfill is not stated as done. Kept fabricated (component exists
  on the fabricated sample) with the split explained in notes; alternative is `design` with the SEM width moved to notes.
- (b) takesue2007 fitted gamma 320 1/W/m `author_estimate` (rests on the waveguide-coupled pump power, itself tied to the
  estimated coupling loss, and on neglecting TPA / FCA) rather than `derived` (model extraction with stated assumptions).
- (c) takesue2007 coupling loss scope `unspecified`: "in- and out-coupling losses ... approximately 4.5 dB" can read as
  per facet or as the sum.
- (d) masini2001: rows for the three non-headline substrate variants (p+ / n+ / p / n) built from figure readings only
  (log-scale Figs. 5-6, uncertainties in notes). Drop them if figure-only sibling rows are unwanted.
- (e) liu2016d Vpi 0.35 V and P_pi 26 mW entered as `simulated` (FEM / analytical calculation of the design), P_pi with
  1550 nm inferred (design wavelength).
- (f) debnath2017 ng 110 / 34 and the W0.7 4.6 dB/cm point: values printed, wavelengths read off Fig. 5(b, d) with
  `wavelength_inferred` true and the reading uncertainty in notes.

## Registry gaps

- `heater_gap_um` not allowed for `switch_fabric`: liu2016d heater-to-waveguide SiO2 h = 0.5 um (p.7 Sec. 4) entered as
  `cladding_thickness_um` instead. Proposal: allow heater_gap_um (and heater_* already allowed) for switch_fabric.
- Photonic band-gap extinction of PhC waveguides: debnath2017 ~20 dB (p.6 Fig. 4). Proposal: allow `extinction_db` for
  waveguide_platform (slow_light) with the stopband in condition.
- Band-edge / cut-off wavelength and cutoff-to-cutoff transmission window of slow-light PhC waveguides: debnath2017 W1
  1585 nm / ~20 nm, W0.7 1602 nm / > 70 nm (p.6-8, Fig. 5(a, c)). Proposal: `cutoff_wavelength_nm` and
  `transmission_window_nm` for waveguide_platform.slow_light, or allow `center_wavelength_nm` / `period_nm` there
  (lattice period 580 nm, also bogaerts2004).
- Photodetector impulse-response width: masini2001 800 ps FWHM (p.4 Sec. III). Proposal: `impulse_response_fwhm_ps`
  for photodetector (input pulse width in condition).
- Photon-pair source metrics (CAR, visibility): takesue2007 p.5-6; previously deferred (photon-pair metrics), listed
  only.
