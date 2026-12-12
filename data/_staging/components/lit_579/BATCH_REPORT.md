# lit_579 batch report

Papers: lit:shen2019a, lit:konoike2019, lit:takada2002. verified_on 2026-12-11. Dry run
(`merge_component_staging.py data/_staging/components/lit_579 --dry-run`): +27 components, +152 metrics, +0 attributes,
0 errors (the 5 warnings are on rows of other batches).

The page-1 titles match the source rows for all three papers. None is a correction or another paper. The takada2002
text layer drops italic symbols (band letters, W_in / W_out, alpha, Delta-nu); values were read from the page renders.
The shen2019a text layer splits Table 1 into one cell per line; values were checked against the p.9 render.

## lit:shen2019a (10 components, 49 metric rows)

The 16 x 16 DR-MZI Benes switch chip from the authors' earlier paper (ref. [17]; merged as lit:guo2017a), reconfigured
as variable-order IIR bandpass filters. All rows `soi_rib`, except the grating coupler (`soi`). Fab empty:
"was fabricated in a silicon-on-insulator (SOI) wafer" is passive and names no org. Earlier merged data puts this chip
at IME, but that comes from another paper and is not used here.

- `cmp_lit_shen2019a_benes_16x16` (switch_fabric.mzi_mesh): 16 / 16 ports; footprint 12.1 x 4.6 mm2 (derived);
  tap-loss estimate ~5.6 dB per path (author_estimate, on_chip_excess, C band inferred); ~27 mW mean alignment power
  per SE (power_consumption_w 0.027, derived, n = 56); thermal tuning response 15-17 us (rise_time_us, criterion not
  stated, as in the sohma2006 precedent).
- `cmp_lit_shen2019a_racetrack_mrr` (resonator.ring, the ring is inside a switch element): R 10 um, Lc 4.2 um, gap
  200 nm, 500 x 220 nm rib with a 60 nm slab, 2 um BOX, 120 nm TiN; design FSR 8.3 nm (author_estimate); 0.14 nm/mW
  -> 140 pm/mW mean SE tuning efficiency (derived; per ring or per SE power not stated).
- `cmp_lit_shen2019a_gc_array` (fiber_chip_coupler.grating): ~5.2 dB per coupler at 1550 nm after packaging
  (measured, per_coupler); 630 nm period, 70 nm etch, 36 gratings.
- `cmp_lit_shen2019a_filter_order02` ... `_order14` (wdm.other, one row per filter order, 7 rows): Table 1 3-dB
  bandwidth, OBRR (extinction_db) and on-chip IL (de_embedded, GC removal method not stated) as ranges over the
  detuning settings (single values for the 14th order); center-tuning range from the Fig. 7 labels (4.86, 5.12, 5.17,
  5.35, 3.73, 3.85, 5.00 nm); measured filter FSR 8.3 nm on the 6th-order row (Fig. 6).

Not entered: roll-off rate (40.2-231.9 dB/nm) and shaping factor (0.31-0.63) per order (registry gaps below); the
0.19-1.06 nm (23.75-132.5 GHz) span of the abstract (union of the seven Table 1 ranges); simulated spectra and OBRR
curves (Fig. 3; model with assumed 40 dB crossing crosstalk, 0.505 / 0.495 MMIs, arm phase errors, 32 x 32 sweeps);
ring coupler transmission coefficient 0.86 (design model value); the ~8 dB resonance dip of the all-cross path I9-O1
(p.7; a path dip, not a switch figure; guo2017a treated its 7.9 dB dip the same way); "more than half of the FSR"
center tuning (the Fig. 7 labels are entered instead).

Judgment calls:
1. Row granularity: one wdm.other row per filter order, because each order uses a different number of bar-state SEs
   (a different circuit) on the same chip. The switch chip, ring and coupler each have one row (one physical device
   used in several classes). wdm.other follows the merged fandino2016 RAMZI filter and zhuang2015 mesh-programmed filter.
2. Table 1 conditions: wavelength 1549 nm inferred from the Fig. 5 passband position (rings aligned near 1547 nm, p.7).
   TE from the setup (p.7).
3. Fig. 7 tuning labels for the 10th and 12th orders (3.73 / 3.85 nm) are below half the 8.3 nm FSR, but the text
   says every filter shifts by more than that. The labels are entered and the conflict is noted on both rows.
4. Sec. 2.2 / Sec. 3 chip facts (geometry, tap loss, 5.2 dB GC) are printed without a citation to ref. [17], so they
   are entered as this paper's statements. The GC loss differs from the 6.4 dB/facet in the merged guo2017a rows, so it
   is not a restatement.
5. Fig. 7 tuning labels entered as `measured` (performance labels on the measured spectra, following the D574 ruling).

Missing orgs: none (no fab or facility statement).

## lit:konoike2019 (14 components, 85 metric rows)

SiN/Si double-layer (1.5 um gap) platform for switch-and-select switches, AIST. Fab
`org_national_institute_of_advanced_industrial_science_and_technology` (first-person "We fabricated this device using
the Super Clean Room facility (SCR) of AIST", p.4; "The chip was fabricated in the SCR of AIST", p.7; all authors at
AIST). Facility `org_tia_super_clean_room` ("The device fabrication was supported by TIA SCR of AIST", p.11), as in
konoike2022 / suzuki2019. Process "AIST SCR, 300-mm ArF-immersion photolithography; PECVD SiN below 400 C" (printed
wording). Polarization TM-like on the performance rows ("used throughout this paper", p.2).

- `switch_4x4` (switch_fabric.mzi_mesh, si_sin_multilayer): 4 / 4 ports; fiber-to-fiber IL ~12 dB mean over the 16
  paths (measured) and a 7-17.5 dB range read off Fig. 7(a); worst-case crosstalk > 50 dB over the C band (derived:
  summed leakages, Fig. 8(c)).
- `switch_16x16` (switch_fabric.mzi_mesh): 16 / 16 ports (only output selectors 8' / 16' built); footprint 14 x 13 mm
  (derived); main-path IL ~15 dB at 1550 nm with the Al-wire loss subtracted (derived); crosstalk > 45 dB (summed,
  derived) and per-path leakage > 55 dB (derived), C band.
- Intersections (crossing.multilevel, test structures): `intersection_run1` < 0.005 dB (cutback, two samples at
  1543 / 1550 nm); `intersection` (second run) 0.0032 dB (cutback, Fig. 10(b)) plus the FDTD design values 0.0005 dB
  and leakage > 45 dB; `intersection_test32` single-crossing crosstalk 68-71 dB read off Fig. 13(b)
  (extracted_from_figure; the authors computed it from Pc, the computed loss (i) and half of Pb). Geometry (1.5 um gap,
  90 deg, Si 430 x 220 nm, SiN 1000 x 400 nm) on all three.
- Interlayer couplers (waveguide_platform.transition): `interlayer_coupler_run1` < 1 dB per Si -> SiN -> Si pair over
  most of the C band (reference Si wire, Fig. 6(c)) and ~0.5 dB best (Fig. 6(c) read), design < 1 dB within +/- 20 nm
  SiN width (simulated), design geometry (30 / 45 um tapers, 58.9 um DC region, 0.45 / 0.17 um widths) and STEM
  labels (0.66 um SiN width, 0.34 um SiN thickness, 0.18 um Si width, 1.5 um gap); `interlayer_coupler` (second run)
  2.54 dB per transfer (cutback, Fig. 10(a) label; text 2.5 dB), 0.48 um SiN width, FEM n_eff 1.49 (simulated). Pair
  values not halved (suzuki2019 precedent).
- `sin_waveguide_run1` ~27 dB/cm (HF-roughened); `sin_waveguide` Table 1 cutback at 8 wavelengths 1530-1565 nm
  (6.562-1.287 dB/cm) and the 2.8 dB main-path budget term; `si_waveguide` path budget terms 1 / 3.4 / 0.8 dB
  (author_estimate, scope unspecified, as konoike2022 routing waveguide).
- Edge couplers (fiber_chip_coupler.edge, platform empty, design not described): 4.2 dB two-facet sum (4 x 4), 3.9 dB
  "for both edges" (16 x 16, bonded 127 um fiber array), ~2 dB per facet (32 x 32-scale chip); all author_estimate
  loss-budget terms.
- `sin_under_al` (waveguide_platform.other): metal-induced loss 10.5 dB/mm -> 105 dB/cm at 1550 nm (slope fit,
  derived); FEM 1.0 dB/cm at the designed 1.5 um gap (simulated, "as low as"); FEM-fitted gap ~0.6 um (derived).

Not entered: "other losses" ~1 dB (4 x 4) and ~3 dB (16 x 16; eight MZIs + two gates), which lump several parts; SiN +
interlayer 0-10 dB path range (4 x 4); intersection sums < 0.05 dB for 9, max 0.7 dB for 225 and ~3 dB for 961
(products of the per-intersection values); the 32 x 32-chip SiN ~3 dB and interlayer ~1.3 dB terms (run of that chip
not stated, see below); the ~2.1 dB/cm text summary (rounded Table 1; no wavelength); "below 3 dB/cm after
optimization" (forward-looking); the 31x-scaled 32 x 32 crossing crosstalk (projection; noted on the single-crossing
row); the Fig. 3(c) gap tolerance (no number printed); the 0.023-0.2 dB single-layer intersections and the ~-40 dB /
0.03-0.2 dB mode-expander crossings (cited, refs. [8, 9, 20]); the 10.8 dB 32 x 32 switch (cited own work, ref. [5]).

Judgment calls:
1. Two fabrication runs (first: 4 x 4 chip, SiN post-etched with HF; second: 16 x 16 chip, no post-processing, SiN
   coupler width 0.48 um) are split into separate rows for the intersection, interlayer coupler, SiN waveguide and edge
   coupler, so that pre- and post-processing values are not mixed. The Si waveguide is one row (same design, Si not
   etched).
2. The 32 x 32-scale passive test chip's run is not stated. Its single-crossing crosstalk is a separate intersection
   row, and its SiN-layer budget terms are not entered on either run (the sample identity is ambiguous). The authors do
   apply the second-run Table 1 and 0.0032 dB values to it (p.10).
3. Crosstalk from summed or metal-corrected leakage spectra is `derived` (konoike2022 precedent). Fig. 11 / 16 x 16
   values depend on the numerically subtracted Al-wire loss (+/- 1.6 dB per the authors).
4. "3.9 dB for both edges" is read as the two-edge sum, like "2.5 dB for both edges (Si -> SiN -> Si)" in the same list.
5. Fig. 10 cutback values and the FEM n_eff have no printed wavelength: C band inferred.

Missing orgs: none (AIST and TIA SCR are in the registry).

## lit:takada2002 (3 components, 18 metric rows)

NTT 25-GHz-spaced 1080-channel silica tandem multi/demultiplexer. All rows `silica`, fab empty: the first-person
fabrication sentences name no org, and the authors are at NTT Photonics Laboratories (three) and NTT Electronics
Corporation (one), so the fabricating org is not unambiguous (shibata2003 precedent). No facility.

- `cmp_lit_takada2002_primary_awg` (wdm.awg): 2.5 dB loss over 1440-1640 nm (measured, scope unspecified); sidelobes
  > 25 dB below the main lobe without phase compensation (slsr_db); design spacing 2.5 THz -> 2500 GHz
  (author_estimate); 23 designed channels, 1 x 10 used; minimum bend radius 4 mm -> 4000 um (derived).
- `cmp_lit_takada2002_secondary_awg` (wdm.awg; one design for all ten): adjacent crosstalk 15 dB before UV phase-error
  compensation, sidelobes > 37 dB after (TE, Fig. 4 channel #100, 1558.4 nm read off the plot); 3-dB width 12 GHz;
  design spacing 25 GHz and FSR ~5.3 THz (author_estimate); 200 channels, 650 arms.
- `cmp_lit_takada2002_tandem_mux_1080ch` (wdm.awg): 1080 channels on a 25 +/- 2 GHz grid over 1435-1650 nm
  (measured); channel loss 4.5-10 dB (range, n = 1080, scope unspecified); adjacent crosstalk 28-45 dB (measured);
  cumulative crosstalk 19-33 dB (derived: summed transmittances).

Not entered: the passband crossing levels of the primary AWG (3 dB around 1.5 um, 4.5 dB around 1.45 um; registry gap
below); the 2.7 input / output taper width ratio (no geometry parameter); the 0.75 % index contrast (in core_material);
the ~-40 dB background level of Fig. 5; the authors' earlier 10-GHz / 1010-channel tandem values (10 dB primary loss,
> 13 dB total, ref. [2], cited).

Judgment calls:
1. The tandem is `wdm.awg` (built only from AWGs); primary and secondary AWGs have their own rows.
2. Secondary AWG: before and after UV compensation are conditions on one row (the same physical device trimmed).
   Which of the ten AWGs Fig. 4 shows is not stated, so the row stands for the common design.
3. Adjacent crosstalk (difference of two measured curves per channel) `measured`; cumulative crosstalk (sum over all
   other channels first) `derived`.
4. Loss scope `unspecified` on all three rows: the paper does not say whether the losses are fiber-to-fiber.

Missing orgs: none (fab empty by the two-org rule).

## Registry gaps (skipped values, proposed definitions)

- `rolloff_db_per_nm` (wdm): passband edge roll-off rate as defined by the source. Skipped: shen2019a Table 1, p.9:
  40.2-49.0 (2nd), 41.8-77.1 (4th), 48.6-110.5 (6th), 71.1-131.0 (8th), 64.0-158.5 (10th), 87.4-231.9 (12th),
  154 dB/nm (14th).
- `shape_factor` (wdm, unit 1): ratio of the 1-dB to the 10-dB bandwidth. Skipped: shen2019a Table 1, p.9: 0.35-0.6,
  0.46-0.58, 0.47-0.61, 0.48-0.59, 0.31-0.63, 0.49-0.57, 0.51.
- `width_tolerance_nm` for waveguide_platform (now crossing, fiber_chip_coupler, mode_converter, polarization,
  splitter, wdm). Skipped: konoike2019 interlayer coupler, +/- 20 nm SiN width for coupling loss < 1 dB (simulated),
  p.3 Sec. 2, Fig. 3(b). The < 1 dB statement is entered as a simulated transition_loss_db with the window in the
  condition.
- `passband_crossing_level_db` (wdm): attenuation at which adjacent passbands of a filter cross. Skipped: takada2002
  primary AWG, 3 dB around 1.5 um and 4.5 dB around 1.45 um, p.2 Sec. III.
