# Batch lit_341 report

Distilled 2026-11-29 (contract v7, D851 registry). Papers: lit:komljenovic2017, lit:zhang2018, lit:foster2011,
lit:liu2018c, lit:savchenkov2008.
Result: 13 components, 65 metric rows. Dry run: `merge_component_staging.py data/_staging/components/lit_341
--dry-run` -> +13 components, +65 metrics, 0 errors (the two warnings it prints concern merged guo2024a / ni2025b
rows, not this batch).

Page-1 title check: all five cached texts are their source rows' works. No correction / erratum files.
- liu2018c: cached text is arXiv 1803.02662v1 (same title as the Optics Letters 2018 paper); kept as the same work
  (D433), locators are preprint pages, noted on every row.
- savchenkov2008: cached text is arXiv 0804.0263v1, titled "Optical combs with a crystalline whispering gallery mode
  resonator" (same authors, OEwaves); the registry title is the PRL 101, 093902 title. Kept as the same work (D433;
  foster2011 ref. 6 cites the PRL under the registry title). Registry note: `arxiv_id` is empty in source.json and
  sources.csv although the cached URL is arXiv 0804.0263.

## lit:komljenovic2017 (Sparse aperiodic arrays for optical beam forming and LIDAR, OE 2017) - 4 components / 18 metrics

Theory / array-factor paper: no fabricated device. Entered as `row_kind: design`, class `free_space_emitter.other`,
platform empty (no waveguide platform specified, D422), following the fatemi2019 sparse-aperture design row.

- `cmp_lit_komljenovic2017_opa192_pso_opt65`: 192 elements, fully random PSO placement optimized at 65 deg, average
  pitch 5.2 um, minimum 2.5 um; SMSR > 13.5 dB over +/- 90 deg (`slsr_db`, simulated), steering range 180 deg full
  span, main-lobe FWHM 0.11 deg.
- `cmp_lit_komljenovic2017_opa192_linear`: 192 elements, linear pitch, 2.5 um minimum; FWHM 0.14 deg.
- `cmp_lit_komljenovic2017_opa480_linear`: 480 elements, linear chirp, average 2.08 um, minimum 1.2 um; FWHM 0.13 deg.
- `cmp_lit_komljenovic2017_opa480_pso`: 480 elements, PSO, same pitches; FWHM 0.11 deg.
- Wavelength 1550 nm `wavelength_inferred` (analysis wavelength 1.55 um, p.4 / Fig. 1 caption).
- Not entered and why:
  - Power in the main lobe (null-to-null power / total radiated power), number of resolvable spots (600-700 vs 75,
    p.8), SMSR variation over steering (< 1 dB, ~4 dB, p.13) and over 300 nm wavelength (< 1.5 dB / < 4 dB, p.16):
    no registry parameter (in notes).
  - Uniform-array requirements (648 / 1018 / 1176 / 1291 waveguides at 1.54 / 0.98 / 0.85 / 0.774 um pitch for
    broadside / +/- 35 / 55 / 90 deg, SMSR limit ~13 dB untapered / ~35 dB with -10 dB taper, p.4-5): analytic
    reference case, no design row.
  - Coupling-length crosstalk study (Fig. 3, 220 / 500 nm Si; pitch limits 1.5 / 1.2 um for L_c >= 1 cm, p.6):
    coupling length has no parameter; the values are curve readings.
  - Ordered-spacing (quadratic, cubic, cos^n) and minimum-pitch sweeps (Fig. 5-12), stitched 5 / 10 mm arrays
    (Fig. 17): figure-only.
  - The 128-emitter array, 80 deg, 0.14 deg, 7.245 um, > 10 dB values on p.3 are from ref. [21] (rule 3).
- Missing orgs: none (no fab or facility; authors at UCSB).

## lit:zhang2018 (Transfer-printing-based integration of a III-V-on-silicon DFB laser, OE 2018) - 2 components / 17 metrics

- `cmp_lit_zhang2018_tp_dfb_laser` (laser.heterogeneous, platform other as the liu2025 transfer-printed DFB):
  threshold 18 mA (20 C) / 30 mA (50 C), waveguide-coupled output 2.2 mW at 70 mA (on_chip, loss_breakdown,
  `author_estimate`), SMSR >= 40 dB up to 70 mA, differential resistance 15 ohm at 70 mA, thermal impedance 290 K/W
  (`derived`), 83.3 pm/K (2.5 nm / 30 K, `derived`), 70 pm/mA (3.5 nm / 50 mA, `derived`), lasing around 1550 nm,
  kappa about 167 /cm (kappa L about 5 / 300 um, `derived`), period 477 nm, fill factor 0.75 (duty cycle 75 %,
  definition not stated, D253), grating length 300 um, p-InP mesa 2.35 um, Si etch 180 nm, BOX 2 um.
- `cmp_lit_zhang2018_si_gc` (fiber_chip_coupler.grating, soi): 8 dB per coupler at 1550 nm (printed "maximum coupling
  efficiency of -8 dB"), `author_estimate` (origin not stated, D437).
- Fab empty on both (passive process verbs, no org named; authors across Ghent University - imec, Tyndall and
  X-Celeprint; D80b / D154). No facility. Epitaxy grower not stated.
- Not entered and why:
  - Alignment better than 250 nm (FIB, Fig. 8(c)): lithographic overlay of the III-V mesa on the Si waveguide, not a
    placement of the printed coupon (placement_error_um definition); printing accuracy +/- 1.5 um 3 sigma is cited
    from [21] (rule 3).
  - III-V/Si separation about 35 nm (SiO2 + DVS-BCB, FIB Fig. 8(c)): `gap_nm` not allowed for laser (registry gap).
  - n-InP thickness 240-145 nm, QW region 6.3 um wide, DVS-BCB 20 nm, extra 15 nm SiO2, coupon 40 x 970 um2 on a
    70 um source pitch: in notes / core_material (no fitting laser parameter).
  - P-I curves at 30 / 40 / 50 C (maximum powers) only in Fig. 9(b): not read.
  - Two-step adiabatic III-V/Si tapers: no loss value, no transition row.
- Missing orgs: none (no fab / facility statement).

## lit:foster2011 (Silicon-based monolithic optical frequency comb source, OE 2011) - 2 components / 9 metrics

- `cmp_lit_foster2011_sin_ring_r112` (resonator.ring, sin): loaded Q 3 x 10^5 (1550 nm inferred from the pump), FSR
  204 GHz, R 112 um, ring and bus 1500 x 750 nm.
- `cmp_lit_foster2011_kerr_comb` (laser.comb, sin; D396 cross-note): comb span 725 nm (`derived`, printed window
  1375-2100 nm, "over 75 THz"), > 350 lines, line spacing 204 GHz (`channel_spacing_ghz`, D83b).
- Fab empty: "fabricated as previously described [17]" (passive, cited; D80b). Facility
  `org_cornell_nanoscale_facility` ("performed in part at", p.7). Center for Nanoscale Systems: funding sentence only.
- Not entered and why: comb-line equidistance (10 kHz multi-heterodyne; < 0.5 Hz deviation from symmetry over 115 nm /
  14.5 THz, 3 x 10^-15 relative to the optical frequency): no parameter; simulated GVD Fig. 1(b) printed as D in
  ps/nm/km (not converted to beta2); 300 mW pump power is a condition, no threshold printed.
- Missing orgs: none.

## lit:liu2018c (Double inverse nanotapers, OL 2018; arXiv v1 text) - 5 components / 21 metrics

- All `fiber_chip_coupler.edge`, platform sin, SiO2 clad, lensed fibers. Coupling efficiency is the two-facet
  transmission T2 (scope `fiber_to_fiber`, includes both facets, bus and lensed-fiber transmission); the per-facet
  value is not printed (sqrt(T2) would assume identical facets, not entered).
- `cmp_lit_liu2018c_taper_1d_w80` (subtractive, EBL): TE > 45 % at 1550 nm (text), TM 38 % (Fig. 1(b) read),
  > 30 % over 1500-1630 nm (Fig. 1(e)), tip 80 nm and height ~820 nm (SEM caption), sidewall ~80 deg.
- `cmp_lit_liu2018c_taper_1d_w50_sim` (`row_kind: design`): FDTD TE ~80 % (text), TM 73 % (figure, D454), tip 50 nm,
  height 0.8 um, taper length 300 um (figure labels).
- `cmp_lit_liu2018c_taper_2d_a` / `_2d_b` / `_2d_c` (photonic Damascene, `process_name` "photonic Damascene process
  (ref. 21)"): A TE and TM > 45 % (text), bottom angle 96 deg; B TE 43 % / TM 43 % (Fig. 2(e) peaks); C TM 45 % / TE
  44 % (Fig. 2(e) peaks); bus heights ~820 / ~650 / ~670 nm (Table I, `design_target`).
- Fab `org_epfl` + facility `org_center_of_micronanotechnology`: first-person fabrication (p.1, p.3) and "samples
  were fabricated in the EPFL center of MicroNanoTechnology (CMi)" (p.4; D448, pfeifle2014 / herr2012 precedent).
  LIGENTEC co-affiliation not a fab org.
- Not entered and why: other taper widths of each series (Fig. 1(b), 2(e) points; D165 population rows carry the
  optimum only); Fig. 2(d) height-to-width ratios; ARDE fit (a, b, c; etch rate 0.29 um/min) is a process
  characterization, not a component value; lensed-fiber beam 2.5 um is printed as "waist diameter" (p.2) but
  labelled "radius" in Fig. 1(c): kept only in condition text, no mfd row.
- Missing orgs: none.

## lit:savchenkov2008 (Tunable optical frequency comb with a crystalline WGM resonator, PRL 2008; arXiv text) - 0 rows

- The device is a polished CaF2 whispering-gallery disk, 2.55 mm diameter and 0.5 mm thick, prism-coupled (p.1): a
  discrete bulk crystalline resonator, out of scope (D411; rueda2019 machined LiNbO3 disk and schlieer2012 notes
  precedent). The coupling prisms are bulk optics.
- Not entered for that reason: intrinsic Q ~2.5 x 10^9 and loaded Q 10^9, coupling efficiency > 35 %, mode area
  < 100 um2, comb spacing 25 x m GHz, comb width > 30 THz, 8 / 10 / 50 mW pump levels, SRS at ~9.67 THz, 40 Hz RF beat
  linewidth (p.1-4). The 40 GHz photodiode and spectrum analyzer are setup equipment (rule 13).
- Missing orgs: none needed (OEwaves would be the fab org if the device were in scope; not checked further).

## Judgment calls (for the auditor)

1. zhang2018 2.2 mW: `author_estimate` because the calibrated-out GC term (-8 dB) has no stated origin (D437); the
   merged liu2025 row with the same calibration wording is `derived`.
2. zhang2018 kappa 167 /cm: the kappa L about 5 sentence (Sec. 3.1) is general to the printed coupons; tied to the
   300 um DFB lasers of Sec. 3.2. Delete if the auditor reads it as not device-specific (D159).
3. foster2011 FSR 204 GHz `measured` although the method is not stated (equals the measured comb spacing).
4. liu2018c sidewall angles (80 / 96 deg) `measured`: properties of the fabricated structures, method not stated
   (SEM cross-sections shown).
5. liu2018c 2D-C: the p.2 sentence ">45% coupling efficiency with ~500 nm taper width" names no chip or polarization;
   the Fig. 2(e) peaks were entered instead of a text bound.
6. komljenovic2017 > 13.5 dB tied to the 65-deg-optimized PSO array through Fig. 13 (the 0 / 12 deg variants fall
   below 13.5 dB at large angles); the conclusion sentence itself only says "192 element array".
7. komljenovic2017 design rows at all: theory paper with idealized Gaussian emitters; entered on the fatemi2019
   precedent. If the coordinator prefers to keep abstract array-factor studies out, delete the 4 rows.

## Registry gaps

- `gap_nm` for laser: zhang2018 III-V/Si separation (SiO2 + DVS-BCB) about 35 nm, FIB, p.9 Fig. 8(c). Proposed:
  vertical spacing between a bonded / printed III-V gain section and the underlying Si / SiN waveguide (bonding
  layer + oxide), method in condition.
- `main_lobe_power_pct` (free_space_emitter): komljenovic2017 power in the main lobe (null-to-null) over the total
  radiated power, Fig. 2(b), 5(b), 13 (curves only, no printed value; low priority).
- Comb-line equidistance (laser.comb): foster2011 3 x 10^-15 relative to the optical frequency, < 0.5 Hz over 14.5 THz
  (p.6). Proposed `comb_equidistance_relative` (relative deviation of line positions from a uniform grid, method and
  span in condition).
