# lit_478 batch report

Distilled 2026-12-06. Papers: yang2019a, im2020, zhao2021, shang2017b, xie2016a. Totals: 15 components, 84 metric
rows. `merge_component_staging.py data/_staging/components/lit_478 --dry-run`: +15 components, +84 metrics, 0 errors
(only pre-existing warnings on other sources). Page-1 titles match the source rows for all five papers.

## yang2019a (arXiv 1811.12925v1 preprint of the Science 2019 paper): 2 components / 4 metrics

- `silica_disk_3mm` (resonator.disk): q_intrinsic 2e8-3e8 (range, author_estimate, C band inferred), radius 1500 um
  (derived from 3 mm diameter), 8 um thermal-oxide layer (derived, um -> nm).
- `cw_ccw_soliton_comb` (laser.comb): repetition rate 22 GHz (author_estimate: printed as "corresponding" to the
  3 mm diameter, how obtained not stated).
- Both rows note that values come from the preprint only (journal version not read; locators are preprint pages).
- Not entered: repetition-rate difference 52 kHz at a 4.000 MHz pump offset (N = 77, p.4) and the sub-1 Hz
  interferogram linewidths (p.7): no parameter (relative quantities of a comb pair; suh2018 precedent); spectra
  "span the telecommunication C-band" (p.3), no number; pump about 200 mW per direction (condition text in notes);
  spectrometer-level results (10 THz/s, 1 PHz/s limit, +/- 4 MHz, HCN spectroscopy) are system level.
- Orgs: fab empty (passive "are fabricated", process cited; no author contributions in the preprint). Facility empty:
  Kavli Nanoscience Institute appears only in the support list next to DARPA / AFOSR (p.5), same treatment as
  suh2016 / suh2018 (D83e, D611). No missing orgs.
- Judgment calls: class split resonator.disk + laser.comb for one physical device (D396, suh2016 / suh2018a
  precedent). Label avoids "wedge": the paper itself only says "silica microresonator" / whispering-gallery
  resonator; "wedge" is in the cited fabrication paper title only.

## im2020: 5 components / 35 metrics

- `opa_device_a`, `opa_device_b` (free_space_emitter.other; whole OPA: SSC + 5-stage MMI tree + 32-ch grating
  antenna): steering range 7.4 deg (B: "about 7.4", approx), FWHM divergence 0.2 / 0.6 deg (abstract and
  conclusions state both devices; Fig. 4 not assigned to a device, so 1550 nm marked inferred), total
  fiber-to-main-lobe efficiency stored as insertion_loss_db 9..18 dB approx range, scope device_total (printed
  "about -9.0 and -18.0 dB" common to both devices), 32 channels, 4.0 um pitch, 1000 nm period (derived from
  1.0 um), 500 um grating, 90 nm design etch, measured SiN / BOX (630 nm / 5.3 um; 610 nm / 15.0 um, FIB), 2.5 um
  cladding. Device A also: 87 nm etch from the Fig. 3(b) FIB label (extracted_from_figure).
- `mmi_1x2` (splitter.mmi, test structure): excess loss 0.06 dB derived (printed -3.07 dB per MMI from the cascade
  slope, minus the 3.01 dB ideal split), 7.0 x 29.5 um.
- `mmi_tree_1x32` (splitter.mmi): excess 0.3 dB approx (authors' total for five stages, derived).
- `sin_waveguide` (waveguide_platform.straight): ~1.5 dB/cm at 1550 nm (measured, method unspecified), Fig. 9(a)
  end points ~3.0 dB/cm at 1530 nm and ~0.15 dB/cm at 1630 nm (extracted_from_figure), 600 nm design thickness.
- Not entered: emission angle 12.5 deg at 1550 nm (p.6, Fig. 4(c)): device not identified (D159), bound in
  component notes; spectral range 65 nm (A) / 28 nm (B) (peak-to-dip interval of total efficiency): no parameter;
  antenna-only estimated efficiency spectra (Fig. 8(a), peak at 1535 nm for A): curves only, and
  center_wavelength_nm is not allowed for free_space_emitter; simulated design sweeps (Fig. 2, -2 dB peak at
  1540 nm for H_SiN 450 nm, spectral ranges 70 / 30 nm): design-space sweeps, not a fabricated design; spot-size
  converter: no values.
- Orgs: fab empty (passive "were manufactured"); no facility statement. No missing orgs.
- Judgment calls: OPA rows as `free_space_emitter.other` (94 of 114 merged OPA rows use `other`); one insertion-loss
  range row per device instead of separate peak / dip rows; the five-stage tree as its own row because the paper
  prints its total.

## zhao2021: 6 components / 32 metrics

- `dual_gain_ecl` (laser.tunable): threshold 48 mA, on-chip output 23.5 mW at 350 mA (author_estimate: on-chip
  referencing not described; lasing at 1572 nm above 250 mA), SMSR 67 dB (dual), 51 dB (channel B only),
  67 dB (channel A only, 136 mA), > 67 dB over the C band (as stated), tuning range 44 nm (1524-1568) and
  mode-hop-free 0.065 nm (phase shifter only), Lorentzian linewidths 2.3 / 13.52 / 13.32 / 6.6 kHz (Hz, derived),
  white frequency noise ~732 Hz2/Hz, power consumption 0.86 W, rear-coating reflectivity 90 % (author_estimate).
- `rsoa_dual_channel` (amplifier.soa): spot size 4.5 / 3.5 um (author_estimate; axis not stated, entered in printed
  order), 1.5 mm length (derived), 250 um separation, 8 deg facet tilt, 2 channels.
- `rsoa_sin_butt_coupling` (chip_chip_coupler.butt): coupling loss 2.8 dB per_interface from Table 1 ("this work"
  column; author_estimate, origin not stated), simulated facet back-reflection ~40 dB (from ~0.01 %).
- `vernier_ring_pair` (resonator.ring, D400): Vernier FSR ~49 nm and power coupling 10 % (design, author_estimate).
- `triplex_waveguide` (waveguide_platform.straight): ~0.5 dB/cm, n_eff ~1.53, n_g ~1.77 at 1550 nm (all
  author_estimate, origin not stated), 175 / 75 nm strips, 100 nm SiO2 gap.
- `y_branch_phase_shifter` (phase_shifter.thermo_optic): P_pi 300 mW (printed as 300 mW/pi; measured per the
  D167 analogue, measurement not shown).
- Not entered: Table 1 values of other groups (Twente / Lionix, Clemson, NEC: cited); intro values of refs. 22, 24,
  25 (cited); RSOA spontaneous-emission power (Fig. 3) and ASE spectra (Fig. 4), figure-only; RSOA effective / group
  index 3.2 / 3.5 (no index parameter for amplifier); simulated L-I and coupling-loss curves (Fig. 2); 3 dB extra
  Y-branch loss with one gain off (design statement); ring perimeters 857.4 / 885.1 um (no perimeter parameter;
  in notes); Y-branch and Sagnac loop: no values.
- Orgs: fab empty on all rows: no fabrication statement; "designed based on the TriPlex platform from Lionix
  [27]" is not a fabrication statement, so the SiN rows carry process_name "(Lionix TriPleX platform cited, ref. 27)"
  and fab empty (Contract v7 cited-platform rule, fan2020 precedent). No missing orgs.
- Judgment calls: RSOA kept as its own row (fan2020 / chen2023 gain-chip precedent) with spot size as mfd_chip_um;
  the "> 67 dB over the full C band" claim entered as a separate gt row next to the three Fig. 6(b) values.

## shang2017b: 2 components / 13 metrics

- `custom_grating` (free_space_emitter.grating_emitter, soi): steering range 6.6 deg (1530-1575 nm), average
  steering 0.146 deg/nm (derived from 0.73 deg per 5 nm), emission angle 12 deg at 1550 nm (measured) and 13 deg
  (grating-equation design, simulated), TE 3-dB far-field beam width 0.1 deg, 574 nm period, 2 mm length (derived),
  Si 500 nm x 500 nm, 3 um BOX, 2 um LTO.
- `reference_grating` (0.5 duty cycle): TE 0.75 deg, TM 0.5 deg beam widths at 1550 nm.
- Not entered: TE-to-TM far-field peak suppression ~8.2 dB (p.6; registry gap below); kappa 17.0-28.9 1/cm (design;
  gap below); simulated emission rates 0.33e-4 / 2.2e-4 per um (p.4): the values match the top-emission curve of
  Fig. 3(a), not the total guided-power decay that emission_rate_db_per_cm defines, so not converted; emission length
  "over 1 mm"; near-field profile Fig. 5(b); reference-grating geometry (not stated separately); deep-etched facet
  edge coupler (no values).
- Orgs: fab org_university_of_california_davis (first-person fabrication steps, all authors at UC Davis); facility
  org_marvell_nanofabrication_laboratory + org_center_for_nano_micro_manufacturing ("Fabrication of the devices
  utilized the facilities at", p.7). No missing orgs.
- Judgment call: Si3N4 overlay thickness 60 nm kept in core_material (layer2_thickness_nm is not allowed for
  free_space_emitter); emission-angle polarization left empty (Fig. 6 does not state it).

## xie2016a: 0 components / 0 metrics

- Invited IPC 2016 two-page talk summary on data-center interconnect requirements (network architecture, Ethernet
  speed roadmap, SR4 / PSM4 / CWDM4 / coherent options). No device, no fabricated component and no measured or
  simulated component value: nothing to distill. Stopped on it as a 0-row paper, not as a wrong file (title matches).

## Registry gaps (proposed)

1. free_space_emitter polarization selectivity: shang2017b TE-to-TM far-field peak suppression ~8.2 dB (p.6, p.7).
   Proposal: allow `per_db` (or a new `polarization_suppression_db`) for free_space_emitter, "ratio of far-field peak
   intensities for TE vs TM input, positive dB".
2. `kappa_per_cm` for free_space_emitter: shang2017b grating coupling constant 17.0-28.9 1/cm (design, p.4).
3. Spectral operating range of an emitter efficiency: im2020 peak-to-dip interval 65 nm (Device A) / 28 nm (Device B)
   (p.6, Fig. 6). Proposal `efficiency_spectral_range_nm` (interval between adjacent efficiency peak and dip as
   defined by the paper); also `center_wavelength_nm` for free_space_emitter (im2020 estimated antenna peak 1535 nm,
   Fig. 8(a), curve only).
4. `effective_index` / `group_index` for amplifier: zhao2021 InP RSOA waveguide 3.2 / 3.5 at 1550 nm (p.2).
5. Dual-comb repetition-rate difference: yang2019a 52 kHz (p.4) (suh2018 had the same gap; proposal
   `rep_rate_difference_khz` on laser.comb, pump offset and mode number in condition).
