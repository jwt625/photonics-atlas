# lit_351 batch report

Papers: lit:lu2017a, lit:yang2022a, lit:tan2011. Distilled 2026-11-29 (verified_on 2026-11-29). Cached texts match their source rows (page-1 titles checked); no garbled pages, no corrections or erratum files.
Validation: `merge_component_staging.py data/_staging/components/lit_351 --dry-run` -> +15 components, +106 metrics, 0 errors (the two warnings are for other batches' merged rows).

## lit:tan2011 (6 components, 29 metrics)

Coupled vertical-grating add/drop filters and a 1x4 WDM on 250 nm SOI (UCSD / Oracle).

- `cvg_adf_g60`, `cvg_adf_g104`, `cvg_adf_g160` (wdm.bragg_cdc, bandwidth series, L 400 um): measured drop bandwidth 3 / 1.9 / 1.5 nm (p.4, Fig. 3); G 60 nm drop peak 1560 nm; design geometry (period 318 nm, W1 500 / W2 400 nm, Si 250 nm, BOX 3 um) on the G 60 row.
- `cvg_adf_g60_w2_minus20` (wdm.bragg_cdc): drop peak 1548 nm (12 nm shift, p.5, Fig. 4).
- `wdm_1x4` (wdm.bragg_cdc): IL 1 dB (`de_embedded`, spectra normalized by the measured fiber-waveguide coupling), crosstalk suppression 16 dB, 3-dB channel width 3 nm, mean channel spacing 6 nm, L 450 um, G 60 nm, footprint 1520 um2 (1.6 x 950 um, derived).
- `si_wg_cutback` (waveguide_platform.straight): 6 dB/cm by cutback (p.4).

Not entered: flat-top ripple < 0.8 dB in the 3-dB passband (no parameter; gap 1); channel-spacing evenness "to an accuracy of 0.5 nm"; calculated +/-12 C temperature window for port 4 (Fig. 7; calculated from assumed thermo-optic coefficients, no parameter); sidewall modulation amplitudes Delta W1 = 50 nm / Delta W2 = 30 nm (whether per side or a width modulation is not stated, so `sidewall_corrugation_depth_nm` would be a guess; kept in core_material); filter spacing Ls 50 um (no parameter); self-Bragg stopband at ~1585 nm (FSR limit; in notes).

Judgment calls:
- Add/drop "bandwidth Delta lambda" has no stated level: stored as `bw_3db_nm` with "width level not stated" (D675 precedent); the WDM rows use the paper's own "3dB bandwidth".
- 1x4 WDM IL wavelength: not printed with the value; 1550-1580 nm with `wavelength_inferred` (channel peaks ~1555-1575 nm in Fig. 6(a)).
- Facility `org_ucsb_nanofabrication_facility`: "The authors thank the UCSB nanofabrication facility for help with electron beam writing" (p.9). This thanks the named facility for a fabrication step, so it is entered (borderline under D80c); fab is empty (passive fabrication sentence, no org).
- Platform `soi` (etch depth / strip vs rib not stated, D422).
- Fig. 4 caption says "red shifted by 12nm" but the peak moves to a shorter wavelength (text p.5). The text value is used and the conflict is noted.

## lit:yang2022a (4 components, 26 metrics)

Inverse-designed SOI MDM devices with microcomb WDM data transmission (Nature Communications 2022).

- `mdm_mux_4ch_broadband` (mode_converter.mdm_mux): back-to-back pair IL < 0.8 dB, 3-dB bandwidth > 120 nm, modal crosstalk > 18 dB (printed < -18 dB), printed per-channel Fig. 2(b) annotations 23.57 / 22.45 / 18.89 / 21.92 dB, footprint 42.25 um2 (6.5 x 6.5, derived), widths 500 / 1800 nm, 220 nm Si, 80 nm minimum-feature rule, 4 inputs.
- `mdm_mux_4ch_gf_set` (mode_converter.mdm_mux, fab org_globalfoundries): population of six designs, mean IL 0.74 dB and mean crosstalk 16.25 dB (Fig. 2(c), 1540-1560 nm).
- `mm_splitter_bend_crossing` (mode_converter.other): mux-splitter-demux circuit IL < 3 dB (channels 1-3), figure reads 0.7 / 2.8 dB (channels 2 / 3), TE30 suppression up to 24 dB, all at 1540 nm.
- `mm_surface_normal_gc` (fiber_chip_coupler.grating): coupling loss per mode channel at 1550 nm read from Fig. 4(b) (6.7 / 5.9 / 6.6 / 7.4 dB, per_coupler, MDM IL and fibre loss subtracted), 3-dB bandwidth > 35 nm.

Not entered: mode-dependent loss difference < 2.5 dB over 35 nm (gap 2); chip-to-chip link crosstalk 10.5-17.1 dB through the multimode fibre and the free-space values (Fig. 4(c); link-level with fibre mode mixing and alignment, not one component, D542 precedent); "spectral bandwidth of over 70 nm" (p.5, no criterion); data-rate results (1.12 / 1.76 / 1.28 Tb/s, system level); supplement Figs. S1-S10 (not cached); commercial DWDM 3.5 dB and modulator 6 dB losses (setup equipment, rule 13); rectangular-core fibre DMGD ~8 ns/km and its 32 x 8 um core (a fibre, not a component class; Corning-supplied, in notes).
- Microcomb sources (anomalous-dispersion Si3N4 ring 300 GHz, Ta2O5 photonic-crystal ring 500 GHz): not entered. The devices are the authors' earlier comb sources (refs. 28, 29, 37 cited at the device images and generation methods), used here only as WDM carriers. The spacings are their nominal design values and no new device characterization is reported (rule 3 / D259). The coordinator may rule otherwise and add laser.comb rows from the Fig. 3(b) spectra.

Judgment calls:
- Fab / facility empty on the broadband MDM, splitter and coupler. The acknowledgment lists "the chip-scale devices" as fabricated across SNF, SNSF, GlobalFoundries, AMF, AIM Photonics, LIGENTEC and Octave Photonics without a per-device assignment, and the author contributions name fabricators at several orgs. Only the Fig. 2(c) set is tied to GlobalFoundries (p.2). All of these orgs exist in the registry.
- Back-to-back MDM values use `device_total` with the pair in `includes` (D593 precedent).
- The Fig. 2(b) printed arrow values are entered as crosstalk_db (measured, printed in the panel). The arrows run from the signal level to the highest crosstalk trace over 1530-1590 nm. Their exact reference level is not defined in the text.
- The "(0.02)" / "(0.15)" next to the Fig. 2(c) means are undefined, so they are not entered.
- The multimode splitter (bend for TE30 + crossing for TE00-TE20) is classed mode_converter.other because crossing.* allows no extinction parameter for the 24 dB mode suppression.
- Coupler "fully etched" is only implied ("isn't lower than those of the standard couplers with fully etched silicon layer"). It is a note, with no etch depth entered.

## lit:lu2017a (5 components, 51 metrics)

Wafer-scale width / height variability extracted from racetrack resonators (UBC / Lumerical), plus enhanced Monte Carlo circuit simulations.

- `racetrack_test_r12` (resonator.ring, fabricated, test structure, fab org_astar_ime + org_cmc_microsystems, process "248-nm DUV lithography photonics process, IME silicon photonics foundry (200-mm wafer, multi-project wafer)"): design geometry R 12 um, Lc 4.5 um, gap 200 nm, 500 x 220 nm, BOX 3 um; nominal ng 4.1899 at 1544.25 nm (simulated). Wafer statistics (2074 devices, 34 dies), entered as fabricated dimensions: width mean 507.709 nm / std 3.855 nm, thickness mean 218.28 nm / std 1.316 nm (Table 1, nominal + printed Delta). Die #20 ranges are width 503.15-509.14 nm and thickness 216.97-219.56 nm (n = 61). All are `derived`: they come from measured lambda_res / ng through linearized simulated sensitivities, which is model extraction (D80a).
- `ring_filter_1ch_r5` (wdm.mrr, design): R 5 um, gap 100 nm; simulated lambda_res 1542.07 nm, ER 17.8 dB; Monte Carlo (1600 virtual dies) mean 1541.9 nm / std 2.799 nm, ER mean 17.65 dB / std 0.555 dB (Table 5).
- `ring_filter_2ch_d30`, `_d150`, `_d300` (wdm.mrr, design siblings by ring separation): R 5 / 5.05 um; d30 nominal channels 1542.07 / 1551.06 nm, spacing 9.01 nm, MC channel means / stds (Table 6), channel and spacing ranges (text p.19-20); channel-spacing mean / std 8.991 / 0.050, 8.990 / 0.146, 8.992 / 0.279 nm (Table 7).

Not entered: extraction errors < 0.85 nm (width) / < 0.55 nm (height) (simulated method accuracy, in notes); the sensitivities d lambda/dw etc. (method constants, in notes); measured ng / lambda_res clusters (Fig. 8(b), (e), plotted only); self-coupling t = 0.9592 (FDTD) and a = 0.9811 (assumed 10 dB/cm loss), which are model inputs; the 17.5 um directional-coupler S-parameter example (Fig. 16(b), curves only); the waveguide-loss input "2-6 dB/cm" (empirical / cited); literature Tables 2-3 (rule 3); the MZI pattern-density example (Fig. 23, no performance value).

Judgment calls:
- The paper's measured result is a process-variation statistic rather than device performance. It is stored as `width_nm` / `core_thickness_nm` with statistic mean / std / range on the fabricated test-structure row, so the IME 248 nm column carries it; the printed Delta values are in notes. If the coordinator prefers deviations from nominal, see gap 3.
- The Monte Carlo filter circuits are `row_kind: design` with `simulated` values. They are the paper's own numerical experiments, using sigma values from its own measured wafer and correlation length 4.5 mm (the correlation length is from refs. 13 / 14, stated in conditions). Platform soi_strip comes from the strip-waveguide compact model.
- The ER definition (through minus drop at resonance) is printed by the paper and kept in the condition.

## Missing fab / facility orgs

None. Every org named for fabrication or facilities is already in the registry: org_astar_ime (IME), org_cmc_microsystems, org_globalfoundries, org_ucsb_nanofabrication_facility, org_stanford_nanofabrication_facility, org_stanford_nano_shared_facilities, org_amf, org_aim_photonics, org_ligentec, org_octave_photonics.

## Registry gaps

1. `passband_ripple_db` (wdm): peak-to-peak transmission ripple within a stated passband (level in condition). tan2011 1x4 WDM "< 0.8dB ripple within the 3dB passband" (p.6, p.1 abstract).
2. `mdl_db` allowance for fiber_chip_coupler: spread of coupling loss over the guided spatial modes of a multimode coupler. yang2022a surface-normal multimode coupler "mode-dependent loss difference is less than 2.5 dB for all spatial mode channels over 35 nm" (p.5).
3. Optional: `width_deviation_nm` / `thickness_deviation_nm` (resonator, waveguide_platform): fabricated minus nominal dimension, wafer statistics. This applies only if the coordinator rejects storing lu2017a wafer statistics as width_nm / core_thickness_nm. Values: Delta w mean 7.709 / sigma 3.855 nm, Delta h mean -1.72 / sigma 1.316 nm (p.10 Table 1); die #20 Delta w 3.15-9.14 nm, Delta h -0.44 to -3.03 nm (p.10).
4. Optional (low count): passive thermal tolerance window of a WDM channel. tan2011 port 4 tolerates +/-12 C within its 3-dB passband (p.8, calculated).
