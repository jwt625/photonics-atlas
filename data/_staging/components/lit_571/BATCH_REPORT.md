# lit_571 batch report

Distilled 2026-12-11. Papers: lit:dong2022, lit:ladouceur1995, lit:sattari2019, lit:tang2002.
Totals: 18 components, 93 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings
are on rows already merged from other batches).

Page-1 title check: all four cached texts match their source rows. dong2022 is the arXiv copy (v1) of the APL
Photonics paper, with the Supplement appended (text pages 12-13). Figure captions of dong2022 sit in transparent
images; captions and plots were read from page renders made in the scratch folder. sattari2019 text is two-column
fragmented (pages 3-10): every value was read from page renders. ladouceur1995 tables were read from the page renders
(the text layer garbles Table I row 2.00: PB-loss 0.080, not 0.000).

## dong2022 (APL Photonics 2022, piezo-optomechanical cantilever modulators, visible SiN)

Components 2, metric rows 35.

- `cmp_lit_dong2022_cantilever_ps_design1` (`phase_shifter.other`, `sin`; 17 rows): push-pull DC Vpi 14.0 / 15.2 /
  16.3 V at 705 / 737 / 780 nm (`measured`, sine fit, Fig. 3(a)); VpiL 5.5-6.3 V cm (`derived`, authors' Vpi x 3.9 mm);
  MZI extinction > 40 dB at 780 nm, 28 dB at 737 nm, 30 dB at 705 nm (as printed "respectively"; Fig. 3(b) coarse
  sampling shows about 26 / 28 dB, noted); insertion loss 1.5-2 dB per modulator at 737 nm (`de_embedded`, grating
  couplers subtracted, `author_estimate`: coupler-efficiency origin not stated); peak mechanical resonance 6800 kHz
  (Fig. S2); capacitance 40.5 pF (both phase shifters); hold power ~30 nW and switching energy 9 nJ (`author_estimate`:
  leakage resistance from earlier sheet-resistance measurements; E = C Vpi^2 computed); footprint 350 x 325 um2;
  waveguide length 3.9 mm; SiNx 400 x 300 nm; n_eff 1.68 (`author_estimate`, wavelength inferred 737 nm).
- `cmp_lit_dong2022_cantilever_ps_design2` (`phase_shifter.other`, `sin`; 18 rows): push-pull DC Vpi 18 V (Fig. S3
  caption, `measured`); single-cantilever static Vpi 36 V (`derived`, equals 2 x 18 V); resonant single-cantilever Vpi
  0.8 V at 23 MHz (`measured`); VpiL 6.5 V cm DC and 0.3 V cm resonant (`derived`), 0.15 V cm differential
  (`author_estimate`: projected, only one cantilever driven); mechanical resonances 23.3 (peak) / 1.8 / 4.4 / 8.3 /
  14.1 MHz; mech Q ~40 (`derived` from the Vpi ratio); rise time 250 ns (tanh drive); same 1.5-2 dB IL statement;
  footprint 100 x 650 um2; length 3.62 mm; SiNx 400 x 300 nm.

Values not entered and why:
- Voltage-loss product 22 / 36 V-dB (Table 1) and 175 V-dB of the earlier device (p.3, cited): no phase-shifter
  parameter (`vpi_l_alpha_v_db` is modulator-only and a different quantity). Registry gap below.
- 9 mW at 1 MHz switching (p.12): `power_consumption_w` not allowed for `phase_shifter`; the 9 nJ switching energy row
  carries the same information.
- About 1 % total-output variation over the DC scan (modulation loss bound, p.12): no parameter.
- About 15 dB on-resonance enhancement (Fig. 5(c)): no parameter.
- Fig. 6 population (3-5 cantilevers per overhang, 40-580 um overhang, three wafer batches), fitted slopes 42.7
  V-mm-loops and 1.81 MHz-mm: the loop count of each point is not printed, so the points cannot be tied to designs;
  slopes in component notes.
- Simulated 0.89 nm / 0.004 pi per loop for a 30 um overhang at 10 V (p.4): a design that was not built.
- Grating couplers ("designed for the 700 nm - 780 nm range") and directional couplers (optimized 50:50 near 737 nm):
  no measured values; not rows.
- Cited values from the group's earlier work (175 V-dB, > 100 MHz AlN piezo modulation, refs. [31, 34]): rule-3 cited.

Missing fab / facility orgs: none missing. Fab `org_sandia_national_laboratories` from "a 200 mm-wafer optical
lithography process at Sandia National Labs" (p.3). Center for Integrated Nanotechnologies (`org_center_for_integrated_nanotechnologies`
exists) is named only in the Funding list (p.10) as a DOE user facility; not entered as a facility (funding-list
precedent, KNMF ruling). Coordinator may prefer to enter it, since the list names it as a user facility rather than a
grant.

Judgment calls:
- Class `phase_shifter.other` (not `modulator`, not `phase_shifter.mems`): AlN piezo strain / path-length actuation;
  precedent dong2021 / stanfield2019 piezo-optomechanical rows of the same group and platform.
- The single "-1.5 dB to -2 dB per modulator" statement (p.5) covers the measured MZIs of both designs; entered on both
  rows with `statistic: typical` and a note. Alternative (family-statement precedent): keep it in notes only.
  Recommendation: keep on both rows; the statement is a per-modulator range, not one representative value.
- Extinction 28 / 30 dB kept as printed with the figure-reading difference noted.
- Vpi wavelengths of the design 2 DC scan and AC tests are not stated: wavelength left empty (v_pi_v has no wavelength
  condition).

## ladouceur1995 (JLT 1995, P-curve waveguide path design)

Components 14, metric rows 31. Own measurements: none. The paper is numerical design only (mode solver with overlap
integrals plus 2-D BPM on an effective-index slab, TE, 1.55 um, silica rib of Fig. A.1); it says test masks were
designed at LETI and results would follow in a later paper (p.11). All rows `row_kind: design`, `basis: simulated`,
platform `silica`, fab empty.

- 90 deg bends, R 15 mm (Table I / II, Fig. 8): raw arc 0.694 dB (mode solver) / 0.31 dB (BPM); arc with 0.55 um
  offsets 0.600 / 0.30 dB; optimized arc (3 um widening to 9.5 um, 0.8 um offsets) 0.117 / 0.11 dB; P-curve without
  widening 1.18 dB (BPM); P-curve with widening (C 23837 um2) 0.10 dB (BPM). Radius 15 mm and widths 6.5 / 9.5 um
  (`derived` unit conversions of figure labels / text).
- S-bends (Table III / IV, Fig. 10), `insertion_loss_db` `per_component`: raw 0.538 / 0.48 dB; offsets only 0.257 /
  0.14 dB; optimized (2 um widening, 0.65 / 1.30 um offsets, lowest total) 0.102 / 0.08 dB; P-curve no widening 0.40
  dB; widened 0.09 dB.
- 90 deg bend, R 12 mm (Table V, all BPM): raw arc 2.92 dB; optimized arc (5 um widening, 1.4 um offset) 0.228 dB;
  automatic P-curve 1.05 dB; manual P-curve (C 89000 um2) 0.175 dB.

Values not entered and why:
- Intermediate widening / offset rows of Tables I and III (0.5-3.5 um widening): parameter sweeps of one design; range
  summarized in the optimized rows' notes. Pure-bend and transition sub-terms in notes only.
- S-bend length / lateral offset: only drawn on Fig. 10 axes (about 4 mm long), not printed; not entered.
- Free parameter L and widening coefficient C: no registry parameter; in labels / notes.
- Mode offset 1.3-1.5 um wavelength example (p.4): generic statement, no design.

Missing fab / facility orgs: none (no fabrication).

Judgment calls:
- Entered as design rows (D1191 precedent for simulation-only papers with concrete designs) rather than 0 rows
  (theory-only precedent): the paper prints design-specific simulated losses for named geometries. Recommendation: keep.
- Both mode-solver and BPM totals entered as separate rows with the method in `condition`.
- Raw and offset-only reference designs kept as rows (the paper's comparison baseline); intermediate sweep rows not.
- Polarization `te` (the eigenvalue equation and the BPM are for TE, p.2 / p.11).

## sattari2019 (Optics Express 2019, Silicon Photonic MEMS phase shifter)

Components 1, metric rows 21. Design-only paper (FDTD and FEM simulation; nothing fabricated): `row_kind: design`,
`phase_shifter.mems`, platform `soi`.

- `cmp_lit_sattari2019_mems_vertical_coupler_ps`: Vpi 19 V on the inner electrodes; 2 pi within 23 V; pull-in 4 V
  (outer), 30.1 V (inner, FEM), ~31.5 V (parallel-plate model), 94 V (outer sections in the ON state); insertion loss
  average < 0.3 dB over 1.5-1.6 um and <= 0.22 dB at 1.55 um (95 % minimum transmission, converted, stays
  `simulated`); delta n_eff ~0.026 at 1.55 um; geometry: gaps 185 nm (ON) / 1 um (OFF), coupler length 60 um, bus
  width 600 nm, taper widths 150 nm / 1 um, layers 220 nm Si / 300 nm poly-Si, 60 nm etch, 160 nm slab (Fig. 1(c)
  label, `extracted_from_figure`), BOX 3 um, footprint 40 x 60 um.

Values not entered and why:
- Bus effective index 2.705 (cited, ref. [8]); stopper stiction tests 48 h (ref. [8]); thermomechanical noise 0.3
  pm/rtHz (rests on characterization of similar structures, ref. [8]): cited inputs.
- Phase sensitivity 0.165 rad/nm of gap, phase dispersion 11e-4 pi rad/nm and 0.11 pi over 1.5-1.6 um, OFF-state
  coupling < -60 dB, spring stiffnesses 0.2 / 340 N/m, stress bowing 4.5 nm: no phase-shifter parameter (notes).
- Fig. 4(b) per-state loss curves (about 0.09-0.34 dB): the printed average bound is entered; curve readings not added.

Missing fab / facility orgs: none (design only; the platform of ref. [8] has no named fab in this paper).

Judgment calls:
- Platform `soi` for a Si bus plus suspended polysilicon coupled pair (both silicon on the 3 um BOX); detail in
  `core_material`.
- 31.5 V parallel-plate estimate kept as a separate pull-in row (`approx`) next to the 30.1 V FEM value.

## tang2002 (IEEE PTL 2002, integrated waveguide turning mirror in SOI)

Components 1, metric rows 6.

- `cmp_lit_tang2002_turning_mirror` (`waveguide_platform.bend`, `soi_rib`): excess loss < 0.5 dB per mirror at 1.55 um
  (`measured`, method not described, `bend_loss_db_per_90`, precedent ahmad2002 / ding2015 mirror bends); rms
  roughness 5.19 nm of the etched (100) bottom surface used as a proxy for the facet (`measured`); waveguide width 5 um,
  rib height 8 um, slab 5 um (`derived` unit conversions), sidewall 54.74 deg (`design_target`).

Values not entered and why:
- Scattering loss < 0.1 dB per mirror (theory via ref. [14]) and tilt losses (ref. [13]): cited models.
- 1x2 beam splitter (Y junction ~0.5 deg, 250 um output separation): only an output-field image, no quantitative
  result; not a row.
- Mirror width > 35 um (simulation requirement), facet offset within 0.5 um: no parameter.

Missing fab / facility orgs: fab left empty (authors at two orgs: Zhejiang University and Shanghai Institute of
Metallurgy, Chinese Academy of Sciences). Registry note: "Shanghai Institute of Metallurgy, Chinese Academy of
Sciences" (p.1 affiliation footnote) is the pre-2001 name of `org_shanghai_institute_of_microsystem_and_information_technology`;
no alias found in `org_aliases.csv` (alias request; acquired / renamed rule: map by alias, never a new id). "State Key
Laboratories of Transducer Technology" (same footnote) is a sub-unit, not needed for any row.

Judgment calls:
- Platform `soi_rib` (thick-SOI rib), as cherchi2013.
- Cladding left empty (not stated).

## Registry gaps

- `voltage_loss_product_v_db` (phase_shifter): Vpi times insertion loss of the phase shifter / MZI modulator, as
  defined by the source (dong2022 Table 1: 22 V-dB design 1, 36 V-dB design 2, p.5; resonant 0.8 V-dB, p.3).
  Proposed definition: "voltage-loss product Vpi x modulator insertion loss (V dB) as printed; drive (push-pull,
  single arm, resonant) in condition".
