# lit_585 batch report

Distilled 2026-12-12. Papers: lit:tang2022, lit:georgas2011, lit:zhang2016d, lit:kannan2024, lit:shimizu2011, lit:huang2021.
Output: 10 components, 77 metric rows, 13 attribute rows (`component_attributes.csv` for the three modulator rows).
Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_585 --dry-run` -> +10 / +77 / +13, errors 0.
Page-1 title check: all six cached texts match their source rows. No correction / erratum file.

## tang2022 (Optics Express 2022, SIL FMCW laser) - 2 components, 22 metrics

- `cmp_lit_tang2022_sil_laser` (laser.sil, platform sin): 1553.93 nm, SMSR > 60 dB, 9.5 dBm (ref plane not stated), white FN floor 7 Hz2/Hz (measured), intrinsic 22 Hz and integral 4.5 kHz linewidth (derived: pi x floor; kHz -> Hz), 10 chirp-nonlinearity rows (derived: nu_rms / chirp range, up / down ramp at 10, 20, 30, 60, 100 kHz from Table 1; 10 kHz uses the text values 4.24 GHz / 12.57 MHz), Si3N4 ring waveguide 2.7 um x 100 nm, 8 um SiO2 (design_target).
- `cmp_lit_tang2022_dfb_free_running` (laser.dfb, platform empty): free-running FN floor 2072 Hz2/Hz, 6.5 kHz intrinsic, 43 kHz integral linewidth (derived). Same physical diode as the SIL row (one row per function).
- Not entered: ring Q 6.2e5 and y about 10 % ("according to our previous measurements", ref. 15; rule 3); Lang-Kobayashi estimates (about 100x reduction, about 30 GHz locking range); FEA stress 40 MPa at 80 V and Delta n_eff > 1e-6 (the latter carries a citation, ref. 24); LiDAR results (system level); reduction factor 295 (ratio of entered values).
- Judgment calls: (1) the bulk commercial PZT chip (1.5 x 1.5 x 1 mm, glued on) is not a component row (bulk purchased part; its 300 kHz loaded / 920 kHz unloaded resonances and the 50 kHz Butterworth pre-filter stay in notes). (2) Chirp-linearity rows computed by the batch (nu_rms / B), derived, ROI not stated; wavelength set to the static SIL wavelength with inferred flag. (3) Integral linewidths are calculated by the authors from their measured spectrum; stored as derived because of the kHz -> Hz conversion.
- Fab / facility: none stated (no fabrication sentence; ring details referred to refs. 15, 17). No missing orgs.
- Registry gaps: (a) frequency chirp / tuning range in GHz for lasers (`chirp_range_ghz`: full optical-frequency excursion of a chirped or tuned laser at the stated actuation frequency and drive): 4.24 GHz at 10 kHz / 80 Vpp, 3.8 / 3.2 / 1.5 / 1.2 GHz at 20 / 30 / 60 / 100 kHz (p.6 Table 1, p.6-7); conversion to tuning_range_nm would need the wavelength. (b) chirp linearity 1 - r^2 (`chirp_linearity_1_minus_r2`, dimensionless, the paper's Eq. (5)): 1.4e-5 / 1.7e-5 at 10 kHz etc. (p.6 Table 1). (c) mechanical resonance of a laser tuning actuator (mech_resonance_khz currently phase_shifter / switch_fabric only): 300 kHz loaded, 920 kHz unloaded (p.5 Sec. 3.2, Fig. 4(a)).

## georgas2011 (CICC 2011, link-level modelling) - 0 components, 0 metrics

- Modelling paper: no fabricated or measured device. All device numbers are model inputs, several cited: ring group index 4, ring volume, carrier-induced index change, overlap 0.4 (p.2, "typical ring modulator parameters"); Qf limit 1e5; PD responsivity 1.1 A/W, channel loss 10-15 dB (Table I, p.4); FSR 4 THz for R = 3 um, heating efficiency 44 K/mW [21], tuning 10 GHz/K (Table II, p.7); resonance mismatch statistics cited from refs. [21], [22]. Energy results (< 200 fJ/bit link optimum) are link-level model outputs. Nothing entered (rule 1 / 3; no designed component of the authors).
- Garbled page 6 holds only figure-label debris (Figs. 12-15); read from the text and page structure, no values there.

## zhang2016d (Optica 2016, III-V/Si RAMZI modulator) - 3 components, 15 metrics, 12 attributes

- `cmp_lit_zhang2016d_mod_ramzi_strong` / `_weak` (modulator.mzm, platform other as merged chen2011f hybrid III-V/Si MZM): de-embedded IL about 9 dB (strong; bias -3 V at the best-SFDR point) and 20 dB (weak), both author_estimate (the subtracted "~9 dB per facet" has no stated measurement; the weak value rests on an internal output power); 1550 nm inferred (SFDR measurement wavelength); geometry 250 um phase sections, 600 nm Si under the mesa, 500 nm SOI, 1 um BOX, 15 um bend radius (design_target). Attributes: eo_material inp_mqw, integration wafer_bonded_iii_v, drive push_pull, electrode_metal, substrate, modulation_format. No vpi_convention / electrode_type / eo_effect attribute: the paper gives no Vpi, does not name the electrode type, and names a mix of band filling, QCSE and free-carrier effects.
- `cmp_lit_zhang2016d_edge_coupler` (fiber_chip_coupler.edge, soi): about 9 dB per facet (measured, stated directly; 18 dB total on p.4), 5 um flared facet width, 8 deg angle.
- Not entered: SFDR values (no parameter, see gaps); modulator output power 0.74 mW / 0.07 mW (no modulator output-power parameter); heater voltages (H2 1 V, H4 1.2-1.4 V; no efficiency printed); the 3.7 dB / 0.7 dB values of the earlier MZI (ref. 14, rule 3); all-Si and LiNbO3 comparison values from refs. 7, 8, 12, 13.
- Fab / facility: fab `org_ucsb` ("fabricated in house", p.3; 3 of 5 authors at UCSB, the others at Morton Photonics and Johns Hopkins are not named for fabrication) - borderline, the auditor may prefer empty under the all-or-nearly-all rule; facility `org_ucsb_nanofabrication_facility` (acknowledgment thanks "the nano-fabrication facility at UC Santa Barbara", p.5). No missing orgs.
- Registry gaps: (a) `sfdr_db_hz23` (spurious-free dynamic range normalized to 1 Hz, dB Hz^(2/3), modulator; frequency, bias, input power in condition): strong 117 at 10 GHz (p.4 Fig. 4), 116.2 at 1549.941 nm and 113.4 worst over one FSR (p.5 Fig. 5(c)); weak 117.5 (p.5 Fig. 6). (b) `power_coupling_pct` for modulator (ring-to-arm power coupling of a RAMZI / ring modulator): 79 % strong, 55 % weak as fabricated (p.3). (c) modulator output power before output coupling (`output_power_mw` for modulator): 0.74 mW / 0.07 mW (p.5).

## kannan2024 (ECTC 2024, Broadcom 51.2T CPO) - 1 component, 9 metrics, 1 attribute

- `cmp_lit_kannan2024_mod_tx_lane` (modulator.other, platform empty): TDECQ 1.18 dB single lane (Fig. 9), 1.6 dB typical and <= 2.28 dB max with 64 lanes on; outer ER 4.466 dB single lane, 4.3 dB typical, >= 3.6 dB min; OMA 1.929 / 2.074 dBm; 100 Gb/s per lane. Attribute modulation_format.
- Judgment call: engine-level transmitter lane entered as a modulator row because the paper reports data-eye results of its own; modulator type, platform and wavelength are not stated (all empty). The auditor may prefer zero rows for a packaging / system paper.
- Not entered: average output power 3 dBm typical (2.16 / 2.38 dBm AOP; no modulator output-power parameter), Ceq, RLM values, receiver sensitivity about -6 dBm OMA and 10 dB margin (receiver level, no parameter), detachable connector (127 um fiber pitch only, geometry without a performance value: no row), RLM architecture (eight lasers per RLM, four channels per laser: counts only), 51.2 Tb/s / 6.4 Tb/s aggregate rates (system level).
- Fab / facility: none stated (authors at Broadcom and SPIL, the packaging flow is not attributed). No missing orgs (`org_broadcom`, `org_spil` exist).
- Registry metadata issue: `sources.csv` venue for lit:kannan2024 reads "2022 IEEE 72nd Electronic Components and Technology Conference (ECTC)"; the paper is the 2024 IEEE 74th ECTC (p.1 footer, DOI 10.1109/ECTC51529.2024.00022).
- Registry gap: receiver OMA sensitivity (`sensitivity_oma_dbm`, photodetector / receiver, BER criterion in condition): about -6 dBm (p.4 Sec. V, Fig. 11).

## shimizu2011 (GFP 2011, LD array on Si platform) - 2 components, 18 metrics

- `cmp_lit_shimizu2011_fp_ld_array_13ch` (laser.heterogeneous, inp, as the same group's merged hatori2014 arrays): 158 mA total threshold, 12.2 mA per stripe (derived, 158 / 13 as the text states), about 3 mW at about 18 mA single channel and about 39 mW at about 240 mA total (Fig. 4, extracted; curves leave the plot frame there), power uniformity < 0.7 dB across the array and < 1.3 dB across the 13 Si output ports, 13 channels, 30 um pitch.
- `cmp_lit_shimizu2011_ld_sion_butt` (chip_chip_coupler.butt, sion): 1 dB LD-to-SiON coupling loss at zero deviation (per_interface, measured, band unspecified: the laser wavelength is not stated anywhere), 1-dB tolerance +/-0.9 um horizontal and +/-1.1 um vertical, SiON core 2.5 x 2.5 um, Si tip 100 nm, taper 200 um, Si wire 440 nm, 3 um cladding and BOX.
- Not entered: simulation spot sizes (LD 3.5 / 3.8 um, SiON 3.0 / 4.0 um; definition and origin not stated); 52-port source (outputs seen on all but a few ports, no value); chip sizes 1450 x 1670 um / 1450 x 1650 um and the 600 x 600 um array chip (notes only).
- Fab / facility: coupler row fab and facility `org_nano_processing_facility` ("Part of the fabrication was performed at the Nano-Processing Facility, supported by the IBEC Innovation Platform, AIST", p.3; a place where fabrication was performed is fab and facility) - borderline because the paper does not say which part; LD array row fab empty (maker not stated; "we fabricated" spans PECST / PETRA / AIST / University of Tokyo). No missing orgs.

## huang2021 (ISLC 2021, Intel 8-channel DFB array) - 2 components, 13 metrics

- `cmp_lit_huang2021_dfb_array_8ch` (laser.heterogeneous, other, as merged kumar2022a): Table 1 at 80 mA and 32 C (Fig. 2 label; Table wavelengths match the 32 C points of Fig. 3(a)): 1302.10-1310.17 nm, spacing 191.52-213.02 GHz, fiber-coupled power -1.49 to -1.04 dBm (incl. the estimated 9.5 dB combiner and 3 dB coupling); target spacing 200 GHz (author_estimate); 191-209 GHz after per-laser bias adjustment (derived from +/-9 GHz); power uniformity 0.45 dB (derived max - min; printed +/-0.25 dB) and <= 0.34 dB after adjustment (derived from +/-0.17 dB); thermal drift about 87 pm/K (Fig. 3(a), pixel-measured 86-87 pm/K over 8 channels, extracted_from_figure); max operating temperature >= 62 C (setup limit).
- `cmp_lit_huang2021_mmi_combiner` (splitter.mmi): 9.5 dB estimated combiner loss to one output port (author_estimate, device_total; wavelength range inferred from the lasing range), 8 inputs, 1 output.
- Not entered: FWM side peaks 38 dB below the laser lines (Si-waveguide effect, no parameter); 1.5 dB power drop 22 -> 62 C (no parameter); estimated 3 dB fiber coupling loss (coupler type not stated: no row, kept in the power row's includes); 150 C operation of similar DFBs (cited, ref. [7]).
- Fab: `org_intel` + process_name "Intel commercial 300 mm hybrid silicon photonics platform" ("designed and fabricated using Intel's commercial 300 mm hybrid silicon photonics platform", p.1 Sec. II; Fab 11x process engineers thanked for device fabrication, p.2). No missing orgs.

## Missing fab / facility orgs

None: every named org is in the registry (`org_intel`, `org_ucsb`, `org_ucsb_nanofabrication_facility`, `org_nano_processing_facility`).

## Registry gaps (summary)

1. `chirp_range_ghz` (laser): tang2022 p.6 Table 1 (4.24 GHz at 10 kHz, 80 Vpp, ...).
2. `chirp_linearity_1_minus_r2` (laser): tang2022 p.6 Table 1, Eq. (5).
3. `mech_resonance_khz` on laser (tuning actuator): tang2022 p.5 (300 / 920 kHz).
4. `sfdr_db_hz23` (modulator): zhang2016d p.4-5 (117, 117.5, 116.2, 113.4 dB Hz^(2/3) at 10 GHz).
5. `power_coupling_pct` on modulator: zhang2016d p.3 (79 % / 55 %).
6. modulator output power (`output_power_mw` / `output_power_dbm` on modulator): zhang2016d p.5 (0.74 / 0.07 mW); kannan2024 p.3 (3 dBm typical AOP).
7. `sensitivity_oma_dbm` (receiver): kannan2024 p.4 (about -6 dBm).
8. Source metadata: lit:kannan2024 venue string (2022 72nd vs 2024 74th ECTC).
