# lit_509 batch report

Papers: lit:hayashi2011, lit:shimizu2022, lit:halioua2011, lit:chen2011f. verified_on 2026-12-08. Totals: 12
components, 47 metric rows, 7 attribute rows (chen2011f modulator). `merge_component_staging.py
data/_staging/components/lit_509 --dry-run`: 0 errors (the 5 duplicate warnings are on merged rows of other papers).

Page-1 titles match the source rows for all four: hayashi2011 "Design and fabrication of ultra-low crosstalk and
low-loss multi-core fiber" (Opt. Express 19(17) 2011); shimizu2022 "PPLN-Based Optical Parametric Amplification for
Wideband WDM Transmission" (JLT 40(11) 2022, invited); halioua2011 "Hybrid III-V semiconductor/silicon nanolaser"
(Opt. Express 19(10) 2011); chen2011f "Forty Gb/s hybrid silicon Mach-Zehnder modulator with low chirp" (Opt. Express
19(2) 2011). No correction or erratum. hayashi2011 is flagged garbled (pages 4, 7, 15, 16: equations); its Table 2 and
Sec. 3 values were checked on the p.12 render. Figure values for the other papers were read from the page renders
(shimizu2022 p.8-9, halioua2011 p.5 and p.9, chen2011f p.2-3 and p.5).

## lit:hayashi2011 (0 components / 0 metrics)

Sumitomo Electric paper on a 17.4 km, 7-core trench-assisted pure-silica-core transmission MCF. Not entered: a
transmission fiber is not a component row (the ryf2011 few-mode span ruling: fiber-only passive parts are in scope,
fiber spans are not; their loss would distort `waveguide_platform` benchmarks). If the coordinator wants the fiber as
a `waveguide_platform.straight` row (birks2012 MCF precedent, platform other, fab org_sumitomo_electric_industries
from "We fabricated an MCF", p.11, all authors Sumitomo Electric), the candidate values are:

- Attenuation per core 0.175-0.181 dB/km at 1550 nm (1.75e-6 to 1.81e-6 dB/cm, derived), 0.192-0.202 dB/km at
  1625 nm (Table 2) and over the C + L band (p.11 Sec. 3.1, Fig. 10); measured.
- MFD 9.72-9.88 um at 1550 nm, Aeff 78.2-81.3 um2, cable cutoff 1483-1550 nm, CD 22.1-22.2 ps/nm/km, slope 0.062,
  bend loss 0.010-0.011 dB/turn at R = 5 mm (1550 nm) and 0.019-0.022 dB/turn (1625 nm), PMD 0.044-0.205 ps/sqrt(km)
  (Table 2, p.12). Core pitch 45 um, cladding 150 um, coating 256 um (p.11).
- Mean neighbouring-core crosstalk after 17.4 km on a 140 mm bobbin: average -79.5 dB / maximum -77.6 dB at 1550 nm,
  -69.8 / -67.7 dB at 1625 nm; centre core from six outer cores -72.3 / -62.1 dB (p.12 Sec. 3.2). These are plotted
  in Fig. 12, whose caption credits the authors' OFC 2011 paper (ref. [17]); under the figure-attribution rule
  (sun2016 Fig. 14 precedent) they would stay out even with a fiber row. Bending-radius dependence (Fig. 13) and the
  10,000 km estimates (Fig. 14, also credited to [17]; crosstalk coefficients 2.41e-11 / 2.56e-10 per km per mm) are
  model extrapolations.
- Design table (Table 1) and Figs. 6, 8, 9 credit ref. [16] (OFC 2011) or are design.

## lit:shimizu2022 (3 components / 5 metrics)

Invited overview by NTT. Only Sec. V (new 4-port PPLN modules with a 1527.99 nm QPM centre, C / S inter-band
conversion) is the paper's own new result.

| component | class | metrics |
|---|---|---|
| cmp_lit_shimizu2022_ppln_module_1528_opa | amplifier.parametric | gain 16 dB at 1545 nm (SH pump 1.1 W), saturation output 24.9 dBm at 0.5 dB gain reduction |
| cmp_lit_shimizu2022_ppln_module_1528_converter | frequency_converter.sfg_dfg | QPM centre 1527.99 nm (author_estimate) |
| cmp_lit_shimizu2022_poldiv_opa_converter | frequency_converter.sfg_dfg | conversion efficiency 70.8 % (-1.5 dB, C -> S) and 100 % (0 dB, S -> C), derived |

Not entered:
- Sec. IV (inline OPA with 1545.32 nm QPM modules: >15 dB gain over 7.02 -> 10.54 THz, NF about 5 dB, PDG < 0.5 dB,
  gain transient Fig. 6, 45 mm waveguides, 41-ch 120 GBd transmission): the section opens "This section describes a
  fundamental demonstration ... [8]", the authors' own JLT 2021 paper; invited-review rule (tsuchizawa2005).
- 1.0 dB NF (ref. [43]), module development (ref. [36]), module size 66 x 24.6 x 12 mm (geometry only, module from
  [36]), all Sec. I-II literature values (Fig. 1 comparison, refs. [1]-[47]).
- Idler band 1497.09-1527.60 nm and conversion flatness +/-1 dB (Fig. 14): no parameter (registry gap below).
- SHG PPLN (about 500 mW pump at 1527.99 nm, about 200 mW SH per module): one SHG source feeds two modules or each
  module has its own is not stated, so no SHG efficiency row (sample identity unclear).
- C-S-C SNR standard deviations (0.158 / 0.142 vs 0.157 / 0.144): system-level, in notes.

Conflicts noted: text 16 dB / 1.1 W vs Fig. 12 caption 16.1 dB / 1 W; text CUT 1545.73 nm vs Fig. 15 label 1543.73 nm.

Fab / facility: org_ntt on all three rows ("we fabricated 4-port PPLN modules", p.8; all authors NTT Corporation,
two labs). No facility.

## lit:halioua2011 (6 components / 25 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_halioua2011_phc_wire_laser_w500 | laser.heterogeneous | threshold 17 uW absorbed (author_estimate) / 2 mW incident peak (measured); wire 550 x 255 nm, holes 177.5 nm, pitch 370 nm, cavity 450 nm, footprint about 5 um2 |
| cmp_lit_halioua2011_phc_wire_cavity_w500 | resonator.photonic_crystal | Q0 6100-50000 and 10000-30000 (author_estimate, rate-equation fit), bus 500 nm |
| cmp_lit_halioua2011_phc_wire_laser_w350 | laser.heterogeneous | threshold 29.6 uW absorbed (author_estimate); same geometry |
| cmp_lit_halioua2011_phc_wire_cavity_w350 | resonator.photonic_crystal | Qc 1800 (derived), FWHM 830 pm, resonance 1550 nm, bus 350 nm |
| cmp_lit_halioua2011_cavity_wg_coupling_series | resonator.photonic_crystal | Qc ranges 5000-32000 / 1500-7800 / 1400-3700 for 400 / 300 / 200 nm SiO2 |
| cmp_lit_halioua2011_cavity_to_soi_coupling | waveguide_platform.transition | coupling efficiency > 90 % best (author_estimate) |

Not entered:
- Emission FWHM 0.18 nm at 19.5 uW (spectrometer-resolution limited).
- Lasing range 1565-1596 nm over 400-650 nm cavity lengths (Fig. 2(c)): the introducing sentence cites the authors'
  JOSA B 2010 paper [21] and the sample (waveguide width, SiO2 thickness) is not identified; range in laser notes.
- Spontaneous emission factor 0.16-0.35 / 0.2-0.3 (registry gap below).
- "Around 20 %" low end of the coupling efficiency (Fig. 5(b) lowest point about 37 %, error bar to about 24 %) and
  the about 88 % lasing / non-lasing boundary (estimated boundary): notes.
- Model illustration Q0 = 10000 / Qc = 2000 (Fig. 3(c), theory); ~2 dB/cm SOI loss (refs. [4], [5]).

Fab / facility: org_epixfab on all six rows ("The SOI wafers were fabricated within the ePIXfab European silicon
platform", p.11); the first-person "we propose and fabricate" (abstract) spans CNRS LPN Marcoussis and Ghent
University, so no author org (zhang2023f two-org precedent). No facility (Remy Braive thanked for etching help, no
org named).

## lit:chen2011f (3 components / 17 metrics / 7 attributes)

| component | class | metrics |
|---|---|---|
| cmp_lit_chen2011f_mod_mzm | modulator.mzm | VpiL 0.24 V cm (2.4 V-mm), Vpi 4.8 V derived, static ER 20 dB, 30 dB/cm optical loss (author_estimate), 27 GHz at -3 V, RF loss 90 dB/cm at 40 GHz, 620 fF (author_estimate), dynamic ER 15.4 / 11.4 dB at 25 / 40 Gb/s, 25 and 40 Gb/s NRZ, 4 Vpp, La 500 um, mesa 4 um |
| cmp_lit_chen2011f_iii_v_si_taper | waveguide_platform.transition | 1.5 dB per III-V/Si taper (author_estimate) |
| cmp_lit_chen2011f_mzi_switch_2x2 | switch_fabric.other | rise < 20 ps (20-80 %), fall < 17 ps |

Attributes: eo_material inp_mqw, eo_effect qcse, integration wafer_bonded_iii_v, electrode_type cl_twe, drive
series_push_pull, vpi_convention mzm_single_arm, modulation_format.

Not entered:
- Earlier device of ref. [8] (15 GHz, 25 Gb/s, 10 dB ER, 2.4 V-mm) and the previous-design 13 dB/mm RF loss of
  Fig. 3(a) (same figure, earlier device).
- Chirp about -0.75 over 0-5 V (Fig. 4(b); abstract prints 0.75 unsigned), 6 ohm series resistance, 60 Mohm isolation
  impedance of a 10 um section, fill factor 80 % (fill_factor not allowed on modulator): registry gaps / notes.
- Power penalty < 0.5 dB at 1e-10 BER (link-level).

Conflict noted: dynamic ER at 25 Gb/s 15.4 dB (text p.6) vs 15.5 dB (Fig. 5(a) caption); entered 15.4.

Fab / facility: fab org_ucsb (borderline, see judgment call 5), facility org_ucsb_nanofabrication_facility ("A
portion of this work was done at the UCSB nanofabrication facility", p.6). process_name empty ("hybrid silicon
platform [9]" is not a named process).

## Judgment calls for the auditor

1. hayashi2011 0 rows (transmission fiber out of scope, ryf2011 span ruling); birks2012 entered a short MCF inside a
   lantern device, so the coordinator may prefer a fiber row; candidate values and the Fig. 12 attribution issue are
   listed above.
2. shimizu2022 Sec. IV excluded as a whole under the invited-review rule (section-opening sentence cites the authors'
   own [8]), including the Fig. 6 gain-transient and Fig. 8 PDG measurements whose sentences carry no citation.
3. shimizu2022: one module type in two classes (amplifier.parametric for gain / saturation, frequency_converter for
   the QPM centre); the polarization-diverse OPA is a separate assembly row with fab org_ntt ("our OPA"; the modules
   are first-person fabricated, the assembly is not described). QPM centre 1527.99 nm entered as author_estimate
   (design vs measured not stated). Conversion efficiencies from dB to % derived; reference plane not stated.
4. halioua2011 fab org_epixfab on the hybrid rows (SOI wafers from ePIXfab, III-V processing by authors at two orgs;
   agazzi2010 / laer2015 precedents). Series rows: Qc ranges over waveguide width in one resonator row (three metrics
   by SiO2 thickness) and the coupling efficiency as `waveguide_platform.transition` (coupling_efficiency_pct is not
   allowed on resonator or laser). Qc 1800 and the series `derived` (coupled-mode extraction from a measured
   linewidth); Q0 and efficiencies `author_estimate` (literature / FDTD inputs). The thresholds are peak absorbed
   powers estimated with assumed factors (`author_estimate`); the 2 mW incident peak is `measured`. 1550 nm inferred
   from the stated QW emission wavelength where the cavity resonance is not printed.
5. chen2011f fab org_ucsb from "we needed to develop a new process that has improved isolation" (own-process clause);
   a stricter reading ("we developed" alone is not enough) would leave fab empty and keep only the facility.
6. chen2011f: one modulator row (Vpi from single-arm dc bias, data with series push-pull slotline drive); Vpi 4.8 V
   derived from 2.4 V-mm / 0.5 mm (Fig. 2(b) minimum near 4.7 V). 3 dB/mm and 1.5 dB per taper `author_estimate`
   (split of unstated origin). Switch row for the rise / fall times (single switch element).

## Registry gaps (skipped value, locator, proposed definition)

- `conversion_bw_nm` (frequency_converter): idler band over which a wavelength converter copies the input band, e.g.
  1497.09-1527.60 nm for a 1528.38-1560.20 nm input (shimizu2022 p.8 Fig. 14); and `conversion_ripple_db`: flatness
  of the conversion efficiency across that band, +/-1 dB (same locator).
- `spontaneous_emission_factor` (laser): fraction of spontaneous emission into the lasing mode, beta, from a
  rate-equation fit (halioua2011 p.9: 0.16-0.35, 0.2-0.3).
- `chirp_alpha` (modulator): small-signal chirp parameter, sign as printed, bias range in condition (chen2011f p.5
  Fig. 4(b): about -0.75 over 0-5 V).
- `series_resistance_ohm` widened to modulator (chen2011f p.4: 6 ohm equivalent-circuit value); `fill_factor` widened
  to modulator for loaded-section fill factor L / Lp (chen2011f p.3: 80 %).
- For a fiber row if hayashi2011 is ruled in: `chromatic_dispersion_ps_per_nm_km`, `cable_cutoff_nm`,
  `pmd_ps_per_sqrt_km`, `bend_loss_db_per_turn` (Table 2 p.12).

## Missing orgs

None for fab / facility roles (org_ntt, org_epixfab, org_ucsb, org_ucsb_nanofabrication_facility, and
org_sumitomo_electric_industries for the hayashi2011 candidate exist). halioua2011 prints "Laboratoire de Photonique
et de Nanostructures, CNRS-UPR20" (p.1 affiliation; author org only, not entered): the registry has
org_cnrs_laboratory_for_photonics_and_nanostructures without that French-name alias.
