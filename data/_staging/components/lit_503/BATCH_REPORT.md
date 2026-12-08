# lit_503 batch report

Papers: lit:xue2014, lit:chen2014e, lit:frantz2006, lit:dong2007. verified_on 2026-12-07.
Totals: 11 components, 61 metric rows, 0 attribute rows. `merge_component_staging.py lit_503 --dry-run`: 0 errors,
no warnings on this batch (3 warnings belong to merged rows of other papers).

Page-1 titles match the source rows for all four. xue2014 (JLT 32(20) 2014) and chen2014e (JLT 33(6) 2015, published
online 2014-11-12, invited) are IEEE copies with the institutional stamp line (ignored). frantz2006 (Optics Express
14(5) 2006): the title differs from the source row only by ligatures (fi / fl), same paper. dong2007 (Optics Express
15(15) 2007) matches. No correction / erratum, no garbled text layer; values in figures were read from the page
renders (dong2007 Fig. 2(c), Fig. 3; chen2014e Figs. 8, 9, 12; xue2014 Fig. 2 inset).

## lit:frantz2006 (2 components / 7 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_frantz2006_er_gls_edwa_2p4cm | amplifier.rare_earth | signal enhancement 6.7 dB at 1550 nm (180 mW 1480 nm pump, best), length 2.4 cm, SEM width ~11 um, height 2.2 um |
| cmp_lit_frantz2006_er_gls_strip_waveguide | waveguide_platform.straight | 2.4 dB/cm at 1650 nm (scattered light), film index 2.5 at 633 nm, rms roughness ~0.8 nm |

Fab empty: the paper describes its process ("The fabrication methods we apply") but names no fabricating org, and the
authors are at two orgs (SFA, Inc.; Naval Research Laboratory). GLS ingot "from ChG Southampton Ltd." (p.3) and the
ORC, University of Southampton, thanked "for providing the GLS glass samples" (p.7): material supply, notes only.

Not entered:
- 2.8 dB/cm "internal gain per unit length" (p.2, p.6): by the paper's definition (10 log(Pg/P0), pump on / off) it is
  a signal enhancement per length; gain_db_per_cm holds internal / net gain in the merged rows, and there is no
  per-length signal-enhancement parameter (lit_282 audit precedent: such values correctly out).
- About 5.4 dB/cm Er3+ absorption at 1550 nm (p.6): from an absorbance of 0.27 on a bulk glass sample, a material
  value, not the waveguide mode.
- Fluorescence lifetime 1.1 +/- 0.1 ms (p.5), emission peaks 1537 / 1547 nm (1480 nm pump) and 1551 / 1538 nm
  (980 nm pump) (p.4): no amplifier parameter.
- Output-face emission profile ~7 x 3 um (p.5): multimode spontaneous-emission image, not a mode-field diameter.
- ~100 guided modes (finite-difference simulation, p.6): no parameter.
- < 0.5 dB/cm photo-written bulk GLS waveguides (p.2): cited (ref. 5). Deposition rates 11 / > 100 A/min: process.

Judgment calls:
1. The 6.7 dB "internal gain" goes to `signal_enhancement_db` (pump-on / pump-off contrast, not corrected for
   absorption), not `gain_db`; the paper itself says no net gain was reached.
2. One physical strip waveguide in two classes (amplifier, passive loss) with cross-notes; geometry on the amplifier
   row only.
3. Film index and roughness were measured on slab samples that the paper says were sputtered in the same deposition
   (coated and uncoated substrates, p.3); entered on the waveguide row with that condition. An auditor may prefer to
   drop them as a different sample.
4. Scattered-light loss: method `direct`, basis measured (bonneville2024 precedent); "estimated" quoted in notes.

## lit:dong2007 (2 components / 21 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_dong2007_ring_comb_switch_1x2 | switch_fabric.other | ER > 15 dB both ports 1532-1565 nm, best through-port ER ~26 dB near 1555 nm (Fig. 2(c)), IL < 3 dB (on_chip_excess), crosstalk > 15 dB, 33 nm bandwidth at ER / XT >= 15 dB, 40 channels, ~10 dB fiber-to-fiber, switch-off 0.93 ns (20-80 %), switch-on ~100 ps (detector-limited), footprint ~0.04 mm2, 1 input / 2 outputs |
| cmp_lit_dong2007_ring_r100_add_drop | resonator.ring | Q ~19000 (1533-1566 nm, quasi-TM), FSR ~0.85 nm, photon lifetime ~15 ps (author_estimate), R 100 um, width / bus 450 nm, 250 nm Si, gaps 400 / 430 nm |

Fab `org_cornell_university`: "We fabricated a 250 nm thick silicon-on-insulator ring resonator" (p.2), all three
authors at Cornell. No facility (acknowledgments name the Interconnect Focus Center program, MARCO and grants only).

Not entered:
- Switch-off time ~450 ps (p.5): printed "measured to be ~450 ps [3]" with a citation to the authors' earlier work;
  treated as cited. The 0.93 ns 20-80 % value of this paper is entered.
- Modulation depth > 90 % (p.5): dynamic, detector-limited; no dynamic-extinction parameter outside modulators.
- Resonance shift -0.2 nm, effective-index change -0.52e-3, carrier density 0.88e17 cm-3 (p.5): no switch_fabric /
  resonator parameter for an all-optical shift (delta_neff is phase_shifter / modulator only).
- 3.2 pJ absorbed pump energy per pulse (p.5): estimate from the carrier density with ref. [25]; optical write energy
  is excluded from switching_energy_pj.
- Projected IL < 0.5 dB and ER / crosstalk > 20 dB (p.6): rest on a cited ~1 dB/cm loss (ref. 2).
- ~10 Gb/s possible data rate (p.3): cited estimate (refs. 22-23), no demonstration.

Judgment calls:
1. One ring in two classes (D396 pattern): the 1x2 comb switch as `switch_fabric.other` (single switch element) and
   the ring as `resonator.ring` (Q, FSR, geometry); a channel-filter `wdm.mrr` row was not made because the device
   is used as a switch, not as a filter in a WDM path.
2. Insertion loss "< 3 dB" (on-resonance drop power vs off-resonance through power) scoped `on_chip_excess` with the
   fiber coupling and propagation in `excludes` (bi2011 / hsu2024 pattern).
3. Crosstalk > 15 dB: the sentence states no wavelength; range 1532-1565 nm from Fig. 2(c) with
   `wavelength_inferred` true. Fig. 2(c) shows the drop-port crosstalk point at ~1532 nm near 14.5 dB and drop-port
   ER near 1565 nm about 15 dB (printed bounds kept, readings in notes).
4. 33 nm bandwidth under the joint ER and crosstalk >= 15 dB criterion -> `xt_bandwidth_nm` (criterion in condition),
   not `extinction_bw_nm` (that one excludes other criteria).
5. The paper's "switch-off" (drop-port recovery, rising transmission at the drop port) -> `fall_time_us`, "switch-on"
   -> `rise_time_us`, with the paper's wording in condition; both converted to us (derived).
6. Photon lifetime ~15 ps ("theoretically") kept as author_estimate, wavelength range of the spectrum inferred.
7. Unqualified Q ~19000 -> q_loaded.

## lit:xue2014 (2 components / 12 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_xue2014_sin_ring_r100 | resonator.ring | loaded Q 7e5 and ER 4.7 dB at the pump resonance (~1548.36 nm from the Fig. 2 inset), FSR 1.85 nm at ~1550 nm, chip IL ~4 dB fiber-to-fiber (lensed fibers, C band inferred), R 100 um, width 2 um, height 550 nm |
| cmp_lit_xue2014_kerr_comb_231ghz | laser.comb | span ~250 nm above the OSA floor, line spacing 231.3 GHz / 1.85 nm, ~45 lines within 30 dB, 28 dB line-power spread in the C band |

Fab empty: no fabrication statement; four authors list the Birck Nanotechnology Center (Purdue) as an affiliation
(p.1), its use is not acknowledged, so no facility either. The paper is the full version of the authors' conference
demonstration (ref. 23); values printed here kept (journal-extension rule).

Not entered:
- Photonic RF filter results (passband FWHM 1.1 GHz Hamming / ~4.3 GHz flat-top, stopband ~25 dB, tuning 2.5-17.5
  GHz, RF FSR 18 GHz, latency ~9 us, Nyquist zone 115.6 GHz) and the pulse-shaper (Finisar WaveShaper 1000S) filter
  (FWHM 10 GHz, > 45 dB suppression): system results of fiber and bench equipment, not integrated components.
- Pump line 7 dB above the +/-1st lines; comb intensity noise (Fig. 4, no printed value); 21-line Hamming shaping
  (< +/- 0.5 dB deviation, a pulse-shaper property).
- WaveShaper 0-35 dB / ~50 dB values: cited specification of setup equipment (ref. 26).

Judgment calls:
1. Ring and comb as two classes of one device (cross-noted); FSR on the ring row, line spacing on the comb row as
   `channel_spacing_ghz` / `channel_spacing_nm` (the paper says "line spacing" / "comb spacing"; the autocorrelation
   after line-by-line phase compensation characterizes the shaped output, not pulses of the comb itself).
2. Q / ER wavelength: the text gives none for the pump resonance; the Fig. 2 inset axis reads 1548.36-1548.37 nm
   (`wavelength_inferred` true). The comb was pumped at 1549.3 nm (thermal detuning, not stated by the paper).
3. Chip IL "about 4 dB": scope fiber_to_fiber (lensed fibers in and out); off-resonance not stated, said so in
   condition; C band inferred from the Fig. 2 scan.
4. Comb span "~250 nm above the sensitivity of OSA": level not stated in dB, entered as approx with that wording.

## lit:chen2014e (5 components / 21 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_chen2014e_pl_6core_r7p5 | mode_converter.mdm_mux | double-pass MDL 5 dB (1.4x up-taper), > 12 dB (no taper), 5.7-7.1 dB (1.24x) and 5.6-6.6 dB (1.32x) read off Fig. 9, single-SMUX MDL 2.5 dB (author_estimate), CIL 3.8 dB (scope unspecified), d 6 um, 6 inputs / 1 output |
| cmp_lit_chen2014e_pl_6mode_dual_packaged | mode_converter.mdm_mux | loop-through MDL ~7 dB, link CIL < 8 dB (fiber_to_fiber), V-groove pitch 127 um |
| cmp_lit_chen2014e_pl_3core_design | mode_converter.mdm_mux (design) | simulated MDL < 1 dB and CIL < 1 dB (index contrast 4.5e-3 / 6e-3, original FMF) |
| cmp_lit_chen2014e_pl_6core_design | mode_converter.mdm_mux (design) | simulated MDL < 1 dB (6e-3, 1.4x up-taper), MDL and CIL < 0.5 dB (1e-2, r 4-5 um) |
| cmp_lit_chen2014e_pl_15core_design | mode_converter.mdm_mux (design) | simulated MDL ~5.5 dB (6e-3, 1.4x, r 6.5 um) and ~0.9 dB (1e-2) from Fig. 8(c); to a step-index FMF MDL ~2.3 dB, CIL ~0.85 dB (Fig. 12) |

Fab empty: no fabrication org named (authors at TU/e COBRA, Bell Laboratories Alcatel-Lucent, UC Davis); the FMF
up-tapering station and the epoxy assembly have no named maker. Platform empty on all five rows: the substrate of the
laser-inscribed waveguides is never named ("transparent substrate"; the simulations use an index of 1.44).

Not entered:
- Simulated supermode MFDs (17 / 16 / 15 / 14 um at index contrast 6e-3; 11 / 11 / 12 / 14 um at 1e-2, r 4 um; p.3):
  no MFD parameter for mode_converter. FMF MFDs 10 / 12 / 14 / 15 um: cited (ref. 3).
- Effective-index and cutoff curves (Figs. 2, 4, 6), cutoff radii (6.5 um, 5.7 um, 7 um): no parameter.
- "1 dB MDL and more than 0.5 dB CIL improvement" (6-core, p.5) and "3 dB MDL and 1 dB CIL drop" (15-core, p.5):
  improvements, not values; the 15-core 5.5 dB point is the Fig. 8(c) reading at the r the text names.
- Index contrast < 6e-3 for current processes and 0.3 dB/cm laser-written waveguides (p.2): cited (refs. 12-14).
- Up-taper geometry (> 5 mm linear taper, < 0.005 deg, 2 mm flat section, 175 um cladding): fiber taper with no
  performance value of its own; in component notes.
- First outer-ring radius r (7.5 um fabricated; swept in simulations): no lantern geometry parameter; in core_material.

Judgment calls:
1. Single-lantern reflection measurement and the packaged loop-through pair are separate rows (different assembly:
   butt-coupled vs glued with FMF pigtails and a 50 m FMF), cross-noted.
2. The 2.5 dB single-SMUX MDL is the paper's halving of the 5 dB double-pass value ("approximately half"):
   author_estimate (MDL does not add linearly; rests on the equal-pass approximation), not derived.
3. CIL 3.8 dB: scope `unspecified`; the paper defines CIL as the average coupling loss over all modes but does not
   say whether the reflection-mode value is single-pass or which interfaces it covers.
4. Simulation design rows: one row per lantern size (3 / 6 / 15 cores); index contrast, r and FMF up-tapering ratio
   are conditions of the sweep, not separate rows. Simulated CIL scoped `device_total` (lantern plus coupling to the
   FMF via the transfer matrix), as the merged birks2012 BPM lantern rows. 1550 nm inferred from the mode-solver
   statement (p.2).
5. Fig. 9 traces entered as ranges for the 1.24x and 1.32x tapers (extracted_from_figure, +/- 0.2 dB); the 1.4x and
   packaged traces only as the printed values with the read ranges in notes.

## Missing fab / facility orgs

None required: no fab or facility statement names an org missing from the registry (`org_cornell_university` used
for dong2007). Orgs printed only as material suppliers or affiliations: ChG Southampton Ltd. (frantz2006 p.3, glass
supplier, note), SFA, Inc. (frantz2006 p.1, author affiliation).

## Registry gaps (skipped value + locator + proposed definition)

1. `signal_enhancement_db_per_cm` (amplifier): frantz2006 2.8 dB/cm, p.6 Sec. 3 (also lit_282 osorniomartinez2025a
   ~16 dB/cm). Definition: pump-on minus pump-off signal transmission per unit amplifier length, not corrected for
   absorption; length and pump in condition.
2. `fluorescence_lifetime_ms` (amplifier, laser): frantz2006 1.1 +/- 0.1 ms, p.5. Definition: 1/e decay time of the
   gain-ion emission of the stated transition, pump wavelength in condition.
3. `center_wavelength_nm` allowed for amplifier (emission / gain peak): frantz2006 1537 nm (1480 nm pump), p.4.
4. `mfd_chip_um` allowed for mode_converter: chen2014e simulated supermode MFDs 17 / 16 / 15 / 14 um, p.3 Sec. II-B
   (mode named in `mode`).
5. `index_contrast` (waveguide_platform, mode_converter): chen2014e Delta n around 6e-3 (p.5, approximated from
   dimension and measured NA). Definition: core minus cladding refractive index of a laser-written / diffused
   waveguide, method in condition.
