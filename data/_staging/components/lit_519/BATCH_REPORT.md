# lit_519 batch report

Papers: lit:du2008, lit:assefa2010a, lit:chen2009b, lit:xu2009. verified_on 2026-12-08.
Result: 7 components, 57 metric rows, 8 attribute rows (one modulator row). `merge_component_staging.py --dry-run`:
0 errors (the 5 warnings belong to other merged batches).

Page-1 check: assefa2010a and chen2009b are the listed Optics Express papers. du2008 and xu2009 are arXiv copies
(kept, see below). No correction / erratum.

## du2008 (arXiv 0802.2933 v1 of the Nature Nanotechnology paper): 0 components / 0 metrics

- The cached arXiv v1 is titled "Suspended graphene: a bridge to the Dirac point" (journal title "Approaching
  ballistic transport in suspended graphene"); same authors (Du, Skachko, Barker, Andrei) and the arXiv id in the
  source URL. Kept as the arXiv copy.
- Electrical transport of suspended graphene only (mobility above 100,000 cm2/Vs, charge inhomogeneity, mean free
  path). No optical or photonic component and no optical measurement: nothing in scope (atlas scope is photonic
  components). No registry gap.

## assefa2010a: 2 components / 23 metrics

- `ge_msm_pd_l30` (photodetector.ge_waveguide, soi; 21 rows): capacitance 10 fF (S11 fit, measured) and 13 fF
  (impedance analyzer, 23 - 10 fF, derived); dark current 90 uA at 1 V, 300 K; responsivity 0.42 A/W (-1 V) and
  0.41 A/W (1 V) at 1310 nm, 0.14 A/W at "1.5 um"; internal QE 39 % and 12 %; simulated QE 23 %; alpha_Ge 400 cm-1
  measured (1737 dB/cm, derived) and alpha_W 4000 cm-1 simulated (17372 dB/cm); simulated confinement 66 % and > 70 %;
  bandwidth > 35 GHz estimate; 40 and 20 Gb/s open eyes at 1.5 V; geometry (length 30 um, width 0.5-0.7 um range,
  Ge 150 nm as deposited, Si 120 nm, BOX 2 um).
- `sion_ssc` (fiber_chip_coupler.edge, sion; 2 rows): 9.7 dB facet coupling plus waveguide loss, trench width 2 um.
- Fab: org_ibm_watson from the acknowledgment "the Microelectronics Research Laboratory (MRL) at the IBM T. J.
  Watson Research Center, where the devices were fabricated" (p.14; existing alias "IBM Microelectronics Research
  Laboratory" -> org_ibm_watson, liu2010a precedent). No facility (IBM's own lab). process_name empty ("standard
  CMOS processes" names no node or flow).
- Not entered: Schottky barrier height 140 meV (0.2 V) to 40 meV (-1.95 V) (p.11-12, Fig. 6); defect-density upper
  estimate 3e6 cm-2 (p.8); simulated scattering transmission > 98 % (p.4); 75 % QE and 4200 cm-1 for a hypothetical
  pure-Ge layer (p.5, p.13; not this device); reference-structure capacitances 7 / 10 / 15 fF; W-plug diameter 150 nm,
  spacing 300 nm, pitch 450 nm (no photodetector electrode parameter; in core_material).
- Judgment calls:
  1. One PD row for the paper's single design. Length 30 um is printed only with the dark current and the QE
     comparison; capacitance, eye and 1.5 um responsivity name no length. Treated as the same device (no sibling
     designs are described); the Ge width of the measured device is not stated, so the width row is the 0.5-0.7 um
     range.
  2. Responsivities and QEs `author_estimate`, ref_plane on_chip: the fiber power is referred to the detector by a
     9.7 dB loss whose origin is not stated (lemieuxleduc2025 precedent).
  3. "1.5 um" stored as wavelength_nm 1500 with a note (tkach1986 precedent); alternative would be C band inferred.
  4. bw3db_ghz > 35 entered from the design section (p.4, no citation in that sentence) as `author_estimate`; p.13
     repeats it with refs. [11], [12], which are the authors' OFC 2009 / CLEO 2009 versions of this same work
     (journal extension keeps its values). The auditor may prefer to drop it as the p.13 sentence credits the
     conference papers.
  5. SiON coupler 9.7 dB scoped `per_facet` with `includes` naming the waveguide propagation to the PD (single
     input facet plus propagation, length not stated); `unspecified` is the alternative. Band unspecified (no
     wavelength printed; the sentence introduces the 1.31 um measurement).
  6. alpha_Ge 400 cm-1 entered as `absorption_loss_db_per_cm` (cutback of Ge waveguides without W plugs, power
     coefficient per Eq. (1), x 10 / ln 10, derived); the authors assign the whole length-dependent loss to Ge
     absorption, so scattering may be included.
- Registry gaps: (a) `schottky_barrier_height_mev` (photodetector): 140 meV at 0.2 V, 40 meV at -1.95 V, thermionic
  emission fit of temperature-dependent dark current, p.11-12 Fig. 6; proposed definition "Schottky barrier height
  of an MSM / Schottky photodetector contact from a stated fit (bias in condition)". (b) `electrode_gap_um` on
  photodetector: W-plug contact separation 300 nm (p.4, p.9 Fig. 4(a)); see chen2009b 700 nm.

## chen2009b: 4 components / 33 metrics / 8 attributes

- `mod_ring_r6` (modulator.ring, soi_rib; 18 rows + 8 attributes): radius 6 um (derived from 12 um diameter), width
  450 nm, gap 200 nm, slab 50 nm, Si 260 nm, footprint about 115 um2; ER 7-9 dB and Q 5000-6500 over the Fig. 3(d)
  resonances; at about 1522 nm Q about 6500, linewidth 0.23 nm (230 pm, derived), ER about 7 dB; FSR about 15 nm
  (figure read); ng about 4.0 (derived by the authors from their FSR); 3 Gb/s NRZ open eye, 0.5 Vpp on 1.4 V bias,
  dynamic ER 5-6 dB; 86 fJ/bit (0.086 pJ/bit, derived from the author estimate); 1 dB off-resonance IL from similar
  devices (`author_estimate`, device_total). Attributes: eo_material silicon_plasma_dispersion, eo_effect
  plasma_dispersion, integration monolithic, electrode_type lumped, drive not_applicable, modulation_format, electrode
  metal, substrate.
- `ge_msm_pd` (photodetector.ge_waveguide, soi; 11 rows): dark current 280 nA (0.5 V), 1.4 uA (1 V); responsivity
  about 0.2 A/W fiber-referred at 1530 nm (measured) and 0.8-0.9 A/W net on-chip (`author_estimate`); capacitance
  4 fF estimate; 3 Gb/s link eye at 1.0 V; 100 uW bias power (derived); geometry (about 40 um, Ge 260 nm, Si 260 nm,
  footprint about 125 um2).
- `link_wg` (waveguide_platform.straight, soi_strip; 2 rows): about 8 dB/cm `author_estimate` (2 dB over about
  2.5 mm, from similar devices).
- `facet_input` (fiber_chip_coupler.edge, soi_strip; 2 rows): 4 dB per facet `author_estimate` (similar devices,
  no nanotaper).
- Fab: org_cornell_university on all rows ("The entire chip is fabricated ...", first-person steps "we use", "we
  pattern", "we deposit", p.3-4; all four authors at Cornell); facility org_cornell_nanoscale_facility ("performed in
  part at the Cornell Nano-Scale Science & Technology Facility", p.9); chen2009 precedent (same group and process).
  Bell Laboratories, Alcatel-Lucent: characterization site only (p.9), not entered.
- Not entered: PIN differential resistance 2 kOhm at 1.6 V and 770 ohm at 2 V (p.5, Fig. 3(b)); free-carrier lifetime
  about 300 ps (p.2, reference-list note 31); modulator DC holding power 217 uW and 55 fJ per 0-1 transition (p.8-9;
  in the energy-row condition); assumed confinement factor 0.95; PD 90-10 % fall time about 200 ps and the stated
  5 Gb/s detector speed limit (p.9; not demonstrated); PD 33 fJ/bit (p.9); photocurrent / dark-current ratio about
  100 over 1530-1565 nm (p.7); PD electrode gap 700 nm (in core_material); cited own earlier results (18 Gb/s ref.
  [13]; 2.4 fF, 8.8 ps, 40 Gb/s ref. [24]).
- Judgment calls:
  1. The three loss-budget terms ("From similar devices we estimate", p.6) entered as `author_estimate` on their own
     rows (coupler, modulator IL, waveguide) with 1530 nm `wavelength_inferred` (they explain the 1530 nm
     responsivity); they are not measurements of this chip.
  2. ER / Q ranges carry the Fig. 3(d) resonance span 1522-1553 nm (`wavelength_inferred`, positions read off the
     figure). FSR about 15 nm is a figure read (not printed); it agrees with the printed ng about 4.0 and R = 6 um.
  3. "Modulation depth is about 5~6 dB" at 3 Gb/s entered as `dynamic_extinction_db` 5-6 dB (measured through the
     on-chip detector).
  4. 86 fJ/bit stored as `derived` (unit conversion of an author estimate, eltes2020 precedent); the switching /
     holding split is in condition.
  5. The 3 Gb/s eye is entered on both the modulator and the PD rows (link result, cross-noted); PD responsivity
     0.2 A/W has bias_v empty (photocurrent saturated from 0.3 V; condition says so).
  6. Unqualified Q (lambda / FWHM) entered as q_loaded with a note.
- Registry gaps: (a) `series_resistance_ohm` on modulator: PIN differential resistance about 2 kOhm at 1.6 V and
  770 ohm at 2 V (p.5, Fig. 3(b)); (b) `carrier_lifetime_ps` (modulator): free-carrier lifetime about 300 ps with the
  PIN junction (p.2 note 31), definition "free-carrier lifetime in the active region as stated (method in
  condition)"; (c) `power_consumption_w` on modulator: averaged DC holding power 217 uW at 3 Gb/s (p.9);
  (d) `switching_energy_pj` on modulator: 55 fJ per 0-1 transition (p.8, estimate); (e) `fall_time_ps` on
  photodetector: 90-10 % fall time about 200 ps (p.9), definition "90-10 % fall time of the impulse / step response";
  (f) `energy_pj_per_bit` on photodetector: 33 fJ/bit at 3 Gb/s, 1 V bias (p.9); (g) `electrode_gap_um` on
  photodetector: 700 nm (p.4).

## xu2009 (arXiv 0907.3173 v1 of the Nano Letters paper): 1 component / 1 metric

- `g1g2_junction_pd` (photodetector.graphene, platform other): saturation power about -17.0 dBm (printed "around
  20 uW", derived) at 30 K, 635 nm, zero source-drain bias, the paper's 10 %-deviation definition.
- Fab and facility org_cornell_nanoscale_facility: "Device fabrication is performed at the Cornell Nano-Scale Science
  and Technology Facility" (p.4) names the place of fabrication (shared facility as fab and facility). Cornell Center
  for Nanoscale Systems / Center for Materials Research appear as NSF support (funding), not entered.
- Not entered: photocurrent amplitudes (no photocurrent parameter); ~10x room-to-cryogenic photocurrent increase and
  the fitted temperature slopes (p.1, p.3); ~2 nA room-temperature estimate (uses a cited thermal conductivity, p.4);
  responsivity (Fig. 5(a) line is a guide to the eye, only incident power given; not read); thermal-conductivity
  exponents (material property).
- Judgment calls: (1) in scope as a chip-scale, free-space-illuminated graphene photodetector (mueller2010 MGM
  precedent, platform other), although the paper is a mechanism study; (2) one row for the G1/G2 junction design
  (eight devices, the Fig. 5 device not named); (3) the Fig. 5(a) P_sat arrow sits nearer 25-30 uW than the printed
  20 uW; the printed value is entered, the conflict noted.
- No registry gap proposed.

## Missing orgs

None: org_ibm_watson (alias "IBM Microelectronics Research Laboratory"), org_cornell_university and
org_cornell_nanoscale_facility are in the registry.
