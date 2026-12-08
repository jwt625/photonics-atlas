# Batch lit_502 report

Papers: lit:halir2008, lit:wang2009a, lit:wu2017a, lit:xu2007b. verified_on 2026-12-07.
Totals: 9 components, 83 metric rows, 7 attributes (`component_attributes.csv` for the one modulator row, as in earlier
modulator batches). `merge_component_staging.py data/_staging/components/lit_502 --dry-run`: 0 errors (the 3 WARN lines
concern merged rows of other sources).

Page-1 title check: all four cached texts are their source rows' papers, and all four are journal copies (none is a
preprint):
- halir2008: JLT vol. 26 no. 16, 15 Aug 2008, pp. 2928-2936 (IEEE Xplore copy; institutional stamp line ignored).
- wang2009a: Optics Express vol. 17 no. 9, 27 Apr 2009, p.7708 (publisher copy).
- wu2017a: JLT vol. 35 no. 15, 1 Aug 2017, p.3223 (IEEE Xplore copy; stamp line ignored).
- xu2007b: Optics Express vol. 15 no. 3, 5 Feb 2007, p.924 (publisher copy).
Text layers were clean enough; equations and the halir2008 dimension symbols are garbled in text.md, so dimensions and
figure values were read from the page renders (halir2008 p.4-7, wang2009a p.8-9, wu2017a p.3, xu2007b p.2).

## lit:halir2008 (MMI design procedure, SOI rib, 9 p) - 3 components / 36 metrics, all `row_kind: design`

- Pure design / simulation paper (Fimmwave mode solver, Fimmprop eigenmode expansion, 3-D BPM); no fabrication or
  measurement. Section II reproduces background from the authors' ECIO 2007 paper (ref. 10) but holds no device values.
- `cmp_lit_halir2008_mmi_2x2_paired` and `_general` (`splitter.mmi`, `soi_rib`): excess loss "0.1 dB or better" at the
  1.55 um design wavelength (TE and TM, `le`), worst case over 1.5-1.6 um (paired < 0.6 dB, general < 0.4 dB), imbalance
  (paired within +/-0.05 dB over the band; general 0.12 dB TE / 0.03 dB TM read off Fig. 9(b) at 1.55 um), width
  tolerance 128 / 75 nm (+/-1 % of the MMI width, p.7), geometry (MMI 12.8 x 256 um and 7.5 x 274 um; access width 2.8 um;
  interconnect width 1.3 um; H 1.5 um; etch 0.7 um; taper 50 um; access separation 4.3 um; 2 x 2 ports).
- `cmp_lit_halir2008_access_taper_50um` (`waveguide_platform.other`): taper loss < 0.05 dB for 50 um, TE and TM, etch
  0.6-0.8 um (p.5, Fig. 5); wavelength 1550 inferred (Fig. 5 states none; design wavelength of the paper).
- Basis: all performance `simulated`; dimensions `design_target`; nm values converted from printed um are `derived`
  (printed value in notes).
- Judgment calls:
  1. Abstract "imbalance (0.02 dB)" names no device. Fig. 9(b) at 1.55 um shows only the paired-interference device
     within 0.02 dB in both polarizations (TE about 0.00, TM about 0.02; general TE about 0.12), so it is entered on the
     paired row only (`le`, locator abstract + Fig. 9(b)). If the auditor prefers the strict ambiguous-identity reading,
     delete paired-m4 and keep the sentence in notes.
  2. General-device imbalance at 1.55 um read off the simulated Fig. 9(b) curves (no text value for it), basis
     `simulated` with reading uncertainty about +/-0.005 dB.
  3. Access-waveguide separation entered as `pitch_um` 4.3 (center-to-center s); the 1.5 um gap between the access
     waveguides is in notes, not `gap_nm` (not a coupling gap).
- Not entered: length tolerance (2 % length variation keeps loss < 0.3 dB) and etch-depth tolerance (+/-0.1 um keeps
  loss and imbalance < 0.4 dB) - no registry parameter (tolerance windows other than width were rejected earlier); the
  design-rule map of minimum achievable excess loss (Fig. 4, Eq. 6) and the -30 dB coupling criterion for the parallel
  access tapers (Fig. 8) are design criteria, not device results; taper loss < 0.1 dB for L_T >= 20 um kept in notes
  (the design is 50 um); polarization insensitivity stated without a number.
- Fab / facility orgs: none (no fabrication).

## lit:wang2009a (Fano-resonance MZI switch with a dual-bus ring, theory, 9 p) - 1 component / 2 metrics, `design`

- Theory only (transfer-matrix analysis, 2-D FDTD check); no device made.
- `cmp_lit_wang2009a_fano_ring_mzi_switch_tmm` (`switch_fabric.other`, 1x2 switch element; platform empty): insertion
  loss of the bright port 0.30 dB (ON, 93.3 %) and 0.32 dB (OFF, 93 %) at a ring phase change of 0.1 pi, from the Fig. 7
  annotation (`simulated`, -10 log10 of the printed %, scope `device_total`, splitter and cross grid assumed ideal),
  band unspecified (normalized phase).
- Judgment call: the row is a transfer-matrix design point defined by coupling coefficients (round-trip factor 0.99,
  c1 / c2 / phase bias from the Fig. 6 curves at 0.1 pi, not printed as numbers), not a geometry. It is entered because
  the paper prints a concrete performance number for it; if the auditor holds that a design row needs a physical
  geometry, the paper becomes a 0-row paper.
- Not entered: "complete extinction" in both states (no finite ER printed); the 2-D FDTD example (ring radius 2 um,
  width 0.2 um, gaps 0.16 / 0.147 um, core / cladding index 3.477 / 1.444, index change 0.052 over a quarter of the ring
  at 1.591 um, phase change 0.155 pi, effective index 2.78; p.9 Fig. 8) is a different design point with no printed
  performance number (Fig. 8 transmission readings at 1.591 um sit on steep slopes), so it is geometry-only and not a
  row; the projected index change below 0.001 for a phase shifter longer than 170 um (p.9) is a scaling remark.
- Registry gap: required material index change of the switching section (0.052, p.9 Fig. 8; proposed
  `switching_index_change` for switch_fabric / phase_shifter: index change of the actuated section needed for one
  switching event, section length in condition).
- Fab / facility orgs: none.

## lit:wu2017a (on-chip two-mode MDM link with ring modulators and Ge PDs, 6 p) - 4 components / 29 metrics, 7 attributes

- Fabricated: "The authors thank IMEC for device fabrication from the ePIXfab initiative" (p.5) -> `fab_org_ids`
  org_imec + org_epixfab on all four rows (MPW access route named for fabrication); no PDK or process named, so
  `process_name` empty.
- `cmp_lit_wu2017a_adc_mode_mux_te1` (`mode_converter.mdm_mux`, test structure): on-chip insertion loss TE0 0.5 dB, TE1
  1.2 dB at 1550.23 nm (scope `de_embedded`, grating coupler loss excluded; how is not stated); crosstalk 26.1 dB (TE0
  input) and 22.2 dB (TE1 input) from the Fig. 2 annotations (text: "less than -22.2 dB"); widths 450 nm / 1.006 um, gap
  200 nm, 220 nm Si.
- `cmp_lit_wu2017a_focusing_gc` (`fiber_chip_coupler.grating`): input coupling loss 3 dB TE (per_coupler, measured as
  printed, method not stated).
- `cmp_lit_wu2017a_mod_mrm_r7p5` (`modulator.ring`, `soi_rib`; one row for the two identical modulators): ER > 22 dB at
  0 V, 33 pm/V, optical 3 dB width 0.23 nm (`linewidth_pm` 230, derived), loaded Q 6740 (derived: the paper's
  "estimated" Q equals about 1550 nm / 0.23 nm), EO bandwidth about 15 GHz at -3 V (`eo_s21`, measured to 20 GHz,
  reference frequency not stated), link data results (100 Gb/s line / 84 Gb/s net both channels at 7 % HD-FEC; TE0
  about 128 / > 105 Gb/s and TE1 about 120 / about 100 Gb/s at 20 % HD-FEC), drive about 3.5 Vpp at -1.8 V bias,
  geometry (radius 7.5 um, gap 180 nm, rib 500 x 220 nm, slab 60 nm). Attributes: eo_material
  silicon_plasma_dispersion, eo_effect plasma_dispersion, integration foundry_native, drive not_applicable, substrate,
  modulation_format, driver.
- `cmp_lit_wu2017a_ge_pd` (`photodetector.ge_waveguide`, test device): dark current about 2.9 uA at -4 V (2900 nA,
  derived), 3 dB bandwidth 28 GHz at -4 V (impulse response), length about 76 um. Subtype: p.2 states the photodiodes
  terminate the single-mode drop waveguides.
- Judgment calls: link data results (modulator + mode mux + multimode bus + demux + PD) are entered once, on the
  modulator row, with the link in condition; the PD row is cross-noted. The 0.23 nm width is entered as `linewidth_pm`
  (the paper calls it optical 3 dB bandwidth; modulators have no `bw_3db_nm`).
- Not entered: bus-ring power coupling 5.5 % at 1550 nm (a design value; `power_coupling_pct` is not allowed for
  `modulator`: registry gap, proposed widening to modulator), doping about 2e18 cm-3 (no parameter; in core_material),
  OSNR penalty 0.925 dB (model estimate from the crosstalk via cited ref. 37, system level), subcarrier SNR 12 dB at
  25 GHz and received powers -2.5 / -3.4 dBm (link level), peaking near 17 GHz at -5 V (not a bandwidth), the 3 x 28
  Gb/s link of the authors' earlier CLEO paper (ref. 23, cited). The ADC design is credited to ref. 10 (Dai), the
  modulator design and doping are "similar to" refs. 33-34; the values here are this paper's own measurements. Ref. 30
  (the authors' 128 Gb/s OFDM ring-modulator letter) may share the modulator design; this paper does not say its values
  are reproduced, so they are kept.
- Registry note: `sources.csv` publication_date 2017-03-02; the copy prints "Date of publication March 1, 2017" (p.1).

## lit:xu2007b (all-optical logic in a Si microring, 6 p) - 1 component / 16 metrics

- `cmp_lit_xu2007b_ring_r5` (`resonator.ring`, `soi`, SiO2 PECVD cladding): fiber-to-fiber IL 10.4 dB quasi-TE (no
  wavelength printed: the measured span 1550-1585 nm entered as inferred range); resonances 1550.7 / 1568.7 nm, dip
  about 16 dB at both, FWHM 0.14 / 0.16 nm (`linewidth_pm` 140 / 160, derived), Q 11,076 / 9,804 (`q_loaded`, derived:
  the paper computes them from the FWHM), power coupling about 7 % (`author_estimate`: "estimated from the bandwidth",
  model not stated), photon lifetime 9.1 ps (`photon_lifetime_ns` 0.0091, derived from Q by the printed formula),
  AND / NAND logic extinction about 10 dB (one row for both gates, probes on the 1568.7 nm resonance, wavelength
  inferred), geometry (R 5 um, 450 x 250 nm, gap 200 nm; design_target, also annotated on the SEM image).
- Fab / facility: "The device was fabricated at the Cornell Nano-Scale Science & Technology Facility (CNF)" (p.6) ->
  `fab_org_ids` and `facility_org_ids` org_cornell_nanoscale_facility (shared facility named as the place of
  fabrication).
- Not entered: free-carrier lifetime about 0.5 ns (p.3; registry gap, proposed `carrier_lifetime_ns` for resonator /
  phase_shifter / modulator: effective free-carrier lifetime of the device as stated, method in condition); control-pulse
  energies of the Fig. 2 transfer functions (10 dB modulation-depth increase from 2.6 to 5.2 pJ, positive; 4.1 to 8.2 pJ,
  negative; p.3; registry gap, proposed `optical_switching_energy_pj`: optical control-pulse energy in the waveguide for
  the stated switching criterion, since `switching_energy_pj` is electrical only); logic bit rate 310 Mbit/s and about
  13 pJ / 2 mW control pulses kept in the extinction row's condition (`data_rate_gbps` is not allowed for resonator:
  registry gap, proposed widening to resonator / switch_fabric for all-optical gates); thermal response time "on the
  order of 1 us" (order-of-magnitude remark, origin not stated); about 5 Gbit/s with active carrier extraction and the
  30 ps lifetime (cited ref. 13); FSR (not printed; only two resonances shown); weak resonance splitting (no value).
- Missing org: "Cornell Center for Nanoscale Systems" (p.6 Acknowledgments, "experiments are partially performed at";
  facility role). Not in the registry; `org_center_for_nanoscale_systems` is Harvard's CNS and was not used. The
  earlier facility sweep listed the same string for almeida2003 / turner2006 / turnerfoster2010 / foster2006 /
  foster2007 as an NSF center named for funding; here the wording is a place statement, so the org round decides.

## Registry gaps (summary)

| value | locator | proposed |
|---|---|---|
| index change 0.052 for switching (FDTD design) | wang2009a p.9 Fig. 8 | `switching_index_change` (switch_fabric, phase_shifter) |
| bus-ring power coupling 5.5 % (design) | wu2017a p.2 Sec. II | widen `power_coupling_pct` to modulator |
| free-carrier lifetime about 0.5 ns | xu2007b p.3 | `carrier_lifetime_ns` (resonator, phase_shifter, modulator) |
| control-pulse energy 2.6 -> 5.2 pJ / 4.1 -> 8.2 pJ for 10 dB modulation change | xu2007b p.3 Fig. 2 | `optical_switching_energy_pj` |
| logic bit rate 310 Mbit/s | xu2007b p.4 | widen `data_rate_gbps` to resonator / switch_fabric |
