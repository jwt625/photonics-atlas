# Batch lit_412 report

Papers: lit:smit2019, lit:blumenthal2020, lit:elshaari2016, lit:pantouvaki2016, lit:bogaerts2002. verified_on 2026-12-02.
Result: 11 components, 68 metric rows. `merge_component_staging.py data/_staging/components/lit_412 --dry-run`:
+11 components, +68 metrics, 0 errors (the three WARN lines name merged rows of other batches: guo2024a, ni2025b,
yang2018c).
Identity: page-1 titles of all five cached texts match their source rows; none is a correction or erratum.
smit2019 is the TU/e repository copy of the published APL Photonics article (cover page p.1, publisher page p.2;
article pages start at p.3); blumenthal2020 is the published APL Photonics layout. No source row lacks a cached text.

## smit2019 (APL Photonics perspective, InP generic integration): 1 component / 2 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_smit2019_jeppix_ring_tunable_laser | laser.tunable | 2 |

- Entered: Fig. 4 widely tunable ring laser (SOA + three cascaded MZI filters, 14 building blocks): tuning range
  74.3 nm (printed figure label; text "more than 70 nm"), measured; footprint 1.5 x 3.5 mm2 -> 5.25e6 um2 derived.
  Fab `org_smart_photonics` (Fig. 4 caption: fabricated in a JePPIX foundry process, SMART Photonics named),
  process_name "JePPIX foundry process (SMART Photonics)".
- Not entered (rule 3, D259 / D408; credited to cited works, several of them the authors' own group):
  JePPIX roadmap 2018 building-block figures (gain 70-90 cm-1, PD > 30 GHz, waveguide loss < 2 dB/cm, p.7);
  AWG excess loss down to 0.15 dB (Bolk et al. 2018); EAM 55 GHz / 112 Gb/s (Trajkovic, Baier); Fig. 8 IMOS UTC
  photodiode (Shen et al. 2016b; 67 GHz equipment-limited, > 110 GHz model, p.10-11); Fig. 9 IMOS membrane laser
  (Pogoretskiy et al. 2016; 20 mA threshold, 1 mW in fiber, p.11); nano-LED 60 nW (Dolores-Calzadilla et al. 2017);
  Fig. 1 component-count trend (Smit et al. 2012, Sun et al. 2013). Table I / II are technology-level.
- Missing orgs: none (no facility acknowledged; p.11 thanks individuals and funding only).
- Judgment calls: (1) Fig. 4 laser kept although the paper is a perspective: neither text nor caption cites a
  source or names who designed / measured it, so D259 / D408 have no attribution to act on (boller2019 / alibart2016
  precedent); alternative: 0 rows. (2) 74.3 nm figure label entered instead of the text bound "> 70 nm" (both
  printed; the label is the more specific one). (3) Fab only `org_smart_photonics`; `org_jeppix` (used as fab on
  merged alboresmejia2010) not added because the caption names JePPIX as the process family, not as an MPW broker.

## blumenthal2020 (APL Photonics perspective, UV-IR photonic integration): 0 components

- Every device value carries a citation or a "reproduced / adapted from" credit, including the author's own UCSB
  work (rule 3, D259 / D408): 0.045 dB/m and 0.3 dB/m Si3N4 loss, 30 M loaded Q (refs. 38-40), tantala 3 dB/m and
  < 5 dB/cm (ref. 23), AlN Q > 170 000 / > 20 000 (ref. 24), alumina < 3 dB/cm and Q > 470 000 (refs. 24, 31), Fig. 3
  (adapted from ref. 31), Figs. 4-7, 9, 10 (reprinted), AlN MZI Vpi 21 / 12.9 V and 4.5 Gb/s (ref. 25), PZT ring
  modulator > 25 GHz / 1 V cm (ref. 117), CROW filter 80 dB ER / < 1.3 dB IL (ref. 38), 3D-MOT grating PIC
  (refs. 133, 135), SBS laser sub-Hz linewidth (ref. 66).
- Uncited generic statements not entered (not tied to a specific device): Si3N4 loss "toward 20 dB/cm or higher"
  near 400 nm (p.3); Si3N4 delay lines "about 12.5 ns per meter", up to 25 m / 250 ns on one chip (p.8; also no
  waveguide_platform delay parameter).
- Missing orgs: none (acknowledgment lists grants only).

## elshaari2016 (IEEE Photonics J., thermo-optic SiN rings 18-300 K): 3 components / 21 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_elshaari2016_sin_ring_d140 | resonator.ring | 13 |
| cmp_lit_elshaari2016_sin_wg_800nm | waveguide_platform.straight | 4 |
| cmp_lit_elshaari2016_ti_heater_ring | phase_shifter.thermo_optic | 4 |

- Ring: q_loaded TE 27 000 / TM 12 400 (measured; 873 nm inferred from Fig. 2(a), 18 K spectra in condition),
  FSR TE 0.92 nm at 873.3 nm / TM 0.98 nm at 873.25 nm (measured), group index 1.882 / 1.767 (derived: the paper
  computes them from FSR and length), radius 70 um (derived from the 140 um design diameter), gap 280 nm, bus width
  800 nm, 200 nm core, full etch, 3 um BOX, 2 um cladding (design_target).
- Waveguide row: room-temperature ellipsometry indices of the SiN core 2.028 and SiO2 cladding 1.4525 at 850 nm
  (extracted_from_figure, read on the PDF vector curves of Fig. 3(a)), width 800 nm, thickness 200 nm.
- Heater: Ti 80 nm top heater, 3 um oxide spacer; tuning efficiency 1.44 pm/mW at room temperature and 0.98 pm/mW
  at 18 K (slopes of the Fig. 6(b) fit lines, PDF vector data, +/- 0.02 pm/mW), TE, band nir_below_o inferred.
- Not entered: waveguide loss "4 dB and 2.5 dB" for TE / TM (p.5; no length unit, no method, no scope);
  thermo-optic coefficients dn/dT of PECVD SiN and SiO2 and their polynomial fits (registry gap, below); resonance
  shift 18-300 K (Fig. 2(c), nonlinear, no per-kelvin number printed); Fig. 3(b) simulated resonance sensitivities
  (nm/RIU to core / cladding index; bulk_sensitivity_nm_per_riu is defined for the surrounding analyte, not for the
  core); spectrometer resolution (setup). Fig. 5 is a literature compilation (cited).
- Fab / facility: empty. "The devices were fabricated" (passive, no org; D80b); authors at TU Delft (Kavli Institute
  of Nanoscience) and KTH; no facility acknowledged.
- Judgment calls: (4) Q values tied to the Fig. 2(a) 18 K spectra by sentence order; temperature left in the
  condition text, not in temperature_k. (5) Ellipsometry indices placed on a separate waveguide_platform row
  (refractive_index is not allowed on resonator); alternative: no index rows. (6) Heater row class
  phase_shifter.thermo_optic (atabaki2010 precedent) rather than a second resonator row; the heated ring's own
  dimensions are not stated and were not copied from the 140 um ring.

## pantouvaki2016 (JLT invited, imec 50 Gb/s active components): 6 components / 42 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_pantouvaki2016_fgc | fiber_chip_coupler.grating | 3 |
| cmp_lit_pantouvaki2016_ring_r5_highq | resonator.ring | 8 |
| cmp_lit_pantouvaki2016_ring_r5_lowq | resonator.ring | 8 |
| cmp_lit_pantouvaki2016_w_heater_ring_lowq | phase_shifter.thermo_optic | 3 |
| cmp_lit_pantouvaki2016_ge_pd1 | photodetector.ge_waveguide | 10 |
| cmp_lit_pantouvaki2016_ge_pd2 | photodetector.ge_waveguide | 10 |

- FGC: 4.5 dB per FGC at 1550 nm, platform average (per_coupler, mean, method unspecified, measured per D167).
- Rings (passive resonance of the High-Q / Low-Q depletion ring modulators): Q 9900 / 2200 at 0 V (q_loaded, C band
  inferred from the Fig. 5 resonances near 1551.5 / 1544.5 nm), extinction > 20 dB, FSR 19.3 nm (author_estimate:
  measured vs design not stated, D82a), R 5 um, 500 nm width, 150 nm etch, gaps 230 / 150 nm.
- W heater on the Low-Q ring: 305 pm/mW mean and 9 pm/mW std over 25 dies (measured), 63.3 mW per FSR
  (author_estimate: 19.3 nm / 0.305 nm/mW, FSR origin unstated).
- Ge PD-1 / PD-2: responsivity 0.98 / 0.86 A/W mean and 0.09 / 0.08 std at 1550 nm, -1 V (ref_plane unspecified);
  dark current 10.7 / 16.4 nA mean and 2.97 / 10.5 nA std at -1 V (PD-1 std from the Fig. 12(b) table; text "+/- 3");
  bandwidth PD-1 10 / 24 / 33 GHz at 0 / -1 / -2 V, PD-2 35 GHz at 0 V and > 50 GHz at -1 and -2 V (LCA limit);
  open eyes at 35 / 50 Gb/s at -2 V; Ge width 2 um, lengths 13.7 / 15.2 um.
- Not entered: all modulator metrics (rule 2): TW-MZM (VpiL 1.39 V cm, sigma 0.03 V cm over 14 dies, doped phase
  shifter loss 14.7 dB/cm, 0.378 / 0.275 fF/um, Vpi 10.8 V, IL ~2.2 dB, 22 / 27 GHz, 56 Gb/s), ring modulators
  (ME, TP, 1 dB BW, ER / IL at min TP, Table II C / R, EO bandwidth, energy per bit; summarized in the ring
  component notes), Ge / GeSi EAMs (Fig. 9(c), (d) wafer IL / ER, 13.8 / 12.8 fF, 220 / 280 ohm, > 50 GHz).
  pantouvaki2016 is not in the EO atlas: EO-atlas candidate (TW-MZM, two ring modulators, two EAMs). Fig. 9(a), (b)
  and Fig. 10 are "from [21], [22]" (authors' earlier papers; D259 / D408) and would be excluded there too. Si-Ge
  poly-Si tapers (no metric); PD contact pitch 0.9 / 0.6 um (no parameter); Table IV SNR (no parameter).
- Fab: `org_imec` on all 6 rows (imec's 200 / 300 mm platform named in the fabrication sentences, pilot-line
  acknowledged, all authors at imec; D455). process_name: rings / heater "imec 300 mm silicon photonics platform";
  FGC and PDs "imec silicon photonics platform (200 mm or 300 mm ...)" because the paper does not say which line made
  them. No facility.
- Judgment calls: (7) Ring passive Q / FSR / extinction entered as resonator.ring rows (orcutt2012, dong2009,
  buf2015 precedents) while all modulation metrics stay out. (8) FSR 19.3 nm entered on both ring rows (same
  geometry; the second mention ties it to the Low-Q ring explicitly). (9) PD bandwidth "> 50 GHz" entered for both
  -1 V and -2 V (text "at larger reverse bias"); Table IV prints only -1 V. (10) FGC 4.5 dB `measured` per D167 even
  though it is a platform average with no population stated.

## bogaerts2002 (JSTQE, PhC fabrication in SOI with 248 nm DUV): 1 component / 3 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_bogaerts2002_soi_slab_box400 | waveguide_platform.straight | 3 |

- Entered: simulated substrate-leakage loss of the TE slab mode of the 205 nm Si / 400 nm BOX wafer stack, "minimum
  loss of 6 dB/mm" -> 60 dB/cm, qualifier ge, simulated (D83f), 1550 nm; Si 205 nm, BOX 0.4 um (derived from 400 nm).
  row_kind design.
- Not entered: no optical measurement in the paper. Lithography / etch results are geometry only (rule 9): hole
  lattices 400-600 nm pitch, r/a 0.25-0.35, 300 nm (Fig. 4 caption 350 nm) holes at 500 nm pitch, PhC waveguide
  resist pattern 460 nm pitch / 280 nm holes, proximity effects (border holes -40 nm, inner corner -70 nm at 530 nm
  pitch), line-hole bias (incoupling waveguide ~50 nm narrower), Fig. 8 line width vs design (resist). Fig. 2 other
  curves (BOX / Si sweep) not read off; single-mode cut-off 268 nm (simulated, no parameter).
- Fab / facility: row is a design calculation, fab empty. "The fabrication was done at IMEC in Leuven" (p.4, DUV
  stepper at IMEC) applies to the PhC test structures, which have no row. Wafer supplier SOITEC (UNIBOND) in notes.
- Judgment call: (11) row_kind design for a calculated slab of the purchased wafer stack (the slab is not a patterned
  device); alternative: fabricated (D80e) with fab org_imec, or no row at all.

## Missing fab / facility orgs

None. Orgs used: `org_imec`, `org_smart_photonics` (both in the registry). Printed orgs without a fab / facility role:
Kavli Institute of Nanoscience, Delft University of Technology and KTH (elshaari2016 p.2 affiliations; both parents in
the registry, no fabrication place stated); Institute for Photonic Integration, TU Eindhoven (smit2019 p.3, registered
as `org_institute_for_photonic_integration`); IMEC Silicon Process Technology Division (bogaerts2002 p.1).

## Registry gaps

1. `thermo_optic_coefficient_per_k` (waveguide_platform / resonator / phase_shifter): material dn/dT of a named film
   of the component, measured from resonance shifts or by another stated method, temperature in temperature_k.
   Skipped: elshaari2016 PECVD SiN 2.51e-5 /K +/- 0.08e-5 and SiO2 0.96e-5 /K +/- 0.09e-5 at room temperature
   (p.2 Abstract, p.7 Sec. 2, Fig. 4(a), (b)); the 18 K values about tenfold lower (Fig. 4).
2. `index_sensitivity_nm_per_riu` (resonator): simulated resonance shift per index change of the core or cladding
   (which film in condition); bulk_sensitivity_nm_per_riu covers only the surrounding analyte. Skipped: elshaari2016
   Fig. 3(b) (p.6), about 370-385 nm/RIU (TE, core) and 180-195 nm/RIU (TE, cladding), 850-880 nm; simulated.
3. `contact_pitch_um` (photodetector): pitch of the metal contacts on the absorber. Skipped: pantouvaki2016 Ge PD-1
   0.9 um, PD-2 0.6 um (p.7 Sec. VI).
