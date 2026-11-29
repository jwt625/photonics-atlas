# lit_331 batch report

Distilled 2026-11-29. Papers: lit:mohanty2020, lit:dulkeith2006, lit:gorin2008.
Result: 9 component rows, 53 metric rows; `merge_component_staging.py --dry-run`: +9 components, +53 metrics,
0 errors (no warnings on lit_331 rows). `garbled_text_layer` false for all three; figure values checked on the page
renders. No existing rows for these sources in `data/components/`. None is another paper, a correction or an erratum.
No modulator metrics (rule 2 not triggered). These papers were picked because other papers cite them in benchmark
tables; only what each paper reports itself is entered (rules 1 and 3).

## lit:mohanty2020 (arXiv 1805.11663 v1; listed as Nature Biomedical Engineering 2020)

Page-1 check: the cached text is the arXiv preprint titled "A Reconfigurable Nanophotonics Platform for
Sub-Millisecond, Deep Brain Neural Stimulation". Authors on p.1: A. Mohanty, Q. Li, M. A. Tadayon, G. Bhatt, E. Shim,
X. Ji, J. Cardenas, S. A. Miller, A. Kepecs, M. Lipson (Columbia, Cornell, Cold Spring Harbor Laboratory, Rochester).
The source row title is the journal title ("Reconfigurable nanophotonic silicon probes for sub-millisecond deep-brain
optical stimulation"); `source.json` links this arXiv id to the journal DOI, and the preprint describes the same
work (8-beam 473 nm SiN probe with a switching network, deep-brain optogenetic stimulation). The registry row has no
author list, so the journal author list was not compared. **The preprint may
differ from the journal version** (values, figures, supplementary data); only the preprint was read, and every
component note says so.

Components: 2, metric rows: 19. Fab empty, facilities `org_cornell_nanoscale_facility` +
`org_advanced_science_research_center_nanofabrication_facility` (p.14 Acknowledgements).
- `cmp_lit_mohanty2020_mzi_switch_473` (`switch_fabric.other`, `sin`): extinction 17 dB (about 50:1), switching power
  ~30 mW (`p_pi_mw`), switching time constant 20 us (exponential fit, `thermal_time_constant_us`), all at 473 nm (p.3,
  Fig. 2 p.16); geometry 6 (350 nm width, 200 nm SiN, 5 um BOX, 0.66 um top oxide derived, 300 um heater, 100 nm Pt).
- `cmp_lit_mohanty2020_grating_emitter_473` (`free_space_emitter.grating_emitter`, `sin`): divergence 2.2 deg
  transverse and 3.75 deg along propagation (p.4, near-field imaging); geometry 8 (260 nm pitch, 0.5 duty cycle,
  20 x 20 um, emitter spacing 125 / 80 um as printed, 8 emitters, 200 nm SiN).

Judgment calls:
- Single 1x2 switch = `switch_fabric.other` (D158). Full port-1 to port-2 conversion power entered as `p_pi_mw`
  (fang2011 / chang2020 precedent); the paper calls it "switching power" and does not say pi (noted).
- Switching time: the 20 us is an exponential-fit time constant (Fig. 2(b) caption), so `thermal_time_constant_us`,
  not `rise_time_us`; `measured` (fit of own data, D80a). Abstract "< 20 us" in notes.
- Fab empty: A.M. fabricated the probe (author contributions) and holds Columbia + Cornell affiliations; work was
  performed "in part" at CNF and back-end processing "in part" at ASRC CUNY, so no unambiguous fabricating org
  (D83c, D433 hiratani2024, merged ji2017 precedent of the same group). Coordinator may prefer
  `org_cornell_university` under D83c.
- Whether the characterized switch is on the implanted probe or a separate chip is not stated: `test_structure`
  empty.

Values not entered and why:
- 50:50 MMI splitters, L 12.6 um x w 1.2 um (p.19 Supp. 1): no measured MMI value (only a simulated field map);
  MMI geometry is not a `switch_fabric` parameter; geometry-only items are not rows (rule 9). In switch notes.
- Horn-taper fiber input and 700 nm routing waveguides (p.7): no performance value, no rows.
- 1x8 switching network (7 switches): no network-level metric (Supp. Movie 1 "low cross-talk" has no number).
- Emission direction "near 90 deg" / "perpendicular to the probe" (p.4, p.7): design statement, angle reference not
  defined; not entered as `emission_angle_deg`.
- Grating span about 1 mm (p.7), power density ~15 mW/mm2 at 100 um (p.4), dn/dT ~4e-5 /K (p.3), sub-mW future
  heaters (p.5, outlook): no parameter / not a device result.
- In vivo spike latency, jitter, fidelity: biology, out of scope.

Missing orgs: none (all registry ids exist).

## lit:dulkeith2006 (Optics Express 14(9), 2006)

Page-1 title matches the source row. Components: 2, metric rows: 9. Fab `org_ibm_watson` ("Wafer processing is
carried out on a standard CMOS line at the IBM Watson Research Center", p.4 Sec. 2; vlasov2004 / mcnab2003
precedent); SOITEC as wafer supplier in notes; no facility; no `process_name` (generic "standard CMOS line").
- `cmp_lit_dulkeith2006_si_wire_525x226` (`waveguide_platform.straight`, `soi_strip`): group index TE ~4.16 at
  1270 nm and ~4.37 at 1631 nm, TM ~5 over 1250-1350 nm and ~4 near 1500 nm (wavelength inferred from Fig. 3 and
  p.7); width 525 nm and Si 226 nm (SEM, `measured`), 1 um BOX, 6 um bend radius.
- `cmp_lit_dulkeith2006_dc_3db_mzi` (`splitter.directional_coupler`): MZI fringe depth > 25 dB over 1550-1600 nm TE
  as interferometer extinction (D74).

Judgment calls:
- Group index from the authors' formula on their measured fringes with the design dL = 80 um: `derived` (D80a; the
  merged ring-FSR group-index rows, e.g. lu2018, kervazo2025, are `derived`).
- TM "~4": no wavelength printed; 1500 nm entered with `wavelength_inferred` (Fig. 3 last TM points, p.7 statement
  that TM cannot be evaluated above 1500 nm).
- Bend radius 6 um put on the waveguide row (the bends sit in the MZI arms; `min_bend_radius_um` "smallest bend
  radius used").

Values not entered and why:
- GVD D_mean ~4400 ps/(nm km) at 1550 nm (range 3700-4900; p.7, Fig. 4, abstract) and TOD 0 +/- 50 ps/(nm2 km)
  (p.7): no dispersion parameter (D81 / D250 deferred). This is the paper's headline and the value benchmark tables
  most likely cite; see registry gap 1.
- Frequency response flat within < 1 dB up to at least 35 GHz, 25 Gb/s eye through the 4 mm waveguide (p.8-9,
  Fig. 5): no parameter.
- Measured TE / TM cutoff wavelengths (Fig. 1(b) points): no parameter, values only as plot points.
- MZI FSR ~3 nm (p.7): `fsr_nm` is not allowed for splitter; the MZI itself is a test interferometer, not a WDM part.
- 11 dB total setup loss including the waveguide (p.4): setup value, couplers and fiber optics included.
- DC design (3-dB TE at ~1550 nm; detail in the authors' ref. [20]): design statement only, in notes.
- Polymer SSCs: cited ref. [18], no own value. Model results (PW, FDTD, EME, BPM; Sellmeier D_mat): simulated
  benchmarks, not entered.

Missing orgs: none.

## lit:gorin2008 (Optics Express 16(18), 2008)

Page-1 title matches the source row. Components: 5, metric rows: 25. One `waveguide_platform.other` row per Table 1
film (HF-PECVD n = 1.95 / 1.86, LF-PECVD n = 2 / 1.96 / 1.89), platform `sin`, each with TE propagation loss at 473,
532 and 633 nm (Table 1, scattered-light CCD scan, exponential fit, `measured`, method `direct`), 200 nm design
thickness and 2 um thermal oxide. Fab empty (passive deposition / fabrication sentences; all authors at Universite de
Sherbrooke is not enough, D80b). No acknowledgments, no facility.

Judgment calls:
- Planar slab films with prism coupling: `waveguide_platform.other` (merged bonneville2020 / lin2026a slab precedent),
  not `straight`.
- "> 10 dB/cm" entered as 10 `gt` (HF n = 1.95 and LF n = 2 at 473 nm).
- LF n = 1.96 at 633 nm entered as 0.1 `lt`: Table prints 0.1, p.8 says "below 0.1 dB/cm ... under our instrument
  noise floor". The other printed 0.1 values (HF n = 1.86 at 633 nm, LF n = 1.89 at 532 and 633 nm) are entered as
  printed with a note that 0.1 dB/cm is the stated noise-floor level (the paper says "below" only in the LF 633 nm
  sentence).
- Conflicts (D417, Table 1 followed): p.8 text gives LF 1.04 dB/cm at 473 nm "at n = 1.97" (Table: n = 1.96); Fig. 4
  caption labels both examples n = 1.96, while the 4.3 dB/cm HF value is n = 1.95 in Table 1 and p.8; red wavelength
  printed 632 nm in text / Fig. 2 and 633 nm in Table 1.
- Film thickness 200 nm is the FimmWave optimum (p.3); the deposited thickness is not printed otherwise.
  `design_target` with that note; drop if the coordinator reads it as not stated.

Values not entered and why:
- Fig. 5 TE / TM loss vs gas ratio and the Fig. 6 points of films not in Table 1 (HF n ~1.82, ~1.90, ~1.955; LF
  ~1.885, ~1.898, ~1.907): film identity only from plot positions (gas ratio vs index mapping not given), so not
  entered (D156 / D159). TM losses exist only in Fig. 5.
- Bounds over film families ("< 1 dB/cm up to n = 1.9" HF, "< 0.65 dB/cm up to n = 1.9" LF, p.8): family-level
  statements, not tied to one film (D254).
- Refractive index, absorption coefficient, RTA effect (Figs. 1-3): material properties, no registry parameter.
- Waveguide length ~1.1 cm (p.6): measurement span only.

Missing orgs: none.

## Registry gaps

1. Waveguide dispersion: `gvd_ps_per_nm_km` (dispersion parameter D, ps/(nm km), waveguide_platform, wavelength
   required; sign as printed) and possibly `tod_ps_per_nm2_km`. Skipped: dulkeith2006 D_mean ~4400 ps/(nm km) at
   1550 nm TE (p.7, Fig. 4), range 3700-4900; TOD 0 +/- 50 ps/(nm2 km) (p.7). D81 / D250 deferred dispersion; this
   paper is a cited dispersion benchmark, so it is a concrete skipped value.
2. `fsr_nm` for splitter (unbalanced-MZI fringe period): dulkeith2006 ~3 nm (p.7). Low priority.
