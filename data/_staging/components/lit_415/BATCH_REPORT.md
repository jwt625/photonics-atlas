# lit_415 batch report

Distilled 2026-12-02. Papers: lit:lin2024a, lit:lu2012, lit:labroille2014, lit:lee2008.
Totals: 25 components, 37 metric rows. `merge_component_staging.py data/_staging/components/lit_415 --dry-run`:
0 errors (the 3 warnings it prints are for rows of earlier batches, not this one).
Every cached text matches its source row (page-1 title checked). No paper has `garbled_text_layer`; figure values
and table layouts were checked on the page renders (lee2008 p.2, labroille2014 p.7-8, lu2012 p.4-5, p.7, p.11) and a
6x vector render of lin2024a Fig. 2(g).

## lit:lin2024a (Nature Communications 2024, arXiv v3 text)

1 component, 2 metrics: `cmp_lit_lin2024a_dfb_bh_laser_1307` (laser.dfb, platform inp, fab
org_national_research_council_canada).

- center_wavelength_nm 1307.22 (measured, p.6).
- output_power_mw about 2.1 (extracted_from_figure, Fig. 2(g) end point about 2.15 mW at about 139 mA, +/- 0.05 mW),
  ref_plane on_chip: the plotted power is "the light coupled into the TFLN chip from the laser", so it includes the
  photonic-wire-bond loss.

Not entered:
- TFLN Mach-Zehnder modulator values: Vpi 2.4 V, EO 3-dB bandwidth > 67 GHz (Methods p.13) vs > 60 GHz (p.6,
  Fig. 2(h)), ER > 20 dB, 1 cm capacitively loaded traveling-wave electrodes, 360 nm x-cut TFLN on quartz. These are
  EO-atlas candidates (rule 2).
- Photonic wire bonds (laser-TFLN, TFLN-fiber array), flip-chip PDs and the grating couplers under them: no values in
  the main text. The PWB and laser details are in Supplementary Notes 1-2, which are not in the cached file.
- System values: 120 GOPS, 60 GHz weight update, dot-product error std 0.03 (6.04 bits), 91.8 % MNIST accuracy, and
  the 491 TOPS / 6.5 fJ/OP projection. No component parameter.
- Cited values: 0.02 dB per crossing (ref. [50]); 64-channel WDM and 90-line comb (refs. [30], [53]). Rule 3.
- Laser threshold: soft knee on Fig. 2(g), threshold not stated. Forward voltage about 1.6 V at the top current: no
  reason to enter a single figure point.

Fab / facility: the laser fab follows the Author contributions (p.21): M.R., G.P., J.S., P.B. and W.J. "designed and
fabricated" the DFB-BH lasers; they print the NRC Ottawa affiliation. Caveat: J.S. could be Jens Schmid (NRC) or
Jingxiang Song (UBC), but the other four initials are NRC-only. The TFLN chip was fabricated by Y.Z. and W.K. (Sun
Yat-sen University), but it has no row with a value. The acknowledgment lists the SiEPICfab consortium among
L.C.'s funders. Not entered as a facility: it is a grant / program acknowledgement (Contract v4). Wafer supplier
"NanoLN" is a note only. No missing orgs.

## lit:lu2012 (Optics Express 2012)

21 components, 21 metrics, all `row_kind: design`, platform empty (no materials stated, D422):
- 6 `mode_converter.converter`: Fig. 3 and Figs. 7-12.
- 15 `waveguide_platform.transition`: Fig. 2, Figs. 4-6, Figs. 13-16 and the Figs. 17-22 selectors.

Each design has one `coupling_efficiency_pct` row (simulated, scope per_component, band unspecified, polarization te
for the paper's 2D TE / Hz case), taken from the figure caption:
- Fig. 2: 99.8 %
- Fig. 3: 98.0 %
- Figs. 4-6: 98.9 / 97.5 / 99.1 %
- Figs. 7-12: 99.3 / 98.3 / 90.6 / 96.8 / 86.3 / 80.1 %
- Figs. 13-16: 96.9 / 99.0 / 96.7 / 99.7 %
- Figs. 17-22: 94.0 / 97.3 / 98.5 / 97.7 / 95.6 / 87.5 %

Not entered:
- Footprints: 1.55 / 4.38 square vacuum wavelengths and 36 x 76 grid points. These are in component notes; there is
  no parameter for lambda^2 units.
- The 37 nm x 37 nm smallest feature (p.4). It rests on an assumed 1550 nm wavelength and is a grid point, not a
  design feature.
- The abstract / conclusion "~98 %" and "1.5-4 square vacuum wavelengths" summaries.
- The "~70 %" of previous designs, cited from refs. [8, 9].

Fab / facility: none (simulation only). The Appendix A wording "couplers are fabricated" describes simulated
designs. No missing orgs.

## lit:labroille2014 (Optics Express 2014)

2 components, 9 metrics (mode_converter.mdm_mux, platform other, fab empty).

- `cmp_lit_labroille2014_mplc_silica_plate_3mode_mux`: the MPLC with the gold-coated lithographic silica phase plate,
  3 SMF to LP01 / LP21a / LP21b.
  - Total coupling loss into the FMF (insertion_loss_db, fiber_to_fiber, measured): 3.08 / 4.03 / 4.10 dB (Table 2).
  - Maximal crosstalk with the other target modes: > 22 dB (p.7, 0.59 %).
  - n_inputs 3.
  - Wavelength 1550 nm is inferred: Table 2 prints no wavelength, Fig. 5 normalizes to "the performance at 1550 nm"
    and the gold coating is made reflective at 1550 nm.
- `cmp_lit_labroille2014_mplc_mux_fmf_demux_link`: SLM-MPLC MUX + 5 m FMF + silica-plate MPLC DEMUX system (p.8).
  - Transmission 6.9 dB (LP01) and 8.9 dB (LP21) as fiber_to_fiber insertion loss.
  - Crosstalk >= 20 dB (unwanted outputs over the desired output, maximum).
  - C band inferred.

Not entered:
- SLM-only MPLC data:
  - Table 1 fidelities 76-93 % and maximum crosstalk -25 to -37 dB (all below -24 dB).
  - 82 % average FMF coupling (p.6).
  - SLM reflectivity 92.5 %.
  - Reason: a bench-top assembly around a purchased LCoS SLM, with fields measured on a camera in free space
    (fontaine2019 / D642 analogue).
- Table 2 loss-breakdown sub-terms (before cavity, in cavity, free-space conversion, FMF coupling) and the "intrinsic
  loss" maxima of 0.43 / 0.88 dB (< 1.2 dB in the conclusion). They are sub-terms of the entered totals; they are
  listed in the component notes.
- Conversion fidelities 94 % / 84 %: no parameter.
- Whole-device "about 50 % = -3 dB" transmission (p.7): the reference plane and its relation to the Table 2 totals
  are unclear.
- Coating reflectivities 96 % / 99 % and cavity transmission 60 %. These are intermediate terms.
- Coating PDL "on the order of -0.5 dB": registry gap (see below).
- Fig. 5 C-band behaviour: coupling-loss deviation from the 1550 nm value below 6 % over 1530-1565 nm (8 wavelengths,
  5 nm steps), maximum-crosstalk variation 1 dB. No parameter for a relative deviation.
- Abstract / conclusion summaries "< 4.1 dB" and "> 23 dB" across the C band. They conflict with the body: LP21b is
  4.10 dB at 1550 nm, Fig. 5 shows up to about 6 % deviation, and the body maximum crosstalk is 0.59 % = -22 dB.
- Projected -2.4 dB with dielectric coatings (projection). Up to 6 modes "with minor changes" (claim).
- Phase-plate geometry (128 levels x 10 nm, 10 um resolution) and 7 reflections: in core_material / notes.

Fab / facility: "The phase plate is obtained by iterative photolithography" (p.7) is passive and names no org. The
abstract's "We designed and built" is shared by authors at CAILabs, Alcatel-Lucent Bell Labs and Laboratoire Kastler
Brossel, so fab stays empty (D80b). No acknowledgments section. The SLM vendor (Boulder Nonlinear Systems) is setup
hardware, named in core_material only. No missing orgs entered; if the auditor reads "We designed and built" as a fab
statement, org_cailabs exists in the registry.

## lit:lee2008 (IEEE PTL 2008)

1 component, 6 metrics: `cmp_lit_lee2008_si_wire_520x220_5cm` (waveguide_platform.straight, soi_strip, fab
org_ibm_watson from "fabricated using the CMOS production line at the IBM T. J. Watson Research Center", p.2).

- prop_loss_db_per_cm about 3 (author_estimate, origin not stated, C band inferred; aflatouni2015 precedent).
- power_handling_dbm > 7 at 1550 nm (measured): power-penalty criterion, 0.5 dB at > 7 dBm peak vs 0.6 dB at about
  -6 dBm, Fig. 4.
- width 520 nm, height 220 nm, length 5 cm, bend radius 6.5 um (design_target).

Not entered:
- Inverse-taper coupler "< 1 dB per facet": cited to ref. [10] (McNab, Moll, Vlasov 2003; Vlasov is a co-author),
  so rule 3 / D408. No coupler row.
- BER power penalties (0.6 / 1.5 / 1.1 / 3.3 dB), the 1.28 Tb/s aggregate and the "13 dB dynamic range": system /
  link values with no component parameter (in component notes).
- Dispersion / nonlinear parameters: "similar to previous work" [11]-[13], cited.
- process_name: "CMOS production line" names no node or flow (Contract v7).

No missing orgs.

## Judgment calls for the auditor

1. labroille2014 scope: the silica-plate MPLC is a free-space multipass-cavity device with fiber I/O built on a
   lithographic phase plate. It is ruled in as `mode_converter.mdm_mux`, platform other (D424 analogue). The
   SLM-based MPLC alone is ruled out (D642 analogue). The MUX / FMF / DEMUX link row mixes the two (SLM MUX). Keep
   the link row or delete it?
2. labroille2014 Table 2 wavelength 1550 nm entered as inferred; the Fresnel wording of the Table 2 caption is quoted
   in notes. The abstract / conclusion C-band summary values were left out as conflicting with the body (D417 would
   allow keeping them with conflict notes).
3. lee2008 width / height `design_target`: the text cites the Fig. 1(c) SEM next to the numbers but does not say
   they were measured.
4. lee2008 power_handling_dbm from a BER power-penalty criterion (not optical damage); the criterion is in condition.
5. lu2012 classes: inter-waveguide couplers (incl. Fig. 13 with a mode-order change, and the Figs. 17-22 five-branch
   selectors) are `waveguide_platform.transition`; same-waveguide mode-order converters are
   `mode_converter.converter`. All 21 designs have continuous (non-binary) permittivity in a scale-free 2D model.
6. lin2024a output power is laser + PWB at the TFLN-chip plane, entered on the laser row with ref_plane on_chip.

## Registry gaps

- pdl_db for `mode_converter` (labroille2014 p.7-8: coating PDL "on the order of -0.5 dB" on the MPLC). Proposed:
  allow pdl_db for mode_converter (polarization-dependent loss of a mode MUX / converter, positive dB).
- Wavelength-dependent loss / relative deviation for `mode_converter` (labroille2014 Fig. 5: < 6 % coupling-loss
  deviation over 1530-1565 nm). Proposed: allow wdl_db for mode_converter. The source prints a linear fraction, so a
  dB value would need the deviation definition, which is not printed.
- Footprint in square vacuum wavelengths for scale-free designs (lu2012: 1.55 / 4.38 lambda^2). Proposed:
  `footprint_lambda2` (unit lambda^2, geometry, all classes). Low priority.
