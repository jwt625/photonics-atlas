# lit_590 batch report

Distilled 2026-12-12. Papers: lit:johnson2001a, lit:nagata2007, lit:masood2012. Result: 6 component rows, 25 metric
rows, 0 attribute rows. Page-1 titles match the source rows for all three (nagata2007 is the arXiv v2 copy of the
Science paper, same title and authors); none is a correction or erratum. No garbled or low_text flags. The masood2012
two-column text layer is interleaved: all values read from the page renders (Fig. 4 and Fig. 5 re-rendered at 400 dpi
from source.pdf). `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings are about existing merged rows of
other papers).

## lit:johnson2001a (Optics Express 2001, OmniGuide hollow-core Bragg fiber theory)

Components: 1 (design). Metric rows: 4.

- `cmp_lit_johnson2001a_omniguide_r30a`, `waveguide_platform.straight`, row_kind design, platform other (fiber-only
  passive part, same handling as the birks2012 multicore-fiber row; simulation-only design rows kept as in D611).
  Example fiber of the paper: R = 30a = 13.02 um, 17-layer 4.6 / 1.6 mirror, a = 0.434 um, TE01 mode.
- m1 prop_loss_db_per_cm < 1e-7 (printed "well under 0.01 dB/km", radiation leakage only), simulated, 1550 nm
  inferred (sentence has no wavelength; 1550 nm is the design wavelength), p.11 Sec. 4 / p.12 Fig. 7.
- m2 prop_loss_db_per_cm < 1e-7 (ellipticity-induced, rms 1 %, Lc >= about 1.6 mm), simulated, p.24 Sec. 8.3 / p.25 Fig. 15.
- m3 min_bend_radius_um 200000 (R0.1% = 20 cm for 0.1 % worst-case scattering at 1.55 um), simulated, p.20.
- m4 min_bend_radius_um >= 400000 (average bend radius for 0.01 dB/km bend-induced TE01 loss, EH11 coupling only), simulated, p.20.

Values not entered and why:
- Group-velocity dispersion D about 12 ps/(nm km) at 1.55 um (p.13 Sec. 5, Fig. 8): registry gap. `gvd_ps2_per_km`
  explicitly does not take D in ps/nm/km (no conversion). Proposed parameter `dispersion_d_ps_per_nm_km` (unit
  ps/(nm km), classes waveguide_platform, resonator; chromatic dispersion parameter D of the stated mode, sign as printed).
- Relative dispersion slope about 0.0007 /nm (p.14): registry gap; proposed `relative_dispersion_slope_per_nm`
  ((dD/dlambda)/D, unit 1/nm, waveguide_platform).
- Cladding absorption suppression (below 1e-4 of bulk cladding loss over most of the band, p.14-p.15 Fig. 9) and
  cladding nonlinearity suppression (more than eight orders of magnitude, p.16 Fig. 10): dimensionless ratios with no
  registry parameter; proposed `cladding_loss_fraction` (unit 1, fraction of bulk cladding absorption seen by the mode).
  Not entered.
- Nonlinearity "almost 10,000 times weaker" than silica fiber (p.16-p.17): order-of-magnitude author estimate from cited
  gas Kerr constants and mode area; no absolute gamma printed. Not entered.
- Roughness: only an efficiency factor rho_s < 1e-3 (1/a^5) and an assumed-scatterer scale s = 0.03 dB/km (p.26 Fig. 16);
  a loss would have to be multiplied out by us (not printed). Not entered.
- EH11 / TE02 leakage curves, EH11 decay length 60 m, Im(beta)/Re(beta) ratios, Fig. 13 / Fig. 14 ellipticity curves
  versus core radius and layer number, Fig. 11 scaling, R = 2a fiber band diagram (Fig. 3): parasitic-mode or
  parametric-sweep data with no single design value or no registry parameter; not entered. The TE01 leakage curve of
  Fig. 7 itself (about 5e-4 dB/km near 1.55 um by eye) was not entered as a second row; the printed bound is entered.
- Geometry (core radius 13.02 um, layer thicknesses, 17 layers): no fiber core-radius / layer-count parameter for
  waveguide_platform (`n_periods` and `period_nm` exclude this class); kept in core_material. Registry gap (minor):
  proposed `core_radius_um` for waveguide_platform.
- Fab / facility: none (theory). Authors at OmniGuide Communications (p.1); not a fab statement.

Judgment calls: class waveguide_platform.straight for a fiber (precedent birks2012); 1550 nm inferred on m1; "well
under" and "<" entered as `lt`; ">~ 40 cm" entered as `ge`; dB/km to dB/cm conversions of calculated values kept
`simulated` (D1186), conversion stated in notes.

## lit:nagata2007 (Science 2007, four-photon phase measurement beating the SQL)

Components: 0. Metric rows: 0.

The experiment is a bulk free-space displaced-Sagnac interferometer (beam splitters, phase plate) fed by SPDC in a
BBO crystal, with PM fibers for transport, interference filters and single-photon counting modules (p.2 Fig. 1
caption). No integrated or chip-scale photonic component; bulk optics are out of scope (D411; graham2022 precedent),
and the SPCMs, laser and filters are setup equipment. Not entered: classical fringe visibility 98 +/- 0.5 %,
two-photon 96 +/- 1 %, four-photon 91 +/- 6 % (p.2-p.3, Fig. 3), 87 % distinguishable-photon fringes (Fig. 4), SPCM
efficiency 60 % at 780 nm. No fab / facility orgs.

## lit:masood2012 (IEEE GFP 2012, CMOS-compatible W heaters on SOI rings)

Components: 5 (4 phase_shifter.thermo_optic, 1 resonator.ring). Metric rows: 21.

- `cmp_lit_masood2012_w_heater_offset0` (heater directly on top of one long side of the racetrack): tuning_power_mw
  35.2 per FSR (author_estimate, see below), rise_time_us 2.8 (10-90 % heating, measured), fall_time_us 30.2 (cooling,
  measured), heater_width_um 0.6, heater_thickness_nm 420, heater_offset_um 0 (extracted_from_figure + text),
  core_thickness_nm 220, box_thickness_um 2 (design_target).
- `cmp_lit_masood2012_w_heater_offset1` / `_offset2` / `_offset3`: Fig. 5 sibling designs with the W line moved 1 / 2 /
  3 um sideways; tuning_power_mw read off Fig. 5 as about 43.5 / 66 / 94 mW per FSR (+/- 1 mW), heater_offset_um,
  heater width and thickness.
- `cmp_lit_masood2012_racetrack_ring` (resonator.ring, test vehicle): fsr_nm about 3.5 (author_estimate, printed in the
  design section, design or measured not stated).

Fab: org_imec on all rows ("Complete fabrication took place at the 200mm CMOS pilot line of imec", p.2 Sec. III; the
acknowledgment thanks imec's 200 mm p-line for the processing, p.3). process_name "imec Silicon-Photonics Platform
(iSiPP) on the 200 mm CMOS pilot line, W heater module, Cu damascene back end" (iSiPP named for the front-end modules,
p.2 Sec. III.A). No shared facility. No missing orgs.

Values not entered and why:
- 2.4 mW per FSR for a trench-isolated heater: cited from ref. [16] (rule 3).
- p_pi_mw (half of the FSR power) and tuning_efficiency_pm_per_mw (3.5 nm / 35.2 mW): not printed; computing them would
  rest on the approximate FSR and the extrapolated FSR power. Not entered.
- 1 V DC shifts the peak to roughly 50 % of the FSR (p.3): heater power at 1 V not printed; kept in the rise-time condition.
- Fig. 4 intermediate points (percent of FSR versus power up to about 20 mW / 56 %): curve data, not entered.
- Low-loss silica cladding selection (p.1, ref. [10]): no value.
- Ring radius, coupling length, gap, Q, extinction, waveguide width, heater length, vertical heater spacing: not printed.

Judgment calls:
- 35.2 mW per FSR basis `author_estimate` (D435 analogue): the Fig. 4 data stop at about 20 mW / 56 % of the FSR, so the
  100 % value lies beyond the plotted data and the paper does not say how it was obtained. The audit may prefer
  `measured` if it reads the statement as a direct measurement.
- Rise / fall time attached to the offset-0 heater: the text does not name the heater; the abstract pairs 2.8 us with the
  35.2 mW/FSR result and 1 V gives about half an FSR, consistent with the Fig. 4 heater (D159 checked: identity judged
  unambiguous enough; flag for the audit). The text calls the trace Figure 7; it is Figure 6.
- fall_time_us 30.2: the 10-90 % definition is printed for the heating time only; noted.
- Platform soi_strip (Fig. 1 labels the waveguide under the heater a strip waveguide); the 2014 journal rows of the same
  group (masood2014) used `soi`. Coordinator may align.
- Fig. 5 offset: no text definition; the inset draws heater-to-waveguide centre-line offsets, so `heater_offset_um`
  (centre-to-centre) rather than `heater_gap_um`. Whether the Fig. 5 series was measured to a full FSR or extended is not stated.
- Fig. 5 offset-0 point (about 35.5 mW) not entered as a separate row (same device as the printed 35.2 mW).

Registry gaps: none for masood2012 beyond the above.
