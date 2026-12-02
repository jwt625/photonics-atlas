# lit_385 batch report (2026-12-02)

Papers: lit:dong2018, lit:rahim2019, lit:jutzi2005. Totals: 39 components / 99 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_385 --dry-run` -> +39 components, +99 metrics, 0 errors
(the two warnings it prints are on merged guo2024a / ni2025b rows, not this batch).
Page-1 title check: all three cached texts are the source rows' papers (dong2018 is the arXiv v2 copy).

## lit:dong2018 (Sb2S3 phase-change tuned visible photonics) - 3 components / 9 metrics

- `sbs24_fp_filter` (resonator.photonic_crystal, platform other): Al/Si3N4/Sb2S3 24 nm/Si3N4/Al reflective Fabry-Perot
  colour filter; absorptance peak 520 nm (amorphous) and 630 nm (crystalline), 110 nm red shift, all `measured`
  (p.11, Fig. 5(e); Gaussian fit to the reflectance dip, p.16); Sb2S3 24 nm `design_target`.
- `sbs19_laser_switch` (phase_shifter.phase_change, D155): complete laser crystallisation in 78 +/- 4 ns as
  `rise_time_us` 0.078 `derived` (ns -> us), definition in the condition; Sb2S3 19 nm.
- `sbs21_al_absorber_design` (row_kind design): simulated 21 nm Sb2S3 on 100 nm Al perfect absorber, 472 / 565 nm
  (Fig. 4(a), p.5).
- Not entered: thickness series 11-68 nm and the 425-710 nm peak span (Fig. 5(c), Supplementary Fig. S4 not in the
  copy; family statement, D159); re-amorphisation 5 ns 532 nm pulse (an input, not a response time); W line-cell
  electrical switching (2 us, 15.0 / 15.7 mA pulses; no performance value, rule 9); band gaps 2.05 / 1.72 eV,
  Delta n ~1 at 614 nm, k (material properties); Fig. 6(c) dips (not printed); "70 ns" on p.5 (conflict with
  78 +/- 4 ns, D417 note on the row).
- Fab / facility: none. Films "were deposited" (p.15), no org named; authors span SUTD, NTU, IMRE. SUTD-MIT
  International Design Center is a programme, not a facility. No missing orgs.
- Garbled text layer: only p.18 (references) flagged; all values from clean passages, checked on the page renders
  (p.12, p.14).

## lit:rahim2019 (Open-access silicon photonics platforms in Europe) - 30 components / 52 metrics

Invited platform review written with staff of each platform. Entered only platform values printed without a reference
marker (D787 siew2021 precedent), basis `author_estimate` (no measurement, method or n shown; D544), `statistic:
typical` where printed "typical", `best` for "as low as"; geometry `design_target`.

- imec ISIPP50G (fab org_imec, process "ISIPP50G"): strip 1.6, deep rib 1.1, shallow rib 0.7 dB/cm, C band typical;
  220 nm Si / 2 um BOX on each row (p.3).
- VTT thick SOI (fab VTT, facility Micronova, 3 um SOI; p.5): rib ~0.1 and multimode strip ~0.15 dB/cm (incl. bends),
  TIR mirror 0.1-0.3 dB, thermo-optic phase modulator < 0.01 dB and < 25 mW/pi, PIN phase modulator < 5 mW/pi
  (phase_shifter.other, feng2011 precedent), MMI 0.1-0.2 dB as excess loss, echelle 1-4 dB, AWG 2-5 dB, AR-coated
  facet ~0.5 dB to lensed fiber (per_facet), up-reflecting mirror 0.5-2 dB (micro_optics.vertical_taper, dedicated
  runs), Ge PD < 10 GHz (photodetector.other). Mid-IR 4 and 11 um SOI air-clad waveguides 0.1-0.5 dB/cm at 3.4 um
  (p.12), fab VTT, no facility.
- AMO SOI (fab org_amo; p.6): strip 0.5-1.5 dB/cm; grating coupler ~2.5 dB per_coupler; 220 nm Si / 3 um BOX.
- CORNERSTONE (fab org_cornerstone + org_university_of_southampton, processing in the ORC cleanrooms; p.7): rib
  waveguide as low as 2.5 dB/cm.
- LIGENTEC (fab org_ligentec; p.7-8): waveguide < 0.1 dB/cm and bend radius < 10 um; spiral < 0.05 dB/cm (Fig. 7
  caption); ExSpot 0.5 dB per facet; ring Q_loaded > 1e6; heater P_pi ~100 mW.
- LioniX TriPleX (fab org_lionix_international; p.9): ADS 0.1 dB/cm typical at 1550 nm, bend radius 25 um; fiber
  coupling < 0.5 dB per facet; MPW tunable laser module > 40 nm tuning, > 1 mW (fab empty, see judgment calls).
- AMO SiN (fab org_amo; p.10-11): ~0.1 dB/cm at 1550 nm, 6 um thermal oxide.
- CEA-Leti SiGe/Si mid-IR (fab org_cea_leti; p.12, new results "we report here"): waveguide ~0.3 dB/cm at 4.5 um by
  spiral cut-back `measured`; AWG 35 x 17, IL 1.6 dB (normalized transmission, scope unspecified) and crosstalk
  > 12 dB `measured`.
- Not entered (cited, rule 3): IHP building-block list (waveguides 1-3.5 dB/cm, GC 4.5 dB, PD 0.9 A/W / > 60 GHz /
  < 200 nA, HBT fT / fmax) ends with refs. [12], [40], [41] (p.5); IMB-CNM list (0.3 dB/cm, Q up to 1e6) ends with
  ref. [76] (p.11); VTT rib-strip converter < 0.05 dB [43] and Euler bend < 0.01 dB [44]; LioniX single-stripe
  0.1 dB/m [62]; CORNERSTONE GC < 1 dB [56]; imec PDs [10] / [33] and 16 x 56 Gb/s transceiver [34]; IHP MZM [42]
  (also rule 2); AMO modulators [52], graphene PDs [49], MUX [51]; Leti 64 Gb/s modulator [37] (rule 2).
- Not entered (other): VTT ">10 kHz" (thermo-optic) and ">1 MHz" (PIN) speeds - quantity undefined; LioniX PZT
  "several uW per actuator" (no number); imec undercut heater "factor of 4" (future); LIGENTEC AWG footprint 1 mm2,
  X2 overlay < 20 nm, BioPIX grating couplers "down to 388 nm" (no performance parameter); Leti AWG design spacing
  2.94 cm-1 and 0.13 cm-1 (4 %) deviation (wavenumber, in notes); VTT bend radii 1-30 um (sentence with ref. [43]);
  Leti 305 nm / IHP etch depths (geometry with no metric row).
- Missing orgs: none for fab / facility (all in the registry). Brokers named only for access (Europractice IC, CMP,
  VLC Photonics, MIRPHAB, JePPIX, PIX4life) are not entered as fab.

## lit:jutzi2005 (Ge-on-Si vertical-incidence photodiodes, 39 GHz) - 6 components / 38 metrics

- One photodetector.vertical row per mesa diameter (10, 20, 30, 40, 80 um) plus the ring-contact device (diameter not
  stated). Platform other (duan2012 precedent for normal-incidence Ge/Si).
- 3-dB bandwidth at 1552 nm: 10 um 25.1 GHz (0 V) and 38.9 GHz (-2 V); 20 um 9.9 GHz and 30 um 4.4 GHz (0 V) from the
  Fig. 5 labels, `measured`; -2 V points of 20 / 30 / 40 / 80 um read off Fig. 7 (15 / 7.4 / 3.8 / 1.1 GHz,
  `extracted_from_figure`, +/- 8 %, 1552 nm inferred).
- Fig. 7 inset per diameter: R_S, C_i, C_open (two capacitance_ff rows with conditions), `measured` (S-parameter fit).
- 10 um: dark-current density 100 mA/cm2 at -1 V `measured`; dark current 78.5 nA `derived` (x mesa-top area).
- Ring-contact device: external QE 23 / 16 / 2.8 % at 850 / 1298 / 1552 nm, zero bias, ref_plane fiber.
- Geometry: diameter as absorber_width_um, 300 nm intrinsic Ge as absorber_thickness_nm `design_target`.
- Not entered: 6 mW no-compression bound (device not identified, D159; in notes); 0.43 fF/um2 capacitance per area
  and 330 nm depletion width (no parameter; notes); Fig. 3(b) responsivity curves (no printed values); intro values
  of refs. [5]-[7] (rule 3).
- Fab empty: passive process description, no org named (all authors University of Stuttgart is not enough, D80b).
  No facility. No missing orgs.

## Judgment calls for the auditor

1. dong2018 scope: a free-space unpatterned thin-film Fabry-Perot reflector, not a waveguide part. Kept as a chip-scale
   flat optic fabricated by the authors (D763 lee2014a / D618 zhang2025g reading of D411); if the coordinator rules
   D411 excludes unpatterned thin-film coatings, delete all three rows (0 rows for dong2018).
2. dong2018 crystallisation time 78 ns entered as `rise_time_us` on phase_shifter.phase_change (definition in the
   condition); 19 vs 20 nm thickness of the switched sample treated as one sample.
3. rahim2019 citation scope: list sentences ending in references (IHP, IMB-CNM) treated as cited in full; VTT items
   without their own marker entered. CORNERSTONE 2.5 dB/cm sits between refs. [55] and [56] in one sentence and was
   entered (no marker on the clause); SOI thickness of that rib unknown.
4. rahim2019 fab: platform owner as fab from the platform description (imec "in its 200 mm R&D pilot line", AMO,
   VTT, LIGENTEC foundry, LioniX, Leti, CORNERSTONE + Southampton processing place); MPW brokers named only for access
   not entered. Micronova as facility on the VTT 3 um rows only. LioniX tunable laser module fab left empty (InP maker
   and assembler not named; org_lionix_international if the vertically integrated offer is read as the stated maker).
5. rahim2019 VTT MMI "0.1-0.2 dB" stored as excess_loss_db; band `unspecified` on every row whose value names no
   wavelength (VTT, AMO SOI, LIGENTEC, LioniX coupler, CORNERSTONE).
6. rahim2019 VTT mid-IR 0.1-0.5 dB/cm stated jointly for 4 and 11 um SOI: same range on both rows with a note.
7. jutzi2005 Fig. 7 star readings from a raster figure (no vector data); 78.5 nA derived dark current assumes the
   mesa-top area.

## Registry gaps

- `refractive_index` / material optical constants (dong2018 Sb2S3 n, k, Delta n ~1 at 614 nm, p.5 Fig. 2; also D785).
- `capacitance_per_area_ff_per_um2` on photodetector (jutzi2005 0.43 fF/um2 above 2 V reverse bias, p.2-3 Fig. 6(b)):
  "junction capacitance per unit area at the stated bias".
- `mirror_angle_deg` on micro_optics (rahim2019 VTT up-reflecting mirrors 55 / 45 deg, p.5): "angle of a reflecting
  facet to the waveguide axis or chip plane, as printed".
- `channel_spacing_cm_inv` or a wavenumber note convention for mid-IR WDM (rahim2019 Leti AWG 2.94 cm-1, p.12).
