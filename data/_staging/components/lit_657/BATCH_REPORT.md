# Batch lit_657 report (distill, 2026-12-18)

Papers: lit:padmaraju2014a, lit:wang2015g, lit:zong2015 (all IEEE PTL, 4 pages each). Page-1 titles match the source
rows (zong2015 prints "8 x 8" as a symbol; it is the listed paper). No correction / erratum, text layers clean; values
cross-checked on the page renders.

Totals: 4 components, 38 metric rows, 5 attribute rows. `merge_component_staging.py --dry-run`: 0 errors (the 5
warnings are about rows of other, already merged batches).

## lit:padmaraju2014a - 1 component / 4 metrics / 5 attributes

- `cmp_lit_padmaraju2014a_mrm` (modulator.ring): radius 6 um (design), passive Q ~6000 (q_loaded, approx, measured,
  method unspecified), 10 Gb/s NRZ data rate (bias +0.6 V, forward, carrier injection), 1 Vpp drive.
- Attributes: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration monolithic (derived),
  modulation_format, driver. Not set: electrode_type, drive, vpi_convention, temperature_class (not stated; no Vpi).
- Fab and facility: org_cornell_nanoscale_facility ("fabricated at the Cornell Nanofabrication Facility", p.2 Sec.
  II-A; alias exists), both roles following the "shared facility named as the place of fabrication" ruling.
- Platform empty: layer stack not stated (details credited to ref. [8]).
- Not entered: intermodulation-crosstalk power penalty of the adjacent channel, 0.1 dB at 100 GHz and 0.7 dB at
  50 GHz spacing (p.4 Sec. III, p.3 Fig. 5) - registry gap below; the Lorentzian fit Q / lambda0 per sweep (not
  printed); the DSP cancellation scheme (proposal).
- Judgment calls: Q basis measured although the paper does not say how it was obtained (own device, printed as a
  device property; author_estimate would also be defensible). Q wavelength 1546.7 nm marked inferred (it is the
  resonance the laser was tuned to). drive_vpp_v is the generator swing before the pre-emphasis circuit.

## lit:wang2015g - 2 components / 15 metrics

- `cmp_lit_wang2015g_cbg` (reflector.bragg, soi): Bragg wavelengths 1550 nm and 1554 nm (one row per fabricated
  shaper, same grating design), BWopt ~12 nm as stopband_width_nm (level not stated, printed 1.5 THz (~12 nm)),
  dispersion 12.9 ps/nm (derived), period 320 nm, length 3200 um (derived from 3.2 mm), corrugation depth 10 nm, W1
  500-510 nm, Si 220 nm, BOX 3 um, cladding 2 um.
- `cmp_lit_wang2015g_mmi` (splitter.mmi, soi): designed 50:50 split (author_estimate), 6 x 127 um.
- Fab empty ("have been fabricated", passive; no org named). Facility org_washington_nanofabrication_facility,
  borderline: the funding footnote says the work was supported "through the University of Washington Nanofabrication
  Facility" (p.1). NNIN (program) not entered.
- No row for the Sagnac-loop spectral shaper as a whole (two variants, arm mismatch 100 / 400 um): its results are
  system-level chirped microwave pulses (f_C ~10-30 GHz, chirp ~+/-20 GHz/ns, TBP 15-20, Figs. 4-5) with no atlas
  parameter. Grating couplers: no values.
- Not entered: grating chirp ~0.26 nm/mm (estimated, p.3) - no chirp-rate parameter; 10 um end taper (no taper
  parameter for reflector); TBPmax ~233, tau_min ~78 ps, |tau| ~1.6 / 6.4 ps (calculated from design and model).
- Judgment calls for the auditor:
  1. dispersion_ps_per_nm 12.9 converted from the printed second-order dispersion 16.5 ps^2 with
     2 pi c Phi / lambda^2 at 1550 nm, stored as a magnitude (the paper's model applies +Phi/2 and -Phi/2 to the two
     ends, so no single printed sign). Alternative: drop the row and treat ps^2 group-delay dispersion as a registry
     gap.
  2. BWopt and Phi are stated once for "the fabricated CBGs"; entered once on the shared grating-design row.
  3. One grating row for two physical instances of the same design (Bragg wavelengths as separate metric rows).
  4. Facility from a support footnote (borderline); fab empty.

## lit:zong2015 - 1 component / 19 metrics

- `cmp_lit_zong2015_fwxc_8x8` (switch_fabric.wss, platform other; free-space LCoS switch with fiber I/O kept in
  scope as a switch fabric): IL 12-20 dB over all 64 connections (range, n 64) and ~16 dB typical (fiber_to_fiber),
  port-dependent loss ~4 dB (il_nonuniformity_db), PDL < 1 dB (C band, port 5 -> 4), port isolation > 30 dB
  (neighbouring ports) and ~40 dB (others), accumulated crosstalk > 25 dB, 0.5-dB / 3-dB passbands 28 / 40.5 GHz at
  the 50 GHz setting (text), plus 8 rows read off Fig. 4(b) for 25 / 100 / 150 / 200 GHz settings
  (extracted_from_figure, +/- 2 GHz; the same pixel reading reproduces the printed 50 GHz values within 1 GHz),
  n_inputs / n_outputs 8, module footprint 3.995e10 um^2 (235 x 170 mm, derived).
- Fab empty: "realized and assembled" (passive), all authors at Huawei (org_huawei exists; not inferred).
- Not entered: WDL ~2 dB (p.3; wdl_db not allowed for switch_fabric - registry gap), 2 GHz frequency granularity,
  10-dB passbands and the 14.5 GHz 0.5-to-10-dB transition (no GHz 10-dB parameter for switch_fabric), loss-budget
  terms of the bulk parts (in notes), designed 75 um beam on the LCoS (beam_diameter_um not allowed for
  switch_fabric), OSNR penalty < 0.25 dB of the ROADM node (system result).
- Judgment calls: crosstalk wavelength band C from the Fig. 5 axes (inferred); footprint of a bench-top module
  entered under footprint_um2; Fig. 4(b) readings entered (could be dropped if the auditor prefers text values only).

## Missing orgs

None. Cornell Nanofabrication Facility and University of Washington Nanofabrication Facility resolve by existing
aliases.

## Registry gaps

| paper | value skipped | locator | proposed parameter |
|---|---|---|---|
| padmaraju2014a | IM-crosstalk power penalty 0.1 dB at 100 GHz, 0.7 dB at 50 GHz adjacent-channel spacing | p.4 Sec. III; p.3 Fig. 5 | `crosstalk_power_penalty_db` (modulator, wdm): receiver power penalty of a neighbouring WDM channel caused by the device, at the channel spacing / rate / BER in condition |
| wang2015g | chirp of a chirped grating ~0.26 nm/mm | p.3 Sec. III-A | `grating_chirp_nm_per_mm` (reflector, wdm, fiber_chip_coupler): Bragg-wavelength change per grating length, sign as printed |
| wang2015g | 10 um taper at the grating end | p.3 Sec. III-A | allow `taper_length_um` for reflector |
| zong2015 | wavelength-dependent loss ~2 dB | p.3 Sec. III | allow `wdl_db` for switch_fabric |
| zong2015 | frequency (bandwidth tuning) granularity 2 GHz | p.2 Sec. II; p.3 Sec. III | `frequency_granularity_ghz` (switch_fabric, wdm): smallest step of the passband edge / channel width setting |
| zong2015 | 10-dB passbands vs channel setting and 0.5-to-10-dB transition 14.5 GHz | p.3 Fig. 4(b) | `bw_10db_ghz` (switch_fabric, wdm); `passband_edge_width_ghz`: frequency span from the 0.5-dB to the 10-dB point of one edge, as defined by the paper |
| zong2015 | designed beam size 75 um at 1/e^2 on the LCoS | p.2 Sec. II | allow `beam_diameter_um` for switch_fabric |
