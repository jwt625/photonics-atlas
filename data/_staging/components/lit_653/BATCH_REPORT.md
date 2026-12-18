# lit_653 batch report (2026-12-18)

| paper | components | metrics |
|---|---|---|
| chang2010 | 0 | 0 |
| immonen2005 | 3 | 14 |
| buckley2018 | 6 | 23 |
| yuan2022a | 1 | 8 |
| total | 10 | 45 |

Page-1 titles match the source rows (chang2010 IEEE Commun. Mag. FEC paper, immonen2005 TEPM polymer waveguides with micromirrors, buckley2018 PTL 1280 nm DFB WDM source, yuan2022a PTL Si-Ge APD OSNR). No correction / erratum, no garbled text layer. No modulator rows, so no attributes file. `merge_component_staging.py --dry-run`: +10 components, +45 metrics, 0 errors (the 5 warnings printed belong to merged rows of other papers).

## chang2010 (0 rows)

Forward error correction for 100G transport (code families, net coding gain, BER vs SNR, LDPC / RS concatenation). No photonic component and no device measurement; every number is a coding gain or a BER. Nothing in scope.

## immonen2005

Rows: SU-8 / L6100 multimode channel waveguide on FR4 (propagation loss, indices, roughness, core size); MMF butt coupling at the polished / sawn end facets (cut-back intercept); uncoated 45 deg TIR micromirror (`micro_optics.vertical_taper`, as merged ishii2003 and aalto2019 mirrors).

Judgment calls:
- (a) Mirror loss 1.82-2.28 dB (Table I per-channel range; text rounds to 1.8-2.3 dB) `derived`, scope `per_component`, method `reference_structure`: the paper subtracts 0.60 dB/cm x 6.5 cm and the 3.17 dB reference coupling loss from its own insertion losses, under its stated assumption that facet and core-top losses are about equal. Could be argued `author_estimate` because of that assumption; the arithmetic is on own measurements, so `derived` (aalto2019 mirror precedent).
- (b) Fig. 10 (p.6) and Fig. 11 (p.7) renders show the same plot (identical fit equations 0.636x + 5.654, 0.6001x + 5.0929, 0.5447x + 4.6777 and the same sample A / B / C legend), although Fig. 11 is captioned as mirror channels #8, #9, #11. Printed values (0.60 and 0.64 dB/cm) are entered; the duplication is in the notes.
- (c) The 3.17 dB coupling loss is printed as measured by cut-back, but the Fig. 10 intercepts are 4.68-5.65 dB; entered as printed (`fiber_to_fiber`, propagation excluded) with the mismatch in the note.
- (d) Core height: Table I and the Fig. 3-5 captions print 85 um; the p.6 text prints h = 65 um for the 10 cm mirror test guides. 85 um entered (Table I is where the loss values come from), conflict in notes.
- (e) Mirror slope angle 36-45 deg entered as `sidewall_angle_deg` (measured, SEM, Fig. 7) with a note that it is the mirror facet; the paper's angle reference is only the nominal 45 deg mirror.
- (f) 0.60 +/- 0.03 dB/cm entered as `mean` without n_samples (five channels on each of three boards; the paper does not say whether the mean is over 15 channels or 3 board fits); +/- in notes.
- (g) Fab empty: first-person "we used direct core patterning" but authors at three orgs (Asperation Oy / Aspocomp Perlos Company, VTT Electronics, Helsinki University of Technology); acknowledgment thanks HUT staff for experimental assistance (not named as fabrication) and VTT staff for optical measurements. No facility.

Not entered: 1x2 / 1x8 splitters, crossings and S-bends (fabricated, no data); Si-substrate test batch slope 26 deg (Fig. 8, no performance metric); mirror roughness "less than 100 nm" (statistic not rms); NA 0.21 (computed from the indices, no parameter); FR4 roughness 2-5 um and CTE values (substrate / material data); 0.05 dB/cm acrylate and the 50 nm roughness -> 0.1 dB/cm figure (cited, refs. not this work); warpage FEM (cited [23]).

Missing orgs (affiliation only, no fab / facility role): "Asperation Oy, Aspocomp Perlos Company" and "Helsinki University of Technology" (p.1) are not in the registry; VTT maps to org_vtt_technical_research_centre_of_finland.

## buckley2018

Rows: single high-power DFB with HR back facet (Fig. 2); eight-channel AR / AR DFB array (Fig. 3, spacing); 10 x 10 SiN star coupler PLC; 10 x 10 SiN AWGR; laser-array-to-PLC butt coupling; PLC-to-fiber-array butt coupling.

Judgment calls:
- (a) Two laser rows: the Fig. 2 device is "one particular laser implementation" with an HR back facet; the array lasers are AR / AR (different design, D32 sibling rule).
- (b) Platform empty on both laser rows: InGaAsP MQW active region stated, substrate never named (strict reading of the platform-not-stated rule; InP would be the obvious inference). Coordinator may set `inp`.
- (c) Array 34 % WPE `author_estimate` (printed as the value "assuming symmetric emission from both AR coated facets"); > 17 % single-facet `measured`.
- (d) Array total > 700 mW at 4 A entered as `output_power_mw` on the array row with "total of all eight lasers" in condition.
- (e) Thresholds (about 45 mA HR device, about 150 mA array laser) and the HR-device lasing wavelength range 1286.5-1287.8 nm (100-500 mA) read off Fig. 2 / Fig. 3 (`extracted_from_figure`).
- (f) Star coupler 19.6-23.4 dB as `insertion_loss_db` `device_total` (includes the ideal 10 dB split and both facet couplings). The text does not say whether the input was the tapered fiber of the Fig. 4 (bottom) measurement or the butt-coupled laser; note on the row. Band `o_band` inferred.
- (g) Star coupler ~3 dB spread `il_nonuniformity_db` `simulated` (FDTD, Fig. 4 top, outermost ports excluded). The measured Fig. 4 (bottom) table is relative (normalized), not entered.
- (h) AWGR: measured chip transmission (Fig. 6 right) read as 5.8-10.3 % peak -> 9.9-12.4 dB `fiber_to_fiber` incl. tapered fibers (`extracted_from_figure`); simulated 49-75 % -> 1.2-3.1 dB `per_component` (`simulated`). The authors' attribution of ~8.5 dB to the tapered fibers is a note only (it rests on the simulation as reference; no per-facet value derived).
- (i) Assembly loss breakdown (p.4): laser-to-PLC ~4 dB (`chip_chip_coupler.butt`, `per_interface`) and PLC-to-fiber-array ~4 dB (`fiber_chip_coupler.edge`, `per_facet`), both `measured` / `loss_breakdown` from "Loss measurements show...". The 2.6 dB / 2 dB / 4.6 dB AWGR misalignment terms are notes on the AWGR row (no parameter for detuning-induced loss).
- (j) Fab empty on all rows: "has been developed", "we designed", and "designed and fabricated in our PLC platform" (passive, "our platform") name no org; authors at Freedom Photonics (org_freedom_photonics exists) and Columbia University.

Not entered: kappa L ~1 (design rule, no cavity length printed); 2 mm x 1.2 mm die size (cavity length not stated separately; in notes); star-coupler 12-16 dB projection; thermal misalignment ~100 nm estimate; 20 GHz spacing "deviation" (definition not stated; in note); AWGR channel spacing (not printed; Fig. 6 overlapping traces too ambiguous to read a spacing); hybrid-source 14 % / 18 mW (cited [6]); SMSR (Fig. 2 bottom shows no side modes above the OSA floor, no value printed).

## yuan2022a

Rows: one Si-Ge waveguide APD (`photodetector.apd`).

Judgment calls:
- (a) The APD's design is referred to the authors' earlier paper (ref. [12], merged as lit:huang2016b). Fig. 2(a) here is presented as this work's own measurement; it is not a reproduction of huang2016b (that paper prints a -2 V unity-gain point, this one ~-3.5 V). Values kept. Coordinator may check whether this is one of the huang2016b device rows (geometry not given here, so not cross-linked).
- (b) Table I is titled "fitted values" but mixes set inputs (ECP, ER, RIN, filter widths) and device parameters. Device entries (gain 14.5 at -10 V, responsivity 0.75 A/W at unity gain, k = 0.02, bandwidth 20 GHz at bias) entered `author_estimate` with "how obtained not stated". If the coordinator reads them as model-parameter extraction, `derived` would apply.
- (c) Highest gain "> 15" has no printed bias; bias_v -10 from where the Fig. 2(a) gain trace leaves the 15 axis (~-10 V). Breakdown ~-10 V `measured` (criterion not stated).
- (d) Dark current ~20 nA at the unity-gain point (-3.5 V) read off the log axis of Fig. 2(a) (15-30 nA band).
- (e) Responsivity ref_plane `on_chip`: the model applies R to the power after the grating coupler (p.2).
- (f) data_rate 32 Gb/s NRZ `measured` with the BER level (~3e-12 at -11.8 dBm, OSNR 47-50 dB) read off Fig. 3(b).
- (g) Platform empty: SOI never stated (Si-Ge waveguide APD with grating coupler only). Fab empty: no fabrication statement (all authors at Hewlett Packard Labs).

Not entered: ~25 GHz low-gain bandwidth and ~290 GHz GBP (the text takes them from ref. [14]); gain-normalized dark current 4.8e-6 A (Table I; no parameter, raw dark current not printed); OSNR threshold ~36 dB, optimal gains ~14.5 (32 Gb/s) and ~18 (25 Gb/s), ECP fit a = 2.43 / b = 3.5 (link-level or model results); grating coupler (no value).

## Registry gaps

None blocking. Possible: a mirror-angle parameter for out-of-plane micromirrors (immonen2005 36-45 deg entered under `sidewall_angle_deg`; proposed `mirror_angle_deg`: angle of a beam-turning mirror facet to the substrate plane, design or SEM).
