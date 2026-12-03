# eo_gf_03 batch report (EO re-ingestion, DevLog-021)

Date: 2026-12-02. Patch: `patch.yaml` (applied to `data/_staging/components/eo_mod`). Papers: bhasker2026, gao2024,
gupta2023, kawahara2026, kohli2023, lee2020, liu2026d, montifiore2026, ogiso2024, okuda2026. All texts read in full
(`references/eo/<paper>/text.md`). Figure renders were checked where values come from figures: gupta2023 p.6,
kawahara2026 p.3, liu2026d p.3, montifiore2026 p.5 and p.7, ogiso2024 p.3.

## Totals

| | count |
|---|---|
| metrics added | 65 (63 on EO rows, 2 on new side rows) |
| metrics changed | 95 |
| metrics deleted | 0 |
| components added / deleted | 2 (gupta2023 butt-joint side rows) / 0 |
| component rows changed (fab, facility, process, platform, core, notes) | 29 |
| attributes added / deleted | 0 / 0 |
| pending values resolved / left out | 1 / 0 (kohli2023 256 Gb/s) |
| basis conflicts resolved | 3 (kohli2023 m6 changed, montifiore2026 d-m4 changed, liu2026d g-m3 unchanged) |

Check (2026-12-02): `eo_gf_check.py patch.yaml --papers <10 ids>` gives run 1 with 408 changes, run 2 with 0 changes,
and 0 errors for this batch. The 15 errors elsewhere in eo_mod belong to papers in other batches.

## Per paper

| paper | added | changed | comp. changes | summary |
|---|---|---|---|---|
| bhasker2026 | 3 | 6 | 1 | fab Broadcom (borderline); 320 Gb/s PAM-4; dynamic ER 3.8 / 3.3 dB; laser current and temperature conditions |
| gao2024 | 1 | 1 | 1 | Vpi about 3 V over 1510-1600 nm; condition for the four Vpi minima; notes on fab and values left out |
| gupta2023 | 9 | 12 | 5 (+2 new) | fab and process HHI; 64 Gb/s eyes and ER; IL breakdown term; butt-joint side rows |
| kawahara2026 | 15 | 3 | 3 | platform soi, process name; 80 GHz as author_estimate; OOK / PAM4 rates, TDECQ, swings; lattice period |
| kohli2023 | 6 | 6 | 1 | pending 256 Gb/s; 216 Gb/s, 128 / 160 GBd; simulated IL; basis conflict m6 |
| lee2020 | 7 | 12 | 2 | facility ASRC + CNI; bandwidth -> measured; geometry -> design_target; ring radius, gap, thickness, Q |
| liu2026d | 3 | 23 | 8 | platform, fab and process Luxtelligence; VpiL fits -> author_estimate; Vpi at 100 kHz and at <= 10 kHz |
| montifiore2026 | 14 | 25 | 4 | stated wavelengths; legend values -> measured; VpiL*alpha; geometry |
| ogiso2024 | 1 | 2 | 4 | fab NTT Innovative Devices on rows a-c; typical statistic; Vpi 1.4 V operating point |
| okuda2026 | 6 | 5 | 0 | wavelength 1.31 um stated; TDECQ per eye; 340 / 320 Gb/s after fiber |

### bhasker2026 (EML)
- Component: fab `org_broadcom`, borderline (D84b). p.1 Sec. 2 gives a passive "was fabricated on" sentence. The p.3
  acknowledgement thanks the Broadcom Breinigsville operations team for fab support. All authors are at Broadcom.
  This matches the merged DFB side row.
- Changed: m1-m2 condition 55 C, DFB 130 mA. m3 static ER at 100 mA (Fig. 2). Eye rows m4-m6: 1314 nm stated, and the
  conditions now give the drive (1.5 Vppd) and the 15-tap FFE.
- Added: 320 Gb/s PAM-4 (p.2 Sec. 3, Fig. 6). Dynamic ER 3.8 dB (abstract, Fig. 6) and 3.3 dB (Fig. 7).
- Inconsistency: the introduction (p.1) prints 360 Gb/s, while the abstract, Sec. 3, Fig. 6 and summary print 320 Gb/s.
  320 is entered and the conflict is noted.
- Not entered (registry gaps): output power under modulation 6.5 dBm, SDD11 below -5 dB to 110 GHz, anode-cathode
  isolation above 10 kohm.

### gao2024 (arXiv v1, dual-electrode TFLN)
- m1 condition covers the stated Vpi minima near 12, 16, 22 and 26 GHz. Method set to sideband (OSA
  carrier-to-sideband ratio).
- Added: Vpi about 3 V over 1510-1600 nm (abstract, p.3, Fig. 4(b)).
- Not entered:
  - Single-arm reference Vpi 5.5 V: the paper does not say whether it is a fabricated device or a calculated line
    (D159).
  - Comb of about 29 sidebands at about 2 W (registry gap).
- Fab empty: first-person fabrication with PLACE, authors at SIOM and ECNU, so the org is ambiguous (D80b).

### gupta2023 (JLT 2023, accepted manuscript)
- Components a-e: fab `org_fraunhofer_heinrich_hertz_institute`, process "HHI generic InP foundry platform". Sources:
  abstract, Sec. I-III and p.5 (test cell from HHI generic-platform building blocks). All authors at HHI. Coordinator
  question 6.
- Changed:
  - Wavelength and TE polarization stated where printed.
  - m2 bias -10 V.
  - m5 qualifier le ("up to").
  - Conditions for the ER maps, bandwidth working points and NRZ eyes.
- Added on mod_a:
  - 64 Gb/s data rate with dynamic ER 9.3 and 8 dB (p.6 Sec. V-C, Fig. 15).
  - 24 GBd PAM4 with ER 5.5 dB (Fig. 15).
  - ER 20 dB with the integrated PD (p.5 Sec. V-A, Fig. 12(a)).
  - IL 4 dB per_component, the MQW phase-section term of the 12.5 dB budget. Basis author_estimate, because the
    isolation method is not stated.
- New side components `cmp_gupta2023_bj_pm_passive` and `cmp_gupta2023_bj_gain_pm` (class
  waveguide_platform.transition). Transition loss is 1.5 dB and about 0.2 dB, both author_estimate (p.2 Sec. II).

### kawahara2026 (Si PCW slow-light MZM with EO equalizer)
- Components a-c: platform other -> `soi`, process "CMOS-compatible 300-mm SOI process" (rule 11). Fab empty. Row b
  core_material replaced (the converted text was generic; same PCW as row a, p.1 Sec. 2).
- Added:
  - a-m3: bandwidth 80 GHz approx as author_estimate. It is reached only on the dashed extrapolation fitted to the last
    10 GHz (D435). The measured bound stays in m1 (> 66 GHz).
  - Lattice period 404 nm on a, b and c (design_target).
  - Row c data rates (Fig. 3; abstract; Sec. 3):
    - OOK 100 / 112 / 140 Gb/s. 100 and 112 are DSP-free; 140 uses an 11-tap FFE.
    - PAM4 160 / 180 Gb/s.
  - Row c TDECQ 1.5 / 1.6 / 2.2 dB.
  - Row c drive 1.8 V and 2.3 V, plus a PAM4 range of 4.2-5.2 V (per-rate mapping not given).
- Not entered (registry gaps):
  - TDEC for OOK: 1.8 / 2.7 / 2.5 dB.
  - Hole diameter 230 nm and doping levels (kept in core_material).
  - Footprint 0.60 x 0.65 mm (in notes).

### kohli2023 (plasmonic BTO MZM)
- Pending resolved: max line rate 256 Gb/s (abstract, Fig. 7(d), p.6 Sec. V).
- Basis conflict m6 (phase-shifter loss 20.5 dB): measured -> author_estimate, method loss_breakdown. p.4 gives the
  share of the measured 29 dB without an isolation method. The 3.5 dB grating-coupler term has no stated origin.
- Changed:
  - m11 length -> design_target.
  - m9-m10: 3 V poling bias, plus conditions.
  - m1-m2: Vpi method conditions. m2 method set to sideband.
- Added:
  - 216 Gb/s (2PAM, 216 GBd).
  - Symbol rates 128 GBd and 160 GBd. 160 GBd uses the simplified 151-tap DSP (Fig. 8).
  - Simulated IL < 10 dB and 6.5 dB (p.4 Sec. IV-A, p.6 Sec. VI).

### lee2020 (Si3N4 ring with EO polymer / cryogenic)
- Components a-b: facility ASRC NanoFabrication Facility + Columbia Nano Initiative (p.8 acknowledgement "performed in
  part at"). Fab empty: first-person fabrication, authors at Columbia and Campinas (D80b).
- Changed:
  - m1 bandwidth derived -> measured (D80a). The single-pole fit lies inside the measured S21 range; method eo_s21.
    Coordinator question 1.
  - Length and width -> design_target.
  - Bias -9 V on the EO and eye rows.
  - Locators in supplement style.
- Added on a and b (design_target): radius 40 um, gap about 180 nm, Si3N4 thickness 330 nm.
- Added on b: loaded Q about 3500 at 0 V (p.4, Fig. 2(b)).

### liu2026d (TFLN at visible / NIR, relaxation study)
- Components a-h: platform `lnoi_strip`, fab `org_luxtelligence`, process "Luxtelligence dedicated run, DUV
  lithography".
- Changed:
  - Table 1 VpiL rows (a, b, c-m2, d, e, f, g) and c-m1 -> author_estimate (D435). They are asymptotes of high-pass fits
    to Vpi(f) measured at <= 100 kHz. Coordinator question 2.
  - h-m1 statistic median.
  - h-m2 (MX40A amplifier maximum output) -> specification.
  - Conditions corrected. Optical-power conditions that did not belong to the row were removed.
- Basis conflict g-m3 (on-chip loss): stays derived. 8.6 dB fiber-to-fiber minus 2 x 3.0 dB stated per-facet coupling
  is arithmetic on stated values.
- Added:
  - c: Vpi 7.64 V at 100 kHz, 20 C (Fig. 2(a) inset, p.5).
  - c: Vpi > 40 V at <= 10 kHz (p.5).
  - h: dynamic ER standard deviation 0.65 dB (p.8, Fig. 5(a)).
- Not entered (registry gaps):
  - Dielectric relaxation time 0.85-5.92 us.
  - Bias-stability sigma 1.05 / 1.29 dB and drift 4.93 % / 3.91 % of pi.
  - Pulse FWHM 117 ps.
  - SNR values.

### montifiore2026 (Si3N4 PZT modulators at 493-780 nm)
- Changed:
  - Wavelength stated on most rows (493 / 532 / 780 nm).
  - Legend-printed bandwidths -> measured, including basis conflict d-m4 (12 MHz printed in the Fig. 6(d) legend).
  - b-m1 Vpi 2.8 V at 493 nm -> author_estimate: stated only in the abstract and introduction, with no measurement
    shown. Coordinator question 4.
  - b-m2 / b-m3 and tuning rows c-m8 / d-m8 -> measured (printed values).
- Added:
  - a: tuning 0.68 pm/V (p.4).
  - a: VpiL*alpha 6.71 V dB as printed, author_estimate. It is inconsistent with 14.0 V cm x 0.24 dB/cm = 3.36 V dB
    (noted).
  - c and d: VpiL*alpha 2.34 and 2.39 V dB (derived).
  - Radius 750 um (c, d).
  - Si3N4 thickness 20 nm (a-c) and 120 nm (d).
  - Width 2000 nm (a-c; derived from 2 um) and 900 nm (d).
- Fab empty: the Si3N4 and PZT processes are cited from refs. 15 and 37-40, and no fabricating org is named.
- Not entered (registry gaps):
  - Rise time 1.7 us.
  - 180 degree phase-lag frequency 1 MHz and 1.8 MHz.
  - RAM -34 dB. The text and figure disagree on 1 kHz vs 10 kHz (noted).
  - Actuator power 5-20 nW.

### ogiso2024 (InP CDM, 200 GBd class)
- Components a-c: fab `org_ntt_innovative_devices`. Row d (previous-generation commercial PIC) left empty, because the
  paper only says "developed". Coordinator question 7.
- Changed: b-m5 and d-m6 statistic typical (Table 1 "typ").
- Added on a: Vpi 1.4 V operating point (p.1 Sec. 2, Fig. 1(c)), derived from the measured absorption and Vpi(bias).
- Not entered: die 5.0 x 2.5 mm2 from the row notes (no parameter).

### okuda2026 (EML, 1.31 um)
- Changed: m1-m5 wavelength 1.31 um stated (wavelength_inferred cleared), plus conditions (SSPRQ, back-to-back /
  fiber, TDECQ).
- Added:
  - TDECQ 3.3 / 2.1 / 3.1 / 5.4 dB per eye (abstract, Fig. 3(a)).
  - 340 Gb/s after 500 m and 320 Gb/s after 2 km (Fig. 3(a)-(b), Sec. 4).
- Fab empty: the paper says "developed" only.

## Values not entered, registry gaps (proposed parameter)

| paper | value | locator | proposed parameter |
|---|---|---|---|
| bhasker2026 | modulated output power 6.5 dBm | p.1, p.3 | `modulated_output_power_dbm` |
| bhasker2026, gupta2023 | SDD11 / S11 below -5 / -10 dB to 110 / 60 GHz | p.2; Fig. 13 | `rf_return_loss_db` |
| bhasker2026 | anode-cathode isolation > 10 kohm | p.2 | `electrical_isolation_kohm` |
| gao2024 | about 29 comb sidebands at about 2 W | Fig. 4(d) | `comb_line_count` |
| kawahara2026 | TDEC 1.8 / 2.7 / 2.5 dB (OOK) | Fig. 3(a) | `tdec_db` |
| kawahara2026 | hole diameter 230 nm, doping 9.5e17 / 1.0e18 cm^-3, footprint 0.60 x 0.65 mm | p.1 Sec. 2 | `hole_diameter_nm`, `doping_cm3`, `footprint_um2` |
| liu2026d | dielectric relaxation time 0.85-5.92 us | p.5 | `relaxation_time_us` |
| liu2026d | bias stability sigma 1.05 / 1.29 dB, drift 4.93 % / 3.91 % of pi | p.7 | `bias_drift` |
| liu2026d | pulse FWHM 117 ps | p.8 | `pulse_width_ps` |
| montifiore2026 | rise time 1.7 us | p.4 Fig. 3(d) | `rise_time_us` |
| montifiore2026 | 180 degree phase-lag frequency 1 MHz (coil MZM), 1.8 MHz | p.2; p.4 Fig. 3 caption; p.6 | `phase_lag_frequency_mhz` |
| montifiore2026 | RAM -34 dB (1 kHz offset in text, 10 kHz in Fig. 4 caption) | p.1 Abstract; p.2; p.5 | `residual_am_db` |
| montifiore2026 | actuator power 5-20 nW | p.3, p.4 | `static_power_nw` |
| ogiso2024 | die 5.0 x 2.5 mm2 (row a notes; not in the text layer) | figure | `die_area_mm2` |

Other values not entered: gao2024 single-arm Vpi 5.5 V (D159). kohli2023 optical input 18 dBm (before grating couplers).
All cited values from other works (rule 3).

## Missing orgs

None. All orgs used exist in the registry: `org_broadcom`, `org_fraunhofer_heinrich_hertz_institute`,
`org_luxtelligence`, `org_ntt_innovative_devices`, `org_advanced_science_research_center_nanofabrication_facility`,
`org_columbia_nano_initiative`.

## Coordinator questions

1. lee2020 m1 (both rows): bandwidth derived -> measured. The 3-dB point of a single-pole fit inside the measured S21
   range is measured under D80a, but this reverses the earlier EO audit F6 decision. Recommendation: keep measured
   (D80a is the later rule).
2. liu2026d Table 1 VpiL (7 rows) and c-m1 are now author_estimate under D435. They are high-frequency asymptotes of fits
   to data at <= 100 kHz, not GHz measurements. Recommendation: keep. The measured 100 kHz Vpi is now a separate row.
3. bhasker2026 fab `org_broadcom` rests on a passive sentence plus staff thanks (D84b borderline). Recommendation: keep
   with the note, consistent with the merged DFB side row.
4. montifiore2026 b-m1 Vpi 2.8 V at 493 nm: stated only in the abstract and introduction, with no measurement shown.
   Recommendation: author_estimate (as entered).
5. kawahara2026 platform other -> soi, based on the printed CMOS-compatible 300-mm SOI process. Recommendation: keep.
6. gupta2023 fab HHI: no explicit "fabricated by" sentence. The paper describes the HHI generic foundry process and
   building blocks, and all authors are at HHI. Recommendation: keep, matching the merged side rows.
7. ogiso2024 row d (previous-generation commercial PIC): fab left empty because the paper only says "developed".
   Recommendation: leave empty.
