# lit_397 batch report (2026-12-02)

Papers: lit:brackett1990, lit:lee2013, lit:piels2013, lit:zirngibl1992. Totals: 13 components / 95 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_397 --dry-run` -> +13 components, +95 metrics,
0 errors (the two warnings are on merged guo2024a / ni2025b rows, not this batch).
Page-1 title check: all four cached texts are the source rows' papers (no erratum, no other paper). None is flagged
`garbled_text_layer`; zirngibl1992 p.1 / p.4 also carry the end of the preceding and the start of the following PTL
letters (ignored); Table I of zirngibl1992 and Tables I-II of lee2013 read from the page renders.

## lit:brackett1990 (Dense WDM networks: principles and applications, JSAC review) - 0 components / 0 metrics

Single-author Bellcore review. Every component value (tunable lasers, tunable filters, star couplers, grating
demultiplexers, network experiments in Tables I-V) is attributed to cited work (refs. 14-68); the paper reports no own
measurement. Not entered under rule 3. The power-budget curves (Fig. 7: 0.2 dB per coupler, 3 dB margin, 1 dB
connectors, 5 dB filter) are assumed analysis inputs, not component data.

## lit:lee2013 (IBM monolithic CMOS-photonic 4x4 / 8x8 switch fabrics, JLT) - 4 components / 30 metrics

- `wimz_switch_2x2` (switch_fabric.other, D158): crosstalk < -15 dB over 75 nm centered near 1520 nm, turn-on / turn-off
  4.5 / 1.2 ns (rise / fall_time_us, derived ns -> us), 16 pJ per cycle (fit of Fig. 4, Table I), 1.6 mW holding power,
  0.02 mm2; fiber-to-fiber IL 14.5-16.5 dB read off Fig. 2(a) (extracted_from_figure, +/- 0.5 dB).
- `mz_fabric_8x8` (switch_fabric.mzi_mesh): crosstalk 20 dB at 1460 nm (all off), 20 nm window at -15 dB, worst on-state
  crosstalk -5 to -8 dB, static power 4.4 / 32.2 mW (off / on, excl. thermo-optics), 0.675 mm2, 8 x 8 ports.
- `mz_fabric_4x4` (switch_fabric.mzi_mesh): 30 nm window at -14 dB, fiber-to-fiber IL 14.4 / 16.0 dB (off / on, four
  paths, +/- 0.3 dB in condition), 10 / 2.6 ns rise / fall (Fig. 11 labels), 46.5 mW static, 106 pJ per cycle,
  ~120 fJ/bit (author_estimate: assumes four 25 Gb/s channels), 0.165 mm2.
- `to_tuner` (phase_shifter.thermo_optic): bias-trim power per MZ, 8x8 mean 14 mW (range 1-29, n = 16), 4x4 mean
  8.6 mW (n = 4).
- Not entered: driver output impedance (< 10 ohm, electronics); serial-interface / driver areas; Fig. 3 crosstalk vs
  supply (no printed value); Fig. 2(b) on/off contrast (unlabelled); 1.6 dB on-state excess (difference attributed to
  free-carrier loss); 16 Gb/s dynamic routing with 90 ns slots and 4x4 center wavelength near 1470 nm (no switch_fabric
  data-rate / center-wavelength parameter; in notes); 8x8 fabric loss (not printed); halved-tuning-power projection.
- Fab: org_ibm on all rows from "fabricated in IBM's 90 nm silicon integrated nanophotonics technology" (p.7; abstract
  p.1); process_name "IBM 90 nm silicon integrated nanophotonics technology". Facility: none. No missing orgs.
- Platform empty on all rows: SOI / buried oxide never stated (D422 / D423).
- Journal extension of the authors' CLEO / OFC 2013 reports (refs. 14-15): values kept (D259 journal-extension rule).

## lit:piels2013 (Si3N4 AWG with hybrid III-V/Si photodetectors, JLT) - 7 components / 41 metrics

- Three Si3N4 90 nm waveguide cladding variants (waveguide_platform.straight, sin), propagation loss read off Fig. 3
  (0.5 m spirals, dB/m converted to dB/cm, extracted_from_figure, +/- 0.1 dB/m): `sin_wg_250c_via` (used in the paper)
  0.042-0.060, `sin_wg_no_via` 0.026-0.052, `sin_wg_50c_via` 0.067-0.096 dB/cm over 1550-1585 nm; geometry (90 nm core,
  2.8 um width, 15 um BOX, 1.6 um upper cladding) on the 250 C row.
- `sin_si_taper` (waveguide_platform.transition, si_sin_multilayer): typical taper 1.1 dB, spread 0.8-2.8 dB, average
  1.5 dB, all author_estimate (1 dB simulated facet loss and 65 % assumed PD QE removed); tip 1.1 um, width 1.3 um,
  length 300 um, ~600 nm oxide gap, Si 500 nm.
- `si_wg` (waveguide_platform.straight, soi): 12.5 dB/cm (author_estimate, origin not stated), Si surface roughness
  0.49 nm rms, 500 nm x 1.3 um.
- `awg_8ch` (wdm.awg, sin): 8 channels, 3.09 nm spacing, 1.30 nm 3-dB width, adjacent crosstalk > 38.9 dB, non-adjacent
  >= 33.5 dB, non-uniformity 0.5 dB (polished) / ~2 dB (before), on-chip IL 0.85 dB (author_estimate, de_embedded),
  3.5 x 4.7 mm. Wavelength window 1559-1581 nm inferred from Fig. 8.
- `ingaas_pd_4x30` (photodetector.iii_v_on_platform, platform other as hulme2015 / park2007a): fiber-coupled 0.36 A/W
  (mean 1547.5-1552.5 nm, -1 V) and ~0.25 A/W at 1550 nm, internal QE 60-70 % (author_estimate), ~30 GHz at -2 V,
  55 fF / 10 ohm (S11 lumped fit), parasitic ~10 fF (derived), leakage 650 uA at -2 V (layout error), 50 Gb/s open eye
  and 40 Gb/s at BER 4e-5, absorber 30 x 4 um, 600 nm.
- Not entered: ref. 6 PD values (33 GHz, 0.64 A/W, 23 GHz) and the ref. 28 PD-measured AWG spectrum (rule 3); intro
  "better than 33 dB" sentence carrying ref. 28; "~1 dB loss per transition over >50 nm" for similar tapers on a
  separate chip (own-work status vs ref. 27 not stated; note on the taper row); Fig. 4 loss vs Si-slab spacing and
  Fig. 5 loss under metal (37-42 dB/cm): measured vs simulated not stated (D156); "maximum loss increase limited to
  3 dB/m" (difference); Fig. 11 simulated absorption profile and normalized measured responsivity; Fig. 12 IQE curve
  (rests on assumed taper / coupling losses); taper ~1 dB ripple; AWG / detector block / PIC sizes other than the AWG.
- Fab: org_aurrion on the three Si3N4 waveguide rows and the AWG ("The Si3N4 waveguides were provided by Aurrion, Inc.",
  p.6 Acknowledgment; fabricated in an unnamed CMOS foundry, p.1-2); taper, Si waveguide and PD fab empty (bonding,
  Si and III-V steps passive, no org named; D80b).
- Missing facility org: "MRL Shared Experimental Facilities" (p.1 footnote, "made use of"; the UCSB Materials Research
  Laboratory shared facilities; role facility, all piels2013 rows). Not in organizations.csv / org_aliases.csv.

## lit:zirngibl1992 (15 x 15 AWG multiplexer on InP, PTL) - 2 components / 24 metrics

- `awg_15x15` (wdm.awg, inp): FSR 10.5 nm (1.3 THz -> 1300 GHz derived), spacing 0.7 nm / 87 GHz, 3-dB passband 0.4 nm
  and 50 GHz (Table I), adjacent crosstalk > 18 dB, residual crosstalk > 25 dB (crosstalk_db, setup limit), on-chip IL
  2-4 dB (12 innermost ports) and ~7 dB (outermost), de_embedded against a straight test waveguide, TE-TM shift 4.7 nm
  (pd_wavelength_shift_nm); design values: order 130, FSR 12 nm, ~100 GHz spacing (author_estimate, assumed neff 3.3);
  order 148 (derived from the measured FSR); 48 arms, 16 x 16 I/O, 61.5 um increment, 2 um I/O width, 20 um pitch,
  1.85 mm bend radius.
- `straight_test_wg` (waveguide_platform.straight, inp): < 1 dB loss by Fabry-Perot contrast (length not stated).
- Not entered: filter finesse 26 (registry gap below); birefringence 3.7e-3 (no parameter); 2 dB bend share of the
  AWG loss (budget term); grating-element spacing 4.5 um at the free-space region (no parameter); Table I rows of other
  works (refs. 2-4, 6, 7; rule 3).
- Fab: org_bell_labs ("we built a monolithic 15 x 15 multiplexer", p.1; "We used a buried-rib waveguide structure
  grown by ... MOCVD", p.2; all authors AT&T Bell Laboratories, Crawford Hill). Facility: none.

## Judgment calls for the auditor

1. piels2013 fab org_aurrion from "provided by Aurrion" (bauters2013 used org_aurrion from an explicit fabrication
   thanks); the alternative is fab empty with Aurrion in notes (wafer-supplier reading).
2. zirngibl1992 fab org_bell_labs from "we built" + single org (kaminow1975 / D971 precedent).
3. piels2013 Fig. 3 losses: basis extracted_from_figure kept after the dB/m -> dB/cm conversion (conversion in notes)
   rather than derived.
4. piels2013 Si waveguide platform `soi` (Si device layer of an SOI wafer bonded onto the nitride wafer); 12.5 dB/cm
   author_estimate (origin not stated) rather than measured (D167 reads a directly stated value as measured).
5. piels2013 AWG IL: one row, abstract 0.85 dB, author_estimate ("estimated on-chip loss ... 0.9 dB" in the body).
6. lee2013 fiber-to-fiber IL of the 2x2 element read off Fig. 2(a) (14.5-16.5 dB); 4x4 IL wavelength inferred 1470 nm.
7. lee2013 thermo-optic tuner as a separate phase_shifter row carrying bias-trim powers (not P_pi).
8. lee2013 switching energies per cycle (turn-on plus turn-off) entered unhalved in switching_energy_pj (definition says
   one state change); condition states per cycle.
9. piels2013 Si3N4 width: 2.8 um (p.2 fabrication) vs "2 um wide nitride waveguide" (p.3); 2.8 um entered.

## Registry gaps

- `finesse` for wdm: zirngibl1992 AWG filter finesse 26 (p.2, from the 0.4 nm passband and 10.5 nm FSR). Proposed: allow
  `finesse` for `wdm` ("FSR / 3-dB channel width as reported").
- Waveguide birefringence: zirngibl1992 (nTE - nTM)/n = 3.7e-3 (p.3, deduced from the TE-TM shift). Proposed
  `birefringence` (unit 1, waveguide_platform / wdm): "normalized modal birefringence (nTE - nTM)/n as printed, method in
  condition".
- switch_fabric data rate / center wavelength: lee2013 4x4 dynamic routing of 16 Gb/s (p.5) and center near 1470 nm
  (p.4). Proposed: allow `data_rate_gbps` and `center_wavelength_nm` for switch_fabric.
