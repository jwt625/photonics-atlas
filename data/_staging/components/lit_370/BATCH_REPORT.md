# lit_370 batch report

Distilled 2026-11-30. Papers: lit:shacham2008, lit:yu2013, lit:xu2006, lit:akca2012, lit:sugita2000. Totals: 14
components, 84 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_370 --dry-run` -> +14 components, +84 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all five papers (no erratum, no other paper). None had merged or staged rows.
Figure values marked "PDF vector data" were read from the plotted paths of the cached PDF (xu2006 Fig. 3, yu2013
Fig. 6(a)); raster figures (akca2012 Fig. 2-4, sugita2000 Figs. 3-4) were read off the page renders.

## lit:shacham2008 (photonic networks-on-chip for CMPs, IEEE Trans. Computers 2008): 0 components, 0 metrics

Architecture and network-simulation paper. No device is fabricated, simulated or designed with own values:
- Building-block numbers are all cited (rule 3): 30 ps switching [31], ~12 um ring diameter, < 0.5 mW DC / ~1 pJ,
  10 mW per ON broadband switch [15], [18], > 20 dB crosstalk and ~1.5 dB IL [38], 2.5 dB / 40 x 12 um / < 2 ns
  optically pumped PSE [19], 15.4 ps/mm and 6.6e7 m/s group velocity [40], 2 pJ/bit modulator-detector pair [16].
- Assumptions and projections, not device results: 0.2 pJ/bit in 8-10 years, 10 mW per laser wavelength, 40 Gb/s x 24
  wavelengths, power budget (860 mW, 0.82 W, 4.2 W, ~6 W), POINTS network-simulation latencies / bandwidths.
- The PSE (Fig. 2) is a concept drawing with no own dimensions.

## lit:xu2006 (cascaded Si micro-ring modulators for WDM, Opt. Express 2006): 1 component, 19 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_xu2006_ring_mod_bank_4ch | wdm.mrr | 19 |

- One bank row (sun2015a precedent): 4 channels, design radii 4.98-5.04 um (range row; radius-to-channel mapping not
  stated), design spacing 3.6 nm (author_estimate), closest measured spacing 1.3 nm, four printed resonances
  (Fig. 4 caption), Q ~20,000 (q_loaded, stated once for all rings), FSR 18 nm (author_estimate, origin not stated),
  four notch depths from the Fig. 3 vector data (15.5 / 14.1 / 8.9 / 4.4 dB, extracted_from_figure), rib geometry
  as in the merged xu2007a row (450 nm strip, 200 nm strip height as etch depth, 50 nm slab, 250 nm derived).
- Not entered: modulator values (rule 2; EO-atlas candidate): ~13 / < 10 dB modulated ER, 40 / 60 ps rise / fall,
  ~10 kOhm contact resistance, 4 Gbit/s eyes, 6.5 Vpp / -1 V, 0.1 dB residual IL (from the simulated Fig. 5 trace),
  150 / 30 ps fitted time constants. Dip splitting ~0.03 nm (ring 3) / ~0.05 nm (ring 4) and photon lifetime ~17 ps:
  no wdm parameter (mode_splitting_ghz / photon_lifetime_ns are resonator-only; the lifetime's ring is not named).
  Projections (14 channels per FSR, < 0.6 nm spacing, > 50 channels, 50 x 10 Gbit/s).
- Fab / facility: none. "Fabrication process is similar to that described in ref. 7" (p.3), no org named; the
  acknowledgment names programs only. No missing org.
- Judgment calls: (1) bank row `wdm.mrr` (sun2015a / D747) rather than four `resonator.ring` rows; this keeps the
  per-ring splitting out of the data (alternative: D396 extra resonator rows for rings 3 and 4 with
  `mode_splitting_ghz` converted from nm at 1552.9 / 1549.5 nm, about 3.7 / 6.2 GHz, derived). (2) Fig. 3 labels the
  ring-3 dip "2" (figure typo, noted). (3) Notch depths relative to the local off-resonance level (0.83-0.92), +/-
  1.5 dB for the two deep dips.

## lit:sugita2000 (low-loss silica AWG with vertically tapered waveguides, IEEE PTL 2000): 3 components, 17 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_sugita2000_awg_d075_webfoot_ssc | wdm.awg | 12 |
| cmp_lit_sugita2000_awg_d045_webfoot | wdm.awg | 4 |
| cmp_lit_sugita2000_awg_d075_conventional | wdm.awg | 1 |

- 0.75 % AWG: 0.75 dB central-channel IL fiber-to-fiber (best), 0.75-1.22 dB over 32 ports, 0.75-0.87 dB over the
  central 16, non-uniformity 0.47 dB (derived), background crosstalk ~40 dB (crosstalk_db, type in condition),
  polarization shift < 0.03 nm, 100 GHz / 5800 GHz (author_estimate, device specification), vertical-taper 350 um /
  3.5 um and 6 um waveguide height (design_target: printed as "fabricated" dimensions, method not stated).
- 0.45 % AWG: 0.8 dB IL, scope `unspecified` (fiber coupling not stated for this device).
- Conventional 0.75 % AWG: 2.75 dB, scope fiber_to_fiber (direct comparison with the 0.75 dB fiber-coupled value).
- Text-layer note: the minus signs and Delta symbols are missing in text.md (abstract "crosstalk of 40 dB", p.3
  "about dB"); values taken from the page renders (-40 dB on p.1 and p.3).
- Not entered: spot-size converter (lateral taper, 500 um, W 2 um, 6 um high): no absolute coupling loss, only relative
  values (Fig. 2: max 0.3 dB per facet reduction vs a 6 um wide guide at 1550 nm, measured vs calculated not stated;
  0.5 dB IL increase when the converters are removed), so no component row (geometry in the AWG notes). Loss
  reductions of the web-footed structure (1.5 dB measured, 54.5 %; 1.0 dB BPM at L = 400 um; 0.5 dB for 0.45 %).
  Half-wave-plate saving 0.3-0.5 dB (general). Passband widths (not printed).
- Fab org_ntt on all three rows: "We fabricated a 32-channel AWG" (p.2), all authors "NTT Photonics Laboratories"
  (registry alias of org_ntt); staff thanks for device fabrication (D84b). No facility. No missing org.
- Registry gap: `loss_reduction_db` (loss saved by a structure relative to the same device without it, reference in
  condition): skipped 1.5 dB measured / 1.0 dB BPM (web-footed, p.3 / p.2), 0.5 dB (0.45 % AWG, p.3), 0.5 dB and 0.3
  dB per facet (spot-size converter, p.3 / p.2 Fig. 2).
- Judgment calls: (1) conventional AWG as its own row with one metric (identity inferred from the paper's 1.5 dB
  arithmetic, noted). (2) 0.45 % AWG scope unspecified vs fiber_to_fiber.

## lit:akca2012 (MZI-synchronized flat-top AWG, 225-channel cascaded spectrometer, Opt. Express 2012): 5 components, 36 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_akca2012_balanced_coupler | splitter.other | 10 |
| cmp_lit_akca2012_sync_flattop_awg_1x5 | wdm.awg | 9 |
| cmp_lit_akca2012_secondary_awg_1x51 | wdm.awg | 4 |
| cmp_lit_akca2012_cascaded_awg_225ch | wdm.awg | 4 |
| cmp_lit_akca2012_sion_waveguide | waveguide_platform.straight | 9 |

- Balanced coupler (individual test structure, splitter.other as zhou2025a's MZI coupler): measured split ratio
  ranges per output over 1200-1300 nm from Fig. 2(b) (50.0-55.6 % / 44.4-50.0 %), simulated Fig. 2(a) ranges,
  L1 / L2 / gap / waveguide / cladding design dimensions.
- Flat-top AWG: 0.5-dB bandwidth 12 nm (the introduction says "greater than 12 nm"; measured value entered), central
  excess loss 1 dB (per_component, normalized to a straight waveguide), design spacing 18 nm / FSR 90 nm
  (author_estimate), N 5, order 14, dL 11.79 um, 0.5 W heater correction (500 mW derived), 11 x 3 mm footprint.
- Secondary AWG: 3.5 dB central excess loss (derived: the paper's 4.5 - 1 dB split), 0.4 nm / 20.4 nm design, 51
  channels. Cascade: 4.5 dB central excess loss, 30 dB non-adjacent crosstalk, 225 channels, 4.5 x 1.5 cm2 chip.
- SiON waveguide: design core / cladding indices 1.54 / 1.449 at 1.25 um, post-fabrication core index 1.548 (derived
  from the measured 7 nm centre shift), neff 1.4822 (simulated), < 0.01 dB/90 deg at R 500 um (simulated).
- Not entered: loss at adjacent-passband crossing points 3 -> 6 dB toward longer wavelengths (p.6, Fig. 3(a));
  BPM dashed curves; the 3 dB peripheral-loss statement for cyclic AWGs (design statement with a cited basis); the
  MZI delay length 0.281 um (no splitter parameter); the L2 = 40 um / 0.8 um-gap variant (notes).
- Fab / facility: none. "The proposed AWGs were fabricated using PECVD, ... RIE" (p.4), passive, no org (D80b);
  acknowledgment: funding program and technical-support thanks. No missing org.
- Registry gap: `crossover_loss_db` (AWG / demux transmission at the crossing point of adjacent passbands, below the
  passband peak): skipped 3-6 dB (p.6, Fig. 3(a)).
- Judgment calls: (1) 1.548 read as the core material index (paper: "core effective refractive index", while
  calling the core index "slightly higher than intended"); entered as refractive_index, derived. (2) Wavelengths of
  the central-channel loss rows inferred at 1255 nm from the figures (the 1200-1300 nm window straddles the
  nir_below_o / O-band edge). (3) min_bend_radius_um as simulated (calculated radius).

## lit:yu2013 (scalable Si photonic chip-scale AWGR switch for HPC, Opt. Express 2013): 5 components, 12 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_yu2013_awgr_8x8 | wdm.awg | 6 |
| cmp_lit_yu2013_edge_coupler_nanotaper | fiber_chip_coupler.edge | 1 |
| cmp_lit_yu2013_si_waveguide | waveguide_platform.straight | 1 |
| cmp_lit_yu2013_ring_r30 | resonator.ring | 3 |
| cmp_lit_yu2013_ge_pd | photodetector.ge_waveguide | 1 |

- AWGR: ~9 dB de-embedded IL (author_estimate: rests on the ~4 dB facet and ~2.5 dB/cm estimates), 14.5-15.7 dB
  fiber-to-fiber passband peaks (Fig. 6(a) vector data), ~13 dB channel crosstalk (one row; p.9 and p.12 statements),
  200 GHz (author_estimate), 8 x 8.
- Edge coupler ~4.0 dB per facet (measured on straight-waveguide test structures), waveguide ~2.5 dB/cm
  (author_estimate, origin not stated), ring FSR ~400 GHz and ~6 pm/V (author_estimate), R 30 um, Ge PD 10 Gb/s on
  test structures (criterion not stated).
- Conflict noted on the AWGR row: plotted peaks about 15 dB fiber to fiber vs 2 x 4 + 9 = 17 dB before propagation.
- Not entered: modulator values (rule 2; EO-atlas candidate): 8 dB ER up to 0.3 Gb/s, 10 Gb/s modulation, Fig. 6(b)
  forward-bias spectra. System values (BER < 1e-10 above ~4 dBm, < 1 dB penalty, 0.3 Gb/s routing). Network
  simulations. AWGR FSR (not printed). Newer OpSIS-IME rings ("FSR up to 1600 THz", 8 um radius; foundry offering,
  printed unit looks like a typo for GHz). Ring / PD footprints 0.04 / 0.03 mm2 (used in a 40 x 40 estimate; identity
  with these devices not stated, D159). The 40-port 100 GHz AWG (ref. [5], authors' earlier work, D259). Device
  footprint 1.2 x 2.4 mm (whole switch, no switch row: no registry performance value for it).
- Fab org_astar_ime + org_optoelectronic_systems_integration_in_silicon on all rows ("foundry services provided by
  OpSIS-IME", p.1 / p.3 / p.8; aflatouni2015 precedent), process_name "OpSIS-IME process (220 nm Si, 2 um BOX)"
  (Table 2). No facility. No missing org.
- Judgment calls: (1) PD data_rate_gbps 10 from a sentence covering modulators and PDs together. (2) Platform `soi`
  on all rows (waveguide type not stated). (3) Ring tuning 6 pm/V kept as DC resonance tuning (D643 / D589).

## Missing fab / facility orgs

None.

## Registry gaps (summary)

| proposed parameter | definition | skipped values |
|---|---|---|
| loss_reduction_db | insertion-loss reduction of a device feature relative to the same device without it (reference device and scope in condition) | sugita2000 1.5 dB (p.3) / 1.0 dB BPM (p.2) web-footed, 0.5 dB (0.45 % AWG, p.3), SSC 0.5 dB (two facets, p.3) and 0.3 dB per facet (p.2 Fig. 2) |
| crossover_loss_db | WDM transmission at the crossing point of adjacent channel passbands, dB below the passband peak | akca2012 3 to 6 dB (p.6, Fig. 3(a)) |
| mode_splitting_ghz / photon_lifetime_ns for wdm | allow the resonator splitting / lifetime keys on wdm.mrr bank rows | xu2006 0.03 / 0.05 nm (p.4), ~17 ps (p.5) |
