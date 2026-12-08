# lit_497 batch report

Papers: lit:miscuglio2019, lit:faneca2021, lit:nozaki2007, lit:takesue2008. verified_on 2026-12-07. Totals:
10 components, 67 metric rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_497
--dry-run`: 0 errors (the 3 duplicate warnings are on merged rows of other papers).

Page-1 titles match the source rows for all four (miscuglio2019 "Roadmap on Material-Function Mapping for
Photonic-Electronic Hybrid Neural Networks", arXiv 1905.06371v2; faneca2021 "Towards low loss non-volatile phase
change materials in mid index waveguides", arXiv 2101.11127v1; nozaki2007 "Room temperature continuous wave
operation and controlled spontaneous emission in ultrasmall photonic crystal nanolaser", OE 15(12) 2007; takesue2008
"Generation of polarization entangled photon pairs using silicon wire waveguide", OE 16(8) 2008). No correction or
erratum. miscuglio2019 and faneca2021 are arXiv preprints of the listed journal papers: kept, noted on the
faneca2021 rows (miscuglio2019 has no rows). Figure values were checked on the page renders and embedded figure
images (faneca2021 p.5-8, nozaki2007 p.4, miscuglio2019 p.7 and p.12).

## lit:miscuglio2019 (0 components / 0 metrics)

Roadmap / perspective on memristor-photonic hybrid neural networks; no device of its own and no own simulation
result. Not entered (all cited, rule on cited values):
- Fig. 2 radar charts (integrability, compactness, energy efficiency, speed, ER/IL of Si, ITO, graphene, LiNbO3,
  organic, plasmonic, III-V/Si modulators and EAMs; refs. 26-33, 58-64); the integrability score is a qualitative
  rating.
- Fig. 3 table (floating gate 328 x 0.45 um, 35-45 pJ, 20 dB; GST synapse ~400 pJ, > 2^3 levels; Ag filament
  memristor 2 x 2 um, ~0.01 pJ, 4.2 dB; refs. 90-97); "ideal performance" column is a target.
- Text values: ITO MZM VpiL 0.52 V mm (ref. 28, the authors' own earlier paper), SOI loss < 1 dB/cm and bends < 5 um
  (refs. 41-42), Si3N4 < 10 dB/m (ref. 53), GST 3-bit / 400 pJ (ref. 92), 5-level GST cell (ref. 94), modulator
  targets (> 3 dB ER, < 1 dB IL, > 25 GHz, < 10 fJ/bit), AO-NN projections (ref. 24, own earlier prediction).

## lit:faneca2021 (4 components / 39 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_faneca2021_sb2s3_o_band_cell | phase_shifter.phase_change | crystalline excess loss 310 dB/cm (0.031 +/- 0.003 dB/um), amorphous < 1 dB/cm, delta n_eff 0.05, IL_pi 0.39 dB, MZI ER > 20 dB, width 900 nm, SiN 300 nm, etch 300 nm, BOX 2 um, cell lengths 2-125 um |
| cmp_lit_faneca2021_sb2s3_c_band_cell | phase_shifter.phase_change | 230 dB/cm (0.023 +/- 0.005), < 1 dB/cm, delta n_eff 0.02, IL_pi 0.89 dB, ER as high as 30 dB (best), geometry as above (width 1200 nm) |
| cmp_lit_faneca2021_sb2se3_o_band_cell | phase_shifter.phase_change | 770 dB/cm (0.077 +/- 0.009), < 1 dB/cm, delta n_eff 0.03, IL_pi 1.68 dB, ER > 20 dB, geometry (900 nm) |
| cmp_lit_faneca2021_sb2se3_c_band_cell | phase_shifter.phase_change | 700 dB/cm (0.07 +/- 0.01), < 1 dB/cm, delta n_eff 0.05, IL_pi 1.15 dB, geometry (1200 nm) |

Not entered:
- Grating couplers (10 x 37 um, period 1038 / 1238 nm, fiber 10 / 15 deg) and 3-dB MMIs (41 x 9 um, 64 x 11 um):
  geometry only, no performance value (GC loss only normalized out). Not rows.
- Bare unbalanced MZIs (FSR 13 nm O band, 31 nm C band; delta L 60 / 40 um): test interferometers; FSR and delta L
  kept in component notes.
- Dip shifts per cell length (Sec. 3 text; raw inputs of the delta n_eff values); delta n_eff of each state against
  the bare waveguide (Figs. 4, 7, figure only, scattered).
- L_pi (13.1 / 38.75 / 21.83 / 15.5 um): no parameter; kept in the condition of the IL_pi rows.
- PCM material index contrast 0.60 / 0.58 / 0.77 / 0.82, k < 1e-4, crystallization temperatures 290 / 190 C,
  bandgaps 1.48 / 1.98 eV (refs. 57-58, cited); Table 1 GST (ref. 53) and GSST (ref. 59, simulated) rows; intro
  values of GSST couplers / rings / MZMs (refs. 45, 54, 55).
- PCM thickness (20 +/- 4) / (15 +/- 4) nm: no parameter for a cladding film on a phase shifter; in core_material.

Missing fab / facility orgs: none (no fabrication statement naming an org; passive "were fabricated", p.3; no
facility acknowledged; funding only).

Judgment calls:
- One row per PCM x band design (0.9 um O-band and 1.2 um C-band waveguides); the 2-125 um cell lengths are not
  separate rows because the reported values are slopes / contrasts fitted over all lengths (fang2021 / shoaa2025
  precedent).
- Crystalline loss: `excess_prop_loss_db_per_cm` (loss added by the cell over the bare arm, from the MZI ER via Eq. 1,
  slope of the linear fit in Figs. 3 / 6), `derived` for the dB/um -> dB/cm conversion, method `cutback`
  (multi-length slope). The text introduces the Sb2S3 values with "as low as", but they are the single fit slope of
  Fig. 3 (Table 1 alpha_c), so `statistic` was left empty rather than `best`; coordinator may prefer `best`.
- delta n_eff `derived` (the authors' Eq. 2 on their measured shifts and FSR; shoaa2025 precedent).
- IL_pi rows (`insertion_loss_db`, `per_component`, `derived`): the authors' product alpha_c x L_pi for a cell of
  the pi-shift length, not a measured cell; Sb2Se3 C band prints 1.15 dB while 0.07 x 15.5 = 1.09 dB (printed value
  kept, note).
- MZI extinction ratios entered as `extinction_db` on the phase-shifter rows (registry definition allows the
  extinction of an interferometer for phase shifters); Sb2Se3 C band has no stated ER.
- Waveguide width entered from the printed "1.2 x 0.3 um2" in nm (`derived`).

## lit:nozaki2007 (4 components / 22 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_nozaki2007_h0_nanolaser | laser.other | effective pump threshold 1.2 uW (author_estimate), irradiated threshold about 36 uW (Fig. 2(c) top axis), QW confinement 9.2 % (author_estimate), lasing peak about 1593 nm (fig) |
| cmp_lit_nozaki2007_h0_cavity | resonator.photonic_crystal | Q 20,000 at 0.8 Pth (derived from 0.08 nm), linewidth 80 pm, passive Q 1.3e5 (simulated), Vm 0.15 (lambda/n)^3 (simulated), a 560 nm, hole 319.2 nm (derived), slab 140 nm |
| cmp_lit_nozaki2007_h1_nanolaser | laser.other | effective threshold about 2.4 uW at 263 K (author_estimate), irradiated about 55 uW (fig), QW confinement 9.2 % |
| cmp_lit_nozaki2007_h1_cavity | resonator.photonic_crystal | Q 1,500 and 1.0 nm width (author_estimate, "estimated"), passive Q 1.1e3 (simulated), Vm 0.28 (lambda/n)^3 (simulated), a 480 nm, holes 297.6 / 249.6 nm (derived), slab 140 nm |

Not entered:
- Peak over background 40 dB (H0) / 25 dB (H1): no parameter; not printed as side-mode suppression (shi2017 was
  entered as `smsr_db` only because that paper also printed SMSR).
- H0 resolution-limited width 0.06 nm above threshold (setup-limited).
- Purcell factors 25 / 13 (calculated with assumed parameters a_p = 0.4, n = 3.4, 8.8 nm homogeneous width), FC
  10 / 7 and averaged C' 0.94 / 0.92 (rate-equation fits), C = 0.4 (calculated, ref. 32): no parameter (registry
  gap).
- Spontaneous-emission decay lifetimes (< 0.4 ns H0, < 1 ns PC area, 2-3 ns wafer; Fig. 4 / 5): carrier
  recombination lifetimes, no parameter.
- Hole sidewall roughness < 10 nm (statistic not stated; kept in core_material text).
- Thermal resistance > 1e6 K/W (ref. 22) and the earlier pulsed RT operation (refs. 20, 21): cited.
- Hole shift s/a = 0.28 (157 nm): no parameter; in the cavity notes. Rate-equation parameters of Table I / Figs. 6-7
  (calculated curves, no device metric).
- H1 lasing wavelengths (double dipole-mode peak near 1.585-1.59 um): two peaks, not read as one value.

Missing fab / facility orgs: none (passive fabrication paragraph p.3, no org named; acknowledgment lists funding only:
JST CREST, MEXT, JSPS).

Judgment calls:
- One device in two classes (laser.other + resonator.photonic_crystal with cross-notes; li2017 precedent), since the
  registry has no laser Q parameter.
- Platform `inp_membrane` (GaInAsP/InP QW air-bridge PhC slab; matsuo2012 precedent).
- Effective pump thresholds `author_estimate` (rest on the 22 % absorption efficiency of ref. 29 and an assumed
  cavity overlap; matsuo2012 precedent); the irradiated thresholds were read off the top axis of Figs. 2(c) / 3(c)
  (`extracted_from_figure`, approx); they equal Peff / (0.22 x overlap).
- H0 Q 20,000 `derived` (lambda / 0.08 nm, the authors' arithmetic); H1 Q 1,500 and 1.0 nm `author_estimate`
  (the width is printed as "estimated" in the transparent state, method not stated).
- No wavelength is printed for any value; band `l_band` with `wavelength_inferred` from the inset spectra (peaks near
  1.59-1.60 um, H0 read as about 1593 nm +/- 5 nm).
- H1 values carry 263 K (Fig. 3(c) label; text "near RT (263 K)").
- Vm printed pairs are mutually inconsistent (0.019 um3 = 0.15 vs 0.028 um3 = 0.28 (lambda/n)^3); entered as printed
  with a note.
- Confinement factor 9.2 % "into the QW" entered as `author_estimate` on both laser rows (same wafer, model input);
  the number of wells is not stated.

## lit:takesue2008 (2 components / 6 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_takesue2008_si_wire_waveguide | waveguide_platform.straight | loss 3.1 dB for the 1.09 cm guide (device_total, author_estimate), width 460 nm, Si 220 nm, length 10900 um (derived), BOX 3 um |
| cmp_lit_takesue2008_output_fiber_coupling | fiber_chip_coupler.other | output-facet coupling loss about 4 dB (per_facet, author_estimate) |

Not entered:
- Propagation loss in dB/cm (3.1 / 1.09 = 2.8 dB/cm): would assume the 3.1 dB excludes the facets, which the paper
  does not state.
- Effective area 0.04 um2 (sentence carries ref. 27; whether computed here is unclear) and nonlinearity > 1e5
  1/W/km (attributed to the authors' earlier paper, ref. 17).
- Photon-pair results: visibilities 95.9 +/- 9.0 % / 82.9 +/- 7.1 %, coincidence 1.8 cps, mu about 0.05, pair
  temporal width 18 ps FWHM, theoretical visibility 93.1 %, collection efficiencies 2.7e-3 / 5.5e-3 (registry gap,
  no photon-pair parameters).
- Setup parts (PBS, polarization controllers, circulator, FBG, AWG with 0.2 nm channels, 0.8 nm band-pass filters
  with 1.0 / 1.2 dB loss, InGaAs APDs 10 % QE, dark counts 1.4e-5 / 3.2e-5 per gate; channel losses 15.7 / 12.6 dB):
  measurement equipment.
- Outlook values (< 1.5 dB, 6 cm, 4 cm phase-matched, 5x efficiency, < 1 dB coupling): projections.

Missing fab / facility orgs: none (passive "was fabricated on an SOI wafer" with the process cited, ref. 26, p.4; all
authors at NTT but no fabrication statement; no acknowledgment section).

Judgment calls:
- Waveguide loss as `insertion_loss_db` scope `device_total`, `author_estimate` (origin not stated; ikeda2020
  precedent), C band inferred from the experiment's wavelengths.
- Platform `soi` (not `soi_strip`): the paper says "silicon wire" but does not state the etch.
- Coupling loss as `fiber_chip_coupler.other` (coupler type not stated; savanier2016 precedent), scope `per_facet`.

## Registry gaps (proposed, with skipped values)

- `purcell_factor` (laser, resonator; "Purcell factor F as calculated or fitted, definition in condition"):
  nozaki2007 F = 25 (H0) / 13 (H1), p.5 Sec. 3 (calculated).
- `spontaneous_emission_factor` (laser; "fraction of spontaneous emission into the lasing mode, beta / C', method in
  condition"): nozaki2007 C' 0.94 / 0.92, p.6-7 Sec. 4 (rate-equation fit); li2017 beta 0.1 was also skipped.
- Photon-pair source parameters (already on the owner list): two-photon interference visibility (%), coincidence
  rate, mean pair number per pulse; takesue2008 p.5 Sec. 3 (95.9 / 82.9 %, 1.8 cps), p.4 (mu about 0.05).
- `pi_shift_length_um` (phase_shifter; "actuator length for a pi phase shift, L_pi = lambda / (2 delta n_eff)"):
  faneca2021 Table 1 p.8 (13.1 / 38.75 / 21.83 / 15.5 um).
- PCM film thickness for phase_shifter (e.g. allow `layer2_thickness_nm`): faneca2021 p.4 (20 +/- 4 nm Sb2S3,
  15 +/- 4 nm Sb2Se3).
