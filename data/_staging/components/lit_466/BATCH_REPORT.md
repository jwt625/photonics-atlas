# lit_466 batch report

Distilled 2026-12-05. Papers: lit:liu2009, lit:nakamura2016, lit:atabaki2013, lit:little2004. Page-1 titles match
the source rows. No garbled_text_layer flags; values were checked against the page renders (300-900 dpi renders of
`source.pdf` in the scratch folder for figure reads).

Validation: `merge_component_staging.py data/_staging/components/lit_466 --dry-run` -> +20 components, +112 metrics,
+24 attributes, 0 errors (the three duplicate-value warnings in the output belong to already merged rows of other
papers).

| paper | components | metrics | attributes |
|---|---|---|---|
| liu2009 | 8 (3 modulator.mzm, wdm.cascaded_mzi, phase_shifter.thermo_optic, splitter.mmi, 2 fiber_chip_coupler.edge incl. 1 design) | 44 | 24 |
| nakamura2016 | 6 (waveguide_platform.straight, switch_fabric.other x2, fiber_chip_coupler.edge x2, switch_fabric.mzi_mesh) | 31 | 0 |
| atabaki2013 | 2 (resonator.ring, wdm.mrr design) | 13 | 0 |
| little2004 | 4 (wdm.mrr 1st / 3rd / 5th / 11th order) | 24 | 0 |

## liu2009 (Intel / Numonyx WDM transmitter PIC, JSTQE 2010)

Rows: stand-alone 1.5 mm depletion MZM (22.5 Gb/s eye, ~2 dB ER, 3.2 Vpp, bias -2 V); forward-bias 1 mm MZM (Vpi 0.4 V
at 1 MHz, VpiL 0.04 V cm printed); PIC MZM (25 Gb/s x 8 channels 1534.6-1557.1 nm from the Fig. 16 labels, 2 dB ER,
dc ER > 30 dB at ~1533 nm, loss-budget terms 3.5 dB and 2 dB, cross-section, electrode and simulated RF line); 8-ch
cascaded-MZI DEMUX / MUX (3.2 dB on-chip, 3.2 nm, 3 nm, 13 dB adjacent isolation, 1.5 dB uniformity; integrated-chip
6.4 dB share, > 40 dB crosstalk, 1.6 dB uniformity); Al heater (P_pi ~83 mW, three stage lengths); 2x2 MMI (simulated
peak excess loss read off Fig. 5, 7 x 220 um); lensed-fiber facet (~8 dB/facet, author_estimate); inverted taper design
(~2 dB/facet modeled).

Not entered:
- 40 Gb/s of the earlier shorter modulator (ref. [4], cited).
- Rise / fall times 18-20 ps (stand-alone) and 19 ps (PIC): no modulator rise-time parameter (registry gap below).
- ~5 mW electrical power per pi of the forward-biased diode: `p_pi_mw` is not allowed on `modulator` (gap).
- 2x2 MMI -0.5 dB bandwidth ~39 nm (simulated, p.3): no 0.5-dB width parameter for `splitter` (gap). Note: the Fig. 5
  curves cross -0.5 dB near 1519 and 1568 nm (~49 nm), which does not match the printed ~39 nm; noted in the row.
- MMI width tolerance (+/-0.1 um -> +/-4 % optimal length, simulated): not a loss / ER criterion, so not
  `width_tolerance_nm`; in notes.
- 1x2 MMI (7 x 54.4 um): geometry only, no performance -> not a row.
- Whole-PIC values (10 dB / 7.5 dB on-chip loss, ~2 W power consumption, 200 Gb/s aggregate, chip ~8 x 20 mm2): in the
  PIC MZM notes (no component class for the whole transmitter; aggregate rates are excluded by the data_rate definition).
- Thermal crosstalk (> 6 W on an adjacent MZI heater for pi): heater notes.
- ~0.6 dB straight-waveguide propagation share of the DEMUX loss: no length printed, so no dB/cm; in `includes`.
- ~1 dB loss share of the dc-device MZIs (not fully doped): different physical state, not entered.
- PCB trace crosstalk < -20 dB to 40 GHz: package electrical, not a photonic component.
- Design channel spacing 3.2 nm / 400 GHz (p.3): the measured 3.2 nm is entered; design value in notes.

Fab / facility: none. Fabrication (Sec. III) is passive and names no org; staff thanked for "device fabrication
assistance" (p.8) with no org; authors at Intel and Numonyx. Both orgs exist in the registry (`org_intel`,
`org_numonyx`) but no fab statement supports either.

## nakamura2016 (NEC 8x8 Si multicast switch modules for CDC-ROADM, JSTQE 2016)

Rows: 1.5 um Si rib waveguide (0.25 dB/cm TE and TM, cutback); TO MZ switch element (~25 dB contrast, ~40 mW P_pi,
13 / 14 us rise / fall from Fig. 2(d) labels, 100 um heater from the Fig. 2(b) label); SSC (< 2 dB two-facet
fiber-to-fiber over 1530-1610 nm, ~1 dB per facet as loopback half, 4 um facet MFD simulated, 4 um narrow-core fiber
MFD as specification, 860 um taper length from the Fig. 3(b) label); SSC tip-width daisy-chain series (6 TM figure
reads, 0.38-0.89 dB per SSC); 8x8 module (15 dB mean IL, 6 dB excess derived, ~4 dB on-chip excess author_estimate,
0.6 dB PDL, > 35 dB crosstalk at 1570 nm, path change <= 0.15 ms, chip footprint); 8x48 TPA subsystem (25.1 dB mean IL,
0.32 dB mean PDL at 1550 nm).

Not entered:
- Fig. 2(f) 1x8 selector 40 dB on-off contrast at 0-75 C: the sentence credits the scheme and its temperature
  independence to the authors' ref. [17] (cited work; judgment call 3).
- Guided-mode MFD of the rib waveguide ~1.3 um (estimated): `mfd_chip_um` is a facet MFD; in notes.
- ~10 dB overlap-integral coupling estimate without SSC; narrow-core-fiber-to-SMF < 0.1 dB (ref. [26], cited); TPA
  example for a wire waveguide (another waveguide, computed); 1x6 splitter ~7.8 dB (ideal split value).
- Fig. 5(a) module on-off contrast over 1530-1610 nm (no number printed; crosstalk row covers suppression).
- DP-QPSK BER curves (system test, no parameter).

Fab: `org_astar_ime` on the chip-part rows (waveguide, switch element, SSC, SSC series) as borderline: the
acknowledgment thanks two named IME, Singapore researchers "for useful discussion and chip fabrication" (p.8). Module
and TPA rows: fab empty (assembly maker not named; the chip org is not carried to assembled rows). No facility.

## atabaki2013 (Georgia Tech, SiN-film post-fabrication trimming, OE 2013)

Rows: 4 um diameter Si ring with SiN trimming film (resonance SD 253 -> 45 pm over 144 rings, ~30 pm in one add-drop
array, +/-0.5 nm pre-trim spread, ~2.5 nm trimming range, intrinsic Q 25-50k author_estimate, geometry); 18th-order
coupled-resonator filter design row (25 GHz design bandwidth, > 50 dB modeled IL with pre-trim variations).

Not entered: average e-beam exposure time per resonator 7.6 ms (process throughput; no parameter, in notes); < 5 %
intrinsic-Q change through trimming (notes); -0.26 nm offset from the model (notes); throughput projections (7.6 s per
die, 10.5 h per 5000 dies); SiO2 40 nm / SiN 30 nm trimming-film thicknesses (no second-layer thickness parameter on
`resonator`; in core_material); 8 nm diameter increments (core_material).

Fab: empty. First-person "We implemented the PFT technique by fabricating" (p.3), but authors are at Georgia Institute
of Technology (3) and Sinoora Inc. (1): not one org (judgment call 4). No facility named; the acknowledgment is a grant.

## little2004 (Little Optics, Hydex high-order microring filters, PTL 2004)

Rows: wdm.mrr per filter order with own data: 1st, 3rd, 11th (Fig. 3) and 5th (Fig. 6). Family statements entered on
each matching row: Q_L ~10,000 and unloaded Q >= 100,000 (both author_estimate; "these filters" of Fig. 3), drop loss
< 1 dB (orders <= 7) / < 1.5 dB (11th). Figure reads: out-of-band drop suppression at +/-4 normalized bandwidths
(~18 / ~48 dB) and the 11th-order floor (>= 74 dB) as `crosstalk_db` (merged dong2010c precedent for drop-port
rejection); 5th order peak ~6 dB (reference plane not stated) and ~21 GHz 3-dB bandwidth from Fig. 6; tuning rate
~17 pm/C as `thermal_drift_pm_per_k`. Core ~1.5 x 1.5 um on every row. Platform `glass` (merged Hydex precedent
ferrera2021, chen2006a).

Not entered:
- Abstract "out-of-band rejection ratios that can exceed 80 dB" (no filter named; Fig. 3 shows a ~75 dB floor) and the
  11th-order "would exceed 100 dB" (not measured): notes of the 11th-order row.
- 3-25 dB shape factors 0.056 / 0.4 / 0.5 / 0.75 (1st / 3rd / 5th / 11th): stated for maximally flat filters (0.056 is
  the ideal Lorentzian value), so a design property; no parameter either (gap).
- Fig. 4 measured polarization-dependent resonance splitting (PDW, GHz) vs width and thickness for 36 um bend-radius
  rings: `pd_wavelength_shift_nm` is wdm-only and in nm (gap).
- Fig. 5 ring-to-ring power coupling strength vs radius (1/um2; calculation basis not stated): no parameter.
- Bandwidths "approximately 1-100 GHz" of such filters (fabrication range, not one device): notes.
- 6th-order filter of Fig. 2: micrograph only, no performance -> not a row.

Fab: empty. Fabrication passive; all authors at Little Optics, Inc., but no statement that they fabricated the filters.

## Judgment calls for the auditor

1. liu2009 PIC MZM dc ER > 30 dB measured on the dc integrated device (MZIs without all high-speed doping / metal),
   entered on the PIC MZM row with that condition rather than withheld as a different physical state.
2. liu2009 chain-level values (integrated-chip > 40 dB crosstalk and 1.6 dB uniformity) placed on the DEMUX / MUX row
   with the chain named in the condition; whole-PIC loss and power kept in notes.
3. nakamura2016 Fig. 2(f) 40 dB / 0-75 C selector contrast withheld (sentence carries ref. [17], the authors' own
   OFC 2012 paper). The rest of the paper (module and TPA) is the journal version of refs. [18], [19] and kept.
4. atabaki2013 fab empty despite first-person fabrication (Georgia Tech + Sinoora Inc.; Sinoora's listed address is on
   the Georgia Tech campus). Alternative: org_georgia_institute_of_technology.
5. atabaki2013 one ring row for both add-drop and single-bus arrays (statistics pooled by the paper).
6. nakamura2016 8x8 multicast switch as `switch_fabric.mzi_mesh` (NxN built from 152 TO-MZ elements plus passive
   splitters); alternative `switch_fabric.other`. The 8x48 TPA subsystem (board with modules and fiber splitters)
   entered as `switch_fabric.other` with platform empty; alternative: drop as system-level.
7. nakamura2016 path-change time 0.15 ms in `rise_time_us` (le) with the definition in condition (D422 precedent for
   switching times with a stated definition).
8. nakamura2016 SSC tip-width series as one component with the tip width in each condition (rather than six rows).
9. little2004 family statements (Q_L, Q_u, drop-loss bounds) repeated on each order row they cover; Q_L
   author_estimate because the paper does not say how it was obtained.
10. Design rows: atabaki2013 18th-order filter (modeled with measured variations) and liu2009 inverted taper (~2 dB
    modeled): both `row_kind design`.

## Registry gaps

- `rise_time_ps` / `fall_time_ps` for `modulator` (optical eye 10-90 % edges): liu2009 18-20 ps (p.5 Fig. 9), 19 ps
  (p.8 Fig. 16).
- `p_pi_mw` allowed on `modulator` (electrical power per pi of an injection-type phase section): liu2009 ~5 mW (p.5).
- `bw_0p5db_nm` allowed on `splitter`: liu2009 2x2 MMI ~39 nm simulated (p.3).
- `shape_factor` for wdm filters (ratio of the 3-dB to the 25-dB (or stated) bandwidth): little2004 p.2 (theoretical
  maximally flat values).
- `pd_resonance_splitting_ghz` for resonator / wdm (TE-TM resonance spacing in frequency, sign as printed):
  little2004 Fig. 4(b), R = 36 um rings (figure reads, not entered).
- Trimming exposure time per device (atabaki2013 7.6 ms, p.6): process throughput; probably not worth a parameter.

## Missing orgs

None needed for fab / facility. Not in the registry (header affiliations only, no fab or facility role here): Little
Optics, Inc. (little2004 p.1 footnote), Sinoora Inc. (atabaki2013 p.1 affiliation).
