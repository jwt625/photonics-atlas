# lit_669 batch report

Papers: absil2015a, xiao2007, barwicz2004, dumon2006. Distilled 2026-12-19. Totals: 11 components, 165 metric rows,
4 attribute rows. `merge_component_staging.py data/_staging/components/lit_669 --dry-run`: 0 errors, no warnings on
this batch. Page-1 titles match the source rows for all four papers; no correction / erratum files. Text layers clean
except xiao2007 Table 1 and equations (read from the page-9 render).

## absil2015a (Optics Express 2015, imec platform paper)

Components 5 / metrics 41 / attributes 4.

- `cmp_lit_absil2015a_gc_te_polysi` (fiber_chip_coupler.grating, soi): 7 rows from the Fig. 3 tables (26 dies):
  IL 2.8 dB mean / 0.2 std per_coupler wafer_prober, peak 1552.8 nm mean / 4.9 std, spread 10.3 nm, 1-dB BW 25.4 nm
  mean / 1.8 std.
- `cmp_lit_absil2015a_mod_mrr_r7p5` (modulator.ring, soi_rib): ER 5.6 / 0.5 dB (n 48), IL 9.4 / 0.7 dB (n 48, scope
  and band unspecified), Q 4812 / 159 (n 57, q_loaded), radius 7.5 um, 150 nm etch, 220 nm Si, 2.0 um BOX. Attributes:
  eo_material, eo_effect, integration foundry_native, substrate.
- `cmp_lit_absil2015a_ge_vpin_type_i / _ii / _iii` (photodetector.ge_waveguide, soi): per type from the Fig. 9 tables
  responsivity mean / std (n 145, 1555 nm, -1 V), dark current mean / std / max (n 145), opto-electrical bandwidth mean /
  std (n 17), absorber length 15 um.
- Fab `org_imec` on all rows ("thank imec p-line for the silicon photonics fabrication", p.10; all authors imec;
  precedent absil2017). process_name "200 mm, 130 nm CMOS fabrication platform" (p.4 as printed). No facility.

Not entered:
- WDM 5-channel double-ring filter (Sec. 4.3, Figs. 4-5): device introduced with the authors' ref. 20 (OFC 2014),
  heater efficiencies 0.21 / 1.09 nm/mW credited to ref. 12, and the Fig. 5 wafer statistics (130 dies: first-channel
  wavelength 1526.2 nm mean / 2.62 nm std / 11.9 nm range; 1-dB BW 1.14 / 0.04 nm; worst crosstalk -16.4 / 2.13 dB;
  worst-channel IL -1.6 / 0.59 dB) credited to ref. 12 in the sentence "...are shown in Fig. 5 [12]" (p.6). The
  0.5 pJ/bit over > 14 nm tuning figure rests on the ref.-12 efficiency and an assumed 28 Gb/s. No component row.
- Ring modulator values in sentences ending in ref. 12 (p.7): modulation efficiency 35.2 pm/V (std 2.8, n 57),
  heater efficiency with undercut 259 pm/mW (std 7, n 42), R1 57.2 ohm / C1 35.6 fF (n 120, Fig. 8), 22 GHz EO
  bandwidth, 28 Gb/s eye (bias -1 V, 1.5 Vpp). Listed in the component notes.
- PD 28 Gb/s for Types I and II (credited to ref. 12); detector yield 97 % (no parameter).
- Fig. 10 multi-lot leakage of vertical Ge/Si diodes of three lengths (text 5.8 / 10.4 / 21.8 um, figure 5.8 / 10.6 /
  21.8 um), "nearly every data point below 50 nA" at -1 V: lengths pooled in one chart and "nearly every" is not a
  bound (sample identity per length not separable). Not entered.
- Intro architecture numbers (13.2 Tb/s, 1.6 Tb/s/mm2, < 20 fF / < 2 fF capacitances, ~0.5 pJ/bit) are cited or
  architecture estimates. SOI thickness 3-sigma < 2.0 nm: wafer property, no component.
- Ranges (max minus min) of the Fig. 3 / 7 / 9 tables are in component notes (no span-only statistic).

Judgment calls / coordinator questions:
1. D408 applied sentence by sentence (the paper is not labelled invited): uncited value sentences and uncited figure
   tables kept (GC Fig. 3, modulator ER / IL / Q, PD Fig. 9); sentences ending in ref. 12 removed. The PD section's
   design sentence cites ref. 12 ("we have designed a 15 um-long ... diode [12]"); under the invited-review refinement
   of D408 the whole PD section would go. Recommendation: keep (journal paper presenting its own wafer statistics; the
   Fig. 9 tables are uncited).
2. The modulator radius sentence cites ref. 17 (Verslegers et al., a device-library paper by other authors), which
   cannot be the source of this imec device; radius 7.5 um and 150 nm etch kept as design_target with a note.
3. Modulator IL 9.4 dB: scope / ref_plane unspecified (the paper does not say what it is referenced to); wavelength not
   printed anywhere for the modulator: band unspecified (not inferred).
4. Fig. 3(b) peak wavelength: N = 26 printed, statistics exclude one outlier: n_samples left empty with a note.

## xiao2007 (Optics Express 2007, Purdue)

Components 2 / metrics 71.

- `cmp_lit_xiao2007_racetrack_p10pi_m0p2` (resonator.ring, soi_strip, test_structure): the P = 10 pi - 0.2 um racetrack
  of the two-resonator perimeter-shift pair (drop port measured on it): 3-dB BW 0.5 nm, drop loss <= 0.5 dB, resonance
  about 1538.5 nm, FSR about 16 nm, round-trip loss about 0.1 dB and Q_i > 20 000 (author_estimate: "calculated", inputs
  not shown; D403), simulated straight-waveguide n_eff 2.605 / 2.361 at 1450 / 1650 nm (w = 500 nm), geometry (R 4.5 um,
  w 500 nm, gap 200 nm, 250 nm Si, 3 um BOX, 200 nm HSQ).
- `cmp_lit_xiao2007_demux_8ch_2nd_order` (wdm.mrr, soi_strip): Table 1 per channel center wavelength, 1-dB and 3-dB
  widths, drop loss (8 x 4 rows), 7 pairwise spacings, 6 adjacent isolations (ge), non-adjacent about 40 dB, mean
  spacing 1.8 nm, FSR about 16 nm, n_channels 8, geometry (R, w, gaps 200 / 400 nm, 100 um pitch, stack).
- Fab `org_purdue_university` ("we used" ICP RIE, EBL in the Birck Nanotechnology Center, all authors at Birck /
  Purdue), facility `org_birck_nanotechnology_center` (p.5). SOITEC wafer in notes. No process_name.

Not entered:
- Perimeter-shift coefficients 0.0225 / 0.0227 / 0.0228 / 0.0227 nm per nm at 1542 / 1558 / 1575 / 1592 nm (Fig. 4,
  p.7) and the ~5.0 nm shift for -0.2 um: no registry parameter (gap below). The 18 % discrepancy to the simulation and
  the 450 nm simulated width (no fabricated device) are in notes only.
- 20-dB bandwidths per channel (1.5-2.6 nm): no parameter (gap below), listed in notes.
- Table 1 fourth isolation entry "<= 20 dB (1-2)" printed in the 7-8 position: pair label conflicts, not entered (D159).
- Reference racetrack (P = 10 pi um): "similar response", no number; no row.
- Simulated dn_s/dlambda (-1.4e-3 / -1.2e-3 per nm) and Sellmeier material indices (cited model): not entered.
- Abstract summaries (0.7 +/- 0.1 nm 3-dB BW, <= 4 +/- 1 dB drop loss, ~40 dB rejection) restate Table 1.

Judgment calls:
5. Table 1 title says "typical channel parameters"; the rows are single-channel measurements of one device in the FSR
   near 1550 nm, so `statistic` is left empty with the wording in notes (not `typical`). Recommendation: keep.
6. Table 1 isolation printed "<= 30 dB" etc.; text says crosstalk <= 30 dB and isolation over 30 dB: entered as
   crosstalk_adjacent_db with qualifier ge, printed form in notes.
7. The two-resonator pair is classed `resonator.ring` (perimeter-series calibration structure, D400) although the
   paper calls it a two-channel dropping filter; the 8-channel device is `wdm.mrr`.

## barwicz2004 (Optics Express 2004, MIT)

Components 2 / metrics 21.

- `cmp_lit_barwicz2004_mrr3_adddrop` (wdm.mrr, sin): drop loss 3 dB, FSR 24 nm, 1-dB BW 88 GHz, in-band rejection
  7.5 dB (extinction_db), post-fabrication simulated Q 22 000 (bend loss only) / about 10 000 (outer rings) / about
  13 000 (central ring) as q_intrinsic `simulated` (wavelength 1568 nm inferred from the Fig. 3 passband), outer radius
  7.3 um, gaps 60 / 268 nm (Fig. 2 caption, design_target: design or measured not stated), measured 314 nm SiN, 440 nm
  etch, 2.53 um SiO2.
- `cmp_lit_barwicz2004_sin_wg` (waveguide_platform.straight, sin): Fabry-Perot loss <= 3.6 dB/cm (measured, method
  unspecified), 2.1 dB/cm stitching contribution (simulated), < 1.5 dB/cm roughness + absorption (author_estimate:
  measured bound minus simulated term), measured indices 2.217 (SiN) / 1.455 (SiO2) at 1550 nm, measured stack.
- Fab `org_mit` (borderline: "our fabrication process", all authors MIT RLE; precedent barwicz2006a). Raith 150
  troubleshooting thanks = staff thanks, no facility. Pirelli = funding.

Not entered: design targets (40 GHz passband, 24 nm FSR objective, uncoupled Q about 30 000, intended 13 dB rejection),
9 dB rejection without mismatch (simulation attribution), 22 GHz ring frequency mismatch and 43 GHz CIFS (no
parameter), 7 dB/90 deg TE1 bend loss (simulated, mode-specific), waveguide widths (1050 / 850 / 650 nm, assignment to
this filter not stated), 50 nm minimum gap and 5 / 20 nm width errors (process capability, no component).

Judgment call 8: drop-loss row has no wavelength column (not required); the passband position (about 1568 nm, L band
edge although the design targets the C band) is in the condition. Waveguide loss rows use C band inferred from the
design statement (p.3).

## dumon2006 (Optics Express 2006, Ghent University - IMEC)

Components 2 / metrics 32.

- `cmp_lit_dumon2006_awg_4x4_250ghz` (wdm.awg, soi): fiber-to-fiber IL 12.5 dB best channels (pigtailed, measured),
  AWG IL <= 3.5 dB de_embedded (author_estimate: compensation values not printed, paper calls it uncertain), crosstalk
  12 dB (sidelobe level, crosstalk_db), spacing 250 GHz, FSR 1025 GHz, 4 x 4 ports, footprint 65875 um2 (derived from
  425 x 155 um), Fig. 2 design table (10 arms, order 113, delay 71.36 um, focal length 21.83 um as fpr_length_um, 500 nm
  wires, 1.5 um apertures, 220 / 190 nm aperture gaps), bend radius 3 um, etch 220 / 70 nm, stack.
- `cmp_lit_dumon2006_gc_shallow` (fiber_chip_coupler.grating, soi): theoretical 46 % / 46 nm 1-dB BW (simulated),
  13 dB fiber-to-fiber through the 2.4 mm alignment waveguide (measured), about 24 % per coupler with air gap and <= 35 %
  with glue (author_estimate), TE/TM extinction about 20 dB as pdl_db (hu2021 precedent), 8 deg fiber, 250 um pitch,
  70 nm etch, 750 nm oxide.
- Fab `org_imec` (borderline: thanks to the operators of the IMEC Si pilot line for processing the SOI devices, p.6;
  names the processing place, D448 / D84b). process_name "248 nm deep UV lithography, 200 mm SOI (CMOS-based
  processes)" in the dumon2005 style.

Not entered: 2.4 dB/cm wire loss and 0.01 dB bend loss (cited refs. 6 and 9), earlier 8 dB AWG (ref. 8), < 1 dB
non-uniform grating (ref. 12), about 0.5 dB alignment-waveguide loss (estimate of unstated origin), Fig. 2 table
"FSR 250 GHz" (conflicts with the text's 1 THz design FSR / 250 GHz spacing; note only), the commercial fiber-array
connector (no isolated performance; vendor not named), die 2 mm2.

Judgment call 9: the -12 dB "sidelobe level (crosstalk)" is entered as crosstalk_db (type not stated) rather than
slsr_db; the paper itself calls it crosstalk.

## Missing fab / facility orgs

None. All orgs map: org_imec ("imec p-line", "IMEC Si pilot line"), org_purdue_university,
org_birck_nanotechnology_center, org_mit. Wafer supplier SOITEC (xiao2007 p.5) is a note only.

## Registry gaps

- `perimeter_shift_coefficient` (nm/nm), resonator / wdm: resonance-wavelength shift per change of resonator
  perimeter, from a linear fit over a perimeter series; xiao2007 0.0225-0.0228 (p.7, Fig. 4).
- `bw_20db_nm` (nm), wdm / reflector: full width at -20 dB; xiao2007 Table 1 (1.5-2.6 nm per channel).
- `yield_pct` (%), any class: fraction of devices on a wafer meeting the paper's functional criterion; absil2015a
  Ge WPD 97 % (p.9).
- `resonance_mismatch_ghz` (GHz), wdm / resonator: resonance-frequency offset between coupled resonators of one filter
  (fit or design); barwicz2004 22 GHz (p.5); coupling-induced frequency shift 43 GHz (p.6, FDTD) as a condition variant.
- Span-only statistic: wafer tables print range = max minus min without the end points (absil2015a Figs. 3, 7, 9);
  a `statistic: span` value would hold it.
