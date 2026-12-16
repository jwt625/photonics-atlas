# lit_635 batch report

Date 2026-12-15. Papers: wang2011b, chen2011e, wun2017. Total 5 components, 43 metric rows, no attribute rows. Page-1 title checked for each paper. No existing rows in data/components for these devices.

## lit:wang2011b: 0 components

Review of Ge photodetectors on Si (National University of Singapore). Every device value has a reference number, so nothing is entered.

- Table 2 (p.10) and Fig. 5 (p.11): all rows cite earlier papers. This includes the first author's own waveguide PIN detector (ref. 48, IEEE Photon. Technol. Lett. 20, 1485, 2008: 0.06 uA and 0.65 A/W at 1 V, 18 GHz). Ref. 48 itself was not checked against the registry beyond a title search, which found no match.
- Table 1 (p.5, Ge growth recipes) and the text values of Sec. 5 (p.11-17): cited.
- Fig. 3 (p.8-9) is the paper's own calculation, but a generic transit-time and absorption formula against Ge thickness (below 0.27 um for 100 GHz, about 10 % efficiency), not a component design. Not entered.

## lit:chen2011e: 2 components, 21 metrics

InP p-i-n photodiodes with 100-pair InGaAs/GaAsSb type-II quantum wells, 180 um mesa: device A (strain-compensated), device B (lattice-matched). Class photodetector.vertical, platform inp (tossoun2018 precedent).

- Printed values: dark current density at 290 K and 200 K, -0.5 V. The 200 K values are printed in uA/cm2 and converted (derived).
- Responsivity: the paper prints no number, so 13 values are read from Fig. 5 (+/- 0.01 A/W, +/- 0.005 at 3.0 um). Cross-check: detectivity x noise / sqrt(area) with the printed detectivity and the Fig. 7 noise gives about 0.031 A/W (A, 3.0 um, 290 K) and 0.28 A/W (B, 2.5 um, 290 K), matching the readings.
- Absorber thickness 1200 nm is 100 x 12 nm from the design stack (derived).
- Not entered: 230 K and 260 K curves; dark I-V away from -0.5 V (Fig. 3); blackbody responsivity (Figs. 6, 10; not at one wavelength); device B at 200 K and 2.5 um (steep edge, unreliable reading); Hamamatsu and refs. 10, 11 values (p.1, cited).
- Fab empty: passive "were fabricated". Epi wafer from IQE (p.6), wafer supplier only.

## lit:wun2017: 3 components, 22 metrics

Flip-chip, back-illuminated UTC photodiodes with a GaAsSb/InGaAs hybrid absorber: devices A, B, C (3, 5, 8 um diameter). Class photodetector.vertical, platform inp (arabhavi2020, chen2019 precedent).

- Not entered: RC-limited bandwidths 350 / 60 GHz (circuit model, Fig. 8) and transit-time bandwidth 470 GHz (p.5), kept in notes as for arabhavi2020; bandwidths at other bias and photocurrent (Figs. 4-6: traces hover around -3 dB or cross where there are no data points); drift velocities; bias-modulation swing of nearly 20 dB (Fig. 11); CPW pad bandwidth of about 400 GHz (ref. 10); the InGaAs-absorber comparison device (ref. 10).
- Dark current is not reported.
- Fab empty: passive "were fabricated" with the process referred to ref. 10. Epi wafer from Intelligent Epitaxy Technology (p.2 footnote; org_intelliepi), wafer supplier only.

## Judgment calls

1. wun2017 device A bandwidth 330 GHz kept `measured` as the paper's headline. The trace dips to about -3.7 dB at 115 and 160 GHz, and the probe is rated to about 325 GHz, though points are plotted to about 335 GHz. Both facts are in the notes (D435 considered: no extrapolation).
2. wun2017 RF output power entered as -3.2 dBm (printed in Fig. 10); the text and abstract round it to -3 dBm.
3. wun2017 saturation current: 13 mA `approx`; the conclusion says "over 13 mA".
4. wun2017 contact resistance Rc entered as series_resistance_ohm; the separate parasitic resistance Rp is in the notes, not added.
5. wun2017 wavelength 1550 nm is inferred on all rows (named once as the excitation wavelength, p.2).
6. wun2017 devices B and C bandwidths (about 150 and 60 GHz) carry no bias, because the paper does not tie them to one.

## Registry gaps

- `specific_detectivity_jones` (already proposed in lit_127 and lit_551), photodetector, cm Hz^0.5/W, condition wavelength: chen2011e p.5: A 2.0e8 (290 K) and 1.0e9 (200 K) at 3.0 um; B 2.79e9 (290 K) and 4.96e10 (200 K) at 2.5 um; all at -0.5 V.
- Cutoff wavelength of a photodetector: chen2011e p.1 and p.6, 3.4 um (A) and 2.8 um (B).
- Transit-time-limited and RC-limited bandwidth: wun2017 p.4-5, values above.

## Missing organizations

None.
