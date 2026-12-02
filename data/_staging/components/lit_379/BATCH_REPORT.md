# lit_379 batch report

Distilled 2026-12-02. Paper: lit:moody2021. Totals: 0 components, 0 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_379 --dry-run` -> +0 components, +0 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b; 38 pre-existing errors elsewhere).

Source identity: the cached file (arXiv 2102.03323 v2, 108 pages) is titled "Roadmap on Integrated Quantum Photonics";
the source row lists "2022 Roadmap on integrated quantum photonics" (J. Phys. Photonics, DOI 10.1088/2515-7647/ac1ef4).
Same work (author list, 26 sections and DOI match); not an erratum, not another paper. No merged or staged rows existed.

## lit:moody2021 (Roadmap on integrated quantum photonics, J. Phys. Photonics 2021/2022): 0 components, 0 metrics

Multi-author roadmap of 26 short perspective sections. No section reports a new measurement of its own: every
device number is cited (rule 3), restates the section authors' earlier papers (D259 / D259a / D408), is a generic
state-of-the-field figure with no device identity (D159), or is a target / projection. Lit_231 fontaine2022,
lit_304 shekhar2024 and lit_347 agrell2016 roadmap precedents (D794, D855).

Per section (page = text.md page):
- 1 Introduction (p.3-6): milestone timeline (Fig. 1) and component counts, cited or qualitative.
- 2 Heterogeneous platforms, MIT LL (p.7-10): < 0.2 dB/cm SiN 600-1650 nm and 3 dB/cm Al2O3 at 370 nm [2]; > 300 mW
  lasers [3]; Fig. 1 insets attributed to [1], [3]-[6]. "0.001 dB/cm in SiN from 1300-1650 nm" (p.7) carries no
  reference but is a "have been achieved" status summary with no device, geometry or measurement described: not
  entered (D159). Table 1 qualitative.
- 3 Silicon scaling, Bristol (p.12-16): < 0.1 dB/m [4] and other values cited; Fig. 1 is the device of [11].
- 4 III-V QD integration, NIST (p.17-19): Fig. 1 device and g(2) data from [Davanco2017].
- 5 AlGaAsOI, UCSB (p.20-23): Q 3.3e6 (Fig. 1b) [6], SHG > 40,000 %/W/cm2 [7], ~20 uW comb threshold [6],
  conversion [8], pair source 20e9 pairs/s/mW2, CAR > 4300 etc. [9]; all panels of Fig. 1 tied to these refs.
- 6 Diamond PICs, EPFL (p.24-26): concept figures, no values.
- 7 Ta2O5, Muenster (p.27-30): 3 dB/m [1], million-Q rings [2]; Fig. 1 reprinted from [2], [3]; Fig. 2 components
  demonstrated in [7]-[9] (no values printed).
- 8 TFLN, Harvard (p.31-35): < 3 dB/m and 1.7 dB/facet coupling [10], Fig. 1 reprinted from [3], [9], [5], [4];
  46 % / 32 ps SNSPD [11]; 0.1 dB/m is a material limit.
- 9 Heterogeneous lasers, Nexus Photonics (p.36-39): 100 Hz / > 100 nm tuning [5], 33 % LED [8]. Fig. 2 (laser
  technology table, wafer test photo, 980 nm LIV curves of devices A / B at 25 and 85 C) is assigned in the text to
  the GaAs-on-SiN demonstration of ref. [10] (Park et al., Optica 2020, Nexus authors): D259 / D408, not entered.
- 10 Entangled-photon sources, UCSD (p.40-44): Table 1 (Si ring vs TFLN waveguide pair sources: Q_loaded ~9.2e4,
  CAR, g2, Klyshko efficiency, visibility) is from refs. [14] and [17] per its footnote (d).
- 11-15 Emitters (Si color centers, SiC, O/C-band QDs, diamond, PCF / waveguide QED; p.45-63): all values cited
  or generic (extraction efficiency targets, ZPL fractions, 39 Hz entanglement rate [2,4]); Fig. 1 of section 13 is
  a concept drawing.
- 16 QFC, NIST (p.64-68): 60 % FWM QFC [14], ~10 mW [14]; fiber attenuation table generic.
- 17 Single-photon nonlinearity, Yale (p.69-71): Fig. 3(b) g / kappa / FOM survey from ref. [4]; "5,000,000 %/W SHG
  in a PPLN microring" (p.70) is stated as a recent demonstration (the section authors' earlier work, not
  referenced inline): status restatement, not a new measurement, not entered.
- 18 Transducers, Stanford (p.72-76): rates and couplings are generic ranges or projections; 25 % cryogenic
  glued-fiber grating coupling [7]; > 90 % tapered-fiber coupling (p.74) is an uncited generic statement.
- 19 Waveguide SNSPDs, Muenster (p.77-80): > 90 %, < 20 ps, GHz count rates [Ferrari2018]; Fig. 1 concepts only.
- 20 Near-room-temperature waveguide SPADs, Sandia (p.81-84): the Ge-on-Si lateral SACM APD is "demonstrated" in refs.
  [1, 2] (ref. [1] Martinez et al., Opt. Express 2017, section authors); Fig. 1(b) dark-count histograms vs
  temperature and the legend dark-count probabilities per gate (p_d 0.442 / 0.301 / 0.0668 / 0.0108 / 0.0017 for
  gate widths 1000 / 500 / 250 / 125 / 50 ns at 10 kHz, p.82) are not stated as new data and belong to that device.
  Not entered: D259 / D408 (device and demonstration attributed to [1]); also no registry parameter for dark-count
  probability per gate (dark_count_rate_hz would be a derived conversion) and temperature / excess bias of the
  legend curves are not stated. Coordinator check suggested if a stricter reading of D408 (figure not explicitly
  attributed) is wanted; then a registry gap would apply (see below).
- 21 Trapped-ion photonics, MIT LL / ETH (p.85-88): ~1 dB/cm at 370 nm [8]; 60 dB extinction is a requirement.
- 22-23 Qudits, frequency bins (p.89-97): ~99 % LN ring conversion [8]; Fig. 1 / Fig. 2 reprinted from refs.; 4 dB
  EOM / 5 dB pulse-shaper losses are generic commercial bulk parts (D411); 0.2 dB/cm, > 100 GHz [7].
- 24 CV computing on LN, Griffith (p.98-101): 2.7 dB/m [6], 4600 %/W/cm2 (p.100, uncited but a status summary of
  published PPLN waveguides), 6 dB squeezing, 46 % SNSPD [10]; 130 mW / 15 mm is a theoretical projection.
- 25-26 Quantum cryptography, machine learning (p.102-108): forecasts, no device values.

Missing fab / facility orgs: none (no rows).

Registry gaps: none required. If the coordinator rules the section 20 Fig. 1(b) legend values in scope, a parameter
such as `dark_count_probability_per_gate` (unit 1 or %, conditions gate width, repetition rate, temperature; class
photodetector) would be needed; locator p.82 Fig. 1(b).
