# lit_651 batch report (2026-12-18)

| paper | components | metrics |
|---|---|---|
| roriz2021 | 0 | 0 |
| kurczveil2017 | 1 | 14 |
| rhee2020 | 1 | 12 |
| wang2015h | 2 | 8 |
| total | 4 | 34 |

Page-1 titles match the source rows (no correction / erratum, no garbled text layer). No modulator rows, so no
attributes file. `merge_component_staging.py --dry-run`: 0 errors, no warnings on this batch's rows.

## roriz2021 (Automotive LiDAR Technology: A Survey, IEEE T-ITS)

No rows. A survey: measurement principles, imaging techniques, commercial sensors (Table I, manufacturer data),
development platforms and software challenges (calibration, interference, compression, denoising, SLAM, detection).
The on-chip section (p.6 Sec. VI) only describes SiLC and LeddarTech products in words. The paper reports no
integrated or fiber-coupled photonic component result of its own; every number is cited or a vendor specification of a
complete LiDAR system.

## kurczveil2017 (hybrid Si QD comb laser, HP Labs)

Row: `laser.comb`, platform `other` (wafer-bonded GaAs QD on SOI; kurczveil2018 / cheung2022 precedents, same group).

Entered: threshold ~40 mA (SA unbiased, 20 C); cavity FSR ~19 GHz (design statement, author_estimate); line spacing
~38.16 GHz (ESA beat at 2x FSR, Fig. 4(b)); comb span ~1 nm; 3 error-free lines (n_channels, kurczveil2018
precedent); max operating temperature 40 C (313.15 K, derived); facet reflectivity ~32 % (author_estimate); dots-only
confinement ~10 % (simulated); lengths 1800 / 1200 / 180 / 10 um; Si 400 nm, BOX 1 um.

Judgment calls:
- (a) Active-layer confinement 14 % (1.8 um Si) and 55 % (0.7 um Si; the paper also says ~55 % for this device),
  Fig. 1(c),(d): the same mode calculation, widths and values as kurczveil2016 p.3 Fig. 1(c),(d) (merged rows
  `cmp_lit_kurczveil2016_qd_m6_si0p7_l3mm-m10`, `..._si1p8_l3mm-m3`). Not entered as reproduced from the authors'
  own earlier work (D259 / D259a / D408). The dots-only ~10 % does not appear in kurczveil2016 and is entered
  (simulated). If the coordinator reads "~55 % for the device discussed here" as a new statement about this device,
  add it as simulated, condition "dots and barriers, 0.7 um Si".
- (b) 38.16 GHz entered as `channel_spacing_ghz`, not `repetition_rate_ghz` (D83b): pulses were not resolved (no
  trigger, autocorrelator failed), and the paper leaves colliding-pulse mode locking vs higher-order FM lasing open.
  Qualifier approx ("near 38.16 GHz").
- (c) Max operating temperature: "lasing seized at temperatures above 40 C" entered as 313.15 K without qualifier;
  bias at that test not stated.
- (d) Error-free line count entered as `n_channels` 3 with the external-modulator condition (kurczveil2018 m7
  precedent); the 10 Gb/s rate is not entered as `data_rate_gbps` (external LiNbO3 modulator).
- (e) Reflectivity and confinement: band `o_band` inferred from the Fig. 3 axis (lines about 1319-1320.5 nm).

Not entered: eye SNR 12.7 / 13.5 / 11.5 dB and BER (external modulator); >30 dB suppression of every other axial mode
(no parameter; see registry gaps); 130 mA / -3 V state (~5 dB suppression, closed eye); CW to 100 C of devices
without SA (cited [11]); lensed-fiber 3 um spot (setup); 75 nm lower cladding (in core_material, no laser parameter);
Si width 0.7 um under the gain region (only implied by the reproduced confinement figure; not entered as width_nm).

Fab / facility: none stated ("Additional details about the device design and fabrication can be found in [13]",
p.2); all authors Hewlett-Packard Laboratories; QD epi "commercial", supplier not named. No missing orgs.

## rhee2020 (32 Gb/s free-space link with a 1 x 64 Si OPA, KAIST / NNFC / LG)

Row: `free_space_emitter.other` (OPA), platform empty.

Entered: steering 46.0 deg transversal / 10.2 deg longitudinal; divergence 0.7 / 0.9 deg; SLSR 12 dB; 4.8 W heater
power for the longitudinal shift (`power_consumption_w`); FDTD divergence < 1.5 deg (simulated); on-chip loss ~14 dB
(author_estimate, on_chip_excess); 64 channels, 2 um pitch, 300 um radiator length, 10 nm etch (design).

Judgment calls:
- (a) Platform empty (D422 / D423): "silicon OPA", "Si grating radiators", no SOI or layer stack printed. Same
  group's kang2019 is `soi` because that paper states the 8-inch SOI wafer.
- (b) Wavelength 1532 nm with `wavelength_inferred: true` on the far-field rows: the 1532 nm source is stated for the
  OPA operation and the link setup (p.1, p.2), not in the far-field sentence.
- (c) 14 dB on-chip loss: author_estimate (sum of element test-device losses whose values are not printed here);
  scope on_chip_excess, excludes input grating and radiation loss.
- (d) Not entered: 24 dB injected (24 dBm) to emitted (0 dBm) budget (14 + 4 + 6 dB, the emitted power rests on the
  estimate); input GC ~4 dB and radiation ~6 dB (sentence cites [15], the authors' earlier OPA paper, D80i);
  "over 45 deg" steering of the 2 um pitch (cited [14], [15]); 32 Gb/s link rate, error-free above -9 dBm received
  power, eye ER 7 dB, jitter 10.8 ps (system level with an external MZM; `data_rate_gbps` not allowed for
  free_space_emitter and would not be a device property); design requirements (< 1.5 deg for 3 m, path difference
  < 18 um); MMI splitters and p-i-n phase shifters (no own values).

Fab / facility: none. "a fabricated OPA chip" only; NNFC appears as an author affiliation and in the funding
statement ("Open Innovation Lab Project from the National Nanofab Center under Project ..."), a program
acknowledgement, not a facility (D80c / D83e). No missing orgs.

## wang2015h (VCSEL flip-chip to SiP chip, OIC 2015, UBC / Oracle / WSI TUM / WNF)

Rows: `chip_chip_coupler.other` (VCSEL over the bidirectional vertical GC; jahed2022 precedent), platform `soi`;
`laser.vcsel` (the bonded VCSEL), platform empty.

Entered: 13.5 dB power drop after bonding (insertion_loss_db, device_total, measured; includes polarization mismatch,
both output GCs and any bonding change of the VCSEL); GC etch 145 nm, Si 300 nm, BOX 0.8 um (derived). VCSEL from
Fig. 3: ~1.40 mW at 10 mA before bonding, threshold ~1.5 mA, forward voltage ~1.69 V before / ~2.0 V after bonding at
10 mA (all extracted_from_figure).

Judgment calls:
- (a) Coupler wavelength `band: unspecified`: the paper prints no wavelength; the 1.55 um appears only in the title of
  the cited VCSEL paper [4].
- (b) VCSEL row kept although the design is cited ([4]): the L-I / V-I before and after bonding are this paper's own
  measurements of the bonded device. All four values are figure reads (the paper prints none); the auditor may
  prefer to keep only the coupler row.
- (c) The 13.5 dB is a before / after ratio, so it also folds in any change of the VCSEL emission on bonding and the
  two output GC losses; current not stated with the value (Fig. 3(b) ratio at 10 mA about 13.3 dB, consistent).
- (d) Fig. 2(a) labels period 575 nm and unetched tooth 400 nm (fill factor 0.70): not entered, `period_nm` and
  `fill_factor` are not allowed for chip_chip_coupler (registry gap below). Design TE polarization mode suppression
  ratio 20 dB not entered (no parameter for this class).

Not entered: 6 um slab width at the taper start (stated as a mode size); 4 um gold traces, 0.8 kg bonding load,
epoxy / gold micro-solder pillars (process, in notes); "maximum coupling efficiency of 50 %" of single-sided vertical
GCs (general statement).

Fab / facility: none. "Fabrication of the silicon photonics chip has been done using electron beam lithography [6]"
names no org (passive, cited process paper; co-author R. Bojko is at the Washington Nanofabrication Facility, p.1
author list, but the paper does not say the chip was made there, D80b); bonding "using a standard flip-chip bonding
process" names no org (D450). VCSEL maker not stated. No missing orgs entered; if the coordinator reads the WNF
affiliation plus ref. [6] as a fabrication statement, the org string is "Washington Nanofabrication Facility,
University of Washington" (p.1 author list).

## Registry gaps

- `period_nm` and `fill_factor` for `chip_chip_coupler` (grating-based chip-to-chip couplers: VCSEL / laser over a
  vertical GC). Skipped: wang2015h period 575 nm, tooth 400 nm (p.2 Fig. 2(a), figure labels). Proposed: widen both
  parameters to chip_chip_coupler with the existing definitions.
- Alternate-mode suppression of a harmonically mode-locked / colliding-pulse comb ("every other axial mode is
  suppressed by > 30 dB", kurczveil2017 p.2 Fig. 3; 5 dB at the 130 mA / -3 V state, p.3). Proposed
  `alternate_mode_suppression_db` (laser): power ratio of the retained comb lines over the suppressed intermediate
  cavity modes, positive dB, operating point in condition. Low priority (single example here).
