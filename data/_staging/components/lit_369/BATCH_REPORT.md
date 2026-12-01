# lit_369 batch report

Distilled 2026-11-30. Papers: lit:nikolova2015, lit:gringeri2010, lit:miller2013a, lit:barbarin2004, lit:sohma2006.
Totals: 4 components, 27 metric rows (sohma2006 1 / 9, barbarin2004 3 / 18, the other three 0 / 0).
Validator: `merge_component_staging.py data/_staging/components/lit_369 --dry-run` -> +4 components, +27 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all five papers (no erratum, no other paper). The IEEE download stamp on
barbarin2004 / sohma2006 pages is ignored.

## lit:sohma2006 (silica PLC 32x32 optical matrix switch, ECOC 2006): 1 component, 9 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_sohma2006_matrix_32x32 | switch_fabric.mzi_mesh | 9 |

- On-state insertion loss 6.6 dB mean and 6.3-7.1 dB range (Fig. 3(a) labels), fiber_to_fiber with the attached MPO
  fiber arrays (connector contribution not stated), non-polarized light at 1550 nm; extinction 55 dB mean; PDL < 0.5 dB;
  response time < 0.7 ms (rise_time_us 700 lt, derived unit rescale); 32 / 32 ports; chip 110 x 115 mm (footprint,
  derived); circuit length < 55 cm (length_um, derived). Layout follows the goh1999 / goh2001 matrix rows.
- Platform `silica`: the paper states "silica-based PLC" and 0.75 % delta but no dopant (goh1999 / goh2001 print
  GeO2-SiO2 and use `ge_silica`; not carried over).
- Fab org_ntt: first-person "We ... fabricated a 32 x 32 matrix switch chip using silica-based PLC fabrication
  technologies" (p.1), all authors at NTT Photonics Laboratories (alias exists). No facility (staff thanks only).

Values not entered and why:
- Off-state loss: average 62 dB, max 76 dB, min 52 dB (Fig. 3(b) labels), text "over 52 dB" (p.2): no off-state
  path-loss parameter; the per-path contrast is the extinction row. Registry gap below.
- 2048 MZIs, 33 MZI arrays, 17 FPCs x 128 heaters, module 250 x 165 x 30 mm, MZI centre wavelength 1550 nm (design):
  no switch_fabric parameter (element count, module volume; center_wavelength_nm is not allowed for switch_fabric);
  in component notes.
- 0.75 % delta, R = 5 mm, 16x16 / 8x8 comparisons: from the authors' earlier work refs. [4], [5] (rule 3).
- No element-level (single MZI, heater power) values are printed: no phase_shifter / switch-element rows.

## lit:barbarin2004 (extremely small InP AWG, double-etch process, PTL 2004): 3 components, 18 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_barbarin2004_awg_4x4 | wdm.awg | 14 |
| cmp_lit_barbarin2004_wg_shallow_2um | waveguide_platform.straight | 2 |
| cmp_lit_barbarin2004_wg_deep_1p7um | waveguide_platform.straight | 2 |

- AWG: IL < 5 dB (de_embedded, reference_structure: spectra referenced to many separate straight waveguides),
  crosstalk > 12 dB suppression (type not stated -> crosstalk_db), centre vs outer channel difference 2 dB
  (il_nonuniformity_db), TE / TM shift 2.3 nm (pd_wavelength_shift_nm), all measured; design channel spacing 400 GHz
  and FSR 12.8 nm `author_estimate` (D82a); 4 channels, 12 arms, 30 um minimum bend radius, 50 um deep-shallow taper,
  500 nm film / 300 nm InP cladding as realized (design_target), arm width 1.7 um and cladding 0.3 um (derived unit
  rescales), 230 x 330 um2 (derived).
- Straight waveguides (Fabry-Perot technique, ref. [5] method): shallow 2.2 dB/cm (mean), deep 5.5 dB/cm.
- Wavelength: none printed with any value; C band entered with `wavelength_inferred` (design spacing at 1550 nm,
  Fig. 4 channels in the 1520-1580 nm plot).
- Fab empty on all three rows: Sec. III is passive with no org named (D80b); all authors at COBRA TU Eindhoven.
  No facility acknowledged (grant programmes only).

Values not entered and why:
- Figs. 5-6 AAF series (about 9 AWGs, bend radius 100 um, IL about 3-7.7 dB and crosstalk about -6.9 to -16 dB TM,
  read off the plots): each point is a different AWG whose design is only "similar to the one described in [3]"
  (channel count, spacing and arm count not stated) and AAF has no registry parameter; not entered (judgment call Q2).
- "Almost 2 dB/cm higher than with a single etching process" and "slightly higher ... single etch": the single-etch
  reference values are not printed.
- Design stack 720 nm Q1.25 / 1200 nm InP (not realized), AAF 2.4, 0.3 um extra width at the taper end: in notes.
- Measured channel centre wavelengths / spacing from Fig. 4: not printed; not read off.

## lit:nikolova2015 (scaling Si photonic microring switch fabrics, Opt. Express 2015): 0 components

Modelling paper; no device is fabricated or measured. The two-ring 2x2 element and Benes fabrics are evaluated as
power penalty versus coupling, ring loss and radix (Figs. 4-7, 10-11), with inputs that are assumed (ring loss 4 /
2 dB/cm, waveguide 1 dB/cm, 3 dB per coupler, 20 dBm / -15 dBm budget ends) or cited (crossing IL -0.028 dB and
crosstalk -37 dB from ref. [46]; n_eff 2.27 / n_g 4.26 from ref. [41]; 3.5 mW per ring from ref. [7]). Derived
results (1.8 um minimum ring radius, 128x128 with 6 wavelengths per port in a 35 dB budget, ~6 W tuning power) rest on
cited inputs (rule 3) and power penalty has no registry parameter. 0 rows.

## lit:miller2013a (self-aligning universal beam coupler, Opt. Express 2013): 0 components

Theory / concept proposal (MZI meshes, grating-coupler arrays, detectors, feedback algorithm); no fabricated device
and no own numbers. Numbers in Sec. 5 (grating coupler ~1.6 dB / < 0.5 dB, waveguide 0.8-0.027 dB/cm, > 50 %
detector efficiency, 2048 MZIs) are cited from refs. [12], [24], [20], [11] (rule 3). 0 rows.

## lit:gringeri2010 (flexible architectures for optical transport nodes, IEEE Commun. Mag. 2010): 0 components

Network-architecture tutorial (ROADM add/drop structures, WSS, flexible grid, GMPLS); no device characterized by the
authors. The ROADM cascade passband numbers (about 45 GHz 3-dB bandwidth at the first ROADM, 31 GHz after 20) are
cited from ref. [33] (rule 3). 0 rows.

## Missing fab / facility orgs

None (org_ntt and its "NTT Photonics Laboratories" alias exist; barbarin2004 has no fab statement).

## Judgment calls for the auditor

1. sohma2006 extinction 55 dB kept `measured` although printed as "calculated from the on and off state losses"
   (same on / off convention as the goh1999 / goh2001 extinction rows); `derived` is the alternative under D80.
2. barbarin2004 Figs. 5-6 AAF series not entered (see above); alternative: one row per AAF point,
   `extracted_from_figure`, with class wdm.awg and only IL / crosstalk (TM).
3. barbarin2004 waveguide widths (2.0 / 1.7 um) on the loss rows come from the Sec. IV comparison sentences, which
   match the design widths; the loss sentences themselves do not repeat the width.
4. sohma2006 platform `silica` rather than `ge_silica` (dopant not stated in this paper).
5. sohma2006 single "response time" entered as rise_time_us only (shoji2010 precedent), no fall_time row.

## Registry gaps

- `off_state_loss_db` (switch_fabric): per-path loss with the crosspoint OFF, positive dB, statistic over paths;
  sohma2006 p.2 Fig. 3(b): mean 62, min 52, max 76 dB.
- `power_penalty_db` (switch_fabric, design / simulated): signal power penalty of a switch element or fabric at the
  stated configuration; nikolova2015 Figs. 4-7, 10 (values only on plots, rests on cited inputs).
- `array_acceptance_factor` (wdm.awg geometry, dimensionless): barbarin2004 p.1 Sec. II, AAF 2.4.
- `n_elements` (switch_fabric geometry, count of switch elements / MZIs): sohma2006 p.1, 2048 MZIs.
