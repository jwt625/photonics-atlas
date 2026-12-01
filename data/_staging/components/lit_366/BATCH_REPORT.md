# Batch lit_366 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7, DevLog-007 rulings through D869).
Papers: lit:kues2019, lit:ohana2014, lit:halir2012a, lit:stern2015. Page-1 titles match the source rows (kues2019: see
below). Validation: `merge_component_staging.py data/_staging/components/lit_366 --dry-run` -> +6 components,
+47 metrics, 0 errors (the two warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| kues2019 | 0 | 0 |
| ohana2014 | 3 | 21 |
| halir2012a | 1 | 9 |
| stern2015 | 2 | 17 |
| total | 6 | 47 |

## kues2019 (arXiv 2001.02356 "Integrated micro-comb sources for quantum optical applications" = Nature Photonics review "Quantum optical microcombs")

The cached file is the arXiv version of the listed review (same authors, same DOI in source.json, different title);
kept, noted. 0 rows: a review with no device of its own.
- Fig. 1-4 are reproduced from refs. 19-22, 27, 65 (200 GHz doped-silica micro-ring photon comb, correlation matrices, time-bin
  / frequency-bin states): cited work, D259 / D408 (several are the authors' own earlier papers).
- p.13 quantum frequency processor values (25 GHz spacing, < 3 % residual scattering, fidelity 0.99998, 40 nm parallel
  Hadamard gates) are from ref. 108; p.14 modulator bandwidths (~100 GHz, 50 GHz commercial) from ref. 110 and
  generic: cited (rule 3).
- No measurement or design of the authors' own in this text.

## ohana2014 (Mode conversion based on dielectric metamaterial in silicon, Opt. Express 2014)

3 components / 21 metric rows, all `row_kind design` (CMT / EMT design, 3D FDTD; no fabrication; fab / facility empty):
- `cmp_lit_ohana2014_emt_tm0_tm3` (10): crosstalk with TM0 23.9 dB at 1550 nm; crosstalk > 12.5 dB over 1530-1555 nm
  (printed "about 25 nm", window read off Fig. 9); insertion loss 0.177 dB from the printed total transmission 96 %
  (simulated, D83f); length 18.5 um, 2 um x 340 nm, etch depth 50 nm, longitudinal period 3.64 um, smallest air gap
  ~50 nm, 50 nm design rule.
- `cmp_lit_ohana2014_emt_tm0_tm1` (6): 1 um wide guide, 20 um, crosstalk 27.9 dB, IL 0.132 dB (97 %), period 5.3 um,
  etch 50 nm (Fig. 10(a) caption).
- `cmp_lit_ohana2014_emt_tm0_tm2` (5): 19 um, crosstalk 45.1 dB, IL 0.132 dB (97 %), period 7 um, etch 50 nm.

Not entered:
- Mode purity 96.8 / 96.4 / 93.9 % and "> 90 % over about 25 nm" (no registry key; component notes).
- The "ideal" sinusoidal and rectangular continuous-index structures (Sec. 3, Figs. 3-5, n0 = 3.2 examples at 6 / 9 /
  18 um; Table 1 columns 1-2 at period 4.02 um): idealized index profiles, not realizable designs.
- Transverse SWG pitch 200 / 100 nm (subwavelength_period_nm not allowed for mode_converter), duty cycle 50 %
  (fill_factor not allowed), effective indices 2.591 / 2.186 / 2.444 (effective_index not allowed for mode_converter):
  in notes.
- Fresnel reflection "roughly estimated ~0.15 % at each facet" (p.7): stated for the n0 = 3.2 ideal example.
- TM0-TM2 width and thickness and the TM0-TM1 thickness are not printed for those examples (not entered; notes say
  2 um x 340 nm is implied by Sec. 4.4).

## halir2012a (Colorless directional coupler with dispersion engineered sub-wavelength structure, Opt. Express 2012)

1 component / 9 metric rows, `row_kind design` (simulation only; fab / facility empty):
- `cmp_lit_halir2012a_swg_dc_broadband`: imbalance <= 0.6 dB over a 96 nm bandwidth (2D, Fig. 5(a)); output phase
  within +/-4 deg of 90 deg (`phase_error_deg` 4 lt, Fig. 5(b)); W 450 nm, Si 260 nm, s_SWG gap 500 nm, SWG pitch
  271 nm, P = 71, coupling length 19.2 um, ~60 nm minimum-feature target.

Not entered:
- Back-reflections below -15 dB over the operating band (Fig. 5(c)): back_reflection_db is not allowed for splitter.
- Duty cycle 22.5 % (fill_factor not allowed for splitter); SWG lateral extent t >= 400 nm, access separation 1 um,
  s-bend length 5 um (no keys; notes).
- 0.6 dB-imbalance bandwidth (96 nm SWG vs < 20 nm conventional): no imbalance-bandwidth key. The conventional
  comparison coupler (W 450 nm, gap 300 nm, 19.2 um) has no other performance value: not a row.
- L_pi/2 variation (4 % vs about 20 % / 13 %), half beat length 110 um without SWG: design intermediates.
- 3D FDTD re-optimized design (pitch 273 nm, P = 84, Fig. 6): no printed performance number; dims in notes.

## stern2015 (On-chip mode-division multiplexing switch, Optica 2015)

2 components / 17 metric rows:
- `cmp_lit_stern2015_mdm_switch_1x2` (14), switch_fabric.other: intermodal crosstalk 16.8-24.0 dB (range, all
  channels and configurations), IL 5.4-9.1 dB fiber-to-fiber (measured), IL 0.9-4.6 dB switch + multiplexers with the
  coupling losses removed via test structures (`de_embedded`, `reference_structure`, derived), heater power <= 30 mW
  total, channel bandwidths ~13 GHz and 9 GHz (undercoupled ring; unqualified bandwidth stored as bw_3db_ghz, D675),
  area < 0.07 mm2, 4 channels, 1 input / 2 outputs, 250 nm Si / 3 um BOX / 1 um PECVD SiO2, Ni heater 100 nm.
- `cmp_lit_stern2015_switch_ring_r8p6` (3), wdm.mrr: switching ring, FSR 10 nm (design, author_estimate D82a),
  R 8.6 um, heater 100 nm; cross-row to the switch row (D396).

Not entered:
- BER < 1e-9 at 10 Gb/s, power penalties 0.5-1.4 dB (single channel), 2.4-5.1 dB and additional 1.8-2.4 dB
  (simultaneous): link / system results, no registry key (data_rate_gbps is photodetector / laser only).
- Mode-conversion racetrack rings (R 16 um, 5 nm FSR design, 930 nm bus / 450 nm ring waveguide): no separately
  measured value; fsr_nm / radius_um not allowed for mode_converter (notes of the switch row).
- Input mux / output demux and the inverted-taper edge couplers with deep trenches: no isolated values (design from
  ref. 18 = luo2014, already merged).
- Supplement 1 (design details) is referenced but not in the cached text.

Fab / facility: fab empty for both rows ("waveguides fabricated on a silicon-on-insulator wafer", process steps
passive, no org named; D80b). Facilities `org_cornell_nanoscale_facility` ("performed in part at") and
`org_cornell_center_for_materials_research` ("made use of the Cornell Center for Materials Research Shared
Facilities", existing alias) from the p.5 acknowledgments.

## Missing fab / facility orgs

None.

## Judgment calls for the auditor

1. halir2012a: one row for the 2D-optimized design carrying the body value (0.6 dB over 96 nm); the abstract's
   "<= 0.6 dB over 100 nm, as supported by full 3D FDTD" and the 3D re-optimized dims (273 nm, P = 84) are in notes,
   not a sibling row (no printed number for the 3D design beyond the abstract sentence).
2. halir2012a: `phase_error_deg` (registry text: "90-degree hybrid") used for the 2x2 coupler's output phase deviation
   from its nominal 90 deg; alternative: not entered.
3. halir2012a: imbalance and phase rows carry 1500-1600 nm with `wavelength_inferred` (design / plot range); the 96 nm
   window's endpoints are not printed.
4. ohana2014: `insertion_loss_db` from the total transmission (all output modes), not from purity x transmission
   (that product is not printed); crosstalk_db holds the paper's "crosstalk with TM0" (residual input mode over target
   mode), extinction_db not used.
5. ohana2014: crosstalk > 12.5 dB window 1530-1555 nm read off Fig. 9 (points every 5 nm); the printed value stays
   `simulated` (D454).
6. stern2015: switching ring as `wdm.mrr` (channel filter in the MDM-WDM path, D400) rather than a
   `switch_fabric.other` element (D158 / D407); channel bandwidths placed on the switch row (end-to-end channel
   passband, huang2019b precedent) rather than on the ring row.
7. stern2015: the 0.9-4.6 dB "estimate" is `derived` (total minus test-structure loss) with scope `de_embedded`.

## Registry gaps (skipped value + locator + proposed definition)

- `back_reflection_db` for splitter: halir2012a < -15 dB return loss over the band (p.7 Fig. 5(c), simulated).
  Proposed: widen back_reflection_db to splitter (reflection back into the input port), as for crossing.
- `fill_factor` for splitter and mode_converter: halir2012a SWG duty cycle 22.5 % (p.6 Fig. 4); ohana2014 duty
  cycle 50 % (p.11, p.13). Proposed: widen fill_factor (SWG Si fraction per period).
- `subwavelength_period_nm` for mode_converter: ohana2014 transverse SWG pitch 200 nm (p.11) and 100 nm (p.13 Fig.
  10(a)). Proposed: widen.
- Mode purity %: ohana2014 96.8 % (p.12), 96.4 / 93.9 % (p.13); "> 90 % over about 25 nm" (p.12 Fig. 9). Proposed
  `mode_purity_pct` (mode_converter): target-mode power / total transmitted power at the output, %.
- Imbalance bandwidth: halir2012a 96 nm at <= 0.6 dB (SWG) vs < 20 nm (conventional) (p.7). Proposed
  `imbalance_bw_nm` (splitter): full width over which |P1/P2| stays within the stated level (level in condition).
- `fsr_nm` / `radius_um` for mode_converter: stern2015 ring-based TE1 / TE0 converter, R 16 um, 5 nm FSR design (p.2
  Sec. 3). Proposed: widen both keys to mode_converter (ring-assisted converters / MDM muxes).
