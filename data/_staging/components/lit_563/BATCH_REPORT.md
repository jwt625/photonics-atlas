# lit_563 batch report

Papers: lit:mcmanamon1996, lit:noriki2019, lit:kihara1996. verified_on 2026-12-11. Totals: 8 components, 56 metric
rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_563 --dry-run`: 0 errors (the
warnings it prints belong to other batches). Helper script: scratchpad `lit_563/build.py`.

Page-1 title check: all three cached texts match their source rows (mcmanamon1996 "Optical phased array technology",
Proc. IEEE 84(2) 1996; noriki2019 "45-degree curved micro-mirror for vertical optical I/O of silicon photonics chip";
kihara1996 "Characteristics of thermally expanded core fiber"). No correction / erratum. No garbled flag; the
mcmanamon1996 and kihara1996 figure axes and equations are fragmented in text.md, so every figure value was read from the
page renders.

## lit:mcmanamon1996 (0 components, 0 metrics) - stopped on scope

Proc. IEEE survey (31 pages) of liquid-crystal optical phased arrays (Raytheon / Wright Laboratory). The devices are
centimetre-aperture (4 x 4 cm, 4.3 x 4.1 cm) transmissive / reflective nematic LC cells with lithographic ITO stripe
electrodes, space-fed with free-space beams; no waveguide, no chip-scale photonic circuit, no fiber I/O. Under the
atlas scope (integrated / chip-scale components and fiber-coupled passive parts; free-space LCoS / MEMS parts only as
switch fabrics with fiber I/O; a free-space LCoS bench device without fiber I/O was removed earlier, fontaine2019) the
arrays are out of scope. No rows entered. Coordinator question (a) below.

Second, independent reason for most values: p.3 assigns the CO2 (10.6 um) and Nd:YAG (1.06 um) steering
demonstrations to the authors' own earlier presentations [6], [7] and to two of their papers "to be published in
Opt. Lett." [8], [9]; multiple-state steerer design / addressing to [47]-[50] (Dorschner / Resler patents). Values the
paper assigns to another (even forthcoming) paper of the authors are not entered.

Candidate own-result values, for the coordinator if the arrays are ruled in (all Sec. V unless noted; no citation in
the sentence itself):
- "Fine" transmissive steerer, 1.06 um, about 4 cm square aperture, 4 mrad nominal FOV, 512 phase shifters (p.14-15,
  Fig. 14): measured steering efficiency 93 % at 1667 urad (theory 95 %, about 8 phase steps per wave), p.17 Fig. 19;
  insertion loss about 5 % (coatings), p.17; steering linear within 1.54 urad rms (input beam about 1.2 cm, Rayleigh
  spot about 100 urad), p.19 Fig. 21; electronic lens focal length 1.7 m / 1.5 m, focused beam within 3.2x diffraction
  limit, p.20 Fig. 22; 4-beam fanout 81 % of incident power into four orders, 8 % insertion loss at uniform phase,
  96 % of the 23 % per-beam theoretical optimum, p.21 Fig. 23.
- "Coarse" steerer, 1 um design (p.18 Fig. 20): steered to about 1.5 deg, boresight residual about 17.5 dB down, image
  lobe about 18 dB down, other sidelobes more than 20 dB down (detector-noise limited), steering efficiency about 85 %;
  steering up to 10 deg demonstrated with similar arrays, efficiency falling beyond 5 deg. 4.3 x 4.1 cm array with
  43 000 phase shifters in 168 subarrays of 256 "demonstrated at Raytheon in 1991" (p.13).
- Abstract: about 60 % at 4 deg and 85 % at about 2 deg; switching "a few milliseconds" in the visible; reflective
  532 nm E7 switching 3 ms (p.11); several hundred W/cm2 at 10.6 um (abstract). Heterodyne efficiency unchanged within
  about +/- 0.5 dB in CO2 and doubled Nd:YAG laser radars (p.22).
- Not candidates in any case: E7 damage threshold 15.1 +/- 1.7 J/cm2 (University of Rochester measurement, ref. [61]);
  900 W/cm2 CW half-wave plate (ref. [63]); Matic / Vasey / Tanone values (refs. [3]-[5]); Table 1 response times and
  the 10 cm power-handling estimates are scaled / modelled.

Missing orgs: none needed (no rows). For the header batch only: Wright Laboratory, Raytheon
Company Electronic Systems, Texas Instruments, Kopin Corp., SemiTest (p.1 footnote).

## lit:noriki2019 (6 components, 42 metrics)

| component | class | row_kind | metrics |
|---|---|---|---|
| cmp_lit_noriki2019_curved_mirror | micro_optics.vertical_taper | fabricated | 12 (IL fiber-to-fiber 7.6 dB measured, vertical coupling 3.2 dB derived, waist 5.08 x 3.06 um, FFP 21.5 x 16.2 deg, fitted R1 / R2 49.34 / 25.40 um, height 14 um, footprint 960 um2, fiber 1-dB tolerance +/-1 um x/y and 8 um z) |
| cmp_lit_noriki2019_ssc_tip110 | fiber_chip_coupler.edge | fabricated | 9 (NFP waist 2.55 x 2.54 um, FFP 24.6 x 29.8 deg, 110 nm tip, 300 um taper, 440 x 220 nm, 3 um BOX) |
| cmp_lit_noriki2019_ssc_tip180 | fiber_chip_coupler.edge | fabricated | 3 (reference 8.8 dB fiber-to-fiber, 4.4 dB loopback half, 180 nm tip) |
| cmp_lit_noriki2019_mirror_design_mfd9p2 | micro_optics.vertical_taper | design | 6 |
| cmp_lit_noriki2019_mirror_design_mfd4p0 | micro_optics.vertical_taper | design | 6 |
| cmp_lit_noriki2019_mirror_design_mfd2p6 | micro_optics.vertical_taper | design | 6 |

Design rows: simulated coupling 0.24-0.27 / 0.09-0.11 / 0.12-0.16 dB over 1.26-1.36 um (Fig. 2 read, +/- 0.01 dB),
Table 1 radii as design_target, simulated waveguide-to-mirror 1-dB tolerances x +/-5.0, y +/-0.5, z +/-0.5 um (one value
printed for all three designs, entered on each).

Not entered and why:
- SSC-to-mirror distance 20.0 / 9.1 / 9.3 um (Table 1): no atlas parameter (in labels / notes; registry gap 1).
- "More than 5.5 dB" coupling loss without the lens function (p.7): a calculated counterfactual, in the 3.2 dB note.
- Assumed SSC output MFD 2.6 um and received-fiber MFDs 9.2 / 4.0 / 2.6 um: simulation inputs, in conditions.
- Cavity 650 x 900 um, 11.6 um deep: process geometry, in core_material.
- i-line stepper alignment accuracy < 100 nm and Reimer gray-tone thickness reproducibility 0.5 um (ref. [26]):
  equipment / cited values.
- Fig. 9 curve points beyond the printed 1-dB values (e.g. about -20 dB at -5 um): not needed beyond the stated tolerances.

Judgment calls:
- Mirror class `micro_optics.vertical_taper` (reflector redirecting the waveguide beam to a fiber above the chip),
  following aalto2019; platform `other` (light crosses a resin-filled cavity to a metal-coated polyimide mirror), full
  stack in core_material.
- 3.2 dB scoped `per_coupler`, `reference_structure`, `derived` (7.6 - 8.8 / 2); the output-side SSC is inside the 3.2 dB.
- The NFP / FFP reference "Si inverse taper waveguide" is assigned to the 110 nm tip SSC (Sec. 3 names 110 nm as the
  chip's SSCs; the 180 nm tip appears only for the coupling test's input side). Residual identity risk noted on the row.
- Printed "5.08 x 3.06 um" and "21.5 x 16.2 deg" pairs: axes not named in the text; entered as first / second printed axis.
- Fiber tolerance axes: x / y in the chip plane are lateral for the vertical fiber (tol_1db_lateral_um), z is the
  fiber axis (tol_1db_longitudinal_um, 8 um printed without +/-, Fig. 9 scan one-sided 0-10 um). Simulated
  waveguide-to-mirror tolerances: x along the waveguide -> longitudinal; y and z (vertical) -> lateral, axis in condition.
- Facility `org_nano_processing_facility` on the three fabricated rows ("a part of this work was conducted at the AIST
  Nano-Processing Facility", p.8; which part not stated). Fab empty: first-person preparation statements, authors at two
  orgs (AIST, PETRA). NEDO is a program acknowledgment.

Missing orgs: none (AIST Nano-Processing Facility is in the registry).

## lit:kihara1996 (2 components, 14 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_kihara1996_tec_5mm (fixed burner, 5 mm heated region) | fiber_interface.other | 10 (loss vs MFD at 1.3 um from Fig. 7, MFD 20.2 / 20.5 um from Figs. 7 / 9, below-cutoff peak loss 1.8 / 1.5 / 1.1 dB after 10 / 6 / 2 min and above-cutoff bounds from Fig. 8, length 5 mm) |
| cmp_lit_kihara1996_tec_10mm (scanned burner, 10 mm) | fiber_interface.other | 4 (loss 0.09 dB at MFD 23.2 um and 0.02 dB at 19.2 um, MFD 23.2 um, length 10 mm) |

Not entered and why:
- Theory (Sec. II, Figs. 2-6): dopant diffusion, calculated MFD vs heating, calculated loss vs MFD for 2L = 5 / 10 /
  50 mm, mismatch-loss curve, the +/- 30 C temperature-control tolerance for < 0.1 dB mismatch loss. General model
  results for any TEC fiber, not a fabricated or specified design; no atlas parameter for a process-temperature tolerance.
- Loss range r (Figs. 10-11, 0.2 / 0.3 dB levels) and its linear relation to MFD: a monitoring quantity (span below
  cutoff where the heating loss exceeds a level), no atlas parameter (registry gap 2).
- "MFD became two to three times larger within 10 min" (p.4): an expansion ratio, no parameter; Fig. 9 end point
  entered instead (20.5 um at 7 min).
- Initial fiber MFD 9.5 +/- 0.5 um, cutoff 1.10-1.29 um, OD 125 um: fiber specification, in core_material.
- Model inputs (delta 0.24 %, core radius 4.5 um, diffusion constants from the authors' earlier work): not entered.

Judgment calls:
- Class `fiber_interface.other` (fiber-only passive mode-field expander for connectors / LD coupling; du2024 splice
  precedent); one row per heating-region length (sibling designs); heating time and resulting MFD kept as conditions
  on one row, although each MFD point is a separately cut sample.
- Expanded MFD as `beam_diameter_um` (expanded beam at the interface); `mfd_fiber_um` is the fiber the part couples to.
- Loss rows `per_component` (whole heated section, both tapers). Fig. 7 method `unspecified` (Sec. III-A does not
  describe it); Fig. 8 `reference_structure` (loss difference before / after heating on the same fiber, Sec. III-B).
- Platform empty: the paper names the Ge core dopant but never the host glass.
- Fab empty: passive heating sentence; all authors at NTT Access Network Systems Laboratories (registry has org_ntt
  with the alias "NTT Access Network Service Systems Laboratories"; the 1996 unit name is not an alias, header batch).

Missing orgs: none needed for component rows.

## Registry gaps

1. `source_to_optic_distance_um` (micro_optics, free_space_emitter): design distance from a waveguide / SSC facet to a
   mirror or lens. noriki2019 Table 1: 20.0 / 9.1 / 9.3 um (p.3).
2. `loss_band_width_nm` (fiber_interface, waveguide_platform): wavelength span over which an excess-loss spectrum stays
   above a stated level (level in condition). kihara1996 Fig. 10 loss range r about 0.21-0.38 um at 0.2 dB (p.5).
   Low priority (single source so far).

## Coordinator questions

(a) mcmanamon1996: confirm out of scope (free-space cm-aperture LC phased arrays, no chip, no fiber I/O). Recommendation:
    keep 0 rows. If ruled in, a single `free_space_emitter.other` row per array ("fine" 1.06 um and "coarse" 1 um),
    platform `other`, with the candidate values above, after deciding whether the [8] / [9] forthcoming-paper
    assignment removes the Fig. 19 / Fig. 20 steering values.
(b) noriki2019 NFP / FFP reference assigned to the 110 nm tip SSC. Recommendation: keep (Sec. 3 fixes the chip's SSC
    tip at 110 nm; the 180 nm tip is named only for the coupling test).
