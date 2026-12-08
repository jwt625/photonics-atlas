# Batch lit_501 report

Distilled 2026-12-07. Papers: lit:barrios2007, lit:yu2022c, lit:noordegraaf2009, lit:zain2008.
Totals: 20 components, 166 metric rows, 12 attribute rows (`component_attributes.csv` for the one modulator row, as in
earlier lit batches with modulators). `merge_component_staging.py --dry-run`: 0 errors (the 3 warnings are on merged
rows of other batches). Helper script: scratchpad `lit_501/build.py`.

## Source check (page-1 titles)

All four page-1 titles match their source rows. All four are the published journal versions (Optica Publishing Group
PDFs): barrios2007 Optics Express 15(11) 6846; yu2022c Optica 9(10) 1131; noordegraaf2009 Optics Express 17(3) 1988;
zain2008 Optics Express 16(16) 12084. No preprints, no garbled text, no institutional stamps. None of the papers had
rows in `data/components/`; yu2022c is not in the EO atlas (`data/eo/`), so its modulator row is new.

## lit:barrios2007 (11 components, 62 metrics)

Si3N4 / SiO2 vertical slot waveguides, O band.
- `ring_slot200_fig4` (resonator.ring, Fig. 4 device): q_loaded 9224 (measured, fit), q_intrinsic 15701
  (author_estimate: a / r extracted from one all-pass spectrum, the paper does not say how the coupling regime was
  determined), notch 15 dB, ring loss 23.3 dB/cm (derived, -2 ln a / L, includes bend radiation), slot-waveguide loss
  < 20 dB/cm (author_estimate: abstract / conclusions; equals 23.3 minus the simulated 3.6 dB/cm bend radiation,
  subtraction not shown), insertion loss 20 dB (author_estimate, scope unspecified, "estimated"), geometry.
- `ring_slot{0,200,260,300}_ng` (4 resonator.ring rows): measured group index TE / TM vs slot width (Fig. 5). Slot 0
  values printed in the text (1.974 / 1.834, measured); the others read off Fig. 5 (extracted_from_figure, +/-0.005).
- `fp_slot200_n30` (resonator.photonic_crystal, Fig. 6 device): Q_FP 8677, loss 28.4 dB/cm (derived from fitted A,
  includes slot-to-strip mode mismatch), insertion loss 31.8 dB (author_estimate), Lcav 140 um, 30 periods.
- `bragg_n30` (reflector.bragg): R = 0.9477 from the FP fit -> reflectivity_pct 94.77 (derived), 30 periods. Same
  physical device as the FP row (one row per class, cross-noted).
- `fp_slot{0,200,260,300}_ng` (4 rows): measured TE group index vs slot width read off Fig. 7 (+/-0.01).

Judgment calls: the Fig. 5 / Fig. 7 group-index points are on their own rows per slot width because the paper does not
say which ring (coupling distance d) or which FP (Bragg period count) was measured; the 200 nm points are therefore not
put on the Fig. 4 / Fig. 6 device rows (ambiguous sample identity). Semi-empirical group indices (measured resonances
plus BPM effective index) not entered. The 3.6 dB/cm BPM bend-radiation figure carries a citation to the authors'
earlier paper (method) and is kept in the condition / notes only, not as its own row. Not entered: field enhancement
factor 2.17 (no parameter). Wavelengths: 1298.81 nm and 1269.44 nm printed; group-index sets "around 1300 / 1269 nm"
(p.10, stated); the < 20 dB/cm and insertion-loss rows use the O band (1260-1370 nm characterization range) with
wavelength_inferred.
Fab / facility: none stated (passive fabrication; authors at UPM, UPV, KTH). No missing orgs.

## lit:yu2022c (1 component, 29 metrics, 12 attributes)

`ring_cm_mod` (modulator.ring): TFLN ring closed through a 2 mm push-pull MZI coupler with suspended CLTW electrodes.
Metrics: on-chip IL about 0.15 dB (author_estimate: grating-coupler response normalized out, origin not stated; scope
de_embedded), q_loaded 3.7e5, q_intrinsic about 7.7e5 (measured: paper calls it measured, regime identified as the
critical-coupled state; not exactly 2 x 3.7e5, noted), ring FSR 0.14 nm and MZI FSR 17.40 nm, static ER > 20 dB at
1536.8943 nm, effective Vpi 1.75 V (dc / 200 kHz sweep, paper's own definition, noted), VpiL 0.35 V cm (printed,
measured), EO bandwidth > 67 GHz (equipment limit) and roll-off about 0 dB at 67 GHz (Table 1, this work), drive
0.75 Vpp, six data-rate results (200 Gb/s OOK HD-FEC, 160 Gb/s OOK raw eye, 80 Gb/s PAM-4 raw eye, 160 / 224 Gb/s
PAM-4 HD-FEC, 240 Gb/s PAM-4 SD-FEC), symbol rates 200 GBd OOK and 120 GBd PAM-4 (derived), dynamic ER 5 dB,
2.7 fJ/bit (author_estimate, converted to pJ/bit), geometry (2 mm length, footprint, 400 nm film, 3 um BOX, electrode
gap 1.8 um, signal width 75 um, Au thickness d1 1.1 um, T-segment period 47 um).
Attributes: lithium_niobate, pockels, monolithic, cl_twe, push_pull, vpi_convention unspecified (effective Vpi is the
undercoupled-to-critical swing, not an MZM Vpi), room, x-cut, Au, Si substrate removed, formats, driver.
Fab: `org_zhejiang_university;org_south_china_normal_university` (author contributions name Y. X. and Z. R. at
Zhejiang University and K. C. at South China Normal University as fabricating the device). NanoLN wafer in notes.
Judgment calls: modulator.ring chosen over modulator.other (ring resonator with an MZI coupler). Platform lnoi_rib from
the Fig. 1(a) cross-section sketch (rib on slab); etch depth and width not stated. EO-response wavelength conflict
(text 1536.7498 nm vs Fig. 5 caption 1536.8943 nm): left empty, both in notes. The Vpi row carries 1536.8943 nm as
inferred (the 200 kHz trace names no wavelength). Not entered: THz bandwidth and the 0.47 V / 0.094 V cm projections
(supplement models using a Q cited from other work), comparison-table entries, T-segment dimensions c, s, t, h, hw,
hl and undercut hr 35 um.
Registry gaps: (1) resonance linewidth in frequency for modulators: 0.51 GHz loaded linewidth at critical coupling,
p.3; proposal: allow `linewidth_mhz` for `modulator` (loaded resonance full width in frequency). (2) ring FSR in
frequency for modulators: about 18.43 GHz (EO-response peaks attributed to the ring FSR), p.4; proposal: allow
`fsr_ghz` for `modulator`.

## lit:noordegraaf2009 (1 component, 8 metrics)

`lantern_7sm` (mode_converter.mdm_mux, platform other, as the merged photonic-lantern precedents): all-glass 7-SM
photonic lantern. SM-to-MM loss mean 0.24 dB and range 0.13-0.36 dB over 7 ports (Table 1); back-to-back SM-MM-SM
mean 0.56 dB and range 0.24-0.91 dB (Table 2, device_total incl. the MM-MM splice); MM-to-SM 0.32 dB (derived,
0.56 - 0.24 as printed by the authors, includes the splice loss); all at 1558 nm, laser coupling (0.15 dB) and
SMF-28 splice (0.1 dB) excluded as stated. Taper length 40 mm (derived), 7 SM inputs, 1 MM end.
Not entered: ~13 modes, NA 0.06, V = 7.5 (calculated, no parameters), 95 % / 93 % (same results as dB).
Fab: empty. The paper presents the fabrication as the authors' own, but the authors span Crystal Fibre A/S (3 of 4,
one also DTU), the University of Sydney and the Anglo-Australian Observatory and the place is not stated.
Missing org (candidate, not entered): "Crystal Fibre A/S" (p.1 affiliation, Birkerod, DK) is not in
`organizations.csv`; would be the fab org if the coordinator reads "we demonstrate the fabrication" with 3 of 4
authors at Crystal Fibre as a fab statement. Vytran GPX-3100 (equipment) and OFS Clearlite fibers (supplier) are notes.

## lit:zain2008 (7 components, 67 metrics)

1D photonic-crystal / photonic-wire microcavities in SOI (500 x 260 nm wire, 1 um buffer), resonator.photonic_crystal.
- N = 4, NTI = 4, NTO = 1 / 2 / 3, c = 450 nm (3 rows, Fig. 3): Q 8000 / 21500 / 19000 (measured), transmission
  73 / 83 / 65 % -> insertion_loss_db per_component (derived, -10 log10 T; normalized to an unstructured wire,
  method reference_structure). Resonance wavelengths read off Fig. 3 (about 1501.5 / 1505 / 1504 nm, +/-2 nm,
  wavelength_inferred).
- N = 5, NTI = 4, NTO = 1-4 (4 rows, Table 1): measured Q and T plus 2D-FDTD simulated Q and T on the same rows.
  NTO = 3 is the Fig. 4 device (c = 425 nm): Q about 147,000 at 1479.705 nm, FWHM about 0.01 nm, T 34 %; simulated
  177,000 at 1483.54 nm, T 48 %; full taper-hole design in notes. NTO = 1 / 2 / 4: cavity length and resonance
  wavelength not stated -> 1450-1580 nm laser range with wavelength_inferred.
Geometry on every row: wire width, Si thickness, buffer, periodic hole diameter 182 nm, period 350 nm, N.
Judgment calls: abstract "up to approximately 149,000" vs about 147,000 in text, Fig. 4, caption, Table 1 and
conclusions: 147,000 entered (repeated reading), conflict in notes. Unqualified Q stored as q_loaded (in-line cavity).
Not entered: mode volume about 0.02 cubic wavelengths (lambda^3, not (lambda/n)^3; no conversion) and Purcell
factor > 10,000; the ~18,700 Q / 85 % transmission of the authors' earlier paper (ref. 18, cited).
Fab / facility: none stated (passive fabrication, no org named; all authors at the University of Glasgow; no facility
named). No missing orgs.

## Summary of registry gaps

| value | locator | proposal |
|---|---|---|
| 0.51 GHz loaded ring linewidth of a ring modulator | lit:yu2022c p.3 | allow `linewidth_mhz` for `modulator` |
| about 18.43 GHz ring FSR of a ring modulator | lit:yu2022c p.4 | allow `fsr_ghz` for `modulator` |
