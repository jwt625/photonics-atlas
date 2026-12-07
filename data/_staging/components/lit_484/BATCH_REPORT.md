# lit_484 batch report

Distilled 2026-12-06. Papers: sun2017c, leuthold1998, soltani2017, soltani2016, murphy2001. Totals: 8 components,
67 metric rows. `merge_component_staging.py data/_staging/components/lit_484 --dry-run`: +8 components, +67 metrics,
0 errors (only pre-existing warnings on other sources). Page-1 titles match the source rows for all five papers. The
two IEEE copies (leuthold1998, murphy2001) were checked against 200-400 dpi page renders made in the scratch folder:
Table II of leuthold1998, the bend radii and phase-penalty formula (p.7-8), and the murphy2001 kappa (4.5 cm^-1),
TM offset and Fig. 1(b) labels are missing or broken in the text layer and were read from the renders.

## sun2017c (Optics Express 2017): 1 component / 7 metrics

- `cmp_lit_sun2017c_xcut_ln_microdisk_d90` (resonator.disk, suspended_lnoi): q_intrinsic 8.3e5 at 1511.10 nm quasi-TE
  (author_estimate: coupling regime not stated; the printed loaded Q fits the under-coupled solution), q_loaded 5.3e5
  (measured), extinction about 10 dB (derived from the printed 90 % coupling depth), thermal response time about
  10 us (measured, from waveform analysis), radius 45 um (derived from 90 um diameter), 300 nm thickness, 2 um silica
  pedestal.
- Not entered: photorefractive relaxation 15.7 Hz / 64 ms (model fit, p.8), ring-down time constants 50 ms, 0.59 s,
  2.38 s (p.10, Fig. 8), photothermal heating coefficient 375 K/(fJ s), field generation coefficient 1.2-3.7
  MV/(m fJ s) (Fig. 9): no parameter. Oscillation periods (2.0-17 ms) and input powers (4.9-777 uW) are operating
  conditions, not device metrics.
- Fig. 10 z-cut microdisk (14 um diameter, 400 nm, intrinsic Q 2.36e5, p.11-12): the sentence introducing it cites
  the authors' own CLEO 2016 paper (ref. 32), so it is treated as reproduced earlier work (D259 / D408) and not
  entered; component notes mention it.
- Orgs: fab empty (no fabrication statement at all). Facility `org_cornell_nanoscale_facility` ("performed in part at
  the Cornell NanoScale Science and Technology Facility", p.13). No missing orgs.
- Judgment calls: (a) the device (x-cut, 300 nm, 90 um diameter, 2 um pedestal, Rochester group) matches the merged
  `cmp_lit_luo2017_ln_microdisk_r45` geometry; sun2017c does not say it is the same device, so a separate row with no
  cross-note. (b) thermal_time_constant_us 10 (approx) from "a time scale of ~10 us" of the fast response: the paper
  calls it the response time scale implying a ~100 kHz relaxation rate, close to but not literally a first-order
  time constant; the auditor may prefer to drop it.

## leuthold1998 (JLT 1998, IEEE copy): 4 components / 34 metrics

- `cmp_lit_leuthold1998_mmi_cc50`, `_cc66`, `_cc100_type1`, `_cc100_type2` (mode_converter.mdm_mux, inp): per device
  the measured excess loss of the zero-order mode A and of the converted first-order mode (Table II, relative to a
  straight 3 um rib waveguide of the same length: 0.1 / 0.3, 0.0 / 0.3, -0.2 / 0.7, -0.1 / 0.6 dB) and the
  theoretical first-order conversion efficiency (50 / 66 / 100 / 100 %, simulated, Table II). Extra: 50 % device
  54 % first-order share (measured); 66 % device 68 % first-order share, 99 % of mode A into the wide output, 1-dB
  bandwidth 160 nm of the first-order mode; MMI widths / lengths (design), port counts for the two single-MMI devices,
  access widths 1.8 / 3.8 um (type 1) and 1.7 / 4.3 um (type 2).
- Not entered: TM results ("analogous ... slightly worse", no number); crosstalk visible in Fig. 8 photos (no number);
  zero-order bandwidth "even better" (no number); type 2 "worse spectral bandwidth" (no number); simulated
  splitting-ratio curves of the non-fabricated first-order splitters (Sec. III, Figs. 5-6; design studies, no rows);
  phase-error penalty formula; bend radii 997 / 1003 um and 995 / 1000 / 1005 um, 18 deg crossing angle, uptaper
  widths 2.5 / 4.5 um (in notes; no parameter for this class).
- Orgs: fab `org_eth_zurich` (borderline, see judgment call). No facility. No missing orgs.
- Judgment calls: (a) fab from the first-person "we have realized the 50%, the 66% and both types" (p.7) with all
  authors at ETH Zurich IQE (Besse since moved to EPFL): smit1988 / huang2006 precedent; besse1994 / besse1996 (same
  institute) were left empty because their wording was passive or the authors spanned two orgs. (b) Excess gains
  stored as negative excess_loss_db (-0.2, -0.1 dB), sign as printed in Table II; the validator accepts it, no
  merged precedent found. (c) Class mode_converter.mdm_mux (two inputs combined as zero- and first-order modes in
  one guide) rather than `converter`. (d) Wavelength 1.5 um and TE are stated only for the 50 % device; the other
  three devices carry 1500 nm with wavelength_inferred and polarization unspecified. (e) The "1.8 and 3.8 um"
  access widths are printed in the type 1 paragraph for "the MMI-converter-combiners"; entered on type 1 only, not
  copied to the 50 % / 66 % devices (whose MMI widths differ). (f) Output shares (54 %, 68 %, 99 %) go in
  coupling_efficiency_pct per_component with a note that they are shares of the measured output, not absolute
  efficiencies.

## soltani2017 (PRA 2017, arXiv copy): 0 components / 0 metrics

- Theory / proposal paper: EO coupled-ring microwave-to-optical transducer in z-cut LN; no fabricated or measured
  device. Its results are the simulated single-photon EO coupling rate g/2pi of about 5-15 kHz (Figs. 5-6, p.4-5),
  calculated resonance-splitting tuning vs bias (Fig. 3, rests on a cited VpiL of 2 V cm, ref. 15), and pump-power /
  conversion-factor curves at assumed Q values (Figs. 8-9). None maps to a registry parameter of modulator.cavity or
  resonator; geometry alone (W 1.2 um, H 0.75 um, electrode gaps) cannot make a row.
- D259 / D408 check against soltani2016: no shared values (different material system and topic); soltani2017 does
  not cite soltani2016.
- Registry gap: `eo_coupling_rate_khz` (single-photon electro-optic coupling rate g/2pi of a cavity EO transducer;
  skipped value about 10 kHz, simulated, p.4-5 Figs. 5-6; proposed classes modulator). If added, a design row
  `modulator.cavity` (coupled LN rings, FSR 100-300 GHz, W 1.2 um) could carry it.

## soltani2016 (Optics Express 2016): 2 components / 10 metrics

- `cmp_lit_soltani2016_algan_ring_r15_h0`, `_hhalf` (resonator.ring, row_kind design, platform other): radiation-
  limited Q at R = 15 um, ~300 nm TE (about 3.4e7 for h = 0 and 4.8e9 for h = H/2) and round-trip radiation loss
  (about 8.6e-4 and 6.2e-6 dB), both read off the simulated curves of Fig. 7(a) / 7(d) (basis simulated, log-axis
  reads calibrated on the decade ticks, about +/-0.05 decade), radius 15 um, width 700 nm, core height 350 nm.
- Not entered: other radii of the sweep (5-20 um; only the marked 15 um point is entered), single-mode waveguide
  maps and the linear W(lambda) single-mode fit (Figs. 4-6, geometry / confinement maps), material table and AlN
  absorption numbers (cited from other works), Sellmeier coefficients (Table 2, adjusted literature values).
- Orgs: none (simulation paper, no fabrication). No missing orgs.
- Judgment calls: (a) design rows for a simulation-only paper, as the zou2015 / komljenovic2017 / pan2020 precedent;
  the coordinator may drop them. (b) Platform `other` (no AlGaN / III-nitride enum value); material in core_material.
  (c) "near a wavelength of 300 nm" entered as 300 nm stated (D393).
- Registry gap: platform value for III-nitride-on-AlN (AlGaN / AlN, GaN) waveguides; rows use `other`.

## murphy2001 (JLT 2001, IEEE copy): 1 component / 16 metrics

- `cmp_lit_murphy2001_soi_ridge_bragg_4mm` (reflector.bragg, soi_rib): TE Bragg dip 1543 nm, peak reflectivity 90 %
  TE / 50 % TM (measured, from transmission depth), kappa 4.5 / 2.1 cm^-1 (derived via tanh^2(kappa L)), FWHM about
  0.12 nm both polarizations, chip insertion loss 12.3 / 13.6 dB TE / TM (device_total, fiber in to objective out,
  grating adds no appreciable loss), period 223 nm, duty cycle about 0.5, grating length 4 mm, grating etch 150 nm,
  ridge etch 800 nm (SEM-labelled, measured), ridge width 4 um (SEM label, derived), Si 3 um, BOX 1 um.
- Not entered: TE-TM peak separation 0.40 nm (theory 0.35 nm; pd_wavelength_shift_nm is wdm-only), Fresnel loss
  2.9 / 3.5 dB (calculated), "remaining 10 dB" (attributed mostly to propagation, no length split), leaky-mode dips
  at 1510 / 1525 / 1537 nm (no parameter), 15 GHz FWHM (same quantity as the 0.12 nm row; bw_fwhm_ghz is wdm-only).
- Orgs: fab `org_mit` (borderline, see judgment call). No facility. Wafer supplier Canon (ELTRAN) in notes. No
  missing orgs.
- Judgment calls: (a) fab MIT from "the lithographic sequence we implemented" plus the step-by-step process, authors
  at MIT Lincoln Laboratory and MIT EECS (sub-units of one parent, D154); the MIT NanoStructures Laboratory is
  named only in a biography, not as the place of fabrication, so no facility. (b) Platform soi_rib (3 um Si, 800 nm
  ridge etch leaves a 2.2 um slab; biberman2012 precedent). (c) Insertion loss wavelength not stated: 1543 nm
  inferred. (d) Reflectivity basis measured: the paper prints it as observed, though it comes from the transmission
  dip; kappa derived (model extraction).

## Registry gaps (summary)

| Skipped value | Locator | Proposed definition |
|---|---|---|
| g/2pi about 5-15 kHz (soltani2017) | p.4-5 Figs. 5-6 | `eo_coupling_rate_khz` (modulator): single-photon electro-optic coupling rate g/2pi of a cavity EO transducer, simulated or measured |
| photorefractive relaxation 15.7 Hz; time constants 50 ms / 0.59 s / 2.38 s (sun2017c) | p.8, p.10 Fig. 8 | `photorefractive_relaxation_time_ms` (resonator, modulator): relaxation time of a photorefractive resonance shift, method in condition |
| TE-TM Bragg peak separation 0.40 nm (murphy2001) | p.4 | widen `pd_wavelength_shift_nm` to reflector |
| AlGaN-on-AlN platform (soltani2016) | p.4-7 | platform enum value for III-nitride waveguides (e.g. `iii_nitride`) |
