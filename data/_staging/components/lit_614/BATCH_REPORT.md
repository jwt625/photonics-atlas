# lit_614 batch report

Distilled 2026-12-14. Papers: lit:uskov2004, lit:singh2019, lit:ishizaka2013, lit:park2022. Totals: 23 components, 169 metrics, 0 attributes (no modulator rows).
Validation: `merge_component_staging.py data/_staging/components/lit_614 --dry-run`: 0 errors.
Page-1 titles checked: all four cached texts are the listed papers. singh2019 (arXiv 1904.12041v1, supplement included) and park2022 (arXiv 2108.06398v1) are preprints; the journal versions were not read.

## lit:uskov2004 (IEEE JQE 2004, theory): 0 components, 0 metrics

- Analytical and numerical rate-equation theory of pulse-train amplification in quantum-dot, quantum-well and bulk SOAs. No device is fabricated or measured.
- Not entered, with reasons:
  - Linear gain 20 dB (p.8, p.9). It is a choice, not a result: the lengths (2.77 mm quantum dot, 0.59 mm quantum well, 0.35 mm bulk) are set to give it.
  - Maximum modal gain about 7.5 cm-1 per dot layer (p.6). It follows from an assumed cross section and generic parameters.
  - Patterning-free bit rate 150-200 Gb/s at 0.2-0.4 pJ output pulse energy, saturation energy 0.56 pJ (p.1, p.6, p.8, p.12-13). Predictions for generic parameters, and the amplifier class has no parameter for them.
  - Current densities for 0.9 inversion: 0.19 (one dot layer) / 3.5 / 44 kA/cm2 (p.6). Generic model values.

## lit:singh2019 (Optica 2019, arXiv version): 3 components, 28 metrics

- `sin_ring_fwmbs_converter` frequency_converter.other (14): on-chip conversion 12.8 % and 11.4 % for quantum-dot photons, about 31 % blue and 26 % red idler with a narrow laser, about 73 % summed over all idlers (derived), > 20 % and mean 25 % over 840-980 nm, best point 36.8 % (figure), 21-34 % over 1.6-12.8 nm shift, two simulated values, ring geometry.
- `sin_ring_r40` resonator.ring (13): loaded linewidth 1.12 GHz (about 2 GHz with pumps on), intrinsic / coupling linewidths, intrinsic Q 1.6e6, FSR, 13.67 pm/K, 0.82 nm thermal tuning, geometry.
- `lensed_fiber_chip_transmission` fiber_chip_coupler.edge (1): about 15 % chip transmission.
- Fab and facility empty: passive fabrication text (p.10), no organization named. No missing org.
- Not entered:
  - Quantum-dot micropillar source: 917.78 nm, linewidth 2.75 GHz, g2(0) 0.080, T2 102 ps. It is the signal source, and these quantities have no parameter.
  - Loaded Q: not printed, only the linewidth.
  - Conversion about 30 % at a 4.5 GHz loaded linewidth (Fig. S2) and "approaching 90 %" (p.5, p.14): hypothetical devices.
  - Grating filter and scanning Fabry-Perot values: setup.

## lit:ishizaka2013 (IEEE Photonics Journal 2013, simulation): 17 components, 119 metrics, all `design`

- `slot_wg_wh200`, `slot_wg_wh180` waveguide_platform.straight: effective index 1.939 / 1.847, slot confinement 50 % / 55.4 % (second one read off Fig. 2(c)).
- `bend90_conv_r1..r5` and `bend90_asym_r1..r5` waveguide_platform.bend: 90-deg loss from the Table 1 transmissions. Junction coupling loss 0.69 dB (R 2 um) and 0.11 dB (R 5 um).
- `crossing_vc_hg300..hg500` crossing.multilevel: five gap / coupling-length designs. The 350 nm gap is the main design (95.9 % maximum, > 79.5 % and > 95.3 % over the C band for the two ports, reflection < 0.5 %). The other four are read off Fig. 8.
- Not entered:
  - Conventional crossing 78.2 %: cited from the authors' earlier paper (ref. [16]).
  - Propagation losses 16.7 and 7.0 dB/cm: cited (ref. [20]). The "about 25 % larger" estimate is computed from them.
  - Bending loss in dB/um (Fig. 2(b)): the bend radius of the plot is not printed.
  - Uniform 90-deg bend without ports (Fig. 3(b)): a calculation reference with no printed transmission.
  - Other taper lengths (Fig. 4(b)-(d)): in component notes only.
  - Gaps 0.55 and 0.6 um: port B points only, no coupling length.
  - Crosstalk: only "smaller than the back reflection", no value.

## lit:park2022 (Optics Letters 2022, arXiv version): 3 components, 22 metrics

- `ppln_shg_4p2mm` frequency_converter.shg (14): 33000 %/W/cm2 from the power fit and again from pump depletion, 38000 simulated, 37000 expected with better uniformity, 9.3 % conversion at 1.62 mW, 0.048 mW blue on chip (figure), 456.3 nm, poling period 1.487 um, geometry.
- `tfln_ridge_loss` waveguide_platform.straight (6): < 1 dB/cm at the pump wavelength.
- `lensed_fiber_facet` fiber_chip_coupler.edge (2): about 10 % (fundamental) and 11 % (532 nm).
- Fab org_stanford_university: first-person fabrication, all authors at Stanford. No facility named. NANOLN is the wafer supplier (note only). No missing org.
- Not entered: second-harmonic insertion loss "about 2 times larger" than the fundamental (relative, p.2); poling duty cycle close to 50 % (no parameter, in notes).

## Judgment calls for the auditor

1. uskov2004: 0 rows, as for earlier theory papers with generic parameters. Alternative: three SOA design rows with the 20 dB design gain. Recommendation: keep 0 rows.
2. park2022: both measured-device 33000 %/W/cm2 rows are `author_estimate`. The blue on-chip power uses the coupling measured at 532 nm, and the second route equates depletion with conversion. Alternative: `measured` for the fit. Recommendation: keep.
3. park2022: fundamental wavelength 912.6 nm = 2 x 456.3 nm (inferred, matches the Fig. 2(b) inset); the figures label 913 nm.
4. ishizaka2013: no wavelength is printed for the bends or the mode indices. C band is inferred because the Fig. 2(a) index is used for the C-band crossing. Alternative: `band: unspecified`.
5. ishizaka2013: the junction coupling loss is `insertion_loss_db` with scope `on_chip_excess`; it is already contained in the total bend loss.
6. singh2019: intrinsic Q and the intrinsic / coupling linewidths are `author_estimate`, because the paper does not show how overcoupling was determined.
7. singh2019: the 15 % chip transmission is read as `fiber_to_fiber`; the paper does not print the reference planes.
8. singh2019: "> 20 %" over 840-980 nm is kept as printed, although three points set aside by the authors and two other points of Fig. 5(a) lie below it (in notes).

## Registry gaps (values skipped)

- Frequency converter: spectral translation range, 1.6-12.8 nm / up to 4.5 THz (singh2019 p.6), kept in a condition. Proposed `spectral_shift_nm`: wavelength shift between signal and idler.
- Frequency converter: on-chip added noise, 3.2 fW or 1.5e4 photons/s at 20 mW pump (singh2019 p.13), kept in notes. Proposed `added_noise_photons_per_s`, with band and pump power in condition.
- Amplifier: patterning-free bit rate and saturation pulse energy (uskov2004). Not proposed from this paper alone.
