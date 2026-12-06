# Batch lit_454 report (distill, 2026-12-05)

Papers: lit:lomonte2021, lit:lukashchuk2024, lit:zhao2023, lit:luo2020. Output: 16 components, 107 metric rows,
10 attribute rows (`component_attributes.csv` for the one modulator row). `merge_component_staging.py --dry-run`:
0 errors (3 duplicate-value warnings, all from other merged batches). Page-1 titles match the source rows for all four
papers; none is a correction or another paper. No values from comparison tables, cited work or other papers were
entered. No existing rows for these sources in `data/components`.

## lit:lomonte2021 (Nat. Commun. 2021; cached text arXiv v2) - 7 components / 56 metrics / 10 attributes

| component | class | metrics |
|---|---|---|
| cmp_lit_lomonte2021_snspd | photodetector.snspd | 15: OCDE ~24 % (Det1) / ~27 % (Det2) max; Ic 14 / 12.5 uA; DCR ~2 Hz at 0.85 Ic; 1/e decay 6.215 / 5.379 ns (Fig. 3(c)/(d)); jitter FWHM 40.2 ps (RT amp) / 17.1 ps (cryo amp) at 1550 nm; simulated absorption 0.35 dB/um -> 3500 dB/cm; wire 100 um x 75 nm x ~5 nm; WG 1100 x 300 nm |
| cmp_lit_lomonte2021_eo_mzi | modulator.mzm | 18: Vpi 17.8 V (1.3 K, 1 kHz), 15.5 V (RT, 1 kHz), 16.5 V (dc, 1.3 K); VpiL ~2.6 (RT) / ~3 (cryo) V cm; bw3db ~4 GHz at both temperatures (eo_s21); static ER > 30 dB (Det2) / ~15 dB (Det1); IL 0.82 dB mean n=6 + 0.24 std (de_embedded vs reference DC); length 1700 um, gap 1.7 um, film 300 nm, width 1100 nm, sidewall ~62 deg (AFM), HSQ 0.75 um, BOX 4.75 um |
| cmp_lit_lomonte2021_dc | splitter.directional_coupler | 1: split ~56 % |
| cmp_lit_lomonte2021_wg_straight | waveguide_platform.straight | 7: 0.22 dB/cm RT, 0.20 dB/cm 1.3 K (ring_extraction, 1530-1550 nm); geometry |
| cmp_lit_lomonte2021_bend_r70 | waveguide_platform.bend | 3: 0.68 dB/cm RT, 0.60 dB/cm 1.3 K for R 70 um |
| cmp_lit_lomonte2021_racetrack | resonator.ring | 9: QL 5.2e5 (RT) / 6.4e5 (1.3 K); Qi ~1e6 (RT, measured) / ~1.2e6 (cryo, author_estimate); FWHM 3 / 2.4 pm; R 70 um; geometry |
| cmp_lit_lomonte2021_metal_loaded_wg | waveguide_platform.other | 3: metal-induced absorption ~5 dB/cm RT, ~3.7 dB/cm 1.3 K (gold-stripe racetracks); stripe length 500 um |

Attributes (eo_mzi): eo_material lithium_niobate, eo_effect pockels, integration monolithic, electrode_type other
(GSG on the HSQ cladding, lumped / traveling-wave not stated), temperature_class cryogenic, crystal_cut x-cut,
waveguide_orientation, electrode_metal (Au with Cr adhesion), substrate, driver. drive / vpi_convention not set (not
stated).

Fab `org_university_of_munster` (author contributions: two named authors fabricated the device, p.13; all authors at
Muenster), facility `org_munster_nanofabrication_facility` (acknowledgment: support in nanofabrication related
matters, p.13), as in the grottke2020 / pfister2025 rows. Wafer supplier NanoLN in notes.

Not entered:
- Grating coupler peak efficiency ~-4.5 dB (p.2): printed with a citation to the authors' earlier grating-coupler paper (ref. 41).
- DC bias-drift < 0.05 dB over 12 h at 1.3 K (p.7, Fig. 4(d)) and < 1 s relaxation at RT: no registry parameter (notes).
- High-speed modulation visibility ~60 % at 100 MHz and 1 GHz with 5 Vpp (p.9): not an ER (partial swing); notes.
- Projected IL < 0.1 dB with 2 um gap and Al adhesion layer (p.11): numerical estimate for an unbuilt variant.
- > 30 dB simulated detector absorption over 100 um (p.4): follows from the 0.35 dB/um row.
- r33 ~30 pm/V (p.2): material value, not a device value.
- Earlier-work values in the introduction (OCDE 46 %, 5 dB/cm NbN detectors, 6 / 2.7 dB/m losses, MEMS 0.5 dB / 2 V): rule 3.

## lit:lukashchuk2024 (Nat. Commun. 2024; cached text arXiv v1) - 3 components / 16 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_lukashchuk2024_vernier_laser | laser.tunable | 7: 1566 nm; 3 mW (340 mA, 26 C, plane unspecified); SMSR 50 dB; feedback reflection up to 20 %; PZT tuning ~1.06 pm/V (derived from ~130 MHz/V); chirp nonlinearity RMSE 0.057 % (16 us, 1.78 GHz); heater power ~30 mW |
| cmp_lit_lukashchuk2024_vernier_rings | resonator.ring | 3: FSR 96.7 / 97.9 GHz; loaded linewidth 200 MHz (author_estimate, origin not stated) |
| cmp_lit_lukashchuk2024_edwa | amplifier.rare_earth | 6: gain 13 dB; output 22 mW -> 13.42 dBm (derived); length 21 cm; 700 x 2100 nm; mode-Er overlap ~50 % (author_estimate) |

Fab empty on all three: no fabrication statement for the Si3N4 / PZT chip or the RSOA; "A.B. and A.V. performed hybrid
packaging of the laser" (p.9) is an assembly step; the EDWA was "developed" by three authors and the Si3N4 spirals
"were fabricated with the photonic damascene process" (no org named). EDWA facility
`org_university_of_surrey_ion_beam_centre` ("performed at the University of Surrey Ion Beam Centre via commercial
service", p.11), as in the liu2022 EDWA row.

Not entered:
- HV-AWG ASIC (130 nm SiGe BiCMOS, 15-22 V output, 26 pF load, 1.28 / 2.35 mW, SI Fig. 1): electronics, no component class.
- Frequency noise 1e4 Hz2/Hz at 10 kHz and 127 Hz2/Hz floor (p.2): sentence carries a citation (ref. 23).
- EDWA 24 dB off-chip net gain (p.2, p.7): the authors' earlier result (ref. 11).
- Ranging results (11.5 cm resolution, 1.5 cm precision, 10 m, 60 kHz beatnote): system-level, not a component.
- Er lifetime ~3.4 ms, Er concentration (printed "3.25 x 10^20 ions/cm", unit as printed): no parameter (notes / core_material).
- Vernier frequency 8.7 THz: no parameter (notes).

## lit:zhao2023 (APL Photonics 2023; cached text arXiv v1) - 4 components / 24 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_zhao2023_ppln_l5mm / _l7p5mm / _l12p5mm / _l15mm | frequency_converter.shg | 6 each: main QPM pump peak read from Fig. 2(c)/(f)/(i)/(l): 1594.5 / 1573.0 / 1590.0 / 1585.6 nm (extracted_from_figure, +/- 0.5 nm); length; period 2.46 um; film 300 nm; etch 150 nm; width ~850 nm |

Fab empty ("were fabricated", no org named; authors at Nokia Bell Labs and City University of Hong Kong; the
acknowledgment thanks colleagues for help in fabrication, which is not a fab statement). Platform lnoi_rib (150 nm
etch in 300 nm film).

Not entered:
- No SHG conversion efficiency or SH power is reported anywhere in the paper.
- Spectrum fidelity 0.46 / 0.24 / 0.17 / 0.15 (p.4): no registry parameter (notes; see registry gaps).
- Table 1 estimated geometry variations (p.5): model estimates explaining the infidelity; no parameter (notes).
- Poling duty cycle 52.83 +/- 2.28 % for the 15 mm electrode (p.3): fill_factor is not allowed on frequency_converter (notes on the 15 mm row).
- d(delta beta)/dw, /dh, /dt sensitivities (p.5, simulated): no parameter.
- Film thickness maps (Fig. 3, Filmetrics): profiles, no single value; AFM twin-chip variations not printed as numbers.

## lit:luo2020 (Sci. China Phys. Mech. Astron. 2021) - 2 components / 11 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_luo2020_er_microdisk_laser | laser.other | 6: pump threshold 0.292 mW; differential efficiency 6.5e-5 %; lasing ~1531.8 nm; output ~3.5e-7 mW (Fig. 4(d) read, highest point); film 600 nm; BOX 2 um |
| cmp_lit_luo2020_er_microdisk_typical | resonator.disk | 5: QL 1.25e6 at 971.30 nm (typical); Qi ~1.25e6 (author_estimate, regime asserted); R 45 um (typical disk); film; BOX |

Fab `org_nankai_university`: first-person "we fabricated" (p.2) with all authors at Nankai University (one author
also lists two collaborative innovation centers). Platform suspended_lnoi (BHF undercut silica pillar; liu2020f /
luo2017 precedent).

Not entered:
- Mode splitting of the Fig. 2(b) doublet (~0.9 GHz on the axis): `mode_splitting_ghz` is defined for supermode splitting; not printed either.
- Cavity-mode linewidth ~0.001 nm ("should be", p.3) and the OSA-limited signal width: not measured values.
- Er concentration 1.9e25 ions/m3 (estimated from Q, p.3): no parameter.
- "Several GHz" thermal tuning of the signal (p.4): no number.
- Introduction values (Q 1e7, 0.027 dB/cm, 73.8 % coupling, r33, d33): cited (rule 3).

## Judgment calls for the auditor

1. lomonte2021 SNSPD as one row with Det1 / Det2 in conditions (same design, two instances at the two MZI outputs), not two rows.
2. lomonte2021 OCDE `measured` although the flux calibration assumes equal input / output grating coupler efficiency (p.11); brisson2023 precedent.
3. lomonte2021 VpiL 2.6 / 3 V cm `measured` (printed by the paper as its estimate from Vpi x 1.7 mm; the modulator ruling treats a printed product as measured) - could be `derived`.
4. lomonte2021 MZI IL scope `de_embedded` with method `reference_structure` (normalized to the on-chip reference DC device); wavelength 1520 nm inferred from the Fig. 2(c) Gaussian maxima; temperature not stated.
5. lomonte2021 racetrack RT intrinsic Q ~1e6 `measured` (critical coupling reached by a gap sweep, dip near zero in Fig. 2(a)); cryogenic ~1.2e6 `author_estimate` (regime not settled).
6. lomonte2021 metal-induced absorption entered on a separate `waveguide_platform.other` test row with `absorption_loss_db_per_cm`, `measured` although the RT value is worded "extrapolated" (per-length value from 500 um stripes); alternative is a registry gap on the modulator row.
7. lomonte2021 DC split 56 % `measured` with method unspecified (determined "from our measurements"; port not stated).
8. lukashchuk2024 laser fab empty despite "A.B. and A.V. performed hybrid packaging of the laser" (both EPFL); packaging treated as assembly, not fabrication.
9. lukashchuk2024 PZT tuning 130 MHz/V converted to 1.06 pm/V `derived` (origin of 130 MHz/V not stated); ring FSR / linewidth `author_estimate`.
10. lukashchuk2024 EDWA mode-Er overlap ~50 % entered as `confinement_factor_pct` (`author_estimate`); likely the same value as the authors' earlier EDWA paper, but printed here without citation.
11. zhao2023 main-peak wavelengths are figure reads of the measured end-point spectra (only performance metric on each row).
12. luo2020 Q, radius and lasing values kept on two rows (typical disk vs lasing disk; identity not stated), no cross-row assignment of the radius to the laser.

## Missing orgs

None: University of Muenster, Muenster Nanofabrication Facility, University of Surrey Ion Beam Centre, Nankai University
are registered. NanoLN (wafer supplier, lomonte2021 p.10) is note-only (alias exists for Jinan Jingzheng Electronics).

## Registry gaps

- Spectrum fidelity of a QPM spectrum (frequency_converter): zhao2023 p.4, values 0.46 / 0.24 / 0.17 / 0.15; proposed `qpm_spectrum_fidelity` (unitless, definition of Santandrea et al. 2019).
- Poling duty cycle (frequency_converter): zhao2023 p.3, 52.83 % +/- 2.28 %; proposed `poling_duty_cycle_pct` or allow `fill_factor` on frequency_converter.
- Modulator dc bias drift: lomonte2021 p.7, < 0.05 dB over 12 h at 1.3 K; proposed `bias_drift_db` (output change over a stated time at a dc bias).
- Laser FM chirp excursion / chirp rate and GHz mode-hop-free tuning range: lukashchuk2024 p.4 (> 2 GHz at 15 V, 23 us), p.6 (1.78 GHz over 16 us, ~110 THz/s), p.11 (3 GHz limit); proposed `chirp_excursion_ghz`, `chirp_rate_thz_per_s`, `tuning_range_ghz`.
- Er excited-state lifetime (amplifier): lukashchuk2024 p.11, ~3.4 ms; proposed `emission_lifetime_ms`.
- Rare-earth concentration (amplifier, laser, resonator): lukashchuk2024 p.4 (3.25e20), luo2020 p.3 (1.9e25 ions/m3 estimated); proposed `dopant_concentration_per_cm3`.
- Backscatter doublet splitting on resonators (`mode_splitting_ghz` limited to supermodes): luo2020 Fig. 2(b), ~0.9 GHz (figure only).
