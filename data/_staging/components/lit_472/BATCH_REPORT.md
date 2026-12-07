# Batch lit_472 report

Distilled 2026-12-06. Papers: lit:durhuus1996, lit:hickstein2017, lit:yamaguchi2018, lit:bruske2017.
Totals: 11 components, 52 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (3 warnings, all
on merged rows of other batches).

Page-1 identity: all four cached texts are the listed papers (titles match; hickstein2017 is the arXiv v1 preprint
1704.03908 of the Physical Review Applied paper). Locators are `text.md` pages (= PDF pages for all four).

## lit:durhuus1996 (JLT 1996, invited paper; IEEE scan copy with institutional stamp) - 2 components / 4 metrics

Text layer checked against the page renders (p.2-3 Sec. II-A, Fig. 1-5 captions): values agree; figure-internal text
is garbled in the text layer, captions are clean.

- `cmp_lit_durhuus1996_xgm_soa_450um`, `..._1250um` (amplifier.soa): `gain_bandwidth_nm` 60 / 30 ('optical bandwidth',
  criterion not stated, `author_estimate`, hu2017 precedent) and `length_um` 450 / 1250 (`design_target`).
- Not entered and why:
  - 28 dB polarization-insensitive fiber-to-fiber gain (p.2): the sentence cites ref. [31] (Doussiere et al., an Alcatel
    paper whose title prints 25 dB), D80i.
  - Small-signal XGM bandwidths 15-20 GHz, Fig. 5 (p.3): "Experiments carried out by the setup shown in Fig. 4 will be
    discussed in the following [32]" credits the experiments to the authors' ECOC'93 paper (D408 attribution part,
    D695). Also the 14 / 7 GHz model curves of Fig. 7 (generic simulation, no component).
  - XGM conversion penalties (2.7 dB for 450 um; penalty-free 10 Gb/s for 1250 um; p.2, Fig. 3): no registry parameter
    (kept in component notes). Fig. 9(b) measured ER 12 / 6 dB (p.6): amplifier not identified (D159). Fig. 10 and the
    "< 1 dB over 6 dB input range" statement: credited to ref. [37] (authors' OFC'94). Fig. 11 / Fig. 9(a): simulations
    of a generic SOA.
  - Integrated MZI converters (all-active, Alcatel SEL, ref. [42]; Thomson-CSF asymmetric MZI with 69/31 % directional
    coupler 700 um / 3 um spacing, 4 deg tilted guides, 1200 um SOAs, confinement 0.28, 19 dB constructive / destructive
    ratio, < 0.5 dB penalty for +/-13 nm, 5 Gb/s, ~100 ps rise / fall) and the Michelson converter (10 Gb/s, 60 km): the
    paper is an invited review ("The first results ... are reviewed") and each device section is introduced with the
    authors' own conference papers (refs. [42], [43], [44], [45]/[46]): D789 refinement (invited progress review, device
    section introduced by the authors' own paper = reproduced). Judgment call for the auditor: the Thomson-CSF MZI
    static 19 dB ratio and Fig. 16 sentences themselves are uncited.
  - Transmission (BER after 25-150 km fibre): link values, not device metrics.
- Missing org (fab): "Alcatel Alsthom Recherche" (p.2 Sec. II-A, "The amplifiers, that are fabricated by Alcatel Alsthom
  Recherche"; also p.11 acknowledgment). Registry has `org_alcatel` (generic) but no alias for this research centre;
  fab left empty on both SOA rows. Acknowledgment also names Thomson-CSF (`org_thomson_csf` exists) and Ericsson
  Components as device suppliers for the MZI / MI converters, which have no rows.
- Platform empty on both rows: the SOA material is not printed in Sec. II (InP/GaInAsP is printed only for the
  Thomson-CSF MZI).

## lit:hickstein2017 (Phys. Rev. Applied 2017, arXiv copy) - 2 components / 7 metrics

- `cmp_lit_hickstein2017_aln_inverse_taper_facet` (fiber_chip_coupler.edge, platform other / AlN): 4 dB per facet
  mean ("estimated at -4 dB/facet, on average", `author_estimate`, 1560 nm inferred; epping2015a / fan2021 lens-coupling
  precedents), tip 150 nm, AlN 800 nm.
- `cmp_lit_hickstein2017_aln_scg_wg_w2600` (frequency_converter.other, guo2018 supercontinuum precedent): ~0.3 mW in
  3500-4000 nm (`author_estimate`, "we estimate"; abstract says 3000-4000 nm, noted), width 2600 nm, AlN 800 nm, length
  10 mm (Fig. 1(a) label, derived).
- Fab `org_yale_university` borderline (D84b: thanks to Yale cleanroom staff for assistance in device fabrication, p.6);
  no facility (staff thanks). Judgment call.
- Not entered: supercontinuum span 500-4000 nm and the 1400-2800 nm within -20 dB band (no supercontinuum-span
  parameter; `comb_span_nm` excludes supercontinuum); 37 dB SNR f_CEO beat (4800 nm guide, TM00, p.5, Fig. 5(a);
  `rf_beat_snr_db` excludes f-2f beats); ~25 dB mode-crossing enhancement (no width, no parameter); +7 dB output-coupling
  scaling of Fig. 2(a) (plot correction for one multimode-fibre output path; in coupler notes); SiO2 cladding 5000 nm
  (Fig. 1(a) label is the total cladding, not the upper cladding above the core; in `cladding` text only).

## lit:yamaguchi2018 (Optics Express 2018) - 3 components / 12 metrics

Text layer of pp.2-3 is column-interleaved (no garbled flag): all values read from page renders (re-rendered in the
scratch folder with PyMuPDF; no repo render exists for p.1 and p.8).

- `cmp_lit_yamaguchi2018_te_isolator` (nonreciprocal.isolator, soi): isolation 16 dB best at 1561 nm (measured; backward
  level "estimated" at the fringe midpoint, -53.6 dB); fiber-to-fiber forward IL 37.6 dB `derived` (= -53.6 + 16 dB;
  not printed; judgment call); simulated de-embedded IL 3.4 dB (Table 1); Si 220 nm, phase-shifter width 770 nm
  (derived), Ce:YIG 0.5 um (derived), 520 um calculated pi length (`simulated`, liu2023 length precedent).
- `cmp_lit_yamaguchi2018_tapered_tetm_half_converter` (polarization.psr, pure-rotator convention D404 / shoji2016 /
  huang2018b): TM0 fraction ~42 % at 200 um read off simulated Fig. 5(b) (+/-0.02; `simulated`, 1550 nm inferred);
  taper 200 um; input width 500 nm (text 0.5 um vs Fig. 2(a) label 0.45 um, text kept, noted); Si 220 nm.
- `cmp_lit_yamaguchi2018_ceyig_cladding_boundary` (waveguide_platform.transition, shoji2016 bond-section precedent):
  0.19 dB per boundary, TE0, simulated (Table 1).
- Fab `org_tokyo_institute_of_technology`: "we fabricated the proposed optical isolator" (p.2) and first-person bonding
  (p.6), all authors at Tokyo Tech (differs from shoji2016 / liu2023, whose texts were passive).
- Not entered: Faraday rotation -4500 deg/cm (cited refs. [13], [14]); ~13 dB earlier MZI isolator loss (cited, ref.
  [7]); Table 1 MZI-configuration column (14.2 dB, comparison configuration not fabricated here); absorption terms
  1.2 / 3.7 dB/mm (inside the 3.4 dB row's `includes`; the waveguide cross-section they refer to varies along the
  device, so no waveguide row); Fig. 4 TE0 / TE1 split vs offset and the 0.335 um offset (no offset parameter; in notes);
  MO phase shift vs width (Fig. 6, simulated, no parameter); 0.85 um index-matching width (in notes); taper-end width
  1.5 um (`port_width_um` not allowed for polarization; in notes); ~100 Oe field (condition).

## lit:bruske2017 (Optics Express 2017) - 4 components / 29 metrics

- `cmp_lit_bruske2017_erti_ln_amp_w6_l46mm` (amplifier.rare_earth, platform other): internal gain 14.0 / 6.0 / 5.9 dB
  at 1531 / 1547 / 1562 nm, 3.0 dB/cm, transparency pump 42 mW (`pump_threshold_mw`, kuyken2011 / li2025 precedent),
  simulated 14.8 dB, ridge 6 um, length 4.6 cm.
- `cmp_lit_bruske2017_erti_ln_laser_w6_l68mm` (laser.other): one row for the 6.8 cm sample; external plates / HR mirror
  are setup, so configurations are conditions: 1531 nm Si plate (threshold 117 mW, 37.5 mW at 316 mW, slope 19 %),
  Fresnel-only 17 %, LiNbO3 plate 18 %; 1561 nm HR + Fresnel (45 mW, 27 %, 40 mW), HR + LiNbO3 plate (41 mW, 50 mW at
  200 mW, 33 %); lasing wavelengths; FSR ~8 pm (derived); Fresnel facet reflectivity 14 % (`author_estimate`).
- `cmp_lit_bruske2017_lens_coupled_facet` (fiber_chip_coupler.edge): coupling efficiency 80-92 % (width-dependent,
  wavelength unspecified) and 85 % (pump, 6 um ridge), both `author_estimate` (evaluated from recorded mode profiles,
  overlap inputs not stated).
- `cmp_lit_bruske2017_erti_ln_ridge_w6` (waveguide_platform.straight): scattering loss 0.4 dB/cm (`author_estimate`,
  C band inferred), width 6 um. One physical ridge in several classes (D396), cross-noted.
- Basis judgment calls: internal gain, gain per cm, transparency pump, thresholds and slope efficiencies are
  `author_estimate` (they rest on the 80-92 % / 85 % coupling efficiencies computed from mode profiles; D429 / D460 /
  D945 pattern); output powers are `measured` (behind the lenses, corrected for WDM insertion loss). An auditor could
  argue `derived` (D166) if the mode-profile overlap is accepted as the source's own measurement.
- Fab `org_helmut_schmidt_university`: "our novel fabrication technique ... was used" (abstract) and "We used a novel
  fabrication technique" (p.6), all authors at HSU (D84a "own process" wording). Judgment call (borderline D80b).
- Not entered: Table 1 (other works, refs. [2], [22]); 2.7 dB/cm and > 25 dB simulation of the authors' earlier paper
  (ref. [18]); unpumped attenuation -40 dB (Fig. 1(b), wavelength not printed); emission envelope FWHM 0.3 / 0.5 nm (no
  laser FWHM parameter; not called 3-dB width); projected 30 % slope at 0.25 dB/cm (calculation); effective
  reflectivity ranges of the inserted plates (setup elements); Er / Ti layer thicknesses and diffusion schedules (process,
  in `core_material`).

## Registry gaps (skipped value + locator + proposed definition)

- `supercontinuum_span_nm` (frequency_converter): hickstein2017 ~500-4000 nm (p.3 Sec. III-A, Fig. 2), 1400-2800 nm
  within -20 dB of the pump (p.3). Definition: full spectral extent of a supercontinuum at the stated level (level or
  "noise floor" in condition); printed lo-hi windows entered as hi - lo (derived).
- `fceo_beat_snr_db` (frequency_converter / laser): hickstein2017 37 dB (p.5, Fig. 5(a)). Definition: SNR of the
  carrier-envelope-offset beat from f-2f / direct self-referencing, RBW in condition.
- `conversion_penalty_db` (amplifier / switch_fabric, all-optical wavelength converters): durhuus1996 2.7 dB at
  10 Gb/s (p.2, Fig. 3). Definition: receiver power penalty of the converted signal vs back-to-back at the
  stated BER, rate, conversion direction and span.
- Laser emission FWHM (`bw_fwhm_nm` on laser): bruske2017 0.3 / 0.5 nm (p.6). Low priority (multi-mode envelope).

## Missing orgs

- Alcatel Alsthom Recherche (durhuus1996 p.2 Sec. II-A, fab of both SOA rows; alias candidate of `org_alcatel` or a
  new research-centre org).
- Ericsson Components (durhuus1996 p.11-12 acknowledgment, supplier of the MI converter; no row, information only).
