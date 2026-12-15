# lit_623 batch report (2026-12-14)

Papers: melloni2010, guo2021a, zhang2017g, guidry2020. Total 17 components, 189 metric rows, no modulators. Page-1 titles match the source rows. `merge_component_staging.py --dry-run`: 0 errors.

| paper | components | metrics |
|---|---|---|
| melloni2010 | 5 | 37 |
| guo2021a | 6 | 111 |
| zhang2017g | 1 | 20 |
| guidry2020 | 5 | 21 |

## melloni2010

Rows: `crow_delay_line_b89` (resonator.coupled_rings), `crow_directional_coupler` (splitter.directional_coupler), `phcw_delay_4mm` (waveguide_platform.slow_light), `phcw_injector` (waveguide_platform.other), `wire_facet` (fiber_chip_coupler.edge).

Judgment calls:
- The delay, loss and group-index values are printed as this paper's own results on its own SOI chips (p.3, p.6-8). The authors' earlier glass delay lines are cited only and are not entered.
- 89 GHz is printed as "bandwidth" with no level. Entered as `bw_3db_ghz`, `author_estimate`, with a note.
- FSR 440 GHz, 12 mW per half FSR and the coupling coefficients are `author_estimate`: design values or origin not stated.
- No wavelength is printed for the ring delay line. L band inferred from the Fig. 3 passbands near 1571 and 1575 nm.
- Group index 40 is `measured`: p.5 states it in the design description, Fig. 5(b) shows it at 1560 nm.
- `phcw_injector` (> 90 %, < -15 dB) and `wire_facet` (30 % / 10 % reflectivity) are `author_estimate`: no measurement shown. The injector sentence cites refs. 7, 10, 11 for the concept; delete the row if it reads as a cited value.
- Fab org_university_of_glasgow, facility org_james_watt_nanofabrication_centre (p.3, p.14), as for grillanda2014. Politecnico di Milano and St. Andrews only designed the devices.

Not entered:
- Waveguide loss 1-3 dB/cm (p.4): cited to ref. 6. Loss 2.5 dB/cm and group index 4.2 (p.7): assumed inputs.
- Effective ring loss 10 dB/cm (p.12): same quantity as the 0.16 dB round-trip loss, in its note.
- 132 mW for 12 misaligned rings (p.12): worst-case calculation, in notes.
- Other chains (6-20 rings, 27-125 GHz, p.4): design range, no results.
- Fig. 3(b), (c) ripple-limited loss and delay for 2-8 rings: not read off.
- BER, OSNR penalty and the 7 dB pulse extinction ratio: link results.

## guo2021a

Rows (all mode_converter.converter, design, 3D FDTD): `dual_output_te1_te2`, `dual_output_te2_te3`, `dual_output_te1_te2_te0_only`, `f1_te0_te2_te1_te3`, `f2_te0_te4_te1_te5`, `f3_te0_te6_te1_te7`.

Judgment calls:
- The paper's conversion efficiency is target-mode power over total output power (Eqs. 2b, 3b, 4b), a mode purity. No parameter exists (castro2005, chen2021c, ohana2014 were handled the same way). Values stay in notes.
- Printed conflict: p.6 claims insertion loss < 0.9 dB over 140 nm and 90 nm for the dual-output converters. Fig. 5 exceeds 0.9 dB inside both windows. The crosstalk limit holds, so only crosstalk > 10 dB is entered over the window, with a note.
- 1550 nm values of both dual-output converters, F2 and F3 are read off Figs. 5, 9, 10 and stay `simulated`. F1 values are printed.
- Window ends for all but F1 (1.47-1.59 um printed) are figure readings, +/-10 nm.
- The TE0-only variant (p.8) is its own row because its dimensions differ. Its 1550 nm is inferred.

Not entered:
- TE1 + TE3 converter (modules A + C): only a field plot and lengths, no printed performance.
- Tolerances on duty cycle, under-etch and module spacing (Tables I-V): not lateral widths. Dual-output and F1 windows are partly in notes.
- Output power ratio: `imbalance_db` is not allowed on this class.
- Taper and grating-slot positions of Table VI: no matching role parameter.

## zhang2017g

Row: `ac_yjunction_te0_te1_mux` (mode_converter.mdm_mux).

Judgment calls:
- The measured loss covers multiplexer, bus and demultiplexer with grating couplers normalized out: scope `de_embedded` with `includes` (chang2018d precedent). Not halved.
- The printed "< 1.5 dB" is slightly exceeded by the TE0 trace of Fig. 5 (about 1.7 dB at 1510-1565 nm). Printed bound kept with a note; per-channel 1550 nm readings added.
- Fab empty: passive fabrication sentence, authors at two organizations.

Not entered: single-multiplexer crosstalk versus coupler length (Fig. 2(a), strong oscillation at 180 um, no printed value); gap and etch-depth tolerance (notes); Y-junction angle 11.4 deg (no parameter, notes); grating couplers (no value).

## guidry2020

Rows: `ring_d100_w3000`, `ring_d100_w1850` (resonator.ring), `microcomb_d100` (laser.comb, as guidry2021), `opo_d55` (frequency_converter.other, as bose2024), `inverse_vertical_coupler` (fiber_chip_coupler.grating, as dory2019).

Judgment calls:
- arXiv v1 was read; the Optica version was not available for comparison.
- Intrinsic Q values are `author_estimate`: fit and coupling regime not described.
- D2 = 61 MHz is `simulated`: the Fig. 3 caption extracts it from the simulation, although the text speaks of measuring the dispersion.
- FSR of about 320 GHz is read from the sideband spacing in Fig. 3(b).
- The 55 um OPO ring has "the same cross-section as before", read as 1850 x 530 nm. The 3.0 um ring of Fig. 1(c) is the other candidate. Drop its width row if the auditor finds this too loose.
- Coupler 31 % scoped `per_coupler`: printed as the coupler's efficiency, separation from the pair not described. The 3-dB width (about 130 nm) is read through the fringes.
- Fab org_stanford_university ("We fabricate", p.1, all authors at Stanford); facilities SNF and SNSF (p.4).

Not entered: bulk 4H-SiC absorption (Table 1, crystal sample); nonlinear index; projected Q above 10^7; 0.3 dB/cm (cited); simulated soliton.

## Registry gaps

- Delay of a slow-light waveguide: 82 ps (melloni2010 p.8). `group_delay_ps` is not allowed on waveguide_platform; proposal: allow it.
- Loss per delayed bit: 0.6 and 0.35 dB/bit at 100 Gb/s, or 35 dB/ns (melloni2010 p.7, p.8). Proposed `delay_loss_db_per_ns`: insertion loss per unit of group delay.
- Mode purity: 97.1 % and 98 % (guo2021a p.8). Proposed `mode_purity_pct` (mode_converter): target-mode power over total output power.
- Etch-depth and gap tolerance windows (guo2021a Tables I-V, zhang2017g p.5).
- Thermo-optic response time without a definition: about 10 us (melloni2010 p.6).
- Heater resistance on a resonator: about 1.8 kohm (melloni2010 p.4).
- Kerr index of the core: 6.9 +/- 1.1 x 10^-15 cm2/W (guidry2020 p.3).

## Missing organizations

None.
