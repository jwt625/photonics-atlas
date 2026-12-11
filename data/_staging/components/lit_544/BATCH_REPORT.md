# lit_544 batch report (fortier2019, onbasl2014, brinkmann1994)

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_544 --dry-run`
-> +11 components, +37 metrics, +0 attributes, 0 errors (the 5 duplicate-value warnings are on merged rows of other
sources). No modulator rows, so no `component_attributes.csv`. verified_on 2026-12-10.

Page-1 title check: all three cached texts are their source rows' papers; none is a correction or erratum; no
`garbled_text_layer` flag, and the two-column texts read cleanly (brinkmann1994 values re-checked on page_03 / page_04
renders).

## fortier2019 (0 components / 0 metrics)

- arXiv 1909.05384v1 preprint of the Communications Physics review (same work as the source row; journal version not
  read).
- Tutorial review ("This review takes a tutorial approach", p.1): every device value (micro-comb spans, MIXSEL power,
  QCL comb spacing, continuum pulse energies < 200 pJ, photodetector timing / dynamic range, Fig. 2 source timeline,
  Fig. 3 referencing-scheme linewidths) is cited work or a generic illustration. No measurement of the authors' own is
  reported. 0 rows, as for the other reviews (errandoherranz2019, wang2020, fontaine2022, kovach2020, zimmerman2004
  precedents). Since the paper has no rows, the note that it is an arXiv preprint has no component row to go on;
  it is recorded here.
- Missing orgs: none needed (no rows).

## onbasl2014 (0 components / 0 metrics)

- Film-only materials study: PLD Ce:YIG (160 nm) on a YIG (40 nm) seed layer on unpatterned 760 nm PECVD SiN on Si.
  It reports XRD, TEM, AFM roughness (9.6 / 3.6 / 2.7 nm), Ms (125-142 emu/cm3), coercivity, and Faraday rotation
  measured through the film at normal incidence at 1550 nm (total about -2100 deg/cm; Ce:YIG about -2650 +/- 150
  deg/cm extracted with an assumed YIG +100 deg/cm from ref. [29]). No waveguide, isolator or resonator is made or
  measured, and the garnet loss "could not be determined" (p.9). 0 rows (block2014 precedent: film data, no
  component).
- Registry gap (already logged after block2014, confirmed): Faraday rotation (deg/cm). Low priority until a
  waveguide-level value shows up.
- Orgs, for the record (not needed while 0 rows): facility "MIT Center for Materials Science and Engineering Shared
  Experimental Facilities" (p.10 Acknowledgments; not in `organizations.csv` / `org_aliases.csv`; parent `org_mit`);
  SiN samples "provided by ... Lincoln Laboratory" (p.10; wafer supplier, `org_mit_lincoln_laboratory` exists).

## brinkmann1994 (11 components / 37 metrics)

| component | class | kind | metrics |
|---|---|---|---|
| zcut_1100c_l48mm_single_pass | amplifier.rare_earth | fabricated | 7: 6.7 dB at 1531 nm / 170 mW (best); 3.6 / 3.3 dB at 1546 / 1561 nm and > 2.2 dB over 1542-1569 nm at 107 mW; transparency pump about 10 mW at 1561 nm; length 48 mm, Ti strip 7 um |
| zcut_1100c_l48mm_double_pass | amplifier.rare_earth | fabricated | 7: 14.7 dB at 1531 nm / 90 mW (best); > 10 dB at 50 mW; 7.3 / 6.2 dB and > 3.8 dB over 1542-1569 nm at 97 mW; length, width |
| xcut_1100c_l48mm_single_pass | amplifier.rare_earth | fabricated | 3: 4.6 dB at 1531 nm / 170 mW (TM); length, Ti strip 6 um |
| xcut_1100c_l48mm_double_pass | amplifier.rare_earth | fabricated | 3: 7.6 dB at 1531 nm / 116 mW; length, width |
| zcut_1135c_l57mm_single_pass | amplifier.rare_earth | fabricated | 6: 11.3 dB at 170 mW (best), 7.4 dB at 90 mW (1531 nm); 5 / 4.7 dB and > 2.9 dB over 1542-1569 nm at 131 mW; length 57 mm |
| zcut_1135c_l57mm_double_pass_calc | amplifier.rare_earth | design | 2: 22.2 dB simulated at 90 mW; length |
| zcut_1100c_single_pass_opt_l225mm | amplifier.rare_earth | design | 2: 17.8 dB simulated, optimum length 22.5 cm simulated |
| zcut_1135c_single_pass_opt_l186mm | amplifier.rare_earth | design | 2: 20.8 dB simulated, optimum length 18.6 cm simulated |
| er_ti_channel_wg_scattering_loss | waveguide_platform.straight | fabricated | 1: 0.1 dB/cm best at 1523 nm, derived (resonator total loss minus absorption) |
| fiber_butt_coupled_facet | fiber_chip_coupler.edge | fabricated (test_structure) | 1: about 85 % per_facet at 1480 nm, author_estimate |
| double_pass_parasitic_fp_laser | laser.other | fabricated | 3: lasing onset about 90 mW, 1531 nm, cavity output-coupling loss about 14.9 dB (author_estimate) |

Values not entered and why:
- Unpumped absorption and the calculated (dotted) curves of Figs. 2, 4, 5: no printed values; not read off the plots.
- Gain saturation: < 0.1 dB gain reduction up to about 1 mW coupled signal with a 1546 nm DFB (p.2): not a saturation
  power (bonneville2020 ruling); in the single-pass Z-cut row notes.
- Abstract / conclusion projections "up to 20 dB" single-pass and "up to 40 dB" double-pass at 10 cm: the text does not
  say which doping / pump case (Fig. 6 has four curves per panel); in the design-row notes only.
- Au mirror R = 96 % and AR coating R < 1 %: nominal coating values with no measurement; `reflectivity_pct` is not
  allowed on amplifier. In core_material / notes.
- 2.8 dB earlier single-pass gain (ref. [9]) and the earlier lasers / mode-locking of the introduction: cited work.
- Pump coupling: Sec. III prints the color-center laser at 1480 nm (Fig. 3 "1.48 um"); abstract, conclusion and the
  figure labels print 1484 nm. Gain rows use 1484 nm in the condition with the conflict quoted; the coupling-efficiency
  row uses 1480 nm (the setup sentence it comes from).

Missing fab / facility orgs: none entered. Fab is empty on all rows (judgment call (a)); if the coordinator sets it, the
org is `org_paderborn_university` (exists; authors' affiliation printed "Angewandte Physik, Universitat-GH-Paderborn",
p.1). No facility named. Funding (Volkswagen-Stiftung, EC RACE-II "EDIOLL") is not a facility.

Registry gaps: none new. (`reflectivity_pct` on amplifier would hold the Au facet mirror of reflective amplifiers,
p.2; low priority.)

## Judgment calls

(a) brinkmann1994 fab empty: the process is passive ("Diffusion was carried out", "waveguides have been fabricated")
    and the only self-reference is "It is the aim of this paper to report the fabrication and characterization" (p.1)
    plus "We have demonstrated" (p.5), which read as presentation sentences (gasse2019 precedent). Alternative: the
    wang1998 / D697-style reading of "report the fabrication" with all authors at one org -> `org_paderborn_university`
    on the 9 fabricated rows.
(b) Single-pass and double-pass configurations of the same sample are separate component rows (the end face was
    re-coated with an Au mirror, giving a reflective amplifier with its own gain figures), cross-noted. Alternative:
    one row per sample with the configuration as a metric condition.
(c) Measured gains are `measured` with method `reference_structure`: the paper normalizes the doped channel to an
    undoped waveguide (p.1 Sec. II, "see also below") and corrects with its own measured scattering losses (p.2). Unlike
    bruske2017 (coupling efficiencies computed from mode profiles -> author_estimate) no assumed input enters. The
    double-pass normalization (Au mirror loss) is not described; noted on those rows.
(d) Three design rows for calculated cases (1135 C double pass 22.2 dB; optimum-length single-pass 17.8 / 20.8 dB). The
    optimum lengths are entered as `simulated` with the cm -> um rescale in notes (a calculated length, not a drawn
    dimension). Alternative: drop the two optimum-length rows and keep the values in notes.
(e) Parasitic lasing of the double-pass device entered as `laser.other` (bruske2017 precedent for a setup-defined
    cavity): onset about 90 mW `measured`, 1531 nm, 14.9 dB cavity loss `author_estimate` (from nominal
    reflectivities). Alternative: notes only.
(f) Scattering loss 0.1 dB/cm on one family row for the 1100 C doped channels (Z- and X-cut) with `statistic: best`
    and polarization unspecified, since the paper does not say which cut gave it; basis `derived` (difference of the
    resonator-technique total loss and the absorption data), method `indirect`.
(g) The 85 % butt-coupling efficiency is `author_estimate` (rests on "known" end-face reflectivities and scattering
    losses whose values for that step are not printed), scope `per_facet`, `test_structure` true (undoped reference
    guides).
