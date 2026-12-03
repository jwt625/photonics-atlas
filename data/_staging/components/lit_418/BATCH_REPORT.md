# lit_418 batch report

Distilled 2026-12-02. Papers: lit:carroll2013, lit:arafin2017, lit:maegami2015, lit:pavarelli2015, lit:wang2005,
lit:vermeulen2012.
Totals: 20 components, 115 metric rows. `merge_component_staging.py data/_staging/components/lit_418 --dry-run`:
0 errors (the 3 warnings it prints are for rows of earlier batches, not this one).
Every cached text matches its source row (page-1 title checked). No paper has `garbled_text_layer`. Symbols lost in
the wang2005 and vermeulen2012 text layers (Lambda, f, theta, Fc, lambda; Fig. 4 axis) were read from the page
renders. None of the papers already had component rows.

## lit:carroll2013 (Optics Express 2013, simulation only)

2 components, 25 metrics, both `row_kind design`, platform `soi`, fab empty (no fabrication):
- `cmp_lit_carroll2013_pdc_e120_opt`: the 3D-FDTD optimum 2D polarization-diversity GC (E 120 / R 185 / P 635 nm).
  48 % / 3.2 dB (polarization-averaged CET at 1550 nm); CET range 45-51 % over the polarization sweep; PDL 0.6 dB;
  1-dB bandwidth 40 nm (phi 75 deg); centre wavelength 1548-1552 nm over phi; arm-to-arm extinction 19 dB
  (`crosstalk_db`); geometry (etch, hole diameter 370 nm from R 185 nm, pitch, 220 nm Si, 2.0 um BOX, 0.75 um TOX,
  11 x 11 um array, 15 deg incidence, 10 um arm waveguides).
- `cmp_lit_carroll2013_pdc_e70`: best 70 nm etch design (R 215 / P 616 nm). 37 % / 4.3 dB, plus geometry.

Not entered:
- Coupled-mode TE/TM extinction of -24 / -25 dB (p.11): `per_db` is not allowed for fiber_chip_coupler (registry gap).
- Etch / radius / pitch sensitivities (p.8): no parameter for etch depth or pitch.
- Propagation offset of 3.3 deg and the 7 um 1/e2 mode width (p.10): no parameter.
- The p.5 re-simulation of the ref. [11] coupler: this is another paper's device (21.5 %, 1488 nm, 70 nm FWHM).
- Figure-only etch / radius series (Figs. 2-4).
- Cited measured values of refs. [11], [12], [14]-[16].

No fab / facility statements. No missing orgs.

## lit:arafin2017 (IEEE JSTQE 2018, invited review)

0 components. This is a review of InP PICs. Every quantitative device value either comes from a vendor figure or is
attributed to the authors' or others' earlier papers. The value sentences and figure captions say so ("Courtesy:
Lumentum / Infinera / Freedom Photonics", "Reproduced with permission from [40], [43], [45], [49], [52], [56], [58],
[63]"):
- Lumentum: SG-DBR > 50 mW, < 70 kHz linewidth, > 50 dB SMSR (refs. [33], [34]).
- Freedom Photonics: 50 nm tuning, SMSR 50 dB (ref. [36]).
- Filters: NF about 4 dB, SFDR about 115 dB-Hz^2/3, SOA saturation about 19 dBm (ref. [40]).
- Ring integrator: Q 31e6 (ref. [43]).
- OAWG AWG: 6 GHz channel bandwidth, 15.1 dB crosstalk, HR/AR mirror 86 % / 6 % (ref. [45]).
- SWEEPER: 6 / 12 deg steering (ref. [49]).
- Wavelength locker: 150 kHz (ref. [52]).
- Hybrid laser: 90 C, SMSR >= 30 dB (refs. [54]-[57]).
- Costas receiver: 90-deg hybrid +/-2 %, PD 30 GHz / 18 mA (ref. [58]).
- Synthesizer: 15.2 GHz offset locking, 5.72 nm switching (refs. [63], [64]).

The Fig. 13 LiDAR transceiver PIC is a concept "being explored" and has no values. Nothing is entered (rule 3,
D259 / D408; wooten2000 / D781 and quack2023 / D858 precedents).

## lit:maegami2015 (Optics Express 2015)

8 components, 32 metrics. All are fabricated.

Fab: org_national_institute_of_advanced_industrial_science_and_technology. The paper says "We fabricated SSCs with and
without the SiO2 spacer" (p.5) and all authors are at AIST.

Facility: org_nano_processing_facility. The acknowledgment says "Some of this work was conducted at the AIST
Nano-Processing Facility" (p.9); the name is a registry alias.

- `ssc_spacer` (fiber_chip_coupler.edge, sion): 1.45 dB TE / 1.50 dB TM per facet at 1550 nm. Scope is `loopback_half`
  with method cutback: the y-intercept minus four bend losses, as in tsuchizawa2005. Basis is `measured` with
  "estimated" quoted. The row also has the 2.0 um lensed-fiber spot (`specification`), the SiON core 1.2 x 1.2 um,
  SiON n 1.62 (`author_estimate`, origin not stated), the Si tip < 50 nm (FIB-TEM), the ~180 um taper, the 421 nm
  upper base width and 72 deg sidewall (TEM), 220 nm Si, 3 um BOX and 1.5 um cladding.
- `ssc_conventional` (no spacer): 1.48 dB TE / 1.50 dB TM per facet, plus the overlay size.
- `knife_taper_transition` (waveguide_platform.transition, platform `other`, Si to SiON): mode-conversion loss 0.20 dB
  TE / 0.19 dB TM. Method cutback over the number of SSCs; basis `measured` ("estimated"). The row also has the
  0.01 dB TE-TM difference (`pdl_db`, `derived`) and the 280 nm spacer (`gap_nm`).
- `sion_facet` (test structure): fiber-to-SiON 1.21 dB TE / 1.30 dB TM per facet, from Table 1 (cutback on SiON-only
  waveguides).
- `sion_wg`: about 5 dB/cm for both polarizations.
- `si_wire_spacer`: 2.95 dB/cm TE / 1.57 dB/cm TM.
- `si_wire_sion_covered`: 4.73 dB/cm TE / 6.69 dB/cm TM, and the 7 dB PDL at 1510 nm (fiber-to-fiber with two
  conventional SSCs).
- `si_bend_r50`: 0.03 dB TE / 0.02 dB TM per 90 deg bend. Basis `author_estimate`: the paper does not say how the
  value was obtained. The row also has R 50 um.

Not entered:
- Table 1 totals < 1.48 / < 1.55 dB: sums of the breakdown.
- SiON / Si 70 um section losses < 0.04 / < 0.03 dB: derived from the dB/cm values.
- SiON overlay edge < 0.01 dB per boundary: in the notes.
- Fig. 2 simulated > 98 % conversion regions: plotted only.
- 0.75 dB/cm N-H estimate for a hypothetical unremoved SiON layer.
- Standard inverted-taper (150 nm tip) simulation: no printed value, so no row.

## lit:pavarelli2015 (JLT 2015, invited paper)

2 components, 3 metrics (fiber_interface.other, test structures): `fiberflip_vertical` and `fiberflip_planar`.
- Passive vision-based ("fiber-flip") fiber attach to a Si GC, compared with an active-alignment reference over
  20 attempts at 1550 nm (SLD).
- Each design has `misalignment_excess_loss_db` < 1 dB, `measured`, from the Fig. 6 / Fig. 7 captions.
- The vertical design also has < 0.71 dB (`derived`) from "better than 85 %".

Not entered:
- "Up to 95 %" peak and "better than 95 %" after fine adjustment: stated for both designs at once.
- 10 min cycle time: no parameter.
- Generic GC tolerance of about 1 dB over +/-2.5 um (p.1): a class statement with no device.
- Hybrid SOA: about 10 dB fiber-to-fiber gain, attributed to ref. [4] (rule 3 / D259). Its 5 dB gain drop per 20 C
  is on the ref. [4] device and has no parameter (D250).
- Out of scope: Cu-pillar 10 fF / 10 pH, TIA return loss and eye diagram, thermal rise.

Fab: empty. The attach tests are written in the passive voice ("tests were performed") and no org is named for them
(D80b). Platform: empty (D422). The planar 40 deg polished-fiber process is the authors' earlier ref. [3] (noted).
No missing orgs.

## lit:wang2005 (IEEE PTL 2005, simulation only)

2 components, 22 metrics. Both are `design` rows: `esgc_uniform` and `esgc_nonuniform` (2D FDTD, TE, 1.55 um,
platform `soi`, fab empty).
- Uniform design:
  - CE 69.8 %, and 1.56 dB computed from it (`simulated`, D83f).
  - TM about 20 dB.
  - Period 649.5 nm: `derived` from 0.6495 um.
  - Fill factor 0.672: `derived`, because the paper's f = 0.328 is the groove fraction (D253).
  - 10 periods, grating length < 7 um.
  - Full 240 nm etch of a 240 nm Si core; vertical incidence.
  - Groove-width tolerance +/-18 nm (CE drops to 62.2 % at the edge).
  - Lateral fiber misalignment +/-0.7 um gives 0.41 dB, computed from CE >= 63.5 %.
  - Effective indices 2.3972 (leaky mode of the grating region) and 2.834 (output waveguide).
- Non-uniform design: CE 75.8 % (1.20 dB), TM about 20 dB, period 657.3 nm, 10 periods, 240 nm core, full etch,
  vertical incidence.

Not entered:
- Slant angles 59.71 / 60.35 deg and fiber offsets Fc 4.28 / 3.9 um: registry gaps.
- Slant-angle tolerance (CE > 63.1 % over +/-3 deg).
- RCWA minimum-reflection angle 61.5 deg.
- Per-period fill factors of Fig. 5(b): plotted only.
- Ref. [1] SLGC values: cited.

## lit:vermeulen2012 (IEEE PTL 2012)

6 components, 33 metrics. All are fabricated, platform `soi`.

Fab: empty. The fabrication sentence is "done in a CMOS pilot line with 193 nm DUV lithography" and names no org;
the authors are at Ghent University-IMEC and IMEC.

process_name: "CMOS pilot line, 193 nm DUV lithography, 4 etch-step process on 200 mm SOI" (printed flow without a
named foundry, D536).

- Rotators `rotator_l5`, `rotator_l6`, `rotator_l7` (polarization.psr, D404; one row per length, rule 9):
  - TE to TM insertion loss 1.45 / 0.51 / 0.64 dB. These are the Fig. 4 linear fits, `measured`, `de_embedded`
    (normalized to the GC references), over 1490-1570 nm read from the Fig. 4 axis (80 nm stated).
  - Each row has W 405 nm, L, 220 nm Si and 2 um BOX.
  - L 6 um also has PCE 88.9 % (from -0.51 dB) and crosstalk > 9.55 dB. Both are `author_estimate`: they rest on
    the stated assumption that the rotator is lossless.
  - L 7 um also has simulated PCE 95 % and two tolerances: overlay mask alignment -20..20 nm and waveguide width
    -21..15 nm, both for a -0.5 dB PCE penalty.
- `overlay_taper` (waveguide_platform.transition):
  - < 0.1 dB TE and TM, `measured`. Scope `unspecified`: the paper measured a waveguide tapered to the overlay and
    back, and does not say whether the bound is per taper or per pair.
  - Simulated 0 dB TE / 0.4 dB TM for the designed 100 nm tip.
  - Tip 100 nm (design) and 50 nm (fabricated; method not stated).
  - Width 450 nm, poly-Si overlay 160 nm (`layer2_thickness_nm`), 5 nm oxide (`gap_nm`).
- `gc_te` / `gc_tm`: polarization extinction of about 50 dB as `crosstalk_db`. Basis `author_estimate`: the paper
  does not say whether the value is measured or designed, and it is stated for both GCs. Periods 630 / 1040 nm.

Not entered:
- The "3-dB bandwidth of the grating coupler" of 80 nm is not tied to the TE or the TM GC (D159).
- Simulated conversion bandwidth > 100 nm: no criterion level.
- Overlay-thickness tolerance +21 / -15 nm: no thickness-tolerance parameter.
- 0.2 dB PCE penalty from the etch stop.
- Beat constants beta_H1 / beta_H2.
- Optimal simulated length 7.6 um: design only, no row.
- Overlay FF 75 % is kept in core_material: `fill_factor` is defined for gratings.

## Judgment calls for the auditor

1. arafin2017 has 0 rows: every value is attributed to a vendor figure or a cited paper.
2. carroll2013:
   - The arm-to-arm "extinction ratio -19 dB" of the 2D GC is entered as `crosstalk_db` 19 (simulated).
   - `pdl_db` 0.6 dB is computed from the printed -2.9 / -3.5 dB CET extremes; PDL itself is not printed.
3. maegami2015:
   - One physical SSC is split into four rows: the SSC, the Si-SiON transition, the fiber-to-SiON facet and the SiON
     waveguide (D396 cross-notes).
   - The transition has platform `other`, because no Si-SiON hybrid platform value exists.
   - Per-facet cutback values use scope `loopback_half` and basis `measured` (tsuchizawa2005 precedent).
4. pavarelli2015: the passive-versus-active alignment penalty is entered as `misalignment_excess_loss_db` on a
   fiber_interface.other row. The residual misalignment is not quantified.
5. wang2005: the dB losses computed from the simulated % values, and the 0.41 dB misalignment loss, are kept
   `simulated`. The TM "about -20 dB", stated for the structures described, is entered on both designs.
6. vermeulen2012:
   - The GC extinction of about 50 dB is entered as `crosstalk_db` `author_estimate` on both GC rows.
   - Fab is empty despite the imec authorship: the pilot line is not named.

## Registry gaps (skipped value + locator + proposed definition)

- `per_db` for fiber_chip_coupler: carroll2013 coupled-mode TE/TM extinction -24 dB (phi 0 deg) and -25 dB
  (phi 45 deg), p.11 Sec. 5. Proposed definition: polarization purity of the guided mode a coupler launches into its
  output waveguide (TE / TM power ratio), positive dB.
- `grating_slant_angle_deg` (geometry; fiber_chip_coupler, free_space_emitter): wang2005 59.71 deg (p.2) and
  60.35 deg (p.3). Proposed definition: angle of slanted (parallelogram) grating ridges from the waveguide normal.
- `fiber_offset_um` (geometry; fiber_chip_coupler): wang2005 Fc 4.28 / 3.9 um (p.2, p.3). Proposed definition:
  lateral distance from the fiber centre to the grating start edge.
- `thickness_tolerance_nm` (performance; polarization, fiber_chip_coupler, mode_converter): vermeulen2012 overlay
  thickness +21 / -15 nm for a -0.5 dB PCE penalty (p.3 Sec. IV). Proposed definition: deviation window of a layer
  thickness or etch depth within which the stated criterion holds.
- Wavelength shift per nm of etch depth or pitch (fiber_chip_coupler): carroll2013 etch -12 / +10 nm and pitch
  +20 / -19 nm per +/-10 nm (p.8). `wavelength_sensitivity_width_pm_per_nm` covers lateral widths only. Low priority:
  single simulated source.

## Missing orgs

None. AIST, the AIST Nano-Processing Facility, Ghent University, imec, Tyndall National Institute, University of
Pavia and UCSB are in the registry. No fab statement in this batch needs an org outside it.
