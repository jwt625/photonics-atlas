# lit_600 batch report

Papers: lit:papadimitriou2003, lit:grillanda2014, lit:bolk2017, lit:shi2012a. verified_on 2026-12-12.
Totals: 6 components, 51 metric rows, 0 attribute rows (no modulator). Dry run of
`merge_component_staging.py data/_staging/components/lit_600 --dry-run`: 0 errors, no warnings for this batch.
Page-1 titles of all four cached texts match their source rows; none is a correction or another paper.

## papadimitriou2003 (JLT 2003, invited tutorial): 0 components / 0 metrics

- Tutorial by networking authors (Department of Informatics, Aristotle University). No device of its own.
- Not entered: Table I (p.6) insertion loss / crosstalk / PDL / switching time per technology: each row cites a
  data sheet (refs. [53]-[59]; "All figures were derived from data sheets for commercially available products", p.5);
  2-D MEMS 3.7 / 5.5 / 7.0 dB for 8x8 / 16x16 / 32x32 (p.3, ref. [53]); technology-level switching speeds
  (ms, ns, us) in Sec. II-B are generic or cited. Sections III-V are packet / burst switching and GMPLS architecture
  (system level). Values cited from other work are not entered.

## grillanda2014 (Optica 2014): 2 components / 16 metrics

- `cmp_lit_grillanda2014_si_ring_clipp` (resonator.ring, soi_strip): linewidth 51 pm and 6.4 GHz (MHz row derived),
  FSR 1.115 nm / 139.2 GHz, Q about 30,000 (unqualified -> q_loaded), heater tuning range about 0.37 nm at 0-4 V
  (Fig. 3(b) inset, figure read), heater tuning about 43 pm/mW (figure read, see judgment calls), geometry (20 um bend
  radius, 480 x 220 nm core, 1 um PECVD cladding, 2 um lower oxide from the Fig. 1(b) label).
- `cmp_lit_grillanda2014_si_channel_waveguide` (waveguide_platform.straight): loss < 1.5 dB/cm, `author_estimate`
  (origin not stated), C band inferred; width / thickness / cladding.
- Not entered (no registry parameter): CLIPP peak conductance change about 0.4 nS and SNR about 200 (p.4), readout
  noise 2 pS rms at 1 Hz and 9 pS rms at 100 Hz (p.3-4), CLIPP electrode length 100 um and spacing about 83 um
  (geometry only); heater tuning about 95 pm/V around 2 V bias (p.5); tuning time about 260 ms with 6 pm residual
  offset (p.4), re-lock in about 150 ms after a 50 pm laser step (p.6), 50 ms loop response (design, p.5); dither
  temperature / wavelength equivalents (0.14 / 0.07 / 0.03 K, author conversions, p.5); the 50 pm = 0.7 K equivalence
  (author conversion, not a measured drift). Resonance wavelength 1549.54 nm (p.5) is an operating point under 2 V
  bias, not entered as a center wavelength.
- The CMOS readout chip (0.35 um process by AMS Foundry, p.3) is electronics: no row.
- Fab / facility: "fabricated by the James Watt Nanofabrication Centre at University of Glasgow" (p.3 Sec. 3) plus
  acknowledgement "for the fabrication of the Si photonic sample" (p.7): fab `org_university_of_glasgow`, facility
  `org_james_watt_nanofabrication_centre` (stated place; host as fab, centre as facility). Both orgs exist in the
  registry; no missing orgs.

## bolk2017 (ECOC 2017): 2 components / 10 metrics

- `cmp_lit_bolk2017_awg_gap100` and `cmp_lit_bolk2017_awg_gap300` (wdm.awg, inp): excess loss at the center
  channels (0.3 dB / 3 dB) and at the two outermost channels of one FSR (up to 2 dB / 5 dB), `per_component`,
  `reference_structure` (reference waveguides of comparable length and shape), TE, C band inferred (Fig. 4 spans
  1525-1575 nm); designed inter-waveguide spacing 100 / 300 nm (`gap_nm`), 8 channels, 200 GHz spacing (design,
  `author_estimate`).
- Not entered: CD uniformity about 20 nm on ultra-flat DSP InP and 10 nm on Si (p.2, process metric, not a component);
  scanner capability 90 nm minimum feature and overlay < 15 nm (tool specification); "up to 3 dB improvement"
  (difference of the entered values); Fig. 3 etch-lag SEMs (no printed values); measured channel spacing / FSR (not
  printed).
- Fab: empty (passive "designed, fabricated and evaluated", p.3; "We have developed a patterning process", p.1 names
  no org; four orgs among the authors). Facility `org_nanolab_tu_e`: the ASML ArF scanner used is installed at the
  NanoLab@TU/e cleanroom (p.1). InPACT supplied test substrates (p.3 Acknowledgements): supplier note only.
  process_name left empty (see judgment calls). No missing orgs.

## shi2012a (Group IV Photonics 2012): 2 components / 25 metrics

- `cmp_lit_shi2012a_ar_contra_dc` (wdm.bragg_cdc, soi_strip): extinction > 20 dB (through-port notch), thermal
  sensitivity 0.09 nm/K -> 90 pm/K (`derived`), shared design geometry (220 nm, Wa 500 / Wb 450 nm, gap about 60 nm,
  corrugation 50 / 30 nm per side, pitch 320 nm, 50 % duty cycle, N 800, 256 um).
- `cmp_lit_shi2012a_contra_dc_conventional` (wdm.bragg_cdc, soi_strip): notches at 1550 nm (contra-directional
  coupling) and 1528 nm (intra-waveguide Bragg reflection), notch depth about 13.5 dB read off Fig. 3(a)
  (`extracted_from_figure`, +/- 0.7 dB), same geometry rows.
- Not entered: notch bandwidth about 6.5 nm (abstract, p.3): level not stated and the Fig. 3(b) arrows sit near the
  notch floor, so it fits none of bw_3db / bw_fwhm / bw_1db (registry gap below); single notch over the 180 nm laser
  span (no parameter); notch spacing about 22 nm (no parameter); > 70 C operating span (author projection); Fig. 1(b)
  calculated effective indices (design illustration).
- Fab / facility: "Fabrication was conducted with assistance from R. Bojko at the UW Microfabrication/Nanotechnology
  User Facility" (p.3 Acknowledgement) -> fab `org_university_washington`, facility
  `org_university_of_washington_microfabrication_nanotechnology_user_facility` (stated place). No missing orgs.

## Judgment calls

1. shi2012a fab: the paper also says "we fabricated the contra-DCs" (p.2) with all authors at the University of
   British Columbia. Entered UW only (the place where fabrication was conducted), matching how the merged journal
   extension of this work and other UBC / UW e-beam papers are entered. Alternative: add
   `org_university_of_british_columbia` for the first-person statement.
2. grillanda2014 tuning efficiency 43 pm/mW: the printed 120 pm signal spacing divided by the heater-power difference
   of the two Fig. 6(a) peaks (read about 1.38 and 4.15 mW). Entered as `extracted_from_figure`, `approx`, with the
   arithmetic and +/- 3 pm/mW in notes. Drop if a figure-read denominator is considered too indirect.
3. grillanda2014 fab: the paper names the James Watt Nanofabrication Centre as fabricator; entered host university as
   fab and the centre as facility (stated-place pattern). Alternative: the centre id as fab.
4. grillanda2014 ring class `resonator.ring` (a single tuned / locked resonator, not a channel filter in a WDM path).
5. bolk2017 process_name empty: p.1 says the new patterning process is implemented into "the generic COBRA
   technology", but the AWG run is not tied to a named process or foundry flow; kept out of the foundry benchmark.
6. bolk2017 excess loss "up to 2dB" at the outermost channels entered with qualifier `le`; the 300 nm device's
   "3dB and 5dB respectively" read as center / outermost channels (same sentence structure).
7. shi2012a extinction > 20 dB: TE set from the TE-like mode design of Fig. 1(b); measurement polarization not stated
   separately (noted).
8. Note for the coordinator: the merged journal extension of shi2012a (lit:shi2013a) prints a different design for its
   contra-DCs (gap 75 nm, input 450 nm / drop 500 nm, corrugation 20 / 30 nm) than this conference paper (gap about
   60 nm, Wa 500 / Wb 450 nm, 50 / 30 nm). Each row follows its own source; no cross-copying.

## Registry gaps (proposals; values skipped)

- `notch_width_nm` / generic stop-band width with "level not stated" for `wdm` (shi2012a 6.5 nm, p.1 Abstract and
  p.3 Fig. 3(b)): full width of a filter notch / drop band as printed when the paper gives no level (level or "not
  stated" in condition). Same gap as recorded for lit:shi2013a.
- `spurious_free_range_nm` for `wdm` (shi2012a single notch over 180 nm, p.3): span free of other notches / FSR
  orders, with the instrument-limited qualifier.
- Transparent / contactless monitor detector metrics for `photodetector.other` (grillanda2014 CLIPP, p.4):
  conductance change per intracavity power (nS) and monitor SNR at a stated bandwidth.
- `tuning_efficiency_pm_per_v` widened to thermal actuators driven by voltage, or a separate heater per-volt key
  (grillanda2014 95 pm/V around 2 V, p.5).
- `tracking_time_us` widened to `resonator` (grillanda2014 lock recovery about 150 ms, p.6; automated tuning about
  260 ms, p.4).
