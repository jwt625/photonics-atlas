---
batch: lit_597
date: 2026-12-12
papers: lit:holzgrafe2023, lit:mashanovich2005, lit:doerr2010a, lit:luo2012
totals: 9 components, 52 metric rows, 7 attribute rows
validation: merge_component_staging.py --dry-run, 0 errors (warnings are pre-existing rows of other sources)
---

# lit_597 batch report

All four cached texts match their source rows (page-1 titles checked; mashanovich2005 prints the author name as
"Masanovic"). No text is garbled or image-only. No existing rows for these sources in `data/components/`.
`component_attributes.csv` holds the categorical facts of the one modulator row (eo_material, eo_effect, integration,
temperature_class x2, substrate, electrode_metal).

## lit:holzgrafe2023 (Optics Express 2024, TFLN EO relaxation): 3 components, 15 metrics, 7 attributes

- `cmp_lit_holzgrafe2023_mzm_cladded` (modulator.mzm, lnoi_rib): power_handling_dbm 0 gt (room-temperature EO
  response unchanged up to 0 dBm on-chip, p.7); geometry: rib width 1500 nm (derived from 1.5 um), etch 300 nm, LN
  film 600 nm, slab 300 nm (derived 600 - 300), BOX 4.7 um, buffer oxide 1.2 um (PECVD cladding under the electrodes),
  electrode gap 5.5 um, electrode width 100 um, electrode thickness 0.815 um (derived Ti 15 nm + Au 800 nm).
- `cmp_lit_holzgrafe2023_grating_coupler` (fiber_chip_coupler.grating): ~10 dB per coupler, measured (stated
  directly, no arithmetic), TE, wavelength 1550-1630 nm inferred from the setup laser.
- `cmp_lit_holzgrafe2023_rib_waveguide` (waveguide_platform.straight): ~0.3 dB/cm (p.10), width / etch / film.
- Not entered (no registry parameter; all are the paper's main results): low-frequency EO-response shape of the
  cladded device (suppression below ~100 Hz, up to 2.5 dB enhancement near fe, p.4 Fig. 2(a)); Ar-etched cladding
  window device peak 6 dB above the high-frequency response at 500 Hz (p.9, Fig. 4(b)); C3F8-etched device (Fig. 4(b),
  no number); N2- and O2-annealed uncladded devices < 0.2 dB variation above 1 Hz (p.9, Fig. 5(a)); O2-annealed aging
  after 20 days (Fig. 5(b), no number); relaxation timescale improved from 100 Hz to < 10 mHz (p.2 Sec. 1); Arrhenius
  activation energy 0.48 eV (p.6, Fig. 3(b)); cryogenic optical-power-dependent cutoff (0.1 Hz at -1 dBm, p.7,
  Fig. 3(c)); photorefractive window ~10 nm wide after 17 h at -11 dBm near 0.1 K (p.7-8, Fig. 3(d)); fitted material
  conductivities (model parameters, not device metrics). The sibling devices (Ar / C3F8 cladding windows, uncladded
  unannealed / N2 / O2 annealed) have no registry metric and are not rows (notes on the cladded row).
- Vpi: used for normalization (measured at 200 kHz, Fig. 4 caption) but no value printed. MZM extinction from the
  Fig. 3(d) linear transmission spectrum not read (minimum near zero on a linear axis; reading uncertainty unbounded).
- Judgment calls: (1) fab `org_harvard_university` borderline: first-person fabrication, six of seven authors at
  Harvard SEAS, one author (R. Shankar) at Draper only; work performed in part at Harvard CNS (facility). (2) The
  power-handling statement names only "our devices"; attached to the fully cladded MZM (the cryogenic runs it is
  compared with use that device, Fig. 3(a) inset). (3) A modulator row with only power handling plus geometry, since
  the paper's EO results have no parameter; delete it if the coordinator prefers no row without a Vpi / bandwidth /
  ER result. (4) NanoLN wafer is a supplier note (org exists as `org_jinan_jingzheng_electronics`, not set as fab).
- Registry gaps (proposals): `eo_response_flatness_db` (modulator; peak-to-peak variation of the normalized EO
  response over a stated low-frequency span, span and normalization frequency in condition): cladded 2.5 dB
  enhancement (p.4), Ar-etched 6 dB (p.9), annealed < 0.2 dB above 1 Hz (p.9). `eo_relaxation_cutoff_hz` (modulator;
  frequency below which the EO response falls by a stated level, or the relaxation corner frequency): 100 Hz cladded
  vs < 10 mHz after interventions (p.2), ~3 Hz at 0.05 K (p.6), 0.1 Hz at -1 dBm, 0.05 K (p.7).
- Missing orgs: none (Harvard, CNS, HyperLight, Draper all in the registry).

## lit:mashanovich2005 (Optics Express 2005, dual grating-assisted directional coupler): 1 component, 15 metrics

- `cmp_lit_mashanovich2005_dgadc` (fiber_chip_coupler.other, si_sin_multilayer, family row over grating periods):
  55 % best (loopback_half, reference_structure, normalized to a straight SiON reference waveguide, fiber-to-SiON
  excluded, 800 um Si waveguide included); 2.6 dB SiON-to-Si loss (printed, same quantity in dB); ~0.7 dB
  fiber-to-SiON per facet (author_estimate, origin not stated); 60 % simulated for the as-fabricated dimensions;
  ~4 nm typical bandwidth (bw_3db_nm, level not stated); peak wavelengths 1533-1585 nm over four devices
  (extracted_from_figure, Fig. 5); geometry: Si grating period 1300-1400 nm and Si3N4 grating period ~5000 nm (derived,
  unit converted), grating heights 10 / 20 nm, Si 230 nm, BOX 3 um, Si3N4 500 nm design (derived from 0.5 um), surface
  SiON thickness <= 3.8 um and width 8-9 um (SEM, measured).
- Wavelength of the 55 % / 2.6 dB rows: 1542 nm read from the Fig. 5 peak (+/- 1 nm), flagged inferred.
- Not entered: sidelobe suppression 9-15 dB typical, theory ~14 dB (p.5; `slsr_db` not allowed for
  fiber_chip_coupler); mark-to-space ratio 0.6-0.65 (p.5; mark/space vs mark/period not defined, so no fill_factor);
  93 % theoretical efficiency of the original design (cited analysis, refs. 13-14); expected 0.8 dB total and
  > 80 % per interface for a correctly fabricated device (projections); design refractive indices and SiON thicknesses
  of the original design (p.3; only the Si3N4 thickness entered as a design dimension); Fig. 5 per-curve efficiencies
  (in notes only; grating period per curve not labelled).
- Judgment calls: (1) class `fiber_chip_coupler.other` rather than `waveguide_platform.transition`: the paper presents
  it as a fiber input / output coupler (fiber butt-coupled to the SiON surface guide), although the measured 55 %
  excludes the fiber-to-SiON step; scope and excludes say so. (2) Basis `measured` for the printed per-coupler 55 %
  (loopback_half, equal-coupler assumption), as for other printed single-coupler values from a pair. (3) Fab empty:
  "our devices" with authors at Surrey, Bari and Southampton (one also Innos Ltd).
- Registry gap (proposal): allow `slsr_db` for fiber_chip_coupler (grating-assisted / resonant couplers with a
  sidelobe spectrum): 9-15 dB typical measured, ~14 dB theory (p.5, Fig. 4).
- Missing orgs: none needed (fab empty). Innos Ltd (p.1 header) is an affiliation only.

## lit:doerr2010a (ECOC 2010, monolithic Si PDM-DQPSK receiver): 4 components, 9 metrics

- `cmp_lit_doerr2010a_si_waveguide` (waveguide_platform.straight, soi): ~1 dB/cm (C band inferred from the 1545 nm
  laser), Si 220 nm, BOX 2 um.
- `cmp_lit_doerr2010a_to_phase_shifter` (phase_shifter.thermo_optic): rise and fall ~20 us (Fig. 8, definition not
  stated), heater 2.7 um above the waveguide.
- `cmp_lit_doerr2010a_ge_pd` (photodetector.ge_waveguide): net fiber-to-PD responsivity 0.0016 A/W at 1545 nm
  (ref_plane fiber; includes the 2-D GC with ~80 % of holes resolved, polarization controller, MZDI, hybrid); Ge
  thickness 800 nm.
- `cmp_lit_doerr2010a_mzdi` (wdm.other): FSR 10.7 GHz (author_estimate, design statement).
- Not entered: 2-D grating coupler (four-direction collection; only the ~5 deg fiber tilt, no performance value, so
  no row); polarization controller (endless, two sections; only tracking results, no registry metric, so no row);
  2x4 MMI hybrids and TM-cleanup directional couplers (no values); total average heater power ~200 mW during
  tracking (aggregate of all phase shifters, p.3); Ge 8 x 35 um footprint (length vs width not stated); chip size
  4.2 x 2.0 mm; 42.8 Gb/s PDM-DQPSK reception, required OSNR ~15.5 dB at BER 1e-3 (~3.9 dB from theory), BER < 2e-3
  over 27 min of tracking at ~3 mrad/s (receiver-level).
- Judgment calls: (1) fab `org_astar_ime` borderline (acknowledgment thanks two IME researchers "for discussion and
  fabrication", p.3), same treatment as the merged lit:doerr2012 rows. (2) MZDI as `wdm.other` (no interferometer /
  demodulator subtype); delete if the coordinator does not want a row whose only metric is a design FSR. (3) The
  0.0016 A/W is a PIC-level fiber-referred value, kept on the PD row with the path in condition.
- Registry gap (proposal): receiver-level sensitivity, e.g. `required_osnr_db` (OSNR at a stated BER for a stated
  format and rate) for a receiver class or photodetector: ~15.5 dB at BER 1e-3, 42.8 Gb/s PDM-DQPSK (p.2-3, Fig. 6).
- Missing orgs: none (A*STAR IME in the registry as `org_astar_ime`).

## lit:luo2012 (GFP 2012, tapered-MMI Si rib crossing): 1 component, 13 metrics

- `cmp_lit_luo2012_tapered_mmi_rib_crossing` (crossing.mmi, soi_rib): crossing loss ~0.1 dB mean over 5 reticles
  (cutback over 0 / 11 / 25 crossings at 1535 nm) plus the per-reticle range 0.096-0.131 dB (Fig. 3(c) legend);
  crosstalk > 35 dB measured bound (1520-1580 nm from the Fig. 3(b) axis); simulated < 0.2 dB and > 30 dB (TE,
  1535 nm, optimized window); geometry: bus 390 nm, top Si 300 nm, etch 220 nm, slab 80 nm, Lt 3 um, Wm 1.1 um,
  Wt 0.8-0.9 um and Lm 4.9-5.1 um (optimized window; the best measured design's values are not printed).
  `process_name` "commercial 130 nm SOI CMOS manufacturing line" (as printed, no foundry named).
- Not entered: Fig. 2 simulated sweeps (the stated window values are entered instead); back-reflection (simulated,
  no value); the grating-coupler loop spectrum (no stated value); the ~10 x 10 um footprint (stated as typical of MMI
  crossings in general, not this device); measurement polarization (not stated; only the FDTD is TE).
- Judgment calls: (1) fab empty: no foundry named; the Luxtera team is thanked for "support on Oracle's Si-photonics
  tape-out and testing" (p.3), which is not a fabrication statement (`org_luxtera` exists if the coordinator rules
  otherwise). (2) One row for the best design with the design window as geometry ranges, since the measured design's
  exact Wt / Lm are not printed.
- Missing orgs: none.

## Registry gaps (summary)

| value | locator | proposal |
|---|---|---|
| holzgrafe2023 2.5 dB / 6 dB / < 0.2 dB EO-response variation | p.4 Fig. 2(a); p.9 Fig. 4(b), Fig. 5(a) | `eo_response_flatness_db` (modulator) |
| holzgrafe2023 relaxation corner 100 Hz -> < 10 mHz; 3 Hz at 0.05 K | p.2; p.6 | `eo_relaxation_cutoff_hz` (modulator) |
| mashanovich2005 sidelobe suppression 9-15 dB | p.5, Fig. 4 | allow `slsr_db` for fiber_chip_coupler |
| doerr2010a required OSNR ~15.5 dB at BER 1e-3 | p.2-3, Fig. 6 | `required_osnr_db` (receiver / photodetector) |
