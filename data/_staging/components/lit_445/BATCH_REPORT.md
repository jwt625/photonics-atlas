# lit_445 batch report

Distilled 2026-12-04. Papers: lit:xie2022a, lit:zhang2017e, lit:debaes2003, lit:dumais2017a. Result: 11 component
rows, 56 metric rows. `merge_component_staging.py --dry-run`: +11 components, +56 metrics, 0 errors.

Page-1 titles and authors of all four cached texts match their source rows; none is a correction or erratum. All four
are the journal versions (no arXiv copies in this batch). Text layers were clean; figure values were read from the
page renders (dumais2017a Fig. 3, Fig. 4(a), Fig. 9; debaes2003 Table I).

## lit:xie2022a (Proc. IEEE 2022, review of data center interconnects)

Components: 0. Metric rows: 0.

Review of hyperscale data center interconnect networks (architectures, transponders, ROADMs, control plane). No
device of the authors is fabricated or characterized. Values not entered and why:
- p.4 Fig. 4, p.5 Fig. 6: Alibaba metro-DCI fiber length / link loss statistics and deployed capacity: network data,
  not a component.
- p.7 Sec. III-B: 100G PAM4 QSFP28 transponder (two 28.125 GBd PAM4 SiPh MZMs, 50 GHz spacing, 40 channels): cited
  Microsoft deployment (ref. [7]).
- p.8 Sec. III-C: 400ZR / 400ZR+ symbol rate, data rate and module power (59.84 GBd, 17.5 W; 60.10 GBd, 19 W), FEC
  parameters: standard / product figures, no characterized device; DSP power reduction cited (ref. [31]).
- p.8 Sec. III-C: 800ZR loss budget pieces (0-2 dB cabling, 5.5-6.5 dB AWG mux, 3-4 dB splitter) and Fig. 13: generic
  link-budget assumptions and a model, no specific device.
- p.9 Sec. III-E: highest commercial flex-grid WSS port count 32; WSS vs AWG insertion loss (qualitative): generic.
- p.13 Sec. V: hollow-core fiber 0.22 dB/km and 2000 km transmission (refs. [67], [68]); 14.2 Tb/s comb (ref. [60]):
  cited.
Missing orgs: none (no rows). Judgment call: review with no own device -> 0 rows (precedents shekhar2024,
winzer2018, moody2021 0-row reviews).

## lit:zhang2017e (IEEE Photonics Journal 2018, Si-GST hybrid waveguide)

Components: 1. Metric rows: 23.
- `si_gst_hybrid_wg` (`phase_shifter.phase_change`, `soi_rib`, test structure): delta_neff 0.167 a-GST -> c-GST
  (derived, Table 1 difference 0.259 - 0.0924) and 0.2 simulated; excess_prop_loss_db_per_cm for the four annealed
  states (500 / 500 / 27700 / 37200 dB/cm from 0.05 / 0.05 / 2.77 / 3.72 dB/um, derived) and simulated 130 / 40380;
  simulated effective index (2.6328 / 2.8324), GST confinement (3.9 / 6 %), 5 um section insertion loss by LSBR
  (0.09 / 20.5 dB) and FDTD (0.17 / 24.1 dB); MZI fringe extinction > 25 dB (a-GST) / ~5 dB (c-GST); geometry
  (500 nm width, 220 nm core, 90 nm slab, 2 um BOX, L_GST 0.3-7 um).

Values not entered and why:
- GST complex refractive index by VASE ellipsometry (a-GST 3.9027 + 0.0055i, c-GST 6.0769 + 0.9040i at 1.55 um, p.3
  Fig. 1): `refractive_index` is not allowed for phase_shifter (registry gap below).
- Table 1 per-state changes relative to the bare Si waveguide (Delta n_eff 0.0924 / 0.0846 / 0.244 / 0.259, k_eff,
  Delta lambda / L_GST): reference is a waveguide without GST, not a state of the device; only the printed state-1 to
  state-4 difference (0.167) is entered. An intermediate-state difference (0.244 - 0.0924) is not printed: not computed.
- Simulated extinction 4.025 dB/um between states (p.4): no per-length extinction key.
- Si confinement (74.4 / 69.7 %): in notes of the GST confinement rows only.
- "1 um hybrid waveguide excess loss only 0.05 dB" (p.10): restates the per-um value.
- GST film thickness 20 nm: no GST-layer thickness key for phase_shifter (`layer2_thickness_nm` excludes the class);
  in core_material.
- Grating couplers (linearly chirped, 70 nm etch, p.6): no values.

Missing fab / facility orgs: none. Fab empty: "The devices were fabricated on a silicon-on-insulator wafer" (p.6,
passive, no org); authors at three institutions. No acknowledgment of a facility (p.10 thanks one person only).

Judgment calls:
- Basis `derived` for the measured Delta n_eff and losses: Eq. (7) and Eq. (8) model extraction with stated assumption
  (Si loss negligible) plus a printed difference / unit conversion (shoaa2025 Eq. (3) precedent; fang2021 was
  author_estimate only because it used a simulated n_eff0, which Eq. (7) here does not).
- Wavelength 1550 nm entered as inferred for measured rows: spectra 1520-1580 nm, extraction wavelength not printed.
- One row for the whole L_GST series (per-length quantities come from the fit across lengths); the 5 um device is
  the Fig. 5 MZI.

## lit:debaes2003 (IEEE JSTQE 2003, receiver-less optical clock injection)

Components: 2. Metric rows: 5.
- `mqw_totem_12um` (`photodetector.vertical`, `gaas`): rms jitter 6 ps (le) on the PRBS output eye, 850 nm, 160 uW
  per detector; absorber side 12 um.
- `mqw_totem_20um` (`photodetector.vertical`, `gaas`): rms jitter 4.4 ps (le) of the injected clock from on-chip
  samplers; 4.3-5.3 ps over 0-150 mV supply noise (Table I); absorber side 20 um.

Values not entered and why:
- TIA receiver jitter 11.0-18.9 ps (Table I): electronic receiver circuit, not a photonic component.
- 3.7 ps rms jitter of the direct optical pulse measurement (p.4): measurement set-up.
- Eq. (2) example (0.5 A/W, 15 fF diode, 30 fF load, 430 uW at 1 GHz, p.3): illustrative numbers, not measured.
- Sec. V / Appendix clock-tree model (power ratio, delay 1.7 ns -> 190 ps, 5.4 mW / 490 uW per detector, 7 nF /
  22.7 W): system model, no component.
- Optical power per detector (160 / 150 uW) and 80 MHz rate: kept in condition (no parameter for required optical
  power).

Missing fab / facility orgs: none entered. As printed: "the COOP-Peregrine-USC workshop and foundry run" (p.1 support
footnote) - a funding / foundry-run acknowledgment that most likely covers the 0.5 um UTSi CMOS chip, not the MQW
detectors; Peregrine is not in the registry (`organizations.csv` / `org_aliases.csv` checked). Not proposed as a fab
org for these detector rows.

Judgment calls:
- Rows kept in scope as chip-scale flip-chip detectors on CMOS (D411); class `photodetector.vertical`, platform `gaas`
  (jahed2022 / Th1G.4 precedents for GaAs surface-illuminated PDs).
- `timing_jitter_ps` with qualifier `le` because the paper presents both values as upper bounds of the detector-driven
  clock jitter; the 12 um row's 6 ps includes flip-flop and output-driver jitter (stated in condition). An auditor may
  prefer to drop the 12 um row (then it has no performance metric) - flagged.
- Table I assigned to the 20 um / 0.25 um CMOS chip: Sec. IV-C does not name the chip, but its 0 mV value equals the
  Sec. IV-B sampler result (4.4 ps) and Sec. IV-C continues that set-up.
- process_name left empty: the printed processes ("commercial 0.5 um Ultrathin Silicon-on-Sapphire (UTSi) CMOS",
  "standard 0.25 um CMOS") are the host electronics, not the detectors' process; kept in core_material / notes.
- 850 nm entered as inferred for the 20 um rows (same Ti:sapphire set-up, wavelength printed only in Sec. IV-A).

## lit:dumais2017a (JLT 2018, 32 x 32 SiPh switch with 900 monitor PDs, Huawei)

Components: 8. Metric rows: 28.
- `switch_32x32` (`switch_fabric.mzi_mesh`): 32 x 32; on-chip loss read off Fig. 4(a) at 1550 nm (path 32 ~13.5 dB,
  path 1 ~36 dB, `de_embedded`, extracted_from_figure); estimated total crosstalk 22 dB (author_estimate); mean
  second-order cell crosstalk 70 dB (derived); driving-circuit power < 20 W typical; die 12 x 12 mm.
- `to_mzi_cell` (`switch_fabric.mzi_mesh`, cell characterized in the mesh, D158): ER mean 35 dB (n = 226), typical
  32-35 dB, worst ~20 dB, manual calibration 35-40 dB; cell crosstalk > 25 dB at 3 tau after switching; 10-90 % rise
  70 us (no undercut) / 1400 us (undercut).
- `crossing_wide_pe` (`crossing.other`): 0.05 dB at 1550 nm; crosstalk 52 dB (histogram peak, typical).
- `crossing_mmi` (`crossing.mmi`): 0.13 dB at 1550 nm; crosstalk 35 dB (histogram peak, typical).
- `ge_tap_pd` (`photodetector.ge_waveguide`): dark current < 1 uA at nominal 0 V (all detectors of 4 dies); QE ~100 %
  (test block).
- `tap_dc` (`splitter.directional_coupler`): tap fraction 1-5 % (author_estimate, library test die).
- `trident_ec` (`fiber_chip_coupler.edge`): loopback fiber-to-fiber 5.5 dB best; < 6.5 dB 1530-1565 nm TE after
  permanent attachment (includes the FSC).
- `fsc` (`fiber_interface.fan_out`, `silica`): 0.9-1.1 dB per pass (author_estimate, origin not stated); pitch 127 ->
  20 um; 68 channels.

Values not entered and why:
- Calibration time (< 10 min, 0.4 s per cell), recalibration stability after six months, minimum detectable power
  ~2 nW, 1:40 current shunt, A/D read every 100 us: no parameter / system level.
- Calculated 1.1 dB total for 13 taps per path, and "< 0.05 dB practical" (p.1): a sum over 13 taps and a projection.
- Forecast < 1 W on-die power with thermal undercut (p.6): projection.
- Thermal crosstalk ~1 dB change of a typical cell's contrast (p.3): no parameter.
- Fig. 4(a) path 16 (~18.5 dB at 1550 nm): intermediate path, not one of the stated extremes; Fig. 9 spectrum points
  beyond the printed bound.
- Ge area 20 um x 55 um: orientation relative to the waveguide not stated, so no absorber length / width; in
  core_material.
- Fig. 7 crossing layouts: scale bars only, no labelled dimensions.
- Nanotaper edge coupler: "slightly" worse than trident, no value; edge-coupler design and comparison credited to the
  authors' earlier paper (ref. [15]).
- "System crosstalk requirement 18 dB per cell" and "-30 dB total for negligible penalty": cited (refs. [8], [11]).

Missing fab / facility orgs: none entered. Fab empty on all rows: "It is fabricated from 220-nm thick SOI" (p.2),
passive with no org; all authors at Huawei Technologies Canada and the Huawei All Optics Laboratory,
which alone does not place fabrication. Packaging on "a commercial wire-bonding and SMT line" (p.5), no org named. FSC
maker not stated.

Judgment calls:
- One switch-cell row for dies with and without thermal undercut (same cell design; undercut is a post-process
  variant): the two rise times carry the variant in condition; which die the ER histograms come from is not stated.
  Alternative: two cell rows, with the ER rows then unassignable (D159).
- Crossing crosstalk 52 / 35 dB entered as `measured`, `statistic typical` (histogram peaks, D434), although the
  assignment of each peak to a crossing type is the authors' inference and the crosstalk is referenced to the aggressor
  output (both in condition). Alternative: `author_estimate`.
- Monitor PD subtype `ge_waveguide`: waveguide feed inferred from the directional-coupler tap arrangement (D80h asks
  for stated waveguide coupling; the paper says the signal "is sampled from the relevant waveguide with a directional
  coupler").
- QE ~100 % entered from "indistinguishable from complete absorption and unity quantum efficiency" (qualifier approx);
  an auditor may prefer not to enter a qualitative statement as a number.
- Matrix on-chip loss scope `de_embedded` (axis "On-chip loss", removal method not stated); values extracted from
  Fig. 4(a) with +/- 1 dB (path 32) and +/- 2 dB (path 1) reading uncertainty.
- Loopback values on the trident edge-coupler row with scope `fiber_to_fiber` including the FSC (doany2010 SU-8 / SiON
  SSC precedent); no per-interface value derived because the FSC loss is of unstated origin.
- Driving-circuit power < 20 W entered as `measured` (observed on assembled units; includes driver electronics, stated
  in condition).
- C band entered as inferred for ER, QE, FSC and best-case loopback rows (operation band of the packaged switch).

## Registry gaps

- `refractive_index` for `phase_shifter` (zhang2017e a-GST / c-GST complex index by VASE, p.3 Fig. 1, real part 3.9027
  / 6.0769 at 1550 nm). Proposed: allow `refractive_index` for phase_shifter (material index of the actuating film,
  measured, method in condition), with an `extinction_coefficient_k` companion key for the imaginary part.
- GST / PCM layer thickness for `phase_shifter` (zhang2017e 20 nm, p.3): allow `layer2_thickness_nm` for
  phase_shifter (thickness of the actuating film; material in condition).
- No new key proposed for debaes2003 required optical power per detector (160 / 150 uW): system-operating point.
