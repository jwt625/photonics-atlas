# lit_546 batch report

Distilled 2026-12-10. Papers: wu2024b, dhoore2016, dave2015. Page-1 titles of all three cached texts match their
source rows (wu2024b is the arXiv v1 preprint 2305.08006 of the Nature Photonics 2024 paper; kept, stated in every
wu2024b component note). Totals: 9 components, 64 metric rows, 0 attribute rows (no modulators).
`merge_component_staging.py --dry-run`: 0 errors, no warnings on this batch (the 5 duplicate-condition warnings are on
rows of other, already merged batches). Two-column / figure values were checked on the page renders (wu2024b pages 9,
12, 13; dhoore2016 pages 9-11, 13-15; dave2015 page 6).

## wu2024b (Nature Photonics 2024, arXiv preprint; chirped-PPLN TFLN UV-visible supercontinuum) - 3 components / 14 metrics

- `cmp_lit_wu2024b_tfln_chirped_ppln_scg` (frequency_converter.other, lnoi_rib): 17 % pump-to-350-550 nm efficiency
  (author_estimate), simulated ~22 % (Fig. 4(b)), 1.5 mW on-chip UV-visible power (author_estimate), 5-10 uW per comb
  mode of the fourth harmonic under the 10 GHz EO-comb pump (author_estimate), simulated mode area 1.095 um2, geometry
  (1800 nm width, 350 nm etch, 360 nm slab, ~700 nm film, ~4.7 um BOX, poling 2.5-12.5 um, 6.6 mm length).
- `cmp_lit_wu2024b_facet_lensed_fiber` (fiber_chip_coupler.edge): 10 dB per facet, author_estimate ("We estimate").
- `cmp_lit_wu2024b_design_b_fixed_poling` (frequency_converter.other, design): simulated 15.9 % into 350-500 nm at
  30 pJ (Supp. p.14). Platform left empty (film stack / rib not stated).
- Not entered: spectral coverage 330-2400 nm and gap-free 350-1000 nm (no supercontinuum-span parameter; comb_span_nm
  excludes supercontinuum spans); f_CEO SNR > 35 dB (620, 400 nm) and ~28 dB (350 nm) at 10 kHz RBW (no f_CEO / f-2f
  parameter; rf_beat_snr_db is for the repetition-rate tone); no damage at ~2.5 W incident at 10 GHz (power_handling_dbm
  not allowed on frequency_converter); model inputs 1.1 dB/cm (assumed), chi(2) 30 pm/V, chi(3) 5200 pm2/V2; GVD (no
  number); "> 32 %" (p.5) and "> 30 %" at L = 1 mm (Supp. Fig. 2(b)) because the base design is not stated; mid-IR
  design (only a simulated spectrum); 1-2 dB coupling "demonstrated by others" (cited).
- Fab `org_caltech`, facility `org_kavli_nanoscience_institute`: "The device nanofabrication was performed at the KNI
  at Caltech" (p.8), stated place, same wording and treatment as the merged guo2023 / ledezma2022 rows. NANOLN wafer
  supplier in notes. No missing orgs.

## dhoore2016 (Optics Express 2016, adiabatic III-V/SOI couplers for transfer printing) - 3 components / 34 metrics

- Simulation-only paper (EME in FIMMWAVE, TE, 1550 nm): all rows `row_kind design`, class
  `waveguide_platform.transition` (transfer-printed III-V on the same SOI chip; precedent groote2016 / beeck2020),
  platform `other`, process_name "(imec ISIPP25G+ active platform cited as the target wafer, ref. 21)", no fab /
  facility.
- `cmp_lit_dhoore2016_ninp_coupler_tip400` (Fig. 8 optimised structure): > 90 % at L3 = 255 um up to 800 nm offset
  (text), ~91 % at 0 offset (Fig. 7(b)), 89.4-91.7 % / 88.3-90.8 % over 1500-1650 nm at 0 / 800 nm offset (Fig. 9),
  back reflection > 26 dB, higher-order-mode leakage < 1 % entered as intermode_crosstalk_db > 20 dB (derived), and
  the template geometry (tips, widths, 50 nm BCB gap, 300 nm AlGaInAs core, 300 nm n-InP slab, 435 um total length
  summed from Fig. 8, 2 um BOX).
- `cmp_lit_dhoore2016_ninp_coupler_tip200` (sibling with 200 nm III-V tip): > 90 % (text), ~94 % / ~92.5 % at 0 /
  800 nm offset (Fig. 7(b)), back reflection, intermode, tip width.
- `cmp_lit_dhoore2016_polymer_coupler_tip150` (Fig. 13 structure, L = 200 um, 150 nm Si tip): ~90.7 % / ~87 % at 0 /
  800 nm offset (Fig. 12(b)), 89.8-91.1 % / 86.7-89.8 % over 1500-1632 nm (Fig. 14), geometry, polymer index 1.69.
- Not entered: per-section efficiencies of the n-InP coupler (> 96 %, > 99 %, 94 %, > 98 %; parts of one coupler, in
  notes); III-V / polymer butt-coupling ~92 % (interface only); Fig. 12(b) variants with 120 nm tip and / or 500 um
  taper (notes, ranges); Fig. 11 taper-only values; Table 1 material indices (InP 3.169, AlGaInAs 3.325, assumed
  material constants); Si thickness of the n-InP coupler's taper (imec platform has 160 nm poly-Si on 220 nm c-Si;
  which layers form the taper is not stated).

## dave2015 (Optics Express 2015, InGaP-on-insulator nonlinear photonic wires) - 3 components / 16 metrics

- `cmp_lit_dave2015_ingap_wire_wg` (waveguide_platform.straight, platform other): 12 dB/cm at 1540 nm TE (cutback,
  +/- 0.5 in notes), Kerr A_eff 0.24 um2 (simulated, 1550 nm inferred), SEM 630 x 250 nm (measured), 3 um thermal
  oxide.
- `cmp_lit_dave2015_ingap_fwm_wg_2mm` (frequency_converter.other): FWM conversion efficiency -31 dB (idler / signal
  output) entered as 0.0794 % (derived), gamma 475 W^-1 m^-1 (measured, fit of own data; +/- 50 in notes; pump near
  1552.3 nm read from Fig. 5(a), wavelength_inferred), length 2 mm.
- `cmp_lit_dave2015_ingap_shallow_gc` (fiber_chip_coupler.grating): 7.5 dB per coupler at 1540 nm TE, 3-dB bandwidth
  45 nm, peak 1540 nm, period 725 nm, fill factor 0.5, 50 nm etch, 250 nm InGaP, 10 deg.
- Not entered: three-photon absorption coefficient (2.5 +/- 0.5) x 10^-2 cm3/GW2 (no parameter; notes); absence of
  TPA (qualitative); simulated dispersion of the 500-800 nm width series (Fig. 2, no printed values); 180 x 180 um
  footprint of the 1 cm spiral (notes); effective length 1.54 mm (notes); gamma of AlGaAs / InGaP PhC waveguides
  (cited, refs. 18 / 21); SOI ~2 dB/cm (generic).
- Fab empty: passive fabrication text; "we use the approach of bonding" covers authors at four orgs (Ghent
  University-IMEC, ULB, Thales Research and Technology, LPN-CNRS); grower not named. No facility. No missing orgs.

## Judgment calls for the auditor

- (a) wu2024b 1.5 mW on-chip UV-visible power and the 17 % efficiency entered `author_estimate`, not `measured`: the
  paper says "measured the average on-chip power", but the on-chip pump (9 mW) rests on the estimated 10 dB facet loss
  and the output-to-chip correction is not described. Alternative: `measured` for 1.5 mW with the 17 % as
  `author_estimate`.
- (b) wu2024b efficiency: the 17 % (p.4) is entered; the abstract "nearly 20%" and p.2 "greater than 20%" stay in
  notes as wording variants of the same result.
- (c) wu2024b Design B entered as a design row (one simulated metric); the "> 30 %" (L = 1 mm) and "> 32 %" values are
  left out because their base design is ambiguous (same-sample-identity reasoning).
- (d) dhoore2016 sub-section efficiencies kept out of metric rows (they describe parts of one coupler and would read as
  whole-coupler per_component values); the tip-200 sibling gets its own row, the polymer-coupler Fig. 12(b) siblings do
  not (only the Fig. 13 / Fig. 14 structure is carried).
- (e) dhoore2016 "higher order modes below 1 %" entered as intermode_crosstalk_db > 20 dB `derived` on both n-InP
  rows (stated for the overall structure at L3 = 255 um, both tips).
- (f) dhoore2016 wavelength 1550 nm entered as stated (not inferred) from the global "all simulations at 1550 nm"
  sentence (p.4).
- (g) dave2015 grating loss: 7.5 dB (abstract, Fig. 1(c) caption, used in Fig. 5(b)) entered rather than the -7.6 dB
  of the Sec. 2 text (conflict in notes); scope per_coupler with method unspecified.
- (h) dave2015 gamma on the FWM row (where it was extracted) rather than on the waveguide row; mode area on the
  waveguide row; cross-noted in plain words.

## Registry gaps

- Supercontinuum span (wu2024b 330-2400 nm, p.4-5; proposed `supercontinuum_span_nm`: full extent of a supercontinuum
  at the stated level, lo-hi window in condition; or widen comb_span_nm).
- f_CEO beat SNR (wu2024b > 35 dB at 620 / 400 nm, ~28 dB at 350 nm, 10 kHz RBW, p.4 / Fig. 3; proposed
  `fceo_snr_db` on frequency_converter / laser).
- `power_handling_dbm` on frequency_converter (wu2024b about 2.5 W incident at 10 GHz without damage, p.4).
- Three-photon absorption coefficient (dave2015 (2.5 +/- 0.5) x 10^-2 cm3/GW2, p.6; proposed
  `three_photon_absorption_cm3_per_gw2` on waveguide_platform: bulk 3PA coefficient alpha3 fitted from nonlinear
  transmission, pulse width in condition).
