# Batch lit_450 report

Distilled 2026-12-04. Papers: lit:yoo2021, lit:urata2022, lit:lu2015c. Totals: 8 components / 41 metrics
(lu2015c 6 / 35, urata2022 2 / 6, yoo2021 0 / 0). Dry run
(`merge_component_staging.py data/_staging/components/lit_450 --dry-run`): 0 errors; the three warnings printed are
on rows of other batches already merged (guo2024a, ni2025b, yang2018c), none in this batch. Helper script: scratchpad
`lit_450/build.py` (writes both CSVs).

Page-1 title check: all three cached texts are their source rows' papers. yoo2021 is the IEEE JLT invited tutorial
(Vol. 40 No. 8, 2022-04-15; online 2021-12-21). urata2022 is the arXiv v1 preprint (2208.10041). lu2015c is the IEEE
Photonics Journal paper (Vol. 7 No. 1, Feb. 2015). No garbled pages flagged; lu2015c Tables 1-2 and the "±" signs were
read from the page renders (the text layer drops "±" and the minus signs).

## lu2015c (6 components / 35 metrics)

Silicon 4x4 Benes electro-optic switch, six 2x2 MZI elements with p-i-n diodes (EO switching) and n- doped Si heaters
(phase-error trim); SJTU authors.

| component | class | metrics |
|---|---|---|
| cmp_lit_lu2015c_benes_4x4 | switch_fabric.mzi_mesh | 17: on-chip IL 5.8-7.7 dB (author_estimate), fiber-to-fiber 25.0-30.6 dB (Fig. 4(a)), on-chip ~10 dB at 000000 (Fig. 3), IL variation 4.6 dB (printed ±2.3), crosstalk worst 12 dB / accumulated > 9.6 dB / ~15 dB (000000) / ~10 dB (111111), TO power 33.7 mW, EO power mean 14.3 mW and 0-24.6 mW, 4 x 4 ports, footprint, 500 x 220 nm, 60 nm slab |
| cmp_lit_lu2015c_mzi_element | switch_fabric.mzi_mesh | 4: EO P_pi 4.5-8.1 mW (Table 1, n = 6), p-i-n length 356 um, 2 x 2 ports |
| cmp_lit_lu2015c_si_heater | phase_shifter.thermo_optic | 2: trim power 0.81-8.1 mW per element (Table 1), heater length 89 um |
| cmp_lit_lu2015c_mmi_crossing | crossing.mmi | 6: 0.17 dB per crossing (cutback 10 / 20 / 30), MMI 1.15 x 4.77 um, 0.9 um port, 500 nm access, 90 deg |
| cmp_lit_lu2015c_output_dc | splitter.directional_coupler | 3: 6.2 dB splitting loss toward the fiber array (FDTD, simulated), gap 200 nm, 13 um |
| cmp_lit_lu2015c_gc | fiber_chip_coupler.grating | 3: 7.5 dB per facet at 1550 nm (method unspecified), period 640 nm, etch 70 nm |

Not entered:
- Insertion-loss increase of about 4 dB from 000000 to 111111 (p.5): a difference; the 111111 level is not printed.
- 50 Gb/s QPSK switching with EVM <= 13.6 % vs 12.9 % back-to-back (p.8, Fig. 5): no switch_fabric parameter
  (data_rate_gbps is limited to photodetector / laser / modulator); in component notes.
- Mean of the six Table 1 EO powers (6.4 mW) and per-element values one by one: range row only, values in notes.
- Doping levels (p+ / n+ about 1e20 cm-3, 0.8 um from the edges; heater n- about 8e16 cm-3): in core_material.
- "Double-gate" element crosstalk < -30 dB (p.7): cites ref. [26], not this device.

Missing fab / facility orgs: none. Fabrication sentence "fabricated using CMOS compatible processes" (p.4) names no org
or process: fab, facility and process_name empty. Acknowledgment lists only grants.

Judgment calls:
1. On-chip IL 5.8-7.7 dB entered as one `range` row (statistic range) with `author_estimate`: it is fiber-to-fiber
   minus 2 x 7.5 dB and the FDTD-simulated 6.2 dB splitting term. The two ends equal the centre of the Fig. 4(a)
   dashed trend band at the first and last state (27.1 / 28.9 dB minus 21.2 dB), so "average" refers to the trend
   band, not to a per-state average.
2. "±2.3 dB" on-chip variation stored as il_nonuniformity_db 4.6 dB `derived` (suzuki2017 precedent, max minus min =
   2 x half-width); it matches the 4.6 dB width of the Fig. 4(a) dashed band.
3. The p-i-n EO switching power is entered as p_pi_mw on the element row (cross -> bar = pi, p.4); the p-i-n phase
   shifter is not split into a modulator.phase row (EO switch elements stay switch_fabric, campenhout2009 /
   guo2017a precedent). Element class mzi_mesh because the six elements are characterized inside the fabric (D158).
4. The heater gets its own phase_shifter.thermo_optic row because its trim power has no switch_fabric parameter
   (tuning_power_mw is not allowed there); the total 33.7 mW stays on the 4x4 row as power_consumption_w.
5. Grating coupler 7.5 dB: scope per_coupler (printed "per facet"), method unspecified, basis measured (printed as the
   paper's own result; isolation method not stated).
6. Output directional coupler 6.2 dB: insertion_loss_db per_component `simulated` (intended split toward the fiber
   array, not excess loss); row_kind fabricated (on the chip, D80e).
7. Platform soi_rib for the switch, element, heater, crossing and coupler ("silicon ridge waveguides with a slab
   thickness of 60 nm" for the whole 4x4 switch, p.4); the grating coupler is `soi` (shallow-etched grating, not a
   ridge).

Registry gaps: none blocking. Possible: a data-rate / signal-quality parameter (EVM %) for switch_fabric (lu2015c p.8,
50 Gb/s QPSK, EVM <= 13.6 %); proposed definition "line rate and format switched through the fabric with the stated
quality criterion".

## urata2022 (2 components / 6 metrics)

Google Apollo / Palomar 3D MEMS optical circuit switch (OCS) in production; arXiv v1. In scope as a fiber-coupled free-
space switch fabric built on lithographic MEMS mirror-array chips (D424, as mizukami2011 / ryf2002).

| component | class | metrics |
|---|---|---|
| cmp_lit_urata2022_palomar_ocs | switch_fabric.mems | 5: IL typically < 2 dB (fiber_to_fiber, incl. splices / connectors), Fig. 9(a) histogram 0.55-1.5 dB over 18,496 connections (extracted), 136 x 136 duplex ports, maximum system power 108 W (author_estimate) |
| cmp_lit_urata2022_collimator_array | fiber_interface.other | 1: lens-array placement accuracy < 1 um ("sub-micron", author_estimate) |

Not entered:
- Return loss typically -46 dB, nominal spec < -38 dB (p.8; p.2 "return loss of -38dB"), Fig. 9(b) about 45-47.7 dB
  across 136 input / output ports: back_reflection_db is not allowed for switch_fabric (registry gap below).
- "Millisecond-scale" switching time (p.2) and commercial 10-20 ms (p.5, other systems): no number for Palomar.
- Table 1 (p.4) OCS technology comparison: cited systems (rule 3).
- Driver "tens of milliwatts per mirror and port" (p.5): a generic statement about well-designed drivers, not
  Palomar's value.
- Circulators (p.9-10, Fig. 11): bulk birefringent-crystal / garnet Faraday-rotator parts (D411), no numbers.
- WDM transceivers (CWDM4, DML / EML, DSP) and Fig. 12 simulated receiver sensitivity: link-level, no device metrics.
- MEMS die: 176 mirrors per die, 136 used, four comb-drive regions per mirror, gold coating, DRIE process: no
  performance metric of the die itself (in OCS core_material / notes).
- Apollo layout (256 OCS max, 60 kW UPS per fabric): system facts, not components.

Missing fab / facility orgs: none entered. All authors Google LLC (org_google exists); the paper says the OCS was
"internally developed" and that MEMS dies are tested "at the wafer foundry" (p.8, foundry not named). No sentence
names the org that fabricated or assembled the switch ("we developed custom testers, alignment, and assembly
stations", p.8, describes tooling), so fab is empty (D80b). Unnamed MEMS wafer foundry: name not printed.

Judgment calls:
8. IL "typically < 2 dB" (p.8) vs "worst-case insertion loss of 2dB" (p.2): one row as the p.8 statement (lt,
   typical) with the p.2 wording in notes; the Fig. 9(a) histogram supports both (all bins below about 1.5 dB).
9. Fig. 9(a) range row added from the histogram (extracted_from_figure, n_samples 18,496); the histogram peak (about
   0.9 dB) is only in notes (no `mode` statistic).
10. Maximum system power 108 W: `author_estimate` (rating vs measurement not stated); the auditor may prefer
    `measured`.
11. Collimator-array row rests on one stated tool accuracy ("sub-micron", entered as placement_error_um 1, lt,
    author_estimate). Borderline: the auditor may delete the row if a tool capability does not count as a component
    metric.
12. Wavelength: none stated for any Palomar value; band unspecified + note (the transceivers are CWDM4 O band, but the
    Fig. 9 data are not tied to a wavelength).

Registry gaps:
- back_reflection_db (or a return-loss parameter) for switch_fabric: Palomar return loss typical 46 dB, spec > 38 dB,
  Fig. 9(b) 45-47.7 dB (p.8). Proposed: allow back_reflection_db on switch_fabric with the definition "reflection back
  into the input port of a connected path, positive dB below the input".

## yoo2021 (0 components / 0 metrics)

Invited tutorial (abstract: "This Tutorial ... broadly surveys state-of-the-art photonic switching technologies"). Every
device value is attributed to cited work, including the author's own group results, reproduced with "Courtesy of [N]"
captions or reference brackets: 3D MEMS (Lucent, [97]), foundry 128x128 and stitched 240x240 SiPh MEMS switches ([100],
[102]), 16x16 Ti:LiNbO3 dilated switch ([135]), GF CMS90WG 8x8 NMZS switch ([113]), 4x4 MZS system-on-chip ([110]),
MRR and NOEMS switches ([116], [119]), III-V/Si MOS phase shifter ([155]), BTO BEOL ([156], [157]), LIONS / Flex-LIONS /
Thin-CLOS AWGR devices ([25], [37], [39], [40], [49], [173]), Sirius ([77]), InP 8x8 WSS ([167]). The p.23-24 sentence
comparing a 128x128 50 GHz SiN AWGR (typically 8 dB, -25 dB) with 32x32 200 GHz AWGRs (3 dB, -40 dB) is a generic
estimate, not a device of this paper. Not entered (rule 3, D259 / D408). No missing orgs, no registry gaps.
