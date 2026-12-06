# Batch lit_465 report

Papers: lit:ibrahim2011, lit:akca2013, lit:yang2015, lit:kim2003. Verified 2026-12-05. Dry-run merge: +14 components,
+89 metrics, +0 attributes, 0 errors. No modulator rows (none of the four papers reports a device-level modulation
result of an EO modulator in the registry's sense), so no `component_attributes.csv`.

Each cached text matches its source row (page-1 titles checked). No garbled flags; the kim2003 text layer drops
symbols and numbers (<, +/-, f = 3 mm) on p.2, and p.2 has no cached render: values read from a page render made
in the scratch folder from `source.pdf`. yang2015 Table I and ibrahim2011 Fig. 4 / Fig. 9 read from renders.

## lit:ibrahim2011 (7 components / 29 metrics)

Fourth-order reconfigurable Si lattice filter (UC Davis, BAE Systems, AiDi), Optics Express 2011.

| component | class | metrics |
|---|---|---|
| cmp_lit_ibrahim2011_lattice_4cell | wdm.cascaded_mzi | 1-dB bandwidth 0.6 GHz (H21 flat-top) and 2 GHz (H11), rejection up to 30 dB across 95 FSRs, FSR 10 GHz (design), 4 stages, 300 um bend radius |
| cmp_lit_ibrahim2011_unit_cell | wdm.cascaded_mzi | 3-dB bandwidth 0.4 GHz (best) and 2 GHz, ring power coupling 8-99.4 % (derived from pole fits), FSR 10 GHz, 1 stage, 300 um bends |
| cmp_lit_ibrahim2011_ring_8p2mm | resonator.ring | round-trip loss 0.6 dB (derived from the 0.93 pole limit), FSR 10 GHz, perimeter 8200 um |
| cmp_lit_ibrahim2011_dc_ring_coupler | splitter.directional_coupler | split 47-53 % (derived, port not stated) |
| cmp_lit_ibrahim2011_wide_rib_wg | waveguide_platform.straight | 0.3-0.5 dB/cm measured; 3 um width, 250 / 250 nm rib / slab, 500 nm Si, 3 um BOX |
| cmp_lit_ibrahim2011_pin_ps_ring | phase_shifter.other | ~1.9 pi at 15 mA (Fig. 4, derived), ~4.2 dB current-induced loss at 15 mA (Fig. 4), 700 um, 500 nm width |
| cmp_lit_ibrahim2011_pin_mod_test | phase_shifter.other (test structure) | rise / fall < 10 ns (0.01 us, derived), thermal time constant ~20 us |

Not entered: diode threshold voltage 0.85 V and dc forward resistance < 12 ohm (p.3; no phase-shifter parameter);
drive current for pi (~3-4 mA, Fig. 4; no current parameter); pole magnitude range 0.08-0.93; 14 dB peak drop
between the 400 MHz and 2 GHz filters (relative, p.10); FIR spurious peaks < 1 % energy; tuning over the full 10 GHz
FSR (abstract; frequency, no GHz tuning parameter); no insertion loss printed anywhere.

Fab / facility: fab org_bae_systems on all 7 rows ("All device fabrication took place at the BAE Systems CMOS
foundry", p.5). `process_name` empty: printed only as "commercial silicon CMOS (foundry) process" with DUV and resist
reflow, no node or flow name. No facility. AiDi Corporation (affiliation 3) has no fabrication role.

Judgment calls:
1. Class of the lattice filter and of the single unit cell: `wdm.cascaded_mzi` (subtype text "cascaded MZI /
   lattice filter"); a merged ring-assisted MZI filter (fandino2016) used `wdm.other`. Unit cell and four-cell
   filter treated as separate devices (Sec. 4-5 vs Sec. 6; Fig. 1(a) vs 1(c)); the paper does not say explicitly
   that the single unit cell is a separate die structure.
2. Ring round-trip loss 0.6 dB: separate `resonator.ring` row (roundtrip_loss_db is not allowed on wdm), basis
   `derived` (model extraction from the fitted pole; the paper says "estimated"). Alternative: author_estimate.
3. Directional-coupler split 47/53 entered as split_ratio_pct 47-53 `derived` (inferred by the authors from the
   99.4 % maximum ring coupling); not a measured coupler.
4. Speed rows (< 10 ns, ~20 us) on a separate `phase_shifter.other` test-structure row (the paper calls it a
   "modulator test structure"; the modulator class has no rise-time parameter, carrier-injection phase shifters
   are `phase_shifter.other` in merged data, e.g. aflatouni2015). Text says 1 kHz drive for Fig. 5(c), caption 10 kHz
   (noted).
5. Waveguide loss 0.3-0.5 dB/cm assigned to the wide 3 um waveguide (p.3 says so; p.7 calls it "our measured
   waveguide loss" without width) - `measured`, method unspecified.
6. Wavelengths: no measurement wavelength printed except the Fig. 9 axis (1547-1554 nm, used for the 30 dB
   extinction row); the rest carry 1550 nm inferred ("near 1.55 um", p.4).

## lit:akca2013 (3 components / 19 metrics)

SiON adiabatic coupler and AWG spectrometer for OCT (Univ. Twente, Med. Univ. Vienna), Optics Express 2013.

| component | class | metrics |
|---|---|---|
| cmp_lit_akca2013_adiabatic_coupler | splitter.adiabatic | excess loss 2.5 dB measured (normalized to a straight waveguide, 1250-1400 nm), gap 800 nm, taper 3500 um, widths 2000 / 1600 / 1800 nm, core 1000 nm, BOX 8 um |
| cmp_lit_akca2013_awg_spectrometer | wdm.awg | FSR 136 nm and centre 1250 nm (design, author_estimate), m = 9, dL 7.6 um, M = 510, excess loss 1.5 dB (author_estimate, origin not stated), min bend radius 500 um, width 1800 nm |
| cmp_lit_akca2013_facet_taper | fiber_chip_coupler.edge | 3 dB fiber-to-chip coupling loss (loss-budget term, author_estimate, scope unspecified), 8 deg facet, 3000 nm end width |

Not entered: coupler splitting ratio +/- 1.76 dB (p.4; per-port split deviation, no parameter); simulated ideal
coupler flat over > 150 nm (no criterion stated); 5 % splitting-ratio degradation at 1320 nm; DGD printed as "6 us"
over 3.5 mm (p.9; implausible unit, and dgd_ps is not allowed on splitters); AWG wavelength resolution 0.21 nm
(design), 0.22 nm (Sparrow, AWG-limited), 0.225 nm (overall with camera), 0.29 nm at 1320 nm (p.1, p.5, p.8) - no
parameter; all OCT system values (74 dB SNR, 7.5 um axial resolution, 1.4 mm depth, 16 dB roll-off, 0.36 cm3);
objective-lens loss 1.5 dB (setup); SiON index 1.54 / cladding 1.4485 kept in core_material / cladding text.

Fab / facility: none. Process described in the passive voice; authors at two orgs. MESA+ appears only in the
affiliation (no "performed at" statement): not a facility.

Judgment calls:
7. The facet-taper row exists only for the 3 dB loss-budget term (p.8 improvement list); per facet or both facets
   is not stated (scope unspecified). Auditor may prefer dropping the row and keeping the value in notes.
8. AWG excess loss 1.5 dB `author_estimate` (no AWG loss measurement described) vs measured.
9. Coupler width labels: text (w1 2 um -> w3 1.8 um, w2 1.6 um -> w3 1.8 um) used over the Fig. 1(b) caption
   (w2 = 1.8, w3 = 1.6 um); conflict in notes.

## lit:yang2015 (1 component / 22 metrics)

Thermo-optically tunable 8-channel Si AWG with TiN heater (NTU, A*STAR IME), IEEE PTL 2015.

| component | class | metrics |
|---|---|---|
| cmp_lit_yang2015_tunable_awg_8ch | wdm.awg | 3.2 nm spacing measured, 400 GHz design, FSR 25 nm (label on the measured Fig. 6), centre 1550 nm design, loss ~5 dB (scope unspecified), shift ~5.0 nm at 1.26 W (Fig. 8 read) and 5.2 nm simulated, 1260 mW, ~4.0 pm/mW (derived), Table I design geometry (m = 50, 23 arms, dL 28 um, pitch 2.8 um, heater width 10 um), TiN 120 nm, rib 800 nm / channel 500 nm, Si 220 nm, slab 100 nm (Fig. 2(a) label), BOX 2 um |

Not entered: "above 600 GHz channel tunability" as a frequency (no GHz tuning-range parameter; nm shift entered from
Fig. 8 instead); heater-to-waveguide oxide 1.2 um (Fig. 2(a) label; heater_gap_um not allowed on wdm); heater
stripe spacing 4 um (no parameter); simulated temperature rise ~53 K and < 1 K variation; Cu-induced loss
< 0.25 dB/cm and 98 % power saving (cited, refs. 17-18); crosstalk and channel non-uniformity (not printed; not read
off Fig. 6).

Fab / facility: none (passive "was fabricated on an 8-inch SOI wafer"; authors at NTU and IME).

Judgment calls:
10. FSR 25 nm `measured` because the label is printed on the measured spectrum (Fig. 6); Table I gives the same
    design value.
11. Pitch 2.8 um entered as design_target although Table I prints "[15]" beside it (reads as the source of the
    pitch rule, the value is this AWG's design).
12. Tuning efficiency 4.0 pm/mW is arithmetic on a figure reading (not printed); drop if the auditor prefers only
    printed values.

## lit:kim2003 (3 components / 19 metrics)

1100 x 1100 port 3D MEMS optical crossconnect (Bell Laboratories, Lucent Technologies), IEEE PTL 2003. In scope as a
free-space switch fabric with fiber I/O built on lithographic MEMS chips (as merged ryf2002 / mizukami2011).

| component | class | metrics |
|---|---|---|
| cmp_lit_kim2003_mems_oxc_1296 | switch_fabric.mems | fiber-to-fiber IL mean and maximum for each Table I cutoff (2.14 / 4.0 dB at 1102 x 1103; 2.21 / 10.0 at 1173 x 1181; 2.18 / 6.0 at 1157 x 1162; 2.10 / 3.5 at 1045 x 1046; 2.00 / 3.0 at 910 x 910), PDL < 0.1 dB (design statement, author_estimate), 1296 inputs / outputs (design) |
| cmp_lit_kim2003_si_microlens_array | micro_optics.other | focal length 3000 um (printed 3 +/- 0.03 mm), double-path IL 0.7 dB per lens, alignment +/- 2 um to the fiber arrays (author_estimate) |
| cmp_lit_kim2003_si_faceplate_fiber_array | fiber_interface.other | fiber-to-grid error < +/- 1 um typical (author_estimate), pitch 1250 um, 1296 fibers |

Not entered: loss stability within 0.2 dB over 2 days without feedback (Fig. 3, p.3; no parameter); path-length
variation loss < 0.1 dB (design); mirror data (0.875 mm diameter, 5 um thick, Au 40 nm, radius of curvature
> 400 mm, 5.5 deg maximum tilt; no row: no mirror parameters); microlens aberration < lambda/10, focal-length
uniformity < 1 %, excess loss < 1 dB (design targets); training time < 15 h; loss-variation causes from the
authors' earlier 256 x 256 work (cited). Wavelength of all loss data not stated (testset laser 1.31 or 1.55 um):
band unspecified.

Fab / facility: fab org_lucent_bell_labs on the switch-core row only.
Missing org (report only): "NJ Nanotechnology Consortium" - acknowledgment, p.3: "members of the NJ Nanotechnology
Consortium for fabrication of the mirror devices"; role fab (borderline, staff-level thanks for fabrication) for the
MEMS mirror arrays, which have no row; not in organizations.csv / org_aliases.csv. Alias gap: the printed
"Bell Laboratories, Lucent Technologies" (p.1 footnote) has no alias row; mapped to org_lucent_bell_labs.

Judgment calls:
13. Fab org_lucent_bell_labs from "We have built and tested more than ten crossconnect switch cores" (first-person
    build statement, all authors at Bell Laboratories, Lucent Technologies). The merged ryf2002 / mizukami2011 rows
    have no such statement and stay empty. Auditor may prefer empty (assembly, not fabrication).
14. Table I entered as 5 mean + 5 maximum rows (maximum = the nonblocking filter's loss cutoff, qualifier le). The
    10 dB row is the full trained set (1173 x 1181).
15. Microlens and fiber-array rows: chip-scale lithographic parts of the free-space fabric (Si wafer lenses, Si
    faceplates). Microlens IL scope per_component with "double pass" in includes; spread types of the +/- values not
    stated (notes, no statistic rows).

## Registry gaps (value + locator + proposed definition)

- `spectral_resolution_nm` (wdm): akca2013 0.21 nm design / 0.22 nm AWG-limited (Sparrow) / 0.225 nm overall /
  0.29 nm at 1320 nm (p.1, p.5, p.8). "Wavelength resolution of a spectrometer AWG / echelle (criterion and whether
  detector-limited in condition)".
- `tuning_range_ghz` (wdm, resonator, laser): yang2015 "above 600 GHz" (p.1, p.4); ibrahim2011 full 10 GHz FSR
  (abstract). "Frequency tuning range of a channel / resonance as printed".
- `loss_stability_db` (switch_fabric, fiber_interface): kim2003 within 0.2 dB over 2 days, no feedback (Fig. 3, p.3).
  "Peak-to-peak drift of an established connection's loss over the stated time without active control".
- `heater_gap_um` on wdm: yang2015 1.2 um (Fig. 2(a)).
- `forward_voltage_v` / `series_resistance_ohm` and a drive-current parameter on phase_shifter: ibrahim2011 0.85 V
  threshold, < 12 ohm (p.3), I_pi ~3-4 mA (Fig. 4).
- `split_deviation_db` (splitter): akca2013 +/- 1.76 dB (p.4).
- `roundtrip_loss_db` on wdm (used a resonator.ring row instead): ibrahim2011 0.6 dB (p.7).
