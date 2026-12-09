# lit_522 batch report

Papers: lit:watts2011, lit:takahashi2009, lit:liu2021d, lit:thomson2011. verified_on 2026-12-08.
Totals: 23 components, 204 metric rows, 14 attribute rows (two modulator rows). Validation:
`merge_component_staging.py data/_staging/components/lit_522 --dry-run` -> errors 0 (no warnings on this batch).
Page-1 titles match the source rows for all four papers; none is a correction or another paper.

## lit:watts2011 (Vertical junction silicon microdisk modulators and switches, Opt. Express 2011)

Components 4 / metrics 37 / attributes 14.

- `cmp_lit_watts2011_mod_disk_4um` (modulator.ring, soi_strip): 10 rows. Measured 7 GHz 3-dB bandwidth (TDR electrical
  bandwidth, method `indirect`), static 0 V resonance dip about 7.5 dB (Fig. 3(b) read); simulated / predicted ER 5 dB and
  loss 1.8 dB at -3.5 V, capacitance ~20 fF, expected ~61 fJ/bit (`author_estimate`); radius, Si 250 nm, BOX 1 um, oxide 0.9 um.
- `cmp_lit_watts2011_mod_disk_3p5um_partial` (modulator.ring, soi_strip): 14 rows. 12.5 Gb/s NRZ (2^31-1, BER < 1e-12), eye ER
  3.2 dB at 1.0 Vpp and 5 dB at 1.5 Vpp, 3 fJ/bit and 8.8 fJ/bit (derived unit conversions), IL < 1 dB (Table 1,
  `author_estimate`, scope unspecified), footprint < 10 um2, radius 1.75 um, gap 350 nm and bus width 400 nm (Fig. 4(a)
  labels), Si 250 nm, BOX 1 um.
- `cmp_lit_watts2011_bandpass_filter` (resonator.coupled_rings, platform empty): FSR 32 nm, 1-dB widths 33 GHz (1501 nm) /
  46 GHz (1533 nm), Thru extinction 20 dB, drop loss ~3 / ~3.5 dB (Fig. 6(c)/(d) reads), radius 3 um.
- `cmp_lit_watts2011_bandpass_switch` (switch_fabric.other, platform empty): static Drop extinction > 30 dB (1501 nm) /
  > 25 dB (1533 nm) at 1 mA; dynamic 16 dB Thru / 20 dB Drop; ~2.4 ns 10-90 % switch time; ~1 mW static power.

Values not entered and why:
- 4 um disk: 58 fJ/bit ("This result, obtained in 2008 [12]", p.10) and the 230 fJ TDR switching energy it is computed
  from; Table 1 row "Watts et al. [12]" (3.5 V, 13 um2, 10 Gb/s, 4.8 dB, < 1 dB) and the matching Fig. 3(d) 10 Gb/s eye
  (4.8 dB, 0-1.8 V drive, BER, 48 ps rise) - credited to the authors' 2008 GFP paper (ref. 12). Resonance shifts
  -20 GHz at -3.5 V and -34.5 GHz at -7 V (p.8): no probe wavelength printed, no GHz/V parameter (notes).
- 3.5 um disk: switching energies 12 / 28 fJ, rise times 62 / 55 ps, 60 uA forward current at 0.75 V, Fig. 4(b) shift
  curve, "1-to-2 dB" better ER at unstated lower rates (no parameter / no rate).
- 3.5 um fully doped disk (Fig. 4(b) only): frequency-shift curve only, no registry parameter -> not a row.
- Switch: power penalty < 0.4 dB (Drop) / ~0 dB (Thru) at BER 1e-12; 10 Gb/s data through both states; frequency shifts
  135 GHz at 0.5 mA and 200 GHz at 1 mA; "losses of only a few decibels" as text (figure reads entered instead).
- Table 1 rows of other groups (Green, Xu, Liu, Dong x2): cited work.
- Index-change model constants (Soref fit), Eq. (4)/(5) analysis: no device result.

Missing fab / facility orgs: none entered. Process (p.8) is passive with no org named; authors at MIT, Sandia National
Laboratories, University of New Mexico; acknowledgment is funding only (Sandia LDRD, DARPA MTO).

Judgment calls (auditor please check):
1. Self-citation scope (D259 / D408): applied per value. The paper calls itself a review; values whose sentence or Table 1
   row credits ref. 12 (2008 conference) are out, which removes the whole 10 Gb/s data result of the 4 um disk; the
   unattributed 7 GHz bandwidth, spectra and design predictions are kept. The 3.5 um partial-doped disk is listed in
   Table 1 as "This Work [15]" (ref. 15 = the authors' 2010 CLEO paper; AC-coupled drive "first demonstrated and reported
   in [15]") and is kept as a journal extension. The switch ("first demonstrated in 2008 [30]. A more detailed measure of
   the device performance is now given") is kept. Stricter alternative: drop all 4 um and 3.5 um rows.
2. 7 GHz bandwidth: printed as "the 7GHz 3dB bandwidth of the device ... limited by its RC time constant"; I linked it to
   "The electrical bandwidth ... were measured using a time domain reflectometer" (p.9) -> `measured`, method `indirect`.
   If read as an RC estimate, it is not a `bw3db_ghz` row (delete).
3. Bandpass device split into resonator.coupled_rings (passband) + switch_fabric.other (switching), one physical device,
   cross-noted. Forward-biased carrier-injection switch kept in switch_fabric.other (lee2015 / dupuis2015 precedent),
   not modulator.other.
4. Platform `soi_strip` for both modulators (hard outer wall, no ridge, 250 nm SOI); bandpass rows platform empty (stack
   not stated for that device).
5. Fig. 4(a) "400 nm" read as the bus width (label on the bus end face next to the 250 nm height label).

Registry gaps:
- `resonance_shift_ghz_per_v` (or a frequency-domain tuning efficiency for modulators): -20 GHz at -3.5 V, -34.5 GHz at
  -7 V (p.8 Fig. 3(b)); Fig. 4(b) curves. Proposed: resonance frequency shift per volt of an EO resonator, bias range in
  condition.
- `switching_energy_pj` on modulator (exists for phase_shifter / switch_fabric / splitter): 12 fJ at 1 V, 28 fJ at 1.5 V
  (p.12 Fig. 5(a)/(c)).
- `power_penalty_db` (switch_fabric, modulator): < 0.4 dB Drop port at BER 1e-12 (p.14 Fig. 7(c)).
- Optical rise time in ps for modulators (62 ps / 55 ps, Fig. 5): `rise_time_us` is phase_shifter / switch_fabric only.

## lit:takahashi2009 (high-Q photonic heterostructure nanocavities suitable for integration, Opt. Express 2009)

Components 12 (9 fabricated, 3 design) / metrics 100.

- Fabricated `resonator.photonic_crystal` rows NC10, NC5, NC3, NC2, NC1 (Tables 1-2) and NC4-W9 / W7 / W5 / W3 (Tables 3-4):
  measured resonance, photon lifetime (TCSPC), Qexp as `q_loaded` (Qexp = omega tau, excitation waveguide stated
  negligible); simulated wavelength, Qideal (`q_intrinsic`, ashida2017 precedent) and mode volume; length L
  (design), lattice-constant range (design), hole diameter 234 nm (derived from SEM radius 117 nm), slab 247 nm (SEM,
  `measured`).
- Design rows: Table 4 "Reference" (NC10 with the reduced lattice constants) and the two NC4-W3 lattice variants (p.10,
  Qideal 2.8e7 / 2.7e7).

Not entered: Qloss (Tables 1 / 3; derived by the authors from Qexp and Qideal, no parameter, asano2006 precedent);
earlier NC10 Qexp 2.5 million (ref. 27, cited); 140 ps measurement resolution, PMT afterpulsing (setup); "~3 x 5 um2"
integrated area (design conclusion, not tied to one row); "Qideal > 10 million with three missing holes" (no specific
design); excitation-waveguide transmittance > 90 % (system property).

Missing orgs: none. Fab empty (passive "were fabricated", authors at Kyoto University and Osaka Prefecture University);
acknowledgment is funding only.

Judgment calls: platform left empty (Si slab; neither SOI nor air-bridge is stated; asano2006 used `soi` because that
paper states SOI); Qexp entered as `q_loaded` (total Q of the coupled cavity) rather than `q_intrinsic`; slab thickness
`measured` because the paper says the dimensions were determined by SEM from the samples.

Registry gaps: none new (imperfection-limited Qloss has no parameter; already noted for asano2006).

## lit:liu2021d (Ultra-compact MDM photonic integrated circuit for dual polarizations, JLT 2021)

Components 5 / metrics 53.

- `cmp_lit_liu2021d_mdm_mux` (mode_converter.mdm_mux, soi_strip): per-mode IL ~1.4 / 1.1 / 1.4 / 1.1 dB (TE0 / TE1 / TM0 /
  TM1) on the back-to-back MUX reference circuit (`de_embedded`, includes MUX + DEMUX); crosstalk 15-24 dB; simulated IL
  < 1.2 dB, CT > 17 dB; geometry.
- `cmp_lit_liu2021d_splitter_3db` (splitter.other, soi_strip): per-mode IL ~4.2 / 4 / 4.2 / 4.5 dB (per output port,
  includes the 3 dB split, `per_component`, reference_structure), CT > 15 dB over 30 nm, imbalance <= 0.4 dB; simulated
  excess loss < 0.8 / 0.9 / 1.0 / 1.2 dB, CT > 15 dB; geometry.
- `cmp_lit_liu2021d_mdm_circuit` (mode_converter.other): Table I IL < 8.3 dB, CT > 13 dB, footprint 88 x 25 um.
- `cmp_lit_liu2021d_te_gc` / `cmp_lit_liu2021d_tm_gc` (fiber_chip_coupler.grating, soi): ~6.5 / ~7.5 dB per coupler at
  1550 nm; periods, 10 deg, 220 nm etch.

Not entered: Table I bandwidths (40 / 30 nm = measurement spans, no criterion parameter); simulated hole-diameter
tolerance curves (Figs. 5, 9; no clean criterion window; in notes); effective-index EMT curves (Fig. 4, unit cell, not
a device result); TM GC fill factors fx 0.294 / fy 0.465 and TE GC fills (definition of fill not stated); computation
times.

Missing orgs: none. Fab empty (passive "The devices are fabricated", authors at HIT Shenzhen and SJTU). SOITEC = wafer
supplier (note).

Judgment calls: (1) MUX IL scope `de_embedded` for the back-to-back pair (paper does not halve; precedent for normalized
MUX + DEMUX links); (2) splitter simulated "IL < 0.8 dB" read as excess over the ideal -3 dB line (Fig. 3 reference line;
total IL below 3 dB is impossible) -> `excess_loss_db`, while the measured ~4.2 dB includes the split ->
`insertion_loss_db`; (3) "CT < -15 dB over 30 nm" stored with band c_band and a note (which 30 nm is not stated);
(4) the Table I "Integrated circuit" entered as its own mode_converter.other row; (5) TE GC period list: the print has
"680/115700/115" without a separator, counted as two pairs (25 periods).

Registry gaps: none required.

## lit:thomson2011 (Ultrafast laser inscription of an integrated photonic lantern, Opt. Express 2011)

Components 2 / metrics 14.

- `cmp_lit_thomson2011_lantern_b2b` (mode_converter.mdm_mux, glass): PL-2 back-to-back lantern, IL 5.7 dB mean
  (`device_total`, 1539 nm), mode-coupling loss 0.7 dB (`derived`, PL-2 minus MM-2, `on_chip_excess`), model estimate
  0.9 dB, effective 4.0 dB and single-transition 2.0 dB (`author_estimate`); pitch 50 um, transition 25 mm, MM 35 um,
  length 70 mm.
- `cmp_lit_thomson2011_mm_wg` (waveguide_platform.straight, glass): MM-2 IL 5.0 dB mean, PDL 1.1 dB, attenuation
  0.7 dB/cm (`author_estimate`), 35 um, 70 mm.

Not entered: PL-2 PDL 1.2 dB (no `pdl_db` for mode_converter, in notes); SM waveguide index contrast 1.76e-3 and the
single SM waveguide (no performance metric beyond single-mode guidance -> not a row); 13 modelled spatial modes;
inscription laser parameters (in core_material text).

Missing orgs: none entered. Fab empty: first-person "We used ultrafast laser inscription to fabricate" but authors at
Heriot-Watt University, University of Bath, University of Sydney (not one org). Gemfire Europe Ltd. (p.8, "providing
access to the refractive index profiler") is measurement access at a company, not a fabrication facility: not entered
(coordinator may decide otherwise).

Judgment calls: lantern classed `mode_converter.mdm_mux` (photonic-lantern precedent birks2012 / anelli2024); platform
`glass` (borosilicate Eagle 2000); the printed 0.7 dB difference stored `derived` (difference of two structures);
4.0 dB stored `device_total` with the straight-section exclusion; 2.0 dB single-lantern expectation on the pair row with
scope `per_component`.

Registry gaps: `pdl_db` on mode_converter (PL-2 1.2 dB, p.6 Sec. 3.3); proposed: extend `pdl_db` classes to
mode_converter (polarization-dependent loss of a mode mux / photonic lantern).
