# lit_393 batch report (2026-12-02)

Papers: lit:xu2014, lit:laere2009, lit:sibson2017, lit:xu2018c, lit:little2000. Totals: 9 components / 70 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_393 --dry-run` -> +9 components, +70 metrics,
0 errors (the two warnings it prints are on merged guo2024a / ni2025b rows, not this batch).
Page-1 title check: all five cached texts are the source rows' papers (no correction / erratum copies). No text layer
flagged garbled; laere2009 and little2000 lose symbols in the text layer (defocus values, theta, tau / s), all such values
were read from the page renders.

## lit:xu2014 (invited paper "Silicon Photonic Integration Platform - Have We Found the Sweet Spot?") - 0 components / 0 metrics

Invited review / discussion paper. Every device value is cited (rule 3): waveguide losses 2.4 / 0.59 / 0.7 / 0.12 / 2 /
0.026 dB/cm (refs. [61], [62], [36]), grating CE 37 % -> 78 % ([86]) and 1.5 / 1.9 dB ([35]), wafer / lithography
uniformity (Table I, refs. [35], [50]-[54], [62]), laser figures ([29], [94]-[96]), Q < 1e4 ([63]).
The authors' own content is platform-generic simulation with no designed or fabricated component:
- 2D FDTD grating directionality vs etch depth and Si thickness (Fig. 6, Fig. 7; p.8): best TE 0.84 at about 350 nm Si,
  best TM 0.71 at about 330 nm Si (10 deg SMF, MFD 10.4 um, groove fill factor about 0.4, oxide clad, no substrate).
- Directional-coupler gaps for kappa^2 about 5 % with a 4 um coupler (p.7 Sec. III-D): 110 nm (TE) / 400 nm (TM) at
  H = 260 nm, 140 nm (TE) at H = 220 nm.
- Table II resonance-wavelength 3-sigma scatter (estimates built on the cited Table I uniformity data), effective-index,
  sensitivity and single-mode-width curves (Figs. 2-5), carrier-depletion modulator FOM study (Figs. 9-13; modulator,
  rule 2), III-V / Si index matching, confinement and grating coupling factor curves (Figs. 14-16).
Not entered: none of these is a component (D780 / D818 / boes2023 "platform-generic" precedent). Coordinator question 1
below.
Fab / facility: none. No missing orgs.

## lit:laere2009 (focusing polarization-diversity 2-D grating couplers, SOI) - 5 components / 39 metrics

- `focusing_2dgc_f21p4_taper` and `focusing_2dgc_f21p4_aperture2p0` (fiber_chip_coupler.grating, soi): Design 2
  (theta 80 deg), f = 21.4 um. Printed fiber-to-fiber -12 dB (`measured`, fiber_to_fiber, includes 0.8 dB propagation),
  -5.6 dB per coupler and 27 % (`derived`, loopback_half, 0.8 dB propagation excluded) at the Fig. 4 peak near 1520 nm
  (inferred). The text states one value for both configurations ("perform equally well", curves coincide): entered on
  both rows with cross-notes.
- `focusing_2dgc_f11p9_taper`: f = 11.9 um, per coupler 6.1 dB `derived` (5.6 + printed 0.5 dB excess per coupler).
- `focusing_2dgc_f11p9_aperture0p8`: 6.47-6.6 dB per coupler `derived` (6.1 + printed 0.37-0.5 dB per coupler).
- `focusing_2dgc_pdl_circuit`: input + output focusing 2-D GCs with two orthogonal arms (Design 2, f = 21.4 um),
  fiber-to-fiber PDL 0.4 dB `measured`, statistic best, about 1528 nm (Fig. 8 minimum, inferred). Separate row because the
  text does not say whether the taper or the aperture configuration was used (D159).
- Geometry on each design row: 25 grating lines, 70 nm grating etch, 220 nm Si, 2 um BOX, 10 deg fiber, taper / transition
  length (21.4 / 11.9 um short taper = focal distance; 30 um adiabatic transition after the apertures), wire or aperture
  width (500 nm; 2.0 / 0.8 um apertures `derived` from um).
- Not entered: Design 1 (theta 90 deg) rows and the Design 2 waveguide-angle series (psi 0 / 2 / 3.1 deg, Fig. 7): only
  relative excess losses printed (1 / 7.5 dB, 2 / 5.5-7.5 dB per coupling interface), and the q_min = 20 series does not
  say taper or aperture (D159); defocus series (Fig. 5, excess loss vs -10 to +10 um defocus): relative values, no
  parameter; hole size 380 nm (printed in the Design 1 section only); 18 nm / 10 nm polarization wavelength shift (registry
  gap below); standard non-focusing 2-D GC 21 % / 6.7 dB and 0.66 dB PDL (ref. [7]), splitter / rotator PDL about 1.0 dB
  ([4], [5]), misalignment tolerances ([7]) (rule 3); 2.4 dB/cm wire loss (printed as a setup term without method or
  structure; used only as the excluded 0.8 dB term).
- Fab / facility: fab empty. Acknowledgment "EU-IST ePIXnet network of excellence for the fabrication of the samples
  through the silicon photonics platform" (p.6 Acknowledgment) names a fabrication route not in the registry. It is not
  `org_epixnet_nanostructuring_platform_for_photonic_integration` (a different ePIXnet platform, lit:laere2007a) and the
  paper does not print "ePIXfab". `process_name` set to "ePIXnet silicon photonics platform (193 nm deep-UV lithography,
  ICP-RIE, 70 / 220 nm etch)" (p.2 Sec. III, p.6).

## lit:sibson2017 (silicon photonics QKD transmitters) - 2 components / 4 metrics

- `topm_doped_slab` (phase_shifter.thermo_optic, soi): p++ doped-slab heater, 150 um; ~6.14 kOhm -> 6140 ohm
  (`derived`, approx); P_pi 46.9 mW `derived` approx = (24 V)^2 / (2 x 6.14 kOhm) from the printed 2 pi voltage ~24 V, ohmic
  resistance and phase proportional to V^2; heater length 150 um. 1550 nm inferred (external 1550 nm laser).
- `fiber_chip_coupling` (fiber_chip_coupler.other, coupler type not stated): "fiber-to-chip coupling loss (currently
  ~-4.5 dB)" as insertion_loss_db 4.5 approx, per_coupler, `author_estimate` (origin not stated), 1550 nm inferred.
- Fab org_imec on both rows ("The authors thank IMEC for the fabrication of the integrated photonic silicon devices",
  p.5 Acknowledgment). `process_name` "standard doping processes (imec iSiPP25G cited, ref. 20)" (Fig. 2 caption).
- Not entered: carrier-depletion modulators (about 10 GHz bandwidth, 1.5 mm with about 5 dB loss at 0 V, phase saturating
  below pi over 8 V, pulse-modulation MZI extinction about 25 dB / 25-30 dB, on-chip MZI 5 dB loss, about 5 dB absorption
  per modulator): modulator metrics (rule 2), EO-atlas candidate (no EO row for 10.1364/optica.4.000172). TOPM bandwidth
  "~kHz" (no value). 1.5 ns / 600 ps delay lines (">3 dB" transmission gain from shortening: no length or group index to
  convert). SNSPDs (~40 % system efficiency, ~500 cps) and fiber receiver parts are setup equipment (rule 13). SiOxNy
  receiver from ref. [16] (fabricated by LioniX, own earlier work; no value printed here). QBER / key rates are system
  metrics. MMIs and the 2-D grating P2P converter: no values.
- Missing orgs: none (org_imec exists; LioniX is named only for the cited receiver, no row).

## lit:xu2018c (SWG MMI polarization beam splitter, SOI) - 1 component / 23 metrics

- `swg_mmi_pbs` (polarization.pbs, soi), fab `org_applied_nanotools` ("using single etch electron beam lithography at
  Applied Nanotools Inc.", p.3), process "Applied Nanotools single-etch electron beam lithography".
- Measured at 1550 nm: IL 1.9 dB (TE, bar) and 2.5 dB (TM, cross), per_component with the grating-coupler loss
  "calibrated out" (method unspecified); ER 22.8 dB (TE) / 20.3 dB (TM) as per_db; over 84 nm covering the C band ER
  > 14.5 dB (TE) and > 11.7 dB (TM) (band c_band, endpoints not printed) and extinction_bw_nm 84.
- Simulated (3D FDTD) at 1550 nm: IL 0.49 / 0.28 dB, ER 35.7 / 26.8 dB (statistic best, "as low / high as"); over
  1530-1625 nm IL < 1.15 / < 0.46 dB and ER > 20 dB for both.
- Geometry: SWG pitch 180 nm, duty cycle 0.5, P_MMI 515, MMI length 92.7 um (Table I), input SWG taper 20 um, 500 nm strip,
  220 nm Si, 2 um BOX, 2.2 um oxide cladding.
- Not entered: Wa 1.5 um / Ws 2.5 um (registry gap; in core_material), MMI width (not printed), output taper length (only
  P_out = 56), simulated FP FSR 4.5 nm / ng 2.93 and measured TM ripple FSR about 20 nm / ng 2.0 (test-structure cavity
  analyses), Table I other PBS rows (rule 3).
- Missing orgs: none.

## lit:little2000 (microring resonator arrays for VLSI photonics) - 1 component / 4 metrics

- `crossgrid_junction` (crossing.other): crossing junction of the 8 x 8 cross-grid glass microring array. Power
  scattering loss per junction 15 % (tau^2 = 0.85) -> 0.71 dB `derived`; scattering into one orthogonal waveguide 1.5 %
  (s^2 = 0.015) -> crosstalk_db 18.2 dB `derived`; FDTD about 1 % -> 0.044 dB `simulated` approx; bus spacing 250 um
  (pitch_um). Measured values carry 1500-1575 nm (Fig. 4 span, inferred).
- Platform empty: rings are "glass" (core 1.6532 / cladding 1.4508) but the bus-waveguide material is not stated (D422).
- Not entered: crosstalk below -30 dB "in other similar devices [6]" (rule 3); ring geometry (nominal 10 um radius,
  fitted 9.96 um, widths 1.0-1.7 um, height 1.5 um) has no ring performance value (rule 9); Fig. 4 spectra (linear,
  unlabelled power axis).
- Fab / facility: none ("has been fabricated for test purposes [10]", no org; Apollo Photonics thanked for mode-solver
  software only). No missing orgs.

## Judgment calls for the auditor

1. xu2014 0 rows: the grating directionality optima (TE 0.84 at ~350 nm Si, TM 0.71 at ~330 nm Si, 2D FDTD, Fig. 7 /
   p.8) are the paper's own simulated results and likely what the citing fiber_chip_coupler papers use, but they are
   design-space optima (no etch depth or period of a design). Recommendation: keep 0 rows; if the coordinator wants
   them, two `design` rows (fiber_chip_coupler.grating, soi, directionality_pct 84 / 71 `simulated`, 1550 nm, condition
   with the sweep assumptions, core_thickness_nm 350 / 330 approx `simulated`).
2. laere2009 f = 21.4 um: the -12 dB / 5.6 dB / 27 % values entered on both the taper and the aperture rows (text states
   both configurations perform equally, Fig. 4 curves coincide) rather than D159 omission.
3. laere2009 f = 11.9 um rows: absolute per-coupler losses built by adding the printed relative excess losses to the
   printed 5.6 dB (laere2007a 10.5 + 0.6 dB precedent); the aperture row chains two printed deltas.
4. laere2009 wavelengths: no wavelength is printed with any value; Fig. 4 / Fig. 8 peak or minimum wavelengths entered
   with `wavelength_inferred` (+/-5 nm / +/-2 nm readings in notes).
5. sibson2017 P_pi 46.9 mW: arithmetic on two "~" values from one sentence plus the fitted V^2 law (both values assumed to
   belong to the same 150 um TOPM); could be dropped if the auditor reads the 2 pi voltage as a different device.
6. sibson2017 coupler: type not stated -> `fiber_chip_coupler.other`; scope per_coupler from the singular
   "fiber-to-chip coupling loss" wording (unspecified would also be defensible).
7. little2000: values kept although the array is introduced with a citation of the authors' CLEO '99 postdeadline paper
   [10]: this letter is its journal extension and states the junction values itself (D408). Junction loss and crosstalk
   are `derived` (model-parameter extraction matched to measurements, D80a, plus % -> dB).
8. xu2018c ER stored as per_db (PBS output-port ratio, chee2012 / cheng2023 precedent), IL scope per_component with GC
   loss calibrated out (method not described -> unspecified).

## Registry gaps

- `pd_wavelength_shift_nm` on fiber_chip_coupler: laere2009 shift between maximum- and minimum-transmission
  polarization curves of the 2-D GC circuit, 18 nm (theta 80 deg) and 10 nm (theta 82 deg), p.5 Sec. IV-D, Fig. 10.
  Proposed: widen the existing parameter (definition: polarization-dependent shift of the coupling spectrum peak / curves
  between orthogonal input polarizations, positive nm, criterion in condition).
- `port_width_um` on polarization: xu2018c access-port width Wa 1.5 um (p.2 Sec. II) of the SWG MMI PBS. Proposed: allow
  the MMI-geometry parameters (`port_width_um`, `mmi_width_um`, `mmi_length_um`) for polarization (MMI-based PBS).
  Port centre-to-centre separation Ws 2.5 um has no parameter (port_separation_um was rejected in D49).
- Focal distance of a focusing grating coupler (laere2009 21.4 / 11.9 um, p.3 Sec. IV-A): `focal_length_um` explicitly
  excludes it; noted in labels only. No proposal unless more rows appear.
