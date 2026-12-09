# lit_523 batch report

Papers: lit:piazza2006, lit:guzzon2011, lit:ding2011a, lit:reimer2016, lit:feng2010a. verified_on 2026-12-08.
Totals: 10 components, 75 metric rows, 20 attribute rows (modulator rows of feng2010a).
`merge_component_staging.py data/_staging/components/lit_523 --dry-run`: 0 errors (+10 components, +75 metrics,
+20 attributes; the 5 warnings belong to merged rows of other papers).

Page-1 titles match the source rows. piazza2006 is the IEEE copy (institutional stamp line ignored). guzzon2011,
ding2011a and feng2010a are the Optics Express PDFs (clean text layers; equations garbled, values checked on the page
renders). reimer2016 is the accepted author manuscript of the listed Science article (manuscript title
"Generation of multi-photon entangled quantum states via integrated frequency combs", same work); supplementary materials are not part of the cached file;
locators are manuscript pages. No correction or erratum. No existing component rows for these papers.

## lit:piazza2006 (0 components / 0 metrics)

AlN contour-mode RF MEMS resonators (19-656 MHz, Q up to 4300, motional resistance 50-700 ohm, TCF about -25 ppm/C).
No photonic component; laser interferometry appears only in a reference title (p.13, ref. [30]). Nothing entered
(out of scope: not an integrated photonic or fiber-coupled passive part).

## lit:guzzon2011 (4 components / 20 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_guzzon2011_coupled_ring_unit_cell | wdm.mrr (inp) | third-order bandwidths 7.06 / 5.50 / 3.90 GHz (bw_3db_ghz, level not stated) and extinction 30 / 35 / 40 dB at inter-ring coupling 25.5 / 15.6 / 8.41 %; 0 dB fiber-to-fiber IL (SOA-compensated); MZI zero extinction ~20 dB (best); FSR 26.5 GHz / 0.212 nm (author_estimate, design statement); ring length 3000 um |
| cmp_lit_guzzon2011_mzi_tunable_coupler | splitter.other | total IL < 1.5 dB as excess_loss_db per_component; 300 um PM per arm |
| cmp_lit_guzzon2011_mmi_2x2 | splitter.mmi | second-order mode excess loss ~5 dB (author_estimate, "estimated"); MMI length 100 um; port width 1.8 um |
| cmp_lit_guzzon2011_soa_400um | amplifier.soa | gain ~1.3 dB at 16.5 mA; 10 dB maximum available (both author_estimate, method not stated); length 400 um; ridge 2.8 um |

Fab empty: "The fabrication of the filters was performed with a simple 4 mask-layer process" (p.9) names no org; the
first-person etch statement (p.8) refers to the authors' earlier recipe paper (ref. [21]). Facility
`org_ucsb_nanofabrication_facility` on all rows: "a portion of this work was completed in the UCSB nanofabrication
facility" (p.11; koscica2025 / skipper2025 precedent). No missing orgs.

Not entered:
- Inter-ring power coupling 25.5 / 15.6 / 8.41 % (p.10 Fig. 7, p.11): kept in conditions; `power_coupling_pct` is
  defined as bus-to-resonator (registry gap below).
- Second-order filter tuning across 30 GHz / more than one FSR (p.11, Fig. 8): no frequency tuning-range parameter for wdm.
- Unit-cell throughput gain ~3 dB in the Fig. 8 test (p.10): a gain, not a loss.
- Chip power ~200 mW in the 3.90 GHz setting (p.11): no `power_consumption_w` for wdm.
- Phase-modulator currents (Fig. 8(b), up to about 11 mA): no current-tuning parameter for wdm.
- Passive loss ~1 dB/mm and SOA gain 26 dB/mm (p.8, ref. [19], authors' earlier work); cross-coupling < 20 dB (p.7,
  ref. [16]); FBG 0.3 nm / 30 dB (setup).
- Facet flare 2.8 -> 5.0 um, 7 deg angle (p.8): geometry only, no facet loss printed.
- Theory figures (Fig. 3 pole values) and intrinsic pole values 0.65 / 0.84 (condition text only).

## lit:ding2011a (2 components / 22 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_ding2011a_mrr_mzi_filter | wdm.mrr (soi_strip, TM) | ER 30 dB, 1-dB BW 0.52 nm, 10-dB BW 1.2 nm, IL 15 dB (scope unspecified) at PMZI 11.6 mW; 3-dB BW tuning 0.46-0.88 nm (range); ER ~30 dB over that tuning; centre tuning 4 nm (1550-1554, derived); heater 100 nm Ti, BCB 0.55 um (derived), BOX 3 um, Si 250 nm |
| cmp_lit_ding2011a_mrr_r10 | resonator.ring (soi_strip, TM) | fitted power coupling 5.5 % (measured); 120 dB/cm from fitted a = 0.92 (derived, ring_extraction); 3.1 dB/cm scattering estimate (author_estimate, assumed roughness); design coupling 5.2 % and BW0 0.32 nm (simulated); R 10 um; width 430 design / 435 SEM; gap 410 design / 402 SEM; Si 250 nm |

Fab empty: passive "The device is fabricated on a SOI wafer" (p.6), authors at HUST and DTU; no facility (probe-station
thanks only). No missing orgs.

Not entered:
- Shape factor 0.43 (p.7) and 0.33-0.5 during wavelength tuning (p.9): no registry parameter (gap below).
- Table 1 "This work" ER 30 dB / SF 0.55 (p.5): comparison table; SF 0.55 matches the simulated Fig. 3 maximum, not the
  measured 0.43.
- Fig. 3 simulated curves (normalized bandwidth, IL vs offset): normalized model results.
- PMZI 11.6 mW: operating point that sets a pi phase difference (initial arm imbalance unknown); kept as a condition,
  not a P_pi row. MRR heater powers likewise conditions.
- ~3.6 dB off-resonance through level attributed to the 3 dB splitter (p.7): splitter type and own loss not isolated.
- Design goal 0.32-0.8 nm bandwidth range (p.5-6): target, not a result.

## lit:reimer2016 (1 component / 3 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_reimer2016_glass_ring_200ghz | resonator.ring (glass) | Q ~240,000 (q_loaded), linewidth 803 MHz, FSR 200 GHz (measured, p.2; C band inferred for Q / linewidth) |

Fab empty: no fabrication statement in the manuscript ("details on device fabrication ... are presented in (21)" =
the supplementary materials, not cached). No facility. No missing orgs. The material is printed only as "CMOS
compatible high refractive index glass"; core_material keeps that wording (no product name inferred).

Not entered:
- Photon-pair source metrics (no registry parameter; deferral of photon-pair metrics stands): 0.02-0.04 pairs per
  pulse (p.2), 302 kHz pair rate per channel / 0.018 pairs per double pulse (p.3), raw visibility > 0.824 and corrected
  > 93.2 % (p.3), four-photon visibility 89 % and 0.17 Hz quadruple rate / 135 kHz generation rate (p.4), fidelities
  96 % / 64 % / 87 % after 40 km (p.4-5).
- Photon comb over 1470-1620 nm (p.2): resonator has no comb-span parameter; the span may be the measured window.
- 14.75 dB system and detection loss, pump 16.8 MHz / 570 ps / 0.6 and 1.5 mW (setup).

## lit:feng2010a (3 components / 30 metrics / 20 attributes)

| component | class | metrics |
|---|---|---|
| cmp_lit_feng2010a_mod_mzm_1mm | modulator.mzm (soi_rib) | VpiL 1.4 V cm at -6 V (measured, printed); bw3db 12 GHz (eo_s21); on-chip excess IL ~2.5 dB (reference_structure); phase-shifter loss ~19 dB/cm (author_estimate); static ER 6 dB at -8 V and > 4 dB at -6 V (author_estimate); 12.5 Gb/s eye, eye ER > 7 dB at 1550 nm, drive ~6 Vpp; length 1000 um; cross-section (width 500, Si 250, etch 200 derived; slab ~50, BOX 3 design) |
| cmp_lit_feng2010a_mod_mzm_5mm | modulator.mzm | Vpi 2.6 V (dc), VpiL 1.3 V cm; length 5000 um; cross-section |
| cmp_lit_feng2010a_mod_mzm_0p25mm | modulator.mzm | bw3db 30 GHz (eo_s21); length 250 um; cross-section |

Attributes on all three: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration monolithic,
vpi_convention per_arm_phase_shifter, electrode_metal Ti/Al, substrate; modulation_format and driver on the 1 mm row.
electrode_type, drive and temperature_class not stated, not entered.

Fab `org_kotura` (borderline): the acknowledgment thanks three Kotura Inc. staff "for their work in fabricating of the
device" (p.6), same pattern as the merged dong2010a rows; siblings "fabricated at the same time" (p.4). No process name.
No facility. No missing orgs.

Not entered:
- Phase shift 0.42 pi at -6 V, 0.5 pi at -8 V (p.5, Fig. 2(b)): `phase_shift_pi` is phase_shifter-only (gap below);
  kept in conditions / notes.
- ~0.6 dB for the MMI splitter plus combiner (p.4): two components together, breakdown of unstated origin.
- Simulated 0.5 V cm for an optimized overlap (p.5): projection for a hypothetical design.
- Comparison values of refs. [19], [22] (0.1 pi, 2 V cm, > 60 dB/cm; p.5): cited.
- Doping levels and the ~100 nm junction offset (simulation optimum): no parameter (core_material text).

## Judgment calls for the auditor

1. piazza2006 out of scope (RF MEMS, no optics): empty.
2. guzzon2011 unit cell as one `wdm.mrr` row covering third-order, second-order and MZI-zero configurations (vs
   `resonator.coupled_rings` or `wdm.other`; hosseinnia2026 coupled-ring bandpass precedent). Unqualified bandwidths as
   `bw_3db_ghz` with "width level not stated" (barwicz2006a precedent).
3. guzzon2011 "zero optical insertion loss through the chip" entered as 0 dB `fiber_to_fiber` measured with the input /
   output SOA gain in `includes`.
4. guzzon2011 "Total tunable coupler insertion loss ... < 1.5 dB" as `excess_loss_db` per_component (2x2 total loss).
5. guzzon2011 SOA gains (1.3 dB at 16.5 mA; 10 dB max) `author_estimate` because no gain measurement is described; MMI
   second-order-mode ~5 dB on a separate `splitter.mmi` row with `mode` set.
6. guzzon2011 FSR 26.5 GHz / 0.212 nm both entered as `author_estimate` design statements (one quantity, both printed).
7. ding2011a ring characterized inside the filter as its own `resonator.ring` row (same physical ring in two classes);
   120 dB/cm `derived` from the fitted a; the 3.1 dB/cm scattering estimate `author_estimate` (model with an assumed,
   cited roughness) rather than `simulated`.
8. ding2011a 15 dB IL scope `unspecified` (Fig. 6(b) normalization not stated); 3-dB tuning range uses the text's
   "3 dB bandwidth" although Fig. 7(b) is labelled FWHM.
9. reimer2016 Q / linewidth / FSR `measured` although their figure (Supp. Fig. S1) is not in the cached manuscript;
   platform `glass` (ferrera2021 precedent).
10. feng2010a VpiL 1.4 V cm `measured` as a printed own result, although the 1 mm device reaches only 0.42 pi (linear
    scaling of the phase efficiency, not a reached pi shift); the 5 mm device reaches pi at 2.6 V.
11. feng2010a static ER 6 dB / > 4 dB `author_estimate` ("can provide"; the quadrature formula for 0.5 pi would give
    about 7.7 dB, so the paper's conversion is not reproducible); conclusion says "> 6dB with reverse bias of 8Vpp".
12. feng2010a eye bias "3V DC" kept in the condition text, not `bias_v` (polarity not printed); bandwidth rows have no
    bias (not stated). Abstract "more than 12GHz" vs body "12GHz": entered 12 without qualifier, noted.
13. feng2010a cross-section repeated on the three sibling rows (stated for "the device reported here", same run).

## Registry gaps

- `shape_factor` (wdm): ratio of the 1-dB to the 10-dB bandwidth as defined by the paper. ding2011a 0.43 (p.7 Sec.
  4.1), 0.33-0.5 during tuning (p.9 Sec. 4.3).
- Inter-ring (ring-to-ring) power coupling, e.g. widen `power_coupling_pct` to "bus-to-ring or ring-to-ring (which in
  condition)". guzzon2011 25.5 / 15.6 / 8.41 % (p.10 Fig. 7, p.11).
- `power_consumption_w` for wdm (active filters). guzzon2011 ~0.2 W chip in the 3.90 GHz setting (p.11).
- Frequency tuning range for wdm (`tuning_range_ghz`). guzzon2011 30 GHz (p.11, Fig. 8).
- `phase_shift_pi` for modulator (phase reached at a stated bias). feng2010a 0.42 pi at -6 V, 0.5 pi at -8 V (p.5).
- Photon-pair source metrics (pair rate, pairs per pulse, visibility, fidelity) and `comb_span_nm` for resonator:
  reimer2016 (p.2-5), values listed above.
