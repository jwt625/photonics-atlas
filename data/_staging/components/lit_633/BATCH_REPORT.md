# lit_633 batch report

Date 2026-12-15. Papers: heck2014a, komljenovic2015b, akulova2002, sysak2011, vivien2006a. Total 29 components, 163 metric rows, 8 attribute rows. Page-1 title checked for each paper. No component of these papers was in `data/components` before.

## lit:heck2014a: 0 components

Architecture study (network-on-chip laser power, on-chip vs off-chip sources); no device of its own.

- Cited device values: hybrid Si laser coupling loss about 0.5 dB, wall-plug efficiency 15 % (p.4, refs. 34, 16), efficiency drop -1.3 dB at 80 C (p.9, ref. 16), -0.6 dB at 65 C (p.9, ref. 23), waveguide losses (p.7, refs. 50-54), Fig. 11 laser efficiency survey.
- Computed from cited or assumed input: grating-coupler loss 2.1-2.4 dB over 4-5 THz (p.4 Fig. 3, refs. 32, 33), Gaussian-comb efficiency -3.2 dB (p.3), 7-8 dB off-chip loss budget (p.4), laser power savings (Figs. 5, 7, 9, 10). System arithmetic, no component.

## lit:komljenovic2015b: 8 components, 34 metrics (all `design`)

Theory paper. 4 `laser.tunable` designs (no high-Q ring, external all-pass, external add-drop, intracavity) and 4 `resonator.ring` designs (two tuning rings, high-Q ring all-pass and add-drop).

- Not entered: 0.5 dB/cm loss and 50 kHz linewidth (refs. 4, 5), relaxation oscillation 2 GHz (p.4, ref. 5), assumed mirror reflectivities (30 / 95 / 15 / 85 %, in notes), responsivity and phase bandwidths (Figs. 6-9), factor F, curves for other couplings and losses (Figs. 11, 16, 22, 24).

## lit:akulova2002: 2 components, 26 metrics, 8 attributes

`sgdbr_soa_laser` (laser.tunable, 13) and `eam` (modulator.eam, 13). Comparison symbols lost in the text layer were read from the page renders.

- Not entered: reliability values, chirp, dispersion penalty (see registry gaps; values in notes); calculated mirror reflectivity and tuning charts (Fig. 2, generic); carrier lifetime curves (Fig. 14, material test); beam blanking to -30 dBm and SOA power range above 15 dB (notes); mirror grating share about 10 % (p.6, sampling duty, not the tooth fill factor the parameter means).

## lit:sysak2011: 14 components, 72 metrics

800 um Fabry-Perot laser without shunts (1), eight poly-Si shunt variants (Fig. 10), one best-case shunt design, microring lasers D = 50 / 25 / 15 um, 1 mm SOA.

- Not entered, restated from lit:sysak2007 (merged): simulated 43.5 C/W, 18.3 C/W without buried oxide, Table I model dimensions. The paper does not cite 2007 at these sentences; the numbers and table are identical.
- Not entered, cited: 700 C/W BCB-bonded laser (p.4, ref. 12).
- Not entered, ambiguous: 35 C maximum CW temperature (text: 25 um ring; Fig. 14(b): 35 um).
- Not entered, earlier work: 65 C for the 50 um ring (lit:heck2010 p.5 reports it with the authors' 2009 paper as source).
- Not entered, other: calculated threshold / slope curves without heating (Fig. 13), conductivity-fit curves (Fig. 12), temperature rise (Fig. 15), simulated buffer gains (p.7-8), 0.55 dB/cm platform loss (p.7, no origin, general statement), layer resistances (Fig. 5).

## lit:vivien2006a: 5 components, 31 metrics

Fabricated 3D tapers 170 nm (7 dB) and 190 nm (9 dB), untapered 2 um reference (20 dB), two design rows (155 nm facet, 150 nm waveguide leakage).

- Not entered: 150 nm taper (profile only, no loss), 170 nm mode diameter (side pedestals), leakage for 1 um buried oxide (no value), surface roughness below 10 nm (no parameter).

## Judgment calls

1. sysak2011: one row for the no-shunt laser although Sec. II (modified epitaxy, 41.2 C/W) and Sec. III (average 41.5 C/W) may be different wafers. The conclusion prints 41.8 measured and a 40 to 32 C/W drop; body values kept.
2. sysak2011: microring thresholds 5.1 mA (50 um) and 6.8 mA (25 um) kept because Fig. 14(b) cites no source (D408). If the auditor traces them to the 2009 Optics Express paper (not in the corpus), delete them.
3. sysak2011: thermal impedance `derived` as in the sysak2007 rows, including averages; Fig. 10 points `extracted_from_figure`.
4. sysak2011: SOA gain 17 dB `measured` although the text says "can expect"; Fig. 17 traces look measured. Its wavelength range is inferred from the 20 C curve.
5. sysak2011: no-shunt row has no mesa / waveguide width; the 24 um / 2 um dimensions are printed for the shunt lasers, Table I (12 um) is the 2007 model.
6. vivien2006a: fab Institut d'Electronique Fondamentale and Alcatel from thanks to named staff for the taper fabrication (D84b, borderline).
7. vivien2006a: 7 / 9 / 20 dB `measured`, `per_coupler`, method unspecified: the paper does not say how fiber coupling loss was obtained from a setup with an objective and camera.
8. vivien2006a: 1/e^2 widths of the 190 nm taper read off Fig. 7 by pixel measurement.
9. vivien2006a: 3 dB tolerance +/- 4 um (p.2) kept; the conclusion prints more than 4 um at 1 dB.
10. akulova2002: 40 nm tuning range kept as printed; the 90 plotted channels cover about 36 nm.
11. akulova2002: fab Agility Communications from "devices from the Agility manufacturing line" (p.5); the sentence is about the aged devices.
12. komljenovic2015b: ring spacings 370 / 400 GHz assigned to the rings by circumference; the print order follows neither ring number nor length. Laser platform `other` (heterogeneous III-V/Si), ring platform empty.

## Missing organizations

- "LPM" (vivien2006a p.4, nickel deposition; fab role for one step; full name not printed). Not in the registry under that name.

## Registry gaps

- Above-threshold characteristic temperature T1: 120 C (sysak2011 p.2); already reported for sysak2007.
- Transmitter chirp, peak to peak (angstrom or GHz): below 0.2 angstrom at 2.5 Gb/s (akulova2002 p.4).
- Reliability: median life about 350 years, below 1 FIT over 20 years, activation energy 0.55 eV, current exponent 1.8 (akulova2002 p.6 Figs. 12-13); below 100 FIT total (p.6).
- Dispersion penalty after a stated fiber length: 2.2-3.3 dB at 350 km (akulova2002 p.5 Fig. 11); link result, listed for completeness.
