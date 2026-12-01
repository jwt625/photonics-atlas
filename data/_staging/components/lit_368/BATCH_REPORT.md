# Batch lit_368 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7). Papers: lit:lipson2005, lit:carroll2014,
lit:park2013, lit:vermeulen2012a. Page-1 titles match the source rows. Validation:
`merge_component_staging.py data/_staging/components/lit_368 --dry-run` -> +16 components, +96 metrics, 0 errors.

| paper | components | metric rows | row kind |
|---|---|---|---|
| lipson2005 | 0 | 0 | review, nothing first-reported |
| carroll2014 | 4 | 36 | design (FDTD) |
| park2013 | 6 | 33 | fabricated |
| vermeulen2012a | 6 | 27 | design (3D FDTD) |

## lipson2005 (JLT 2005 invited review, single author)

No rows. Every quantitative device value is attributed to a reference: channel-waveguide losses 3.6 / 0.8 dB/cm [11] /
[45], bend < 1 % per 90 deg [41], ring R 0.9 um with < 0.5 dB round-trip bend loss [11], Bragg grating 0.12 nm channel
spacing [16], 400 x 48 um 1x8 MMI [12], rib-waveguide 0.17 dB per facet [43], nanotaper 0.5 dB simulated [13], polymer
inverse taper 0.8 dB [14], ring modulation 94 % in 500 ps / 0.36 nm shift [48], Xu ring modulator [20], Raman laser
values [27] / [84] (rule 3).

Not entered, own-text items:
- Fig. 24 (p.14), "measured" Raman gain / net gain / free-carrier absorption vs peak pump power (net gain about 1.1 dB at
  about 4.7 W, read off the plot): the waveguide is not identified (no dimensions, length, wavelength, pump format) and
  the figure sits in the paragraph citing [24], [26]; sample identity ambiguous (D159) and possibly reproduced from the
  author's earlier work (D259); not entered. Auditor may rule otherwise.
- MOS ring modulator estimate (p.11: 20 um diameter, Q about 1000, 20 % modulation depth at 5 V gate, RC about 5e-15 s/um):
  modulator, EO atlas domain (rule 2), and attributed to [69].
- 1x8 MMI BPM simulation 10 x 50 um (p.7, Fig. 8): geometry only, no performance value (rule 9).
- Edge-coupling estimate "coupling efficiency approximately 0.01" for a 10 um MFD fiber on a channel waveguide (p.12,
  Eq. 10): generic calculation with no waveguide dimensions, not a component design.
- Scattering example "sigma = 5 nm -> about 10 dB/cm" (p.5): generic model illustration.

Fab / facility: none (no device made in this paper). No missing orgs.

## carroll2014 (Opt. Express 2014, FDTD design study, open access)

Components (all `row_kind design`, `fiber_chip_coupler.grating`, platform soi):
- `pdc_s400`: 2D polarization-diversity coupler, S 400 nm, no reflector: IL 1.9 dB / CE 65 %, 1-dB BW 38 nm, PDL 0.3 dB;
  Table 1 geometry (S, E, hole diameter from R, pitch, BOX), fiber angle 10 deg.
- `pdc_s160_br`: PDC with bottom reflector, S 160 nm: IL 0.95 dB / CE 80 %, 1-dB BW 42 nm, PDL 0.3 dB at the sweet spot and
  1.1 dB at +/-2 um orthogonal offset, 1-dB alignment tolerance on-axis 1.8 um and off-axis 1.95 um (printed 3.6 / 3.9 um
  full widths, halved), exclusion between the two arms about 19 dB (crosstalk_db), geometry.
- `1dgc_s420`: best uniform 1D GC of the 2D-FDTD sweep, IL 1.4 dB / CE 73 %, S 420, E 252, BOX 1.9 um, duty cycle 0.7.
- `1dgc_s170_br`: best uniform 1D GC with reflector, IL 0.6 dB / CE 87 %, S 170, E 51, DC 0.5, P 694 nm.

Not entered:
- Table 1 row 1 (S 220 nm, -3.2 dB / 48 %) is the authors' earlier design, ref. [16] (D259); Fig. 2(a) PDC-a / PDC-b are
  refs. [4] / [16].
- S 220 nm optimized PDC "53 % vs 50 %" gap statement (p.7): Fig. 3(a) red box of this work vs Table 1's ref. [16] design
  (48 %) is ambiguous (same design or a re-optimization; no parameters printed): D159, not entered.
- S 320 / 420 / 520 nm PDCs (Fig. 3(a)) and S 180 / 220 nm PDCs with reflector (Fig. 4(a), Fig. 2(c)): figure-only boxes
  and curves without printed parameters.
- Measured literature values in Fig. 1(b) and p.7-9 comparisons (refs. [9]-[16]): cited.
- Apodized PDC "+1.5 %" after a 200 h genetic optimization (p.9): relative gain, no parameter.
- GME fit constants A = 0.89, A = 0.705, B = 0.389 exp(i93 deg) (p.12-13): model parameters, no parameter.
- Array footprint "typically 11 um" per side: not design-specific.
- 1D GC with reflector BOX "1600 nm (or 2150 nm)": two printed equivalents, box_thickness_um not entered (note).

Fab / facility: none (simulation). No missing orgs.

## park2013 (Opt. Express 2013, fabricated, open access)

Components (`fiber_chip_coupler.edge`, platform sion per D82f, fab ETRI):
- `sion_ssc_w10` (optimum 10 x 8 um SiON output): mean coupling loss 4.2 dB TE / 3.6 dB TM over 1520-1620 nm, spectral
  ranges 3.7-5.1 dB TE / 3.0-4.6 dB TM, 1-dB tolerance +/-2.2 um (x and z, one value), simulated minimum 1.4 dB (TE and TM),
  SiON index 2.28 (ellipsometry near 1550 nm), geometry (Si tip about 100 nm SEM, 150 um Si taper, 500 x 220 nm Si, 10 x 8 um
  output, 0.5 um SiON slab, 2.5 um etch, 4 um SiO2 cladding, 850 um total).
- `sion_ssc_w5`, `_w8`, `_w12`, `_w14`: sibling output widths (Table 1 set), TE / TM mean loss read off Fig. 5
  (`extracted_from_figure`, +/-0.15 dB) plus overlay width.
- `si_wg_500x220` (`waveguide_platform.straight`, soi, test_structure true): cutback loss 0.43 / 0.33 dB/mm TE / TM ->
  4.3 / 3.3 dB/cm (derived); wavelength inferred 1520-1620 nm (span of the paper's measurements).

Not entered:
- Simulated stage losses vs tip width and taper length (Fig. 2, Fig. 3, p.3-4): design sweeps at non-fabricated values.
- Loss breakdown (p.6): Si-taper scattering about 1.3 dB from an analytical model (ref. [21]) and about 1.7 dB remainder:
  no parameter for a loss share (in component notes).
- Fabry-Perot ripple 0.2-0.4 dB (p.5): no parameter.
- SiON top-taper tip: design 1 um, SEM about 400 nm: no second tip slot in the edge_taper template (tip_width_nm holds the
  Si tip); in notes.
- MFD about 10 um of the SMF: test fiber, in condition (not a metric).
- Grating-coupler and edge-coupler literature values in Sec. 1: cited.

Fab: org_electronics_and_telecommunications_research_institute (all authors at ETRI; "our I-line stepper (350 nm process
node)" p.4 and "our I-line lithography and etch processes" p.6, D84a). process_name empty (the 350 nm node is the
stepper resolution, not a named process). No facility named; no acknowledgment section. No missing orgs.

## vermeulen2012a (Opt. Express 2012, 3D FDTD design study, open access)

Components (all `row_kind design`, `fiber_chip_coupler.grating`, platform soi, 220 nm Si):
- `shallow_phi10_sigma45`: back reflection 40 dB (printed -40 dB), band unspecified (the Fig. 5(a) curve spans about -45 to
  -24 dB over 1.45-1.65 um; the -40 dB holds only on the short-wavelength side).
- `shallow_phi15_sigma45`, `_sigma82p4`, `_sigma90`: simulated peak coupling efficiency read off Fig. 3(c) (about 28.5 /
  19 / 18 %) and peak wavelength (about 1560 / 1560 / 1570 nm), basis simulated (D454).
- `full_phi15_sigma0` (conventional orientation reference): back reflection 7 dB; `full_phi15_sigma45`: 28 dB; wavelength
  1550 nm inferred (design wavelength, flat curves).
- Geometry on each: etch depth (70 or 220 nm), Si 220 nm, fiber angle.

Not entered:
- "Typical grating coupler efficiency is around 30 %" (shallow) and "around 10 %" (fully etched): family statements (D254).
- CE penalty "around 2 dB" at the optimal reflection angle: relative value (note on `_sigma82p4`).
- Fig. 5 figure-only spectra: shallow phi 15 sigma 0 / 45, shallow phi 10 sigma 0 with and without tapered aperture,
  fully etched phi 15 sigma 82.4 / 90 and phi 45 sigma 68.9 (the lowest curve, about -38 to -50 dB): noisy simulated
  spectra with no printed value; not entered (auditor may add the phi 45 / sigma 68.9 design as a figure-read row).
- Optimal angles 82.4 / 68.9 deg and reflection angles theta0 (Fig. 3(a)-(b)): analytic geometry, no parameter.
- Literature back-reflection values -17 / -10 / -8 / -22 / -28 / -27 dB (p.2): cited.

Fab / facility: none (simulation). No missing orgs.

## Judgment calls for the auditor

1. park2013 scope `per_facet` on the measured coupling losses: halving of the fiber-to-fiber loss is not printed (details
   in ref. [9]); chosen from the single-coupler comparison (1.4 dB simulated) and the per-coupler loss breakdown.
   Alternative: `unspecified`. Method `unspecified` (waveguide loss subtracted, coupler isolation method not printed).
2. park2013 sibling widths 5 / 8 / 12 / 14 um entered as rows from Fig. 5 bar heights (rule 9 sibling design).
3. park2013 fab ETRI from "our I-line stepper" / "our ... processes" (D84a) with all authors at ETRI.
4. carroll2014 tol_1db_lateral_um halved from the printed full widths 3.6 / 3.9 um (Fig. 6 arrows span the -1 dB points),
   basis kept simulated (D83f), by analogy with the tol_3db_lateral_um halving rule.
5. carroll2014 "exclusion about 19 dB between the two waveguides" stored as crosstalk_db on the PDC row (per_db is not
   allowed for fiber_chip_coupler).
6. carroll2014 2D-FDTD 1D-GC optimum designs entered as design rows (the paper's own simulated designs).
7. vermeulen2012a: -40 dB entered with band unspecified rather than the 1.55 um design wavelength; -7 dB entered as
   printed although the Fig. 5(b) curve reads about -11 to -9 dB.
8. vermeulen2012a and lipson2005: figure-only simulated / unattributed curves not entered (see above).

## Registry gaps

- No parameter for a relative coupling-efficiency penalty or gain between sibling designs (vermeulen2012a about 2 dB
  penalty p.6; carroll2014 +1.5 % apodization p.9). Not proposed (relative quantities; the sibling rows carry the absolute
  values where printed).
- No parameter for a loss-budget share of a coupler (park2013 about 1.3 dB Si-taper scattering, about 1.7 dB remainder,
  p.6). Proposed definition if wanted: `loss_contribution_db`, a named loss mechanism's share of a component's loss
  (mechanism and method in condition). Single example; not urgent.
- No slot for a second (upper-layer) taper tip on `fiber_chip_coupler.edge` multi-stage SSCs when tip_width_nm holds the
  Si tip (park2013 SiON top-taper tip, design 1 um, SEM about 400 nm, p.4 Table 1 / p.5 Fig. 4(c)).

## Missing orgs

None.
