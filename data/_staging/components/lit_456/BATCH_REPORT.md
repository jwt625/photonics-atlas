# Batch lit_456 report (2026-12-05)

Papers: lit:cole2017, lit:xiang2021b, lit:seimetz2008. Page-1 titles match the source rows for all three (cole2017 is
the arXiv preprint 1610.00080 of the Nature Photonics article, same title).
Validation: `merge_component_staging.py data/_staging/components/lit_456 --dry-run` -> +4 components, +9 metrics,
+0 attributes, 0 errors. No component_attributes.csv (no modulator rows).

| paper | components | metric rows |
|---|---|---|
| cole2017 | 3 | 5 |
| xiang2021b | 1 | 4 |
| seimetz2008 | 0 | 0 |

## lit:cole2017 (Nature Photonics 2017, NIST; soliton crystals in silica WGM resonators)

| component | class | metrics |
|---|---|---|
| cmp_lit_cole2017_wedge_disk_16ghz | resonator.disk | fsr_ghz ~16.4 (author_estimate, p.3 / p.12), d2_khz ~5 (author_estimate, p.12) |
| cmp_lit_cole2017_silica_rod_26ghz | resonator.disk | fsr_ghz ~26 (author_estimate, p.3 / p.12) |
| cmp_lit_cole2017_soliton_crystal_comb | laser.comb | repetition_rate_ghz 16.432 (Fig. 1(c) axis-offset label), rf_beat_snr_db 60 (Fig. 1(c) annotation), both extracted_from_figure (label values, delhaye2007 precedent) |

In scope as fiber-coupled amorphous silica WGM resonators (bino2018 microrod / delhaye2007 toroid precedents; D411
excludes polished crystalline bulk parts).

Values not entered and why:
- Soliton counts (23 in 24 slots, 25-soliton crystal, bursts of 8 / 9 / 10), excess comb power at mode crossings
  (6 dB near 1547 nm, 18 dB near 1541 nm, p.6), cross-correlation error 3.5 % mean / 9.1 % max (Fig. 4, p.16-17),
  3 % spacing range of crystal 3o: no registry parameter.
- Comb span: the Fig. 1(d) crystal spectrum runs past the 1545-1580 nm plot window and no level is stated.
- Pump power (about 30 mW, p.3; 30-80 mW, 2.5-6 x threshold, p.12): condition / notes only; the threshold power
  itself is not printed.
- Fig. 2 spectrum: "first reported by Del'Haye et al." (ref. 29, the authors' earlier paper); not used (D259 / D408).
  No values were taken from it anyway (simulation parameters only).
- LLE simulation parameters, scan rates (3-300 GHz/s), scan period: setup / model values.
- Q, linewidth and geometry of either resonator: not reported (cited to refs. 30, 31).

Missing fab / facility orgs: none enterable. Acknowledgments (p.23) thank two named researchers "for providing the
16 GHz wedge resonators"; their organization is not printed in the paper, so no fab org can be named (component
notes say so). No facility named.

Judgment calls (auditor to rule):
1. FSR ~16.4 (p.3) vs 16.5 GHz (p.12, p.16) vs "16 GHz" (acknowledgments): entered 16.4 approx because the measured
   Fig. 1(c) beat at 16.432 GHz settles it; the 16.5 readings are in notes. Alternative: leave fsr_ghz empty (both
   readings approximate).
2. d2_khz 5 kHz on the disk: the Methods sentence says "The silica resonator has dispersion of ~5 kHz/mode; the rod
   resonator is described in Ref. 24", which ties the value to the disk only by contrast. Read "dispersion per mode"
   as D2/2pi (FSR change per mode, the registry definition); sign not printed. Origin not stated -> author_estimate.
3. Fig. 1 crystal assigned to the disk (16.432 GHz beat vs ~26 GHz rod); the caption names no resonator.
4. repetition_rate_ghz (not channel_spacing_ghz) because the paper measures the repetition-rate signal and
   characterizes the pulse train by cross-correlation (D83b).

Registry gaps: none proposed (soliton count and mode-crossing excess power are single-paper quantities).

## lit:xiang2021b (IEEE JSTQE 2022 invited review, UCSB / HP Labs / Intel / Nexus; heterogeneous Si photonics)

| component | class | metrics |
|---|---|---|
| cmp_lit_xiang2021b_inp_si_dfb | laser.heterogeneous (platform other) | output_power_mw > 20 (measured, ref_plane unspecified), smsr_db > 67 (measured, text + Fig. 3(b)), center_wavelength_nm ~1550 (extracted_from_figure, +/- 2 nm), length_um 1200 (derived from 1.2 mm) |

Values not entered and why (invited-review rule: a device section whose introducing sentence or figure caption cites
the authors' own paper counts as reproduced, D408 refinement / lee2009 precedent):
- Waveguide losses 5 dB/m, 3 dB/m (Si rib, 56 / 190 nm etch), 3 dB/m deuterated SiN, 0.1 dB/m SiN (p.2-3, Fig. 2):
  refs. [27], [22], [21], [9].
- E-DBR laser (12-laser array, 15 mm grating, > 30 mW, 240 Hz, 64 Hz projection; p.3-4, Fig. 3(c)): ref. [31].
- Three-ring tunable laser (1490-1600 nm, > 45 dB SMSR, 110 nm Vernier FSR; p.5, Fig. 4): caption ref. [36]; 118 nm /
  < 100 Hz ref. [34].
- III-V/Si/Si3N4 laser (20 mm spiral grating, 3.5 x 3.6 mm, ~1548 nm, 10.46 pm/C, 7x; p.5-6, Fig. 5): ref. [8];
  new-generation > 20 mW / 400 Hz: ref. [45].
- QD DFB lasers (100 C CW, 134 A/cm2, 9.5 % WPE, 61 / 60 dB SMSR, 26 kHz, 13 GHz, 25 Gb/s; p.7, Fig. 6): refs.
  [49]-[51]; QD tunable (52 nm, 45 dB, < 10 kHz): ref. [54].
- InP/Si colliding-pulse MLL (60-200 mA, 2.5-5 V, > 60 dB RF SNR, 1.08 ps / 890 fs; p.7, Fig. 7(a)): ref. [55];
  1 GHz / 755 MHz MLLs: refs. [70], [71]. QD comb laser (1.2 mm gain, 120 um SA, 50 % / 100 % mirrors, 101 GHz,
  BER 1e-12 in 14 / 15 channels; p.7-8, Fig. 7(b)): ref. [56].
- Laser soliton microcomb (100 GHz single soliton, 10-30 dB noise reduction, 25 Hz; p.8-9, Fig. 8): ref. [29].
- OPA (4 um pitch, 240 / 32 channels, ~0.15 dB RAM, few nW, about -1 V, > 1 GHz, 0.78 x 0.02 deg beam, 22 x 28 deg
  FOV; p.9-10, Fig. 9): caption ref. [77].
- 1 Tb/s transmitter, 36 um Cu-pillar pitch (p.10, Fig. 10): ref. [67]. Intel MRMs (> 50 GHz, 128 / 192 Gb/s PAM4,
  128 Gb/s NRZ), 8 x 106.25 Gb/s, 4 x 50 Gb/s WDM, 0.2 nm wafer sigma, 32 pm trimming (p.10-11): refs. [79]-[87].
- Dual-polarization transmitter (2 x 130 Gb/s PAM4, TDECQ 3.0 dB, 0.4 dB difference; p.11-12, Fig. 11): ref. [88],
  [89]. Fig. 1(b) and Fig. 12 compilations: refs. [19], [9], [34].
- No modulator rows: every modulator result in the paper is cited.

Missing fab / facility orgs: none. No fabrication statement for the DFB laser; "UCSB Nanofab facility" (p.2) is
named only for the etch-depth monitor of the cited waveguide work [27], not for this laser.

Judgment calls (auditor to rule):
1. DFB laser kept: the DFB paragraph (p.3) and the Fig. 3(b) caption carry no citation (only the textbook ref. [2] in
   the preceding generic paragraph); entered as the paper's own result under D408. The laser may well be from an
   earlier group paper that the review does not cite; alternative: 0 rows for the paper.
2. The "over 20 mW" sentence ("a 1.2-mm long InP/Si DFB laser") and the Fig. 3(b) SMSR spectrum ("a III-V/Si DFB
   laser" of the array) are not explicitly the same device; entered on one row as the DFB design of the section
   (no competing DFB row, so D159 does not apply). Alternative: keep only the SMSR / wavelength (figure-tied) values.
3. output_power_mw basis measured (printed as a result, no L-I curve); reference plane unspecified.

Registry gaps: none.

## lit:seimetz2008 (OFC 2008, Fraunhofer HHI; laser linewidth requirements for feed-forward carrier phase estimation)

- 0 rows. Pure system Monte Carlo simulation (receiver sensitivity penalty vs linewidth x symbol duration, block
  length; Figs. 3-4, Table I linewidth requirements per format at 40 Gb/s). No component is designed, fabricated or
  measured; the transmitter / receiver blocks of Fig. 1 are generic schematics.
- Missing orgs: none needed.
