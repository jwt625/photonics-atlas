# Batch lit_457 report (2026-12-05)

Papers: lit:liang2022, lit:khilo2012, lit:gould2012, lit:arakawa2013, lit:klein2005. Page-1 titles match the
source rows for all five (no wrong paper, no erratum).
Validation: `merge_component_staging.py data/_staging/components/lit_457 --dry-run` -> +10 components, +85 metrics,
+14 attributes, 0 errors (the three duplicate-value warnings it prints are for rows of other, already merged batches).

| paper | components | metric rows | attributes |
|---|---|---|---|
| liang2022 | 1 | 5 | 0 |
| khilo2012 | 6 | 48 | 14 |
| gould2012 | 0 | 0 | 0 |
| arakawa2013 | 1 | 2 | 0 |
| klein2005 | 2 | 30 | 0 |

No fab or facility org is entered anywhere in the batch: none of the five papers names a fabricating org or a shared
facility (all fabrication sentences are passive with no org; author lists span several orgs). Missing orgs: none
needed.

## lit:liang2022 (IEEE JSTQE 2022, invited review, Hewlett Packard Labs + UCSB)

Component: `cmp_lit_liang2022_mono_qd_mll_60ghz` (laser.comb, `iii_v_on_si_epi`): 2730 um dual-output monolithic
InAs QD mode-locked laser on Si, fourth-order colliding-pulse cavity for 60 GHz (p.14 Sec. V, Fig. 13). 5 rows:
threshold 37.8 mA (20.8 C, SA unbiased), 5 mW single-side into a lensed fiber (top of the LI sweep, about 200 mA),
60 GHz line spacing and 11 lines within 3 dB at 176 mA / -3.4 V SA (O band from the Fig. 13(b) axis, 1313-1317 nm),
cavity length 2730 um design.

Not entered and why:
- Invited review ("Here we review our innovations", "(Invited Paper)", p.1). Every other device section presents
  results of the authors' own cited papers, so they count as reproduced: heterogeneous external-cavity QD comb
  lasers (Fig. 3, refs. 24 / 53 / 55: 62 GHz / 11 lines, 31 GHz / 26 lines, 15.5 GHz / 135 lines, 24.7 mA,
  9.2 mA / 165 A/cm2, about 35 mW / 7.5 % WPE estimate), QD SOA (Fig. 4, ref. 58: > 18 dB, 11.25 dB/mm, NF <= 7.2 dB,
  48 dB/cm reference waveguide), MOSCAP microring resonator (Fig. 5, ref. 32: 265 pm/V, 0.12 V cm, about 50 pA,
  5.3 nm/pW), MOSCAP deinterleavers (Fig. 6, ref. 77: ER 10.1 -> 15.3 / 18.8 -> 21.8 dB, 48 / 29 GHz 1-dB width,
  IL 0.4 / 1.0 dB), MOSCAP microring modulators (Figs. 7-8, Table I, refs. 33 / 34; ref. 34 is "under preparation",
  i.e. a forthcoming paper of the authors: 13-15 GHz, 28 Gb/s, ER 5.6 / 7.9 dB, about 1 V cm, -5 / -7 dBm
  bistability onset), QD APD (Fig. 9, ref. 89: 3.3e-7 A/cm2, 40 / 7 mA/W, gain 150 / 355, 20 GHz, GBP 585, k 0.14),
  SiGe APDs (Figs. 10-11, refs. 39 / 97 / 98 / 104: 0.75 / 1.12 A/W, 25 GHz, GBP 296 / 497 GHz, -13.4 dBm at 32 Gb/s,
  4.2 mV/C, breakdown -10 V), transmitter link with the heterogeneous comb (Fig. 12, ref. 53: ten lines within 4 dB,
  ER 5.1-6 dB, 643.4 mW laser power, 0.5 pJ/bit modulator, 2.1 pJ/bit link; uncited value sentences inside the
  ref. 53 section), 160 Gb/s link (ref. 108).
- "About 77 pm/C shift in the heterogeneous comb laser and MOSCAP microring modulator was measured in our lab" (p.8):
  uncited, but stated once for two devices of the cited sections with no device identity (which comb laser, which
  ring radius); not entered.
- "typical thermal tuning efficiency measured on a Si microring with similar dimension is around 0.14 nm/mW" (p.15):
  unnamed typical device; not entered.
- Booster SOA 10 dB at 60 mW "based on our experiment" (p.14): unnamed device used as a budget input; not entered.
- Fig. 14 link budget, 5 um MOSCAP ring 2 V / 2 mW / 80 fJ/bit, 420 / 580 / 109 / 157 fJ/bit (p.14-15): targets and
  calculations, no device.
- Monolithic MLL: 25 Gb/s eye with 6.4 dB SNR through a MOSCAP ring modulator (Fig. 13(a) inset; the inset label
  reads "ER ~6.4 dB") is external modulation, not a laser data rate; RIN -133 dB/Hz is for a 20 GHz device of ref. 54;
  682.5 um fundamental 60 GHz configuration is a comparison design with no result.

Judgment call (auditor): the MLL sentence cites ref. 54 (S. Liu et al., Optica 2019, a co-author's 20 GHz device)
for the colliding-pulse design and "more design and fabrication details". I entered the laser because the cited
paper is a different (20 GHz) device, the paper says the 60 GHz laser was made "here" for this proof of concept, and
Fig. 13 carries no citation (citation covers the approach only). Strict reading of the invited-review rule (device
sentence cites the authors' paper) would give 0 rows for this paper.

## lit:khilo2012 (Optics Express 2012, MIT / MIT Lincoln Laboratory / DESY, photonic ADC)

Components (all fab empty: "The chip was fabricated on a Unibond silicon wafer with 3 um buried oxide using
conventional 248 nm optical lithography", p.10; "fabricated separately", p.13-14; no org named; authors at MIT campus
labs, MIT Lincoln Laboratory and DESY / U. Hamburg):

| component | class | metrics |
|---|---|---|
| cmp_lit_khilo2012_sion_edge_coupler | fiber_chip_coupler.edge (sion) | 6: about 2.0 dB per coupler (lensed fiber, 3.0 um MFD), about 5 dB after packaging damage, 200 um taper, 3.0 x 2.0 um SiON rib, 3 um BOX |
| cmp_lit_khilo2012_mod_pp | modulator.mzm (soi) | 8: push-pull VpiL 0.6 V cm (derived, printed half of single-arm), 3 dB RF bandwidth 12 GHz, IL about 3 dB (scope unspecified), 500 um diodes 500 x 210 nm, BOX 3 um, cladding 1.0 um |
| cmp_lit_khilo2012_mod_single_arm | modulator.mzm (soi) | 2: single-arm dc VpiL 1.2 V cm (measured), length 500 um |
| cmp_lit_khilo2012_filterbank_3ch | wdm.mrr (soi) | 11: design power coupling 3.9 % / 0.043 % (author_estimate), 3 channels, R 2.32 um, ring 450 nm, bus 360 nm, 210 nm, gaps 225 / 505 nm, Ti heater 0.5 um x 100 nm |
| cmp_lit_khilo2012_si_defect_pd | photodetector.other (soi) | 3: about 0.1 A/W (ref_plane unspecified), about 3 GHz (unqualified bandwidth), length 500 um |
| cmp_lit_khilo2012_filterbank_20ch | wdm.mrr (soi) | 18: 80 GHz spacing, 21-26 GHz channel width (unqualified, as 3 dB), adjacent suppression 32-36 dB, drop loss mean 1.7 dB and 1.1-2.8 dB range, 404 pm/mW (from 50 GHz/mW), about 400 mW total tuning, 20 channels, design coupling 4.7 % / 0.068 %, R 6.735 um, 600 / 495 / 114 nm, gaps 300 / 620 nm, heater 0.5 um x 300 nm |

Attributes (14) on the two MZM rows: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion,
integration monolithic, drive (push_pull / single_ended), vpi_convention (mzm_push_pull / mzm_single_arm), substrate,
physical_device (shared text tying the two rows to one device). electrode_type not stated (package GSG lines only);
temperature not stated.

Not entered and why:
- Discrete-component ADC testbed (p.7): EOSpace dual-output LiNbO3 MZM (about 40 GHz, modulation depth about 23 %),
  JDSU thin-film demultiplexers (200 GHz spacing, 150 GHz bandwidth), U2T 40 GHz balanced photoreceivers, EDFA,
  delay lines: purchased setup equipment of the system demonstration (values are nominal / approximate part data).
  The custom Er fiber mode-locked laser (10 mW, 1560 / 1572 nm, 1.048 GHz, 13.8 / 10.8 fs jitter, ref. 40) is a fiber
  laser (out of scope).
- System results (7.0 ENOB / 52 dBc SFDR at 41 GHz; 3.5 ENOB / 39 dBc at 10 GHz; 2.1 GSa/s; 15 fs equivalent jitter):
  ADC-level, no component parameter.
- 3-channel filter bank: no spectrum, loss or tuning reported for this chip (only design couplings, which keep the row).
- Heater-to-waveguide distances 1.1 um / 1.2 um: `heater_gap_um` is allowed only for phase_shifter (notes; gap below).
- Oxynitride indices 1.57 / 1.55: no wavelength printed and `refractive_index` not allowed for wdm / modulator (kept in
  core_material).
- 20-channel bank total optical bandwidth about 13 nm (p.14): span of the channel set, no parameter (notes).
- ADC chip size 7 x 3.25 mm (Fig. 5(a)): chip, not a component.

Judgment calls (auditor):
1. MZM split into two rows by Vpi convention (single-arm 1.2 V cm measured; push-pull 0.6 V cm derived as the printed
   half), bandwidth / IL / geometry on the push-pull row (configuration used in the ADC). The diode design sentence
   carries "In this work [45]" (ref. 45 = the authors' own modulator paper), but the next sentence says this design
   was selected "compared to previous designs [45]", so the geometry is read as this chip's design; the VpiL /
   bandwidth / IL sentence is uncited.
2. The 3-channel filter bank row's only performance values are the design power couplings ("designed to provide",
   author_estimate). Delete the row if design couplings should not carry a row.
3. Wavelength 1572 nm `wavelength_inferred` on the coupler IL, MZM IL and PD responsivity: the chip was operated with
   the pulse train shifted to about 1572 nm to match the ring resonances (p.7); the 2.0 dB pre-packaging coupler
   value may have been measured elsewhere (not stated).
4. 50 GHz/mW converted at 1557 nm (centre of the Fig. 7(b) channel span 1551-1563 nm): 404 pm/mW; at 1550 nm it would
   be 401 pm/mW.
5. 21-26 GHz channel "bandwidth" entered as bw_3db_ghz with the unqualified-bandwidth note (chen2009 precedent).
6. Purchased testbed parts treated as setup equipment rather than "purchased devices under test" (the commercial
   LiNbO3 MZM is the sampling element of the discrete ADC; values are approximate datasheet-style numbers).
7. A twenty-channel dual filter bank with the same ring radius / widths exists in the atlas from Dahlem et al.
   (lit:dahlem2010; overlapping authors). khilo2012 does not cite it and its chip differs (114 nm vs 105 nm Si,
   oxynitride vs HSQ, 80 vs 124 GHz grid), so it is entered as this paper's device.

## lit:gould2012 (Optics Express 2012, University of Washington / University of Delaware)

- 0 rows. Theory / circuit-design paper on inductive gain peaking of waveguide photodetectors. The detector
  parasitics are either cited (ref. 19: 35.2 fF, 2.3 x 64 um; Rpd = 130 ohm computed from the cited bandwidth, p.4)
  or assumed (100 fF with 5 / 25 / 2 ohm, Table 1 and p.9); the Fig. 2 cross-section dimensions are stated to be
  hypothetical (p.4). All bandwidth results (35.5 GHz series peaking, Table 1 enhanced peaking, 73.4 GHz / 34.3 GHz
  shunt peaking, dispersion 0.3 / 0.6 ps) are circuit calculations on these inputs, with no physical photonic design.
  The HFSS-simulated spiral inductor (290 pH, 6 fF, 0.6 ohm, 75 x 75 um2, p.10) is an electrical element, not a
  photonic component. Nothing fabricated or measured.

## lit:arakawa2013 (IEEE Communications Magazine 2013, University of Tokyo + PETRA, overview article)

Component: `cmp_lit_arakawa2013_ge_pin_pd` (photodetector.ge_waveguide, soi): Ge PIN waveguide PD array of the
5 x 5 mm silicon optical interposer prototype. 2 rows: 12.5 Gb/s NRZ PRBS 2^7-1 error-free (BER < 1e-12 above
-10.8 dBm PD input; link LD -> 1 x 4 splitter -> Si modulator -> PD on one chip; p.5 Fig. 5), Ge mesa < 30 um
(design, p.4). Fab empty (passive "fabricated from SOI wafers by CMOS process technology", p.4; University of Tokyo +
PETRA). No wavelength stated anywhere.

Not entered and why:
- 0.19 mm2 per channel and 6.6 Tb/s/cm2 bandwidth density (p.5): transceiver-channel figures, no component class.
- 13-channel arrayed LD, SSC array, 1 x 4 splitter, Si modulator array (sidewall-grating carrier-injection waveguide
  in an MZI, design cites ref. 9): no value of their own in the paper.
- Figs. 1, 6, 7: throughput trends, module survey and roadmap targets (10 Tb/s/cm2), not devices.

Judgment calls (auditor):
1. Overview article: the interposer concept and LSI mount (Fig. 3) cite the authors' single-chip demonstration
   (ref. 7, Urino et al., Opt. Express 2011, "First demonstration of high density optical interconnects integrated
   with lasers, optical modulators and photodetectors on single silicon substrate"), and the PD / modulator designs
   cite refs. 10 / 9. The prototype measurement (Figs. 4(c), 5) is printed without citation as this article's "early
   prototyping result", so it was entered. If the prototype is ruled to be the ref. 7 device (reproduced values),
   the paper drops to 0 rows.
2. The link result is placed on the PD row (the eye and BER are of the PD output); no modulator row was created
   because the paper gives no modulator-specific value.

## lit:klein2005 (IEEE PTL 2005, University of Twente + Nortel)

Components:
- `cmp_lit_klein2005_oadm_4ch` (wdm.mrr, sin), 25 rows: FSR 4.18 nm, FWHM 0.41 nm / 51 GHz (derived from FSR /
  finesse), through dips about 12 dB (four-single-channel) and 30 dB (single combined channel), add-response contrast
  about 17 dB, channel crosstalk 11.7 dB (calculated from the fit), heater power 446 mW (100-GHz grid) and 20 mW
  (combined), 100 GHz demonstrated spacing, resonance spread <= 0.1 nm, 4 channels, 250 um pitch, footprint
  250000 um2, R 50 um, ring 2.5 um x 190 nm, ports 2 um x 140 nm, 1 um vertical gap, 8 um BOX, 4 um cladding, 200 nm
  Cr heaters, Neff 1.517 / 1.505 (author_estimate).
- `cmp_lit_klein2005_mr` (resonator.ring, sin), 5 rows: cross-row for the same rings' fit: finesse 10.3, ring loss
  1.5 dB/cm (+/- 0.5, ring_extraction, derived), power coupling 31.36 % / 19.36 % (fitted amplitude 0.56 / 0.44
  squared, derived), R 50 um.
- Wavelength of spectral rows: 1544-1557 nm inferred from the Fig. 4 / 5 axes (no wavelength printed with the values).
- Fab empty: "The OADM was fabricated by depositing ..." (p.2), no org; authors at the University of Twente and Nortel.

Not entered and why:
- Abstract "3-dB bandwidth of 50 GHz": same quantity as the text's FWHM 0.41 nm (= 51 GHz); entered once as FWHM,
  abstract wording in notes.
- Switching between configurations in < 1 ms (p.3): no time parameter allowed for wdm (gap below).
- Si3N4 n = 1.98 at 1550 nm (p.2): material index, `refractive_index` not allowed for wdm / resonator (core_material).
- 50-90 % heater power reduction (p.2): hypothetical for other devices. 40 Gb/s lab result (p.3) cites ref. 9.
- Chip size 10 x 9 mm2: chip, not component. OSA 0.1 nm resolution: setup.

Judgment calls (auditor):
1. The 17 dB value ("minima of the individual MR drop responses are about 17 dB below the normalized output power
   level", add configuration, Fig. 5) entered as extinction_db of the drop-type response, condition quoting the
   printed definition.
2. Crosstalk 11.7 dB `derived` (calculated from the authors' fitted parameters with a model from ref. 8), not
   `author_estimate`.
3. channel_spacing_ghz 100 entered as the demonstrated (heater-set) configuration.
4. One physical set of rings in two classes (wdm filter row + resonator fit row), cross-noted.

## Registry gaps (proposals; values skipped)

- `rise_time_us` / a switching-time parameter for `wdm` (klein2005 reconfiguration < 1 ms, p.3 Sec. III): "time to
  switch a reconfigurable filter between stated configurations".
- `heater_gap_um` widened to `wdm` and `resonator` (khilo2012 1.1 um, p.12 Sec. 5; 1.2 um, p.14 Sec. 6): vertical
  heater-to-waveguide distance of ring tuners.
- `refractive_index` widened to `wdm`, `resonator`, `modulator` (klein2005 Si3N4 1.98 at 1550 nm, p.2; khilo2012
  oxynitride 1.57 / 1.55, wavelength not printed, p.10 / p.14).
