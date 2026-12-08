# lit_491 batch report

Papers: lit:singh2023, lit:zimmerman2004, lit:zhang2023j, lit:surya2018, lit:li2024c, lit:lamont2007. verified_on
2026-12-07. Totals: 15 components, 89 metric rows, 0 attribute rows. `merge_component_staging.py
data/_staging/components/lit_491 --dry-run`: 0 errors (3 duplicate warnings belong to merged rows of other papers).

Page-1 titles match the source rows for all six; no correction / erratum. singh2023 is the arXiv v1 preprint
(2306.12940) and li2024c the arXiv v2 preprint (2312.09568) of the listed journal papers: kept, values from the
preprints only, noted in the component notes. zimmerman2004 is an IEEE copy with the institutional stamp line on every
page (ignored). Two-column texts (zimmerman2004, surya2018) were checked against the page renders where the text was
fragmented; figure readings were made on the page renders. No row for these papers existed in `data/components/`.
Notes contain no component ids, decision ids or rule numbers (grepped).

## lit:singh2023 (3 components / 17 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_singh2023_tm_al2o3_lma_amp | amplifier.rare_earth (platform al2o3) | output ~30 dBm on chip (printed ~1 W), net gain ~14.5 dB at ~36 mW input, best ~16.5 dB at ~18 mW input, PCE 63-66 %, mode area ~30 um2 TM (simulated, 1.61-1.85 um), TE <= 60 um2, length ~62000 um, footprint ~4e6 um2, gain film 1350 nm, SiN width 280 nm (design), BOX 4 um, SiN sidewall 89 deg (measured by Ligentec) |
| cmp_lit_singh2023_facet_lensed_fiber | fiber_chip_coupler.other (platform empty) | 2.5-2.8 dB per facet at 1850 nm (signal), 3.5 dB per facet at 1610 nm (pump), method not stated |
| cmp_lit_singh2023_tm_al2o3_film | waveguide_platform.other (al2o3) | passive film loss <= 0.1 dB/cm at 1610 nm, refractive index ~1.7 at 1900 nm (VASE), thickness 1350 nm |

- Basis: every on-chip amplifier value is `author_estimate` (on-chip powers rest on the per-facet coupling losses, whose
  origin is not stated, and the paper itself cites pump-coupling uncertainty; magden2017 / bao2024 precedent). The
  per-facet losses themselves are `measured` (printed per facet, no arithmetic shown).
- Fab: org_ligentec ("fabricated in a silicon photonics foundry (Ligentec)", p.3) plus org_university_of_twente ("The
  gain layer was deposited at the University of Twente", p.6) on the amplifier (foundry chip post-processed); Twente
  only on the film row; Ligentec only on the facet row. No process / PDK name printed (process_name empty).
- Platform al2o3 for the amplifier (large-mode-area mode in the Tm:Al2O3 film over buried SiN; magden2017 / agazzi2010
  precedent); facet row platform empty (guiding layer at the facet not stated).
- Not entered: gain saturation power 50-80 mW (signal power at half the small-signal gain, from data "not shown";
  input or output side not stated, and a half-gain level is neither psat_out nor psat_in as defined), saturation energy
  35-60 uJ, upper-state lifetimes ~1 ms / ~720 us (TM) / ~660 us (TE) (registry gap), pump-signal overlap > 98 %, RIN
  (Fig. 5, no printed level; rin_db_per_hz is laser-only), TE-TM gain difference (Fig. 4(d) plot only), Tm concentration
  5.5-6.5e20 cm-3 (note only), interlayer oxide 310 nm (no amplifier geometry key; in core_material / condition),
  top oxide 3.3 um (outside the gain region only).
- Judgment calls: polarization of the Fig. 2 gain data is not stated (entered `unspecified`; design mode TM). TE mode
  area entered as `le` 60 um2 with `author_estimate` (text "<60 um2", caption "60 um2", origin not stated). Mode area
  ~30 um2 stated once for 1.61 and 1.85 um: one row with wavelength range.
- Missing orgs: none.

## lit:zimmerman2004 (0 components / 0 metrics)

Tutorial paper (JLT 2004, "Tutorial Paper" on p.1) with no device of its own. Fig. 1 (p.2) is a table of "typical
specified performance" of three amplet technology classes (EDFA amplet, EDWA, SOA: output power > 15 / > 12 / > 13 dBm,
gain > 24 / > 20 / > 25 dB, NF < 6 / < 6 / < 8 dB, gain flatness, PDG, package size, power consumption): generic class
specifications with no product, vendor, device or source named, not a physical component (generic / typical values
are not entered; D254 / tutorial precedents smit1996, winzer2018); the EDFA column is a fiber amplifier and out of
scope anyway. All other numbers are generic ("SOA 3-dB gain bandwidth 80 nm typical", NF 4-6 / 6-8 dB typical, erbium
lifetime ~10 ms, SOA ripple < 0.1 dB with countermeasures) or cited: SOA Psat 17 dBm [25], [26] and 20 dBm [27]; the
SOA system experiments of Figs. 5-7 and 15-16 (13 dB gain, Psat 12 dBm, Q 16.8 dB) are the second author's own earlier
papers [3], [4], [5], [29] (reprinted, not entered).

## lit:zhang2023j (3 components / 23 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_zhang2023j_ppln_microwg_25mm_shg | frequency_converter.shg (lnoi_rib) | 1320 %/W fiber-chip-fiber (TM, 1578.3 nm), 219 %/W/cm2 (fiber-referred, paper's definition), 476 %/W/cm2 theory, QPM 1578.3 nm measured / 1555 nm calculated, poling period 13.7 um, mode areas 6.11 / 5.71 um2, IL fiber-to-fiber 3.8 dB TM / 2.9 dB TE / 6 dB at 789 nm, length 25000 um, film 3000 nm, etch 2500 nm, slab 500 nm (derived), sidewall ~65 deg, BOX 2 um |
| cmp_lit_zhang2023j_ppln_microwg_25mm_wg | waveguide_platform.straight (lnoi_rib) | prop loss 0.3 dB/cm TE, 0.5 dB/cm TM (Fabry-Perot fringe method), length, etch, film |
| cmp_lit_zhang2023j_facet_lensed_fiber | fiber_chip_coupler.edge (lnoi_rib) | ~1 dB per facet (`derived`: fiber-chip-fiber minus propagation, halved, as the paper states), includes facet Fresnel reflection |

- Fab empty: first-person "We fabricate", but authors at Shanghai Jiao Tong University and Shanghai University of
  Engineering Science (not one org); no facility. NANOLN wafer = note.
- Judgment calls: "achieved poling period 13.7 um" entered `measured` (observed domains, Fig. 1(a)); a coordinator may
  prefer `design_target`. Insertion-loss and propagation-loss wavelengths not printed: 1578.3 nm with
  `wavelength_inferred`. Width of the "~3 x 4 um2" cross-section not entered (which number is the width is not stated).
  The 219 %/W/cm2 is fiber-referred by the paper's own definition (ref_plane fiber).
- Not entered (registry gaps, see below): SPDC pair generation rate 89 MHz/mW (fiber) / 178 MHz/mW (facet), brightness
  9.0e7 / 1.8e8 pairs/s/nm/mW, flux efficiency ~36 GHz/mW, SPDC FWHM ~200 nm (p.4, Fig. 3), CAR 8136 at 4.0 uW and > 300
  at 400 uW (p.5), Franson visibility 98.2 +/- 0.3 % (p.5), poling duty cycle ~60 % (p.2), mode overlap ~0.99. Supplement 1
  (fabrication details, comparison Table 1) is not in the cached text.
- Missing orgs: none needed (fab empty).

## lit:surya2018 (2 components / 15 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_surya2018_aln_sin_ring_thg | frequency_converter.other (other) | absolute THG efficiency 0.16 % and TH output 0.049 mW on chip (`author_estimate`: on-chip calibration not described), TH wavelength 514 nm, pump resonance 1541.2 nm |
| cmp_lit_surya2018_aln_sin_ring | resonator.ring (other) | Q_a,0 ~4e5 IR (`author_estimate`, coupling regime not determined), Q_b ~6.4e4 at 514 nm (`derived`, loaded, from the measured temperature FWHM and thermal coefficients), thermal shift 16 pm/K (IR) and 4.6 pm/K (TH), radius 20 um, width 1850 nm, AlN 330 nm + Si3N4 330 nm (two rows, layer in condition), BOX 3.3 um, extraction gap 300 nm, extraction-waveguide width 120-170 nm (taper) |

- One physical ring entered in two classes (resonator for Q / thermal / ring geometry, converter for THG values),
  as lu2019 (radius and gap are not allowed on frequency_converter).
- Fab org_yale_university as borderline (passive fabrication text, all authors at Yale, Yale facilities acknowledged,
  two people thanked "for assistance in device fabrication"; staff-thanks borderline precedent, hickstein2017 in the
  lit_472 audit). Note: the merged lu2019 rows (same group, same acknowledgment wording) keep fab empty; the coordinator
  may prefer to align surya2018 with lu2019 (empty fab). Facilities org_yale_seas_cleanroom +
  org_yale_institute_for_nanoscience_and_quantum_engineering ("Facilities used for device fabrication were supported
  by", p.5).
- Not entered: THG efficiency 180 %/W2 (no %/W2 parameter), temperature FWHM of the THG efficiency 10.6 C (no
  parameter), Table 1 simulated phase-matched widths and overlap factors (design study), unannealed Q (only "a factor of
  around two" lower).
- Missing orgs: none.

## lit:li2024c (4 components / 16 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_li2024c_tfppln_6mm_shg | frequency_converter.shg (lnoi_rib) | 3802 %/W/cm2 after tuning (best), 2878 before tuning, 4500 theory, length 6000 um, film 600 nm, BOX 2 um |
| cmp_lit_li2024c_tfppln_10mm_shg | frequency_converter.shg (lnoi_rib) | 1153 %/W/cm2 after tuning, 734 before, 1700 estimated for no inhomogeneous broadening (`author_estimate`), length 10000 um, film, BOX |
| cmp_lit_li2024c_heater_1425um | phase_shifter.thermo_optic (lnoi_rib) | resistance ~1000 ohm, heater length 1425 um |
| cmp_lit_li2024c_heater_1162um | phase_shifter.thermo_optic (lnoi_rib) | resistance ~640 ohm, heater length 1162.5 um |

- On-chip efficiencies `measured` (the paper prints them as its measured results after de-embedding its own calibrated
  coupling losses; loss values not printed).
- Wavelengths: no wavelength is printed with the tuned / untuned efficiencies except the untuned 6 mm peaks (1545.1,
  1548.8, 1554.9 nm; the tallest in Fig. 4(a) is 1554.9 nm). After-tuning peaks read off the renders: about 1557 nm
  (Fig. 4(b)), 1 cm about 1566 nm before (Fig. 5(a)) and about 1606 nm after (Fig. 5(b)), +/- 2 nm, all
  `wavelength_inferred`.
- Platform lnoi_rib from the Fig. 3(e) cross-section schematic (ridge on a slab); top width, etch depth and poling
  period not printed (design follows the authors' ref. [2]).
- Fab empty: first-person "We perform wafer-scale fabrication", but authors at City University of Hong Kong units and
  Sun Yat-sen University (not one org); acknowledgment thanks two people for fabrication guidance with no org. NANOLN
  wafer = note.
- Not entered: thermal tuning efficiency 50 pm/mW (p.4, Fig. 3(h)): the paper does not say which device Fig. 3(h)
  shows (QPM near 1585.5 nm at 0 mW, matching neither device's spectra), so it is held back on both (ambiguous sample
  identity; note on all four rows). It would also have no key on frequency_converter (tuning_efficiency_pm_per_mw is
  not allowed there). 57 % / 32 % enhancements and 84 % / 68 % ratios are arithmetic on entered values. 1.5 W heater
  power without damage (no key). Simulated Fig. 2 thickness study (hypothetical / mapped thickness, 98 % / 97 %
  recovery) not entered (model study, not a component of this chip).
- Missing orgs: none needed.

## lit:lamont2007 (3 components / 18 metrics)

Numerical design paper (no fabrication or measurement); all rows `row_kind: design`, performance `simulated`,
dimensions `derived` (unit or percentage arithmetic on the stated design). Follows the merged lin2006 design rows
(the silicon design this paper compares against).

| component | class | metrics |
|---|---|---|
| cmp_lit_lamont2007_as2s3_ridge_2um2_opa_10cm | amplifier.parametric | max signal gain ~39 dB (peak ~1360 nm read off Fig. 3(a)), gain bandwidth 550 nm (> 12 dB), mode area 1.3 um2 TM, GVD 240 ps2/km TE (printed 0.24 ps2/m), width 2000 / height 1000 / etch 500 nm, length 100000 um |
| cmp_lit_lamont2007_as2s3_ridge_2um2_wc_10cm | frequency_converter.other | peak conversion efficiency ~39 dB entered as 7.94e5 % (lin2006 dB -> % precedent), geometry, length |
| cmp_lit_lamont2007_as2s3_ridge_2um2_opa_3cm | amplifier.parametric | peak gain ~11 dB (Fig. 4 caption; peak ~1340 nm read off), geometry, length 30000 um |

- Conflicts noted: 550 nm (p.2, p.4) vs 500 nm (conclusion p.6) bandwidth; Fig. 3 caption pumps 1576 / 1536 nm vs legend
  1546 / 1566 nm, and the caption's beta2 signs (+0.020 anomalous / -0.020 normal) contradict the paper's own
  normal-positive convention: those detuned-pump curves are not entered.
- Not entered: zero-dispersion wavelength 1556 nm and beta3 1.26e-3 ps3/m (no key on amplifier / converter), material
  beta2 0.45 ps2/m (bulk material), assumed 0.25 dB/cm loss (assumption, cited), Table 1 n2 / TPA / loss (cited), the
  0.85 um2 and 1 / 3 / 4 um2 designs (dispersion curves only), photosensitive tuning (0.0045 ps2/m GVD change, 4.3 nm
  ZDWL range, 230 nm two-ZDWL span: no key), silicon design of ref. [2], Fig. 5 gain-versus-length curves.
- Fab / facility: none (theory). Platform `other` (As2S3), cladding polymer.

## Registry gaps (skipped value + locator; proposed definition)

1. `thg_efficiency_pct_per_w2` (%/W2, frequency_converter): surya2018 180 %/W2, p.5 Sec. 3 and abstract. Def: THG
   efficiency P_TH / P_p^3 at the stated reference plane.
2. `temperature_bw_fwhm_k` (K, frequency_converter / resonator): surya2018 10.6 C, p.5, Fig. 4(b) (also lu2019 0.30 C
   noted earlier). Def: FWHM of the conversion efficiency versus device temperature.
3. Photon-pair source metrics (frequency_converter): zhang2023j pair generation rate 89 / 178 MHz/mW and brightness
   9.0e7 / 1.8e8 pairs/s/nm/mW (p.4), CAR 8136 (p.5). Defs: pair rate per pump mW at the stated plane; CAR at the
   stated pump power.
4. `bw_fwhm_nm` on frequency_converter: zhang2023j SPDC spectrum FWHM ~200 nm (p.4, Fig. 3) (D429 candidate).
5. `fill_factor` (poling duty cycle) on frequency_converter: zhang2023j ~60 % (p.2).
6. `tuning_efficiency_pm_per_mw` on frequency_converter (QPM wavelength per heater mW): li2024c 50 pm/mW (p.4,
   Fig. 3(h)); also held back for sample identity.
7. `upper_state_lifetime_us` (amplifier): singh2023 ~1000 / 720 / 660 us (p.4, Fig. 4(a)-(b)) (earlier candidate).
8. `zero_dispersion_wavelength_nm` and `beta3_ps3_per_km` (amplifier, frequency_converter, waveguide_platform):
   lamont2007 1556 nm and 1.26e-3 ps3/m (p.3) (lin2006 has the same skipped values).
9. `rin_db_per_hz` on amplifier: singh2023 Fig. 5 (no printed level; low priority).

## Missing fab / facility orgs

None. All orgs used exist in the registry: org_ligentec, org_university_of_twente, org_yale_university,
org_yale_seas_cleanroom, org_yale_institute_for_nanoscience_and_quantum_engineering.

## Coordinator questions

1. surya2018 fab: keep org_yale_university borderline (staff-thanks precedent) or align with lu2019 (fab empty, same
   acknowledgment wording)? Recommendation: keep borderline, and consider the same for lu2019 in a later sweep.
2. zhang2023j poling period 13.7 um "achieved": `measured` (as entered) or `design_target`? Recommendation: keep
   `measured` (observed domain period).
