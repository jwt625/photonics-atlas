# lit_416 batch report

Distilled 2026-12-02. Papers: lit:jiang2015, lit:xue2016, lit:rabiei2013, lit:griffith2012, lit:thomson2010a.
Totals: 15 components, 153 metric rows. `merge_component_staging.py data/_staging/components/lit_416 --dry-run`:
0 errors (the 3 warnings it prints belong to rows of earlier batches).
Every cached text matches its source row (page-1 title checked). No `garbled_text_layer`; thomson2010a prints its
symbols as glyph images, so its design values were read on the page render (p.2). Figure values come from the
embedded figure images with pixel calibration on the axis frame (thomson2010a Fig. 4 / 5 / 6), or from the page
renders (jiang2015 Fig. 3, griffith2012 Fig. 4(b), rabiei2013 Fig. 2 / 3).

## lit:jiang2015 (Optics Express 2015, Si microdisk photon-pair source)

1 component, 11 metrics: `cmp_lit_jiang2015_si_microdisk_r4p9` (resonator.disk, soi).

- q_intrinsic 3.47e5 at 1497.2 nm (P2) and 4.94e5 at 1564.9 nm (P1), `author_estimate` (D403: doublet fit, coupling
  regime not determined from the data).
- fsr_ghz 2422.5 (P2) / 2315.8 (P1), `derived` from the printed THz values; design FSR close to 20 nm
  (`author_estimate`).
- linewidth_mhz 1590 / 2800 (loaded, P2^I pair at 1497.2 / 1534.3 nm), `derived` GHz -> MHz.
- photon_lifetime_ns 0.065 / 0.171 (strong / weak taper coupling, signal-idler average), `author_estimate`
  (method not stated).
- radius 4.9 um, thickness 260 nm (`design_target`).
- Not entered: spectral brightness, CAR, pair fluxes, coincidence widths (no registry parameter, D250 / D812);
  simulated GVD curves (no printed values); setup parts (CWDM, filters, SPDs, tapered fiber; rule 13).
- Orgs: fab empty (passive process text); facility `org_cornell_nanoscale_facility` (p.21 Acknowledgments).

## lit:xue2016 (Optics Express 2016, thermal tuning of a SiN Kerr comb)

3 components, 21 metrics (D396: one ring, three classes):
`cmp_lit_xue2016_sin_ring_r100` (resonator.ring, 12), `cmp_lit_xue2016_au_microheater` (phase_shifter.thermo_optic, 6),
`cmp_lit_xue2016_kerr_comb` (laser.comb, 3).

- Ring: Q_L 7.7e5 (C band inferred), FSR ~1.85 nm (`author_estimate`, "corresponding to" the radius),
  thermal drift ~21.1 pm/K TE (measured, uniform chip heating) and 18.7 pm/K TM (`derived` from Table 1
  -2.330 GHz/C), simulated n_g 2.059 / 2.076 and n_eff 1.774 / 1.706 (Table 1), R 100 um, 2 um x 550 nm, 3.5 um
  upper cladding.
- Heater: ~291 ohm, 0.82 pm/mW (`derived` from 0.82 nm/W), thermal time constants 30.9 us (fast, alpha 0.91) and
  710 us (`derived` from 0.71 ms), Au 300 nm, 3.5 um heater-to-ring spacing.
- Comb: f_rep 231.185582 GHz (EO down-conversion) and 231.185603 GHz (comb-assisted spectroscopy), pump 1549.3 nm;
  tuning range 1.40 nm `derived` from the printed 175 GHz.
- Not entered: f_rep thermal coefficient -3.57 MHz/C, 1.36 MHz/GHz, -253 MHz total; f_ceo 362.07 MHz/C,
  -137.67 MHz/GHz, ~25 GHz total; simulated -3.15 MHz/C (no parameter); material thermo-optic coefficients
  (SiN 2.96e-5 /C, SiO2 0.61e-5 /C) and dn_g/dT 2.81e-5 /C (material values, no parameter); Fig. 2 spectra
  (replotted from ref. [17], D259a).
- Orgs: fab / facility empty (passive "is fabricated", grants only; Birck only as affiliation).

## lit:rabiei2013 (Optics Express 2013, Ta2O5-loaded LN on Si)

2 components, 8 metrics: `cmp_lit_rabiei2013_ta2o5_ln_ring_r150` (resonator.ring, 7),
`cmp_lit_rabiei2013_ta2o5_ln_waveguide` (waveguide_platform.straight, 1).

- Ring (R 150 um, TE, around 1550 nm): Q_L 4.5e4 measured; unloaded Q ~7.2e4, unloaded finesse 50 and 5 dB/cm
  extracted loss `author_estimate` (D403, fit model of ref. [30]); loaded linewidth 2700 MHz (`derived` from
  2.7 GHz); LN ~400 nm (`extracted_from_figure`, Fig. 2(b) / 3(d) labels).
- Waveguide row: Ta2O5 refractive index 2.1-2.2 (ellipsometry, 1550 nm range, measured).
- Not entered: MZM Vpi 6.8 V (6 mm), VpiL ~4 V cm, ER ~20 dB, simulated VpiL 4.1 / 1.5 V cm, r33 ~31 pm/V, 7 um
  electrode gap (rule 2: EO atlas; this paper is not in the EO atlas, listed as a candidate); bottom SiO2
  thickness (Fig. 2(b) 1600 nm vs Fig. 3(d) ~2000 nm conflict); Sec. 3 simulated bend radii ~100 / 50 um (a
  different design from the fabricated one).
- Orgs: fab empty ("we have recently developed" / passive process text, D80b); no facility (ONR grant only).

## lit:griffith2012 (Optics Express 2012, etchless Si racetrack)

1 component, 14 metrics: `cmp_lit_griffith2012_etchless_si_racetrack_r50` (resonator.ring, soi).

- Q_i 760,000 at 1533.063 nm TM, `author_estimate` (D403: critical coupling is a design target, not shown from the
  data); loaded width 3 pm (Fig. 4(b) label, measured); notch ~8.4 dB (`extracted_from_figure`); 0.9 dB/cm
  `author_estimate` (from Q_i, FSR not printed); simulated n_eff 3.0 TE / 2.9 TM and power coupling ~0.5 % TM /
  5 % TE; geometry: bend radius 50 um, 5 um coupling length, 300 nm mask gap, 140 nm residual slab (SEM), BOX 3 um,
  2 um PECVD cladding.
- Not entered: 1 um Si3N4 mask width and 500 nm starting SOI thickness (the oxidized core is narrower / thinner,
  final dimensions not printed); Si nanotaper couplers (no performance, geometry only); other Fig. 4(a)
  extinctions.
- Orgs: fab `org_cornell_university` (first-person "We fabricated", all authors at Cornell); facility
  `org_cornell_nanoscale_facility`.

## lit:thomson2010a (IEEE PTL 2010, tapered-port SOI MMI)

8 components, 99 metrics: `cmp_lit_thomson2010a_mmi_pw400` ... `_pw1100` (splitter.mmi, soi_strip,
test_structure true), one row per port-width design (D32).

- Per row: measured excess loss as a three-sample range from Fig. 5 (per_component, reference_structure, 1550 nm;
  the three sample reads in notes), simulated excess loss from Fig. 4, MZI static extinction from Fig. 6 on the
  400 / 600 / 800 / 1000 nm rows (32.6 / 31.6 / 32.6 / 31.9 dB), port width, MMI 6 x 32 um, 10 um tapers (not on
  the untapered 400 nm row), w 400 nm, H 220 nm, BOX 2 um, output separation 3.14 um, 1 input / 2 outputs.
- Measured ranges (dB): 400: 1.63-2.58; 500: 2.53-4.90; 600: 4.14-5.50; 700: 2.90-3.90; 800: 2.46-2.91;
  900: 1.85-2.02; 1000: 0.95-1.34; 1100: 0.53-1.10.
- Not entered separately: printed summaries ("below 1 dB/MMI", "> 32 dB" ER, simulated "< 1 dB for Pw > 900 nm")
  are covered by the figure reads; "> 32 dB" conflicts with the 31.6 / 31.9 dB reads (D417, note).
- Orgs: fab empty (passive "Device samples were fabricated on a 200-mm SOI wafer"; a CEA-LETI co-author is
  not a fabrication statement, D80b); no facility.

## Judgment calls for the auditor

1. xue2016 is the same ring, heater and comb as the authors' xue2015 (ref. [17], merged `cmp_lit_xue2015_ring_a_*`):
   Q 7.7e5, 291 ohm and 0.82 nm/W repeat xue2015 but are printed here without a reference, so kept (D408 / D896).
   The 175 GHz tuning range is borderline: p.3 credits "75 % of the FSR" tuning to ref. [17], while p.10 and the
   abstract present 175 GHz as this paper's Fig. 5 measurement; kept and flagged in the row notes.
2. rabiei2013 platform `lnoi_loaded_oxide`: the EO-atlas definition says "low-index oxide rib", but Ta2O5 is
   index-matched to LN (n 2.1-2.2). Alternative: `other`.
3. rabiei2013 waveguide_platform.straight row exists only to hold the measured Ta2O5 index (refractive_index is not
   allowed on resonator rows); delete it if a material-index-only row is not wanted.
4. D403 applied to all four printed intrinsic Qs (jiang2015 x2, rabiei2013, griffith2012); griffith2012's
   "critical coupling" is a design statement, and its 3 pm / 0.145 notch would give about 0.74e6 only for an
   under-coupled reading (arithmetic not entered).
5. jiang2015 polarization `tm` from the Fig. 1(b) labels of the P0-P3 families (simulated TM-like modes), which
   the measured Fig. 3 families share; photon lifetimes 65 / 171 ps `author_estimate` because the method is not
   stated (they do not follow simply from the printed 1.59 / 2.80 GHz widths).
6. thomson2010a "MMI loss" entered as `excess_loss_db` (values 0.5-5.5 dB relative to a reference waveguide, so
   below the 3 dB split); whether both outputs were summed is not stated. One row per port width (8 designs) with
   the three samples as a range.
7. griffith2012 width / thickness deliberately left out (mask width and pre-oxidation SOI layer are not the core
   dimensions).

## Missing fab / facility orgs

None: every org named in a fabrication or facility statement is in the registry (Cornell NanoScale Facility,
Cornell University).

## Registry gaps (skipped values, proposed definitions)

- Photon-pair source metrics (already deferred, D250 / D812): jiang2015 spectral brightness 6.24e7
  pair/s/mW2/GHz (p.8), CAR 1386 +/- 278 (p.8). Proposed: `pair_spectral_brightness` (pairs/s/mW2/GHz,
  frequency_converter / resonator) and `car` (1).
- Comb repetition-rate and offset tuning coefficients: xue2016 df_rep/dT -3.57 MHz/C, df_ceo/dT 362.07 MHz/C
  (p.7). Proposed: `rep_rate_tuning_mhz_per_k` (laser), signed, actuator in condition.
- Material thermo-optic coefficient: xue2016 SiN 2.96e-5 /C, SiO2 0.61e-5 /C (p.10-11, computed from own
  measurements). Proposed: `thermo_optic_coefficient_per_k` (waveguide_platform, resonator), material and method
  in condition.
- refractive_index on resonator rows (rabiei2013 Ta2O5 2.1-2.2, p.6), worked around with a platform row.

## EO-atlas candidate (rule 2)

rabiei2013 Ta2O5-loaded Y-cut LN MZM: Vpi 6.8 V, 6 mm push-pull electrodes, 7 um gap, VpiL ~4 V cm, ER ~20 dB
(p.8, Fig. 5(b)), simulated VpiL ~4.1 V cm (r33 ~31 pm/V extracted) and 1.5 V cm design (p.7-8).
