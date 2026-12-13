# lit_587 batch report

Batch: lit:lodahl2015. verified_on 2026-12-12. Validation: `merge_component_staging.py data/_staging/components/lit_587 --dry-run` -> +1 components, +6 metrics, 0 errors (the 5 warnings printed are on merged rows of other papers).

## lodahl2015 (Rev. Mod. Phys. 87, 347 (2015), arXiv 1312.1079 version; 60 pages)

Cached text checked: page-1 title, authors (Lodahl, Mahmoodian, Stobbe; Niels Bohr Institute) match the source row. `garbled_text_layer` false; the one entered figure was read from the page render (`figures/page_43.png`).

Components / metrics: 1 / 6.

| component | class | row_kind | metrics |
|---|---|---|---|
| cmp_lit_lodahl2015_l3_cavity_design | resonator.photonic_crystal | design | q_loaded 96000 (simulated), mode_volume_lambda_n3 0.75 (simulated), period_nm 240 (design_target), hole_diameter_nm 144 and 115.2 (derived from r = 0.3a and r1 = 0.24a), core_thickness_nm 144 (derived from t = 0.6a) |

All at p.43 Fig. 23 (mode volume also p.42 Sec. VII.A). Band `unspecified` on Q and V_eff: no wavelength printed with the simulation (the 950 nm of Figs. 18 / 24 belongs to other model calculations, not to Fig. 23).

### Values not entered and why

- Table I (p.18, cavities: micropillar, L3, nanobeam, microdisk Q, g, kappa, gamma) and Table II (p.19, waveguides: PhC waveguide, GaAs nanowire, Ag nanowire beta / Purcell values): every value credited to cited works (Reithmaier 2004, Hennessy 2007, Ohta 2011, Srinivasan and Painter 2007, Loo 2010, Arcari 2014, Rao and Hughes 2007, Claudon 2010, Bleuse 2011, Akimov 2007, Chang 2006). Out as cited values (rule 3), whether or not a cited paper is the authors' own.
- Body text values (p.18 Q 2e6 Si L3, 3e4 / 5.5e4 GaAs cavities; p.21 localization length < 10 um, 700 um leakage length; p.37-39 beta 85 % / 98.4 %, Purcell 5.2 / 1.5 / 2.5 / 8.3, 16 % W3 enhancement, ~80 % taper outcoupling, 72 % / 96 % collection; p.41 extinction length 20-200 um; p.50-53 indistinguishability / efficiency figures): all cited.
- Reprinted figures (Figs. 10, 11, 13-15, 19-21, 27, 28, 30): cited data.
- Own model calculations with no registry parameter or no device: Fig. 8 PhC membrane LDOS inhibition up to a factor 160 (p.17; generic scaled lattice n = 3.5, r/a = 1/3, t = 2a/3, no absolute size); Figs. 16-17 W1 waveguide band diagram, Purcell and beta maps (Purcell ~9 at ng = 58, p.35; scaled lattice only, group indices 5 / 58 are chosen inputs, beta has no parameter); Fig. 18 model Purcell factor (assumed peak ~60); Fig. 22 transmission / g2 calculations (use the cited beta = 98 %); Figs. 7, 24, 26 emission-spectrum and phonon calculations with cited or assumed parameters (Madsen 2013 values). Eq. (49) W1 maximum Purcell estimate ("approaching 60") rests on the cited ng ~300 (Vlasov 2005): out.
- p.42: F_P^max ~0.1Q and ~1000 for Q ~1e4 are a formula illustration with an assumed Q: out (no parameter either).

### Missing fab / facility orgs

None: the only row is a design; no fabrication statement applies.

### Judgment calls (for the audit)

1. Fig. 23 entered as a design row: the caption presents the LDOS simulation, Q = 9.6e4 and V_eff = 0.75 (lambda/n)^3 as the review's own calculation (no "reprinted" credit), while the geometry follows the design of Hennessy et al. (2007), a different group. Treated like other papers' simulated cavity designs (simulated Q / V kept as `simulated`). If the coordinator reads a simulation of a cited design as "computed from cited inputs", delete the component and its 6 metrics.
2. Q entered as `q_loaded` (unqualified Q of an isolated cavity, radiation-limited), matching merged practice for simulated PhC cavity designs.
3. Platform empty: Fig. 23 gives only n = 3.46; the review's general text concerns GaAs membranes (p.16) but does not name the material for this simulation.
4. Geometry from r/a and t/a with the printed a = 240 nm: doubled radii and scaled thickness `derived`, formulas in notes; a printed as 240 nm `design_target`.

### Registry gaps

- `purcell_factor` (dimensionless, resonator / waveguide_platform): emitter decay-rate enhancement relative to a homogeneous medium; skipped Fig. 17 / p.35 "F_P ~9 at ng = 58" (own calculation, scaled lattice) and the p.42 F_P^max ~0.1Q relation. Also useful for QD cavity rows elsewhere.
- `beta_factor_pct` (waveguide_platform / resonator): fraction of emitter decay into the target guided / cavity mode; skipped Fig. 17 beta maps (no printed value).
- `hole_shift_nm` (resonator / reflector, geometry): displacement of the cavity-adjacent holes; skipped 0.16a = 38.4 nm (p.43 Fig. 23), kept in component notes.
- LDOS inhibition factor (rho_hom / rho) of a bulk photonic-crystal membrane (p.17 Fig. 8, up to 160): no component class fits a plain lattice; no proposal.
