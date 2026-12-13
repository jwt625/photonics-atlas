# lit_593 batch report

Batch: lit_593, 5 papers. verified_on 2026-12-12. Totals: 9 components, 60 metric rows. Merge dry-run
(`merge_component_staging.py data/_staging/components/lit_593 --dry-run`): +9 components, +60 metrics, 0 errors
(the 5 warnings printed are on already merged rows of other papers). No existing rows for these papers in
`data/components/components.csv`. Page-1 titles match the source rows (nair2008 under its preprint title, see below).
No garbled or low-text flags on any of the five.

## lit:povinelli2005a (2 components, 7 metrics)

Povinelli, Johnson, Joannopoulos, "Slow-light, band-edge waveguides for tunable time delays", Opt. Express 13, 7145
(2005). Theory / simulation only; both rows `row_kind: design`, no fab or facility.

- `bandedge_grating_wg` (waveguide_platform.slow_light, soi_strip): group index 9.30 (= 1 / 0.10753, simulated vg at
  1.7296 % from the band edge, n_Si 3.45; p.9); h 260 nm, wi 150 nm, w 1022.4 nm, min feature 150 nm (design, p.6).
- `optimized_taper` (waveguide_platform.slow_light): back reflection > 30 dB for 10a-20a (< 0.1 %, p.10) and 50 dB at
  50a (0.001 %, p.8); simulated, % converted to dB (simulated stays simulated).

Not entered and why:
- Grating period a = 350 nm, d = 200 nm, d' = 150 nm: `period_nm` is not allowed on waveguide_platform (registry gap).
- Band gap 23.5 % of midgap; band-edge frequency 0.22718 / 0.22880 (2 pi c / a) = 1.54 / 1.53 um (p.6): no band-gap /
  band-edge parameter for waveguide_platform.
- Cascaded dispersion-compensated pair (Sec. 7): tunable delay 2.834 ns/m, < 0.03 % variation over 100 GHz, < 3 %
  over 1 THz, beta3 49.9 ps3/m, dispersion-limited length ~20 m (p.11-12): no parameter (registry gap).
- vg ~0.20c at 4 % from the band edge and vg = 0.113 "at 1 %" (p.14): not entered; the 1 % sentence prints
  Delta omega_be / omega_be = 0.04 and a vg that is faster than the 1.73 % value, so the operating point is
  inconsistent in the text.
- Sec. 8 slow-light losses 2.1 / 6.6 dB/mm and 2-3 ps / 20-30 ps achievable delays: computed from a loss value cited
  from ref. [30] (and an assumed 0.1 dB/mm), so not entered (cited-input rule). Sec. 9 Q / decay-time comparison:
  cited values.
- Fig. 3-4 sensitivity, length (0.4 m for 1 ns at 2 %) and dispersion figures of merit: plots of model functions, no
  parameter. Linear taper curve (Fig. 5(a)): reference only, figure-only.
- Fabrication accuracy rule of thumb (6 nm for 4 %, 1.5 nm for 1 %): no parameter.

Judgment calls:
- The optimized taper is one normalized profile R(s) scaled to different lengths; kept as one design row with the
  length in the condition rather than one row per length (the paper presents one design evaluated vs L). Split into
  two rows if the audit prefers strict per-length rows.
- Wavelength 1556 nm on the three simulated rows is computed from the printed normalized frequency (a / 0.22491,
  a = 350 nm), `wavelength_inferred: true` with the formula in notes.
- Platform soi_strip (Si strip on SiO2 substrate); top cladding not stated, left empty.

Missing orgs: none.

## lit:shi2025a (2 components, 8 metrics)

Shi et al., "Flat-panel laser displays through large-scale photonic integrated circuits", Nature 644, 652 (2025);
open licence. All authors at Reality Labs Research, Meta Platforms.

- `sin_waveguide_visible` (waveguide_platform.straight, sin): propagation loss 0.1 / 0.3 / 1.1 dB/cm at 635 / 520 /
  450 nm (measured, method not stated, p.5); SiN core 50 nm (p.3), thermal oxide 2.5 um (p.9).
- `rgb_grating_emitter_array` (free_space_emitter.grating_emitter, sin): total grating extraction efficiency 60 %
  (simulated design at ts = 170 nm, p.5, Fig. 3(c)); grating length 1-2 um (design, p.4); emission area 6.0 x 4.8 mm
  (footprint, derived).

Fab: org_imec (acknowledgment: partners at IMEC for PIC device fabrication, p.9; methods: 200-mm CMOS foundry) plus
org_meta as borderline (author contributions: S.A.H. worked on the device fabrication; single-affiliation paper).
process_name left empty: only "200-mm (8-inch) CMOS foundry" with DUV lithography is printed (generic, process in
notes). Laser-PIC assembly partners TDK Corporation and SAE Magnetics (acknowledgment, p.9) are assembly collaborators
of the laser prototype, not fab of these rows.

Not entered and why:
- Measured brightness uniformity 71 % (min/max), colour variation delta u'v' < 0.01 (p.5, Fig. 3(d)); simulated PER
  > 10,000:1 on axis, measured illumination contrast > 250:1 at NA ~0.2 (p.5, Fig. 3(i)); simulated ghost diffraction
  < 0.8 % (p.5, Fig. 3(j)): no parameter on free_space_emitter (registry gaps below).
- Inverse-designed Y-splitters and coarse-wavelength multiplexers: no values in the main text (SEM only); edge
  coupler: no values. Supplementary Information Sections 1-13 (component losses, laser-PIC coupling) are not in the
  cached text.
- Display / system values (211 % gamut, ~40:1 sequential contrast, ~20 % speckle contrast, 2 mm thickness, > 80 %
  volume reduction, 50 deg AR FoV): system level, out of scope. Purchased LCoS panel and fibre-coupled lasers: setup /
  system parts, not rows.

Judgment calls: extraction efficiency scope `device_total` (fraction of guided light extracted by the whole emitter
design), band `visible` with no wavelength (colours not separated). Meta as second fab org is borderline (contribution
statement names an author on fabrication while the acknowledgment places fabrication at IMEC).

Missing orgs: none (org_imec, org_meta exist; Meta Platforms is an alias of org_meta).

## lit:benedikovic2020a (1 component, 28 metrics)

Benedikovic et al., "40 Gbps heterostructure germanium avalanche photo receiver on a silicon chip", Optica 7, 775
(2020). Page 1 carries "Corrected 15 September 2020": this is the corrected article itself, not an erratum.

- `sigesi_apd` (photodetector.apd, soi): dark current 47 nA at -1 V and ~600 uA at ~-11 V; dark-current density
  452 mA/cm2 (0.452 A/cm2, derived); breakdown ~11 V; responsivity 0.29 A/W (0 V), 0.49 A/W (-0.5 V), 2.91 A/W
  peak (on-chip reference plane, coupled power); avalanche gain ~5.9, ~120 (max at ~-30 dBm), 7.4 and 11.4 at -10 V;
  3-dB bandwidth 1.8 / 17.5 / 33 GHz at 0 / -1 / -3 V, > 31 GHz over 3-7 V, > 16 GHz at -10 V; GBP 150 / 210 GHz;
  k_eff ~0.25 (McIntyre fit, derived); data rate 40 and 32 Gb/s at BER 1e-9 without FEC; Ge 260 nm x 0.5 um x 40 um,
  Si floor 60 nm, input waveguide 220 x 500 nm, BOX 2 um (design).

Bias values read from figures: the 2.91 A/W / gain 5.9 peak (~-10.4 V, Fig. 2(c)) and the gain-120 point (~-10.5 V,
Fig. 2(d)); the paper prints no bias for these, reading uncertainty in notes.

Fab empty: "processed in an open-access photonic platform ... [52]" names no org (p.2); "we fabricated" (p.7) is by
authors at three orgs (C2N / Universite Paris-Saclay / CNRS, CEA-LETI, STMicroelectronics). No facility acknowledged.

Not entered and why:
- Receiver sensitivities (BER 1e-9, no FEC): -10.3 / -10.7 / -12.4 / -12.8 dBm at 32 Gb/s (gains 1.8 / 2.3 / 7.8 /
  8.5), -9.9 / -11.2 dBm at 40 Gb/s (gains 3.5 / 7.5); KP-4 FEC (2.4e-4): -16.1 dBm at 32 Gb/s, -13.3 dBm at 40 Gb/s
  (p.6-7, Fig. 5): no sensitivity parameter (registry gap). The 32 / 40 Gb/s rows carry the -12.8 / -11.2 dBm in the
  condition.
- Excess noise factor F(G): plot only (Fig. 3(d)). Eye-diagram gains of Fig. 3-4 (1.1-13): eye openings only.
- 1.2 A/W peak responsivity of other geometries (ref. [54], the authors' earlier work): cited, not entered. Table 1
  rows of other works: comparison table, not entered.
- Grating coupler and Si waveguide: no performance values (GC loss is only "included" in the coupled power).

Missing orgs: none needed (no fab / facility).

## lit:nair2008 (0 components, 0 metrics)

Cached file is the arXiv preprint (0803.3718) of the listed Science paper, printed under its preprint title
"Universal Dynamic Conductivity and Quantized Visible Opacity of Suspended Graphene"; kept per the brief.

Why no rows: the paper measures the optical transmittance of suspended graphene membranes (exfoliated graphene on
20-50 um apertures in a Cu/Au TEM-grid scaffold, free-space white light and narrow-band filters). It is a material
property measurement with no integrated or fiber-coupled component (atlas scope: chip-scale components; material-only
results are not entered). Values seen, all from the preprint: white-light transmittance T ~97.7 % +/- 0.1 % (opacity
pi alpha = 2.3 %, 450-800 nm), reflection < 0.1 %, dynamic conductivity G / G0 = 1.01 +/- 0.04, opacity ~2.3 % per
added layer up to 4 layers, membrane yield > 50 % (p.2-3, Figs. 2-5). Had a row been possible, its notes would say the
values come from the arXiv preprint, not the Science version.

Missing orgs: none.

## lit:zhang2016c (4 components, 17 metrics)

Zhang, Zhang, Peters, Bowers, "8 x 8 x 40 Gbps fully integrated silicon photonic network on chip", Optica 3, 785
(2016), 2-page memorandum. All authors UCSB ECE.

- `ac_mzi_switch` (switch_fabric.other, soi): extinction >= 16 dB over 1550-1575 nm, IL < 1 dB (scope unspecified,
  normalization not stated).
- `dfb_laser` (laser.heterogeneous, platform other): threshold 7.5 mA, 470 A/cm2 at 20 C, SMSR > 55 dB; cavity 400 um,
  mesa 26 um, Si waveguide 1 um.
- `awg_1x8` (wdm.awg, soi): IL < 1.5 dB per AWG (authors' half of the back-to-back pair, derived, per_component);
  crosstalk 28 dB (author_estimate: origin not stated); 200 GHz spacing (design, author_estimate); 8 channels;
  footprint ~1.2 mm2.
- `qcse_eam` (modulator.eam, platform other): static ER > 5 dB for 1 Vpp over 1550-1580 nm; EAM-AWG-PD link 6-dB
  bandwidth 24 GHz (method link_eoe); 40 Gb/s open eye on the on-chip link; length 100 um.

Facility: org_ucsb_nanofabrication_facility ("The UCSB nano-fabrication facility was used", p.2) on all four rows.
Fab empty (no fabricator named; thanks to named people for help with fabrication print no org). process_name empty:
"4-in. (100 mm) DUV process" for the Si passives is a generic wafer-size statement (kept in notes).

Not entered and why:
- InGaAs PIN receiver PD, monitor PD, SOA preamplifiers, edge couplers: no standalone values (PD only inside the link
  values on the EAM row).
- DFB output power: L-I plot only (Fig. 3(a)). Eyes at 28 / 30 / 35 Gb/s (Fig. 4): figure-only; only 40 Gb/s stated.
- Aggregate capacities 320 Gb/s per node and 2.56 Tb/s per chip: potential aggregate, not a demonstrated per-device
  result (one channel tested at a time). Process yield ~100 % passive / ~90 % overall: no parameter.
- EAM QW centre 1485 nm: material detail in core_material only.

Judgment calls:
- The text refers the SMSR inset to Fig. 4(a); the > 55 dB inset is in Fig. 3(a) (page render checked); located
  there, noted on the row.
- AWG / link rows without a printed wavelength: band c_band, `wavelength_inferred` (channels ~1557-1568 nm in Fig.
  3(b)).
- Modulator categorical attributes (eo_effect, integration, ...) not written: the brief limits this batch to
  components.csv and component_metrics.csv. Candidates for `component_attributes.csv`: eo_effect QCSE (p.2),
  integration heterogeneous III-V die bonding on SOI (p.1).

## Registry gaps (skipped value + locator + proposed definition)

1. `period_nm` on waveguide_platform: povinelli2005a a = 350 nm (p.6 Sec. 5). Proposal: allow period_nm for
   waveguide_platform (period of a Bragg-loaded / slow-light / photonic-crystal waveguide section).
2. `bandgap_pct` (or `stopband_width_nm` widened to waveguide_platform): povinelli2005a first band gap 23.5 % of midgap
   (p.6). Proposal: photonic band-gap width as % of midgap frequency, simulated or measured.
3. `group_delay_per_length_ns_per_m` / tunable-delay parameter on waveguide_platform: povinelli2005a 2.834 ns/m
   tunable delay (p.12, Eq. 19). Proposal: change of group delay per unit length for the stated index shift.
4. `receiver_sensitivity_dbm` on photodetector: benedikovic2020a -12.8 dBm (32 Gb/s) and -11.2 dBm (40 Gb/s) at BER
   1e-9 without FEC, plus FEC-threshold values (p.6-7, Fig. 5). Proposal: average received optical power for the stated
   BER / FEC criterion, data rate and format in condition.
5. `per_db` on free_space_emitter: shi2025a simulated on-axis PER > 10,000:1 (40 dB) and measured > 250:1 (24 dB) at
   NA ~0.2 (p.5, Fig. 3(i)). Proposal: polarization extinction of the emitted field, collection NA / cone in condition.
6. `emission_uniformity_pct` on free_space_emitter: shi2025a brightness uniformity (min/max) 71 % measured (p.5,
   Fig. 3(d)). Proposal: min / max emitted intensity over the emission area as %.

## Stopped on

Nothing. nair2008 kept with 0 rows (material measurement, see above).
