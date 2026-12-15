# lit_616 batch report

Distilled 2026-12-14. Papers: lit:luo2015a, lit:pierrottet2008, lit:dong2021a, lit:tsybeskov2009. Totals: 9 components, 71 metrics, 0 attributes (no modulator rows).
Validation: `merge_component_staging.py data/_staging/components/lit_616 --dry-run`: +9 components, +71 metrics, 0 errors.
Page-1 titles checked: all four cached texts are the listed papers (pierrottet2008 is the NASA repository copy of the MRS paper, 9 pages).

## lit:luo2015a (Frontiers in Materials 2015): 8 components, 66 metrics

- `fp_laser_720um` laser.heterogeneous (11): threshold about 45 mA at 264 K and about 100 mA at room temperature, > 1 mW per facet, figure-read maximum 0.49 mW (294 K) and 0.24 mW (301 K), peak about 1588 nm at 293 K, 750 pm/K, geometry.
- `lc_dfb_laser_700um` laser.heterogeneous (13): threshold about 120 mA pulsed, 1.42 kA/cm2, 1559.8 nm, SMSR > 20 dB, about 10 uW from the grating coupler, grating geometry.
- `mll_30ghz` laser.comb (13): threshold 88 mA, 1 mW, 8.5 ohm, 0.02 W/A, 1605 nm, 0.5 ps (calculated), 30 GHz, RF tone > 30 dB and about 7 MHz wide, section lengths.
- `surface_grating_coupler` fiber_chip_coupler.grating (6): > 40 dB total of the reference device, period, fill factor, etch depth.
- `iii_v_si_adiabatic_taper` waveguide_platform.transition, design (7): simulated 85 % and up to 99 %.
- `overlap_wg_sch180`, `overlap_wg_interlayer`, `overlap_wg_si700` laser.heterogeneous, design (5 / 8 / 3): calculated confinement factors.
- Fab: org_astar_ime (Si passives on the IME CMOS line, bonding on the IME MEMS line) and org_nanyang_technological_university (III-V processing), p.14. Grating coupler: IME only. No missing orgs. No process name printed.
- Not entered:
  - Table 1 (p.4) and all values in the review section: cited work.
  - Bonding data: shear strength 15 / 13 MPa mean, bonded area > 98 %, oxide roughness 0.4 nm, 104-die demonstration (p.6-9). Process data on blank wafers, no component.
  - MLL spectral FWHM 5.4 nm (p.17): the laser class has only `bw_3db_nm`, and the paper does not call it a 3 dB width. Kept in the pulse-width condition.
  - Fig. 7 calculated effective index of a plain oxide-clad Si waveguide (3.2 at 450 nm x 2 um): background design curve, no device.
  - Thermal simulation (p.12): 0.02 K/nm of interlayer and 351-353 K in Fig. 9(C). No parameter; the Fig. 9(D) color scale (maximum 394 K) does not match Fig. 9(C) at 0 nm, and no thermal resistance is printed.
  - DBR, sidewall-grating and racetrack lasers named on p.14: no values given.
  - About 20 % light collection efficiency (p.15): setup estimate, kept in the conditions.
  - Isolation resistance > 1 kOhm (p.17): no parameter, in the notes.
  - Epitaxial details: photoluminescence peak 1550 nm (p.10), material characterization only.

## lit:dong2021a (JLT 2021): 1 component, 5 metrics

- `dfb_slave_injection_locked` laser.dfb: rms sweep nonlinearity 0.0073 % (up) and 0.0085 % (down), about 10 mW after locking, free-running linewidth about 2 MHz, mode interval 1.4 nm.
- Platform and fab empty: maker, model and material of the DFB diode not stated.
- Not entered:
  - 20 dB carrier suppression, about 22 dB sideband gain, > 15.6 GHz locking bandwidth: no matching laser parameter; the last one is an estimate with an assumed linewidth enhancement factor.
  - The free-running power of about 10 mW (p.3): same number as after locking, origin not stated.
  - Master fiber laser (NKT Photonics), Mach-Zehnder modulator (iXblue MXER-LN-20), balanced detector, collimator: purchased setup parts, no measured values of their own.
  - Range resolution, velocity resolution, 3D imaging: lidar system values.

## lit:pierrottet2008 (MRS Proceedings 2008): 0 components

All-fiber lidar system at NASA Langley built from off-the-shelf telecom parts. The only component values are the fiber seed laser linewidth (< 10 kHz FWHM, p.3) and "negligible" broadening in the fiber amplifier (p.4); fiber lasers and fiber amplifiers are out of scope. Range (about 1 cm) and velocity (about 1 cm/s) precision are system values.

## lit:tsybeskov2009 (Proceedings of the IEEE 2009): 0 components

Guest editors' introduction to a special issue. Every number (5 dB / 15 GHz modulator, 900 A/cm2 quantum-dot laser, 1 ns ring switch, 100 Gbit/s organic hybrid modulator) summarizes another paper of the issue; Fig. 1 is reproduced from refs. [2]-[4].

## Judgment calls for the auditor

1. dong2021a DFB row: the diode is not the authors' own part, but its locked output is what the paper characterizes (as the merged zhang2019i commercial DFB row, same nonlinearity parameter). Recommendation: keep. If the scope is read as own parts only, delete the row and the paper has 0 rows.
2. luo2015a FP laser > 1 mW: 264 K is assigned because only that curve of Fig. 13(A) exceeds 1 mW; the text prints no temperature.
3. luo2015a grating coupler: > 40 dB is the total of the reference device with two couplers and the III-V-covered section, entered as `fiber_to_fiber`, not halved.
4. luo2015a pulse width 500 fs: calculated from the spectrum with a chirp-free sech assumption, basis `derived` as in merged comb rows; no pulse measurement.
5. luo2015a text / figure differences, text value kept: DFB threshold about 120 mA (steep part of the curve starts near 145 mA); DFB power about 10 uW at 250 mA (curve about 8 uW).
6. luo2015a confinement factors are on three design rows, because their III-V widths (4 and 6 um) and swept layers are not tied to one fabricated laser. Figure reads stay `simulated`.
7. luo2015a W1 = 1 um entered as `sidewall_corrugation_depth_nm`, reading Fig. 14(A) as the lateral tooth extent on one side.

## Registry gaps

- `bw_fwhm_nm` does not include the laser class (skipped: 5.4 nm spectral FWHM, luo2015a p.17). Proposal: add `laser` to its class list.
- Injection locking range of a laser (skipped: > 15.6 GHz, dong2021a p.4, an estimate). Proposal only if more rows need it: `injection_locking_range_ghz`, detuning range with stable locking, injection ratio in condition.
