# lit_639 batch report

Date 2026-12-15. Papers: heideman2012, morichetti2014, haurylau2006. Total 12 components, 88 metric rows, no attribute rows (no modulators). Page-1 title matches the source row for all three. Dry run: 0 errors.

## lit:heideman2012: 7 components, 50 metrics

Single-stripe TriPleX (Si3N4 100 nm) ring sensors at 850 nm, LioniX BV. No earlier TriPleX row in `data/components` holds these devices (checked by fab, process name and 840-870 nm wavelength).

- `ring_r50_l200` (resonator.ring, 13): measured spectrum (FSR, FWHM, extinction), VCSEL-swept FSR, calculated FSR / FWHM / extinction / bulk sensitivity, geometry.
- `ring_sensor_chip` (resonator.ring, 4): bulk sensitivity (two liquids), about 10 dB fiber-to-fiber loss, core thickness.
- `ring_r50_series` (resonator.ring, 10) and `ring_r75_series` (resonator.ring, 11): calculated FSR of Table I per coupler length.
- `bend_r50`, `bend_r75` (waveguide_platform.bend, 3 each): theoretical bend loss.
- `vcsel_ss85` (laser.vcsel, 6): purchased Optowell VCSEL characterized by the authors.

Not entered:
- Platform losses on p.3: double stripe < 0.2 dB/cm at 1.55 um (application requirement) and single stripe < 1 dB/m (refs. 52, 53). Earlier ring devices (refs. 37, 45, 60), box and double-stripe layouts: cited or geometry only.
- Table I FSR 560 pm at R 50 um / 200 um: same design as the text value 562 pm; kept in the note.
- On-chip spot-size converter (25 nm to 100 nm thickness, p.9): no performance value, no row.
- Q, finesse, drop loss: not printed. Fig. 10 gives through and drop power in uW without a normalization to the input, so no drop loss was read.
- Surface sensitivity 229 pm/nm (p.6), index resolution 1e-6 RIU (p.11), peak resolution 0.1 pm (p.10), drift 1 pm/h (p.10): no parameter.
- Bulk sensitivity uncertainty (+/- 22 nm/RIU): in the note.
- VCSEL spectral width < 50 pm (p.8): instrument limit. FAU: no value. Si photodiodes (Thorlabs, 0.35 A/W, p.9): readout equipment.

## lit:morichetti2014: 5 components, 38 metrics

- `si_channel_waveguide` (waveguide_platform.straight, 5)
- `ssc_su8_inverse_taper` (fiber_chip_coupler.edge, 2)
- `clipp_monitor_w480` (photodetector.other, 7)
- `racetrack_clipp` (resonator.ring, 14)
- `two_ring_filter_clipp` (resonator.coupled_rings, 10)

Not a duplicate of merged grillanda2014 (Optica 2014): different ring (516 um, 51 pm, FSR 1.115 nm there; 644 um, 36 pm, 0.86 nm here) and a different printed waveguide loss (< 1.5 vs 2 dB/cm). Not a duplicate of melloni2010 (delay line).

Not entered:
- CLIPP sensitivity -30 dBm, dynamic range 40 dB, response time 50 us, conductance change, readout noise (p.3): no parameter; in the component notes.
- Relative intensity perturbation 1.65e-3, index perturbation 5e-7, 0.4 mrad, 2.7 mK equivalent (p.5): no parameter for these classes (`delta_neff` covers phase_shifter and modulator only); in notes. The abstract prints 0.2 mrad.
- Pockels coefficient 0.1 pm/V (p.5): inferred material value.
- 70 pm/C thermal shift (p.8): cited (ref. 40). 80 dB intensity drop at the metal (p.2): no parameter, origin not stated.
- 1 um wide CLIPP waveguide (Fig. 2): no value that fits a parameter, no row.

## lit:haurylau2006: 0 components

Roadmap / requirements paper. All numbers are ITRS-based projections or generic models: allowed conversion delay 180-370 ps and 17-18 mW (p.3), power-delay products of a Ge MSM receiver and of MZ / resonator modulators (Figs. 6, 8; the 1.7 pF/mm load is an assumption), delay and pitch of idealized square Si and polymer waveguides with a 1.1-index cladding and an imposed 20 % crosstalk limit (Figs. 3, 9), WDM channel counts (Fig. 11). No device is designed or built, and delay per length, power-delay product and pitch at a crosstalk limit have no parameter.

## Missing organizations

- "Optowell Co., Ltd." (heideman2012 p.8 Sec. VI-B): fab of `vcsel_ss85` (purchased device under test). Field left empty.

## Judgment calls

1. heideman2012 extinction: printed about 15 dB "from these measurement data", but the Fig. 10 through dips are about 5 dB and the drop contrast about 13 dB. Printed value kept as `measured`, port not stated, conflict in the notes.
2. heideman2012 `ring_sensor_chip`: the ring design of the fluidic, beaker and insertion-loss chips is not stated, so their values are on a separate row and not on the R 50 um ring (D159).
3. heideman2012 bulk sensitivity 110 nm/RIU is `derived` (shift over index step, shown in the text). Merged vos2007 and samusenko2016 use `measured`.
4. heideman2012 Table I: two series rows with one calculated FSR per coupler length instead of 11 rows; `row_kind` fabricated because p.7 calls them the fabricated chips (D80e).
5. heideman2012 bend rows: fabricated on the same ground, loss `simulated`. Merged epping2015 bends are `design` because those bends were not stated to exist.
6. heideman2012 fab org_lionix (first person, all authors LioniX, colleagues thanked for production), `process_name` "TriPleX".
7. heideman2012 VCSEL kept as a characterized purchased device (camatel2008, mercer1991). Two output powers entered: 185 uW at 4 mA (origin not stated) and 12 uW in the fiber at 5 mA.
8. morichetti2014 fab Glasgow / facility JWNC from the staff thanks "for the fabrication of the devices", same as merged grillanda2014.
9. morichetti2014 `clipp_monitor_w480`: row carried by `capacitance_ff` only (stray 160-800 fF measured, access about 5 fF estimated). grillanda2014 has no separate CLIPP row. Delete if capacitance alone does not justify a row.
10. morichetti2014 `tuning_efficiency_pm_per_v` 0.055 is the parasitic shift caused by the monitor drive, not a tuning function; said so in condition and notes.
11. morichetti2014 intrinsic Q 55,000 `author_estimate` (extraction not stated, D403). Waveguide loss 2 dB/cm `author_estimate` (as grillanda2014), 5 dB/facet `measured` (D167).
12. morichetti2014 figure reads: through-port extinction 6 dB (Fig. 3(b)), mode splitting 7.2 GHz and heater shift 0.48 nm (Fig. 5(c)).
13. morichetti2014 ng 4.22 does not match the printed FSR and length (about 4.37); kept as printed with a note.

## Registry gaps

- `monitor_sensitivity_dbm` (photodetector): lowest guided power resolved by an in-line monitor. -30 dBm, morichetti2014 p.3.
- `dynamic_range_db` (photodetector): optical power range over which the monitor response is usable. 40 dB, morichetti2014 p.1, p.3.
- `response_time_us` (photodetector): response time as stated. 50 us, morichetti2014 p.3 (`rise_time_us` covers phase_shifter and switch_fabric only).
- `surface_sensitivity_pm_per_nm` (resonator): resonance shift per nm of adsorbed layer. 229 pm/nm simulated, heideman2012 p.6 Eq. (9).
- `detection_limit_riu` (resonator): about 1e-6 RIU, heideman2012 p.11.
