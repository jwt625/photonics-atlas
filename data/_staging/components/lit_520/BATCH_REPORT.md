# lit_520 batch report

Papers: lit:winger2011, lit:young2010, lit:zaoui2009, lit:su2011. verified_on 2026-12-08. Validation:
`merge_component_staging.py data/_staging/components/lit_520 --dry-run` -> +17 components, +87 metrics, +6 attributes,
0 errors. Page-1 titles match the source rows for all four papers. All texts clean (no garbled flag); tables and figure
labels that the text layer lost (winger2011 App. B tunability table, young2010 Tables I-III, Fig. 16-18 labels) were
read from page renders made into the scratch folder.

`component_attributes.csv` is included for the one modulator row (young2010), as the modulator rules require.

Totals: 17 components, 87 metric rows, 6 attribute rows. No fab or facility org entered in this batch (no qualifying
fabrication statement in any of the four papers); no missing orgs to report.

## lit:zaoui2009 (Ge/Si SACM APD, 845 GHz GBP) - 2 components / 16 metrics

- `cmp_lit_zaoui2009_ge_si_sacm_apd_d30` (photodetector.apd, platform other): breakdown -24 V measured and -26.4 V
  simulated (10 uA criterion); peak gain 90 (-30 dBm) and 33 (-20 dBm) at -26 V (bias read off Fig. 3(a)), `derived`
  (gain normalized to the p-i-i-n primary responsivity, duan2012 precedent); GBP 845 GHz `derived` (printed as 65 x
  13 GHz, Fig. 6 "calculated GBP"); bandwidth 13 GHz as printed; six Fig. 5(a) bandwidth reads (-28 V and -26 V at
  three input powers, +/-0.3 GHz); 30 um diameter, 1 um i-Ge.
- `cmp_lit_zaoui2009_ge_si_piin_ref` (photodetector.vertical, test structure): 0.55 A/W at 1310 nm measured, EQE 52.2 %
  derived.
- Not entered: simulated gain / response / bandwidth / GBP curves; pulse-response FWHM 37 ps / 30 ps (no parameter);
  Fig. 2(a) dark-current curve (no printed value); future-structure GBP projections.
- Judgment calls for the auditor:
  1. Internal conflict: the printed operating point of the 845 GHz GBP (gain 65, 13 GHz, -30 dBm) does not appear in
     Fig. 3(a) / Fig. 5(a) (the -30 dBm bandwidth curve tops out near 12.2 GHz at -28 V, gain about 60). Kept as
     printed with a conflict note; no bias entered for these two rows.
  2. Possible restatement of the authors' earlier work: the paper says the APD is "the same device" as its ref. [3]
     (Kang et al., Nat. Photonics 2008 = registry lit:kang2008a). The p-i-i-n reference value 0.55 A/W at 1310 nm and the
     Fig. 1(a) layer stack equal what the merged kang2008a rows hold. zaoui2009 prints 0.55 A/W without a citation, so it
     is entered; the auditor may rule it a restatement of the earlier paper and remove the p-i-i-n row. The breakdown
     (-24 V here vs -25 V there) and all high-bias values differ and are new.
- Registry gap: photodetector impulse-response width (`pulse_response_fwhm_ps`: FWHM of the detector output pulse for a
  short optical pulse, bias / power / source pulse width in condition). Value skipped: 37 ps at -20 dBm and 30 ps at
  -26 dBm, -30 V, 1550 nm 600 fs source (p.6-7, Fig. 7).

## lit:su2011 (GeSn p-i-n photodetector) - 4 components / 19 metrics

- One row per mesa diameter with a printed value: d20 (dark-current density 2360 mA/cm2), d50 (35300 nA at -1 V,
  45.2 nA at 0 V, ~1800 mA/cm2), d100 (responsivity 0.52 / 0.23 / 0.12 A/W at 1310 / 1540 / 1640 nm, -1 V, measured;
  EQE 49.2 / 18.5 / 9.1 % derived), d200 (1300 mA/cm2). Each row also carries the mesa diameter (`absorber_width_um`)
  and the 820 nm alloy thickness (`design_target`). Platform other (top-illuminated mesa).
- Not entered: Fig. 3 dark currents of the other diameters (30, 40, 70, 150 um and the d100 curve; log plot, line
  styles too close to tie curves to labels reliably); Fig. 5 responsivity vs bias (device diameter not stated); relative
  responsivities at 0 V / -1 V vs -3 V; forward current 534 uA at +1 V; surface-leakage fraction 0.10-0.53 (calculated);
  band gap 0.71 eV (cited constants); Ref. 9 values (cited work); film AFM roughness 1.95 nm (film property, kept in
  notes rather than on one representative row).
- Judgment calls:
  1. d20 / d200 dark-current densities carry bias -1 V although the sentence prints no bias; the context is the -1 V
     comparison and the Fig. 3 currents at -1 V reproduce both densities (noted).
  2. Responsivity `ref_plane` fiber: light delivered by a fiber probe, spot smaller than the mesa, responsivity =
     photocurrent / measured input power; the paper does not name the plane explicitly (noted).
  3. 0 V "diode current" of 45.2 nA entered as dark current at bias 0 as printed.
  4. Fab empty: passive fabrication sentence, all authors at the Institute of Semiconductors, CAS (the growth system is
     "custom-designed" with no owner named).
- Registry gap: photodetector spectral response range (`response_range_nm` with value / value_max: wavelength span with
  measurable photoresponse, criterion and bias in condition). Value skipped: 800-1800 nm, 0 V FTIR photocurrent (p.5,
  Fig. 4).

## lit:winger2011 (electro-optomechanical slotted PhC cavity) - 4 components / 19 metrics

- `cmp_lit_winger2011_slot_phc_w2_150nm` (Fig. 2 device, w2 = 150 nm): resonances 1545.63 / 1554.45 nm at 0 V,
  tuning 18.3 / 19.1 nm at 19 V (measured), theoretical Q > 1e6 (simulated, design band "around 1500 nm"), lattice
  a = 470 nm (design), hole diameter 267.9 nm and slot 98.7 nm (derived from r/a 0.285 and s/a 0.21).
- `cmp_lit_winger2011_slot_phc_fig3` (device of Fig. 3, tunability 0.055 nm/V^2): linewidth 21 pm (thermally broadened),
  6-9 pm Lorentzian part of the Voigt fit (derived), 8 pm at ncav 7500 (optical spring); Q_i 200000 (fundamental) and
  130000 (second-order mode), both author_estimate; mechanical modes 3.61 -> ~8 MHz (optical spring) and ~3.3 MHz.
- `cmp_lit_winger2011_slot_phc_fig4` (the "different device" of Fig. 4): mechanical mode 3.55 MHz (cooling run).
- `cmp_lit_winger2011_rigid_test_cavity` (test structure): ~3 pm linewidth, Q ~5e5 (loaded, unqualified Q).
- Class `resonator.photonic_crystal`, platform `soi` (jiang2020 zipper / fang2017 OMC precedents); fab empty (passive
  fabrication; SOITEC wafer supplier in notes).
- Not entered: tunability values in nm/V^2 (0.051, 0.055, up to 0.088; App. B table 0.078 / 0.052 / 0.059 for
  wg 200 / w2 80, wg 200 / w2 130, wg 250 / w2 80 nm; calculated 0.025 and FEM 0.015); V_pi = 10 mV at 10 V bias and
  ~1 GHz filter bandwidth (summary statements; no resonator parameter for V_pi); g_OM (152 calculated, 146 FEM,
  215 / 93 / ~150 GHz/nm from fits); Fig. 2(c) mechanical modes 3.18 / 3.28 / 3.61 MHz; mechanical Q 50-100 and 20 us
  time constant (stated for the devices in general); Teff ~150 K; lasing threshold ncav ~13000; thermal jitter 18.1 pm.
- Judgment calls:
  1. Device identity: Fig. 2(a)-(b) is "a device with w2 = 150 nm"; the appendix calls the main-text device w2 = 80 nm,
     wg = 230 nm. The Fig. 2(c) mechanical spectrum (and the App. E AC-tuning device "used for Fig. 2(c)") is not tied
     to the Fig. 2(a) device in the text, so those frequencies were left out (sample-identity rule). An auditor who
     reads Fig. 2 as one device could add 3.18 / 3.28 / 3.61 MHz (`mech_frequency_mhz`, measured, p.6 Fig. 2(c)) to the
     w2_150nm row.
  2. Fig. 3 is treated as one device (Fig. 3(b) optical spring and Fig. 3(c)-(h) linewidths), because the text
     introduces Fig. 4 as "a different device".
  3. Fig. 3 device wavelength 1510.5 nm read off the Fig. 3(d) axis (wavelength_inferred); the rigid test cavities and the
     simulated Q use the printed design band "around 1500 nm".
  4. Q_i 200000 `author_estimate` (coupling regime not determined in the text; the paper points to a supplement that is
     not in the cached file).
- Registry gaps:
  - `tuning_efficiency_nm_per_v2` (resonator, phase_shifter): coefficient alpha of a quadratic electrostatic
    (capacitive MEMS) tuning, delta lambda = alpha V^2; values 0.051 (p.5, Fig. 2(b)), 0.055 (p.7 Fig. 3(c)), up to 0.088
    (p.5), App. B table 0.078 / 0.052 / 0.059 (p.13), calculated 0.025 and FEM 0.015 (p.12).
  - `g_om_ghz_per_nm` (resonator): optomechanical coupling dw/dx / 2 pi; values 152 (calculated, p.4, p.14), 146 (FEM,
    p.11), 215 (optical-spring fit, p.8, p.14), 93 (lasing threshold, p.17), ~150 (cooling, p.17).

## lit:young2010 (Intel optical I/O: hybrid MCM and photonic CMOS) - 7 components / 33 metrics / 6 attributes

- `cmp_lit_young2010_eo_polymer_sin_ring_mod` (modulator.ring, sin): 5 pm/V (linear fit +/-20 V), Q ~7000, resonance
  depth ~11 dB, static modulation ~8 dB (Fig. 16 label), 8 dB depth with a 10 GHz clock at 6 V, 20 Gb/s PRBS eye at
  6 Vpp; radius 28 um, electrode gap 4.5 um, Si3N4 450 nm, 2 um SiO2 under-cladding. Attributes: eo_polymer, pockels,
  polymer_backfill, copper electrodes, substrate, modulation formats. No Vpi, so no vpi_convention / drive attribute;
  electrode_type not entered (not stated).
- `cmp_lit_young2010_poly_ge_msm_pd_ohmic` / `_schottky` / `_pvd350` (photodetector.ge_waveguide, sin, evanescently
  coupled from the SiN waveguide): eyes at 20 and 40 Gb/s (ohmic), 40 Gb/s (Schottky metallization), 40 Gb/s (Ge
  sputtered at 350 C).
- `cmp_lit_young2010_sin_waveguide` (waveguide_platform.straight): ~1 dB/cm at 1310 nm by cutback, 0.5 um x 450 nm.
- `cmp_lit_young2010_vcsel_850_1x12` (laser.vcsel, gaas): 10 Gb/s packaged eye (7 mA), 18 Gb/s probed eye (9 mA,
  2.8 V), 2 mW average power at the photoreceiver (measured); > 3 mW peak, 1.5-2 mW typical average and 700 fF
  (author_estimate, origin not stated); 250 um pitch, 12 channels.
- `cmp_lit_young2010_gaas_pin_1x12` (photodetector.vertical, gaas): 0.6 A/W, 8 GHz, 330 fF (author_estimate, printed
  without origin or conditions), 10 Gb/s packaged receiver eye (measured, PD + TIA + LA), 75 um diameter, 12 channels.
- Not entered: PD dark currents ~1 mA (ohmic) and ~70 uA (Schottky) - `dark_current_na` needs a bias and none is
  printed; relative dark-current / photocurrent reductions; Tables II and III (link budgets: assumptions and targets of
  improved or future links); 10 dB "calculated" hybrid link loss; transceiver energies 11 / 9.6 pJ/b and projections
  (1 pJ/b, 0.3 pJ/b; include circuits / simulations); TIA and VCSEL-driver values (electronics); polymer waveguide array
  (35 x 35 um cores, 250 um pitch, 10 mm, 45 deg mirrors, MT connector) - geometry only, no performance value, so no
  row; full-link 5 GHz test (no metric); ref. [24] PD results.
- Judgment calls:
  1. SiN waveguide loss: the paragraph begins "is described in [20]"; the loss sentence itself has no citation, so it is
     entered as this paper's measurement (borderline, noted).
  2. Modulator values are not attributed to ref. [20] in the text and are entered; ref. [20] (EO polymer cladding ring
     modulators, Opt. Express 2008, same group) is not in the registry, so a restatement check against it was not
     possible.
  3. VCSEL / GaAs PIN array values printed as device properties without conditions or origin -> author_estimate rather
     than `specification` (the paper does not say the arrays were purchased or that the numbers are datasheet values).
  4. GaAs PIN `data_rate_gbps` 10 is the packaged receiver-channel eye (PD with TIA and LA), stated in condition.
  5. Fab empty everywhere: passive "were fabricated" with all authors at Intel; "photonic CMOS process" not entered as
     `process_name` (a description, not a named process or node).
  6. Static modulation 8 dB from the Fig. 16 label entered as `extinction_db` (measured), separate from the 10 GHz clock
     modulation depth entered as `dynamic_extinction_db`.
- Registry gap: none new (PD dark current without bias is a missing condition, not a missing parameter).

## Nothing stopped on

No cached file was another paper or an erratum.
