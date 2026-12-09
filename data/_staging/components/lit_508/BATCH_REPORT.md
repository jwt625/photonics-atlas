# lit_508 batch report

Papers: lit:pasquazi2011, lit:cheng2012, lit:pasquazi2010, lit:bouwmeester1997, lit:spillane2003. verified_on 2026-12-08.
Totals: 9 components, 55 metric rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_508
--dry-run`: 0 errors (+9 components, +55 metrics; the 5 warnings belong to merged rows of other papers).

Source identity (page 1 checked):
- pasquazi2011: arXiv 1404.5364 copy titled "Phase-sensitive optical pulse characterization on a chip via Spectral
  Phase Interferometry for Direct Electric-Field Reconstruction (SPIDER)"; same authors and content as the listed
  Nature Photonics 2011 paper "Sub-picosecond phase-sensitive optical pulse characterization on a chip" (manuscript
  version with a different title; journal version not read). `garbled_text_layer` pages 8-9 are the Methods equations;
  nothing was taken from them.
- cheng2012: IEEE Photonics Journal 4(5) 2012, the listed work. Clean text.
- pasquazi2010: Optics Express 18(8) 7634 (2010), the listed work. Clean text.
- bouwmeester1997: arXiv 1901.11004, the authors' manuscript of the Nature 1997 paper (header "Dated: December 11, 1997",
  posted to arXiv later); same title and authors; kept as the listed work, journal version not read.
- spillane2003: PRL 91, 043902 (2003), the listed work. Clean text.
No correction or erratum; no file is another paper.

## lit:pasquazi2011 (0 components / 0 metrics)

FWM-based X-SPIDER pulse characterization in the authors' 45 cm high-index doped silica (Hydex) spiral. Nothing entered:
- Spiral waveguide properties (gamma 220 W-1 km-1, linear loss < 6 dB/m, no nonlinear loss up to 25 GW/cm2, anomalous
  dispersion 1300-1600 nm; p.4, p.11 Methods): cited to refs. [25, 26, 28], ref. [28] being lit:pasquazi2010 (same device).
- Instrument figures of merit (PUT peak power < 100 mW, bandwidth > 1 THz (-10 dB widths 1.15 / 1.05 / 1.1 THz), time
  window up to ~100 ps, TBP > 100, dispersion sensitivity equivalent to 50 cm of SMF, phase error < 5 %, input pulse
  energy < 5 pJ / < 10 pJ; p.2, p.5-7): system-level pulse-measurement metrics with no registry parameter; the chip
  itself reports no conversion efficiency or other component value.
- Fab: "S.T.C. and B.E. designed and build the sample" (p.12 author contributions); Chu is at Infinera and City
  University of Hong Kong, Little at Infinera. Not used (no rows).

## lit:cheng2012 (4 components / 35 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_cheng2012_smw_straight | waveguide_platform.straight | 3.0 / 3.5 / 3.3 dB/cm at 2750 nm (three samples, cutback, best flagged); W 1000 nm, Si 340, etch 240, slab 100 nm, BOX 2.0 um; release holes 500 x 1000 nm; gamma ~3 /W/m (simulated) |
| cmp_lit_cheng2012_smw_bends | waveguide_platform.bend | per-90 deg bend loss at R 5 / 7 / 9 / 11 / 15 / 20 / 40 um (Fig. 6(a) read, per 360 deg / 4); width |
| cmp_lit_cheng2012_smr_r10 | resonator.ring | Q ~10,000, ER ~13 dB, FSR ~8.6 nm at 1584.6 nm (TE); fitted neff 2.796; round-trip loss 0.0987 dB and power coupling 3.61 % (author_estimate); R 10 um, gap 100 nm, width 500 nm (Fig. 7(d) label), Si 340, etch 240 |
| cmp_lit_cheng2012_smr_race_r250 | resonator.ring | Q ~8100 at 2750 nm (thermal-tuning method, author_estimate); FEM group index 3.89; R 250 um, Lc 40 um, gap 600 nm |

Fab empty on all rows (see judgment calls). No facility (acknowledgment lists grants only). SOI wafer from SOITEC Inc.
in notes (material supplier).

Not entered:
- Confinement factor ~70 % of the TE11 mode (p.8): region not stated.
- Fig. 2-3 design study: simulated strain, bend loss vs radius (Fig. 2(d)), dispersion and gamma of other
  cross-sections (H1 600 / 1400 nm, W 1500-2400 nm; p.5-7): design exploration, not the fabricated devices; no design
  rows created.
- Resonant temperature period 7.9 C and dip FWHM 2.2 C of the racetrack (p.9, Fig. 8): no registry parameter; in notes.
- Hole spacing L1 2.0 um, hole-to-rib distance W1 2.5 um, W3 4.0 um (p.7): no matching parameter; spacing / distance in
  core_material.
- Focusing SWG grating couplers: design cited (ref. [22]), no own value.
- Predicted < 1 dB/cm (ref. [8]), 13 dB/cm of proton-beam-written waveguides, 0.3 dB/cm SOI (ref. [16]): cited.

## lit:pasquazi2010 (4 components / 17 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_pasquazi2010_spiral_45cm | waveguide_platform.straight | 2.7 dB overall propagation loss (de_embedded, author_estimate); < 0.06 dB/cm (author_estimate); gamma 0.22 /W/m (author_estimate); length 45 cm; footprint 2.5 x 2.5 mm |
| cmp_lit_pasquazi2010_fiber_pigtail | fiber_chip_coupler.edge | 1.5 dB per facet (measured, stated directly) |
| cmp_lit_pasquazi2010_spiral_opa | amplifier.parametric | on/off gain +15 dB (measured), net +12.3 dB (author_estimate), 0 dB gain threshold 17 W, gain bandwidth ~200 nm (criterion +5 dB), length |
| cmp_lit_pasquazi2010_spiral_fwm_wc | frequency_converter.other | on/off conversion +16.5 dB (4467 %, derived), net +13.7 dB (2344 %, author_estimate); idler wavelengths 1578 / 1565 / 1547 nm; length |

Fab empty: passive process sentence with no org (p.3); authors at INRS-EMT, Infinera Corp., CUDOS / University of
Sydney. No facility (grant acknowledgments only). The paper does not name the glass (Hydex) or its supplier.

Not entered:
- beta2 0 to -20 ps2/km (TE) and the TM anomalous range: "Measurements of dispersion in this device [21,23]" (p.3),
  cited; beta3 -0.3 ps3/km estimated from the same refs (p.3): rests on cited data.
- No nonlinear loss up to 25 GW/cm2 and 2 um2 effective area (p.3): "in our device [21]", cited.
- Fitted beta5 about 1e-2 ps5/km (p.7-8): no registry parameter.
- Core index 1.7 at 1550 nm (p.3): printed with refs. [19-22] attached; kept in core_material only.
- Cross-section 1.45 x 1.50 um: which number is the width is not stated (core_material only, as for the merged
  ferrera2021 rows).
- "+5dB gain" at the gain edge (pump 1550 nm, signal 1475 nm, up to 46 W; p.7): signal vs idler not stated, used only as
  the gain-bandwidth criterion. Theoretical CW gain lobes > 50 nm at -10 dB (Fig. 2(b)): simulated, not entered.
- "over a wavelength range of 100nm" (abstract) for the +15 / +16.5 dB results is the signal-idler spacing (1480 ->
  1578 nm), not a bandwidth; not entered.
- Dual-pump cascaded FWM (1.2 W / 2.4 W, Fig. 4): no efficiency printed.

## lit:bouwmeester1997 (0 components / 0 metrics)

Free-space quantum-teleportation experiment: UV-pumped nonlinear down-conversion crystal, bulk beam splitter and polarizing beam
splitters, 4 nm interference filters at 788 nm, single-photon detectors. All discrete bulk optics and setup
instruments; no integrated or fiber-coupled passive component (atlas scope: bulk parts and measurement equipment are
not rows). Nothing entered.

## lit:spillane2003 (1 component / 3 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_spillane2003_microsphere_d65 | resonator.disk | Q > 1e8 at ~1550 nm (linewidth, q_loaded); critical-coupling gap 910 nm (2 um taper); radius 32.5 um |

Fab empty (no fabrication statement for the spheres; tapers described generically with refs. [13, 14]); no facility
(acknowledgment lists DARPA, Caltech Lee Center, NSF: funding, not facilities).

Not entered (the paper's main result has no registry parameter, see registry gaps):
- Fiber-taper coupling ideality: 65 um sphere, 2 um taper, lower bound at contact 99.97 % (lowest data point) and
  99.99 % (fit to the whole data set) (p.3-4, Fig. 3); 67 um sphere, ideality at contact > 99.98 % / 99 % / 88 % for taper
  diameters about 1.2 / 1.35 / 1.65 um (SEM), and 98 % at 2 um gap / 13 % at 1.5 um gap (p.3, Fig. 2).
- Maximum overcoupled transmission 99.95 % (p.3); radiation-mode coupling power loss < 0.05 % (p.3); 0.1 um and 0.5 um
  shifts of the critical point (p.3); coupled-mode calculation agreement within 10 % (p.3).
- No fiber-taper coupler row and no 67 um sphere row: geometry only (taper diameters, sphere diameter) once ideality is
  excluded.

## Judgment calls for the auditor

1. cheng2012 fab empty: "designed and fabricated on a commercial SOI wafer" is passive (p.3) and "our fabricated
   devices" (p.7) is possessive, not an explicit statement that the authors fabricated them; all authors at CUHK
   (org_chinese_university_of_hong_kong exists). If the auditor reads "our fabricated devices" as a first-person
   fabrication statement, fab = org_chinese_university_of_hong_kong on all four rows.
2. cheng2012 bend losses: seven values read off Fig. 6(a) (marker centres located on the 1064 x 913 embedded image,
   axes calibrated on the tick marks; 20.8 px/dB, 8.94 px/um; read +/- 0.1 dB), divided by 4 because each structure
   carries 360 deg of bends. Radii (5, 7, 9, 11, 15, 20, 40 um) are the plotted x positions, not printed. R 40 um
   stored as 0 (approx).
3. cheng2012 SMR R 10: round-trip loss and power coupling from the printed fit parameters a / |t| stored
   `author_estimate` (single all-pass resonance, regime not determined); neff 2.796 stored `measured` (fit parameter).
   Ring width 500 nm comes from the FEM mode-profile label (Fig. 7(d)), `extracted_from_figure`.
4. cheng2012 race Q ~8100 `author_estimate` (Eq. (3) uses the FEM group index) and `q_loaded` (dip FWHM).
5. cheng2012 cutback values: polarization left empty (TE is stated for the bend measurement and the resonators, not with
   the cutback values).
6. pasquazi2010 < 0.06 dB/cm and 220 W-1 km-1 (p.3) carry no explicit citation, but the same sentence cites ref. [21]
   for the nonlinear loss and the platform intro cites refs. [18-22]; entered `author_estimate` (origin not stated).
   If the auditor reads them as reproduced from the authors' earlier work on this device, delete wg m2 / m3.
7. pasquazi2010 2.7 dB overall propagation loss: scope `de_embedded` (pigtails excluded), `author_estimate`; the net
   gain 12.3 dB and net conversion 13.7 dB inherit `author_estimate`. Printed 13.7 vs 16.5 - 2.7 = 13.8 noted.
8. pasquazi2010 pigtail 1.5 dB/facet `measured` (stated directly, no arithmetic shown).
9. pasquazi2010 gain bandwidth ~200 nm entered `measured` from the abstract claim ("minimum gain of +5dB over ... 200nm")
   and p.3 ("almost 200nm (signal to idler)"); how the span is counted is not broken down. Alternative: delete and keep
   in notes.
10. pasquazi2010 conversion efficiency wavelength = signal (1480 nm), as on the merged foster2006 / lamont2008 FWM rows;
    idler wavelengths in separate center_wavelength_nm rows.
11. pasquazi2010 platform `glass` and the glass left unnamed (the paper does not name Hydex; merged ferrera2021 /
    wu2018c precedent for the platform value).
12. spillane2003 microsphere `resonator.disk`, platform `silica` (merged microsphere precedents); Q > 1e8 `q_loaded`;
    critical gap 0.91 um stored as gap_nm 910 `derived` (unit conversion of a fitted, measured value).

## Missing fab / facility orgs

None: no row has a fab or facility statement that names an org.

## Registry gaps

- `coupling_ideality_pct` (proposed; fiber_chip_coupler, resonator, chip_chip_coupler): "power coupled into the
  desired waveguide mode divided by power coupled into all modes (waveguide and radiation) at the resonator-waveguide
  junction, %; gap / contact and taper size in condition". Skipped values: spillane2003 > 99.97 % / > 99.99 % at
  contact (2 um taper, 65 um sphere; p.3-4, Fig. 3) and > 99.98 % / 99 % / 88 % at contact (1.2 / 1.35 / 1.65 um tapers,
  67 um sphere; p.3, Fig. 2).
- Thermal-tuning resonance period / width in temperature (cheng2012 7.9 C and 2.2 C, p.9 Fig. 8): no parameter;
  probably not worth a key (notes suffice).
- Pulse-characterization (time-bandwidth product, measurement window) figures of merit (pasquazi2011): system-level, no
  key proposed.
