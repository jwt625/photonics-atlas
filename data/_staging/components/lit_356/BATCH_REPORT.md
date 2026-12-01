# lit_356 batch report

Distilled 2026-11-30. Papers: lit:picque2019, lit:behroozpour2017, lit:zilkie2012. Totals: 9 components, 42 metric rows
(all from zilkie2012).
Validator: `merge_component_staging.py data/_staging/components/lit_356 --dry-run` -> +9 components, +42 metrics, 0 errors
(the two WARN lines name rows of other batches).

Page-1 titles match the source rows for all three papers (no erratum, no other paper). picque2019 is the arXiv preprint
(v1) of the Nature Photonics 13, 146-157 (2019) review; page 1 says so. Kept as the listed work, as the batch brief notes.

## lit:picque2019 (Frequency comb spectroscopy, Nature Photonics 2019, arXiv preprint): 0 components

Review article. Every number in it (comb spans and repetition rates in Fig. 2, 0.7 mW at 63 nm, 600 MHz crossed-disperser
resolution, 2,000 s mutual coherence, 10 mW / 13 GHz THz QCL comb, and so on) is quoted from cited works (rule 3).
The authors characterize no device of their own. Nothing entered.

## lit:behroozpour2017 (Lidar System Architectures and Circuits, IEEE Commun. Mag. 2017): 0 components

Review article. The architectures in Figs. 2-5 come from cited works (refs. [8], [9] and others). The closing example, an
electronic-photonic FMCW chip stack with an on-chip MZI and PD (Fig. 6, p.7), restates the authors' own earlier paper
(ref. [13], IEEE JSSC 2017). Its values are removed under D259 / D408. They are also system-level (11 um range
precision, 250 um lateral resolution, 10 kP/s at 40 cm), and the paper reports no metric for the MZI, PD or couplers.
Nothing entered.
Orgs (no rows, so not used): the acknowledgments name the Marvell Nanofabrication Laboratory for the silicon-photonic
chips and the TSMC University Shuttle Program for the 0.18 um CMOS chip (p.8). Both orgs are already in the registry
(`org_marvell_nanofabrication_laboratory`, `org_tsmc`).

## lit:zilkie2012 (Power-efficient III-V/Silicon external cavity DBR lasers, Opt. Express 2012): 9 components, 42 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_zilkie2012_ecl_grating_a | laser.ecl | 8 |
| cmp_lit_zilkie2012_ecl_grating_b | laser.ecl | 2 |
| cmp_lit_zilkie2012_ecl_grating_c | laser.ecl | 2 |
| cmp_lit_zilkie2012_rsoa_bh | amplifier.soa | 3 |
| cmp_lit_zilkie2012_rsoa_soi_butt | chip_chip_coupler.butt | 1 |
| cmp_lit_zilkie2012_soi_rib_3um | waveguide_platform.straight | 5 |
| cmp_lit_zilkie2012_bragg_grating_a | reflector.bragg | 7 |
| cmp_lit_zilkie2012_bragg_grating_b | reflector.bragg | 7 |
| cmp_lit_zilkie2012_bragg_grating_c | reflector.bragg | 7 |

Values not entered and why:
- Effective laser cavity length 1.4 mm and longitudinal-mode FSR 0.25 nm (p.3-4 Sec. 3): a design statement made once
  for all three lasers. Not entered on any row (D254); noted on the laser rows.
- Laser line 3-dB width 0.01 nm (p.6): limited by the OSA resolution, so not a device property (D250).
- Grating loss < 0.5 dB/mm (p.6): stated once for the gratings, and reflector has no per-length loss parameter
  (registry gap below).
- RSOA HR back-facet reflectivity 90-95 % (p.2): `reflectivity_pct` is not allowed for amplifier (registry gap below).
- SOI input waveguide tilt 9.3 deg (p.3): chip_chip_coupler has no allowed angle parameter. Kept in core_material / notes.
- Grating position 0.24 mm from the input facet (p.3): no parameter.
- Fiber-optic isolator > 50 dB isolation (p.4): setup equipment (rule 13).
- WPE values of 1-6.2 % (and 7.5 % at 40 mA) for other lasers, and the 1.5 dB chip coupling and 0.25 um SOI of ref. [8]
  (p.2, p.6): cited (rule 3).
- LI model parameters (Eq. 3-5: ZT/T1, eta_i, alpha, Rr): no fitted values are printed.
- Fig. 4(a) voltage curve and Fig. 4(b) WPE curve beyond the labelled point: only the label point is entered.

Judgment calls (for the auditor):
1. Slope efficiency 0.18 W/A (p.6) is entered on laser A, `measured`. The sentence says "our slope efficiency" inside the
   discussion of the 9.5 % WPE laser with the R = 15 % grating, which is grating A. The laser is not named in that
   sentence. Alternative under D159: drop it and add a note.
2. Grating peak reflectance is entered from the Fig. 2 labels R_peak = 0.14 / 0.28 / 0.5, as 14 / 28 / 50 %. The text
   prints -8.6 / -5.5 / -3 dB (13.8 / 28.2 / 50.1 %), and Sec. 4 / Sec. 5 print R = 15 % for grating A. All three forms
   are in the notes. Basis `author_estimate`: Fig. 2 overlays measured and simulated spectra, and the text does not say
   which one the values come from (D76 unstated design / measured origin). The 3-dB bandwidths 0.46 / 0.34 / 0.25 nm get
   the same basis for the same reason.
3. RSOA-SOI coupling loss 2 dB is `author_estimate`, scope `per_interface`. It comes from fitting Eq. (3) to the LI curves
   with the other physical parameters "fixed near their estimated values" (p.6), so it rests on assumed inputs.
   Band c_band is inferred from the lasing wavelength.
4. WPE 9.5 % at 50 mA (text) is entered. The Fig. 4(b) label prints 9.6 % at 52 mA, 1.2 V; that is in the notes, and
   only V = 1.2 V at 52 mA is entered, as `forward_voltage_v`.
5. `ref_plane` is `unspecified` on the output power, WPE and slope rows. The abstract says "waveguide-coupled" WPE, but
   the output was collected with a lensed fiber, and the paper does not say how the power was referenced.
6. The maximum output powers 11 / 9.7 / 4.4 mW for lasers A / B / C are read off the measured LI curves in Fig. 4(a)
   (`extracted_from_figure`, +/- 0.3-0.5 mW), so the B and C rows carry more than the threshold.
7. Grating centre wavelength 1556.8 nm is entered as the design passband centre (`author_estimate`; the period was
   chosen for it). The grating `reflectivity_pct` rows use it as the inferred wavelength.
8. fill_factor 0.84 is the printed duty cycle d / period. In the n_eff weighting, d weights the unperturbed full-height
   index n1, and Fig. 1(b) agrees, so d is the tooth fraction (D253). Stored as `derived` (% -> fraction).
9. Platforms: lasers `other` (hybrid InP + SOI, laser.ecl precedent: kharas2020, tanaka2012); RSOA `inp`; coupler,
   waveguide and gratings `soi_rib` (3 um rib, slab 1.8 um). The RSOA MFD 3 um is printed as the electric-field 1/e
   diameter, which equals the 1/e^2 intensity diameter. Basis `author_estimate`: the paper does not say whether it was
   measured or designed.

Fab / facility: all rows have empty fab. The only statement is that the Si passive chip "was fabricated on a SOI
platform" (p.2), which is passive and names no org (D80b / D433). Authors are at Kotura Inc. (`org_kotura` exists) and
Oracle Labs. The RSOA source is not stated. The acknowledgments name only DARPA funding. No missing orgs.

## Registry gaps

- `reflector`: per-length grating loss. zilkie2012 grating loss "< 0.5 dB/mm" (p.6 Sec. 4) would be 5 dB/cm with
  qualifier lt (derived). Proposal: allow `prop_loss_db_per_cm` for reflector (propagation / scattering loss per length
  inside the grating section, as stated).
- `amplifier`: facet reflectivity. zilkie2012 RSOA HR back facet "90-95 % reflective" (p.2 Sec. 2) would be 90..95 %,
  `author_estimate`. Proposal: allow `reflectivity_pct` for amplifier (RSOA / SOA facet coating or mirror; which facet
  goes in condition), mirroring the laser allowance in D851.
