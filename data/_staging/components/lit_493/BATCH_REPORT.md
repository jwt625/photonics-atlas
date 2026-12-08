# lit_493 batch report

Distilled 2026-12-07. Papers: henry1986, li2022d, yu2018a, wan2017a, suh2018b. Validation:
`merge_component_staging.py data/_staging/components/lit_493 --dry-run` -> +21 components, +99 metrics, 0 errors,
no warnings on batch rows. Page-1 titles match the source rows for all five papers.

| paper | components | metric rows |
|---|---|---|
| henry1986 | 0 | 0 |
| li2022d | 2 | 17 |
| yu2018a | 5 | 24 |
| wan2017a | 2 | 19 |
| suh2018b | 12 | 39 |
| total | 21 | 99 |

## henry1986 (Phase noise in semiconductor lasers, JLT 1986, invited review)

0 rows. Text layer clean enough to read (not fragmented); IEEE stamp lines ignored.
- Every device value is cited: Fig. 2 linewidth vs inverse power (Welford and Mooradian [30]), Fig. 3 index-change
  spectrum (Henry et al. [8], the author's own earlier work), Fig. 6 phase-variance data (Eichen and Melman [42]),
  Fig. 7 external-cavity beat spectrum and the 10 kHz x mW product (Olsson [43]), Fig. 9 feedback instability traces
  (Temkin et al. [50]), Fig. 10 instability time (Henry and Kazarinov [54]); alpha 4-7 is cited to [7]-[12].
- Own content is theory and illustrative calculations with assumed parameters (e.g. 15 cm passive section, 300 um
  active section, group index 4 -> 150 MHz narrowed to 10 kHz, p.8; Delta-nu P0 = 60-120 MHz mW summary, p.12); no
  specific device of this paper. Linewidth enhancement factor has no registry parameter anyway.

## li2022d (Efficiency of pulse pumped soliton microcombs, Optica 2022)

Components: `resonator.disk` silica wedge microdisk (5 metrics), `laser.comb` pulse-pumped soliton comb (12 metrics);
same physical device, one row per class, cross-noted.
- Disk: FSR 22.1 GHz `author_estimate` (D1/2pi, origin not stated); Q0 ~1e8 `author_estimate` (method and coupling
  regime not described); D2/2pi 13.5 kHz `derived` (slope fit through Eq. 7 with D1 approximated by the pump rate:
  model-parameter extraction) and 11 kHz `measured` (RF-calibrated spectrometer); q_external range 9.8-37 million
  `measured` (printed loading states; linewidth + transmission on the pumped resonance).
- Comb: efficiency 54 / 34 / 15 % (N = 31 / 15 / 7) `measured` best; 18 / 21 % (Fig. 2(c), Qex 20.7 M) approx; 43 %
  `derived` (pump-line power added back to the fitted envelope); 46 % (Eq. 8), 39 % (LLE, Fig. 3(d)), 76 % (supplement
  simulation) `simulated`; repetition rate 22.112015-22.112050 GHz range (pump-locked); pulse widths 89 / 100 fs
  `derived` (sech2 fit of spectra).
- Not entered: 2 THz 3-dB comb bandwidth (no frequency-span parameter; comb_span_nm is in nm and converting needs a
  centre wavelength); 35 kHz locking range and ~600 fs delay change (no parameter, in notes); Qex ~9 million lower bound
  (calculated criterion); Q0 95 M / 100 M simulation inputs; Fig. 1 analytical curves.
- Fab / facility: none stated (resonator credited to ref. 29); no facility acknowledged. Platform silica.
- Judgment call: comb and resonator rows have no `wavelength_nm` beyond inferred C band (pump about 1546-1552 nm in the
  Fig. 2(c) inset).

## yu2018a (Tunable self-injected FP laser diode coupled to a high-Q Si3N4/SiO2 microring, JLT 2018)

Components (5): `laser.sil` assembled laser (9 metrics), `laser.other` commercial InP FP diode (7), `resonator.ring`
TriPleX add-drop ring R 125 um (5), `chip_chip_coupler.butt` FP-to-TriPleX taper (2), `fiber_chip_coupler.edge`
fiber output coupler (1).
- SIL: linewidth 8 kHz (best; 20-dB width ~160 kHz, Lorentzian fit, self-heterodyne) and 8-14 kHz across the tuning
  range; SMSR 45.2 dB (Fig. 5(b)) and typical > 45 dB; 4 dBm fiber `measured`, ~7 dBm on-chip `derived` (4 dBm + ~3 dB
  fiber coupling loss); tuning 17 nm (1550-1567 nm) measured, 44.3 nm Vernier and 15 nm (1548-1563 nm, Fig. 2)
  `simulated`.
- FP diode: ~13 mW at 100 mA; mode spacing 0.42 nm measured / 0.417 nm calculated; centre ~1555 nm; gain-spectrum
  3-dB width ~20 nm; inherent linewidth ~100 MHz (20-dB width 2 GHz); cavity ~500 um `author_estimate` (model input,
  origin not stated). Text says the beat line is near 1555 nm, Fig. 6 caption says 1550 nm (note).
- Ring: Q ~0.2 million measured, entered `q_loaded` (unqualified); through-to-drop IL 1 dB (`drop_loss_db`, sign
  dropped); FSR 1.95 nm `simulated`; R 125 um and both gaps 1.2 um `design_target`.
- Butt coupler: 2.5 dB minimal IL `measured` best, per_interface; ~2 dB design target `author_estimate` (no method).
- Fiber coupler: ~3 dB per_coupler measured; coupler type not stated in text, `edge` from the Fig. 1(a) schematic
  (waveguide ends at the chip edge) - judgment call; alternative `other`.
- Not entered: ring model Q 0.2 million and -0.67 dB IL ("typical value in our previous study", earlier work); 0.1 dB/cm
  platform loss (stated as a platform property next to the TriPleX citation [21]); effective indices 1.55 / 3.8, FP
  cold-cavity loss 20 dB/cm (assumed), facet amplitude reflectivity 0.5833 (calculated from assumed n); linewidth
  reduction factor F ~111 measured / ~160 / 54-260 / 90-900 calculated (no parameter); phase-section result "> pi at
  6 V" (not a printed Vpi; phase shifter row not created); ring heater ~60 K at 6 V and the -300..300 pm ~40 K mapping
  (no direct tuning-efficiency value); external circuit footprint 1.5 mm x 0.3 mm (whole circuit, in the SIL notes).
- Fab: empty on all rows. "we used the TriPleX double-strip waveguide platform to fabricate the external
  micro-resonator" (p.4) names a process, no foundry; `process_name` "TriPleX double-strip waveguide platform" on the
  ring, butt-coupler and fiber-coupler rows. All authors at Tsinghua University, but the sentence does not state the
  authors processed the chip - judgment call (fab left empty). FP diode vendor not named.

## wan2017a (1.3 um submilliamp threshold QD micro-lasers on Si, Optica 2017)

Components (2): `laser.other` QD micro-ring lasers R 50 um / 4 um width (15 metrics) and R 5 um / 3 um width (4).
Platform `iii_v_on_si_epi`.
- R 50: threshold ~15 mA CW RT; Jth 1200 A/cm2 `derived` (printed 1.2 kA/cm2); FSR ~1.4 nm measured, 1.56 nm
  calculated; emission ~1300 nm; T0 69 / 175 / 63 K pulsed and 197 / 55 K CW (temperature windows in condition);
  max heat-sink temperature >= 373.15 K CW and pulsed (`derived` from 100 C; setup-limited by the TEC); R 50 um, mesa
  width 4 um, etch depth 4000 nm `design_target`.
- R 5: threshold ~0.6 mA at 300 K (drive mode not stated); R 5 um, width 3 um, etch 4000 nm.
- Not entered: output powers (integrating-sphere side collection, paper calls them underestimated); slope-efficiency
  drops 45 % / 69 % (relative); Fig. 6(b) average threshold vs radius 5-50 um (bar readings without per-radius ring
  widths; endpoints match the two device rows); template data (AFM 0.8 nm rms, XRD 162 arcsec: material, not a
  component); "36 mA ... 80 C" FP laser values (cited ref. 10).
- Fab / facility: empty. Processing described without who / where; the acknowledgment thanks the "UCSB nanofabrication
  clean room staff for helpful discussions and assistance" (p.4) - staff thanks, not a fab or facility basis; not a
  fabrication-help statement either, so no borderline fab. Authors at UCSB, HKUST, Hewlett Packard Labs, Harvard (not
  one org).

## suh2018b (Gigahertz-repetition-rate soliton microcombs, Optica 2018, 2-page Memorandum)

Components (12): six `resonator.disk` silica wedge disks (D 2, 3, 4.5, 7, 15, 35 mm; 4 metrics each) and six
`laser.comb` soliton combs (33, 22.10, 14.61, 9.355, 4.358, 1.859 GHz; 2-3 metrics each), one disk + one comb row per
physical device, cross-noted. The cached text is the complete 2-page Memorandum.
- Disk: radius `derived` (D / 2); Q0 `author_estimate` (method and coupling regime not described; 1550 nm pump
  wavelength inferred); finesse `author_estimate`; thickness ~8 um `design_target` (stated for the family, repeated per
  disk).
- Comb: repetition rate `measured` (Table 1; Fig. 1 electrical spectra for 3 devices); Pth `measured` (Table 1 is
  titled "Experimental Parameters for Soliton Generation"; procedure not described) - judgment call, the auditor may
  prefer `author_estimate`; pulse width ~210 / 245 / 270 fs `derived` (Fig. 1 labels from the sech2 envelope fits).
- Not entered: operating pump power Ppump (> 23 ... > 415 mW; no comb pump-power parameter, in component notes and
  the rep-rate condition); duty cycle labels (0.20 / 0.10 / 0.05 %, no parameter); wedge angle 10-40 deg (typical range
  for the family, not per device; in core_material).
- Fab / facility: empty. Lithography described without fabricator; the acknowledgment only "thank[s] the Kavli
  Nanoscience Institute" (no performed-at / made-use-of / fabrication-support wording), same treatment as the merged
  li2012 rows.

## Missing orgs / registry gaps

- No missing fab / facility orgs (no fab statement names an org in any of the five papers). TriPleX is a process name,
  not an org.
- Registry gaps (proposed, values skipped):
  - comb 3-dB bandwidth in frequency (li2022d 2 THz at Qex 14 M, p.7): `comb_bw_3db_thz`, unit THz, class laser
    ("3-dB spectral width of a comb envelope in frequency").
  - comb pump power (suh2018b Ppump > 23 to > 415 mW, Table 1): `pump_power_mw`, unit mW, class laser ("optical pump
    power at the stated operating point of an optically pumped comb / laser, reference plane in condition").
  - linewidth reduction factor (yu2018a F ~111, p.5): low priority, no proposal.
