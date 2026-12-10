# lit_533 batch report

Distilled 2026-12-09. Papers: martins2022, corcoran2020, lee2016a. Totals: 8 components, 17 metrics, 0 attributes.
Validation: `merge_component_staging.py data/_staging/components/lit_533 --dry-run` -> +8 components, +17 metrics, errors 0
(the 5 warnings belong to rows that were merged earlier, not to this batch).

Page-1 title check: martins2022 = arXiv 2204.04208 v1, same title as the registry row. corcoran2020 = arXiv 2003.11893 v1
with the preprint title "Optical data transmission at 44Tb/s and 10 bits/s/Hz over the C-band with standard fibre and a
single micro-comb source" (registry: the Nature Communications title "Ultra-dense optical data transmission over standard
fibre with a single chip source"); same authors and results (44.2 Tb/s, 48.9 GHz soliton crystal): preprint title of the
same work, kept (as peng2024, mia2020). lee2016a = IEEE JSTQE 22(6) 8200209, title matches. None is a correction or another paper.
No `garbled_text_layer`; martins2022 values read from text and the Fig. S6 / S7 page renders, lee2016a Fig. 5 render.

## martins2022 (Nature Communications 2022, metasurface-enhanced LiDAR) - 4 components / 9 metrics

- `ms_1mm`, `ms_2mm`, `ms_3mm` (`micro_optics.metalens`, platform other): GaN-on-sapphire effective-index metasurface
  deflectors, one phase function, three diameters (p.7, p.21 Supp. S5). Metrics: `beam_divergence_deg` 4.5 (1 mm, measured,
  p.21 Fig. S6(d)), ~3.15 (2 mm, `extracted_from_figure` from Fig. S7(b), +/-0.05 deg), < 1.5 (3 mm, measured, p.7; the
  Fig. S7(b) point reads ~1.45 deg); `lens_radius_um` 500 / 1000 / 1500 `derived` from the printed diameters.
- `ms_nil_1cm` (`micro_optics.metalens`): cm-size nanoimprinted GaN metasurface used for the dual-zone imaging;
  `coupling_efficiency_pct` ~40 (first-order deflection efficiency) `author_estimate` (p.8 "designed a large area deflector
  that achieve ... ~40%"; no measurement described).
- Not entered and why:
  - 150 x 150 deg field of view (p.3, p.10) and the -60..+60 deg measured deflection calibration (p.15 Supp. S1, Fig. S1(c)):
    no deflection-range parameter on `micro_optics` (registry gap below); also not tied to one metasurface diameter.
  - Divergence 1.4 deg (centre) to 2.0 deg (-60 deg) and ~4x beam-waist growth (p.16 Supp. S1, Fig. S1(b)): metasurface
    diameter not stated (ambiguous sample identity), in the 1 mm row notes.
  - Deflection-module loss ~4 dB (+1.5 dB for 2D), 63 % AOD first-order efficiency, 30 % power variation over angle
    (p.17 Supp. S2): include the commercial acousto-optic deflector (bulk purchased part, setup); the AOD and the bench
    LiDAR are not rows (bulk crystal / bench-top assembly scope ruling).
  - System numbers (MHz scan rates, -3 dB cutoff ~6 / ~10 MHz, 5 cm depth resolution, frame rates, Table 1): LiDAR system
    results, no component parameter.
- Fab / facility: none entered. Small metasurfaces: "our standard GaN metasurface process" (p.26 Supp. S9) with authors at
  Universite Cote d'Azur (CRHEA, INPHYNI), NAPA-Technologies, University of Glasgow, Sant'Anna School: not one org. NIL
  metasurface: process described (p.27-28) with no org named (NAPA-Technologies may be involved but is not stated). No
  facility acknowledgment. No missing orgs to report.
- Judgment calls: (1) class `micro_optics.metalens` for standalone free-space metasurface deflectors (lai2025 precedent,
  same GaN-on-sapphire type) rather than `free_space_emitter.metasurface` (used for metasurfaces over on-chip emitters);
  in scope as lithographic flat optics (lai2025 / zhang2025g / shalaginov2021). (2) The ~40 % NIL efficiency `author_estimate`
  (wording "designed ... that achieve"; could be read as measured). (3) Wavelength 633 nm `wavelength_inferred` on all rows
  (the only laser in the paper; not restated with each value). (4) Divergence full vs half angle not stated (Fig. S7 caption:
  regression of the FWHM vs distance) - in condition.

## corcoran2020 (Nature Communications 2020, soliton crystal micro-comb transmission) - 3 components / 8 metrics

- `ring_48g9` (`resonator.ring`, platform glass): `fsr_ghz` 48.9 `author_estimate` (printed as "yielding" from the ~592 um
  radius); `q_loaded` > 1.5e6 `author_estimate` (no Q measurement shown; C band inferred); `radius_um` ~592 `design_target`.
- `soliton_crystal_comb` (`laser.comb`, same physical ring, one row per class): `comb_span_nm` > 80 measured (p.2, p.3,
  Fig. 2(b); level not stated); `pump_to_comb_efficiency_pct` 42 (whole spectrum) and 38 (80 C-band lines), measured
  ("We measured the internal conversion efficiency", p.5); `channel_spacing_ghz` 48.9 `author_estimate`. Pump 1.8 W in fibre
  at ~1550 nm, TM, 25 C in conditions.
- `fiber_array_coupler` (`fiber_chip_coupler.edge`, glass): `insertion_loss_db` ~0.5 `per_facet` measured (printed per-facet
  value with no arithmetic; C band inferred).
- Not entered and why:
  - ~0.06 dB/cm linear loss and ~233 /W/km nonlinear parameter (p.5): platform values in a sentence that cites the platform
    papers (refs. 4, 30, 31) - treated as cited (values cited from earlier work); in the ring notes.
  - Cross-section 3 x 2 um: which dimension is the width is not stated; kept in `core_material`, no width / thickness rows.
  - Comb-line power repeatability within +/-0.9 dB over 10 generations (p.3, Fig. 2(c)): no parameter (registry gap).
  - OSNR > 28 dB (p.5): after flattening (WaveShaper) and EDFA amplification, not the comb's own output.
  - 44.2 Tb/s line rate, 40.1 / 39.2 / 39.0 Tb/s, 10.4 / 10.2 / 10.1 b/s/Hz, Q2 / BER / GMI: link results with commercial
    modulators (Sumitomo, Covega; setup), aggregate over channels; `data_rate_gbps` excludes such aggregates.
  - Yield "> 90 %" for FSR and Q (p.5): no data.
  - Table 1 rows of refs. [22], [30], [27]: other works.
- Fab / facility: none. "fabricated using CMOS compatible processes [4,30,31]" (p.5) names no org; authors across Monash,
  Swinburne, RMIT, City University of Hong Kong, XIOPM (CAS), INRS. No missing orgs.
- Judgment calls: (1) FSR and line spacing `author_estimate` (cole2017 soliton-crystal precedent: printed FSR with no stated
  method); the comb spacing could arguably be `measured` (the experiments run on this grid). (2) Q > 1.5 M `author_estimate`
  (heim2026 precedent: no measurement shown). (3) The platform loss / gamma treated as cited values (the citations sit on
  "CMOS compatible processes"; a lenient reading would enter 0.06 dB/cm as `author_estimate` on a waveguide row).
  (4) Platform `glass` for the doped silica (core index 1.7) as for the merged Hydex rows (chen2006a, ferrera2021); the paper
  does not use the name Hydex.

## lee2016a (IEEE JSTQE 2016, invited, photonic packaging of the Fabulous ONU) - 1 component / 2 metrics

- `gc_1d_shunt` (`fiber_chip_coupler.grating`, soi, test_structure): `insertion_loss_db` 10.7 `fiber_to_fiber` measured
  (shunt through two 1D GCs, V-groove fibre array, same before and after flip-chip integration) and 5.4 `loopback_half`
  measured (printed "-5.4 dB", = 10.7 / 2, shunt waveguide not removed). Wavelength 1510-1520 nm `wavelength_inferred` from
  the Fig. 5 spectral peak (about 1510 nm before, 1517 nm after bonding). Polarization not stated.
- Not entered and why:
  - Section III literature values (edge couplers < 1 dB, GCs 1.6 / 1.2 / 0.6 dB, 2D GC 1.0 / 2.0 dB and 0.3 dB PDL, +/-2.5 um and
    +/-10 um tolerances, flip-chip alignment +0.5 dB): cited from refs. [20]-[37].
  - 2D grating coupler of the ONU and the travelling-wave reflective MZM: no values in this paper.
  - Copper-pillar-bump daisy chain 13.9 +/- 0.1 Ohm over 480 bumps, 33 +/- 4 mOhm per bump, CPB-layer thermal resistance
    7.9 K/W (dT 8.50 +/- 0.05 C at 1.10 W), ~36 % of the stack thermal resistance, TEC 0.50 W / CoP 2.2, settling times
    (p.3, p.5-6): electrical / thermal packaging values; no component class for electronic-photonic interconnects or TECs.
  - V-groove / fibre concentricity tolerance ~500 nm (p.5): generic fibre-array statement, no measurement.
- Fab / facility: none. The paper does not say who made the PIC or the flip-chip assembly (authors at Tyndall, CEA-Leti,
  STMicroelectronics); acknowledgment thanks technical staff only (not a facility). No missing orgs.
- Judgment call: 5.4 dB kept `measured` (the paper prints it directly as the GC insertion loss; the halving is implicit,
  "corresponding to"); a stricter reading makes it `derived`.

## Registry gaps

| Paper | Value | Locator | Proposed parameter |
|---|---|---|---|
| martins2022 | 150 x 150 deg field of view; -60..+60 deg measured deflection | p.3, p.10; p.15 Supp. S1 Fig. S1(c) | allow `steering_range_deg` on `micro_optics` (deflection range of a passive metasurface scanned by beam position; axis and span in condition) |
| corcoran2020 | comb-line power repeatability +/-0.9 dB over 10 generation instances | p.3, p.10 Fig. 2(c) | `comb_line_power_repeatability_db` on laser (max deviation of line powers between independent comb generations; number of instances in condition) |
| corcoran2020 | nonlinear parameter ~233 /W/km (cited platform value, would need a source of its own) | p.5 | `nonlinear_parameter_per_w_km` on waveguide_platform (gamma) |
| lee2016a | CPB interconnect resistance 33 mOhm / bump, CPB-layer thermal resistance 7.9 K/W | p.3, p.6 | no class: an electronic-photonic interconnect / packaging class would be needed (out of the current class tree) |

## Missing orgs

None (no fab or facility statement in any of the three papers).
