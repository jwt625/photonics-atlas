# lit_494 batch report

Papers: lit:fukui2021, lit:loi2018, lit:sure2003, lit:shang2021a. verified_on 2026-12-07. Totals: 19 components,
117 metric rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_494 --dry-run`: 0 errors
(the 3 duplicate warnings belong to merged rows of other papers).

Page-1 titles match the source rows for all four (fukui2021 "Non-redundant optical phased array", arXiv 2108.09665
v1 of the Optica 2021 paper; loi2018 "Thermal Analysis of InP Lasers Transfer Printed to Silicon Photonics
Substrates", JLT 36(24) 2018; sure2003 "Fabrication and characterization of three-dimensional silicon tapers", OE
11(26) 2003; shang2021a "High-temperature reliable quantum-dot lasers on Si with misfit and threading dislocation
filters", Optica 8(5) 2021). No correction / erratum. Figure readings were taken from 300 dpi re-renders of the PDF
pages in the scratch folder (sure2003 Fig. 9, shang2021a Fig. 3).

## lit:fukui2021 (1 component / 10 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_fukui2021_opa_costas_127 | free_space_emitter.other | beam FWHM 0.0428 deg at (0, 0) (measured); FWHM 0.0340-0.0514 deg over 9 steering points (measured, Fig. 10 caption); SLSR 6.3 dB (measured) and 12.3 dB (theory, simulated); FOV 5.92 deg per axis (simulated: computed from the 15 um Costas unit spacing); 127 channels; 10 um grating emitter; 4 x 4 mm footprint (derived from Fig. 7(a) labels); 220 nm Si, 2 um BOX |

Preprint kept with a note in the component notes (arXiv v1 of the listed Optica paper; journal text not read).
`garbled_text_layer` covers pages 3-4 (theory only); every value comes from the clean experimental section (p.9,
p.11, p.12) and was checked on the page renders.

Not entered:
- Number of resolvable points (FOV/FWHM)^2 about 19,100 (p.12): no registry parameter (gap below).
- Theory / simulation of other arrays (1D N = 14 Golomb ruler vs uniform: 161 vs 16 points; 2D N = 36 Costas vs
  uniform: 2,063 vs 56 points; Fig. 6 scaling and SLSR > 10 dB near N = 80): not this device.
- TiN thermo-optic phase shifter (220 um long), 7-stage 1x2 MMI tree, grating emitter: no performance values, so no
  separate rows (phase-shifter length kept in core_material).
- Costas unit spacing 15 um: not a channel pitch (sparse placement on the grid); kept in the FOV condition.
- Steering positions of Fig. 10 / Fig. 11 sweep extent: the measured sweep end points are not printed; the FOV row
  stays the computed value with a note that steering across the full range was shown.

Judgment calls:
- Class `free_space_emitter.other` (OPA), platform `soi` (220 nm Si / 2 um BOX printed).
- FOV basis `simulated`: printed as "derived" from the design spacing (a calculation), not measured.
- Far field observed through a 4-f + 2-f relay (Fourier-plane imaging of the chip's own far field): the beam FWHM is
  kept as a chip value (no beam-forming lens in the path, unlike the off-chip-lens case where divergence was dropped).

Fab / facility: fab empty ("we fabricated ... using an 8-inch SOI multi-project wafer foundry service", p.9, no
foundry named); process_name kept as printed (existing "MPW foundry service, 8-inch SOI" precedent). No facility.
All authors at The University of Tokyo (org_the_university_of_tokyo exists); no missing orgs.

## lit:loi2018 (12 components / 45 metrics)

One row per integration configuration (the thermal impedance is a property of the laser-plus-substrate stack). Nine
built configurations from Table I (laser.other for the laser on its native InP chip, laser.heterogeneous for the eight
printed ones) and three model-only configurations from Table III (`row_kind design`). Platform `inp` (laser guides
in InP; existing loi2019 printed-laser precedent).

| component | Z_EXP (Table I, derived) | Zt (Table III, simulated) | other |
|---|---|---|---|
| cmp_lit_loi2018_fp_laser_on_inp | 57 | 60.5 | Ith 16 mA (p.2, Fig. 2(a)); T0 ~67 K (pulsed 20-90 C, measured fit); emission-peak drift ~650 pm/K (derived from 0.65 nm/C) |
| cmp_lit_loi2018_utp_bare_si | 38 | 38.0 | |
| cmp_lit_loi2018_utp_tiau_si | 37 | 37.5 | Ith ~16 mA, > 20 mW at 200 mA, Rs 8 ohm (Fig. 5 caption) |
| cmp_lit_loi2018_utp_sio2_50nm_si | 43 | 42.7 | |
| cmp_lit_loi2018_utp_sio2_1um_si | 79 | 82.7 | |
| cmp_lit_loi2018_utp_soi_top | 94 | 104.8 | |
| cmp_lit_loi2018_utp_bcb_50nm_si | 56 | 54.0 | |
| cmp_lit_loi2018_utp_bcb_1p2um_si | 206 | 205.7 | |
| cmp_lit_loi2018_utp_bcb_60nm_aln | 52 | 52.4 | |
| cmp_lit_loi2018_fp_laser_inp_no_inalas_design | | 57.3 | design |
| cmp_lit_loi2018_utp_aln_direct_design | | 32.9 | design (ideal adhesive-free AlN) |
| cmp_lit_loi2018_utp_soi_substrate_design | | 40.1 | design (printed on the SOI handle) |

Every built row also carries cavity length 500 um and ridge 2.5 um (design_target, p.2).

Not entered:
- Free spectral range 0.66 nm and dlambda/dT 0.102 +/- 0.004 nm/K: printed for the lasers in general (no single
  configuration); in component notes.
- "Up to 20 mW at 200 mA depending on the substrate" (p.2): not tied to one configuration (the Ti/Au row carries the
  Fig. 5 "> 20 mW" for that device).
- Fig. 6 / Fig. 7 parametric simulations (Zt versus substrate / layer / n-InP thickness, cavity length, coupon
  width) and the 1 mm device 18.6 K/W (p.5): the sentence does not name the substrate; only the Fig. 7(a) curve
  values suggest AlN, so not entered. Active-region conductivity effect +0.5 K/W: a model sensitivity, not a device
  value.
- Transfer-print yield > 90 % (pick-up and print): no parameter.
- Table II thermal conductivities: model inputs (some cited), not component values.

Judgment calls:
- Z_EXP basis `derived` (ratio of the CW dlambda/dP and pulsed dlambda/dT measurements, Eq. 2; same convention as
  the merged sysak2007 / fang2008a / marinins2022 rows). Table I prints +/- values without stating their basis; kept
  in notes.
- Native-chip laser as `laser.other` (FP laser on InP, not printed); printed rows `laser.heterogeneous` even when the
  target is a bare Si / AlN substrate rather than a PIC (subtype definition covers transfer-printed lasers).
- The emission-peak drift (0.65 nm/C, gain-peak shift of the on-chip laser) entered as thermal_drift_pm_per_k with
  the condition saying it is the peak, not a mode.

Fab / facility: fab empty on all rows (growth, coupon fabrication and printing in passive voice; authors at Tyndall
National Institute and X-Celeprint, two orgs; both exist in the registry: org_tyndall_national_institute,
org_x_celeprint). No facility statement. No missing orgs.

## lit:sure2003 (3 components / 18 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_sure2003_vtaper_h0p25um | fiber_chip_coupler.edge | relative efficiency ~47 % (fig), simulated ~82 % (fig); taper 600 um; central height 250 nm; width ~15 um; BOX 1 um |
| cmp_lit_sure2003_vtaper_h0p5um | fiber_chip_coupler.edge | ~59 % (fig), simulated ~87 % (fig); geometry as above with 500 nm |
| cmp_lit_sure2003_vtaper_h2um | fiber_chip_coupler.edge | ~76 % (fig), simulated ~92 % (fig); geometry as above with 2000 nm |

Not entered:
- Text range "45-60 %" measured (p.6): conflicts with the Fig. 9 point of the 2 um design (~76 %); the per-design
  figure values are entered and the conflict is in the 2 um row notes.
- Central-waveguide surface roughness 10 nm RMS (p.6): `surface_roughness_rms_nm` is not allowed for
  fiber_chip_coupler (gap below); in component notes.
- Fig. 3 BPM sweep (efficiency versus taper length for h2 = 250 / 1000 nm, total and fundamental-mode power): a design
  sweep; the 1000 nm design was not fabricated. Design text "> 82 %" for 600 um tapers matches the 0.25 um simulated
  point.
- Height repeatability +/- 0.2 um: no parameter (in the condition of core_thickness_nm).
- Facet height 10 um (SOI device layer): no separate parameter; in core_material.
- Mask OD calibration, resist process parameters (Fig. 4): process, not component values.

Judgment calls:
- Class `fiber_chip_coupler.edge` (vertical spot-size converter tapers for fiber / free-space coupling; measured with
  a free-space 10X objective input, stated in the condition). One row per central-waveguide height (three sibling
  designs).
- Scope `device_total` with includes = both tapers plus the central waveguide and excludes = the facet coupling and
  propagation normalized out by the concurrently fabricated straight 10 um waveguide (method `reference_structure`).
  The value is not split per taper (no halving: the paper does not do it, and the central-waveguide scattering is in
  the path).
- Width 15 um entered as `derived` (um -> nm) with a note that it was stated for the resist structures (Fig. 5).
- Simulated values read off Fig. 9 stay `simulated` with a reading note.

Fab / facility: fab org_university_of_delaware on all three rows (first-person mask writing, lithography, etch and
dicing / polishing, p.3-5; all authors at the University of Delaware ECE department). No facility statement. No
missing orgs.

## lit:shang2021a (3 components / 44 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_shang2021a_qd_fp_sample_a | laser.other | Ith at ridge 2 / 2.5 / 3 / 4 / 5 um: 19.0 / 19.0 / 21.4 / 26.0 / 30.0 mA (fig); slope 0.076 / 0.092 / 0.105 / 0.118 / 0.112 W/A (fig); T0 88 K (Fig. 3(c) label); L 1500 um; ridge 2-5 um |
| cmp_lit_shang2021a_qd_fp_sample_b | laser.other | Ith 14.0 / 14.0 / 16.0 / 20.0 / 24.0 mA; slope 0.116 / 0.125 / 0.131 / 0.147 / 0.144 W/A; T0 138 K (label) |
| cmp_lit_shang2021a_qd_fp_sample_c | laser.other | Ith 10.5 / 11.0 / 13.0 / 16.0 / 19.5 mA; slope 0.123 / 0.135 / 0.150 / (0.158 printed) / 0.151 W/A; T0 167 K (30-60 C, text); Jth 266 A/cm2; WPE 12.6 % double-sided; 65 mW single-side max; max CW temperature >= 108 C (381.15 K, derived); emission drift ~450 pm/K (derived, 27 nm over 20-80 C) |

Platform `iii_v_on_si_epi`, class `laser.other` (same as the merged monolithic QD FP laser rows, e.g. shang2022).

Not entered:
- Extrapolated 80 C lifetimes (22 years sample C median, ~11 years sample B; sample A median failed within 600 h),
  aging curves Fig. 5 / Fig. 6, hero-device threshold and I(10 mW) at 80 C (Fig. 5(d), W/L 3/1500 um, HR-coated):
  lifetime has no registry parameter, and the HR-coated aging devices differ from the as-cleaved rows.
- HR coatings 60 % front / 99 % rear (p.4): applied only to the aging bars (not the as-cleaved rows); not entered to
  avoid mixing configurations on one row (coordinator may add an aging-device row per sample if wanted).
- Net modal gain / transparency current density (Fig. 4): no registry parameter.
- T0 = infinity labels (threshold flat between about 20 and 35 C for samples B and C): not a finite value; in notes.
- Threading dislocation densities, PL intensity +60 %, QD areal density 6e10 cm-2: material properties.
- Fig. 2(f) lasing wavelengths (about 1300-1330 nm): only the redshift is entered; no wavelength value printed.

Judgment calls:
- One component row per epitaxial design (sample A / B / C) with the Fig. 3 ridge-width series (best as-cleaved
  device of each width, 2-5 um) carried in the metric conditions instead of 15 sibling rows: the paper's design
  variable is the epitaxial stack, Fig. 3 plots best devices per width, and the T0 / Jth / slope text values are not
  tied to one width. A strict one-row-per-ridge-width split is possible from the conditions if the coordinator
  prefers it.
- Figure-printed T0 labels (88 / 138 K) entered as `measured` (printed labels, not plot readings); sample A / B fit
  ranges not printed (noted).
- Sample C slope 0.158 W/A: entered once as the printed text value (Fig. 3(b) puts it at the 4 um ridge); the 4 um
  figure point is not duplicated.
- Emission redshift 27 nm (20-80 C) placed on sample C from the paragraph context (the Fig. 2(f) caption does not
  restate the sample; Fig. 2(d) / (e) are the sample C W/L 5/1500 um device).
- Output power 65 mW and WPE 12.6 % entered as printed; the Fig. 2(d) curve visually peaks a little above 60 mW
  (noted). Ref plane unspecified (collection not described).

Fab / facility: fab empty (passive fabrication; authors at UCSB (two departments), Intel and Stanford; the
acknowledgment thanks named people for fabrication assistance with no org). No facility (SUNY / SUNY Polytechnic
Institute appear as a funding acknowledgment only). No missing orgs.

## Registry gaps (skipped value, locator, proposed definition)

- `resolvable_points` (count, free_space_emitter): fukui2021 about 19,100, p.12 ("(FOV/FWHM)^2"). Proposed: number
  of resolvable beam spots of a beam-steering emitter, FOV over beam width (1D) or its square / area ratio (2D), as
  defined by the paper (definition in condition).
- `surface_roughness_rms_nm` widened to fiber_chip_coupler: sure2003 10 nm RMS on the central waveguides of the
  vertical tapers, p.6.
- Laser lifetime / MTTF (`lifetime_hours` or `mttf_years`): shang2021a 22 years (sample C median) and ~11 years
  (sample B), p.5 Fig. 6 (extrapolated time to double the initial threshold at 80 C). Earlier rulings rejected
  lifetime; listed only as a confirmed skipped value.
- Laser transparency current density (A/cm2) and modal gain coefficient: shang2021a Fig. 4 (curves only, no printed
  values; low priority).
