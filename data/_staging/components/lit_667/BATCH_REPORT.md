# lit_667 batch report

Distilled 2026-12-19. Papers: lit:sodagar2014, lit:wood2011, lit:sun2008a, lit:fukuda2008a. All four cached texts match their
source rows (page-1 titles checked; no garbled text layer, no correction / erratum). Totals: 17 components, 181 metrics,
0 attributes (no modulators). Validation: `merge_component_staging.py data/_staging/components/lit_667 --dry-run` ->
+17 components, +181 metrics, 0 errors, no warnings on this batch's rows. Helper script: scratchpad `lit_667/build.py`.
Values were checked against the page renders for the figure-based items (sodagar2014 p.7 / p.9, wood2011 p.8, sun2008a p.3 /
p.7 Table 1, fukuda2008a p.6 / p.7).

## sodagar2014 (Opt. Express 2014, Si/SiO2/SiN interlayer grating couplers with metal mirrors) - 3 components / 33 metrics

- `cmp_lit_sodagar2014_igc_single_mirror` (waveguide_platform.transition, si_sin_multilayer, fabricated, 18 metrics): measured
  2.03 dB / ~63 % at 1470 nm TE (derived: the paper's own arithmetic, structure -23.10 dB minus half of each reference waveguide
  -27.78 / -14.77 dB; method reference_structure), 3-dB bandwidth >= 40 nm (sweep 1460-1530 nm, lower edge outside the sweep);
  simulated 64 % / 1.9 dB at 1550 nm, 50 nm 3-dB bandwidth, ~3 dB worst misalignment penalty within +/-0.5 um; geometry (Si 250 nm,
  SiN 400 nm, buffer gap 1600 nm, BOX 3 um, cladding 2.25 um, etch 90 / 400 nm, access widths 500 / 1300 nm, 100 um tapers).
- `cmp_lit_sodagar2014_igc_double_mirror_design` (design, 11 metrics): simulated 89 % / 0.5 dB, 40 nm, ~3 dB misalignment
  penalty; stack geometry.
- `cmp_lit_sodagar2014_sin_ring_r35` (resonator.ring, sin, 5 metrics): loaded Q ~150k (measured, Lorentzian fit), outer radius
  35 um, width 2 um, gap 500 nm, SiN 400 nm.
- Fab `org_georgia_institute_of_technology`: first-person "In our fabrication process, we start with" (p.8), all authors at
  Georgia Tech. No facility named. SOI wafer supplier SOITECH (as printed) in notes.
- Not entered: Si 7 um microdisk (polarization check only, no metric); reference-waveguide fiber-to-fiber transmissions (include
  both facets, no per-facet split); +/-5 % (+/-0.1 um) cladding / buffer thickness tolerance (simulated; no thickness-tolerance
  parameter); 12 um grating width (grating_width_um not allowed on waveguide_platform); GA groove / bar tables (Tables 1-2);
  intro values of other works (refs. 6, 8-14; rule 3).
- Judgment calls: (1) p.3 assigns the 40 / 50 nm simulated bandwidths to single / double mirror in reverse; p.6, p.11 and
  Fig. 3(a) give single 50 nm, double 40 nm, followed (noted). (2) Fig. 1 caption gives 18 / 24 grooves for Si / SiN, text and
  Table 2 give 24 / 18; text followed (noted). (3) Ring resonance wavelength: text 1467.5 nm vs Fig. 6 inset axis ~1477.53 nm;
  entered as band s_band with both in notes. (4) 2.03 dB basis derived (explicit arithmetic printed) rather than measured.

## wood2011 (Opt. Express 2012, compact cantilever couplers to 450 x 250 nm Si strip) - 2 components / 23 metrics

- `cmp_lit_wood2011_cantilever_coupler` (fiber_chip_coupler.edge, soi, 18 metrics): 0.48 dB TE / 0.39 dB TM per connection at
  1550 nm (loopback_half, cutback y-intercept, derived: half of the printed 0.956 / 0.789 dB per pair); C-band means 0.62 TE /
  0.50 TM (measured, method unspecified: how the Fig. 11 spectrum was split per connection is not stated); < 1 dB 1477-1580 nm
  both polarizations; TE-TM difference < 0.75 dB and mean 0.18 dB as pdl_db (band from the Fig. 11 axis, inferred); simulated
  0.29 TE / 0.37 TM at 1550 nm and < 0.5 dB 1460-1580 nm (per_coupler); geometry (tip 60 nm, width 450 nm, Si 250 nm, taper
  6.5 um, cantilever 7.5 um long and 2 um wide as overlay_width_um, BOX 1 um, PECVD cladding ~1.1 um).
- `cmp_lit_wood2011_si_strip_450x250` (waveguide_platform.straight, soi_strip, 5 metrics): 9.5 dB/cm TE, 11 dB/cm TM (cutback
  slope; the three longest lines include four 30 um bends, noted), geometry, 30 um bend radius.
- Fab empty: fabrication section passive, no org named (all authors at The Ohio State University). No facility (NSF grant only).
- Not entered: taper-profile simulation comparison (up to 2 dB per connection, Fig. 5), cantilever-width sweep (Fig. 4), the
  12 x 45 um2 pit and the projected 12 x 27.5 um2 footprint, tapered-fiber tip diameter ~1.5 um (not an MFD; in condition),
  polarization-controller 17 dB rejection (setup), intro values of other works.
- Judgment call: TE-TM loss difference entered as pdl_db (aalto2006 precedent: "TE and TM excess loss compared").

## sun2008a (Opt. Express 2008, c-Si / a-Si inverse-taper vertical couplers) - 9 components / 101 metrics

- Nine `waveguide_platform.transition` rows `cmp_lit_sun2008a_vc_l{30,45,60}_wt{200,250,300}` (one per Table 1 design: coupler
  length and tip width differ), platform `other` (crystalline Si + a-Si:H; chiles2017 / kang2014 a-Si precedents), test
  structures. Each: measured transition_loss_db at 1550 nm TE from Table 1 (0.20-0.45 dB, uncertainty in notes; method cutback =
  cascaded-coupler "paper clip"-like method; includes waveguide transmission along the tapers) and 10 geometry rows (taper
  length L, tip widths upper / lower, widths 500 / 500 nm, c-Si 200 nm, a-Si 200 nm, interlayer gap 200 nm, BOX 3 um, top
  cladding 3 um). The L60 / wt200 row also carries the simulated < 0.14 dB and > 96 % (EME, a-Si index 3.3-3.7).
- Fab empty: passive "were fabricated on 6 inch SOI substrates" (p.6); authors at MIT and BAE Systems; process flow cited to
  ref. 9. Fab org not inferable without a statement. No process_name printed (only "the CMOS process flow that was used").
- Not entered: Table 1 "simulated alpha(T)" waveguide transmission losses (a calculated loss contribution, not the coupler loss;
  values in each row's notes); sidewall scattering 5.5 dB/cm TE for 500 x 200 nm SOI and a-Si (scattering-only component, no
  parameter, and the sentence ends with the authors' ref. [8]); a-Si bulk absorption 5.4 dB/cm (cited to ref. [8], rule 3);
  Fig. 4 > 99.5 % for L > 60 um with zero tip (design sweep, not a fabricated design); GeSi photodetector broadband
  responsivity (Fig. 6 reproduced from refs. 9, 16; D259); a-Si index 3.6 (in notes; how it was obtained is not stated).
- Judgment calls: (1) "paper clip" cascade method mapped to `cutback`; (2) taper_length_um = coupler length L (Fig. 1(c) shows
  both tapers spanning L); lower tip width = upper tip width from the stated central symmetry.

## fukuda2008a (Opt. Express 2008, off-axis double-core Si / SiOxNy polarization rotator) - 3 components / 24 metrics

- `cmp_lit_fukuda2008a_rotator_35um` (polarization.psr per D404, platform other, 9 metrics): PER ~11 dB at 1550-1560 nm (derived:
  the authors estimate it from the measured 72-degree rotation angle, formula not printed), excess loss ~1 dB vs the Si wire
  reference (measured, reference_structure; wavelength span inferred from the Fig. 6 axis), polarization conversion 90.5 %
  (derived, sin^2(72 deg), the paper's own sin^2 relation, normalized to total output), geometry (35 um, Si core 200 x 200 nm,
  10 um tapers, BOX 3 um, SiOxNy n 1.60).
- `cmp_lit_fukuda2008a_rotator_50um` (4 metrics): PER 9 dB at 1590-1600 nm (derived as above), geometry.
- `cmp_lit_fukuda2008a_rotator_48um_design` (design, 11 metrics): simulated PER > 30 dB, > 20 dB over 1530-1580 nm, > 10 dB over
  S + C + L bands (one row, band unspecified), excess loss 1.3 dB, eigenmode effective indices 1.542 / 1.525 at 1552.52 nm,
  geometry.
- Fab `org_ntt` (alias "NTT Microsystem Integration Laboratories" exists): first-person "We fabricated rotators with various
  offsets" (p.7), all authors at that lab. No facility.
- Not entered: cutback propagation loss 2.2 dB/cm TE / 1.7 dB/cm TM (p.5): the sentence follows both the Si wire and the SiOxNy
  core fabrication and does not name the waveguide (D159; in component notes); rotation angles of the other lengths and the
  60 um over-rotation (figure only, Fig. 8); core-offset fabrication tolerance ~30 nm (Fig. 9: a polarization-diversity insertion
  loss estimated from the rotation angle, not a rotator measurement); "bandwidth over 100 nm" (no criterion); the ~50 %
  rotation efficiency of the tapers (author's interpretation); intro values (6.6 ps DGD example, > 100 GHz ring PD-lambda
  example; calculations of generic waveguides, not this device).
- Judgment calls: (1) platform other (mode in the Si core and the SiOxNy second core together; fukuda2005 SSC used sion, the
  fukuda2006 Si-wire PBS used soi); coordinator may prefer soi. (2) PER basis derived (estimated from own measured angle with an
  unprinted formula); author_estimate would be the stricter reading. (3) The 90.5 % conversion row is a derived value not printed
  by the paper; delete if the coordinator prefers printed values only.

## Missing fab / facility orgs

None: all named fab orgs exist in the registry (`org_georgia_institute_of_technology`, `org_ntt`).

## Registry gaps

- `rotation_angle_deg` (polarization): measured polarization rotation angle of a rotator; skipped value fukuda2008a 72 degrees
  (35 um, 1550-1560 nm, p.7 Sec. 3.3 / Fig. 8). Proposed definition: "rotation of the polarization plane produced by the
  device for a linearly polarized input, degrees (90 = full TE-TM conversion), method (Poincare sphere, ...) in condition".
- Thickness tolerance on waveguide_platform: sodagar2014 +/-0.1 um (+/-5 %) cladding and buffer thickness window for efficient
  coupling (simulated, p.7 Fig. 4). Candidate: widen `width_tolerance_nm` to vertical layers, or `thickness_tolerance_nm`.
- `grating_width_um` on waveguide_platform (interlayer grating couplers): sodagar2014 12 um (p.9).
- Scattering-only waveguide loss: sun2008a 5.5 dB/cm sidewall scattering (p.7); low priority (attribution ambiguous with ref. [8]).
