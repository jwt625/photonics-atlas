# Batch lit_421: distill report

Date: 2026-12-04. Papers: lit:yoo1996, lit:liang2022a, lit:espinola2004, lit:lin2016a. Each cached text matches its
source row (page-1 title checked). None is flagged `garbled_text_layer` or `low_text`; figure values were read from the
page renders (liang2022a Figs. 1, 3, 4 also from a 300 dpi render of source.pdf). No correction / erratum, no wrong
paper. No modulator rows (no `component_attributes.csv`).

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_421 --dry-run` ->
+8 components, +49 metrics, +0 attributes, 0 errors (the 3 warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| yoo1996 | 0 | 0 |
| liang2022a | 3 | 22 |
| espinola2004 | 2 | 14 |
| lin2016a | 3 (design) | 13 |
| total | 8 | 49 |

## yoo1996 (JLT 1996, invited review of wavelength-conversion technologies)

0 rows. Every device value is cited: SOA cross-gain / cross-phase / FWM results with "courtesy of [10], [11], [43],
[53]" figures (Figs. 4, 5, 8), LiNbO3 DFG 41 %/W-cm2 (refs. [54], [55]). The AlGaAs quasi-phase-matched DFG results
(-17 dB conversion efficiency, > 90 nm conversion bandwidth, < 0.4 dB polarization deviation, Fig. 9 spectra and Fig. 10
eight-channel conversion) are the author's own earlier work (refs. [56]-[59], all S. J. B. Yoo et al.; the paragraph
introduces them with "has been demonstrated [56], [58]" and Fig. 10 cites [59]): not entered (rule 3, D259 / D408 /
D780). Fig. 9 carries no citation in its caption; it illustrates the same demonstration (judgment call J1).

## liang2022a (Nanophotonics 2022, arXiv v1 text; Er:TFLN amplifier with Ta2O5 cladding)

Components:
- `er_lnoi_ta2o5_clad_amp_10cm` (amplifier.rare_earth, lnoi_strip): internal net gain > 20 dB at 1532 nm, 55 mW on-chip
  pump (best, author_estimate); net-gain span >= 40 nm (1525-1565 nm, author_estimate); length ~10 cm; top / bottom
  width 2 / 6 um; 600 nm film; 2 um BOX; ~1 um Ta2O5; simulated LN-core confinement 67 % (1532 nm) / 86 % (976 nm).
- `er_lnoi_air_clad_amp_10cm` (amplifier.rare_earth, lnoi_strip): gain about 14.4 dB read off Fig. 3 (author_estimate,
  +/- 0.3 dB); same geometry rows; confinement 91 % / 97 %.
- `er_lnoi_wgm_cavity` (resonator.disk, test structure, platform empty): Q_i ~4e5 (author_estimate, coupling regime not
  stated), n_g 2.2 (derived from the measured FSR), 0.98 dB/cm (author_estimate, ring_extraction), 600 nm film.

Basis: every gain value subtracts alpha L with alpha from the microcavity Q_i (regime unstated), the assumption that Er
absorption dominates, and (Ta2O5 row) a scaling by simulated confinement factors to 0.72 dB/cm; all on-chip powers rest
on an "estimated ~10 dB per facet" coupling: gains are author_estimate (D462 / D514 analogue).

Not entered: 0.72 dB/cm Ta2O5-clad loss (model scaling of the cavity value, in notes); passive scattering < 0.1 dB/cm
(cited ref. [25]); ~10 dB per facet lensed-fiber coupling (one setup estimate for both amplifiers, origin not stated,
D159 / D254 risk; notes only, J2); Fig. 4 gain vs signal power (no saturation power defined or printed) and the eight
inset gains vs wavelength (figure-only, about +/- 1 dB reading; J3); Fig. 5 simulated gain maps (model with bulk Er:LN
spectroscopic inputs from refs. [27]-[30]); Er concentration ~1.9e20 cm-3 and LN / Ta2O5 indices (no amplifier
parameter; core_material / cladding text). Text error: the microcavity curve is called the inset of Fig. 4 (p.5); it is
the Fig. 3 inset (caption) - noted on the cavity row.

Fab / facility: fab empty on all rows. First-person own-process statement ("fabricated using the PLACE technique ...
details can be found in our previous works", p.3), but authors split between East China Normal University and SIOM
(p.1): no unambiguous own org (D154 / D80b). No facility; acknowledgment thanks two individuals. process_name "PLACE
(photolithography assisted chemo-mechanical etching)" as printed (bao2024 precedent). No missing org.

## espinola2004 (Opt. Express 2004, SOI wire Raman amplifier)

Components:
- `si_wire_raman_amp_4p2mm` (amplifier.other, soi_strip): on-off gain ~0.7 dB at ~29 mW pump (best, measured) and
  0.4 dB at 20.5 mW (measured), TE, counter-propagating 1435 nm pump; length 4.2 mm; 445 x 220 nm; 1 um BOX; sidewall
  ~90 deg (measured, method not stated); A_eff 0.059 um2 (author_estimate, model input).
- `polymer_ssc` (fiber_chip_coupler.edge, polymer): ~1.5-2 dB per coupler (range, measured, method unspecified, 1550 nm
  inferred); tip 75 nm; polymer 3 x 2 um; 200 um long; 220 nm Si.

Not entered: FOM 57.47 dB/cm/W and slope 0.029 dB/mW (registry gap G1); g_R 29 +/- 4 cm/GW (gap G2); Raman linewidth
~1 nm (width definition not stated); 0.77 ns calculated carrier-lifetime bound; roughness "5 nm" (statistic not stated);
3.6 +/- 0.1 dB/cm cutback loss (sentence cites ref. [2], the co-authors' Vlasov / McNab loss paper on the same IBM
waveguides; treated as cited, J4) - with it out, no waveguide_platform row (geometry only); 0.098 um2 cross-section
(geometric product); predicted 15.6 THz Raman shift (cited ref. [6]); polymer index ~1.58 (origin not stated; in
core_material).

Fab / facility: `org_ibm_watson` on both rows: "etched in a standard 200 mm CMOS line at IBM Watson Research Center"
(p.2 Sec. 2; mcnab2003 precedent). The polymer step site is not named separately (J5). SOITEC Unibond wafers in notes.
No facility. No missing org.

## lin2016a (Optica 2016, topology-optimized SHG microcavities; design only)

Components (row_kind design, no fab): `algaas_micropost_design` (algaas), `gaas_grating_sio2_design` (gaas),
`ln_grating_air_design` (other). Metrics: radiative Q (q_intrinsic, simulated by 3D FDTD, absorption ignored) of the
fundamental and SH modes from Table 1 (1.4e5 / 1.3e5; 5.2e4 / 7100; 6700 / 2400); fundamental design wavelength
1500 / 1800 / 800 nm (center_wavelength_nm, simulated). Micropost only: normalized efficiency 2.7e4 /W (critically
coupled) and 16 /W (Q1 = 5000, Q2 = 1000) entered as 2.7e6 and 1600 %/W; depleted-regime maximum efficiency 25 % at
P1crit ~0.15 mW and 96 % at ~0.96 W (power_conversion_efficiency_pct). All simulated.

Not entered: (Q1, Q2) = (5000, 1000) in Table 1 (assumed operational lifetimes, not results); beta, FOM1, FOM2
(gap G3); critical power P1crit (gap G4, in conditions); "V ~ (lambda1/n)^3" (order of magnitude); dimensions printed
only in lambda1^3 units (layer structure in Supplement 1, not cached); +/- 20 nm robustness; Table 2 / Fig. 3 values of
other works (rule 3).

## Judgment calls for the auditor

- J1 yoo1996: Fig. 9 (uncited caption) treated as the author's own earlier AlGaAs DFG demonstration of refs. [56] / [58]
  (D259 / D408) -> 0 rows.
- J2 liang2022a: the "~10 dB per facet" lensed-fiber coupling not entered as a fiber_chip_coupler row (setup-level
  estimate for both amplifiers, origin not stated); alternative: one edge-coupler row, insertion_loss_db 10 approx,
  per_facet, author_estimate, band unspecified.
- J3 liang2022a: Fig. 4 inset per-wavelength gains (8 points, 1525-1565 nm) not entered; only the printed span
  (>= 40 nm) and the 1532 nm peak. Air-clad gain 14.4 dB entered from Fig. 3 as author_estimate (figure reading noted)
  rather than extracted_from_figure, because the plotted quantity itself rests on the assumed loss (bao2024 m7
  precedent).
- J4 espinola2004: 3.6 +/- 0.1 dB/cm loss ("measured using the cutback method ... [2]") treated as cited (co-authors'
  earlier paper); alternative: a waveguide_platform.straight row with prop_loss 3.6 author_estimate (D80i borderline).
- J5 espinola2004: org_ibm_watson also on the polymer SSC row (its Si taper is etched in the IBM line; polymer step site
  unstated).
- J6 espinola2004: Raman on-off gain stored in gain_db with "on-off" in condition (ahmadi2022 / boyraz2004 / chang2026
  precedent), not signal_enhancement_db; ref_plane left empty (a ratio).
- J7 lin2016a: design efficiencies kept `simulated` although they use chi2_eff ~100 pm/V from ref. [18] and assumed Q
  values (D82a; a material constant input, not a cited result); radiative Q_rad entered as q_intrinsic; LN design
  platform `other`.
- J8 liang2022a: microcavity classed resonator.disk ("whispering-gallery-mode microcavity", shape not stated) with
  platform empty; n_g 2.2 `derived` (from the measured FSR with an unstated cavity size).

## Registry gaps

- G1 Raman / nonlinear gain efficiency of an amplifier: espinola2004 FOM = G / (P L) = 57.47 dB/cm/W (p.4) and slope
  dG/dP = 0.029 dB/mW (p.4, Fig. 4). Proposed `gain_efficiency_db_per_w_cm` (amplifier: small-signal gain per pump power
  per length, definition in condition) and `gain_slope_db_per_mw` (gain per pump power). D250 earlier deferred "Raman
  efficiency".
- G2 Stimulated Raman gain coefficient g_R of the waveguide: 29 +/- 4 cm/GW (p.5, model fit). Proposed
  `raman_gain_coefficient_cm_per_gw` (amplifier, fitted / material, method in condition).
- G3 SHG nonlinear-overlap coefficient and figures of merit: lin2016a beta 0.018 / 0.020 / 0.030, FOM1 7.5e6 / 7e6 /
  8.4e5, FOM2 8.3e11 / 7.5e9 / 9.7e7 (p.3 Table 1). Proposed `nonlinear_overlap_beta` (frequency_converter,
  dimensionless, definition Eq. (3) in condition).
- G4 Critical (optimum) input power of a doubly resonant converter: lin2016a P1crit ~0.15 mW and ~0.96 W (p.4). Proposed
  `critical_pump_power_mw` (frequency_converter, input power at maximum depleted-regime efficiency).

## Missing orgs

None (org_ibm_watson, org_east_china_normal_university, org_shanghai_institute_of_optics_and_fine_mechanics exist).
