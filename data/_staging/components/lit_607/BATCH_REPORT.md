# lit_607 batch report

Distilled 2026-12-13. Papers: lit:wey2019, lit:sapra2020, lit:rosenfeld2020, lit:tatum2014.
Totals: 12 components, 51 metric rows, 0 attribute rows (no modulator rows). Dry run
`merge_component_staging.py data/_staging/components/lit_607 --dry-run`: 0 errors (+12 / +51; the 5 WARN lines are pre-existing
rows of other batches). No existing rows for these papers in `data/components/`. Page-1 titles match the source rows for
all four papers.

## lit:wey2019 (JLT 2020, "The Outlook for PON Standardization: A Tutorial")

- 0 components / 0 metrics.
- Invited tutorial on PON standards (FSAN, ITU-T, IEEE 802.3ca). Every number is a standard specification or assumption
  (DML / EML wavelength tolerances, 29 dB link budget, OLT Tx power +4.8 dBm and the OLT / ONU table, Table I with ref. [12]),
  an estimated penalty from cited work ([26]: 3 dB / 4.5 dB), or supplier feedback (ONU Rx sensitivity -22.2 / -20.7 dBm at
  BER 1e-2). No device of the paper's own is characterized; nothing entered (own results only, cited values excluded).

## lit:sapra2020 (Science 2020; cached arXiv v1 preprint)

- 1 component / 9 metrics: `cmp_lit_sapra2020_inverse_gc_2um` (fiber_chip_coupler.grating, soi).
- Values: simulated TE0 coupling 14.3 % at 1964 nm, TE2 0.57 %, TE4 0.18 %, 1-dB bandwidth 45 nm (all 3D FDTD); 120 nm
  minimum-feature constraint; 500 nm Si / 3 um BOX / 30 um waveguide width (design_target); power handling 3.01 dBm
  (derived from 2 mW).
- Not entered: "95 % of the coupled power in TE0" (no mode-purity parameter; kept in the condition text); the accelerator
  itself (1.21 keV gain over 30 um, 40.3 MeV/m measured gradient, 48.4 MeV/m simulated, shoulder energy modulation 0.33 / 0.4
  keV, 1940 nm operating wavelength, 1.964 um simulated peak) - a dielectric laser accelerator is not a photonic component
  class; the 25 um mesa (fabrication geometry only).
- Fab / facility: fab `org_stanford_university` (author contributions name N.V.S. as leading fabrication with K.Y.Y. and Y.M.
  assisting; all three at the Ginzton Laboratory, Stanford, p.6); facility `org_stanford_nanofabrication_facility` +
  `org_stanford_nano_shared_facilities` (methods p.5 "fabricated at SNF and SNSF"; acknowledgment p.6 "performed at SNSF / SNF";
  pre-merger names). No missing orgs.
- Preprint: arXiv v1 (2019-05-30); noted on the component.

## lit:rosenfeld2020 (Optics Express 2020; cached arXiv v2 preprint)

- 4 components / 17 metrics.
  - `cmp_lit_rosenfeld2020_vgc` (fiber_chip_coupler.grating, soi): 1 metric, IL 7.3 dB per_coupler at 2071.5 nm (printed
    "-7.3 dB transmission", p.4).
  - `cmp_lit_rosenfeld2020_si_strip_510x340` (waveguide_platform.straight, soi_strip): 10 metrics - 3.2 dB/cm, gamma 203 1/(W m),
    Aeff 0.228 um2 (calculated), GVD about -1450 ps2/km (Fig. 2(c) design point, simulated), width 510 nm, height 340 nm,
    sidewall 75 deg to the film plane, BOX 2 um, cladding 1 um, Euler-bend minimum radius 10 um.
  - `cmp_lit_rosenfeld2020_nbn_snspd_2um` (photodetector.snspd, platform empty): 5 metrics - SDE 44 % (A) / 48 % (B) at
    2.07 um and 780 mK, timing jitter 216 ps FWHM, dark count rate about 4.8 kHz (A, 7.9 uA) / 6.1 kHz (B, 8.1 uA) read off
    Fig. 3(c, d).
  - `cmp_lit_rosenfeld2020_dc_hom` (splitter.directional_coupler, soi): 1 metric, split ratio 49 % (R = 0.49 +/- 0.02).
- Not entered: alpha_TPA 24.4 +/- 3.3 1/(W m) and bulk-equivalent n2 / beta_TPA (p.4, no parameter, see gaps); phase-matched
  stimulated FWM span >= 60 nm (p.4); photon-pair figures (11 MHz/W2, 0.28/W2 per pulse, CAR 25.7, net coincidence rates
  112 / 224 Hz, true rates 448 / 896 Hz; no parameter); HOM visibility 0.993 (system result); 1x2 MMI ("balanced", no number);
  thermo-optic phase modulator (TiN heater 3 um wide, calibration only in the uncached supplement S1: geometry only, not a row);
  AMZI demultiplexers (no number); SDE spectral response Fig. 3(e) (moving-averaged data); monochromator 4.5 dB and the
  1.49 / 1.63 dB fiber span (setup).
- Fab: `org_cornerstone` on the three chip rows (p.7 "fabrication of the chip was courtesy of the Cornerstone foundry based at
  the University of Southampton"; p.6 acknowledgment CORNERSTONE project); process_name "Cornerstone foundry, 340 nm SOI,
  248 nm deep-UV lithography" (printed wording). SNSPD fab empty (passive "were fabricated", no org; V. Anant's Photon Spot
  affiliation is not a fabrication statement). No missing orgs.
- Preprint: arXiv v2 (2020-05-14); noted on each component. The supplement is not in the cached text (8 pages).

## lit:tatum2014 (JLT 2015, "VCSEL-Based Interconnects for Current and Future Data Centers")

- 7 components / 25 metrics.
  - `cmp_lit_tatum2014_vcsel_850_28g` (laser.vcsel, gaas): 12 metrics - threshold 0.65 mA, slope 0.47 W/A, series
    resistance 61 ohm (25 C, typical); 3-dB bandwidth read off Fig. 3 at 6 / 8 / 12 mA, 25 and 95 C (15.8 / 17.2 / 18.4 and
    15.7 / 16.7 / 16.9 GHz, +/-0.7 GHz); data rate 28 Gb/s (single-channel transceiver eye, >30 % mask margin), 25 Gb/s
    (12-channel transmitter, >25 % margin), 25 Gb/s over 300 m OM3 with offline FFE / DFE.
  - `cmp_lit_tatum2014_swdm_vcsel_850 / 880 / 910 / 940 / 980` (laser.vcsel, gaas): 1 metric each, 10.3125 Gb/s NRZ over
    2 m and 300 m of several MMF types with BER < 1e-12 (p.5-6, Fig. 9).
  - `cmp_lit_tatum2014_gaas_pin_pd_28g` (photodetector.vertical, gaas): 8 metrics - responsivity > 0.55 A/W, series
    resistance 15 ohm, capacitance about 150 fF (text) and 115 fF (Fig. 4 caption, 2.05 V), intrinsic bandwidth > 30 GHz
    (R-C model extraction), 1.2 um absorber, 30 um diameter, 28 Gb/s receiver BER (Fig. 6).
- Not entered: RMS spectral width sigma 0.297-0.403 nm (Fig. 2 labels; no parameter, see gaps); the 28 Gb/s Fibre Channel
  requirement sigma < 0.59 nm and all of Table I (standards / proposed SWDM link budget); PAM4 12.5 GBd over 300 m OM3
  (Fig. 8(b), no pass criterion printed); measured |S21| -3 dB of the PD (Fig. 4, only the extracted bound is printed);
  the commercial 22 GHz MMF PD and 10GBASE-LR receiver (setup); fiber type D modal bandwidth (fiber, not a chip part).
- Fab empty on all rows: "fabricated in a production fabrication facility using standard processing cells" (p.1) names no
  org; authors at Finisar, OFS and Broadcom (not one org). No missing orgs (nothing to enter).

## Judgment calls for the auditor

1. sapra2020: free-space-input coupler classed `fiber_chip_coupler.grating` (merged precedent aflatouni2015a pixel GC,
   dory2019 vertical coupler). `row_kind fabricated` with only simulated values (coupler exists on the fabricated chip).
2. sapra2020: `power_handling_dbm` 3.01 (derived from 2 mW) from "saturation beyond 2 mW, indicating damage to the input
   couplers" (p.3); free-space incident average power of a 300 fs pulse train, ref_plane unspecified. Alternative: drop and
   keep in notes.
3. sapra2020: fab Stanford University from the author contributions (fabricators all at Stanford) plus the SNF / SNSF
   statement; both facilities entered.
4. rosenfeld2020: 3.2 dB/cm entered `author_estimate` (method not stated) with wavelength 2071.5 nm inferred from the pump
   paragraph; could be argued `measured`.
5. rosenfeld2020: gamma 203 entered `derived` (phase retrieval plus a model fit with free-carrier terms = model-parameter
   extraction); could be argued `measured` as a fit of own data.
6. rosenfeld2020: one waveguide row for the 510 x 340 nm cross-section across the 7.2 / 17.5 / 7.39 mm spirals (lengths in
   conditions) rather than one row per spiral.
7. rosenfeld2020: sidewall printed 15 deg from the vertical (Fig. 2(a) drawing) -> 75 deg to the film plane (derived).
8. rosenfeld2020: detector B operating bias inconsistent in the paper (text 8.1 uA; Fig. 3(d) marker about 8.4 uA; Fig. 3(e)
   caption 8.4 / 7.9 uA for A / B). DCR of B read at 8.1 uA (6.1 kHz); at the marker it would be about 7.4 kHz. SDE "peak"
   values entered with `statistic: best`.
9. rosenfeld2020: fab `org_cornerstone` only; merged rows differ on also listing `org_university_of_southampton`
   (delaney2021, rahim2019 list both; littlejohns2020, du2019 only CORNERSTONE).
10. tatum2014: the 850 nm member of the SWDM set kept as its own row (the paper calls the set scaled versions of the
    Sec. II design but does not say it is that device); SWDM wavelengths are nominal (as printed, in wavelength_nm).
11. tatum2014: PD responsivity and series resistance `author_estimate` (origin not stated; the paper reads as product
    characteristics); the two printed capacitances (150 fF text, 115 fF caption) both entered with cross-notes.
12. tatum2014: VCSEL and surface-normal PD platform `gaas` (merged VCSEL precedent chaw2025, chang2008); PD active-area
    diameter entered as `absorber_width_um` 30.
13. tatum2014: VCSEL bandwidths are first -3 dB crossings of rippled traces (data not corrected for the VCSEL impedance),
    `extracted_from_figure`, qualifier approx.

## Registry gaps (value skipped + locator + proposed definition)

- `tpa_coefficient_per_w_m` (1/W/m; waveguide_platform, resonator): waveguide two-photon absorption coefficient
  alpha_TPA = d(alpha)/dP. rosenfeld2020 p.4: 24.4 +/- 3.3 1/(W m) at 2.0715 um.
- Photon-pair source parameters (class waveguide_platform or frequency_converter): `car` (coincidence-to-accidental ratio,
  peak, with coincidence rate in condition) and `pair_generation_efficiency_hz_per_w2` (on-chip pair rate per peak pump
  power squared, loss excluded). rosenfeld2020 p.4: CAR 25.7 +/- 1.1 at 1.1 Hz; 11 MHz/W2.
- `fwm_bandwidth_nm` (nm; waveguide_platform, frequency_converter): phase-matched (stimulated) four-wave-mixing span.
  rosenfeld2020 p.4, Fig. 2(f): at least 60 nm, coupler-limited.
- `rms_spectral_width_nm` (nm; laser): RMS spectral width sigma of a multimode laser spectrum. tatum2014 p.2 Fig. 2:
  0.299 / 0.297 / 0.307 nm at 6 mA and 0.403 / 0.331 / 0.304 nm at 8 mA (10 / 45 / 80 C).
- `mode_purity_pct` (%; fiber_chip_coupler, mode_converter): fraction of the coupled power in the target mode.
  sapra2020 p.5 / p.7 Supp. B: 95 % into TE0 (simulated).
