# Batch lit_432: distill report

Date: 2026-12-04. Papers: lit:barwicz2005, lit:manolatou1999a, lit:besse1996, lit:ramadan1998, lit:castro2005. Each
cached text matches its source row (page-1 title checked; besse1996 text layer is noisy OCR-like text without the
garbled flag, so every besse1996 value was read from 3x-5x page renders of source.pdf). No correction / erratum, no
wrong paper. No modulator rows (no `component_attributes.csv`).

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_432 --dry-run`
-> +10 components, +55 metrics, +0 attributes, 0 errors (the 3 warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| barwicz2005 | 1 (design) | 3 |
| manolatou1999a | 2 (design) | 12 |
| besse1996 | 4 (2 fabricated series, 2 design) | 22 |
| ramadan1998 | 0 | 0 |
| castro2005 | 3 (2 fabricated, 1 design) | 18 |
| total | 10 | 55 |

## barwicz2005 (JLT 2005, 3D analysis of sidewall-roughness scattering loss)

Theory paper (volume current method, array factors); no fabricated device, no measurement.

Components:
- `si_strip_200x400_scattering_model` (waveguide_platform.straight, design, platform empty): the one absolute loss the
  paper prints, "around 7 dB/cm" for the TE-like mode of a 200 nm x 400 nm Si core in SiO2 at 1550 nm with an assumed
  sigma^2 = 10 nm2, Lc = 50 nm (Fig. 12 caption, p.11), `simulated`; width / height `design_target`.

Not entered: Figs. 11-13 contour maps (normalized radiation efficiency and loss per nm2 for SiON / Si3N4 / Si; no
printed values beyond the caption example; not read off the contours); TM-like 200 x 400 nm loss "less than 6 % of the
2D theory" (ratio to another model, no registry parameter); the trends in Sec. VII (width oscillation maxima at 1.9 /
3.8 / 0.55 / 0.24 / 0.48 um, polarization dependence) are qualitative; sigma^2 = 10 nm2 / Lc = 50 nm is a generic
assumption, not a device roughness (condition text only). Fab / facility: none (no fabrication). Acknowledgment thanks
a colleague for a mode-solver code: not an org role.

## manolatou1999a (JQE 1999, coupling-of-modes analysis of resonant channel add-drop filters)

Theory paper with one 2D FDTD example structure (index 3.2 squares and 0.2 um waveguides, 20 nm mesh); surrounding
index not stated in this paper, so core_material says so; platform empty (D422 / D423 reading, same as the merged
manolatou1999 design rows).

Components:
- `square_resonator_four_port` (resonator.other, design): q_external 2185 (Qe = Q'e) and q_intrinsic 4250 (Qo, the
  paper's unloaded / loss Q) from the CMT fit to FDTD, resonance 1545 nm, all `simulated` (p.7, Fig. 5(b));
  drop_loss_db > 6.02 dB from the printed "all four ports below 25 %" (p.8; arithmetic on a simulated value stays
  simulated, D83f); width 200 nm (`derived`, printed 0.2 um), square side 1.54 um.
- `two_square_channel_drop` (wdm.other, design): FDTD drop-port peak about 53 % (Fig. 7(b)), CMT ideal-degeneracy drop
  peak about 60 % (Fig. 6(b)), FDTD through-port notch about 10.6 dB (Fig. 7(b) |T|^2 about 0.087), drop peak near
  1545 nm; figure reads are `simulated` with the reading uncertainty in notes (D454); same geometry rows.

Not entered: Fig. 2(c) and Fig. 3(b) responses (illustrative CMT examples with chosen Qe = 2000, Qo = 5000; no
structure); the 0.35e-3 fractional splitting (a fitted model parameter "estimated by the lowering of the received peak
power"; mode_splitting_ghz is resonator-only); Qe = 2185 on the wdm row (no q_external for wdm, registry gap below);
square-centre spacing l = (3 + 3/4) lambda_g (lambda_g not printed); waveguide-resonator gap (only the 2.32 um
centre-to-centre spacing is printed; the gap would be my arithmetic, not entered). The acknowledgment names the NSF
San Diego Supercomputer Center (compute, not fabrication): no facility role.

## besse1996 (JLT 1996, 2x2 and 1x3 butterfly MMI couplers with free choice of split ratio)

Components:
- `butterfly_mmi_1x3_type_i` (splitter.mmi, fabricated, inp): one row for the series of width variations (Fig. 6 open
  symbols, 7 devices per polarization): excess loss < 1.0 dB vs a straight waveguide at 1530 nm (`measured`,
  per_component, reference_structure; bound stated for every 1x3 device, so it is on both 1x3 rows, D465 / D552
  reading, not D254); central-output fraction P2 ranges read off Fig. 6: TE about 3.5-52 %, TM about 0.5-48 %
  (`extracted_from_figure`, n_samples 7); W0 24 um, L 612 um (Table I), 1 input / 3 outputs.
- `butterfly_mmi_1x3_type_ii` (same, full symbols, 6 devices): same loss bound; TE about 57-91 %, TM about 50-91 %;
  W0 24 um, L 1224 um.
- `butterfly_mmi_2x3_type_iii`, `butterfly_mmi_2x3_type_iv` (splitter.mmi, design): printed light distribution P1
  about 1/8, P2 = P3 about 7/16 (12.5 % / 43.75 %, `author_estimate`: design-stated performance with no stated method,
  D82a; the fraction-to-% conversion keeps the basis, D256a); 2 inputs / 3 outputs.

Not entered:
- All 2x2 butterfly results (devices A-D): Sec. III opens "we summarize the results of [16]" (the authors' ECOC'94
  paper), Fig. 5 is captioned "after [16]" and the "< 0.7 dB" excess loss carries "[16]" (D259 / D408: the value
  sentences and the figure attribute the values to the earlier paper). Table I A-D dimensions left out with them
  (geometry-only rows are not rows).
- Fig. 7 / Fig. 8 symmetric multisection devices and the Fig. 9 mode converter-combiner: simulations / proposals
  without any printed performance value.
- "within a few percentage points" / "within a few percent" accuracy: no number.
- Layer stack: in ref. [16] only.
- Fab empty: "realized in InGaAsP/InP" (passive), all authors at ETH Zurich, no fabrication sentence (D80b); the
  author biography of E. Gini (MOVPE growth, dry etching) is not a fabrication statement for these devices.

## ramadan1998 (JLT 1998, adiabatic coupler design rules)

0 rows. Analytic design rules (coupled local normal modes) checked against BPM. The BPM examples (Figs. 2-4: Wa = 6 um,
Wb = 4 um, delta n = 0.01 / 0.009, d_II = 0.25-2 um, L_I = 2900-4000 um) report only the unwanted-to-wanted
system-mode power ratio at the end of Region I or Region II, not a coupler-level performance (no split ratio, loss or
bandwidth of a complete 3 dB or full coupler); no registry parameter fits a system-mode power ratio of a partial
structure, and geometry-only items are not rows. Same reading as the merged theory papers with no device result
(yariv2000, miller2012).

## castro2005 (Optics Express 2005, mode conversion with anti-symmetric waveguide Bragg gratings)

Components:
- `asbg_mode_converting_drop` (wdm.bragg_cdc, fabricated, silica): TE / TM reflection peaks 1551.35 / 1551.6 nm
  (`derived`: printed in um), TM-TE shift 0.25 nm (`measured`, pd_wavelength_shift_nm), 3-dB widths about 0.33 nm
  (TE) / 0.31 nm (TM) from the PDF vector data of Figs. 5-6 (`extracted_from_figure`), modeled 90 % reflection for the
  5 mm grating (`simulated`, wavelength inferred from the TE peak), 5 mm length, period about 500 nm, trench depth about
  400 nm, waist 14 um wide, 2.0 um / about 1.6 um high.
- `asym_ybranch_mode_splitter` (mode_converter.mdm_mux, fabricated, silica): mode coupling about 20 dB
  (`author_estimate`, origin not stated, crosstalk_db), branch widths 5.6 / 8.4 um, waist 14 um.
- `asbg_11mm_design` (wdm.bragg_cdc, design): modeled about 99.9 % reflection for about 1.1 cm (`simulated`).

Not entered: absolute reflectivity / drop loss (spectra normalized to the ASE profile); suppression of the even-even /
odd-odd reflections (no level printed; the measured curve at the predicted 1551.95 / 1550.75 nm sits on sidelobes of
about -16 to -21 dB, not a clean suppression figure); ">99 %" odd-mode excitation (no mode-purity parameter, in notes);
Fig. 2 TBG vs anti-symmetric comparison (generic modeled curves); material indices 1.460 / ~1.448 (refractive_index is
not allowed on wdm / mode_converter; in core_material / cladding). Fab empty: "was fabricated with silica on silicon
waveguide technology described previously [13-14]" (passive; refs. 13-14 are LightSmyth Technologies; authors split
between the University of Arizona and LightSmyth): no org named for the device (D80b, cited-process rule).

## Missing fab / facility orgs

None needed (every row has fab and facility empty). For reference: LightSmyth Technologies, Inc. is
not in `organizations.csv`; it is named only as the source of the cited waveguide technology (castro2005 p.3 Sec. 3,
refs. 13-14), no role entered.

## Judgment calls for the auditor

1. barwicz2005: one design row for the printed "around 7 dB/cm" example. Basis `simulated` although the number rests
   on an assumed roughness variance (the whole row is a model output; `author_estimate` is the alternative). Platform
   left empty (Si core in SiO2, no SOI named). Alternative: 0 rows as a pure theory paper.
2. manolatou1999a: single square as `resonator.other` (four-port standing-wave resonator that cannot drop a channel)
   and the two-square filter as `wdm.other` (channel add-drop filter, not a ring). drop_loss_db > 6.02 dB on the single
   square is the printed "< 25 %" bound converted. Through-port extinction 10.6 dB rests on a raster read of |T|^2
   about 0.087 (+/-0.02).
3. besse1996: 1x3 width-variation series entered as one row per device type with split-ratio ranges (D165 array-row
   reading) instead of one row per width variation; Table I width / length entered in um although the table prints no
   unit (the text gives width variations in um). The excess-loss bound carries no polarization (not stated with the
   bound). Devices III / IV kept as design rows with the printed 1/8 and 7/16 fractions as `author_estimate`.
4. besse1996: all 2x2 results excluded as the authors' earlier ECOC'94 results ([16]) restated (Sec. III, Fig. 5
   caption, "< 0.7 dB [16]").
5. castro2005: class `wdm.bragg_cdc` for the grating channel drop (Fig. 3 labels input / channel on Bragg condition /
   drop; chen2025b ASBG precedent) rather than `reflector.bragg`; the asymmetric Y-branch as its own
   `mode_converter.mdm_mux` row (D396 cross-row). 3-dB widths read relative to the plotted peak of normalized spectra.
   The 1.1 cm design projection is its own design row (sibling length, rule 9); length kept `simulated` after the
   cm -> um conversion (D83f).

## Registry gaps

- `q_external` on `wdm` (manolatou1999a two-square filter: Qe = Q'e = 2185, p.8 Sec. IV). Proposed: allow the existing
  q_external definition ("external (coupling) quality factor") for wdm.
- Mode purity / excitation fraction on `mode_converter` (castro2005 asymmetric Y-branch: "> 99 %" odd-mode excitation,
  p.4). Proposed: `mode_purity_pct`, fraction of the guided output power in the target mode (linear %, measured from
  mode profiles or modal decomposition, method in condition).
- `refractive_index` on `wdm` / `mode_converter` (castro2005 core 1.460, cladding ~1.448, p.3). Proposed: widen the
  existing parameter.
