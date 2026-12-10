# Batch lit_541 report

Distilled 2026-12-09. Papers: lit:hu2025c, lit:huffman2018, lit:kang2014, lit:moreira2013, lit:doerr2011b, lit:zaoui2013.
Totals: 30 components, 194 metric rows, 8 attribute rows. `merge_component_staging.py --dry-run`: 0 errors, no warnings
for this batch. Page-1 titles of all six cached texts match their source rows; hu2025c is the arXiv copy (2411.02734) of
the Nature Communications paper, main text only (no supplement in the copy). No text looked interleaved enough to need
renders for values, but every table / figure value was read from the page renders (doerr2011b symbols lost in the text
layer, huffman2018 Tables I-III, zaoui2013 Fig. 1, hu2025c Fig. 2(e) cross-section).

## lit:doerr2011b (4 components, 25 metrics)

- `mcf_pol_div_gc` (fiber_chip_coupler.grating): SSMF-to-PD insertion loss < 9.8 dB and PDL < 2.9 dB (device_total,
  whole receiver path; the paper says the loss is dominated by the grating coupler), inter-core crosstalk > 40 dB,
  core-to-grating placement range 0-1.6 um (n = 7), peak wavelength ~1500 nm, geometry (770 nm pitch, 15 grooves,
  220 nm Si, 170 nm as-fabricated groove depth, ~10 deg fiber, 11 um grating width, 7 gratings), MCF MFD 9.3 um
  (specification).
- `mzi_demux_te`, `mzi_demux_tm` (wdm.cascaded_mzi): design 20 nm channel spacing (author_estimate), 2 channels. Two rows
  because the paper says the left (TE) and right (TM) MZIs are designed differently.
- `ge_pd` (photodetector.ge_waveguide): dark current 170 nA at -1 V, QE ~70 % (from "~0.7", derived), estimated 7 GHz
  bandwidth (author_estimate), 10 Gb/s open eye, 5 Gb/s BER < 1e-9 at -0.5 V, Ge thickness 850 nm, 125 um GSG pitch,
  14 PDs.
- Not entered: 2.8 dB grating loss "according to [6]" with a mirror (cited), < 6 dB future loss (projection), PD
  absorber length / width (printed "8 um x 21 um x 0.85 um" without saying which is length), MCF lattice 38 +/- 0.2 um
  (fiber, not a component; in condition text), 40 ps path delay difference (note).
- Fab: org_astar_ime borderline (acknowledgment thanks two Institute of Microelectronics staff "for discussions and
  fabrication", p.3), same treatment as the merged doerr2010 / doerr2011a rows.

## lit:zaoui2013 (5 components, 37 metrics)

- `te_gc_600nm`, `tm_gc_890nm` (fiber_chip_coupler.grating): Fig. 1 couplers, ~1.6 dB peak, 1-dB bandwidth 48 / 36 nm,
  peak wavelength read off Fig. 1 (~1537 / ~1555 nm, extracted_from_figure), period.
- `psgc_660nm` (fiber_chip_coupler.grating, measured device): 2.0 dB TE at 1559 nm, 2.3 dB TM at 1551 nm, 2.4 dB both
  at 1552 nm (all derived: Eq. (1) removes waveguide, taper and output-grating losses measured on separate structures),
  1-dB bandwidths 29 / 23 nm, ER > 25 dB over 60 nm (crosstalk_db, as for the merged PSGC rows), ~3.8 dB expected at a
  fixed fiber position (author_estimate), geometry incl. Si 240 nm "determined after the process" (measured, method not
  stated).
- `psgc_640nm_design` (design): simulated 3.1 dB at 1550 nm (common 1.2 um offset), 0.7 / 1.1 dB maxima, ER > 25 dB over
  75 nm.
- `psgc_nonuniform_design` (design): simulated 1.1 dB, 1-dB bandwidth > 40 nm, ER > 20 dB over > 72 nm, 15 periods
  (Table I widths in notes).
- Not entered: total 1.2 dB penalty attributed to Si thickness and width (explanation, no component scope); output
  gratings (600 / 930 nm) and tapers (no values printed).
- Fab empty: "fabricated on an SOI wafer using a standard CMOS technological process [10]" names no org; all authors at
  the University of Stuttgart. Grant from Stuttgart Center of Photonic Engineering is funding, not a facility.

## lit:moreira2013 (4 components, 24 metrics)

- `sin_60nm_wg` (waveguide_platform.straight, 1 m spiral, OFDR): 1.01 dB/m at 1550 nm and 0.57 dB/m at 1591 nm (dB/cm,
  derived), simulated group index 1.49, stack geometry, 5 mm minimum bend radius.
- `to_mzi_switch` (switch_fabric.other, D158 single 2x2 element): isolation 19.3 dB at 36 C, 6.8 dB at room temperature,
  cross-path 34.3 dB (Fig. 3 label), 260 mW turn-on power (p_pi_mw), cross / through losses 1.9 / 1.7 dB (model inputs
  of the Fig. 5 simulated curve, author_estimate), NiCr stack thickness 74 nm (derived).
- `4bit_ttd` (switch_fabric.other, as the merged wang2017e switchable delay line): measured max delay 12.35 ns and 0.85 ns
  resolution (group_delay_ps, derived from ns), nominal 12.00 ns (simulated), fiber-to-fiber IL 11.8 / 13.5 dB (mean of
  10, with std rows 0.6 / 0.5), total length 2.407 m, footprint 4.5 x 8.5 cm.
- `cleaved_facet` (fiber_chip_coupler.edge): 1.5 dB per facet, model input of the Fig. 5 curve (author_estimate).
- Not entered: "0.8 dB for loss" model input (what it covers is not stated), millisecond switching (expectation), 0.91 dB
  coupling and < 0.1 dB/m with 50 nm cores (ref. [8]), waveguide width (not stated).
- Fab empty (passive "was fabricated", all authors UCSB, no facility named).

## lit:kang2014 (3 components, 14 metrics)

- `interlayer_gc_n20` (waveguide_platform.transition, measured): coupling efficiency 83 % at 1590 nm (derived:
  transmittance minus mean same-layer reference transmittance), 3-dB bandwidth > 40 nm (source-limited), 1 um layer gap,
  geometry.
- `interlayer_gc_n21` (waveguide_platform.transition; N = 21 lies in the fabricated N = 18-26 set, only simulated values,
  D80e): 90 % (3-D FDTD), < 0.5 dB for 1 um in-plane misalignment, back reflection < -23 dB, grating length ~13.5 um.
- `interlayer_gc_nomirror_design` (design): 30 % without mirrors at BOX 3 um.
- Not entered: 22 % of the authors' previous fully etched coupler (ref. [18], cited), < -30 dB crosstalk at 1 um spacing
  (ref. [21]), 92 % at 600 nm period (design sweep point), diffraction angle 8 deg (no parameter for transitions),
  simulated -1 dB bandwidth 80 nm (1520-1600 nm, see registry gaps), SEM mirror distances 795 / 790 nm (see registry
  gaps).
- Fab org_tokyo_institute_of_technology borderline: fabrication text is passive, but Au mirrors were chosen "due to our
  evaporation system limitation" (p.2), all authors at Tokyo Institute of Technology. Auditor: keep or empty.

## lit:hu2025c (5 components, 22 metrics, 8 attributes)

- `mod_amzm_1cm` (modulator.mzm, lnoi_rib): EO bandwidth > 40 GHz (detector-limited, 31 modulators), VpiL ~2.2 V cm
  (dc sweep, Fig. 2(h)), Vpi 2.2 V (derived), ER > 20 dB, symbol rate 43.8 GBd (from 43.8 GOPS per channel at
  22.8 ps/symbol, derived) and 10.33 GBd on the single-channel hybrid chip, length 1 cm, cross-section from the Fig. 2(e)
  caption (h0 = 300 nm etch, t = 300 nm slab, film 600 nm derived, w = 1.5 um, 4.7 um BOX, 1.0 um bottom Au). Attributes:
  lithium_niobate, pockels, monolithic, tw_gsg (Fig. 6(d) G S G labels, basis derived), electrode metal, substrate,
  vpi_convention unspecified, modulation format.
- `tfln_wg` (waveguide_platform.straight): 0.28 dB/cm, band unspecified (no wavelength anywhere in the main text).
- `fanout_1x16` (splitter.y_branch): 0.135 dB added loss per channel of the 1x16 tree (device_total, measured as stated
  directly, D167).
- `dfb_laser` (laser.dfb, platform empty): threshold ~50 mA, slope 0.25 W/A (integrating sphere).
- `mutc_pd` (photodetector.iii_v_on_platform, platform empty as gao2025b): dark current 2.7 nA at -2 V.
- Not entered: system results 1.36 TOPS, 0.057 pJ/OP, classification accuracies, 0.04 % stability (system-level, no
  component parameter); "> 20 dB microwave reflection suppression" (registry gap); terminator resistance vs length
  (Fig. 2(f), electrical part, no class); grating couplers, bilayer-taper edge couplers, ring (no values); future targets
  (Vpi 1 V, 100 GHz, 0.03 dB/cm: cited).
- Fab empty: first-person "we fabricated" but authors at Harvard, Peking University, UVA, MIT, HyperLight, Twente,
  Freedom Photonics, NUS and A*STAR IMRE; no facility acknowledged.

## lit:huffman2018 (9 components, 72 metrics)

- `hq_ring_a`, `hq_ring_b` (resonator.ring; designs with 5.4 / 6.0 um gaps): Table II per device (A1, A2 / B1, B2) Q_L
  (measured), FWHM (linewidth_mhz, measured), Q_i, ring loss (dB/cm) and power coupling (author_estimate: a / r assignment
  of the Eq. (2) fit, coupling regime not shown to be determined from the data, D403), FSR 2.72 GHz (author_estimate, no
  FSR measurement described), simulated target coupling 0.5 / 0.25 %, geometry (R 11.83 mm, 40 nm x 7 um, 6 um / 15 um
  claddings).
- `wg_40nm`, `wg_60nm`, `wg_90nm` (waveguide_platform.straight): Table I typical losses (statistic typical, measured,
  1550 nm inferred) and simulated minimum radii; 40 nm: simulated TE / TM effective areas 29 / 61.4 um2.
- `bend_40nm_r9mm` (waveguide_platform.bend, design): simulated bend loss TE 0.001 dB/m, TM > 1000 dB/m at 9 mm.
- `wg_175nm` (0.5 m spiral, OBR): TE 17.0 / TM 15.1 dB/m at 1550 nm, TE 10.5 / TM 9.2 dB/m at 1590 nm, 0.3 mm simulated
  minimum radius, geometry.
- `ring_filter_3rd` (wdm.mrr): ER 80 dB, FSR 48.2 GHz, 3-dB width 1.60 GHz, IL 1.3 dB (de_embedded, derived: 6.1 dB minus
  2 x 2.4 dB average coupling loss), tuning 3.69 pm/mW (0.461 GHz/mW converted at 1550 nm, as ong2013 / khilo2012) and
  105 mW per FSR per ring, R 625 um, gaps 1.15 / 2.40 um, geometry. TM mode, 20 C stage.
- `pt_heater` (phase_shifter.thermo_optic): metal excess loss 1.7 dB/m at 1550 nm (difference of two ring fits, derived).
- Not entered: Table I Q_i / FSR (calculated for hypothetical rings), Fig. 1 finesse values, the 62 million Q_i and
  0.4 dB/m "resonator characteristics" of Fig. 5(a) (summary of the Table II fits; per-device values entered instead),
  Fig. 11(a) design characteristics (15 dB/m, Q_i 1.6 million), fitted kappa values (text kappa2 = 0.05 vs Fig. 18
  caption 0.005, and field vs power not clear), 20 dB width 3.12 GHz and shape factor 0.437 (registry gaps), yield > 90 %,
  Fig. 17 alignment heater powers, Fig. 2 / Fig. 14 simulated curves, 75 dB polarizer ER and 0.045 dB/m / 42 million
  values (cited refs. [18], [11], [12]), MZI reference FSR 1.07 MHz (setup).
- Fab org_ucsb + org_honeywell, facility org_ucsb_nanofabrication_facility (borderline; same acknowledgment pattern and
  ruling as the merged gundavarapu2018 rows: "our DUV stepper" p.4, staff help processing samples in the UCSB
  nanofabrication facility, Honeywell cladding deposition / pre-cladding preparation / anneal, p.8). Not set on the
  design bend row.

## Judgment calls for the auditor

1. doerr2011b: receiver-path IL / PDL put on the grating-coupler row as device_total (the paper attributes the loss
   mainly to the coupler); wavelength_nm 1491 + wavelength_max_nm 1511 for a value stated at those two channels.
2. doerr2011b: 170 nm groove depth entered as measured (as-fabricated value, method not stated); MCF core displacement
   0-1.6 um entered as placement_error_um range.
3. zaoui2013 Fig. 1 couplers: the paper says they were "fabricated as described in [6]" (authors' earlier metal-mirror
   paper, whose title quotes 69 %, about -1.6 dB). The figure is not attributed to [6], so the values are entered (D408);
   remove if the auditor reads the figure as reproduced.
4. zaoui2013: the 640 nm design kept as row_kind design (the text says "the designed structure is fabricated", but only a
   660 nm device is reported).
5. zaoui2013 PSGC efficiencies and bandwidths `derived` (Eq. (1) de-embedding); ER `measured` (ratio at the same output).
6. kang2014 fab Tokyo Tech borderline ("our evaporation system"); N = 21 row fabricated with simulated values only.
7. hu2025c: symbol_rate_gbd from GOPS per channel (one multiplication per symbol, 22.8 ps/symbol); electrode_type
   tw_gsg from Fig. 6(d) labels of the single-channel chip.
8. huffman2018: Q_i / loss / coupling from the all-pass fit set to author_estimate (D403); Table I losses entered as
   typical measured values with 1550 nm inferred; TE / TM assignment of the 175 nm OBR values from Fig. 15(b) and Table I.

## Missing orgs

None. All orgs used exist: org_astar_ime, org_tokyo_institute_of_technology, org_ucsb, org_honeywell,
org_ucsb_nanofabrication_facility. Not needed as fab / facility: University of Stuttgart (org_university_of_stuttgart
exists), Bell Laboratories Alcatel-Lucent, OFS Laboratories (affiliations only).

## Registry gaps

- `s11_db` (modulator): electrical input reflection magnitude of the RF line, positive dB below the incident signal over a
  stated band. hu2025c "> 20 dB microwave reflection suppression", p.3 Results, Fig. 2(g).
- `bw_20db_ghz` (wdm): full passband width at -20 dB in frequency. huffman2018 3.12 GHz, p.7 Sec. IV-C2.
- `passband_shape_factor` (wdm): ratio of passband widths as defined by the paper. huffman2018 0.437, p.7 Fig. 18(b)
  (the paper does not print its definition; 1.60 / 3.12 = 0.51, so not the 3-dB / 20-dB ratio).
- `period_nm`, `n_periods`, `fill_factor` for `waveguide_platform` (inter-layer grating-coupler transitions): kang2014
  640 nm period, N = 20 / 21, duty cycle 0.5 (p.2 Sec. II-A, p.4 Sec. III-B); held in component notes.
- `bw_1db_nm` for `waveguide_platform` (transition): kang2014 simulated -1 dB bandwidth 80 nm (1520-1600 nm), p.3 Sec.
  II-B, Fig. 7.
- `mirror_distance_nm` (waveguide_platform, fiber_chip_coupler): distance from a grating to its metal / Bragg mirror.
  kang2014 design 800 nm, SEM 795 / 790 nm (p.4 Sec. III-A, Fig. 9).
