# lit_594 batch report

Distilled 2026-12-12. Papers: lit:ye2008, lit:yang2016, lit:pendry2006. Totals: 2 components, 13 metric rows, 0 attributes.
Validation: `merge_component_staging.py data/_staging/components/lit_594 --dry-run` -> +2 components, +13 metrics, errors 0.

## lit:yang2016 (Optica 3, 1132, 2016): 2 components / 13 metrics

Page-1 title matches the source row. Clean text layer; values checked against the page renders (pp.1-3).

- `cmp_lit_yang2016_silica_resonator_22ghz` (resonator.other, silica, fabricated): 11 metrics
  - fsr_ghz 21.9733 (family A) and 21.9654 (family B), measured (Taylor fit of own dispersion data), p.2
  - d2_khz 15.2 (A) and 18.6 (B) from the dispersion fit; 14.7 (A) from the repetition rate vs self-frequency-shift fit (Fig. 2(d)); measured
  - mode_splitting_ghz 0.213 derived (2 x G/2pi, G/2pi = 106.5 MHz printed; the paper determines G from the minimum branch separation, Eq. (1))
  - q_intrinsic > 2e8 typical, author_estimate (no extraction method / coupling regime), C band inferred
  - kappa_intrinsic_mhz < 1 typical, author_estimate (printed "cavity linewidths were less than 1 MHz" right after the intrinsic Q)
  - q_loaded 1.66e8 measured (Fig. 2(c) caption, "Q = 166 million (measured)", unqualified -> loaded), C band inferred
  - extinction_db 6.99 approx derived (printed ~20 % on-resonance transmission of the hybrid families)
  - radius_um 1500 derived (3 mm diameter)
- `cmp_lit_yang2016_soliton_dw_comb` (laser.comb, silica, fabricated): 2 metrics
  - repetition_rate_ghz ~21.973 extracted_from_figure (Fig. 1(b) inset offset label; Fig. 2(d) shows 70-320 kHz below D1A in notes)
  - pulse_width_fs 137-224 range, n = 14, extracted_from_figure (Fig. 2(c) x-axis 1/tau_s^4 about 400-2880 ps^-4 converted; tau_s is the sech2 fit parameter)

Values not entered and why:
- D3/2pi -14.7 Hz (A), -17.2 Hz (B); omega_B(0) - omega_A(0) = 1.261 GHz: no registry parameter.
- Photothermal resonance shift ~-40 MHz/mW and estimated D1 thermal tuning ~-4.5 kHz/mW (p.3): per mW of optical power, no parameter (tuning_efficiency_pm_per_mw is heater / electrical input).
- Dispersive-wave maximum near 198.62 THz (mu ~ 235) and its tuning 198.07-198.53 THz with self-frequency shift -115 to -505 GHz (Fig. 2(d)); dispersive-wave power < 0.2 % of soliton power; Raman self-frequency shift values: no parameter (in component notes).
- Comb span: Fig. 1(b) spectrum 184-202 THz, no level stated.
- Total soliton power < 1 mW: cited to the authors' earlier work (ref. 13), not entered.
- Printed "22 GHz FSR" (p.1): rounded duplicate of the family-A FSR.
- Pump-resonator detuning 7.8-21.1 MHz: operating condition (in the pulse-width condition and comb notes).

Missing fab / facility orgs: none missing from the registry. Fab empty: "was prepared [19]" (p.1), no fabrication statement. Kavli Nanoscience Institute (`org_kavli_nanoscience_institute`) appears only in the p.4 Funding list with DARPA and NASA: not a facility (funding-list precedent, as in yi2015 / suh2018).

Judgment calls:
1. Subtype `resonator.other`, not `resonator.disk`: the paper says only "silica microresonator (3 mm diameter)" with fiber-taper coupling; disk / wedge geometry is only in the cited ref. 19. The authors' earlier 22 GHz devices (lit:yi2015) are wedge disks, but that comes from another paper. The coordinator may prefer `disk` for consistency with yi2015.
2. Resonator and comb are one physical device in two classes (one row per class, cross-noted).
3. "Cavity linewidths less than 1 MHz" entered as kappa_intrinsic_mhz (restates the intrinsic Q) rather than linewidth_mhz (loaded).
4. mode_splitting_ghz derived as 2G from the paper's Eq. (1); G itself is not a registry parameter.
5. Extinction from "approximately 20% transmission" entered as derived notch depth on the resonator row.
6. Pulse width range computed from the Fig. 2(c) axis reading (pulse widths are not printed); basis extracted_from_figure with the conversion in notes.

Registry gaps:
- Third-order integrated dispersion `d3_hz` (resonator; D3/2pi, sign as printed): -14.7 Hz family A, -17.2 Hz family B, p.2.
- Inter-family coupling rate `mode_coupling_rate_mhz` (resonator; G/2pi of an avoided mode crossing): 106.5 MHz, p.2.
- Photothermal resonance shift per optical power `photothermal_shift_mhz_per_mw` (resonator): ~-40 MHz/mW, p.3; and FSR thermal tuning ~-4.5 kHz/mW.
- Dispersive-wave frequency / tuning of a soliton comb `dispersive_wave_thz` (laser.comb; peak frequency and tunable range in condition): 198.62 THz (Fig. 1(b)), 198.07-198.53 THz (Fig. 2(d)).
- Raman self-frequency shift `soliton_self_frequency_shift_ghz` (laser.comb): about -115 to -505 GHz (Fig. 2(c)-(d)).

## lit:ye2008 (Science 2008; cached arXiv 0804.0254): 0 components / 0 metrics

Page-1 title matches. garbled_text_layer (page 38); text otherwise readable. The paper is a review of state-insensitive (magic-wavelength) optical traps for Sr / Yb lattice clocks and Cs cavity QED. Every experimental value (clock linewidths, magic wavelengths, cavity length 42 um, waist 24 um at 936 / 852 nm, trapping times, fiber-link stability) is reported from cited work, mostly the authors' own earlier papers, and the hardware is bulk optics (optical lattices, two-mirror Fabry-Perot cavity, fiber links) outside the chip-scale scope. Microcavity / atom-chip directions (refs. 58-62) are cited proposals. Nothing entered. No fab / facility orgs.

## lit:pendry2006 (Science 2006; authors' 2025 arXiv repost of the report manuscript): 0 components / 0 metrics

Page-1 title and authors match the source row; the page header is dated 2025 (posted manuscript). The paper is a theory report (transformation optics, cloaking by coordinate transformation, ray tracing and electrostatic illustration); it has no fabricated or designed component with a numerical performance or dimension (the cloak radii and material parameters are symbolic). Nothing entered. No fab / facility orgs.

## Stops

None. No cached file was another paper or a correction notice.
