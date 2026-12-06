# lit_462 batch report (2026-12-05)

Papers: quan2011, birks2012, watts2010, solehmainen2006, tanabe2010. Total 22 components, 119 metric rows, 19 attribute
rows (watts2010 modulators). `merge_component_staging.py data/_staging/components/lit_462 --dry-run`: 0 errors (three
pre-existing duplicate warnings from other batches only). Page-1 titles checked against the source rows: all five match.
tanabe2010 is cached as the arXiv preprint (1002.3207v1) of the listed APL paper; values taken from that text.

## quan2011 (Optics Express 2011, nanobeam cavity design): 8 components / 34 metrics

- All results are 3D FDTD / plane-wave design values: every row `row_kind: design`, basis `simulated` (geometry
  `design_target`). No fabrication, no fab / facility org.
- Rows: dielectric-mode dielectric-centred (odd) and air-centred (even) cavities with the Fig. 2 mirror (Q 3.8e8 / 3.5e8,
  V 0.67 / 0.76), radiation-limited N = 30 (Q 5.0e9, V 0.9), waveguide-coupled N = 25 (Q 1.3e7, T 97 % -> IL 0.13 dB),
  N = 12 higher-order modes (three modes, Q and V with the Fig. 6 wavelengths); air-mode radiation-limited N = 30
  (Q 1.4e9, V about 3.2 read from Fig. 8(a)), waveguide-coupled N = 25 (Q 3.0e6, T 96 % -> 0.18 dB), N = 15 higher-order
  modes (two modes).
- Not entered: Fig. 5 / Fig. 8 series points other than the printed ones; mirror strength, sigma / xi fit parameters,
  band-diagram values; resonance offset below 1 % (Fig. 2(f)); far-field collection fractions 32 % / 63 % (no parameter,
  in the even-cavity notes); hole radii of the dielectric-mode design (only filling fractions 0.2 -> 0.1 printed; not
  converted to radii); Fig. 2(e) Q vs cavity length curve.
- Judgment calls: (1) Q printed as "total Q" -> `q_loaded` (radiation-limited rows note Qwg >> Qrad). (2) Fundamental-mode
  rows carry wavelength 1499 nm `wavelength_inferred` from the 200 THz design target (resonance wavelength not printed);
  higher-order mode rows use the Fig. 6 / Fig. 9 panel wavelengths. (3) Platform `soi` (220 nm SOI device layer named,
  free-standing nanobeam as in the deotare2009 precedent rows). (4) Simulated on-resonance T converted to
  `insertion_loss_db` (-10 log10 T, stays `simulated`), li2024 PSBG precedent for in-line cavities. (5) Air-mode N = 30
  mode volume read off Fig. 8(a) as `simulated` with reading uncertainty.

## birks2012 (Optics Express 2012, MCF photonic lantern filter): 4 components / 12 metrics

- Rows: lantern FBG notch filter (`reflector.bragg`): notch depth about 7 dB, notch centre 1549.1 nm read from
  Fig. 8(a), expected background IL < 0.5 dB (`author_estimate`: the paper says the filter IL was not measured and
  infers it from the converse taper structure). Jacketed biconical taper pair MCF-MMF-MCF (`mode_converter.mdm_mux`):
  < 0.5 dB measured (4 experiments, 1550 nm), of which < 0.1 dB from jacketing, 20 mm transitions. BPM design of an
  85-core lantern: < 0.35 dB total, < 0.1 dB transitions after subtracting the 0.25 dB mode-number mismatch, 0.25 dB
  mismatch (Eq. 2). MCF fibre A (`waveguide_platform.straight`): attenuation 0-0.025 dB/m (stored 0.00025 dB/cm, le,
  derived), adjacent-core coupling < 10 % at 0.25 m (crosstalk > 10 dB, derived) and > 50 % at 0.75 m (< 3.01 dB).
- Not entered: notch width 0.2 nm (no level stated; not a 3-dB width per the reflector convention); per-core Bragg
  wavelength standard deviations 100 / 67 / 57 pm (registry gap below); notch-depth maps (Fig. 6); design tolerances
  from Eqs. (3)-(6) (core diameter 1.3 %, bend radius 1.5 m, supermode splitting 16 pm); maximum-extinction limits
  21 dB / 10 dB (calculations); mode-scrambler results (qualitative); second-mode cutoff 1170 nm (in core_material, no
  parameter); preform diameter tolerance (supplier data).
- Fab: none named; authors at three orgs (Bath, Valencia, Waterford) with first-person "we ... tapering" statements, so
  no single own org. innoFSPEC (Leibniz-Institute for Astrophysics Potsdam, printed "Leibnitz") supplied glass: note only.
- Judgment calls: (6) fibre-only lantern parts placed as `mode_converter.mdm_mux`, platform `other` (precedent: dana2024,
  huang2015 lanterns), although this lantern is not mode-selective; `mode_converter.other` is the alternative. (7) The MCF
  itself entered as `waveguide_platform.straight` (fibre-only passive part in scope); auditor may prefer to drop it.
  (8) Filter IL < 0.5 dB kept as `author_estimate` on the filter row in addition to the measured taper-pair row.
  (9) Filter class `reflector.bragg` (FBG notch filter with multimode ports).

## watts2010 (JSTQE 2010, Si depletion MZM): 3 components / 18 metrics / 19 attributes

- Rows (`modulator.mzm`, platform `soi_rib`): 2 mm device (VpiL about 1 V cm measured at 1.5 um / -5 V, ER > 14 dB
  bar and cross 0-4 V, active-region loss 31 / 20 dB/cm at 0 / -5 V and 1500 nm by length comparison, simulated loss
  27 / 16.5 dB/cm and simulated VpiL 1.1 V cm, geometry: 560 nm rib, 180 nm slab, 60 nm ridge, 240 nm Si, 3 um BOX,
  2000 um length); 500 um device (10 Gb/s NRZ PRBS 2^23-1 BER < 1e-12, 5 Vpp, -2.5 V); 3.8 um contact-separation
  variant (30 / 18 dB/cm at 1550 nm, 0 / -5 V). Attributes: silicon_plasma_dispersion, plasma_dispersion, monolithic,
  lumped, single_ended (GSG 50 ohm terminated probe), vpi_convention unspecified, modulation_format on the 500 um row.
- Not entered: electrical S11 (TDR) 3-dB bandwidth 3 GHz at 0 V and 8 GHz at -2.5 V (Fig. 8, p.4): an electrical
  reflection bandwidth, not EO (rakowski2026 precedent; registry gap below), kept in component notes; predicted RC
  limits 29 GHz / 6.3 GHz and per-length R 6.7 kohm um / C 0.83 fF/um (model values, notes); phase shift 1.53 rad/mm
  (no parameter; used in the VpiL condition); Vpi: the conclusion's "pi with 5 V in a ~2-mm structure" is arithmetic
  from 1.53 rad/mm (pi / 1.53 = 2.05 mm), and the Fig. 6 2-mm curve crosses pi near 5.5 V, so no v_pi_v row; loss at
  1550 nm for the 2.8 um design ("about 1 dB/mm higher", no value); Fig. 7 transmission level about -6 dB (reference
  plane not stated); adiabatic coupler dimensions w1-w4, L1-L3 (Fig. 4, no performance: not a row); contact separation
  2.8 / 3.8 um (no parameter; notes).
- Fab: empty. Passive "was fabricated on a 6-in SOI substrate", no org named; all authors at Sandia National
  Laboratories (one also UNM). Auditor: Sandia's own CMOS line is likely but not printed as the fabricator.
- Judgment calls: (10) VpiL about 1 V cm `measured` (printed own result from the length series, stated for 2 mm) with
  wavelength 1500 nm (Fig. 6). (11) ER > 14 dB carries the Fig. 7 span 1500-1600 nm as inferred wavelength range.
  (12) integration `monolithic` (derose2012 Sandia precedent) rather than `foundry_native`. (13) vpi_convention
  `unspecified`: the phase is the MZ differential phase from both ports; single- vs both-arm drive not stated.

## solehmainen2006 (PTL 2006, thick-SOI adiabatic and MMI couplers): 3 components / 37 metrics

- Rows (platform `soi_rib`, 4 um rib, 2 um etch): adiabatic 2x2 3-dB coupler and 2x2 paired-interference MMI
  (`test_structure`: two cascaded couplers as an MZI): per-coupler excess loss ranges 0.2-0.6 / 0.2-1.0 dB (derived,
  halved MZI values as printed), Table I through-path MZI excess losses per polarization (8 rows, `on_chip_excess`,
  reference-waveguide method), MZI ER TE / TM (about 15 / about 20 dB; > 20 / about 30 dB), spectral loss (adiabatic
  about 1 dB over 1250-1650 nm with a 2 dB peak near 1290 nm; MMI about 1 dB over 1480-1570 nm), ER minima (adiabatic
  10 dB near 1270 nm; MMI 0 dB at 1260 nm), geometry. Facet coupler (`fiber_chip_coupler.edge`): 3.9 dB / facet
  `author_estimate` ("estimated", method not stated), 8 um facet width.
- Not entered: Table I blocked-port values (14.8, 16.6, 20.7, 19.0, 21.5, 23.2, 29.8, 27.3 dB) as loss (they are
  cross-port suppression; the text ER values are used instead); abstract "0.5 dB" (noted on the component, the
  per-coupler range row carries the printed 0.2-0.6 dB); adiabatic taper widths 2.75 / 4.25 um and 3 um initial
  spacing (notes); 1.2 um linewidth change (notes).
- Fab: empty. Passive fabrication statement; all authors at VTT (org_vtt_technical_research_centre_of_finland exists).
- Judgment calls: (14) ER of the two-coupler MZI on the coupler rows as `extinction_db` (splitter allowance). (15) Width,
  gap, length, thickness and etch printed in um / mm and stored in nm / um are `derived` (unit conversion), BOX and
  cladding in um `design_target`. (16) "almost 20 / 30 dB" entered `approx`.

## tanabe2010 (APL 2010, arXiv text; all-Si p-i-n PhC nanocavity detector): 4 components / 18 metrics

- Rows: d = 11a detector (`photodetector.other`): dark current 15 pA (le, -3 V, derived pA -> nA), responsivity
  0.016 A/W on resonance and 1e-7 A/W off resonance at 1577 nm (on-chip referenced), external QE 9.7 % at 1.17 uW,
  absorbed fraction about 44 % (model, `author_estimate`), capacitance 9.5e-18 F (`author_estimate`, F -> fF). d = 11a
  cavity (`resonator.photonic_crystal`, same physical device, cross-noted): QL 4.3e5, Qi 8.4e5 (derived), on-resonance
  IL 6.2 dB from T0 24 %, photon lifetime 0.37 ns, resonance 1587 nm, a 420 nm, hole diameter 216 nm (from r 108 nm),
  slab 204 nm. d = 7a receiver detector: 0.1 Gb/s channel-selective detection at 1592.4 nm. d = 7a cavity: Q 2.1e4,
  IL < 2.22 dB (T0 > 60 %), resonance 1592.4 nm.
- Not entered: mode volume 0.173 um^3 (absolute volume; registry takes (lambda/n)^3 only); OPA coefficient 0.032 dB/cm
  (fit parameter of the rate model, a material-type coefficient); literature TPA / FCA / carrier-lifetime inputs;
  0.3 pJ/bit optical input energy and 12 fJ/bit projection (optical, not electrical energy per bit); 2.7 GHz speed from
  the photon lifetime (estimate, not a measured bandwidth); photocurrent enhancement > 1e5 (no parameter); GHz
  modulation of the authors' earlier paper (cited).
- Fab: `org_ntt_basic_research_laboratories`: first-person "we fabricated" (p.3 summary) with all five authors at NTT
  Basic Research Laboratories (four also CREST-JST, a funding program). Acknowledged fabrication helpers have no printed
  affiliation (no extra org).
- Judgment calls: (17) fab at the printed lab (own registry id) rather than parent org_ntt. (18) Platform left empty: Si
  PhC slab (air-bridge in the drawing) but SOI not stated. (19) QE condition: the text prints Pin = 1.17 W in one
  sentence and 1.17 uW in the next paragraph; Fig. 3 data settle uW. (20) q_intrinsic 8.4e5 `derived` (printed; matches
  Qi = QL / (1 - sqrt(T0)) for an in-line cavity, coupling regime fixed by the transmission data, asano / ashida
  precedent) rather than `author_estimate`. (21) photon lifetime 0.37 ns `measured` (listed as obtained by experiment,
  method not stated).

## Missing orgs

None needed: no fab / facility org in this batch is missing from the registry.

## Registry gaps

| value | locator | proposed parameter |
|---|---|---|
| Bragg-wavelength spread across MCF cores: std 100 / 67 / 57 pm (three fibre-A samples) | birks2012 p.9 Sec. 3.2, Fig. 6 | allow `wavelength_spread_nm` (statistic std) for `reflector` |
| Second-mode cutoff wavelength 1170 nm of the MCF cores | birks2012 p.7 Sec. 3.1 | `cutoff_wavelength_nm` (waveguide_platform, fiber_interface): wavelength below which a second mode is guided, method in condition |
| Electrical S11 3-dB bandwidth 3 GHz (0 V) / 8 GHz (-2.5 V) of a lumped modulator | watts2010 p.4 Sec. II-B, Fig. 8 | `bw3db_electrical_ghz` (modulator): 3-dB bandwidth of the electrical S11 / TDR response, bias in bias_v |
| Doping contact separation 2.8 / 3.8 um | watts2010 p.2 Sec. I-B, p.4 | `contact_separation_um` (modulator, phase_shifter): distance between the p+ and n+ contact regions |
| Cavity mode volume 0.173 um^3 (absolute) | tanabe2010 p.2 | `mode_volume_um3` (resonator) or allow conversion when n and lambda are printed |
| Far-field collection fraction 32 % / 63 % into NA 0.95 | quan2011 p.8 | `collection_efficiency_pct` (resonator): fraction of the emitted power collected by a stated NA |
