# lit_420 batch report

Distilled 2026-12-04. Papers: lit:park2024, lit:espinola2005, lit:luo2019, lit:guha2017. Page-1 titles match the
source rows for all four (park2024 and luo2019 are arXiv v1 preprints of the journal papers; espinola2005 and
guha2017 are the publisher PDFs). No `low_text` or garbled flag; values cross-checked on the page renders
(guha2017 p.2-3, luo2019 p.2-3, park2024 p.2-3, espinola2005 p.8).

Totals: 14 components, 86 metric rows, 8 attribute rows (one modulator row). Dry-run merge: 0 errors (the 3 warnings
belong to other papers' merged rows).

## lit:park2024 (Science Advances 2024, squeezed light from an integrated TFLN OPO)

8 components / 42 metric rows / 8 attributes.

| component | class | metrics |
|---|---|---|
| cmp_lit_park2024_ppln_shg_diag | frequency_converter.shg (test structure) | 1000 %/W, length 6.5 mm, cross-section (4) |
| cmp_lit_park2024_ppln_shg_1cm | frequency_converter.shg | about 600 %/W at 1544.4 nm, length 1 cm |
| cmp_lit_park2024_racetrack | resonator.ring | Qi 950k, QL 550k, line widths 2.84 / 2.73 / 0.9 pm, FSR 50 pm and 5.7 GHz, 41.7 pm/K, length, coupler 120 um / 1 um, cross-section, cladding |
| cmp_lit_park2024_opo | frequency_converter.other | threshold 50 mW FH and 25 mW SH, OPO output about 9.3 uW (Fig. 2(a)), OPA length |
| cmp_lit_park2024_dbs | wdm.other | 0.27 dB (94 +/- 2 %), 400 um, 1 um gap |
| cmp_lit_park2024_tbs_mod | modulator.mzm | Vpi about 35 V dc at 1520 nm, VpiL 8.75 V cm (derived), electrode 2.5 mm, Au 0.1 um, film, width, etch |
| cmp_lit_park2024_lensed_fiber_facet | fiber_chip_coupler.edge | 32 % at 1550 nm, 30 % at 780 nm per facet |
| cmp_lit_park2024_gc | fiber_chip_coupler.grating | design 1550 nm, about 27 deg |

Not entered and why:
- Squeezing 0.55 dB, anti-squeezing 1.55 dB (p.1, p.5, Fig. 3(c)), squeezing spectra 60-140 MHz (Fig. 4(a)), power
  sweep (Fig. 4(b)): no registry parameter (registry gap below). Projected 16 / 23 dB (Fig. S8): projection.
- Gain/loss ratios 0.62 / 0.88 (Fig. 2(b)): estimated from the line widths; no parameter (line widths entered).
- "Peak SHG response near 1543 nm" (p.7): the sentence does not say which waveguide (diagnostic or circuit SHG);
  not entered on either row (notes).
- 3000 %/W/cm2 (inferred improvement) and 4000 %/W/cm2 (theory, cited ref. 23): projection / cited.
- Qint 1e7 "on the same platform" (cited ref. 46); 100 Hz laser linewidth (manufacturer value, setup equipment);
  aspheric-lens insertion loss > 20 %, photodiode QE about 75 %, 70 % output-to-detector transmission (setup).
- LO phase shifter and BHD beamsplitter: no value printed (0-50 V sweep only); no rows.
- Waveguide-to-electrode gap 2.15 um: `electrode_gap_um` is the signal-to-ground gap, which is not printed; notes.
- Escape efficiency: not printed as a number.
- 25 mW on-chip SH from the SHG section at the threshold point: entered once, as the SH-referred OPO threshold
  (author_estimate), not again as SHG output power.

Orgs: fab org_stanford_university (author contributions p.21: T.P. and H.S.S. designed and fabricated the device);
facility org_stanford_nano_shared_facilities (acknowledgements p.21, "Stanford Nano Shared Facilities (SNSF)", as
printed). NTT Research co-author credited only with developing the process: not fab. No missing orgs.

## lit:espinola2005 (Optics Express 2005, C-band FWM wavelength conversion in Si photonic wires)

2 components / 12 metric rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_espinola2005_si_wire_fwm_4p2mm | frequency_converter.other | 0.79 % (-21 +/- 3 dB, derived), simulated 1.0 % (-20 dB) and 0.01 % (-40 dB, counterpropagating), idler about 5.7 uW (Fig. 6(a)), length 4.2 mm, 445 x 220 nm, BOX 1 um |
| cmp_lit_espinola2005_si_wire_wg | waveguide_platform.straight | 3.5 dB/cm TE at 1550 nm (author_estimate), 445 x 220 nm, BOX 1 um |

Not entered and why:
- Phase mismatch 0.6 / 41 / 600 cm-1, conversion offsets 21.6-108 GHz, signal range 1545.5-1555.5 nm: no parameter
  (notes). Sidewall roughness "< 3 nm": statistic not stated (registry excludes unstated statistics).
- n2 and Aeff 0.06 um2 (cited model inputs); CARS -50 dB (another group's work, ref. 9).
- Inverse-taper / polymer mode converters: no performance value; no row.

Orgs: fab org_ibm_watson ("fabricated using the ... E-beam and CMOS process line at the IBM TJ Watson Research
Center", p.5). `process_name` left empty: the printed wording names no node or flow. No missing orgs.

## lit:luo2019 (Phys. Rev. Applied 2019, SHG in a z-cut LN microring with modal phase matching)

3 components / 23 metric rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_luo2019_ring_r50 | resonator.ring | QL 1.4e5 (1547.10 nm, TM00) and 9e4 (773.55 nm, TM20), line widths 11 / 9 pm, notch depths 20 / 7.7 dB (derived from coupling depths 99 / 83 %), R 50 um, bus width / gap / coupling length (approx, design), film, Fig. 1(b) cross-section, BOX |
| cmp_lit_luo2019_ring_shg | frequency_converter.shg | 1500 %/W measured, 30000 %/W calculated (simulated), FF / SH resonance wavelengths, DFG 480 pW and -53 dB (as %, derived) |
| cmp_lit_luo2019_lensed_fiber_facet | fiber_chip_coupler.edge | 6.9 dB per facet (FF), 11.4 dB per facet (SH) |

Not entered and why:
- Simulated phase-matching width about 690 nm (straight-waveguide simulation; the fabricated ring width is not
  printed): notes only. Simulated -3 nm / nm phase-matching sensitivity: no registry parameter.
- d33 = 27 pm/V (material value). FSR: not printed (only readable off Fig. 2(a) ticks).

Orgs: fab org_university_of_rochester ("Our device fabrication ... similar to that of our previous work", p.1; all
authors Rochester); facility org_cornell_nanoscale_facility + org_cornell_center_for_materials_research
(acknowledgments p.4, "performed in part at"). No missing orgs.

## lit:guha2017 (Optica 2017, GaAs disk resonator with Q of 6e6)

1 component / 9 metric rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_guha2017_gaas_disk_r4p5 | resonator.disk | QL 2.83e6 / 3.02e6 (doublet, Fig. 5(a) labels), Qi 5.9e6, intrinsic line width 0.26 pm, 84 pm before / 36 pm after ALD (TE p = 5), notch 2.2 dB (40 % contrast, derived), R 4.5 um, 200 nm |

Not entered and why:
- 3.4 um radius disk (Fig. 3(c,d)): only a thermo-optic resonance drag (1.914 nm before, 261 pm after ALD at 188 uW);
  no registry parameter, so no row (geometry alone is not a row).
- Q-enhancement factors 1-6 vs radial order (Fig. 4), 2.3-fold intrinsic-loss and 7.7-fold absorption reduction,
  photoluminescence decay times 7.7 -> 18 ps and 20-fold luminescence gain after nitridation: no parameter.
- Bending-loss Q > 1e8 for disks a few um in radius (p.2): simulated radiation-limited Q, no parameter.
- Q = 5e5 of untreated disks: the authors' earlier result (ref. 29), cited.
- Fig. 2 spectrum FSR: not labelled (scale reading only).

Orgs: fab empty (electron-beam lithography and wet etching stated without a fabricating org; authors at seven
organizations); no facility statement. Two epitaxial wafers A and B, grower not stated. No missing orgs.

## Judgment calls for the auditor

1. park2024 diagnostic SHG 1000 %/W entered `author_estimate`: the on-chip powers rest on coupling efficiencies the
   paper obtains "assuming negligible measurable propagation loss" (p.7). The merged stokowski2023 diagnostic
   waveguide (same group and platform) kept its 1000 %/W/cm2 as `measured`; one of the two should change if the
   auditor reads the cases as equal.
2. park2024 diagnostic waveguide length 6.5 mm (p.7) entered although p.9 attributes the 1000 %/W to "a 1-cm-long
   PPLN waveguide on our chip"; both readings in notes. Alternative: leave length empty.
3. park2024 tunable beamsplitter classed `modulator.mzm` (EO 2x2 MZI with a dc electrode on one arm, Vpi printed),
   attributes drive single_ended / vpi_convention mzm_single_arm / electrode_type lumped. Alternative: `modulator.other`
   (EO switch / tunable splitter). VpiL 8.75 V cm is our product (35 V x 0.25 cm, derived).
4. park2024 racetrack and OPO, and luo2019 ring and SHG, are two rows each (resonator + frequency_converter, one
   physical device per class, cross-noted), following the akin2024 split; mckenna2022 kept its Qs on the OPO row only.
5. park2024 Qi 950k entered `measured`: the coupling regime is determined from the data (VNA phase response fit,
   p.8, Fig. S4(b)), not assumed.
6. park2024 OPO threshold entered twice: 50 mW FH into the SHG section (measured, Fig. 2(a)) and 25 mW SH
   (author_estimate, inferred from the SHG efficiency).
7. espinola2005 platform `soi_strip` from "photonic wire" with a 220 x 445 nm cross-section; the paper does not use
   the word strip. Propagation loss 3.5 dB/cm `author_estimate` (method and origin not stated).
8. espinola2005 dB efficiencies stored as `power_conversion_efficiency_pct` (FWM precedent ding2022): -21 dB -> 0.79 %
   derived; simulated -20 / -40 dB stay simulated after conversion.
9. luo2019 bus width, gap, coupling length `design_target` with qualifier approx: the text says "later device
   characterization shows" these values give good coupling, without saying they were measured; Fig. 1(b) simulation
   cross-section (550 nm etch, 50 nm slab, 75 deg) entered as the ring's design geometry.
10. guha2017 Fig. 3(a,b) and Fig. 5 values on one 4.5 um disk row (same design; whether the same physical disk is not
    stated); treatment state in each condition. Resonance wavelengths read off figure axes with `wavelength_inferred`.
11. luo2019 DFG 480 pW and -53 dB ref_plane left empty (the generated power's plane is not stated; the pumps are
    "on chip").

## Registry gaps

- `squeezing_db` / `antisqueezing_db` (frequency_converter, amplifier.parametric): measured quadrature noise below /
  above shot noise at the stated analysis frequency, pump power and detection (on-chip or after loss), positive dB.
  park2024: 0.55 dB / 1.55 dB at 20 mW on-chip FH into the SHG section, 58-60 MHz, TEC 43.4 C (p.5, Fig. 3(c)).
- `thermo_optic_shift_nm` (resonator): thermal drag of a resonance at a stated input power. guha2017: 1.914 nm before
  vs 0.261 nm after ALD at 188 uW, 3.4 um disk, TE p = 3 (p.3 Fig. 3(c,d)).
- `q_radiation` (resonator): bending / radiation-limited Q from simulation. guha2017: > 1e8 (p.2).
- `phase_matching_sensitivity_nm_per_nm` (frequency_converter): shift of the phase-matched pump wavelength per nm of
  width. luo2019: about -3 nm per nm (simulated, p.4).
- `gain_to_loss_ratio` (frequency_converter, OPO below threshold): park2024 0.62 / 0.88 (p.3 Fig. 2(b)).
