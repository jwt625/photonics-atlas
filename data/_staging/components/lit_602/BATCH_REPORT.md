# lit_602 batch report (distill, 2026-12-13)

Papers: lit:asavanant2019, lit:koyaz2024, lit:carlson2019, lit:fathololoumi2020, lit:luo2021a.
Totals: 11 components, 72 metric rows, 7 attribute rows (one modulator row). `merge_component_staging.py --dry-run`:
0 errors (the 5 duplicate-value warnings it prints are on merged rows of other papers).
Page-1 titles checked against the source rows: all five are the listed papers. asavanant2019 is the arXiv 1903.03918
preprint, page-1 title "Time-Domain Multiplexed 2-Dimensional Cluster State: Universal Quantum Computing Platform"
(the Science version is titled "Generation of time-domain-multiplexed two-dimensional cluster state"); the koyaz2024
(v2), carlson2019 (v1) and luo2021a (v2) texts are arXiv preprints of the journal papers. No value was checked
against the journal versions.

## lit:asavanant2019 (0 components, 0 metrics)

- Bulk / free-space quantum optics experiment: four triangle OPOs with 10 mm bulk PPKTP crystals (14 % output
  coupler, intracavity loss 0.2-0.3 %), KNbO3 bulk SHG in a bow-tie cavity, 1100 mm build-up cavities, 12 m
  free-space delay line, 40 m purchased fiber delay line (AR-coated ends, about 90 % transmittivity with a fiber
  alignment system), homemade 100 MHz homodyne detectors, AOMs (Supp. p.7-8).
- Not entered: bulk-crystal parts are out of scope (lit scope ruling: integrated / chip-scale and fiber-coupled passive
  parts only); the fiber delay line is a plain purchased patch fiber used as a delay with free-space coupling (setup
  element, not a component design); homodyne detectors and AOMs are setup equipment.
- Judgment call for the auditor: the 40 m fiber delay line (about 90 % transmission, p.8 Supp.) was treated as setup,
  not as a fiber-only passive component.

## lit:koyaz2024 (3 components, 17 metrics)

- `dfg_wg1` (frequency_converter.sfg_dfg, 7): idler tuning windows 1418-1740 nm (signal sweep, 21 C) and 1418-1819 nm
  (with 50 C stage), design geometry (1200 nm top width, 600 nm film, 200 nm slab, 55 deg sidewall, 4.8 mm poled).
- `shg_wg1` (frequency_converter.shg, 3): measured SH peak ~1533.8 nm, simulated ~1532.2 nm, peak SH CE ~50 %/W read
  off Fig. 4(b) (extracted_from_figure).
- `dfg_wg2` (frequency_converter.sfg_dfg, 7): CE 4-7 %/W (signal 1550 nm, pump 765 nm, on-chip, derived), idler
  window 1418-1862 nm, same design geometry.
- Not entered: normalized DFG CE curves of WG-1 (no absolute value); simulated 3-dB CE bandwidths (~307 nm cladded at
  765.5 nm pump, 29 / 59 nm split peaks at 761.5 nm, ~200-600 nm middle / ~40-220 nm distant / > 780 nm joint peak in
  the uncladded design space, ~782 nm at Wwg 1720 nm) and simulated idler windows (1357-1758 nm, 1160-2253 nm):
  no bandwidth parameter for frequency_converter (registry gap below); the uncladded 1720 nm design therefore has no
  row (no performance metric). Effective poling period 4241 / 4244 nm (fit parameter of the simulation, not the
  electrode period; WG-1's electrode period among 4100 / 4200 / 4300 nm is not stated) in notes only. WG-2 height /
  slab variation estimates (> 2 nm, ~10 %; datasheet + CSEM ellipsometry), "possible" idler 1294-1862 nm, idler-power
  slopes 0.9 / 1.0: notes only. Simulated SH CE peak (~1050 %/W, Fig. 4(b) purple axis) not entered. Table 1
  comparison rows (refs [9]-[17]) are other works: not entered.
- Fab: org_csem ("fabricated at CSEM", standard process of the TFLN PIC foundry, p.6; acknowledgement: CSEM cleanroom
  staff manufactured the chips, p.12). Poling by the authors ("we apply" pulses, p.6), authors at EPFL and CSEM: no
  second fab org. process_name "CSEM TFLN PIC foundry, standard waveguide and electrode process" (paraphrase of the
  printed "standard process available in the TFLN PIC foundry [20]"; the auditor may prefer a shorter form).
- Judgment calls: (1) WG-1 and WG-2 are two fabricated waveguides of one nominal design with different measured
  responses; entered as two component rows (alternative: one row with WG-1 / WG-2 in metric conditions). (2) SHG of
  WG-1 is its own `frequency_converter.shg` row (one row per subtype, as for the same group's koyaz2026 rows).
  (3) Fig. 1(a) labels the etch angle 35 deg from the vertical; stored as 55 deg to the film plane (derived).
  (4) DFG CE row carries wavelength_nm = pump (765 nm), as in the koyaz2026 precedent; the signal is in condition.
  (5) Peak SH CE read off the figure (~50 %/W), with "reference plane of the powers not stated".

## lit:carlson2019 (0 components, 0 metrics)

- Ligentec LPCVD SiN waveguides (fully oxide-clad, 200 nm inverse tapers; 2000 x 770 nm, 2.8 mm; two-section 2000 /
  3500 nm widths; air-clad / oxide-clad cladding-change 2800 / 2400 nm widths, 700 nm thick, 1 cm air-clad region).
- Not entered (no registry parameter for the class that would hold them): measured output pulse duration 12 fs (FROG,
  60 fs / 220 pJ input at 1560 nm, p.4; Fig. 2(c)); pulse quality factor Q 0.76 -> 0.40 (p.4); GDD of the 300 um
  output inverse taper ~150 fs2 (p.4); octave-spanning supercontinuum with ~100 pW per comb mode and +/-2 dB flatness
  (p.4; Fig. 3(c)); coherence |g12| > 0.9 (simulated); 30 dB spectral difference for a 6 % input-power change (p.7).
  Simulated dispersion D (~60 ps/nm/km) is in ps/nm/km (not converted to beta2 by the registry definition). No
  propagation or coupling loss is stated. A component row would carry only geometry, so none was created.
- Fab (for the record): "fabricated commercially by Ligentec" (p.3) -> org_ligentec exists in the registry.
- Registry gaps: (a) `pulse_width_fs` is laser-only: proposed allowance for `frequency_converter` /
  `waveguide_platform` as the output pulse duration of a nonlinear pulse-compression waveguide (FWHM, input pulse and
  energy in condition); skipped value 12 fs, p.4 Sec. 2, Fig. 2(c). (b) Group-delay dispersion of a passive coupler or
  taper (fs2; skipped ~150 fs2, p.4); D77 had deferred GDD.

## lit:fathololoumi2020 (5 components, 37 metrics, 7 attributes)

- `hybrid_dfb` (laser.heterogeneous, platform other, 6): > 20 mW in the Si waveguide at < 125 mA, 80 C
  (author_estimate: on-chip referencing not stated); SMSR > 45 dB (25 C, to 130 mA); RIN < -150 dB/Hz (25 C, 60 mA);
  32 lasers per Tx die; laser share of engine power ~3.3 W and ~3.9 pJ/bit (author_estimate, "rough breakdown").
- `ge_wgpd` (photodetector.ge_waveguide, soi, 7): dark current < 100 nA typical at -2.6 V, 30 C; responsivity TE 0.9
  (mean) / TM 0.8 A/W (bias and wavelength not printed with them: 1310 nm inferred, ref_plane unspecified); bandwidth
  39 GHz typical at -2 V plus the three Fig. 8 legend values 32.50 / 39.13 / 41.16 GHz at -1 / -2 / -3 V.
- `ssc` (fiber_chip_coupler.edge, sin, 5): ~0.5 dB mean per coupler TE and TM at 1310 nm (active alignment, polished
  AR facet), <= 0.4 dB ripple over the O band, 0.35 dB simulated, ~9 um MFD (author_estimate), ~0.3 dB penalty for
  +/-1 um offset.
- `vgroove` (fiber_interface.v_groove, platform empty, 1): ~1.16 dB mean passive-alignment coupling loss (incl. SSC).
- `mrm` (modulator.ring, soi, 18): R 10 um; design FSR 6.7 nm, ER > 20 dB, Q 5.5k (author_estimate); static ER 5 dB
  (2 V swing around -1 V, 6 dB IL bias point); VpiL 0.52 V cm mean at -1.5 V; die-level 106.25 Gb/s PAM4 at 2.5 Vpp,
  TDECQ 1.2 / 1.7 dB and eye ER 4.6 / 5.3 dB with / without pre-emphasis; engine Table I TDECQ 1.7-2.1 dB and ER
  3.6-4.0 dB over 8 channels; simulated TDECQ 1.6 dB; raw-eye TDECQ 1.65 dB; best TDECQ 0.67 dB with OMA > 0.5 dBm.
  Attributes: eo_material, eo_effect, integration foundry_native, drive single_ended, vpi_convention
  resonance_tuning_derived (inferred), modulation_format, driver.
- Not entered: engine-level results (16.3 W, 19.2 pJ/bit total; control / TIA / driver / SerDes shares; projected 13.5
  pJ/bit; Rx sensitivity < -4.5 dBm at 2.4e-4 and error floor < 1e-10, measured with a commercial DR4 Tx; post-FEC
  BER < 3.9e-17; 4-day FEC statistics); RLM and Ceq (no parameter); laser L-I thresholds (Fig. 6, not printed); laser
  wavelength design window 1304.5-1317.5 nm (design); laser-select MZ switches (no values); facet-roughness ~0.4 dB and
  passive-vs-active ~0.6 dB loss attributions (breakdown terms); IEEE 802.3bs reference values (specifications, not
  this device); driver ~2.6 W (driver electronics, not the modulator).
- Fab: org_intel for all rows. SiPh IC devices "fabricated using Intel's SiPh IC Technology [8]" (p.2) ->
  process_name "Intel SiPh IC technology" on PD, SSC, V-groove, MRM; the lasers "are fabricated using Intel's hybrid
  silicon integration platform" (p.3) -> process_name "Intel hybrid silicon integration platform". All authors at
  Intel Corporation. No facility. The paper is the JLT extension of the authors' OFC 2020 paper (ref. [3]); its values
  are kept (own extension).
- Judgment calls: (1) laser power inside the Si waveguide as author_estimate (referencing not stated); measured would
  also be defensible. (2) V-groove passive coupling as its own fiber_interface.v_groove row (includes the SSC loss)
  rather than a condition on the SSC row. (3) Fig. 8 legend bandwidths entered as measured (printed numbers in the
  legend), alongside the text's 39 GHz typical. (4) vpi_convention resonance_tuning_derived is inferred from context.
  (5) Engine Table I values on the MRM row (one design row; drive by SerDes in condition).

## lit:luo2021a (3 components, 18 metrics)

- `er_ring_laser` (laser.other, lnoi_rib, 4): threshold ~20 uW and differential efficiency 6.61e-5 % (both
  author_estimate: on-chip powers corrected for an optical-path loss whose value is not stated), lasing ~1532 nm, R
  100 um.
- `er_ring_cavity` (resonator.ring, lnoi_rib, 12): loaded Q 1.25e6 at 974.5 nm and 4.27e5 at 1531.8 nm (Lorentz fits),
  FSR ~0.6 nm (980-nm band) and 1.6 nm (1531.8 nm), geometry (R 100 um, 1.8 um ring, 1.0 um bus, 0.65 um gap, 600 nm
  film, 2 um buffer, ~320 nm etch, ~60 deg wedge).
- `lensed_fiber_facet` (fiber_chip_coupler.edge, 2): single-port coupling ~20 +/- 1.5 % (pump band) and 16.7 % (signal
  band), measured (stated directly).
- Not entered: OSA-limited signal linewidth (~10 pm) and the expected ~1 pm cavity linewidth (estimate); 1510-1580 nm
  multi-peak span at ~1 mW pump (multimode lasing, not a comb; comb_span_nm not applicable); signal powers of
  Fig. 4(c) (not printed).
- Fab: org_nankai_university ("we fabricated" in the summary, p.3; every author lists Nankai University). Er:LNOI
  wafer supplier not named. No facility.
- Judgment calls: (1) one physical ring as two rows (laser.other + resonator.ring) with cross-notes, as for
  merged Er ring lasers (bradley2014 pattern). (2) "980-nm band" / "1550-nm band" entered as wavelength_nm 980 / 1550
  (printed band names, not inferred). (3) Etch depth and wedge angle as measured fabricated results (method not
  stated).

## Missing fab / facility orgs

None: org_csem, org_intel, org_nankai_university (and org_ligentec, for carlson2019 had a row been created) exist in
the registry.

## Registry gaps

1. Conversion-efficiency (phase-matching) bandwidth of a frequency converter (3-dB width of CE vs signal / idler or
   pump wavelength). Skipped: koyaz2024 simulated CE-BW ~307 nm (p.3), 29 / 59 nm (p.4), ~782 nm (p.5) and ~200-780 nm
   ranges (Fig. 3(d)-(f)); koyaz2026 had the same gap (< 0.1 nm BWSHG width). Proposed: allow `bw_3db_nm` for
   `frequency_converter` (which wave is swept in condition).
2. `pulse_width_fs` for `frequency_converter` / `waveguide_platform` (carlson2019 12 fs, p.4, Fig. 2(c)).
3. GDD of a passive taper / coupler (carlson2019 ~150 fs2, p.4); previously deferred.
