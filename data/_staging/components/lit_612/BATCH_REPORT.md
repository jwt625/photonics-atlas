# lit_612 batch report

Distilled 2026-12-13. Papers: lit:tait2014, lit:padmaraju2014, lit:bois2015, lit:han2018b. Totals: 19 components, 107 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_612 --dry-run`: +19 components, +107 metrics, 0 errors (the warnings are about rows already merged from other batches).
Page-1 titles checked: all four cached texts are the listed papers (JLT publisher PDFs; no correction or erratum). Text layers were clean; tables and figures were checked against the page renders (han2018b Tables I-II are images, read from p.5; bois2015 Tables I-II and Fig. 9 captions read from the p.4 / p.5 renders).

## lit:tait2014 (JLT 2014, architecture proposal): 0 rows

- Broadcast-and-weight network proposal. No device is fabricated or simulated as a component.
- The only unit-bearing design numbers (Sec. III-D "Design Example", p.6) rest on cited or unstated inputs. The paper gives Q of about 10,300 without saying where it comes from. It matches ref. [54]'s 0.8 nm = 5.3 linewidths (my arithmetic: 1550 / 0.151 nm), so its origin is not stated or cited. The 45 nm gain band is cited from [61], and the 0.4 dB bus penalty from the SOI loss of [62]. The 0.66 nm tuning range, 1.3 nm spacing, 34 channels, 540 um2 filter-bank and 0.15 mm2 footprints are computed from those inputs (not entered: rule on values computed from cited work).
- The paper's own results are in linewidth units (tuning 4.4 and spacing 8.8 linewidths), and no parameter takes those units. R > 13 dB, X < -13 dB and I < 0.35 dB are tolerance specifications the authors chose, not device performance.
- Fig. 8 reliability curves are system statistics, not component data.

## lit:padmaraju2014 (JLT 2014): 1 component, 5 metrics

- `cmp_lit_padmaraju2014_ring_r15_heater`: resonator.ring, fabricated, soi. It is a 15 um radius add-drop ring with a Ti heater 1 um above it (oxide) and a defect-enhanced Si PD on the drop port.
  - Q about 14,000, q_loaded (unqualified Q), approx, measured. 1560 nm is inferred from the Fig. 4(a) axis.
  - Through-port extinction 17.3 dB, measured. With 0.1 / 0.2 K square-wave dithering it is 15.4 / 12.5 dB, derived as 17.3 dB minus the printed measured reductions of 1.9 / 4.8 dB.
  - Radius 15 um, design_target.
- Not entered:
  - Heater-to-ring spacing 1 um: `heater_gap_um` is not allowed for resonator. It is in the notes.
  - Heater temperature range > 80 K: no parameter in K. It is in the notes.
  - Chip fiber-to-fiber coupling about 20 dB (p.4): coupler type unknown, no component. It is in the notes.
  - Error-signal amplitudes (Figs. 4-6), locking time (seconds to "~ms"; no tracking-time parameter for resonator), simulated eye closures (0.3 / 1.6 %) and power penalties (0.01 / 0.07 dB), the 20 % smaller error signal for 10 Gb/s NRZ (simulated): these are system / control-loop results.
  - 385 uW / 38.5 fJ/bit control-circuit power: an estimate built from cited CMOS figures for electronics.
  - Photodiode: no responsivity or other values.
- Fab and facility empty: no fabrication statement. The authors are at Columbia, Ranovus, Fujitsu Laboratories and McMaster; the acknowledgment lists funding only.

## lit:bois2015 (JLT 2015, design and simulation paper): 14 design components, 59 metrics

- All rows are `row_kind: design`, with fab and facility empty. CMC Microsystems is thanked for "contribution and technical support" (p.7), but no device was fabricated (zou2014 precedent). Platform `soi_strip` (Fig. 3: "220 nm thick strip SOI waveguide").
- Four lattice demultiplexers (wdm.cascaded_mzi): C 800 GHz, C 200 GHz, O 800 GHz, O 200 GHz.
  - Channel spacing (simulated, both polarizations), n_channels 4, delay-line width (derived from um: 781 / 786 / 412 nm; Fig. 9 captions), Si 220 nm, bend radius 10 um.
- Ten directional couplers (splitter.directional_coupler): Table I at 1.55 um and Table II at 1.31 um.
  - Each row has the required cross coupling (split_ratio_pct, simulated, both polarizations, printed as a fraction and stored in %), length and gap (design_target) and bend radius 10 um.
- Not entered:
  - O-band 800 GHz delay-line width: the Fig. 9(b) caption repeats the panel (a) values (1.55 um, 0.781 um), while its axis (1.30-1.32 um) and the p.7 text assign it to the O-band 800 GHz design. The width is only circled in Fig. 4(b), not printed.
  - Footprint about 200 x 400 um "for the C-band" (p.6): the paper does not say which spacing. This sample-identity ambiguity is kept in the notes of both C-band rows.
  - 3 dB/cm delay-line loss: an assumed simulation input, in the notes.
  - Fig. 3 birefringence curves, Fig. 4 / Fig. 7 cost-function maps, Fig. 8 coupler ratio vs wavelength, Fig. 9 / Fig. 10 spectra: no printed values. Fig. 10 tolerances are qualitative.
  - 20-30 K thermal-control estimate: no value tied to a device.
  - "Up to 50 %" footprint / power reduction vs polarization diversity: a comparison claim, not a device metric.

## lit:han2018b (JLT 2018): 4 components, 43 metrics

- Fab `org_university_of_california_berkeley` and facility `org_marvell_nanofabrication_laboratory` on all 4 rows. The basis is p.3 Sec. III: "we fabricated a prototype switch in the Marvell Nanofabrication Laboratory at the University of California, Berkeley". This is a first-person statement with the place named (seok2015 precedent). Platform `soi` (two crystalline Si layers plus polysilicon, as for seok2015).
- `mems_switch_50x50` (switch_fabric.mems):
  - Max on-chip IL 14 dB TE / 20 dB TM, scope de_embedded, method unspecified (how the edge coupling was removed is not stated).
  - Max PDL 8.5 dB; simulated PDL < 1 dB over 1400-1700 nm.
  - Crosstalk > 60 dB, author_estimate.
  - 50 x 50 ports; footprint < 8.5 x 8.5 mm2 (derived).
- `switch_cell` (switch_fabric.mems):
  - Switching loss 4.2 dB TE / 1.9 dB TM: y-intercepts of the loss vs path-length fit, per_component, cutback, measured. The paper's word is "estimated".
  - Switching-element PDL 2.4 dB.
  - ON/OFF extinction > 40 dB for TE and for TM (measured); > 45 dB simulated for Coupler1.
  - Simulated OFF crosstalk > 90 dB.
  - Pull-in (turn-on) 40 V.
  - Measured turn-on / turn-off 46 / 33 us; designed about 2.3 us (simulated).
  - Simulated actuator resonances 216 / 775 kHz (COMSOL).
  - ON gap 80 nm; cell footprint 21609 um2 (derived from 147 x 147).
- `adiabatic_coupler1` (waveguide_platform.transition, Bus1 crystalline Si to movable polysilicon):
  - Simulated loss 0.33 dB TE / 0.71 dB TM at 1550 nm, and < 1 dB over 1400-1700 nm.
  - Taper 150 -> 850 nm over 90 um, Bus1 550 nm wide and 320 nm thick, polysilicon 380 nm, gap 80 nm.
- `bus_waveguides` (waveguide_platform.straight, Bus1 + Bus2 combined fit):
  - 3.1 dB/cm TE and 6.7 dB/cm TM (measured, fit slope).
  - 44 ps polarization-dependent delay for the longest path, derived from 17 ps/cm with Bus1 = Bus2 assumed.
  - Width 550 nm, thicknesses 320 / 340 nm, wings 100 nm, etch depths 220 / 240 nm, BOX 3 um.
- Not entered:
  - Coupler2 (150 -> 800 nm over 90 um): geometry only, no row. It is in the cell notes.
  - Edge couplers: no values.
  - Projected < 2 dB loss and 0.4 dB / < 0.5 dB PDL: projections that assume < 1 dB/cm propagation loss.
  - < 3.4 dB spectral variation over 1530-1610 nm (Fig. 7): no switch_fabric parameter for loss flatness. It is in the cell notes.
  - Turn-off voltage 25 V: no release-voltage parameter. It is in the cell notes.
  - PDL slope 3.6 dB/cm and PMD 17 ps/cm: no per-length parameters. They are in the bus notes.
  - Per-cell losses 0.046 / 0.098 dB/cell: the same fit as the dB/cm values. They are in the notes.
  - Mechanical-ringing level below -50 dB: a design statement without a device measurement.
  - 10-billion-cycle reliability: cited from ref. [27].
  - 3.7 dB 64 x 64 loss in the introduction: cited earlier work.
- Measurement wavelength of the Fig. 5 / Table I-II data is not stated: band `unspecified` with a note. I did not infer C band, because the paper gives no operating band for those measurements; Fig. 7 spans 1530-1610 nm.

## Judgment calls for the auditor

1. tait2014 0 rows. Alternative: one design `wdm.mrr` filter-bank row. I rejected it because every value with units comes from the cited Q / gain band.
2. padmaraju2014 ring class `resonator.ring` rather than `wdm.mrr`. It is a single drop filter locked to one laser, not in a WDM path, although the paper frames it as a demux ring.
3. padmaraju2014 ER under dithering entered as two derived rows (17.3 minus the printed reductions). These could instead go to notes only.
4. bois2015 coupler split ratios `simulated` rather than `author_estimate`. The length and gap are computed so that TE and TM both reach the required value, but the achieved TE / TM values are not printed. Each coupler is a separate design row (10 rows).
5. bois2015 channel spacing `simulated` (design value of a simulated filter).
6. han2018b switch crosstalk "< -60 dB" (Conclusions) kept as `author_estimate` > 60 dB, with a conflict note: Fig. 6 OFF levels are about -57 dB TE and -41 dB TM.
7. han2018b 46 / 33 us entered as rise_time_us / fall_time_us, with the criterion "not stated" (seok2015 precedent). They are RC-limited by the bias circuitry.
8. han2018b `pull_in_voltage_v` 40 V for "turn on at 40 V" of the bistable parallel-plate actuator (seok2015 precedent, 31 V).
9. han2018b the max IL scope is `de_embedded` (paper: "on-chip").

## Missing orgs

None. CMC Microsystems (bois2015) is in the registry as `org_cmc_microsystems` but was not used, because the paper reports no fabricated device. Marvell Nanofabrication Laboratory and UC Berkeley are already in the registry.

## Registry gaps

- `heater_gap_um` on resonator (padmaraju2014 1 um oxide between the Ti heater and the ring, p.2).
- Heater temperature tuning range in K (padmaraju2014 > 80 K, p.6).
- Release (turn-off) voltage of bistable MEMS switches (han2018b 25 V, p.5; seok2015 21 V). Proposed `release_voltage_v` on switch_fabric / phase_shifter.
- Per-length PMD / DGD (han2018b 17 ps/cm, p.6). Proposed `dgd_ps_per_cm` on waveguide_platform.
- Per-length PDL (han2018b 3.6 dB/cm, Table II p.5). Proposed `pdl_db_per_cm` on waveguide_platform.
- Insertion-loss flatness / spectral variation for switch_fabric (han2018b < 3.4 dB over 1530-1610 nm, p.5). Proposed `wdl_db` on switch_fabric.
- Linewidth-normalized WDM design parameters (tait2014 4.4 / 8.8 linewidths): no proposal, since it is a single theory paper.
