# Batch lit_365 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7, DevLog-007 rulings through D869).
Papers: lit:capmany2006, lit:ryf2011, lit:uematsu2012, lit:khan2011. Page-1 titles match the source rows (ryf2011 is
printed in JLT vol. 30 no. 4, 2012-02-15; source row date 2011-11-10 is the online date, same DOI).
Validation: `merge_component_staging.py data/_staging/components/lit_365 --dry-run` -> +5 components, +45 metrics,
0 errors (the two warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| capmany2006 | 0 | 0 |
| ryf2011 | 1 | 9 |
| uematsu2012 | 1 | 12 |
| khan2011 | 3 | 24 |
| total | 5 | 45 |

## capmany2006 (A tutorial on microwave photonic filters, JLT tutorial)

0 rows. Tutorial / review of microwave photonic filter subsystems:
- Sec. II-III: theory (transfer functions, noise, SFDR); no device characterization.
- Sec. IV implementations: every example carries a reference ([7]-[46]): Q 801 / 983 [10], [11]; MSSR 30 dB [13];
  -20 dB [16]; dispersion 300-900 ps/nm [17]; -18 dB [20]; UMTS filter (FSR 109 MHz, 930 mm grating spacing, 30 taps)
  [22]; 1-6 GHz FSR tuning [24]; > 45 dB rejection [26]; 6.25 / 11.5 GHz FSR [30], [31]; 7.9 / 12.2 GHz, Q 40 [32].
  Rule 3 / D80i.
- Fig. 32 (p.26, no reference in the caption) is the eight-tap negative-coefficient filter of the dual-input EOM
  scheme introduced with refs. [43]-[45]; it is a filter subsystem transfer function (no component metric), and it
  reads as the authors' earlier work (D259a). Not entered.
- All parts are fiber subsystems (FBGs, fiber delay lines, EDFA cavities, bulk AOTF), mostly from cited work.
Precedent: D794 / D818 / D855 (reviews with 0 rows).

## ryf2011 (Mode-division multiplexing over 96 km of few-mode fiber using coherent 6x6 MIMO processing)

1 component / 9 metric rows: `cmp_lit_ryf2011_phase_plate_mmux` (mode_converter.mdm_mux, platform other, fabricated).
- Measured: MMUX coupling loss 9.6 / 9 / 7.8 dB for LP01 / LP11a / LP11b (device_total, SMF port to 2 m FMF output,
  p.5); MMUX-pair crosstalk suppression > 28 dB (p.5, abstract).
- Simulated: 5.5 dB minimum theoretical loss of the optimized arrangement (Eq. 16); -1.1 dB image-plane LP11 coupling
  efficiency for the step-index model fiber (Fig. 5); crosstalk < -35 dB for a 1 % plate thickness error (Fig. 7).
- Geometry: plate step d = 1.703 um (Eq. 9, design; profilometer within 1 %) as etch_depth_nm 1703 derived; 3 inputs.
Not entered:
- The few-mode transmission fiber (OFS; 0.205 dB/km by OTDR at 1550 nm, no significant MDL, calculated A_eff about
  155 / 159 um2, calculated dispersion about 18 ps/(nm km), DGD from the short-fiber interferometry (Fig. 3) and from the
  96 km probe-pulse measurement over 1530-1565 nm, cutoff steps in Fig. 2; p.2-3): a transmission fiber is not a
  component class (D80f lists fiber-only passive parts, not spans). Coordinator question below.
- "MMUX-plus-fiber" crosstalk after 33 / 96 km (p.6): includes fiber mode coupling.
- LP01 coupling "very close to 0 dB" at magnification 1.7 (Fig. 5, qualitative) and the Fourier-plane -1 dB variant
  (not built).
- Collimator FWHM beam diameter 500 um (nominal), lens focal lengths 75 / 3.9 mm, beam splitters 50 % R / 38 % T,
  plate thickness 0.7 mm, n_gl 1.455: purchased-part / material values, kept in core_material; `beam_diameter_um` and
  `focal_length_um` are not allowed on mode_converter (gap below).
- Transmission results (< 1.2 dB penalty, BER, impulse-response matrix, Secs. IV-VI): link level.
Orgs: fab empty ("We hence built" MMUXs, p.3, with authors at Bell Labs / Alcatel-Lucent, University of Rochester,
Lehigh University and OFS; plate fabrication passive, no org; D80b). No facility statement. No missing orgs.
Wavelength: MMUX values carry no printed wavelength; C band inferred (1560 nm ECL source, p.6; 1530-1565 nm DGD band;
Eq. 9 plate design implies about 1550 nm).

## uematsu2012 (Design of a compact two-mode multi/demultiplexer ... MMI waveguides and a wavelength-insensitive phase shifter)

1 component / 12 metric rows: `cmp_lit_uematsu2012_tm_mux` (mode_converter.mdm_mux, platform soi, row_kind design).
Text layer drops most symbols and numbers; every value was read from the page renders (p.3-5).
- Simulated: normalized output > -1 dB over 1520-1580 nm (insertion_loss_db < 1, per_component, Figs. 10-11);
  crosstalk < -37 dB for W_MMI +/-20 nm (Fig. 12) and < -40 dB for L_PS +/-0.5 um (Fig. 13); width_tolerance_nm
  -20..20 (criterion crosstalk < -37 dB).
- Design geometry: Si 220 nm, W 450 nm, 2W 900 nm, W_MMI 3.2 um, L_MCS 17.08 um, L_3dB 34.84 um, L_PS 10.9 um
  (taper_length_um), whole device < 80 um.
Not entered:
- Phase shifter Delta W = 39 nm and the 3 pi / 2 target phase (Figs. 6, 8): design choice, no separate PS row (its only
  number is the target it was tuned to); in component notes.
- "Transmittance around 90 % over C-band" (conclusion): same result as the < 1 dB row.
- Assumed indices n_Si 3.46, n_SiO2 1.45, n_air 1.0 (refractive_index not allowed on mode_converter; assumed inputs).
- Figure-read crosstalk at nominal width (Fig. 12 about -41 / -48 dB): see conflict note.
Conflict (D417): Figs. 12-13 put the unwanted-port power at about -40 to -50 dB, while the linear Fig. 10 shows the
unwanted port at about 0.01-0.02 (about -17 to -20 dB) at 1550 nm. Printed bounds kept, conflict in component notes.
Orgs: design only, no fab or facility.

## khan2011 (Electronically tunable silicon photonic delay lines, Opt. Express)

3 components / 24 metric rows, all row_kind design (simulation only), class reflector.bragg, platform soi_rib:
`cmp_lit_khan2011_mesa_gaussian_delay_line` (7), `..._grooved_gaussian_delay_line` (8),
`..._chirped_raised_cosine_delay_line` (9).
- Insertion loss (reflection mode, per_component, includes the cited 0.5 dB/cm linear loss, free-carrier absorption and
  reflectivity loss, excludes waveguide coupling; p.5): grooved 0.58 dB at 0.73 V and 0.92 dB at Vmax 0.80 V (printed),
  < 2.2 dB at 0 V (printed bound; the 0 V curve end reads 2.21 dB); mesa 0.39 / 2.64 dB at 0 / 0.65 V and raised-cosine
  1.57 / 2.94 dB at 0 / 0.79 V read from the Fig. 3(a) PDF vector path endpoints (simulated, +/-0.02 dB, D454).
- Raised-cosine reflectivity ~100 % over the -1 to -1.15 nm detuning window (p.4).
- Geometry (Fig. 1 caption, all devices): W 1.5 um, H 2 um, D 0.9 um, L 2 cm (unit conversions, derived), period
  224 nm; raised-cosine full-height tooth width 460 nm as sidewall_corrugation_depth_nm.
Not entered:
- Tunable delay ranges: grooved ~660 ps (abstract, p.5, p.6), mesa ~480 ps (p.5), raised-cosine (Fig. 3(a) only):
  relative delay-tuning range is neither group_delay_ps nor group_delay_span_ps (gf_06 audit ruling on giuntoni2012).
  Registry gap below.
- Loss per unit delay ~3.3 dB/ns (p.6) and the bit-rate trade-off (> 20 Gb/s with ~40 ps at a 10 dB loss limit for
  FWHM 0.33 cm; 1.6 Gb/s at 660 ps; ~4.6 / ~9 Gb/s at FWHM 0.83 / 1.66 cm; Fig. 3(b)): no parameter for reflector;
  the FWHM-swept variants have no row of their own (only criteria-level losses).
- Absolute delays read from Fig. 2 (axis reference ambiguous between absolute and relative delay).
- Mesa w 85 / h 50 nm and grooved w 55 / d 50 nm grating features (Fig. 1(a), (b)): partial-height features beside the
  rib whose placement the text does not fix; kept in notes instead of sidewall_corrugation_depth_nm.
- Chirp rate -22.4 x 10^2 nm/cm and apodization FWHM 2.66 cm: no parameter, in notes.
- Linear loss 0.5 dB/cm: cited from ref. [22] (rule 3).
Orgs: design only, no fab or facility.

## Judgment calls for the auditor

1. ryf2011 free-space phase-plate MMUX kept in scope (SMF in, FMF out, built and measured fiber to fiber; D411 / D652,
   sakaguchi2015 precedent), platform other, fab empty.
2. ryf2011 few-mode transmission fiber not entered as a component (no class for transmission fibers; D80f covers
   fiber-only passive parts). If the coordinator wants it, a waveguide_platform.straight row with
   prop_loss_db_per_cm (0.205 dB/km = 2.05e-6 dB/cm, derived), dgd_ps over a stated length and mode_area_um2
   (calculated) would carry it.
3. ryf2011 MMUX-pair crosstalk (> 28 dB) stored on the single-MMUX row with "MMUX pair" in condition (the paper's own
   definition); coupling losses scope device_total (sakaguchi2015 precedent) rather than fiber_to_fiber.
4. ryf2011 theoretical -1.1 dB LP11 coupling (model step-index fiber, not the measured FMF) entered as simulated
   per_component; the 5.5 dB optimized-arrangement minimum as simulated device_total.
5. uematsu2012 crosstalk bounds kept despite the Fig. 10 vs Figs. 12-13 level conflict (D417 style), and both the
   crosstalk row and the width_tolerance_nm row come from the same +/-20 nm sentence.
6. khan2011 class reflector.bragg for apodized-grating true-time delay lines tuned by carrier injection (not an EO
   modulator; rule 2 not triggered). Insertion loss scope per_component with the cited 0.5 dB/cm linear loss named in
   `includes`; basis simulated rather than author_estimate (the cited loss is one model input of a simulation).
7. khan2011 IL rows wavelength 1550 nm with wavelength_inferred true (Bragg wavelength printed; operating point
   detuned by an unprinted amount).

## Registry gaps

| gap | skipped value + locator | proposed definition |
|---|---|---|
| `group_delay_tuning_range_ps` (reflector, resonator, wdm) | khan2011 grooved ~660 ps (p.1 abstract, p.5, p.6), mesa ~480 ps (p.5); gf_06 giuntoni2012 0-440 ps | change of group delay at a fixed wavelength over the stated actuator range (bias / temperature / current in condition), positive ps |
| `loss_per_delay_db_per_ns` (reflector, resonator, wdm) | khan2011 ~3.3 dB/ns (p.6) | insertion loss divided by the delay or delay-tuning range it provides, as printed (definition in condition) |
| `data_rate_gbps` on reflector | khan2011 > 20 Gb/s design at ~40 ps (p.6, Fig. 3(b)) | dispersion-limited line rate of a delay line / filter as stated (model in condition) |
| `length_tolerance_um` (mode_converter, splitter, polarization, wdm) | uematsu2012 L_PS +/-0.5 um for crosstalk < -40 dB (p.4, Fig. 13) | deviation window of a section length within which the stated criterion holds (criterion in condition) |
| `beam_diameter_um`, `focal_length_um` on mode_converter | ryf2011 collimator FWHM beam 500 um, lenses 75 / 3.9 mm (p.4) | as the existing definitions; low priority (purchased parts) |

## Missing orgs

None needed: no row has a fab or facility statement.
