# lit_469 batch report

Distilled 2026-12-05. Papers: lit:vitali2023 (Photonics Research 11(7) 1275, 2023), lit:wang2024d (cached text = arXiv
preprint 2306.09027v1 of the Science Advances 2024 paper), lit:zhou2025b (Nanophotonics 14(5) 571, 2025). Totals: 6
components (4 fabricated, 2 design), 74 metric rows, 0 attribute rows. `merge_component_staging.py
data/_staging/components/lit_469 --dry-run`: 0 errors (3 pre-existing duplicate warnings on other batches' rows).
Page-1 titles match the source rows (wang2024d: preprint title "Ultra-low-loss ..." vs registered "Ultralow-loss ...",
same work); no correction / erratum; `garbled_text_layer` false on all three. Figure values were checked on the page
renders (vitali2023 p.6 Fig. 5; wang2024d p.27 Fig. 4; zhou2025b p.4 Fig. 2, p.5 Fig. 3, p.6 Figs. 5-6). No helper
pixel reads were needed: every entered value is printed in text, a table or a figure label.

## vitali2023 (3 components, 40 metrics)

- `cmp_lit_vitali2023_dual_level_gc` (fiber_chip_coupler.grating, soi, fabricated, test structure): 25 metrics.
  Measured: peak CE -0.8 dB at 1558 nm (insertion_loss_db 0.8, loopback_half, propagation loss removed by spiral
  cut-back), 1-dB bandwidth 31.3 nm, peak wavelength 1558 nm (p.6). Simulated: 3D FDTD peak 0.28 dB at 1550 nm and
  1-dB bandwidth 32 nm (p.5); 2D PSO 0.19 dB (p.5); directionality 97.3 % (p.7); index-matched variant (n 1.444, fiber
  10.5 deg) 0.28 dB and 33.9 nm (p.5); fiber-offset 1-dB tolerance 2.6 um (printed full width 5.2 um, halved). Geometry
  (design_target): period 610-679 nm, 24 periods (Table 2), fill factors 0.9 bottom / 0.1 top at the first unit, h_bot
  220 nm, h_top 120 nm (layer2_thickness_nm), etch 110 nm, BOX 2 um, oxide 0.6 um (derived from 600 nm), grating
  width 14 um (simulation width), taper 500 um, waveguide 500 nm, 60 nm extra top tooth (min_feature_nm), fiber
  angle 14.5 deg; SMF-28 MFD 10.4 um (specification).
- `cmp_lit_vitali2023_single_level_gc` (soi, design): 11 metrics. 3D 1.67 dB peak and 34.8 nm 1-dB bandwidth, 2D
  1.59 dB, directionality 72.6 % (p.4); geometry of the reference design.
- `cmp_lit_vitali2023_dual_level_htop90_gc` (soi, design): 4 metrics. 2D sweep optimum with a 90 nm top level, 0.27 dB
  (p.5).
- Not entered: Table 1 values of other works (refs. 15-40, incl. the authors' own ref. 27); the 8 nm red-shift vs
  2.5 nm under-etch sensitivity and the overlay-misalignment tolerance (+/-30 nm -> about 0.1 dB, about 10 nm; App. A,
  Fig. 6) are in the component notes (no registry parameter); the directionality sweep maxima (> 96 %, > 90 % for
  h_top 50-140 nm) and "> -0.6 dB over a wide range" are sweep statements, notes on the h_top 90 nm row; the
  propagation loss from the spiral cut-back is not printed; fiber offset zf (6.6 / 6.4 / 6.2 um) has no parameter
  (notes); the Fig. 6(a) curves are not read.
- Fab / facility: none entered. Fabrication is first person ("we fabricated", 340 nm wafers available "in our
  cleanroom", p.5-6), but no org is named and the authors are at University of Southampton (9 of 11), University of
  Pavia, Advanced Fiber Resources Milan and IMB-CNM. Same situation as the open nearly-all-authors question (wan2020a,
  D1058); if the owner extends that rule, org_university_of_southampton is the candidate. The IRIDIS High Performance
  Computing Facility (p.7 acknowledgment) is a compute resource, not a facility (acoleyen2011b precedent). Missing
  orgs: Advanced Fiber Resources Milan S.r.l. (p.1 affiliation only, no fab / facility role; header batch matter).

## wang2024d (2 components, 18 metrics)

- `cmp_lit_wang2024d_ugr_gc` (fiber_chip_coupler.grating, soi, fabricated, test structure): 14 metrics. Coupler-to-fiber
  CE 0.34 dB at 1550 nm and 1-dB bandwidth 32 nm (Fig. 4(b) label; text "exceeds 30 nm"), 36-device mean 0.426 dB and
  32.83 nm (n_samples 36), all `author_estimate` (see (a)); fiber-to-detector link minimum 1.24 dB at 1550 nm
  (measured, device_total); simulated 1-dB / 3-dB spectral widths 28.9 / 57.6 nm (Fig. 2(f)); period 528 nm and etch
  depths 262 / 100 nm (SEM of the fabricated sample, measured); Si 340 nm; grating 20 x 20 um; SMF-28e+ MFD 10.4 um.
- `cmp_lit_wang2024d_interlay_gc_pair` (chip_chip_coupler.other, soi, fabricated): 4 metrics. Coupler-pair
  (optical via) loss 0.94 dB at 1550 nm and 1-dB bandwidth 21.4 nm (author_estimate), full interlay link minimum
  2.68 dB (measured, device_total), simulated "below 1 dB" (lt).
- Preprint: all values from arXiv 2306.09027v1; component notes say so. The preprint cites a "Supplementary Section"
  (waveguide-loss calibration, link details) that is not in the cached text: nothing entered from it, and the
  waveguide loss values are therefore unknown. No acknowledgments in the preprint.
- Not entered: unit-cell values (asymmetry ratio about 65 dB / 65.8 dB, Q about 134, kx = -0.1192) - infinite-grating
  design quantities, notes; simulated radiation angle 13.72 deg (the measurement fiber angle is not stated, so not a
  fiber_angle_deg); angular tolerance 6 deg (3 dB) / 3 deg (1 dB) (registry gap); overlay-shift tolerance (< 1 dB over
  +/-50 nm, < 0.6 dB within +/-30 nm, Fig. 4(d); registry gap); the printed "variance" 0.005 dB / 0.55 nm (a variance
  in dB / nm is not a standard deviation); 92.47 % and 80.53 % (same values as the dB rows, notes); block widths w1
  158 nm / w2 200 nm (in core_material: width_nm on a grating row is read as the waveguide width by the layout view);
  tapered-waveguide widths 20 -> 2 um (core_material).
- Fab / facility: none. First-person "we fabricate" (p.7, Methods p.12), authors at Peking University (incl. its
  Shenzhen Graduate School), Peng Cheng Laboratory and Kyoto University; the contributions list experiments, not
  fabrication. All three orgs are in the registry (org_peking_university, org_peng_cheng_laboratory,
  org_kyoto_university); nothing missing.

## zhou2025b (1 component, 16 metrics)

- `cmp_lit_zhou2025b_slot_wideband_gc` (fiber_chip_coupler.grating, lnoi_loaded_si, fabricated, test structure): 16
  metrics. Measured: 4.47 dB per grating at 1485.7 nm (loopback_half), 1-dB bandwidth 171 nm over 1450-1621 nm
  (qualifier ge: lower edge = sweep start, authors call it a lower bound), 3-dB bandwidth > 200 nm, peak wavelength
  1485.7 nm, back reflection 12.5 dB at 1470 nm (worst) and 21.6 dB at 1600 nm (best). Simulated (3D FDTD): 4.08 dB at
  1537 nm, 1-dB bandwidth 229 nm (1421-1650 nm); groove-width tolerance -40 to +60 nm (width_tolerance_nm, criterion
  "maintains high performance", not quantified). Geometry: LN 300 nm, BOX 2 um, polysilicon 270 nm
  (layer2_thickness_nm), minimum feature > 210 nm, access waveguide 2 um (2000 nm, derived), fiber angle 0 deg; MFD
  10.4 um (specification).
- Not entered: LTO slot thickness 200 nm (no parameter for a slot / spacer layer under a grating overlay on
  fiber_chip_coupler; in core_material; registry gap); thickness / etch-depth tolerances (LTO +/-60, poly -20/+40, poly
  etch +/-80 nm; registry gap, notes); Fig. 2(b) per-period tooth / slit widths (no printed period; about 19 periods,
  200-870 nm, notes only, not counted into n_periods); assumed LN indices (no 2.21, ne 2.14; textbook-type assumptions);
  Table 1 values of other works and the -0.58 dB / -5.5 dB values of ref. 28 (cited); the earlier 100 nm design (refs.
  15-16).
- Fab: org_chinese_university_of_hong_kong; org_the_hong_kong_university_of_science_and_technology from the author
  contributions ("XZ, YX, KF and JH fabricated the chip", p.8; XZ, JH CUHK; YX HKUST; fabricators at two orgs -> both,
  D80b). "KF" matches no author (Hanke Feng = HF, City University of Hong Kong; Kei May Lau = KML, HKUST): CityU not
  entered, see (e). No facility acknowledged (only an RGC grant). No missing orgs.

## Judgment calls (for the auditor)

- (a) wang2024d coupler-to-fiber CE (0.34 dB, mean 0.426 dB) and bandwidths (32, 32.83 nm), and the coupler-pair
  0.94 dB / 21.4 nm: `author_estimate`, method `indirect`. They come from a link measurement decomposed with a
  calculated overlap ratio (detector vs fiber aperture) and waveguide losses from reference samples printed only in an
  uncached supplement; not a direct per-coupler measurement. Alternative: `derived`.
- (b) wang2024d link minima 1.24 dB (two GCs + 7 mm waveguide, fiber to free-space detector) and 2.68 dB (interlay
  link) entered as `measured`, scope `device_total`, with includes text, so the direct measurements are kept next to
  the decomposed values.
- (c) vitali2023 design rows: the single-level reference design and the 2D sweep optimum with a 90 nm top level are
  separate `design` rows (different physical designs, not fabricated); the index-matched case (n 1.444, 10.5 deg) is a
  condition on the fabricated design's row (same physical design, simulated operating point).
- (d) Loopback values printed per grating without a printed total (vitali2023 0.8 dB, zhou2025b 4.47 dB): `measured`,
  scope `loopback_half` (D167). zhou2025b states the assumptions (identical GCs, negligible waveguide loss) in words;
  alternative `derived`.
- (e) zhou2025b fab: CUHK + HKUST from the contributions; the unmatched initials "KF" leave City University of Hong
  Kong out.
- (f) zhou2025b platform `lnoi_loaded_si`: the grating stack is unetched z-cut LN under a 200 nm oxide slot and a
  fully etched polysilicon grating (hybrid stack guiding light in the coupler). Alternatives: `lnoi_strip` (the fully
  etched 2 um LN access waveguide) or `other`. xu2020 (a-Si on etched LN ridge) is `lnoi_rib`.
- (g) zhou2025b 1-dB bandwidth 171 nm with qualifier `ge`: the band starts at the first sweep point (1450 nm) and the
  authors call it a conservative lower bound. 3-dB > 200 nm `gt` as printed.
- (h) vitali2023 directionality 97.3 % / 72.6 %: entered with "denominator not stated" in condition. The paper's
  definition reads as a fraction of the scattered power, but the out-coupling simulation does not state its
  normalization. 97.3 % carries 1550 nm `wavelength_inferred` (printed in the conclusions without a wavelength).
- (i) vitali2023 fiber-offset tolerance: printed 1-dB width 5.2 um "around" the optimum, halved to 2.6 um
  (`simulated`, arithmetic on a simulated value); symmetry not stated. Axis is along the grating (z), entered as
  tol_1db_lateral_um with the axis in condition (in-plane offset; the registry has no separate longitudinal-in-plane
  key for gratings).
- (j) vitali2023 grating width 14 um is the 3D-simulation width (`design_target`); the fabricated width is not printed.
- (k) zhou2025b width_tolerance_nm -40..+60 nm entered although the criterion is qualitative ("maintains high
  performance"); delete if the auditor requires a quantified criterion.

## Registry gaps

- `overlay_tolerance_nm` (fiber_chip_coupler; possibly splitter / crossing): window of layer-to-layer (mask overlay)
  shift within which a stated criterion holds. Skipped: wang2024d < 0.6 dB within +/-30 nm and < 1 dB within +/-50 nm
  (p.9, Fig. 4(d)); vitali2023 +/-30 nm -> about 0.1 dB peak drop and about 10 nm peak shift (p.7 App. A, Fig. 6(a)).
- `tol_1db_angular_deg` / `tol_3db_angular_deg` (fiber_chip_coupler): fiber-angle window for 1 / 3 dB excess loss.
  Skipped: wang2024d 3 deg (1 dB) and 6 deg (3 dB), simulated (p.7, Fig. 2(f)).
- `thickness_tolerance_nm` (fiber_chip_coupler and others): window of a layer thickness / etch depth within which a
  criterion holds. Skipped: zhou2025b LTO +/-60 nm, polysilicon -20/+40 nm, polysilicon etch depth +/-80 nm (p.5,
  Fig. 5); vitali2023 etch-depth sensitivity 2.5 nm -> 8 nm red shift (p.6; a `wavelength_sensitivity_etch_pm_per_nm`
  would also fit).
- Spacer / slot layer thickness under a grating overlay on fiber_chip_coupler (gap_nm is not allowed for
  fiber_chip_coupler). Skipped: zhou2025b LTO 200 nm (p.4).
- Fiber position offset of a grating coupler (`fiber_offset_um`, distance of the fiber center from the grating start).
  Skipped: vitali2023 6.6 / 6.4 / 6.2 um (p.4-5). Low priority.
