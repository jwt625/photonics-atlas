# lit_327 batch report

Distilled 2026-11-29. Paper: lit:bruzewicz2019. Result: 0 component rows, 0 metric rows (header-only CSVs). Page-1
title ("Trapped-Ion Quantum Computing: Progress and Challenges", Bruzewicz, Chiaverini, McConnell, Sage, MIT Lincoln
Laboratory, dated April 9, 2019) matches the source row; the cached file is the arXiv preprint (1904.04178) of the
listed Applied Physics Reviews 2019 review, not a correction / erratum. Only the preprint was read; journal version
unread. garbled_text_layer false.

## lit:bruzewicz2019 (Applied Physics Reviews 2019 review, trapped-ion quantum computing)

Components: 0. Metric rows: 0.

Values not entered and why:
- Integrated light delivery (Sec. V B, p.36-p.38): SiN waveguides and grating couplers clad by quartz / SiO2
  delivering 674 nm light to Sr+ ions, with on-chip routing and splitting (p.37, ref. [59], Mehta et al., Nature
  Nanotechnology 2016). The device is the authors' own earlier work (Bruzewicz, McConnell, Sage, Chiaverini are
  co-authors) and this review prints no value for it: D259 / D408, rule 3. High grating-coupler efficiency
  (refs. [333], [334]) and low loss (ref. [332]) at p.38 are stated without numbers and are cited. Material lists for
  UV-visible waveguides (SiN, GaN, AlN, LiNbO3, Al2O3; refs. [326]-[332]) and modulators (refs. [335]-[341]) carry no
  values.
- Integrated collection optics and detectors (Sec. V C, p.38-p.39): multimode fiber below a trap, 280 nm, NA 0.37
  (ref. [89]); five-element lens array, 397 nm, NA 0.37 (ref. [342]); metallic micro-mirrors, 397 nm, NA 0.63
  (ref. [109]); diffractive mirrors, 370 nm, effective NA 0.68 (ref. [95]); commercial photodiode under ITO electrodes
  (ref. [343]); trap-integrated SNSPDs (ref. [221]); APDs in a CMOS-foundry trap (ref. [322], Mehta PhD thesis 2017,
  no value printed). All cited: rule 3. Collection optics in bulk / free-space form are also outside D411 scope.
- Detector efficiencies (p.24-p.25): PMT / EMCCD / APD eta_d 0.2-0.4, UV SNSPD efficiency ~0.8 (refs. [221], [222]),
  99.9 % readout fidelity in 11 us (ref. [23]), total detection efficiency 2-4 % (refs. [23], [209]). Generic or cited
  values: rule 3; setup detectors are also not component rows (rule 13).
- Fig. 9 (p.35): photograph of a 1-cm-square sapphire surface-electrode trap with 1 um Al electrodes, ions ~50 um
  above the surface, designed and fabricated at Lincoln Laboratory. An electrode chip with no photonic component and
  no performance metric: out of scope (geometry only, rule 9).
- Fig. 10 (p.37): cartoon of waveguides and grating couplers under a trap; caption states thicknesses not to scale;
  no values.
- Fig. 11 (p.43): computed optical power vs gate time for Raman / optical gates (20 um beam waist assumed); a laser
  power requirement estimate, not a component.
- Integrated electronics (Sec. V D, p.39): CMOS DACs, trench capacitors, through-substrate vias (refs. [60], [88],
  [91], [320], [345]); not photonic components.
- No integrated or chip-scale photonic component with this paper's own quantitative result was found.

Missing fab / facility orgs: none needed (no rows). The only fabrication statement (Fig. 9, Lincoln Laboratory, already
in the registry as org_mit_lincoln_laboratory) concerns the electrode-only trap chip. Acknowledgments name a reviewer,
discussion partners and the sponsoring contract only.

Judgment calls: whole paper treated as a review whose photonic values all come from cited work, including the authors'
own earlier SiN light-delivery chip (rule 3, D259 / D408); empty batch per the brief.

Registry gaps: none.
