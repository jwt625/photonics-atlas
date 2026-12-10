# Batch lit_532 report (distill, 2026-12-09)

Papers: lit:bose2024, lit:fulop2018, lit:jin2015, lit:heck2009. Page-1 titles match the source rows. No cached file is
another paper or an erratum. Totals: 18 components, 123 metric rows, 9 attribute rows (one modulator).
`merge_component_staging.py data/_staging/components/lit_532 --dry-run`: +18 components, +123 metrics, +9 attributes,
0 errors (the 5 warnings printed are on rows of other batches).

## lit:jin2015 (IEEE PTL 2016, TFLN MZM with PECVD SiN surface ridges): 3 components, 24 metrics, 9 attributes

| component | class | metrics |
|---|---|---|
| cmp_lit_jin2015_mod_mzm | modulator.mzm, lnoi_loaded_sin | 15 (Vpi 2.5 V measured + 2.53 V calculated, VpiL 3 V cm, static ER 13.8 dB, BW about 8 GHz eo_s21, fiber-to-fiber IL > 20 dB, Z0 52.5 ohm, geometry) |
| cmp_lit_jin2015_mmi_3db | splitter.mmi (test structure) | 3 (imbalance about 0.35 dB, MMI 315 x 9 um) |
| cmp_lit_jin2015_wg_sin_ridge | waveguide_platform.straight (test structure) | 6 (loss about 7 dB/cm cutback, simulated LN confinement 80 %, SiN index 1.9, 2 mm bend radius, ridge geometry) |

Attributes (modulator): lithium_niobate, pockels, monolithic, tw_cpw, push_pull, mzm_push_pull, x-cut, Ti/Au, substrate.

Not entered: Table I rows of other works (comparison); simulated field 1.1e6 V/m at 10 V and the 9 um effective
electrode separation (no parameter); ground pad width 30 um (no modulator parameter, in notes); Fig. 8 S21 / S11 (plots,
no values); bend radius about 3 mm of the modulator (notes); proposed wafer-bonded stoichiometric SiN design (Fig. 9,
concept only).

Orgs: fab empty. The process is described in passive voice ("The modulator device was fabricated on an x-cut thin film
LiNbO3 wafer supplied by NanoLN Corp.", p.2 Sec. III); NanoLN is a wafer supplier (component note). One co-author is at
Jinan Jingzheng Electronics (registry org_jinan_jingzheng_electronics exists), affiliation only. No facility. No missing
orgs.

## lit:heck2009 (IEEE PTL 2009, InP AWG-based discretely tunable laser): 5 components, 18 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_heck2009_awg_laser | laser.tunable, inp | 8 (threshold 60 mA, about 1 mW at 100 mA, SMSR 30-40 dB typical, 0.84 nm channel spacing (fit), 0.10 nm sub-cavity mode period, 8 channels, 9 mm cavity, chip footprint) |
| cmp_lit_heck2009_awg | wdm.awg, inp | 7 (8 channels, 100 GHz design, 0.84 nm measured, 3-dB passband about 0.8 nm, FSR 6.7 nm measured / 6.4 nm design, outer-vs-central channel transmission 1.9-2.4 dB) |
| cmp_lit_heck2009_passive_wg | waveguide_platform.straight (test structures) | 1 (4-5 dB/cm) |
| cmp_lit_heck2009_soa_gain | amplifier.soa (test structures) | 1 (gain 35-40 cm-1 at 2.5 kA/cm2, 1560-1570 nm, converted to 152-174 dB/cm) |
| cmp_lit_heck2009_output_mmi | splitter.mmi | 1 (15 % out-coupling, design statement) |

All rows carry the 18 C chuck temperature (291.15 K) where the value is a measurement.

Not entered: laser-peak 3-dB linewidth about 30 MHz (stated as limited by the setup: OSA 20 MHz resolution, current
noise; same treatment as other setup-limited laser widths); switch-on 3 +/- 2 ns and switch-off 4 +/- 2 ns times (no
laser parameter, registry gap 1); 0.038 nm and 0.055 nm cavity mode spacings and the 0.3 nm sidemode beat period
(calculated correspondences / beat, notes); per-channel SOA and gate currents of Fig. 3(a) (conditions only); 1 mm SOA
and 40 um gate lengths (geometry of sub-parts; in notes); booster amplifier (not used).

Orgs: fab empty ("It is fabricated in the InP-InGaAsP monolithic integration technology", p.1; process steps passive);
authors at COBRA / Eindhoven University of Technology and Politecnico di Torino. No facility. No missing orgs.

## lit:fulop2018 (arXiv copy of Nat. Commun. 2018, dark-pulse Kerr comb for 64-QAM): 3 components, 11 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_fulop2018_ring_r100 | resonator.ring, sin | 5 (Qi about 1.6 million, FSR about 230 GHz, R 100 um, 2 um x 600 nm design) |
| cmp_lit_fulop2018_dark_pulse_comb | laser.comb, sin | 5 (on-chip conversion efficiency > 20 %, flattened net 1.5 %, fiber-coupled comb power about 28 mW total / 8.6 mW in new lines, 20 lines 1531-1566 nm) |
| cmp_lit_fulop2018_fiber_chip_coupling | fiber_chip_coupler.other, sin | 1 (about 5 dB per facet, estimated) |

Not entered: transmission results (20 x 20 GBd PM-64QAM, 80 km, 4.4 Tb/s aggregate, BERs; system level); OSNR > 35 dB /
> 33 dB (measured after external amplifier, WSS and notch filter, not at the device output); spectral efficiency 0.95
b/s/Hz (system); simulated optimized 100 GHz dark-pulse design of Fig. 4 (beta2 350 ps2/km, theta 0.011, weakest line
-10 dBm, 51-71 dB above quantum noise: a hypothetical device, and the simulation inputs alpha 0.1 dB/cm, gamma 2 /W/m are
assumptions); pump 25.6 dBm off-chip and 1540 nm resonance (conditions); intra-cavity waveform (plots only).

Orgs: fab empty ("Fabrication details are described in ref. 39", p.3; no statement). Purdue's Birck Nanotechnology
Center appears only as an affiliation (registry org_birck_nanotechnology_center exists), not as a place of work in the
text; no acknowledgment of a facility (funding only). No missing orgs.

## lit:bose2024 (arXiv copy of Light Sci. Appl. 2024, anneal-free 250 C deuterated SiN): 7 components, 70 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_bose2024_ring_thin_r8531 | resonator.ring, sin (80 nm x 6 um, R 8530.8 um) | 15 (TM, 3 devices: best Qi 14.9 M / loss 1.77 dB/m at 1550 nm, QL 4.0 M, FWHM 49.1 MHz, median / mean Qi and loss 1520-1630 nm, absorption 1.04 dB/m, geometry) |
| cmp_lit_bose2024_ring_thick_r175 | resonator.ring, sin (800 nm x 2 um, R 175 um, gap 300 nm) | 27 (TE best Qi 4.03 M / 8.66 dB/m at 1581 nm, QL 2.30 M, 82.5 MHz; TM 2.19 M / 16.4 dB/m at 1560 nm, QL 1.11 M, 172 MHz; Table TS4 median / mean TE and TM; pumped resonance QL about 1.6 M, Qi about 2.0 M; ng 2.025 / 2.053; FSR 133.5 GHz; geometry) |
| cmp_lit_bose2024_ring_thick_r165 | resonator.ring, sin (R 165 um, 3 devices) | 8 (Table TS6 TE median / mean Qi and loss, geometry) |
| cmp_lit_bose2024_opo_r175 | frequency_converter.other, sin | 1 (OPO threshold about 16.7 mW on-chip) |
| cmp_lit_bose2024_wg_thin_80nm | waveguide_platform.straight, sin | 6 (ellipsometry indices 1.95 / 1.445 / 1.456 at 1550 nm, simulated TM mode area 27 um2, geometry) |
| cmp_lit_bose2024_wg_thick_800nm | waveguide_platform.straight, sin | 8 (indices 1.963 / 1.445 / 1.459, simulated mode areas 1.35 TE / 1.66 TM um2, simulated n_eff 1.85, geometry) |
| cmp_lit_bose2024_ecdl_pdh_locked | laser.ecl (commercial ECDL, platform empty) | 5 (locked 1/pi-ILW 0.976 kHz and beta-SLW 6.94 kHz, free-running 21.3 / 195 kHz, frequency noise 20 Hz2/Hz at 10 kHz) |

Not entered: supercontinuum about 650 nm to 2.7 um in 4 mm straight guides (registry gap 2); n2 about 1.5e-19 m2/W
(gap 3); OPO threshold per unit length 15.2 mW/mm (arithmetic of threshold and ring length; no parameter, notes);
absorption fraction 59 %, measured thermo-optic shift 1.23 GHz/K, photothermal shift 8.45 MHz/mW, simulated thermal
impedance 6.87 K/W (gaps 4-5, notes); TRN floor 9.85 Hz2/Hz (estimate, gap 6); Kerr comb / MI states above about 40 mW
(Supp. Fig. S12, spectra only) and the LLE soliton simulation (no comb row: no quantitative comb metric); Fig. 6(c) OPO
sideband wavelengths (figure read only, no stated value); film deposition rate 42 nm/min, BHF etch rate 7.1 nm/min,
compressive stress 666 MPa on a 336 nm test film, particle counts (process data, no parameter); thin-ring group index
1.4642 (printed with a citation mark to earlier work, Supp. ref. 8, p.25: treated as cited); Fig. 3(f) SEM of a 1.4 um /
400 nm-gap design split (geometry only, no performance); spiral waveguides up to 35 cm (no loss reported); unannealed
LPCVD comparison rings (Supp. Fig. S9, plot only); all literature values of the introduction, Fig. 7 and Tables TS5
(K. Liu) / TS7 (other works) and the re-fit of Xie et al. (Supp. S6), which are other papers' devices.

Orgs: fab org_ucsb (first-person process description in Methods p.12, 6 of 7 authors at UCSB, the 7th at Octave
Photonics). Facility org_ucsb_nanofabrication_facility set as borderline: devices made "in a university cleanroom"
(p.21 Supp. S3) and the oxide process "regularly characterized by the UCSB cleanroom" (p.21 Supp. S1); the arXiv copy has
no acknowledgment section. ECDL row: fab empty (the stabilized laser is printed as "Velocity TLB 6730-P" without a maker,
p.28; the Methods name "Newport Velocity TLB-6700" lasers for the Q setup, p.12; registry org_newport exists). No missing
orgs.

## Judgment calls for the auditor

1. bose2024 thin-ring loss rows (best 1.77, median 3.26, mean 4.31 dB/m) are `author_estimate`: the extraction uses the
   group index 1.4642, which the supplement prints with a citation to Puckett et al. (p.25). The thin-ring intrinsic Q
   rows stay `measured` (Q_i from the fit does not need n_g; regime set against simulated and on-chip measured ring-bus
   coupling, p.25). Thick-ring loss rows are `derived` (own FSR-measured n_g 2.025 / 2.053). Alternative: all loss rows
   `derived` if the citation mark is read as a method reference.
2. bose2024 facility org_ucsb_nanofabrication_facility (borderline, see above); drop it if the "UCSB cleanroom
   characterizes the process" wording is not a place-of-work statement.
3. bose2024 source conflicts settled by figures: thick TE FWHM 82.5 MHz (text and Fig. 5(b) label) vs 49.1 MHz in the
   Fig. 5 caption; thin gap 3.44 um (Fig. 3(c) SEM label and caption) vs 3.45 um in the text; thin upper cladding 5 um
   (text and Fig. 4(a) inset) vs 6 um label in Fig. 3(a).
4. bose2024 OPO threshold entered as `derived` with ref_plane on_chip (on-chip power = input minus half the measured
   throughput coupling loss, p.31); OPO row class frequency_converter.other (earlier OPO precedent), no laser.comb row.
5. bose2024 waveguide_platform rows exist only for film indices, simulated mode areas and n_eff (refractive_index and
   effective_index are not allowed on resonator; the mode areas are waveguide-mode values, so they sit with them); loss
   stays on the ring rows.
6. bose2024 PDH-locked ECDL as laser.ecl (follows the liu2022i coil-locked laser row); fab left empty although Newport is
   named for the TLB-6700 lasers.
7. jin2015 waveguide loss (7 dB/cm) is on a separate waveguide_platform test-structure row, not duplicated on the
   modulator row (some converted SiN-loaded LN modulator rows carry prop_loss directly; move it if preferred).
8. jin2015 calculated Vpi 2.53 V entered as `simulated` (computed from simulated confinement / field with an assumed r33
   31 pm/V); VpiL 3 V cm entered without qualifier (text and Table I print 3, the abstract prints a tilde); Z0 52.5 ohm
   `design_target` (stated in the design section, origin not stated); bandwidth has no stated reference frequency (plot
   starts at 2 GHz) and its wavelength is inferred from the 1550 nm setup laser.
9. heck2009 SOA gain 35-40 cm-1 converted as a power gain coefficient (x 10/ln 10) to 152-174 dB/cm, `derived`; the
   paper does not say modal vs material or net vs internal. Drop if the conversion is judged an assumption.
10. heck2009 class laser.tunable for the discretely tunable AWG laser (alternatives in the atlas: zirngibl1996 MFL as
    laser.other); AWG outer-vs-central channel transmission difference entered as il_nonuniformity_db range; laser
    fsr_nm 0.10 nm is the 3.3 mm sub-cavity period (condition says so); 15 % output MMI row is a design statement
    (`author_estimate`, akiyama2021 tap precedent).
11. fulop2018 intrinsic Q 1.6 M `author_estimate` (extraction and regime not stated); conversion efficiencies `measured`
    (printed results, ratios of powers measured at the same output, Methods p.8); n_channels 20 = lines used in the WDM
    experiment; fiber_chip_coupler.other row for the estimated 5 dB per facet (coupler type not stated, savanier2016 /
    sibson2017 precedent).

## Registry gaps (value, locator, proposed definition)

1. heck2009 switch-on 3 +/- 2 ns, switch-off 4 +/- 2 ns (p.3 Sec. III, Fig. 4): `switching_time_ns` for laser (and
   switch_fabric): time for the output to move between channels / states, 10-90 % of the averaged on / off levels unless
   noted; on vs off and gate drive in condition.
2. bose2024 supercontinuum about 650 nm to 2.7 um (p.9, Fig. 6(d)): `supercontinuum_span_nm` for waveguide_platform /
   frequency_converter: spectral extent of a non-resonant supercontinuum at the stated level, pulse energy / duration and
   waveguide width in condition.
3. bose2024 n2 about 1.5 +/- 0.2 e-19 m2/W (p.9, p.12 Methods): `n2_m2_per_w` for waveguide_platform / resonator:
   effective Kerr nonlinear index extracted from a device measurement (method, Aeff and n used in condition).
4. bose2024 absorption fraction 59 % of total loss at 1550 nm (p.26 Supp. S7, p.10): `absorption_fraction_pct` for
   resonator / waveguide_platform: share of the intrinsic loss attributed to absorption (method in condition).
5. bose2024 resonance thermo-optic shift 1.23 GHz/K and photothermal shift 8.45 MHz/mW absorbed, simulated thermal
   impedance 6.87 K/W (p.26 Supp. S7): `thermal_drift_ghz_per_k` (resonator; frequency form of thermal_drift_pm_per_k)
   and `thermal_impedance_k_per_w` (resonator).
6. bose2024 estimated TRN floor 9.85 Hz2/Hz at 10 kHz (p.27 Supp. Table TS5): `trn_floor_hz2_per_hz` for resonator
   (thermorefractive frequency-noise floor of a reference cavity at the stated offset; estimate vs measured in basis).
7. jin2015 ground electrode width 30 um (p.2 Sec. II): `ground_width_um` for modulator (geometry of the CPW ground).

## Missing fab / facility orgs

None. All orgs named in fabrication or facility roles are in the registry (org_ucsb, org_ucsb_nanofabrication_facility);
supplier / vendor names (NanoLN, Newport) are notes only.
