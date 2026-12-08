# lit_507 batch report

Papers: lit:grani2015, lit:dupuis2015a, lit:suzuki2019a, lit:song2008a. verified_on 2026-12-07.
Totals: 10 components, 43 metric rows, 0 attribute rows. `merge_component_staging.py lit_507 --dry-run`: 0 errors
(+10 components, +43 metrics; the 3 warnings belong to merged rows of other papers).

Page-1 titles match the source rows for all four papers. grani2015 (JLT 34(12) 2016, published online 2015-12-21) and
dupuis2015a (JLT 33(20) 2015) are IEEE copies with the institutional stamp line on each page (ignored). suzuki2019a
(JLT 38(2) 2020, published online 2019-08-12, CC BY) and song2008a (OE 16(12) 2008) are clean. No correction or
erratum. dupuis2015a has no page_01.png render (page_02-07 only); its page-1 text layer is clean, so this did not
matter. Text layers were clean; figure values were read from the page renders and embedded images.

## lit:grani2015 (0 components / 0 metrics)

Architecture simulation paper (GEM5 / PARSEC benchmarks of AWGR-based multi-socket boards). Nothing entered:
- Table II optical power penalties (grating coupler 1 dB, coupler 1 dB, splitter 0.2 dB, modulator + mux 5.4 dB,
  modulator array 0.3 / 0.069 dB, waveguide 0.1 dB/cm, AWGR 5 dB, photodetector 0.1 dB, demux 1.184 / 1.046 dB; p.5):
  "derived from Ref. [33], [49]-[51]" (cited values).
- Table III / IV energy parameters (laser efficiency 4.5 / 10 %, PD sensitivity -17 / -22 dBm, microring tuning
  0.113 mW, transmitter / receiver powers; p.5-6): cited or model assumptions.
- Ring radius 5 um / about 2.4 THz FSR near 1550 nm (p.3): assumption citing ref. [38].
- Fig. 3 fabricated 8 x 8 Si-LIONS chip, about 1.2 mm x 3.6 mm (p.3): geometry only, no performance value.

## lit:dupuis2015a (5 components / 16 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_dupuis2015a_mzs_fabric_4x4 | switch_fabric.mzi_mesh | on-chip IL 1.5-3 dB over 16 paths (de_embedded, 1270 nm inferred); worst crosstalk ~25 dB (T31 output 2); 15 nm band with crosstalk < -20 dB; simulated worst minimum crosstalk 28 dB (best, 1310 nm inferred); switching power ~1 mW per phase shifter (derived W); gap 250 nm, width 350 nm, Si 150 nm (calculation values); 4 x 4 ports |
| cmp_lit_dupuis2015a_to_tuner | phase_shifter.thermo_optic | P_pi ~25 mW; trim power typically < 2 mW per cell |
| cmp_lit_dupuis2015a_mmi_crossing | crossing.mmi | ~0.2 dB, crosstalk > 38 dB, both at 1270 nm |
| cmp_lit_dupuis2015a_inverse_taper_edge | fiber_chip_coupler.edge | ~3 dB per facet (tapered lensed fibers, O band inferred) |
| cmp_lit_dupuis2015a_si_wg_passive | waveguide_platform.straight | ~3 dB/cm at 1310 nm (normalization reference) |

Fab `org_ibm` on all rows: "We designed and fabricated the photonic switch fabric in IBM's CMOS Integrated Nano
Photonics technology CMOS9WG" (p.5 Sec. IV-A); process_name as on the merged dupuis2015 rows. No facility (the
acknowledgment thanks IBM teams and a person for dicing; staff thanks, not a facility).

Not entered:
- Optimum switch supply VOS over the 24 phase shifters: mean 1.025 V, standard deviation 4 mV, range 18.5 mV (p.6,
  Fig. 7); V_pi/2 about 5 mV below VOS. A pi/2 drive voltage of a forward-biased diode in push-pull, not a pi voltage
  (the merged dupuis2015 pin row keeps its Vpi/2 in notes too). In the fabric notes.
- Single-cell simulated crosstalk -21 / -28 dB and loss 0.7 / 0.3 dB (p.2): cited to the authors' ref. [16].
- p-i-n phase shifter (250 um, two per element): no own performance value except the ~1 mW switching power, which
  sits on the fabric row as power_consumption_w; no separate phase-shifter row.
- Directional couplers: only the 1270 nm measured centre wavelength (design 1310 nm), no splitter parameter for it;
  in the fabric notes. Die 5 x 3 mm holds two fabrics: per-fabric footprint not printed.

Judgment calls:
- Fabric IL, crosstalk and power wavelength: 1270 nm `wavelength_inferred` (centre of the fabricated devices, laser at
  1270 nm for the element characterization, Fig. 8 peaks near 1.27 um); simulated row 1310 nm inferred (design
  wavelength, Fig. 5 centre).
- Crosstalk ~25 dB entered `approx` from the body ("around -25 dB" worst case); the abstract's "less than -25 dB for
  all the signal paths" is quoted in notes, not a second row.
- Simulated 28 dB: "as low as" -> `statistic: best`, although the paper calls it the worst minimum over the on-state
  first-order crosstalk outputs (condition explains).
- Crossing ~0.2 dB / < -38 dB, 3 dB per facet and 3 dB/cm: entered `measured` + method `unspecified` (stated as
  properties of this chip at its measured 1270 nm / 1310 nm operating points; same construction as the merged
  dupuis2015 facet and waveguide rows). The crossing sentence follows a design citation (ref. [19]) and shows no
  measurement; `author_estimate` (origin not stated) is the alternative.
- Heater ~25 mW/pi: the sentence has no citation, but the heater design is referred to ref. [16] (= lit:dupuis2015,
  merged), which prints the same value for the same heater. Kept (sentence-level reading); deleting it as reprinted
  is the alternative.
- power_consumption_w 0.001 W from "switching power of ~1 mW" per phase shifter; `derived` (unit conversion).

## lit:suzuki2019a (3 components / 8 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_suzuki2019a_pol_div_8x8_offchip | switch_fabric.mzi_mesh | PDL < 0.5 dB over 64 paths at 1535 nm; 8 x 8 ports |
| cmp_lit_suzuki2019a_pol_div_8x8_onchip | switch_fabric.mzi_mesh | PDL < 2.1 dB over 64 paths at 1550 nm; matrix region 8.2 mm x 3 mm (24.6e6 um2, derived from Fig. 6(b) labels); 8 x 8 ports |
| cmp_lit_suzuki2019a_mz_element | switch_fabric.other | ~0.13 dB per element (author_estimate, band unspecified) |

Fab `org_national_institute_of_advanced_industrial_science_and_technology` (switch chips "fabricated using our CMOS
pilot line", p.2; 8 x 8 "in the same manner", p.3; all authors AIST) and facility `org_tia_super_clean_room` (p.1
footnote "The device fabrication was supported by TIA Super Clean-Room of AIST"), as on the merged suzuki2017 /
suzuki2018 rows. On-chip diversity row: process of that die not described -> process_name and platform empty; fab /
facility from the general fabrication footnote.

Paper type: invited ("Top-Scored Paper") journal extension of the authors' OFC 2019 paper ref. [20], reviewing their
own switches. Values attributed to other earlier papers of the authors were removed:
- 32 x 32 PILOSS switch (Sec. II, Fig. 2): average fiber-to-fiber IL 10.8 dB, standard deviation 0.54 dB, max / min
  12.8 / 8.9 dB over 1024 paths, 1.9 W full-load power, crosstalk < -20 dB over 3.5 nm, 14.2 nm after port exchange
  [6], heating efficiency 18.1 mW/pi [6] (p.2-3). The heater and bandwidth-expansion sentences cite ref. [6] (JLT 2019,
  = lit:suzuki2018, merged), Fig. 8 credits the "AIST, 2018" 32 x 32 point to ref. [6], and every number equals a
  merged cmp_lit_suzuki2018_piloss_32x32 / _tin_heater row: treated as reprinted (chen2016c / derickson1992 / heck2010
  precedent). The strict sentence-level reading would keep the uncited IL / power / 3.5 nm sentences (owner question).
- Double-MZ 8 x 8: crosstalk < -30 dB over 110 nm (abstract "wider than 100 nm"; p.3, Fig. 3(b)): the Fig. 3(b)
  sentence cites ref. [25] (ECOC 2017; Fig. 8 "AIST, 2017" [25]). No other value for this chip, so no row.
- Intersection 0.024 dB in the double-MZ 32 x 32 estimate (p.3): equals the value the authors measured in ref. [6]
  (merged suzuki2018 adiabatic intersection); not entered.

Kept with residual risk: off-chip polarization-diversity PDL. The configuration sentence cites ref. [28] (= lit:suzuki2017,
merged, which prints PDL about 0.5 dB over 1525-1550 nm and DGD < 8 ps), but this paper's Fig. 5 is a per-path plot at
1535 nm of the 1-RU blade assembly and the PDL / DGD sentences carry no citation. If the owner reads it as reprinted,
delete cmp_lit_suzuki2019a_pol_div_8x8_offchip.

Not entered:
- DGD < 8 ps (off-chip, Fig. 5(b)) and < 1.0 ps (on-chip, Fig. 7(b), abstract): registry gap (see below).
- Fig. 1(d) assumed element / intersection losses 0.1 / 0.02 dB (p.2): assumptions.
- Discussion projections: about 6 dB fiber-to-fiber possible, < 0.5 dB/cm achievable, 0.6 dB/facet simulated coupling
  [21] (p.5): projections / cited.
- 8-stage cascade 44-Gbaud DP-16QAM [32]; about 2-year reliability [33]; 2,112 / 8,320 electrodes, 0.5 mm LGA pitch:
  cited or no parameter.
- Table I switch-technology comparison and Fig. 8: other works.
- PSR (16 on the on-chip die): no own value; described in the on-chip row notes.

Judgment calls:
- mz_element row: a single author_estimate (0.13 dB, origin not stated, input of a hypothetical 32 x 32 estimate,
  no wavelength) kept as a row; dropping it is the alternative.
- On-chip footprint: product of the Fig. 6(b) labels (8.2 mm x 3 mm), `derived`; the PSR block is outside the box.

## lit:song2008a (2 components / 19 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_song2008a_ra_mzi_interleaver | wdm.interleaver | IL ~8 dB fiber-to-fiber, crosstalk > 10 dB, FSR ~4 nm, PDL ~5 dB in the pass bands (all quasi-TE, 1570-1590 nm); R 40 um, ring gap ~280 nm (SEM), Si 300 x 300 nm, BOX 2 um, cladding 3 um, delay-line bend radius 10 um, length 3 mm, 1 x 2 ports |
| cmp_lit_song2008a_dc_3db | splitter.directional_coupler | bar / cross fiber-to-fiber IL 8.8-13.2 dB (extracted_from_figure, Fig. 5(a)); gap 300 nm, length 11.27 um, Si 300 x 300 nm |

Fab `org_astar_ime`: first-person fabrication ("We start the fabrication on a commercial 200 mm SOI wafer", p.5; same
process as the authors' ref. [16]); all authors at IME A*STAR, first author also Jilin University (as merged
lit:song2008). process_name "200 mm SOI, 248 nm deep UV lithography, ICP Si etch". No facility statement.

Not entered:
- SSC (tip 150 nm, length 200 um, p.5-6): geometry only, no own loss; in the interleaver notes.
- Y-branch: no value. Theory (t = 1/3 flattest, ripple < 0.006 at t = 1/2, Fig. 2-3): lossless model, design study.
- Fitted coupling coefficient of Fig. 5(b): not printed.
- DC imbalance: not printed ("roughly at the same magnitude"); not read off the figure.
- Ref. [20] silica interleaver crosstalk -10 -> -30 dB after tuning (p.7): other work.

Judgment calls:
- Interleaver spectral rows carry wavelength_nm 1570 / wavelength_max_nm 1590 (the measured span; no single wavelength
  printed).
- Ring gap ~280 nm `measured` (printed with the SEM picture of the fabricated ring); DC gap 300 nm and length 11.27 um
  `design_target` (exact round / design values).
- DC IL range read off Fig. 5(a) (+/- 0.5 dB); whether the DC is a stand-alone test structure is not stated
  (test_structure left empty).

## Missing fab / facility orgs

None: org_ibm, org_national_institute_of_advanced_industrial_science_and_technology, org_tia_super_clean_room and
org_astar_ime exist in the registry.

## Registry gaps

- `dgd_ps` for `switch_fabric` (currently waveguide_platform only): suzuki2019a off-chip diversity 8 x 8 DGD < 8 ps at
  1535 nm over 64 paths (p.4, Fig. 5(b)); on-chip diversity 8 x 8 DGD < 1.0 ps at 1550 nm (p.5, Fig. 7(b)). Proposed:
  "differential group delay between polarization eigenstates of a switch path (all paths / worst path in condition)".
  Same gap as the merged suzuki2017 diversity row.
- None other.

## Owner / coordinator questions

1. suzuki2019a 32 x 32 values removed as reprinted from ref. [6] (Fig. 8 credit, cited sentences, identical numbers),
   versus the sentence-level reading that keeps the uncited sentences.
2. suzuki2019a off-chip diversity PDL kept (new per-path Fig. 5 at 1535 nm, uncited sentences) versus removal as the
   ref. [28] device.
3. dupuis2015a heater ~25 mW/pi kept although the companion paper prints the same value for the same heater.
