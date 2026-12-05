# lit_447 batch report

Distilled 2026-12-04. Papers: lit:srinivasan2002, lit:xia2006a, lit:felipe2016, lit:song2019. Result: 22 component
rows, 81 metric rows. `merge_component_staging.py --dry-run`: +22 components, +81 metrics, 0 errors (the three
duplicate-value warnings in the log belong to already merged batches).

Page-1 titles of all four cached texts match their source rows; none is a correction / erratum. All four are the
journal versions (Optics Express 2002 / 2006, JLT 2017 issue (published online 2016-09-19), Optica 2019).

## lit:srinivasan2002 (Optics Express 10, 670, 2002) - 8 components / 16 metrics

Pure 3D FDTD design paper (no fabrication). All rows `row_kind: design`, class `resonator.photonic_crystal`, basis
`simulated` for Q and `design_target` for lattice period counts.

- hex_acceptor_r035 / r030 (Table 6, p.10): hexagonal-lattice acceptor mode, r/a 0.35 or 0.30, r'/a 0.45.
  Q_tot 4,300 / 3,300 as `q_intrinsic`; Q_par, Q_perp and a/lambda0 in the condition; n_periods 8 (x) and 12 (y).
- sq_donor_rp028 / rp025 (Table 7, p.11): square-lattice A2 donor mode, r'/a 0.28 or 0.25. Q_tot 13,000 / 32,000;
  n_periods 12 rows / 8 columns.
- graded_sq_d075 / d085 / d095 / d105 (Table 8, p.14): graded square lattice, one row per slab thickness d/a.
  Q_tot 89,000 / 98,000 / 95,000 / 96,000.

Values not entered and why:
- Effective mode volumes V_eff (0.11-0.43 for the Sec. 4 designs, 0.25-0.28 for the graded designs): printed in cubic
  half-wavelengths in vacuum, (lambda0/2)^3; the registry unit is (lambda/n)^3 with the index the source names.
  Conversion would be V x n^3 / 8 = V x 4.913 with n = 3.4 (slab index printed only for Tables 6-7). Left in component
  notes; see judgment call 1.
- Q_par and Q_perp individually (no registry parameter for partial radiation Qs); kept in the condition text.
- Normalized frequency a/lambda0 (no lattice constant, so no wavelength): in the condition.
- Smoothly graded design without the initial r/a jump (p.15): Q_perp 62,000 and Q_par 9,700 printed, no Q_tot. No row:
  the only performance numbers are partial Qs. Q_tot = 1/(1/62000 + 1/9700) = 8,388 would be computed, not printed.
- x-dipole donor baseline mode of the single-missing-hole hexagonal cavity (p.4, Q_perp about 1000): partial Q only,
  and the mode is the authors' previously studied one (ref. 15).
- Cited values: Q < 1500 / 2800 measured elsewhere (p.2, refs. 14, 16, 17), predicted Q 30,000 (ref. 16, p.4).
- Geometry: hole radii and slab thickness only as r/a and d/a (no lattice constant): in core_material, not as nm rows.

Fab / facility: none (simulation only). Platform left empty: only the slab index (3.4) is named, no material.

Judgment calls:
1. Mode volumes not converted from (lambda0/2)^3 to (lambda/n)^3 (needs n = 3.4; notomi2004 precedent was an exact
   /8 conversion within the same index, this one is not). Auditor may prefer a `derived` / `simulated` conversion.
2. Q_tot of an isolated cavity (no waveguide) stored as `q_intrinsic` (radiation-limited Q; asano2006, liang2017,
   li2019 precedents) rather than `q_loaded` (notomi2004 precedent).
3. Four graded-lattice rows (one per d/a) instead of one row with d/a as a condition (rule 9: slab thickness is a design
   parameter).

Registry gaps: (a) `q_vertical` / `q_in_plane` (partial radiation Q of a slab cavity: vertical and in-plane loss
channels; skipped values Table 6-8 and p.15, e.g. 110,000 / 470,000 at d/a 0.75); (b) mode volume in (lambda0/2)^3
(cubic half vacuum wavelengths) or a rule to convert with the stated slab index (Tables 6-8).

## lit:xia2006a (Optics Express 14, 3872, 2006) - 5 components / 33 metrics

- si_wire_wg (`waveguide_platform.straight`, soi_strip): 9 dB/cm (+/- 1) cutback, 1540-1560 nm, measured; width 530 nm,
  Si 220 nm, BOX 1 um (design_target).
- racetrack_g117 / g103 / g87 / g0 (`resonator.ring`, soi_strip; one row per SEM-measured air gap): gap_nm measured;
  single-pass coupling-region loss 10 log(r^2+t^2) = 0.06 / 0.1 / 0.14 / 0.34 dB as `insertion_loss_db` scope
  per_component, method ring_extraction, `derived`; R 6.5 um, Ls 3.5 um, width / bus width 530 nm (design_target).
  g103 also: group index 4.25 (derived, Eq. 15 with an assumed coupling-region length), FSR about 11.6 nm and
  through-port notch about 13.5 dB (figure reads, Figs. 5 and 3). g0: notch about 20 dB (Fig. 4). g117: t^2 about
  5.5 % (`power_coupling_pct`, author_estimate: assumes a = 0.995).

Values not entered and why:
- (r^2+t^2)a = 0.981 / 0.973 / 0.963 / 0.92 and loss factor a = 0.995 / 0.994 / 1.002 / 0.985 (p.8, p.11): dimensionless
  coupler / field factors with no registry parameter; in component notes.
- Single-pass propagation loss in the resonator 10 log(a^2) = 0.04 dB (p.12): stated once for all gaps and computed
  from the estimated a = 0.995 (9 dB/cm), not from the per-gap a.
- Propagation losses 35 / 50 / 68 / 151 dB/cm (p.9): computed under the lossless-coupling assumption the paper rejects
  as unphysical.
- Single APF delay element 51 ps / 4.4 dB, 20-racetrack delay line about 1 ns, 15 x 420 um2, 88 dB (p.14): calculated
  for a hypothetical device with a = 1, not a fabricated one.
- r^2 a per gap: only plotted (Fig. 6), not printed; drop-port peak levels and widths in Figs. 3-4 (normalization not
  stated) not read.
- Bend loss < 0.005 dB per turn at 5 um radius: cited (ref. 6). Power coupling length 250 um at 0.4 um spacing and the
  1.59 um A-B transition length (p.13): simulated mode-solver context for the coupling model, not a component metric.
- Spot-size converters (inverted taper + polymer mode transformer, ref. 15): no values.

Fab / facility: fab empty on all rows (passive fabrication statement, process in refs. 6 and 15; all authors at IBM T.
J. Watson Research Center, which is `org_ibm_watson`, but D80b needs an explicit statement). Wafer supplier SOITEC
(Unibond) in notes. No facility.

Judgment calls:
4. Coupling-region loss stored on the resonator rows as `insertion_loss_db` per_component with the coupler named in the
   condition; alternative: four `splitter.directional_coupler` sibling rows with `excess_loss_db` (D396).
5. Group index `derived` (model with an assumed coupling-region length) although the paper says "measured".
6. Cladding entered as air from the "air gap" wording (no upper cladding stated otherwise).

Registry gaps: none new (field loss factor a and r^2+t^2 are model factors, not proposed).

## lit:felipe2016 (J. Lightwave Technol. 35, 683, 2017; invited review) - 4 components / 11 metrics

Invited review of the authors' Fraunhofer HHI PolyBoard platform. D789 (invited progress review: a device section whose
device-introducing sentence cites the authors' own paper counts as reproduced) applied per section.

Entered (device sections with no citation of the authors' papers):
- tfe_pbs (`polarization.pbs`): TM reflected IL < 0.5 dB, PER > 30 dB; TE transmitted IL 1.3 dB, PER > 30 dB; whole
  C-band; measured (Fig. 3(b)); scope unspecified (on-chip transmission, reference not stated).
- tfe_hwp_rotator (`polarization.psr`, pure rotator per D404): IL 1 dB, PER > 20 dB, C-band; `author_estimate`
  ("can be obtained", no data shown). Ref. 10 (Ando 1993, another group) covers the waveplate type only.
- ybranch_tos (`switch_fabric.other`, D158): ER 28 dB at 150 mW, > 70 dB at 220 mW, 1550 nm (Fig. 4(b)); switching
  heater power 0.15 W (derived from 150 mW).
- ybranch_splitter (`splitter.y_branch`, same physical device with heaters off, D396): excess loss and imbalance
  < 0.4 dB at 1550 nm.

Not entered and why:
- InP/polymer tunable laser (Sec. III-A, Fig. 2: > 20 nm tuning, 185 kHz linewidth at 1563 nm): the device-introducing
  sentence cites ref. 4 (D. Felipe et al., the first author's own paper) -> reproduced (D789). Also cited: 0.52 nm/mW
  (ref. 4), 40 nm dual laser (ref. 8), > 40 mW (ref. 9).
- Dual-polarization coherent receiver (Sec. IV, Fig. 6: IL < 14 dB incl. about 1.6 dB fiber coupling, imbalance < 1 dB,
  PER > 20 dB): the device-introducing sentence cites ref. 12 (Z. Zhang et al., OFC 2015, a PolyBoard 90-degree hybrid
  receiver of the same institute) -> reproduced (D789).
- 1x1 MMI VOA (Fig. 7: IL < 0.5 dB, 37 dB at 10.1 mW): the device-introducing sentence cites ref. 11 (A. Maese-Novo et
  al., polymer-platform VOAs) -> reproduced (D789); see judgment call 8.
- 3D stacked waveguides < 1 dB/cm and multi-level 45-degree mirrors 1.5-1.9 dB: cited (ref. 13).
- Material loss about 0.3 dB/cm at 1550 nm and 0.1 dB/cm at 1310 nm (p.2): property of the purchased ZPU-12 material
  (sentence follows citations [3]-[5]), not a waveguide measurement.
- 4x4 3D-MMI switch concept (Sec. V, Figs. 10-11, Table I): simulated intensity maps only; W = 20 um, L_MMI = 910 um,
  3.2 um waveguides are geometry-only -> not a row (rule 9). The text there swaps core and cladding indices (1.45 /
  1.48) relative to Sec. II.
- InP photodiode bandwidth > 50 GHz (p.4): "HHI's InP waveguide photodiodes" as a consideration, no device data.

Fab / facility: fab `org_fraunhofer_heinrich_hertz_institute` with process_name "PolyBoard integration platform" on all
4 rows (components presented as built on the Heinrich Hertz Institute's PolyBoard integration platform: abstract,
p.1 Sec. I-II; raptakis2024 precedent; raptakis2021 differs because no org is named there). ChemOptics (ZPU-12
material, `org_chemoptics` exists) is a material supplier: notes only. No facility.

Judgment calls:
7. Whether D789 should drop the whole review (every device of PolyBoard is the authors' earlier development; Sec. II
   cites refs. 2 and 6 for the TFE and thermo-optic features in general). Entered sections are those whose own
   device-introducing sentence carries no citation of the authors' papers.
8. Ref. 11 treated as the authors' own work (VOA out) on the review context (a polymer-platform VOA paper cited for the
   PolyBoard VOA); its author list beyond "A. Maese-Novo et al." is not printed. The switch section also cites ref. 11
   (for the sidewall-heater placement only) and was kept.
9. Fab from "HHI's PolyBoard integration platform" (org named with the platform, Contract v7 "on imec's platform"
   form) although no sentence says "fabricated at HHI".

Registry gaps: none.

## lit:song2019 (Optica 6, 991, 2019) - 5 components / 21 metrics

- sic_phc_set (`resonator.photonic_crystal`, family row for the 27 samples): Q_ideal > 1e7 (`q_intrinsic` simulated,
  n_samples 27), waveguide-coupling Q about 1e7 (`q_external` simulated), V about 2.1 (lambda/n)^3, a0 515 / 540 nm,
  SiC layer 250-350 nm (design_target), hole sidewall about 84 deg (derived from the 6 deg taper), confinement factor
  53 % / 62 % at t = 0.47 / 0.68 a0 (simulated).
- sic_phc_t048_q630k (Fig. 2(c)): q_loaded 6.3e5, delta lambda 2.4 pm (label), resonance about 1514.55 nm (axis read).
- sic_phc_t067_q75k (Fig. 2(b)): q_loaded 7.5e4, delta lambda 20.3 pm, about 1527.10 nm.
- sic_phc_shg_cavity: q_loaded 6.0e5 at 1502.58 nm; a0 540 nm, hole diameter 270 nm (derived), slab 259.2 nm (derived
  from t = 0.48 a0).
- sic_phc_shg (`frequency_converter.shg`, same cavity, D396): about 1900 %/W (`author_estimate`), theoretical
  1900-2400 %/W (simulated), SH at 751.3 nm, fundamental 1502.58 nm.

Values not entered and why:
- Table 1 (p.2): all other groups' SiC cavities, cited (refs. 7-16).
- Optical losses 7 dB/cm and 15 cm-1 of smart-cut SiC (p.2): cited (refs. 8, 29).
- Position / radius fluctuation sigma about 1 nm (0.002 a0) from SEM: no registry parameter (not a sidewall roughness);
  in the set-row notes.
- Fig. 2(a) Q_exp vs t for all 27 samples and the Q_theo curves: plot only, no per-sample identity; not read.
- Fig. 1(d)-(e) SEM labels (540 nm, 275 nm): not tied to a named cavity (D156).
- Visible-range projection Q < 2e5 (p.4): speculative scaling, not a device.

Fab / facility: fab empty (first-person "we fabricate" but authors at Kyoto University and Sungkyunkwan University, not
one org; no fabrication place stated). No facility (acknowledgment thanks a person for discussions only). SiC wafer
vendor not named.

Judgment calls:
10. Measured SHG efficiency `author_estimate` (fit of own data, but the powers include collection-efficiency
    corrections whose origin is not stated; rivoire2009 precedent) rather than `measured`.
11. Q_exp = lambda/delta lambda with the input waveguide attached stored as `q_loaded` (unqualified experimental Q).
12. The Q 6.0e5 SHG cavity and the Fig. 2(c) Q 6.3e5 cavity kept as different devices (same normalized parameters,
    resonances 1502.58 vs about 1514.55 nm).
13. Platform `other` (4H-SiC suspended slab; no SiC platform value); resonance wavelengths of Fig. 2(b)-(c) read off the
    axes with `wavelength_inferred: true`; set-row band `s_band` inferred from the measured resonances.

Registry gaps: (c) platform value for SiC (4H-SiC-on-insulator / suspended SiC slab; this paper's 5 rows use `other`);
(d) PhC hole position / radius disorder sigma (nm, SEM statistic; p.3, about 1 nm).

## Missing fab / facility orgs

None. Orgs checked in the registry: `org_fraunhofer_heinrich_hertz_institute` (used), `org_chemoptics`, `org_soitec`,
`org_ibm_watson`, `org_kyoto_university`, `org_sungkyunkwan_university`, `org_caltech` (not used: no qualifying fab
statement).
