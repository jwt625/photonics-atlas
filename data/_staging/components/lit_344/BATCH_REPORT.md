# lit_344 batch report

Distilled 2026-11-29 under the pic-component-distill skill (Contracts v4-v7, D851 registry). Totals: 22 components, 89
metric rows. `merge_component_staging.py data/_staging/components/lit_344 --dry-run`: 0 errors (two pre-existing
warnings on other papers' rows). Page-1 titles match the source rows for all five papers. No `garbled_text_layer`.

| paper | components | metrics |
|---|---|---|
| quack2023 | 14 | 37 |
| koeber2015 | 1 | 1 |
| chen2015d | 2 | 18 |
| baehrjones2012a | 2 | 6 |
| chen2009 | 3 | 27 |

## lit:quack2023 (Integrated silicon photonic MEMS, Microsyst. Nanoeng. 2023)

Platform paper that both reports new results and summarizes the authors' own earlier device papers. D259 / D408 applied
per value sentence and figure caption.

Entered (all `soi`, fab org_imec + org_epfl, facility CMi, process "imec iSiPP50G + MEMS release postprocessing ... at EPFL CMi"):
- `vertical_tunable_coupler` (switch_fabric.mems): IL < 0.5 dB measured and 0.02 dB FDTD at 1550 nm (p.7), ER 25 dB (0 V) and 30 dB (27 V) (p.6, Fig. 3(c)), 150 nm gap, 78 x 78 um footprint.
- `mems_ps_comb_drive` (phase_shifter.mems): f-3dB 1.03 MHz in air (p.7, entered as 1030 kHz derived), 50 um length, 375 nm core, 220 nm tuning beam, 100 x 45 um2.
- `tbu_allpass_ring` (resonator.ring): ER tunable 0-36 dB (p.8, Fig. 4(h)), FSR 0.93 nm at 1550 nm (Fig. 4(g) caption), tuning beyond the FSR.
- `sealed_mems_ps_curved` (phase_shifter.mems, fab + org_kth_royal_institute_of_technology for the sealing): mechanical Q 8 before / 36 after vacuum sealing (p.12).
- Five MMI-crossing rows L_MMI 12.8-16.8 um (crossing.mmi): 14.8 um < 0.1 dB per crossing (text, measured, cutback 6/18/30); the four siblings as Fig. 6(c) means (extracted_from_figure, 1510-1580 nm).
- Four cavity-transition rows, core width 500 / 600 / 800 / 1000 nm (waveguide_platform.other, lit:quack2019 precedent): Fig. 7(b) means 0.084 / 0.078 / 0.073 / 0.063 dB per transition (extracted_from_figure; the text gives no number).
- `gc_array_72ch_fiber_array` (fiber_chip_coupler.grating, fab org_imec + org_tyndall_national_institute for the attach): 10.4 dB minimum and < 15 dB over the C band fiber-to-fiber (shunt GC 1 to GC 72, with epoxy), 72 channels.

Not entered and why:
- In-plane SPDT switch (ER ~23 dB over 70 nm, 0.73 / 0.82 us response, 65 x 62 um, FDTD 0.24 dB): Fig. 3(f) caption cites ref. 59 and the text says "we summarize our results ... details in ref. 59" (D259 / D408).
- Phase shifter 2.9pi +/- pi and 0.33 dB IL (sentence cites ref. 60), Fig. 4(b) (cites ref. 60), N = 10 curves Fig. 4(d)-(e) (same ref.-60 data).
- Tunable add-drop filter (ER 20.4 / 13.2 dB, FSR 5 nm, Q 1552 / 5969, > 50 dB isolation, 45 x 75 um): introduced with ref. 61 (D259 / D408). lit:sattari2020 already holds an earlier version of this device.
- Sealed phase-shifter transmission Fig. 8(d) (caption cites ref. 64); 90 % vacuum sealing yield (process yield, no component parameter).
- 3 dB spectral bandwidth > 30 nm and "broadband (> 35 nm)" of the tunable coupler (no bandwidth parameter for switch_fabric); coupling length 30 um (not allowed for switch_fabric); 27 V / 22 V actuation voltages; 300 nm displacement.
- Table 1 MEMS rows (power < 1 nW, 20 V drive, 2 us, 50 nm phase-shift bandwidth) and all comparison rows (cited, rule 3); 0.04 dB/cm and other introduction values (cited).
- Double-clamped beam buckling (mechanical test structures, no optical metric); interposer / bump / PCB data (packaging hardware, no optical component metric).

Judgment calls:
1. D408 literal: the 1.03 MHz phase-shifter bandwidth and the mechanical-Q values carry no citation and are entered, although their paragraphs describe devices first published in refs. 60 and 64. The auditor may delete them under D259a if it reads the paragraph as a restatement.
2. The vertical tunable coupler results carry no citation (only the DC design cites ref. 55), so they are entered; its class follows the MEMS switch-cell precedent (switch_fabric.mems, han2015 / seok2016).
3. Fab org_epfl on every released device from the general release-process statement (p.15 "postprocessing in the equipment in the EPFL's CMi"); the contributions name the release only for the coupler, switch and filter.
4. Assembly row fab includes Tyndall (assembly stated "at Tyndall National Institute", p.21, D399); the GC wavelength of the 10.4 dB minimum is read from Fig. 9(d) (~1545 nm, wavelength_inferred).
5. Device-layer thickness not stated in this paper (generic "220 nm commonly used"); core_material says so (lit:quack2019 printed 214 nm, not copied, rule 1).

## lit:koeber2015 (SOH MZM, LSA 2015)

Entered: `soh_mzm_gc` (fiber_chip_coupler.grating, fab org_epixfab "Silicon-on-insulator waveguides were fabricated by ...
ePIXfab", p.7): 5.25 dB per coupler as half of the printed "approximately 10.5 dB for both interfaces" (author_estimate,
loopback_half, loss_breakdown; 1550 nm inferred from "around 1550 nm", p.4).

Not entered: all modulator values (Upi 0.5 V, UpiL 0.5 V mm, r33 180 pm/V, fJ/bit, data rates, ER, 16.5 dB
fiber-to-fiber and ~6 dB on-chip modulator loss): EO-atlas scope (rule 2); the paper is not in the EO atlas devices.csv
(EO-atlas candidate). Slot waveguide (160 nm slot, 60 nm slabs): no own loss value in the main text; the on-chip loss
breakdown is in the Supplementary Information, which is not in the cached text. KNMF named only in the support list
(D83e): no facility.

## lit:chen2015d (Ge waveguide APD receiver, OE 2015)

Entered: `ge_vpin_apd_l14` (photodetector.apd, fab org_imec, process "imec fully integrated Si Photonics Platform"):
dark current 17 nA at -1 V, breakdown -6.2 V, primary responsivity 0.6 A/W on-chip, static gains 3.5 / 6.3 / 10.0 at
90 / 95 / 98 % of breakdown (bias computed), small-signal gain 10.2 at -6.2 V and ~6 at -5.9 V, bandwidth 10.4 GHz at
gain 10.2 and >= 50 GHz (setup-limited) at low bias, GBP > 100 GHz and ~100 GHz plateau (derived), k_eff 0.5 (fit),
10 Gb/s BER-1e-12 receiver demonstration (data_rate_gbps), Ge 14 um long, 1 um wide (Fig. 1(a)), 0.4 um thick.
`imec_gc` (fiber_chip_coupler.grating): -5 dB coupling efficiency (author_estimate, origin not stated).

Not entered: receiver sensitivities and the 5.8 dB sensitivity improvement (receiver level, D851 dropped
rx_sensitivity_dbm); light currents 7 / 260 uA; excess noise factors (figure only, k_eff entered); 35 % noise-reduction
estimate; ref. [8] values (rule 3).

## lit:baehrjones2012a (traveling-wave Si MZM, OE 2012)

Entered (fab org_astar_ime, "Fabrication occurred at the Institute of Microelectronics (IME)/A*STAR", p.3):
`mzm_y_junctions` (splitter.y_branch) excess loss ~2.6 dB, scope unspecified (per-junction vs both junctions not
stated), author_estimate from the loss breakdown; `pn_rib_wg` (waveguide_platform.straight) group index 3.86 (method
not stated), 220 nm Si, 0.5 um rib, 90 nm slab (Fig. 1(b) labels), 2 um BOX.

Not entered: modulator values (Vpi L, 10 GHz EO bandwidth, 8.7 dB IL, implant excess loss ~10 dB/cm, ER, 200 fJ/bit,
RF index / impedance / loss): EO-atlas scope (rule 2); paper not in the EO atlas (EO-atlas candidate). Grating couplers
(design cited, ref. [23]) have no value. OPSIS / ZOE are programs (D80c).

## lit:chen2009 (ultra-low-capacitance Ge PD, OE 2009)

Entered (fab org_cornell_university, "We fabricated the detectors", both authors Cornell; facility
org_cornell_nanoscale_facility, "performed in part at the Cornell Nano-Scale Science & Technology Facility"):
- `ge_msm_pd_l30` (photodetector.ge_waveguide): capacitance 2.4 fF (FEM, simulated), bandwidth > 60 GHz (transit estimate), ~50 GHz (from FWHM formula, author_estimate) and 40 GHz (FT of the measured impulse response, measured), QE > 90 % below 1540 nm (estimate), dark current ~4 uA at 5 V, 40 Gb/s NRZ response, geometry (30 x 1.5 um Ge, 260 nm; Si 1.8 um x 260 nm; 3 um BOX).
- `nano_taper_input` (fiber_chip_coupler.edge): ~3 dB coupling with tapered fiber (author_estimate, origin not stated).
- `mrr_demux_4ch` (wdm.mrr): 4 channels, R ~10 um, 450 / 400 nm widths, gaps 100 / 110 nm, FSR ~9 nm (calculated), design spacing 1 nm / 120 GHz, measured spacing ~1 nm, adjacent crosstalk 25 dB best, drop loss 1-2 dB.

Not entered: impulse-response FWHM 8.8 ps at 5 V and < 10 ps at 1 V (registry gap below); channel optical bandwidth
~0.15 nm / 19 GHz measured and 0.16 nm / 20 GHz design (width level not stated: neither 3-dB nor FWHM assigned,
D33); 15 Gb/s eye of channel 4 at 1538.5 nm (drop-port detectors not stated to be the measured PD design; ring-limited);
previous-generation 100 nA dark current (ref. [15]); scaling projections. QE row: wavelength stated only as an upper
bound (< 1540 nm), entered with band unspecified and the bound in condition (the validator rejects wavelength_max_nm
without wavelength_nm).

## Missing fab / facility orgs

None. All needed ids exist: org_cornell_university, org_cornell_nanoscale_facility, org_imec, org_astar_ime,
org_epixfab, org_epfl, org_center_of_micronanotechnology, org_kth_royal_institute_of_technology,
org_tyndall_national_institute.

## Registry gaps

| proposed parameter | classes | skipped value + locator | definition |
|---|---|---|---|
| impulse_response_fwhm_ps | photodetector | chen2009 8.8 ps at 5 V, < 10 ps at 1 V (p.4-5, Fig. 2(a)) | FWHM of the directly recorded photocurrent impulse response, deconvolution state in condition |
| bw_3db_nm (allowance) | switch_fabric | quack2023 tunable coupler 3 dB spectral bandwidth > 30 nm (p.6, Fig. 3(c)) | 3-dB optical passband of a switch / tunable-coupler path |
| coupling_length_um (allowance) | switch_fabric | quack2023 30 um DC coupling length (p.4) | as for splitter |
| actuation_voltage_v | switch_fabric, phase_shifter | quack2023 27 V (coupler), 22 V (switch, ref. 59) | drive voltage for the stated switched state (not pull-in, not Vpi) |

## EO-atlas candidates (rule 2)

koeber2015 (SOH MZM: Upi 0.5 V at 1 mm, r33 180 pm/V, 0.7 fJ/bit at 12.5 Gb/s) and baehrjones2012a (5 mm traveling-wave
pn MZM: 0.63 Vpp at 20 Gb/s, 10 GHz EO bandwidth, 8.7 dB IL) are not in `eo-modulator-atlas/data/devices.csv`.
