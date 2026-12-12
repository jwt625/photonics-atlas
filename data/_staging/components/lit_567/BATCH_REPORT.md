# lit_567 batch report

Date: 2026-12-11. Papers: lit:todaro2021, lit:takagi1992, lit:sharma2020, lit:zadka2018, lit:dainesi2000.
Output: 19 components, 122 metric rows, 7 attribute rows (`component_attributes.csv`, for the one modulator row,
following the modulator rules). Validation: `merge_component_staging.py data/_staging/components/lit_567 --dry-run`
-> errors 0 (the 5 warnings it prints are on already-merged rows of other papers).

Page-1 titles checked against the source rows: all five cached texts are the registered papers.

## lit:todaro2021 (trap-integrated SNSPD, 1 component / 10 metrics)

- `cmp_lit_todaro2021_trap_snspd` photodetector.snspd: SDE 48(2) % measured (rf on, bias 4 uA, 313 nm, p.3);
  65(5) % rf-off maximum derived (measured SDE x measured rf-off / rf-on bright-count ratio, p.3 / p.15);
  72 % absorption probability simulated (RCWA / FEA, normal incidence, p.8 / p.14); switching current ~8.9 uA
  (3.45 K, p.3); dark counts < 1e-2 per 200 us window -> < 50 Hz derived (includes stray room light, p.3);
  geometry 8 nm MoSi, 110 nm wires on 170 nm pitch (both rescaled, derived), 22 x 20 um area (440 um2 derived),
  134 nm SiO2 (rescaled, derived).
- `garbled_text_layer` (pages 4, 15): values taken from clean pages 3 and 8; the p.15 values (65(5) % method,
  oxidation 72 -> 65 %) were read from the page render.
- Not entered: Tc 5.2 K (p.2; registry gap, see below); nanowire inductance 2.2 uH (p.10; gap); rf-limited
  maximum bias 5.3 / 4.8 uA and the 3.6 uA reduction (not a critical current); 17 % bright-count drop with rf;
  ~1 ns pulse rise time; 2.0(1) % collection fraction and NA 0.32 (geometry calculation); readout fidelity,
  heating rates, SNSPD / PMT count ratios (system results); Fig. S7 angle / polarization AP map (figure only).
- Fab / facility: fab org_national_institute_of_standards_and_technology ("The device was fabricated in the
  Boulder Microfabrication Facility at NIST", p.5; two NIST authors "designed and fabricated the trap chip"),
  facility org_boulder_microfabrication_facility (shared facility named as the place of fabrication: both roles,
  chiles2017 precedent).
- Judgment calls: platform empty (surface-normal free-space detector, no waveguide; hu2009 precedent). SDE entered as
  quantum_efficiency_pct with ref_plane chip and the SDE definition in condition (snspd precedent). Temperature not
  set on the SDE rows (cryostat drifted 3.45-3.57 K; SDE data at the higher end, unspecified).

## lit:takagi1992 (silica PLC directional couplers, 12 components / 81 metrics)

- Fabricated (fab org_ntt: "We fabricated four types ..." p.5, all authors at NTT Opto-electronics Laboratories,
  alias of org_ntt): US (S 3.0 um, L 4.9 mm; IL 0.4 dB), UA (8.0 / 6.0 um, S 3.0 um, L series 0.6-1.5 mm; IL 0.7 dB),
  PT 50 % (B 6.0, S 4.0, L 1.8 mm; 50 +/- 7 % over 1.3-1.6 um), PT 25 % (B 5.0, S 3.0, L 0.9 mm; 25 +/- 3 % over
  1.3-1.55 um), NS 75 % (B 6.0, S 4.5, L 1.2 mm; 75 +/- 5 % over 1.2-1.55 um), NS 10 % (B 6.0, S 3.0, L 1.5 mm;
  10 +/- 5 % over 1.3-1.55 um); fiber butt facet (0.1 dB/point, author_estimate per_facet, loss breakdown); S-bend
  (about 0.4 dB, author_estimate, scope unspecified).
- Design rows (BPM, simulated, fab empty): PT 50 % (B 6.2, S 3.1; 50 +/- 10 %), PT 25 % (B 4.8; 25 +/- 3 %),
  NS 75 % (S 3.7; 75 +/- 5 %), NS 10 % (S 2.2; 15 +/- 5 %).
- "x % +/- y %" entered as split_ratio_pct value..value_max, statistic range, wavelength_nm..wavelength_max_nm;
  measured ranges `derived` (rewritten from the printed +/-, cabanillas2021 precedent), BPM ranges `simulated`.
- All dimensions rescaled (um -> nm, mm -> um) are `derived` with the printed value in notes.
- Not entered, and why:
  - UA 50 % +/- 5 % at L = 0.9 mm (p.6): the Fig. 3(b) caption attributes the result to refs. [12], [13] (the
    authors' earlier work); the text layer prints +/- 3 %, the render +/- 5 %.
  - PT 1.2 dB and NS 1.1 dB insertion losses (p.10): two fabricated designs per type, which one was measured is not
    stated; values put in component notes on both rows of each type.
  - US Fig. 1(b) sinusoidal 0-100 % response: no single printed value. UA BPM design (S 3.5 um): no printed value.
  - Propagation loss "less than 0.1 dB" (p.10): a total, not per length.
  - TE-TM coupling-ratio difference < 0.5 % (p.10): registry gap.
- Text-layer issues resolved from renders: US L = 4.9 mm (text layer "1.9" in the caption), UA +/- 5 %.
  NS 10 % range printed both as 1.3-1.55 um (result sentence, caption) and 1.2-1.55 um (later sentence, p.9):
  1.3-1.55 um entered, inconsistency in notes.
- Platform `silica` (SiO2-TiO2 core, Delta 0.25 %); process_name empty (FHD + RIE is a generic process
  description, no named process).

## lit:sharma2020 (review, 0 components)

- "Review of Recent Progress on Silicon Nitride-Based Photonic Integrated Circuits" (IEEE Access 2020): every
  device value is cited from other works (e.g. the 0.089 deg divergence is zadka2018, -1.75 dB / -2.29 dB grating
  couplers from refs. [83] / [84]); Table 1 is a comparison table. Nothing entered.

## lit:zadka2018 (SiN-overlay grating emitters on Si, 2 components / 18 metrics)

- `cmp_lit_zadka2018_grating_apodized`: beam divergence 0.089 deg measured (p.6, Fig. 4(c)); duty cycle 0.5-0.85
  (design range); geometry (1 mm length, 650 nm period, 450 nm x 250 nm Si, 120 nm SiN etch, 3 um BOX, 1 um clad).
- `cmp_lit_zadka2018_grating_constant`: 0.096 deg measured (p.6, Fig. 4(a)); duty cycle 0.65 from the Fig. 4(a)
  panel title (extracted_from_figure); same geometry.
- Not entered: simulated grating strength vs etch depth / SiN thickness and the 70x sensitivity ratio (Fig. 1(a));
  strength vs duty cycle (Fig. 2(a)); super-Gaussian design (order 7, w0 0.5 mm; design input); SiN index 1.99 at
  1550 nm (refractive_index is not allowed for free_space_emitter: registry gap); 8 nm Al2O3 etch stop (no
  parameter for this class); Fig. 5 coupling-length comparison (calculation).
- Measurement wavelength not printed: band unspecified with a note on both divergence rows. Divergence level
  (FWHM or other) not stated: noted in condition.
- Fab / facility: fab org_columbia_university (first-person "We fabricate this platform", p.4; all six authors list
  Columbia, two also Cornell; miller2019 / coratozanarella2023 precedent), facility
  org_advanced_science_research_center_nanofabrication_facility ("performed in part at the CUNY Advanced Science
  Research Center NanoFabrication Facility", p.7). Judgment call: phare2018 (same group) left fab empty; flag for
  the auditor if the coordinator prefers empty.
- Platform si_sin_multilayer (zhang2018c SiN-assisted Si grating precedent).

## lit:dainesi2000 (SOI carrier-injection MZI, 4 components / 13 metrics + 7 attributes)

- `cmp_lit_dainesi2000_mod_mzi` modulator.mzm: Vpi 2.06 V (forward drop at the 102 mA pi-shift current, single arm
  driven, measured), VpiL 0.229 V cm (derived, 2.06 V x 0.111 cm), bandwidth > 10 MHz (0.01 GHz gt, current-source
  limited, rescaled -> derived), IL about 8.5 dB fiber to fiber (1300 nm inferred), length 1110 um, rib width.
  Attributes: silicon_plasma_dispersion, plasma_dispersion, monolithic, lumped, single_ended, mzm_single_arm,
  substrate SIMOX SOI.
- `cmp_lit_dainesi2000_rib_wg` waveguide_platform.straight: about 1.5 dB/cm at 1300 nm (from fiber-to-fiber losses
  of a straight guide, measured, method unspecified); W = h = 10 um, slab 6 um (r = 0.6, derived).
- `cmp_lit_dainesi2000_fiber_butt_facet` fiber_chip_coupler.edge: coupling efficiency up to 92 % (calculated overlap
  with SMF LP01, simulated, 1300 nm inferred).
- `cmp_lit_dainesi2000_to_metal_wg` phase_shifter.thermo_optic (test structure): thermo-optic bandwidth 100 kHz
  (definition not stated), 1 mm metal layer.
- Not entered: plasma-dispersion efficiency 8.83 pi A^-1 mm^-1 and pi-shift current 102 mA (registry gap);
  thermal dissipated power about 210 mW and the 0.5 pi thermo-optic counter-shift (no modulator power parameter;
  notes); 25 % carrier-absorption loss at 150 mA on a straight phase modulator (Fig. 5; no parameter); 3.2 dB
  Fresnel / 3 dB propagation split of the 8.5 dB (loss budget, origin not stated; notes); theory Eq. (3), MEDICI
  0.85 V, the 1.66 K / 0.458 pi thermal estimate; BESOI projections (0.2 dB/cm, 0.4 dB).
- Fab / facility: empty on all rows (no fabrication statement naming the authors or an org; all authors at EPFL
  laboratories; no acknowledgment section).
- Judgment calls: modulator row created (paper reports device-level Vpi / bandwidth / IL of its own); no EO atlas
  row exists for dainesi2000, so host_device_ids empty. Vpi of a current-driven injection device taken as the
  printed voltage drop at the pi current. Measurement wavelength of the MZI is not printed; 1300 nm inferred only on
  the loss rows (required condition), v_pi_v left without wavelength.

## Missing orgs

None: all fab / facility orgs exist in the registry (org_ntt via alias "NTT Opto-electronics Laboratories";
org_national_institute_of_standards_and_technology; org_boulder_microfabrication_facility; org_columbia_university;
org_advanced_science_research_center_nanofabrication_facility).

## Registry gaps (value + locator + proposed definition)

1. `transition_temperature_k` (photodetector): superconducting transition temperature Tc of the detector film;
   todaro2021 5.2 K (p.2).
2. `kinetic_inductance_nh` (photodetector): total nanowire inductance of an SNSPD (method in condition);
   todaro2021 2.2 uH = 2200 nH from the pulse decay time (p.10).
3. `split_ratio_pdl_pct` (splitter): difference of the coupling ratio between TE and TM launch, percentage points;
   takagi1992 < 0.5 % (p.10).
4. `phase_efficiency_rad_per_a_mm` or `i_pi_ma` (modulator): current-driven phase efficiency / current for a pi
   shift of carrier-injection devices; dainesi2000 8.83 pi A^-1 mm^-1, 102 mA (p.3 Eq. (5)).
5. `refractive_index` allowance for free_space_emitter; zadka2018 PECVD SiN 1.99 at 1550 nm (p.5).
