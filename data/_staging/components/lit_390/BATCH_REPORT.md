# lit_390 batch report

Date: 2026-12-02. Papers: lit:ye2021a, lit:han2018a, lit:liu2017b, lit:tai2004, lit:xu2008a. Page-1 titles match the
source rows (ye2021a is the arXiv v1 preprint of the Laser Photonics Rev. 2021 article; values from the preprint only).
No correction / erratum, no garbled text layer. Validation: `merge_component_staging.py data/_staging/components/lit_390
--dry-run` -> +14 components, +108 metrics, 0 errors (the two WARN lines refer to other batches).

| paper | components | metric rows |
|---|---|---|
| ye2021a | 4 | 23 |
| han2018a | 1 | 15 |
| liu2017b | 3 | 39 |
| tai2004 | 2 | 9 |
| xu2008a | 4 | 22 |
| total | 14 | 108 |

## ye2021a (Si3N4 low-repetition-rate soliton microresonators)

- Rows: `finger_b` (resonator.ring, adiabatic-bend racetrack, 20.48 GHz FSR), `snail_c` (resonator.ring, Archimedean
  spiral + adiabatic bends, 14.02 GHz), `comb_20ghz` and `comb_14ghz` (laser.comb; same physical devices, D396).
- Entered: FSR and D2 (fit, measured), beta2 (authors' conversion, derived), histogram-mode kappa0 (10-11 / 14-16 MHz)
  and Qi (19 / 13 million), representative kappa0 9.1 MHz, min adiabatic bend radius ~80 um, 740 x 1900 nm, footprint
  <= 1 mm2 / ~1 mm2, repetition rates 20.5 / 14.0 GHz, SSB phase noise -83 dBc/Hz at 2 kHz (quiet point, PDH lock).
- Not entered: resonator A (circular-arc benchmark): only an integrated-dispersion plot and a 320 um figure label, no
  performance value (geometry-only, not a row). -65 dBc/Hz "before" value (which detuning curve not stated; in notes).
  Shot-noise floor -119.5 dBc/Hz ("estimated", cited method ref. [16]; setup floor). Raman self-frequency shift ~11 nm
  (no parameter). Pump powers (224 / 282 mW on chip) are conditions; the 400 mW off-chip value implies a coupling loss
  that is not printed, not computed. Qi "consistent with ref. [31]" is a comparison only.
- Fab / facility: fab `org_chalmers_university_of_technology` + facility `org_myfab_chalmers` from p.9 "The Si3N4
  samples were fabricated at Myfab Chalmers" (D448; helgason2023 / ye2021 precedent).
- Judgment calls: kappa0 histogram values, the 9.1 MHz representative and Qi `author_estimate` (D403: how the
  under / over-coupled branch was assigned is not stated; ye2019 precedent of the same group). gvd / kappa0 rows carry
  `cl_band` inferred (scan range not printed; Fig. 2(d, f) axes about 1530-1630 nm). The snail resonator is classed
  `resonator.ring` because the paper calls all three designs racetrack-shaped (alternative: resonator.other).
  n_samples 5 = devices in the histogram, not resonances.

## han2018a (multimode 3-dB splitter, adiabatic coupler + Y-branch, simulation only)

- Row: `ac_ybranch_4mode` (splitter.adiabatic, row_kind design, soi_rib). No device fabricated.
- Entered (simulated): excess loss < 0.12 dB (1400-1565 nm) and < 0.06 dB (1550 nm), imbalance <= 0.38 dB,
  mode crosstalk > 18.5 dB, all four input modes TE0 / TE1 / TE2 / TM0. Design geometry from Table 1 (three widths,
  three gaps, LAC 750 um, LYb 50 um), S-bend radius > 523 um, 300 nm Si / 150 nm slab.
- Judgment calls: the paper's "IL" = -10 log((P1+P2)/Pin) is loss beyond the ideal split -> `excess_loss_db` (D43).
  PIMB is defined as 10 log(P1/P2), so "+/- 0.38 dB" is an imbalance (D401 not applicable) -> 0.38 `le`. Table 1 um
  values stored in nm are `derived` (D157). Class splitter.adiabatic (the Y-branch only separates the supermode halves;
  alternative splitter.other).
- Not entered: Fig. 10 fabrication tolerance ("very stable" for a 40 nm GAC deviation; no numeric criterion, and
  width_tolerance_nm covers lateral widths, not a gap); simulation material indices 3.476 / 1.444 (not a splitter
  parameter); curve readings of Figs. 4, 6, 9, 10.
- Orgs: none (no fabrication). Funding DARPA only.

## liu2017b (AlN-on-sapphire high-Q microrings)

- Rows: `ring_g700` (TE00 data, 0.7 um gap), `ring_g600` (TM00 data, 0.6 um gap) - two sibling rings per the Fig. 4
  caption; `facet_taper` (fiber_chip_coupler.edge, 4 um wide facet waveguide, lensed fiber). Platform `other`
  (AlN on sapphire not in the enum; 87 merged AlN rows use `other`).
- Entered per ring: FSR, FWHM linewidth, QL (measured), Qint and QC (derived: Qint = 2QL/(1 + sqrt(T0)), regime from
  the measured phase response, so D403 allows `derived`), propagation loss from Qint (derived, ring_extraction),
  ER > 20 dB, radius / width / thickness / pedestal / bus width / gap / cladding; TM10 Qint 1.3 million at 1552.634 nm;
  AFM film roughness 0.33 nm (once, on ring_g700). Facet row: 5.6 dB fiber-to-fiber (measured, "as low as"), 2.8 dB per
  facet (abstract; derived, loopback_half = 5.6 / 2), 2.2 dB per facet (simulated, Fig. 1(d)), 4 um facet width, 418 nm
  pedestal and 80 deg sidewall (SEM), lensed-fiber MFD 3.5 um (specification), AlN index ~2.1 (ellipsometer).
- Not entered: intracavity power buildup 473 / 327 (registry gap below); XRD rocking-curve widths and Raman E2 width
  (film metrology, no parameter); simulated QC curves (Fig. 1(a, b)); Fig. 5 gap-fill SEM (560 / 1080 nm test cuts, no
  performance); "3 times higher than ... 0.8 million" (cited, ref. [6]).
- Judgment calls: resonance wavelengths of the zoomed resonances (Fig. 4(c, d)) are not printed -> `c_band` inferred
  (Fig. 4(a, b) spans 1552-1558 nm). The 2.8 dB/facet abstract value treated as the halved 5.6 dB (`derived`,
  loopback_half; scope name means "half of a two-facet measurement" here, the chip is straight-through, not a loopback);
  an auditor may prefer `measured` under D167 (no arithmetic shown). QL `measured` (standard fit, D80a).
- Fab / facility: empty. Fabrication in passive voice; AlN "prepared" in "our experiment" with a "homemade" MOVPE
  system, but authors sit at two orgs (Tsinghua University; Institute of Semiconductors, CAS - "Research and Development
  Center for Semiconductor Lighting"), so the fabricating org is not stated (D80b). No facility named.

## tai2004 (Ta2O5 rib waveguide, n2 by SPM at 800 nm)

- Rows: `ta2o5_rib_wg` (waveguide_platform.straight, platform other), `input_facet` (fiber_chip_coupler.edge,
  objective end-fire; fan2021 Ta2O5 precedent).
- Entered: propagation loss 1.50 dB/cm (derived from alpha = 0.345 cm^-1; alpha is the power coefficient of
  Leff = (1 - exp(-alpha L))/alpha), Aeff 3.5 um2 (from the recorded mode profile, "estimated"), beta2 24.6 ps2/km
  (printed 246 fs2/cm, derived), width / etch depth / film / buffer / length; coupling loss 18 dB (measured, scope
  unspecified).
- Not entered: n2 = (7.23 +/- 0.36) x 10^-19 m2/W (registry gap below; gamma not printed and not computed);
  dispersion length 104 cm; SPM slope 0.083 nm/W; input pulse 160 fs / 11.7 nm (setup); silica n2 (cited).
- Judgment calls: alpha "measured by imaging of scattered light [12]" read as the authors' own value with a method
  citation (ref. [12] is a 1992 method paper), basis `derived` (unit conversion); the auditor may prefer
  `author_estimate` under D80i. Loss wavelength not stated -> 800 nm inferred (wavelength of the SPM analysis that uses
  it). The 18 dB coupling loss is used to obtain the in-waveguide peak power, so it is probably the input facet, but the
  paper does not say -> scope `unspecified`.
- Fab: empty ("was fabricated by sputtering", passive; authors at University of Southampton and Mesophotonics Ltd).

## xu2008a (Si microrings with 1.5 um radius)

- Rows: `ring_r1p5` (fabricated; one of five cascaded rings on a U-shaped bus), `ring_r1p5_bus450` (fabricated
  same-width-bus sibling, Q < 3000), `ring_r2p5` (fabricated scattering reference, Qi ~40,000), `racetrack_design`
  (design: R 1.5 um + 0.5 um straight, simulated Qi < 2000). Platform `soi_strip`.
- Entered for ring_r1p5: QL 9000 (measured; paper's "coupled Q"), FWHM 0.17 nm (`bw_fwhm_nm`, as printed), ER ~16 dB,
  Qi 18,000 (`author_estimate`, critical coupling assumed, D403), FSR 62.5 nm, ng 4.2 (derived from FSR), simulated Qi
  46,600 (FDTD, bending loss only), SEM geometry (440 nm ring width, 250 nm height, ~84 deg, ~290 nm bus, ~340 nm gap),
  R 1.5 um, BOX 3 um, PMMA ~2 um.
- Not entered: Fig. 1 simulated Qi / bending-loss curve vs radius and the derived 1.37 um minimum radius (design study,
  no component); simulated mode volume 1.0 um3 (absolute volume, registry stores (lambda/n)^3 only); 0.8 % power coupling
  / gap > 400 nm for the 250 nm FDTD bus (design requirement, not the fabricated junction; in notes); projected Qi
  ~21,500 (estimate); smallest feature ~300 nm (min_feature_nm not allowed for resonator); "agrees with similar devices
  [5]" (cited).
- Judgment calls: resonance wavelength of the Q / ER / FWHM rows read off the Fig. 4(c) axis (~1537.1 nm,
  `wavelength_inferred`). `bw_fwhm_nm` used instead of `linewidth_pm` to keep the printed nm value (no unit
  conversion). Q < 3000 of the same-width-bus rings kept as its own fabricated row (q_loaded, "Q's ... critically
  coupled"); number of devices not stated.
- Fab: `org_hewlett_packard_labs` ("We fabricated a network of compact micro-rings", p.7; all three authors at
  Hewlett-Packard Labs; D72 / D80b). Printed form "Hewlett-Packard Labs" (hyphenated) is not an alias yet (aliases hold
  "Hewlett-Packard Laboratories", "HP Labs"); alias candidate for the org round.

## Missing fab / facility orgs

None missing: Chalmers, Myfab Chalmers and Hewlett Packard Labs are in the registry. Alias candidate:
"Hewlett-Packard Labs" -> `org_hewlett_packard_labs` (lit:xu2008a p.1 header; fab role).

## Registry gaps (skipped value + locator + proposed definition)

1. `nonlinear_index_m2_per_w` (waveguide_platform, resonator): tai2004 n2 = (7.23 +/- 0.36) x 10^-19 m2/W at 800 nm,
   TE, from the SPM bandwidth slope (p.4, p.6). Proposed: "Kerr nonlinear refractive index n2 of the guiding material
   extracted from the source's own device measurement (SPM, FWM, threshold); method and wavelength in condition; cited
   / bulk literature values not entered". Distinct from `nonlinear_gamma_per_w_m` (needs Aeff).
2. `power_buildup` (resonator, dimensionless): liu2017b intracavity power enhancement 473 (TE00) / 327 (TM00) from
   Eq. (2) (p.8). Proposed: "on-resonance circulating-to-input power ratio Pcir / Pin as reported (formula in notes)".
3. Absolute mode volume (um3): xu2008a 1.0 um3 simulated (p.3); registry has only mode_volume_lambda_n3.
