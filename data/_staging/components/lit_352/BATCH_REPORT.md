# lit_352 batch report

Distilled 2026-11-29. Papers: lit:gatkine2017, lit:miller2012, lit:fang2010a. Totals: 8 components, 90 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_352 --dry-run` -> +8 components, +90 metrics, 0 errors
(the two WARN lines name rows of other batches).

Page-1 titles match the source rows for all three papers (no erratum, no other paper).

## lit:gatkine2017 (AWG spectrometers for astronomy, Opt. Express 2017): 5 components, 60 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_gatkine2017_awg1 | wdm.awg | 29 |
| cmp_lit_gatkine2017_awg2_cleaved | wdm.awg | 11 |
| cmp_lit_gatkine2017_coupling_taper | fiber_chip_coupler.edge | 6 |
| cmp_lit_gatkine2017_sin_wg_2000x100 | waveguide_platform.straight | 10 |
| cmp_lit_gatkine2017_sin_wg_1900x100_polins | waveguide_platform.straight (row_kind design) | 4 |

Values not entered and why:
- Resolving power lambda/dlambda ~1300 (AWG #1, Fig. 6 panel 2, p.11) and 815 (AWG #2, p.15): no parameter (registry gap below).
- AWG loss-budget terms: ~0.7 dB per waveguide-FPR interface (85 %), ~0.3 dB excess curved-waveguide loss (p.11): no parameter for an AWG-internal interface term.
- AWG #2: off-centre (6 um) channel 1-1.5 dB below the central one (two positions, not a channel non-uniformity); avoided ~1.5 dB propagation term (estimate) in the AWG #1 / #2 comparison (p.14).
- Annealing: order-centre shift 4-5 nm and the calculated ~0.3 % SiO2 index rise (p.12).
- Cited values (rule 3 / D259): >90 % coupling of the 0.9 um geometry and ~95 % (~0.22 dB) per facet at 1550 nm (ref. [34], authors' own earlier work); earlier AWG results 1250 resolving power, 13 % / ~80 % throughput (ref. [11]); 1.5 dB/cm taper loss used in Fig. 5 (ref. [34]; kept only as an `includes` note of the simulated row).
- Index contrast 23.7 %, nominal indices Si3N4 ~2.0 / SiO2 ~1.45 (nominal, not measured; in core_material / cladding text only).
- Table 2 rows other than the selected 1.9 um width; Fig. 10 FSR-ratio curves.
- Fig. 6 panel 4 per-channel labels (FWHM 1.0 / 1.1 nm, crosstalk -14.2 / -15.6 dB): covered by the text rows (FWHM 1.2 +/- 0.2 nm, crosstalk -15 to -16 dB above 1540 nm); FSR 9.0 nm and channel spacing 1.6 nm labels are entered.

Judgment calls:
- Fab `org_university_of_maryland_college_park` on the 5 fabricated rows, borderline (D84b / D616 precedent): abstract "our effort to fabricate ... entirely in-house" (p.1) plus staff thanks to the "University of Maryland Nanocenter fabrication laboratory" for help with fabrication techniques (p.18); authors at UMD and the University of Sydney. No facility set (staff thanks, rule 12).
- Overall throughput peak -6.4 dB: wavelength not printed; entered at 1650 nm `wavelength_inferred` (highest red point at the last order centre in Fig. 6 panel 1).
- Abstract crosstalk "about 2% (-17 dB)" entered as its own row (approx, H band inferred) next to the body's -15 to -16 dB; the two disagree, note on the row.
- Annealed values kept on the same component rows with condition "after annealing" (same chip, process step; D-pitfall pre/post processing distinguished).
- Propagation loss 1.5 dB/cm and 2.6 dB/cm `author_estimate` (printed; rests on the cited 95 % coupling efficiency, D429); per-facet ~0.4 dB coupling-and-taper loss `author_estimate` (origin not stated).
- Fig. 5 taper conversion efficiency 97.2 % at 500 um read off the simulated curve (`simulated`, +/- 0.1 %), scope per_component (taper conversion only, fiber overlap excluded).
- Confinement factors 13.3 % (TE) / ~2 % (TM) `author_estimate` (origin not stated), placed at 1550 nm inferred (mode calculation wavelength of Fig. 1).
- H band (1450-1650 nm) has no band enum: rows with only the measurement band use wavelength_nm 1450 / wavelength_max_nm 1650, band `other`, inferred (dai2010 / desiatov2019 precedent for 1450-1650 ranges).

Missing orgs: "University of Maryland Nanocenter fabrication laboratory" (p.18 Acknowledgments; staff thanks only, so not a facility under rule 12; not in organizations.csv / org_aliases.csv; the merged xie2022 report also lists the Maryland Nanocenter as missing).

## lit:miller2012 (Energy consumption in optical modulators for interconnects, Opt. Express 2012): 0 components

Theory / analysis paper (single author). The only device numbers (background absorption ~2 dB, modulation depths, ~3 dB extinction, 3 fJ/bit and 0.75 fJ/bit) are taken from cited works (refs. [13], [25]; p.15-16) and are modulator metrics (EO atlas, rule 2). Nothing entered.

## lit:fang2010a (WDM 32-channel Si photonic receiver, 320 Gb/s, Opt. Express 2010): 3 components, 30 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_fang2010a_awg_1x32_200ghz | wdm.awg | 19 |
| cmp_lit_fang2010a_nanotaper_edge | fiber_chip_coupler.edge | 3 |
| cmp_lit_fang2010a_ge_wgpd | photodetector.ge_waveguide | 8 |

Values not entered and why:
- Impulse-response FWHM 22.2 ps at -1 V, 1550 nm (p.5 Fig. 5): no parameter (not a 3-dB bandwidth).
- Receiver sensitivity -16 to -19 dBm at BER 1e-11 (all 32 channels), BER vs input power and vs detuning (+/-0.3 nm -> 1e-8 at -18.7 dBm) (p.7-8, Fig. 10): receiver with TIA, no parameter.
- Photocurrent non-uniformity ~4.5 dB (p.6): receiver level (AWG + PD roll-off), not the AWG il_nonuniformity.
- 320 Gb/s aggregate rate (aggregate over channels, data_rate_gbps definition excludes it).
- Minimum 1.5 um pitch between neighbouring arrayed waveguides at the fan-out (not a channel pitch); 1x46 extension (no device).
- Cited values: Ge PD >40 GHz / 1 A/W (ref. [8]), 20 um Ge absorbs at 1550 nm (ref. [20]), surface-illuminated Ge responsivities ~0.3 / ~0.03 A/W (ref. [21]).

Judgment calls:
- Fab empty on all rows: passive "was fabricated on an 8-inch SOI wafer" / "designed and fabricated" with no org named; no acknowledgments; authors at A*STAR IME (one also Jilin University) (D80b; affiliation alone never sets fab).
- One AWG row for the stand-alone reference AWG ("identical parameters") and the AWG inside the receiver; one PD row for the reference WGPD and the 32 receiver PDs; conditions say which instance was measured (rule 9, one row per design).
- AWG on-chip loss 2.5 dB as insertion_loss_db scope de_embedded, method reference_structure (normalized by a short waveguide test structure; majority wdm.awg precedent).
- 1-dB bandwidth "about 40% of the channel spacing" -> 80 GHz `derived`.
- Responsivity ref_plane on_chip (input coupling loss decoupled, p.6); whether the AWG loss is removed for the receiver PDs is not stated (note). Channel-1 responsivity ~0.78 A/W at ~1571 nm read off Fig. 7 (`extracted_from_figure`).
- Dark current "< 1 uA" -> 1000 nA `derived`, bias -1 V taken from the same paragraph (noted).
- Nano-taper tip "about 180 nm": `design_target` (design vs measured not stated).
- Platform `soi` for the AWG (ridge arrays plus channel waveguides, mixed rib / strip) and for the PD and taper.

Missing orgs: none (no fab / facility statement).

## Registry gaps

- `resolving_power` (unit 1) for wdm (spectrometer AWG / echelle): lambda / delta-lambda as reported, measured or design, wavelength in condition. Skipped: gatkine2017 ~1300 (p.11, Fig. 6 panel 2), 815 at 1630 nm (p.15).
- `impulse_response_fwhm_ps` (unit ps) for photodetector: FWHM of the measured impulse response at the stated bias and wavelength. Skipped: fang2010a 22.2 ps at -1 V, 1550 nm (p.5 Fig. 5).
- `receiver_sensitivity_dbm` (unit dBm) for photodetector (receiver with stated TIA, line rate and BER criterion): skipped fang2010a -16 to -19 dBm at 10 Gb/s, BER 1e-11 (p.7). Probably out of scope (receiver-level); listed for the coordinator.
