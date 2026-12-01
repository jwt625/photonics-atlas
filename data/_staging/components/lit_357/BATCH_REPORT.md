# lit_357 batch report

Distiller run 2026-11-30. Papers: lit:isichenko2023a, lit:zhang2019i, lit:tkach1986, lit:liu2022h.
Totals: 11 components, 58 metric rows. `merge_component_staging.py --dry-run`: 0 errors, no warnings on batch rows.
Each cached text was checked against its source row (page-1 title matches; none is a correction or another paper).

## isichenko2023a (4 components / 27 metrics)

The cached file is the arXiv v2 version of the Nature Communications paper (kept per batch note, recorded in every
component note). The Supplementary Information is not in the cached file. That leaves out Supp. Table 1 (per-component
loss breakdown), Supp. Notes 3-4 and Supp. Figs. 1-3.

| component | class | metrics |
|---|---|---|
| cmp_lit_isichenko2023a_beam_delivery_pic | free_space_emitter.other | 3: 21.4 dB mean fiber-to-one-beam loss and 16 dB fiber-to-sum-of-beams (device_total, measured), 3 beams |
| cmp_lit_isichenko2023a_grating_emitter_4x5mm | free_space_emitter.grating_emitter | 12: 1/e2 beam widths 3.5 / 2.5 mm (x / y, derived mm -> um), divergence 0.16 / 0.35 deg (measured), emission angle 57 deg and 54.7 deg design (author_estimate), 4 x 5 mm, period 1.08-1.18 um, 10 nm etch, 120 nm core, 15 um BOX, 3 um cladding |
| cmp_lit_isichenko2023a_mmi_1x3 | splitter.mmi | 4: beam shares 28 / 28 / 44 %, 3 outputs |
| cmp_lit_isichenko2023a_sin_wg_400x120 | waveguide_platform.straight | 7: 0.3 dB/cm and 0.44 um2 mode area (author_estimate, origin not stated), 400 nm x 120 nm, BOX 15 um, cladding 3 um, critical bend radius < 500 um |

Fab: org_ucsb on all rows. Author contributions on p.18 say D. Bose (UCSB) did the PIC fabrication, and p.9 says the
Si3N4 is deposited by ICP-PECVD at UCSB. No facility is named and no process name is printed ("CMOS foundry
compatible" only).

Not entered, and why:
- Fiber edge coupler and slab mode expander: no isolated value. The expander has only geometry: simulated minimum
  length 4.2 mm for the 120 nm core (> 20 mm for 40 nm), mask length 11.43 mm and a 4 mm lateral width. A
  geometry-only part is not a row (rule 9).
- RMS intensity variation (< 9 % in the central 20 % of the mode area, 12 % in the central 80 %), M2 10 / 15,
  effective Rayleigh lengths 125 / 113 cm, 20 % aspect-ratio change over 35 cm: no parameters.
- Grating duty cycle 10 % -> 50 %: the paper does not say whether this is the tooth or the etched fraction, so
  fill_factor is not entered.
- Per-beam power 0.46 mW at 65 mW input: consistent with the 21.4 dB row. The free_space_emitter class has no
  output-power parameter.
- Not component values: the < 8 dB loss target (projection, literature-based), the simulated > 6 mm beam width,
  overlap volume, MOT atom number and temperature (system results), and Table 1 rows for other works.

Judgment calls:
1. Split shares 28 / 28 / 44 % are put on the MMI row. They are measured at the beam outputs, so they include any
   per-path expander or grating difference. The paper links beam balancing to the 1x3 splitter ratio (p.5). The
   alternative is to keep them only in a note.
2. Beam-width axes: x = 3.5 mm and y = 2.5 mm, read from the Fig. 2(d) profile markers. The text prints only
   "2.5 mm by 3.5 mm".
3. Grating 4 mm x 5 mm: 4 mm is taken as the lateral width because the expander widens the mode to 4 mm (p.8).
4. The 57 deg emission angle (p.4, origin not stated) and the 54.7 deg design angle (p.9) are both entered as
   author_estimate.

## zhang2019i (2 components / 10 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_zhang2019i_vcsel_raycan | laser.vcsel | 7 chirp_nonlinearity_pct: see breakdown below |
| cmp_lit_zhang2019i_dfb_optilab | laser.dfb | 3: chirp nonlinearity 0.0039 / 0.0028 % (down / up, derived, approx); FM efficiency 0.26 GHz/mA (derived, approx) |

The 7 VCSEL nonlinearity rows:

| condition | down ramp | up ramp | basis |
|---|---|---|---|
| after ILC, 49 GHz excursion (printed in the text) | 0.0049 % | 0.0043 % | measured |
| before linearization, 49 GHz (Fig. 3(e)/(f) rms 931 / 544 MHz) | 1.90 % | 1.11 % | derived |
| best single ramp, 1.5 MHz | 0.0031 % | - | derived |
| after ILC, 163 GHz excursion (Fig. 4, 9.0 / 6.5 MHz) | 0.0055 % | 0.0040 % | derived |

Fab: the DFB is a purchased device under test, so its vendor org_optilab is the fab (rule 12). The VCSEL vendor is
not in the registry, so fab is empty (see Missing orgs). No platform or structure is stated for either laser, so
platform is empty (D422).

Not entered, and why:
- 1 - r2 values and the 6 x 10^-8 threshold: no parameter, and the threshold is not a result.
- Not device values: ILC iteration counts and p coefficients (method); the 155 GHz excursion, 0.97 mm range
  resolution, 3.9 mm/s velocity resolution and 15 mW transmit power (system values).
- Coherence length ~10 m: no parameter, and its origin is not stated.
- Fig. 5 2 h stability trace (about 2-5 MHz rms): not read as values.
- VCSEL tuning per voltage: thermal actuation, and tuning_efficiency_pm_per_v is for non-thermal actuators.

Judgment calls:
5. The DFB fm_efficiency_ghz_per_ma 0.26 is derived as 36 GHz / 140 mA pp at 4 kHz triangular modulation. This is a
   quasi-static FM response. D83g keeps static pm/mA tuning out of this parameter, but here the value is a GHz/mA
   modulation response. The alternative is to delete it to a note.
6. Pre-linearization rows (1.11 / 1.90 %) are derived from the figure-printed rms values and match the printed 259x /
   388x reductions. They describe the laser's own sweep nonlinearity without linearization.

## tkach1986 (2 components / 2 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_tkach1986_vpt_dfb | laser.dfb | 1: facet reflectivity 36 % used as a model input (author_estimate) |
| cmp_lit_tkach1986_vpt_dfb_ar | laser.dfb | 1: AR coating R = 5 % on the facet toward the mirror (author_estimate, origin not stated) |

The paper's results are external-feedback regime boundaries versus distance to the reflector (Fig. 8). The regime
I/II onset scales with length squared; the other transitions are at about -45 dB (II/III), about -40 dB (III/IV) and
about -8 dB (IV/V). It also reports Fig. 5 line splitting and coherence-collapse broadening up to 50 GHz (p.7) or
100 GHz (p.4). The paper prints both numbers.

None of these has a parameter. Feedback tolerance was rejected in D77 and is also a gap in lit_86 / lit_299. The
linewidth enhancement factor alpha = 6 (fitted to Fig. 5) is the alpha_factor gap from lit_13 / lit_243.

Fab is empty: the acknowledgment credits "use of the VPT-DFB lasers from T. L. Koch" (p.7), which is not a
fabrication statement (D80b). Platform is empty because the substrate is not printed (D422).

The wavelength is printed only as nominal "1.5 um", entered as 1500 nm.

Not entered, and why:
- 48 % coupling efficiency: estimated with a citation to ref. [11] (rule 3).
- Not values of this laser: the -80 dB microscope-objective reflection (setup) and the 1 mW output power (used only
  in illustrative sentences).

Judgment call:
7. Two rows for one laser type: the uncoated laser and the AR-coated laser, which is a different sample and is used
   only for regime V. Each row rests on one reflectivity value. If the auditor treats a model-input facet reflectivity
   as too thin, the alternative is 0 rows for this paper, with the feedback data kept as a registry gap.

## liu2022h (3 components / 19 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_liu2022h_opa_64ch | free_space_emitter.other | 13: see breakdown below |
| cmp_lit_liu2022h_tops_folded | phase_shifter.thermo_optic | 1: P_pi ~7 mW (measured, approx; 1550 nm inferred) |
| cmp_lit_liu2022h_wg_superlattice | waveguide_platform.other | 5: simulated adjacent-guide crosstalk 32-35 dB (read off the Fig. 1(c) colour map), 4 superlattice widths |

The 13 OPA rows:
- Array: 64 channels; 0.775 um pitch.
- Steering: horizontal 140 deg (printed -70 to +70 deg, span computed, derived); vertical 13.5 deg over 1480-1580 nm
  (measured); 0.135 deg/nm (derived).
- SLL: > 19 dB within +/-40 deg and > 13.2 dB within +/-70 deg.
- Beam width: 2.1 deg horizontal (measured); ~0.08 deg vertical (measured); 0.02 deg calculated for a uniform 4 mm
  aperture (simulated).
- Grating: 4 mm long, 560 nm pitch, 10 nm etch.

Fab is empty: the fabrication sentence is passive and names no org (D80b). No facility is acknowledged (funding
only). The Si thickness, BOX and cladding are not in the main text (Supplement 1 not cached).

Not entered, and why:
- 1x64 star coupler: GAD centre-to-edge ratio measured ~7 dB, design 7.5 dB. No parameter (see Registry gaps); a
  geometry-only part is not a row.
- Input apodized grating coupler: cited design (ref. [22]) with no values.
- Phase-shifter folded-waveguide pitch 1.2 um: pitch_um is not allowed for phase_shifter.
- Theoretical -30 dB SLL from the GAD: design claim.
- Fig. 3(c) per-angle SLL / spot-size points: the text values are used.
- 49.6 um aperture: arithmetic, 64 x 0.775 um.
- Near-field 13 deg in-slab steering at 40 deg.

Judgment calls:
8. Crosstalk read from a colour map: 32-35 dB, range, simulated, about 2 dB reading uncertainty. The marked width
   pairs sit in the darkest blue band.
9. The P_pi wavelength is inferred as 1550 nm (fixed-wavelength horizontal steering). The value is printed for the
   phase shifters collectively ("around 7 mW/pi"): qualifier approx, no statistic.
10. The horizontal steering_range_deg is 140 deg (measured span), not the 180 deg "aliasing-free FOV" of the title.
    The 180 deg claim is in the condition text.

## Missing fab / facility orgs

- "Raycan" (VCSEL vendor, fab role as the vendor of the purchased device under test), lit:zhang2019i p.5 Sec. 4.
  Not found in `organizations.csv` or `org_aliases.csv`.

All other orgs resolved: org_ucsb (isichenko2023a fab) and org_optilab (zhang2019i DFB vendor). Bell Labs
(org_bell_labs, alias "AT&T Bell Laboratories") exists but is not used: there is no fab statement.

## Registry gaps (skipped value + locator + proposed definition)

- `amplitude_taper_db` (splitter / free_space_emitter): centre-to-edge power ratio of a deliberately tapered
  (Gaussian) output distribution. liu2022h star coupler ~7 dB measured, 7.5 dB design (p.2-3).
- `beam_intensity_rms_variation_pct` (free_space_emitter): RMS intensity variation over a stated fraction of the beam
  area. isichenko2023a < 9 % in the central 20 %, 12 % in the central 80 % (p.4).
- `beam_quality_m2` (free_space_emitter, laser): M2 per axis. isichenko2023a 10 / 15 (p.4).
- `rayleigh_length_mm` (free_space_emitter): effective Rayleigh length z_R / M2 per axis. isichenko2023a
  1250 / 1130 mm (p.4).
- `feedback_regime_threshold_db` (laser): external feedback power ratio at a named regime transition, with the
  distance in the condition. tkach1986 II/III about -45 dB, III/IV about -40 dB, IV/V about -8 dB, I/II points about
  -64 to -77 dB at 20-160 cm (Fig. 8 read, p.6). D77 earlier rejected "max tolerated feedback"; this reopens it with a definition per
  transition.
- `alpha_factor` (laser): linewidth enhancement factor. tkach1986 alpha = 6, fitted (p.3); same gap as lit_13 /
  lit_243.
- `coherence_length_m` (laser): zhang2019i VCSEL ~10 m, origin not stated (p.5). Low priority.
