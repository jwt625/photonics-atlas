# lit_638 batch report

Date 2026-12-15. Papers: zhou2015a, soma2012, zheng2006, tong2019. Total 26 components, 260 metric rows, no attribute rows (no modulators). Page-1 title checked for each paper. Dry-run merge: 0 errors.

| Paper | Components | Metrics |
|---|---|---|
| zhou2015a | 0 | 0 |
| soma2012 | 6 | 55 |
| zheng2006 | 18 (14 fabricated, 4 simulated) | 173 |
| tong2019 | 2 | 32 |

## lit:zhou2015a: 0 components

Numerical-methods paper: geometric constraints that enforce a minimum length scale in density-based topology optimization. The benchmarks are mostly mechanics problems. The one optical example is a slow-light waveguide unit cell (Sec. 3.3, p.20-21, Figs. 12-15).

- Not entered: group index 25 over k = 0.3875-0.4625 x 2 pi / a. It is the prescribed optimization target, the formulation is taken from the authors' refs. 27 and 28, and the paper prints no material, lattice constant, thickness or wavelength. The group-index curves (Figs. 13(c), 14(c), 15(c)) are in normalized units.
- "Approximately 15 nm manufacturing error" (p.21) is a threshold equivalence, not a device tolerance with a stated criterion.

## lit:soma2012: 6 components, 55 metrics

- `gi40_p250_wg` (waveguide A), `gi_large_core_wg` (waveguide B), `gi40_p125_wg`, `si40_p250_wg`: `waveguide_platform.straight`.
- `gi40_facet_fiber_butt`, `si40_facet_fiber_butt`: `fiber_chip_coupler.edge`, 1 dB lateral tolerance only (no single-joint loss is printed).

Not entered:
- 0.040 dB/cm step-index loss (p.5): cited, ref. 6. About -20 dB crosstalk and 0.1 dB/cm (p.8, p.9): refs. 10 and earlier.
- 0.2 dB Fresnel loss per joint and 0.55-0.63 dB "intrinsic" insertion loss (p.6): assumption and the arithmetic on it.
- "0.03 to 0.045 dB/cm" (p.6): range over both samples, each value entered on its own sample.
- 34 and 36 um tolerance are printed without saying full or half width. Fig. 14(b) shows full width; halved.
- Waveguide B tolerance (Fig. 15): only normalized to a core radius that is not printed.
- Core diameter against needle, pressure and speed (Figs. 2-3), including the 16.5 um core: geometry only.
- Resin indices 1.526 / 1.511 (p.4): origin not stated, kept in `core_material`.
- Silica multimode-fiber comparison curves (Figs. 15-16): reference fiber.

## lit:zheng2006: 18 components, 173 metrics

- 14 fabricated filters `xconnect_h<film>_s<slab>_w<width>` (nm; `sm40` = etched 40 nm into the oxide), class `wdm.mrr`: Q, through-port extinction, power coupling, geometry; FSR on the one filter where it is labelled.
- 4 simulated bends `bend_*_design`, class `waveguide_platform.bend`, R 10 um.

Not entered:
- Extracted ring attenuation (Figs. 7(a), 8(a); p.5): see judgment call 1. Values are in the component notes.
- FSR range 17.74-17.96 nm (p.3): only 17.74 nm is tied to one width (Fig. 4(b)); range in notes.
- Drop-port levels (Fig. 4): normalized to the lensed-fiber output, include facet coupling, no loss printed.
- Simulated points without printed values (Figs. 9(a), 10(a)): "of the order of 1 dB/cm" at w 0.5 um and "exceeding 50 dB/cm" at w 0.4 um, slab 0.2 um (p.6); the latter slab height was not built.
- Simulated straight-waveguide attenuation 2.6e-3 and 19.9 per cm (p.3): field or power not stated. Mode counts (Table I), evanescent field amplitudes.
- 0.6 and 0.7 um widths for slabs 0.32, 0.18 and -0.04 um: no results shown.

## lit:tong2019: 2 components, 32 metrics

- `mwgc_fmf` (`fiber_chip_coupler.grating`): measured 4.9 / 6.1 dB and about 15 nm 3 dB bandwidth; simulated (3D FDTD) 4.3 / 5.0 dB, about 20 nm, back reflection. Separate rows, separate basis.
- `mode_mux_pic` (`mode_converter.mdm_mux`): mode-dependent loss (measured 1.2 dB, simulated 0.7 dB), two-chip mode and polarization crosstalk.

Not entered:
- 36.8 % / 31.8 % (p.4): same simulated values in linear form, in notes. 36.8 % is 4.34 dB.
- Coupling efficiencies -23 and -10.6 dB (p.1): cited.
- Directional couplers, input grating couplers (10 degree) and taper: no values ("negligible loss" for the taper).
- 4 x 40 Gb/s over 15 m: link result, in notes.
- MFD of the fiber modes: not printed.

## Judgment calls

1. zheng2006 ring attenuation left out. The appendix defines alpha as a field coefficient, A = exp(-alpha l), and the text gives it in dB/cm with no conversion. Putting the printed / figure-read kappa and alpha back into Eqs. (3)-(5) reproduces the measured extinction at all ten points tried only if dB/cm = 4.343 x alpha (for example 20.1, 6.9, 3.0, 5.1 against measured 19, 7, 3.1, 5); with 8.686 the extinction is 1.3 to 3.3 times too high. So the power propagation loss is twice the printed number (about 40 dB/cm, not 20, for the 0.4 um wide, 0.14 um slab ring). Entering the printed number would be wrong by a factor of 2, and `prop_loss_db_per_cm` is not allowed on `wdm`. Printed values are in the component notes. Option for the auditor: class `resonator.ring` with 2 x the printed value, `derived`.
2. zheng2006 simulated bend loss is entered as printed although it is compared with the same alpha; the row notes say that field or power is not stated. If the auditor wants one treatment for both, delete the 4 bend rows.
3. zheng2006 class `wdm.mrr`, following the same group's cross-connect filters (xu2008). The width and slab series could also be read as `resonator.ring` under D400 / D420.
4. zheng2006 power coupling = printed or figure-read field coupling squared, as fixed by the appendix (R = 1 - kappa squared). The printed 0.2 for the 0.14 um slab, 0.5 um wide filter is 0.18 on the figure (4.0 % against 3.2 %); printed value used, marker in notes.
5. zheng2006 extinction is printed as a linear power ratio; converted to dB.
6. zheng2006 fab empty: "we employed" / "we fabricated" with authors at ASTRI and HKUST. The biography places the first author at HKUST until 2006, so HKUST is likely, but the paper does not say where the devices were made.
7. soma2012 loss of 0.033 dB/cm is put on waveguide A: the paper says only "a waveguide fabricated by the Mosquito method", 15 cm long.
8. soma2012 Fig. 14 tolerances are half of the full 1 dB width. Connection III of the graded-index guide has scattered points near 1 dB (+/- 1 um).
9. soma2012 waveguide B `width_nm` 90000 is the graded-index region, not a core diameter; the condition says so.
10. tong2019 4.9 / 6.1 dB are `measured`: normalized with structures on the same chip. The sister device zhou2022a is `author_estimate` because that paper calls its normalization spectra estimated.
11. tong2019 mode-dependent loss sits on the circuit row because the parameter is not allowed for `fiber_chip_coupler`; crosstalk is for two chips and 15 m of fiber and is not halved.
12. tong2019 ref. 27 is the authors' own conference version (ECIO 2019, not in the corpus). The journal paper presents the values as its own, so they stay.

## Missing organizations

- ADEKA Corp. / ADEKA Corporation: fab of `si40_p250_wg` (soma2012 p.5, "fabricated utilizing the photolithography method by ADEKA Corp."); also the resin supplier (p.2, p.10). The end-face row `si40_facet_fiber_butt` takes the same fab.

Keio University, imec and HKUST are in the registry.

## Registry gaps

- Numerical aperture of a waveguide: 0.15-0.17 and 0.22-0.23 from the far field at 5 % intensity (soma2012 Table I, p.4); 0.167 from the index profile (p.4). Proposed `numerical_aperture` (1), classes waveguide_platform, fiber_chip_coupler; method and intensity level in condition.
- Graded-index exponent g: 2.0 and 4.0 (soma2012 p.4).
- `pitch_um` is not allowed for `waveguide_platform`: 255 +/- 3.4 um measured, 250 um target (soma2012 p.3); 125 um (p.8). In conditions and notes.
- `mdl_db` is not allowed for `fiber_chip_coupler`: 1.2 dB measured, 0.7 dB simulated (tong2019 p.2, p.6).
