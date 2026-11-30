# lit_345 batch report

Papers: lit:arrazola2021 and lit:wu2021a (arXiv preprints of the Nature / Nature Communications works, accepted as the
same works per D433), lit:dong2009 and lit:dong2010b (Optics Express, open access).
Page-1 titles match the source rows; no correction / erratum files; no garbled text layers.
Result: 12 components, 64 metric rows. `merge_component_staging.py data/_staging/components/lit_345 --dry-run`:
+12 components, +64 metrics, 0 errors (the two WARN lines are about merged rows of other papers).
verified_on 2026-11-29. Registry: the D851 parameters were checked; none of the gaps below is covered by them.

| paper | components | metric rows |
|---|---|---|
| arrazola2021 | 6 | 16 |
| wu2021a | 2 | 11 |
| dong2009 | 1 | 13 |
| dong2010b | 3 | 24 |

## arrazola2021 (Xanadu X8 programmable nanophotonic chip)

Components: `squeezer_ring_r113` (resonator.ring, 6), `mmi_bs` (splitter.mmi, 1), `to_ps_coil` (phase_shifter.thermo_optic, 1),
`interferometer_4x4` (switch_fabric.mzi_mesh, 6), `sin_waveguide` (waveguide_platform.straight, 1), `edge_coupler_uhna7`
(fiber_chip_coupler.edge, 1).

- Fab `org_ligentec` on all on-chip rows: "fabricated ... on a dedicated wafer run through a commercial service offered by
  Ligentec SA" (p.2-3). No process / PDK name printed (process_name empty). No facility statement.
- Ring: Q_L ~7e5 `measured` (method not stated); 275 MHz FWHM `derived` (printed as "corresponding to" the Q, D80a);
  FSR 200 GHz `author_estimate` (design: "radius is chosen ... corresponding to", D82a). Wavelength: C band inferred from the
  1554.9 nm pump and signal / idler at +/-600 GHz (p.9).
- Loss-budget terms (p.13) entered `author_estimate`, method loss_breakdown: MMI 0.2-0.4 dB and phase-shifter coils
  0.35-0.55 dB "per layer" (scope `unspecified`: the paper's "layer" is not defined as one component; per_component would be
  a guess), interferometer about 3 dB (per_component, of the ~8 dB system loss), straight waveguide 0.2 dB/cm.
- Interferometer: ~1 W typical power and ~18 dB extinction of the "effective 50/50 beam splitter" `author_estimate`
  (no measurement shown); 0.4 cm2 area -> footprint_um2 4e7 `derived`.
- Edge coupler: average coupling efficiency ~70 % to glued UHNA7 V-groove arrays, `measured`, scope per_coupler, method
  unspecified (judgment: "resulting in an average coupling efficiency"; isolation method not stated). Fab is the chip's
  (Ligentec); the fiber attach has no named maker (D450).
- Not entered: escape efficiency ~75 % / 1.2 dB (registry gap); g(2) 1.81(4), NRF 0.86(1), ~8 dB effective squeezing,
  mean photon number ~1.4 (quantum-source / system metrics, D250); total pump rejection > 100 dB and filter stack ~2 dB
  (off-chip fiber filter stack, system level); MMI "splitting ratio constant to within 1%" (absolute vs relative 1 %
  ambiguous, D159 analogue, in notes); AMZI pump-rejection filters (no stand-alone value, no row); pump MMI tree (no
  value); all scalability projections (0.008 / 0.06 / 0.068 dB per layer, 3.4 dB, 0.17 dB/cm, 120 W, 2450 phase
  shifters); 0.055 dB/cm (ref. [51], rule 3).
- Judgment call: TES detectors (QE > 95 %, NIST co-authors) not entered: readout equipment of the apparatus with a stated,
  not characterized, spec (rule 13); coordinator may rule otherwise under D155.

## wu2021a (GST phase-gradient metasurface mode converter, multimode photonic CNN)

Components: `pmmc` (mode_converter.converter, 10), `gst_metasurface` (phase_shifter.phase_change, 1; actuator row of the same
metasurface, D396 / chen2023c precedent, holding n_levels = 64 at 1555 nm).

- Fab empty: passive fabrication sentences, no org named; authors at the University of Washington and University of
  Maryland (D80b). Acknowledgment: funding only.
- IL 0.9 dB (TE0, aGST, best, 1575 nm) and ~7 dB (TE1, cGST) scope `de_embedded` (fibers and GCs removed by calibration),
  method reference_structure. The ~7 dB is the p.9 statement; p.5 prints ~-6.5 dB for the same state (D417 note).
  Switching ER ~16 dB (text; caption ">16 dB"), band 1540-1580 nm inferred from the Fig. 2(d) axis.
- Not entered: mode purity beta_TE0 > 80 % / beta_TE1 > 85 % (registry gap); TE1 generation "<-10 dB" in aGST
  (contradicted by the Fig. 2(d) aGST TE1 trace at about -8 to -9 dB); GST indices 4.7 / 7.5 (literature values, ref. 40);
  OCNN accuracy (91 / 100), 25 TOPS/mm2 projection, ~1 kHz speed (system level); mode selector, Y-junctions, GCs (no
  stand-alone values).
- period_nm 400 = the printed design step dx of the phase gradient (judgment: entered as the antenna step, condition says so).

## dong2009 (Kotura reverse-biased Si ring modulator)

Component: `ring_r15_pn` (resonator.ring, soi_rib, 13): Q ~14500 (`measured`, "estimated" from the spectra), ER > 15 dB,
18 pm/V resonance shift (EO-atlas candidate, chen2014a precedent), geometry (R 15 um, gap 180 nm, 500 x 250 nm rib, 50 nm
slab, 3 um BOX, 1.2 um oxide, ~1000 um2 footprint). Wavelength 1551.8 nm inferred from Fig. 2(a).

- Fab `org_kotura`, borderline (D84b): acknowledgment thanks two Kotura staff "for their work in fabricating of the
  device" (p.7); the fabrication paragraph is passive.
- EO-atlas candidates, not entered (rule 2, xu2007a precedent): Vpp 2 V; EO 3-dB bandwidth 11 GHz measured (-1 V) and ~13 GHz
  calculated; modulation depth 6.5 dB at 2 dB IL (1551.84 nm), ~12 dB at ~3 dB IL; V*Lpi ~1.5 V cm; 50 fJ/bit (1/4 C Vpp^2,
  C ~50 fF measured); contact resistance 55 ohm; DC current < 1 nA; 5 / 10 Gb/s eyes with ~8 dB ER; ~0.1 nm working
  spectrum width. Table 1 other columns are cited works (rule 3).

## dong2010b (Kotura low-loss shallow-ridge Si waveguides)

Components: `shallow_ridge_w2um` (waveguide_platform.straight, soi_rib, 15), `facet_taper_lensed_fiber`
(fiber_chip_coupler.edge, 3), `double_level_taper_l10` (waveguide_platform.other, row_kind design, 6).

- Loss: 0.274 dB/cm mean and 0.008 dB/cm std over 1530-1565 nm, 0.281 dB/cm at 1550 nm (fit), 0.299 dB/cm wafer mean of
  9 chips; all cutback, TE, `measured`. Simulated neff ~2.9, ng ~3.7, confinement ~84 %, 90-degree bend at R 100 um
  < 1e-4 dB.
- Coupler: cutback intercept 14.5 dB (Fig. 3(b) fit label) entered as a two-facet total, scope fiber_to_fiber, excludes
  propagation (wu2015 precedent); lensed fibers ~3.0 um beam; facet tapers 3.0 um tip, 150 um long.
- Double-level taper: simulation only (RSoft BPM), < 0.25 dB at L = 10 um, wavelength 1550 nm inferred; class
  waveguide_platform.other (dai2012 / wang2014b / bogaerts2011 precedent).
- Fab empty on all rows: passive "fabricated using Soitec 6-inch SOI wafers" (Soitec = wafer supplier, note); authors at
  Kotura and Sun Labs at Oracle (D80b).
- Not entered: 64 cm spiral total ~17.5 dB (loss x length); ~1 dB IL variation at 32 cm; group-index change 0.0033 /
  5 ps delay over 50 cm (simulated, no parameter); 0.1 dB/cm and sub-GHz filter expectations.

## Missing fab / facility orgs

None. Used: `org_ligentec`, `org_kotura` (both in the registry).

## Registry gaps

| proposed parameter | class | skipped value + locator | definition |
|---|---|---|---|
| `escape_efficiency_pct` | resonator | ~75 %, arrazola2021 p.9 Methods | fraction of photons generated / circulating in the resonator that exit to the bus (kappa_ext / kappa_total), as stated |
| `mode_purity_pct` | mode_converter | beta_TE0 > 80 % (aGST), beta_TE1 > 85 % (cGST), wu2021a p.5, Fig. 2(e) | power fraction of the stated mode in a multimode waveguide output, P_mode / (sum of guided-mode powers) |
