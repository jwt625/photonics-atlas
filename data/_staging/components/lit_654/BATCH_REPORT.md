# lit_654 batch report (2026-12-18)

| paper | components | metrics |
|---|---|---|
| anderson1966 | 0 | 0 |
| novoselov2005 | 0 | 0 |
| xing2015a | 2 | 17 |
| jiang2018c | 7 | 43 |
| celo2016 | 2 | 14 |
| total | 11 | 74 |

Page-1 titles match the source rows (novoselov2005: the cached file is the arXiv preprint cond-mat/0509330 of the listed Nature paper, same title and authors). No modulator rows, so no attributes file. `merge_component_staging.py --dry-run`: +11 components, +74 metrics, 0 errors (the 5 duplicate warnings it prints are on merged rows of other papers).

## anderson1966 (Proc. IEEE 1966, "High-speed photodetectors", review)

0 rows. Read from the text and page renders. The paper is a status report: every device value is credited to a cited paper (Tables I-II, Figs. 3, 10-13, 15-16 "after" Fisher, Melchior and Lynch, Riesz, Sawyer, Miller and Wittwer) or is an illustrative calculation with assumed inputs (NEP 3e-7 W, nmin 1e4 / 600 / 200 at an assumed B = 1 GHz, C = 1 pF, T = 1200 K; Table II footnote "a bandwidth B = 1 GHz has been assumed").

Not entered:
- Silicon APD excess-noise exponent "x as low as 0.5" (p.11 Sec. III-B-3c), credited to ref. [65] "L. K. Anderson and H. Melchior, unpublished work": cited value, no single device, and no registry parameter for the exponent x (excess_noise_factor is F at a stated gain).
- Table I / Table II figures of merit (M^2 R_eq, R_eq, C): representative values from cited work or computed for an assumed bandwidth.

## novoselov2005 (graphene electronic transport, arXiv preprint of the Nature paper)

0 rows: no photonic component result (field effect, quantum Hall effect, cyclotron mass, Shubnikov-de Haas oscillations of graphene devices). Kept with this note only.

## xing2015a (LC-infiltrated Si slot phase shifter, PTL 2015)

Rows: LC slot phase shifter (1 mm, `phase_shifter.other`, platform `soi_slot`), grating coupler of the same chip.

Judgment calls:
- (a) Class `phase_shifter.other` (liquid crystal), as the merged iseghem2022 / notaros2022 / dutta2025 LC phase shifters; not `modulator` (registry: LC phase shifters are non-EO phase shifters for vpi_l_v_cm).
- (b) Fab `org_imec` ("designed at KIT and fabricated in IMEC"); the LC drop was applied by the authors ("we deposit a drop"), but the authors sit at Ghent University, imec and KIT, so no authors' org is added. No process name printed (ref. 12 platform cited for the doping); process_name empty.
- (c) VpiL 0.0224 V.mm -> 0.00224 V cm `derived` (unit conversion of the paper's own small-signal value at 44.53 pi/V near 1 V).
- (d) Phase-shifter loss 10 +/- 1 dB `author_estimate` (scope per_component, includes strip-to-slot transitions): "we estimate" from the 11 +/- 1 dB MZI on-chip loss, subtracted splitter / combiner loss not stated. The 11 dB MZI loss entered `measured`, scope `on_chip_excess`. Both band `unspecified` (no wavelength printed with them; the grating couplers peak at 1510 nm). The +/- 1 dB uncertainties are in notes.
- (e) Switching times: text range 1.4-2.5 ms entered as rise and fall ranges (the sentence covers switch-on and switch-off together); Fig. 10 labels 1.54 ms (2.4 -> 2.5 V, switch-on) and 1.70 ms (2.5 -> 2.4 V, switch-off) as rise_time_us / fall_time_us; all ms -> us `derived`. Level definition not stated (notes). Drive amplitude stored in bias_v (iseghem2022 / dutta2025 precedent).
- (f) Upper limit 2 nW for charging the slot capacitor -> tuning_power_mw 2e-6 lt `author_estimate` ("we could deduce", method not stated).
- (g) FM result printed -30 pi entered as magnitude 30 with the sign in notes.
- (h) Grating coupler row: -5.5 dB peak "each" at 1510 nm -> insertion_loss_db 5.5 per_coupler `measured`, method unspecified; geometry not stated.

Not entered: 4 V pre-emphasis switching time 100 us (on or off transition not stated; component notes); 2 pi in 70 um (projection); simulated LC director / mode profiles (Figs. 2-3, no numbers); AC frequency window 30 kHz-1 MHz (operating condition, in notes).

## jiang2018c (cascaded apodized Bragg grating delay lines, PTL 2018)

Rows: slow-light delay lines 2 x 1.8 mm, 2 x 3.6 mm, 1 x 3.6 mm (`waveguide_platform.slow_light`); stopband (transmission) rows 1 x, 2 x, 4 x 3.6 mm (`reflector.bragg`); lensed-fiber chip facet (`fiber_chip_coupler.edge`).

Judgment calls:
- (a) One device in two classes (group index as a slow-light waveguide, stopband extinction as a Bragg reflector): one row per class with a plain-words cross-note. The 4 x 3.6 mm line has only a reflector row (no ng result); the 1.8 mm x 4 line has no row (its ng could not be extracted at 1549-1552 nm and its Fig. 5 curve overlaps the others).
- (b) Group index 12.2 at 1549 nm `author_estimate`, not `measured`: the MZI method yields the group-index difference to a reference-arm grating (pitch 288 nm) whose ng of about 5 the paper takes "based on our previous measurement" (p.3); the absolute ng rests on that input. If the auditor reads the reference ng as not entering the extraction, change to `measured`.
- (c) Fig. 5 reads for 3.6 mm x 2 (ng about 8.6 at 1550.4 nm) and 3.6 mm x 1 (about 8.0 at 1550.0 nm), taken from the embedded figure pixels calibrated on the gridlines (the 1.8 mm x 2 curve top reads 12.2 at 1549.0 nm, matching the printed value), +/- 0.1 ng / 0.1 nm; basis `author_estimate` for the same reason as (b).
- (d) Design values (Bragg wavelength 1530 nm, reflection bandwidth about 35 nm, both `simulated`: coupled-mode estimate verified by 3D FDTD; effective index 2.55 `author_estimate`) entered once, on the single-segment reflector row. The printed n_eff 2.55 does not reproduce 1530 nm with the 292 nm pitch (2 x 292 x 2.55 = 1489 nm): kept with a note.
- (e) Extinction "over 25 dB for all three devices" entered on each of the three reflector rows.
- (f) Facet loss "about 10 dB/facet" -> facet row, per_facet, `author_estimate` (origin not stated), band c_band inferred from the C-band test laser.
- (g) Footprint 4 x 0.03 mm2 -> 120000 um2 `derived`. Corrugation W 800 / w 400 nm entered as two width_nm rows; the full W - w difference is not halved into sidewall_corrugation_depth_nm.

Not entered:
- Delay per length 41 ps/mm, total delays about 148 ps (3.6 mm) and 292 ps (7.2 mm, estimated with the 1.8 mm x 2 ng): group_delay_ps is not allowed for `waveguide_platform` (registry gap below).
- Band edges about 1549 nm (single segment) and 1547.5 nm (cascaded), 1548 nm (Fig. 4(a)): no band-edge parameter (notes).
- Index modulation delta n_eff 0.058 (relative 0.023) and apodization parameters alpha 0.35 / n 8: no parameter for these classes (core_material / conditions).
- Duty-cycle sensitivity (0.5 -> 0.499 shifts the band edge by 1.5 nm, simulated): no matching parameter.
- Bend loss statement for R = 1 um: cited (ref. [9]).

## celo2016 (undercut thermo-optic phase shifters, OIC 2016)

Rows: thermo-optic phase shifter with undercut and without undercut (same 100 x 10 um TiN heater, triple-folded 220 x 500 nm Si waveguide, MZI test cells).

Judgment calls:
- (a) Fab `org_cmc_microsystems`: acknowledgment thanks CMC Microsystems for "manufacturability assessment, and assistance with device fabrication" (p.2), treated as an MPW-access / fabrication-support org (CMC precedent). The foundry is not named; process_name empty. Borderline: drop to notes if the auditor reads it as staff-style help.
- (b) P_pi measured 0.5 / 10 mW and modelled 0.43 / 10 mW, band `unspecified` (no wavelength anywhere in the paper).
- (c) Modelled 10-90 % switching times 70 us / 1.34 ms entered as rise_time_us `simulated` with "rise and fall not given separately" in the condition (the text gives one switching time; Fig. 2(e) marks both edges).
- (d) Measured switching traces (Fig. 3) carry no time labels: not read (the paper only says they are close to the model).

Not entered:
- Over-drive limits (Table I): reversible up to 31.5 mW (undercut) / 350 mW (no undercut); catastrophic failure 120 +/- 5 mW (undercut) / > 800 mW instrument limit (no undercut); no registry parameter (gap below); in component notes.
- Fig. 4 heater resistance vs drive power (no labelled values; the low-resolution plot does not fix the starting resistance of each device).
- 88-cell oven cycling (no failures), modelled 13.3 K for pi and 1500 C glow temperature: notes only.
- 23x power reduction (ratio of the entered values); Michelson 50 uW P_pi (cited, ref. [7]).

## Missing orgs

- "Center for Materials, Devices, and Integrated Systems (cMDIS) at Rensselaer Polytechnic Institute", jiang2018c p.4 Acknowledgment ("for their support"): facility candidate (generic support wording; parent `org_rensselaer_polytechnic_institute` is registered). Not entered.

## Registry gaps

- `group_delay_ps` for `waveguide_platform` (slow_light): jiang2018c 292 ps (7.2 mm line, p.3 Sec. III-B / IV) and 148 ps (3.6 mm line, p.3). Proposed: allow group_delay_ps for waveguide_platform.slow_light (group delay of a non-resonant slow-light section at the stated wavelength); related candidate delay_ps_per_mm (41 ps/mm, p.2).
- Band-edge wavelength of a Bragg stopband / slow-light section: jiang2018c 1549 / 1547.5 nm (p.2 Sec. III-A), 1548 nm (p.2-3). Proposed `band_edge_wavelength_nm` (reflector, waveguide_platform): wavelength of the stopband edge in transmission, which edge in condition.
- Over-drive power limits of a thermo-optic actuator: celo2016 reversible limit 31.5 / 350 mW, catastrophic failure 120 +/- 5 / > 800 mW (p.2 Table I). Proposed `overdrive_reversible_power_mw` and `failure_power_mw` (phase_shifter): highest heater power with reversible resistance change, and power at catastrophic failure, test duration in condition.
- `slot_width_nm` for `phase_shifter`: xing2015a slot about 150 nm (p.1 Sec. II). Proposed: add phase_shifter to the slot_width_nm classes.
