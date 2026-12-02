# lit_381 batch report

Distilled 2026-12-02 under pic-component-distill (Contracts v4-v7). Papers: lit:miller2000, lit:silverstone2016,
lit:kitoh1995. All three cached texts match their source rows (page-1 titles checked; no correction / erratum).
Dry-run `merge_component_staging.py data/_staging/components/lit_381 --dry-run`: +10 components, +46 metrics, 0 errors
(the two warnings printed belong to other merged batches).

| paper | components | metric rows |
|---|---|---|
| miller2000 | 0 | 0 |
| silverstone2016 | 0 | 0 |
| kitoh1995 | 10 | 46 |

## lit:miller2000 (Proc. IEEE 2000, "Rationale and challenges for optical interconnects to electronic chips")

0 rows. Single-author invited review / rationale paper with no device of its own (D688, D781, D794 precedent).

Values not entered and why:
- Receiver / transmitter figures (6 mW on-chip dissipation at 375 Mb/s with 11 uW received power, 3.5 / 2.0 mW
  receiver / transmitter, 17 x 18 um circuits, ~30 fJ/bit, 50 fF solder-bonded p-i-n diodes; p.6-7, p.11-12): cited
  (ref. [47]); rule 3.
- Fig. 4 scaling calculation (20 fF bonded detector, 10 fJ/bit, 1 mW per link at the 0.1 um node; p.7): cited
  calculation (ref. [21]) and a forecast, no device.
- 3 fF for a 5 x 5 um III-V p-i-n photodiode, 1-10 fJ received energy, receiverless swing estimates (p.11-12): generic
  order-of-magnitude statements, no device.
- Appendix on electrical repeatered-line delay (Figs. 2-3, p.16-19): electrical interconnect analysis, out of scope.

Missing fab / facility orgs: none (no rows).

## lit:silverstone2016 (IEEE JSTQE 2016, "Silicon Quantum Photonics")

0 rows. Invited review (D688, D794 precedent); every device value is cited.

Values not entered and why:
- Fig. 2(a) measured pair-generation rate vs pump power in a 2.6 mm spiral (p.3): no source reference printed for
  panel (a), but photon-pair generation rate is not a registry parameter and the spiral has no other characterized
  quantity; Fig. 2(b) is cited (ref. [30]).
- HOM / MZI visibilities (> 80 %, 90.5 %), 100 dB CROW extinction, < 1 dB coupler loss, 0.024 dB/ns delay lines,
  Fig. 10(b) filter spectrum (ref. [51]), Figs. 5 / 7 / 8 device images (refs. [35], [62], [63], [73], [74]): cited
  (rule 3; D259 / D408 where the cited work is the authors' own).
- 120 dB pump-isolation requirement (p.7), Table I qualitative platform scores (p.8), Fig. 11 heralding-efficiency
  calculation (p.9): requirements / qualitative / generic theory, no device.

Missing fab / facility orgs: none (no rows).

## lit:kitoh1995 (JLT 1995, "Bending loss reduction in silica-based waveguides by using lateral offsets")

10 components / 46 metric rows, all platform `ge_silica` (SiO2-GeO2 core 8 x 8 um, Delta 0.30 %, FHD + RIE on Si;
20 um buffer, 30 um over-cladding), tags `plc`:
- `straight_wg` (waveguide_platform.straight, test structure): 72 mm straight reference waveguide, typical
  fiber-to-fiber IL 0.55 dB at 1310 nm and 0.36 dB at 1550 nm (measured); propagation loss about 0.07 / 0.04 dB/cm
  (author_estimate: rests on the calculated coupling loss); core 8000 / 8000 nm (derived), buffer 20 um, cladding 30 um
  (design_target), length 72000 um (derived).
- `fiber_butt` (fiber_chip_coupler.edge): calculated fiber-waveguide coupling loss 0.02 / 0.04 dB per facet at 1310 /
  1550 nm (simulated, overlap integral with measured fiber and waveguide parameters).
- Four S-bend rows (waveguide_platform.bend, 100 um S offset): R = 15 / 40 mm, each with optimum junction offsets and
  with zero offset. Excess loss per unit circuit (insertion_loss_db per_component, method reference_structure) read
  from Fig. 10(a) at 1550 nm, TE and TM (R15 optimum 0.09 / 0.18 dB, R15 zero 0.34 / 0.43, R40 optimum 0.01 / 0.015,
  R40 zero 0.035 / 0.05; cross-checked against Fig. 11(a)); radius as min_bend_radius_um (derived). The R15 optimum
  row also holds bend_loss_db_per_90 1.67 dB (author_estimate, p.5 / p.7).
- Four directional-coupler rows (splitter.directional_coupler; 250 um coupling length design_target, 2 um gap derived,
  radius derived): R = 15 / 40 mm, optimum and zero offset. excess_loss_db per_component read from Fig. 10(b) at
  1550 nm TE / TM (R15 optimum 0.22 / 0.34, R15 zero 0.40 / 0.60, R40 optimum 0.02 / 0.03, R40 zero 0.10 / 0.10), plus
  the printed text values 0.03 dB (optimum) and 0.1 dB (zero offset) at R = 40 mm, measured, wavelength 1300 nm as
  printed (see J2).

Values not entered and why:
- BPM / overlap-integral simulations of a different design (S-bend with 50 um offset, DC with 500 um coupling length,
  p.2): Figs. 3, 5-9 curves (excess loss vs offset, radius, core width, Delta, wavelength) only plotted; the "reduced to
  1/5 at R = 40 mm" statement is a ratio. Not entered as design rows (figure-only simulated curves of a design that was
  not fabricated); possible misses for the auditor (J4).
- Simulated junction transition losses at R = 15 mm (0.0217 / 0.0065 dB optimized, 0.2978 / 0.0675 dB unoptimized,
  0.0347 vs 0.4328 dB per S-bend; optimum offsets 0.86 / 0.39 um; p.3): junction-only partial losses with no registry
  key; kept in the R15 optimum S-bend component notes (J3).
- Fig. 11 radii other than 15 / 40 mm (10, 20, 30, 60, 80 mm; p.6) and intermediate offsets of Fig. 10: figure-only
  series members, not entered (rows limited to the two radii the text and Fig. 10 discuss).
- "Minimum radius with 0.1 dB excess loss reduced from 40 mm to 15 mm" (p.5): criterion statement, in component notes;
  Fig. 11(a) puts the zero-offset 0.1 dB crossing nearer 30 mm, so the printed 40 mm is loose.
- Measured optimum offsets (Fig. 13) and Fig. 12 transition-loss reduction, empirical fits d = A/R, T = B/R^2
  (Table I) and alpha = C1 exp(-C2/R) (Table II, Fig. 14): fit coefficients, no registry key (G1). The 0.123 / 0.155 dB
  radiation losses of the S-bend / DC arcs (p.5) are arithmetic from the 1.67 dB/90-deg estimate: not entered.
- Delta 0.30 % (relative index difference): no registry parameter (refractive_index is an absolute index); in
  core_material.
- Unit-circuit length (72 mm circuit of twelve units; p.4): the per-unit length is not printed, not entered.
- S-bend lateral offset 100 um and DC end separation 50 um: no registry key (port separation rejected in D49); in notes.

Missing fab / facility orgs: none. Fab empty on all rows: passive "Silica-based waveguides were fabricated by ..."
(p.3) names no org, and the acknowledgment thanks three people for help in waveguide fabrication without naming their
org (D80b, D84b / D543 suzuki2014 precedent). All authors at NTT Opto-Electronics Laboratories (registry alias of
org_ntt exists), not used for fab (Contract v7). No facility named.

## Judgment calls for the auditor

- J1 kitoh1995 row granularity: optimum-offset and zero-offset designs at each radius are separate rows (rule 9,
  sibling designs), radius 15 vs 40 mm separate rows; the 0-1.0 um offset sweep is not a condition series (only the
  optimum and zero members are entered). Alternative: one row per radius with offset in condition.
- J2 kitoh1995 DC R = 40 mm text values (0.1 -> 0.03 dB) are printed "at 1.3 um" (p.5) while Fig. 10(b) / 11(b),
  labelled 1.55 um, show the same numbers; entered at 1300 nm as printed (measured) beside the 1550 nm figure reads,
  conflict noted (D417). If the auditor reads the 1.3 um as a misprint, the two text rows could move to 1550 nm or be
  dropped as duplicates of the figure reads.
- J3 kitoh1995 simulated transition losses (p.3) not entered as insertion_loss_db because they exclude the pure
  bending loss and would read as full S-bend losses; kept in notes.
- J4 kitoh1995 BPM design curves (Figs. 5-9) not entered (different design from the fabricated one, figure-only).
- J5 kitoh1995 fiber_butt row: plain-facet butt coupling with calculated losses only (simulated, D80e fabricated);
  could be dropped if calculated facet losses of an unstructured facet are not wanted.
- J6 kitoh1995 bend_loss_db_per_90 1.67 dB: author_estimate (computed from the fitted C1, C2 model that the paper says
  departs from the data at small radii; wavelength / polarization of the C1, C2 pair not stated, 1550 nm inferred);
  derived would also be defensible under D80a (model-parameter extraction).
- J7 kitoh1995 gap_nm 2000: printed "waveguide spacing ... 2 um" read as edge-to-edge (8 um cores).
- J8 miller2000 / silverstone2016: 0 rows (reviews). silverstone2016 Fig. 2(a) spiral pair-generation data carries
  no reference but has no registry parameter.

## Registry gaps

- G1 (kitoh1995 p.6 Table I, Figs. 12-13; p.7 Table II, Fig. 14): bend design-rule fit coefficients, e.g.
  `bend_offset_coeff` (optimum junction offset d = A/R, A in 1e-3 m m^2 as printed; measured 6.87-8.78, calculated
  8.35-10.7), `transition_loss_coeff` (T = B/R^2, B in mm^2 dB; measured 47.1-65.2, calculated 70.7-107) and the
  bend attenuation fit alpha = C1 exp(-C2/R) (C1, C2 per wavelength / polarization). Low priority; a generic
  `junction_offset_um` (lateral offset at a straight-curved or curved-curved junction, waveguide_platform /
  splitter, geometry) would capture the per-design optimum offsets (Fig. 13; about 0.5-0.6 um at R = 15 mm and
  0.2 um at R = 40 mm from Fig. 10) and the simulated 0.86 / 0.39 um values (p.3).
