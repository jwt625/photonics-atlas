# Batch lit_529 report

Distilled 2026-12-09. 5 papers, 13 components, 83 metric rows. `merge_component_staging.py --dry-run`: 0 errors
(5 pre-existing duplicate-value warnings on other papers' rows). Page-1 titles match the source rows for all five
papers; no garbled text layer flagged; two-column passages checked against the page renders where the text was cut
(yamada2006a p.2, stankovic2011 p.2-3, mu2019 p.5 and p.8).

| paper | components | metrics |
|---|---|---|
| jiang2020a | 3 | 8 |
| mu2019 | 3 | 31 |
| yamada2006a | 3 | 11 |
| torounidis2006 | 0 | 0 |
| stankovic2011 | 4 | 33 |

## jiang2020a (arXiv v1 1909.04627 of the Nature Communications 2020 paper)

Rows: OMC optical cavity (`resonator.photonic_crystal`, suspended_lnoi; q_loaded 1.6e5, linewidth 1210 MHz,
kappa_e 800 MHz, q_intrinsic 4.7e5), piezo-optomechanical transducer / acousto-optic modulator (`phase_shifter.other`;
Vpi 24 mV, mechanical mode 1850 MHz, mechanical Q 959 computed from 1.93 MHz), edge coupler (`fiber_chip_coupler.edge`,
65.2 % per facet).

Not entered (no parameter or not a device value): microwave-to-optical / optical-to-microwave conversion efficiency
1.1e-5 (red pump 3.3 uW) and 5.5 % (blue pump 323 uW), p.1 / p.5 / p.6 Table I; eta_m 0.44 % (p.3) and ~0.1 % (p.5);
g0/2pi 70 kHz (p.3, App. D) and 84 kHz (p.5); C0 1.2e-5 / 8.4e-6 (p.5); eta_o 66 % (p.4); eta_e 4.24e-4 (p.5); P_mu for
h = 1 0.58 uW (p.3); acousto-optic 3-dB bandwidth ~10 MHz (p.3; band-pass around 1.85 GHz, not a baseband actuator
bandwidth); energy per bit 97 fJ / ~100 fJ (p.4, model calculation, no data transmission); IDT conductance 1.9 mS and
bandwidth 3.36 MHz (p.3); internal gain ~21 dB (p.5); simulated 0.6 % IDT-to-L1 and 460 kHz leakage (p.2-3); Table I
values of other works (cited). Geometry only partly printed (IDT pitch ~2.68 um, 1.3 um mechanical waveguide, 30 um bend
radius) -> component notes; LN film thickness not printed in this paper.

Fab / facility: org_stanford_university (author contributions: W.J. fabricated the device, p.8), facilities
org_stanford_nano_shared_facilities + org_stanford_nanofabrication_facility (acknowledgment, p.8; time-correct SNSF / SNF).

Judgment calls:
1. Class of the transducer: `phase_shifter.other` following the shao2019 / kittlaus2020a acousto-optic cavity-modulator
   rows (modulator family is EO / EA, D1000). The owner question on electrically driven acousto-optic modulators
   (khalil2026 `modulator.ring` vs lit precedents) is still open; this row moves with that ruling.
2. Resonance wavelength 1541.1 nm read off the Fig. 2(b) axis, `wavelength_inferred: true` on all optical rows.
3. q_intrinsic `derived` (arithmetic on fitted kappa, kappa_e) and not `author_estimate`: the over-coupled regime is
   determined from the sideband phase response (App. E), so the D403 condition is met.
4. mech_q 959 computed (not printed), `derived`.
5. Edge-coupler platform left empty (release state of the coupler not stated, D422).

Registry gaps (all already on the owner list as "transducer g0 / C0 / pump power"): microwave-optical conversion
efficiency (photon-number, %, direction and pump detuning in condition) on `phase_shifter` / `frequency_converter`;
`g0_khz` (single-photon optomechanical coupling); `mw_to_mech_efficiency_pct`. Skipped values above with locators.

## mu2019

Rows: Al2O3-Si3N4 double-layer adiabatic coupler (`waveguide_platform.transition`, platform other; 8 loss rows: measured
0.26 dB best at 1030 nm, 0.24 / 0.18 dB at 1460 / 1635 nm best-aligned, < 0.15 dB over 1460-1635 nm at 1.4 um
misalignment, < 0.8 dB within +/- 1 um at 1030 nm, misalignment excess < 0.6 dB, simulated < 0.09 / < 0.22 dB; 12
geometry rows), Al2O3 spiral waveguide (`waveguide_platform.straight`, al2o3; 2.3 dB/cm at 1030 nm measured, ~1.1 /
~0.86 dB/cm at ~1550 / ~1630 nm read off Fig. 11(c)), Si3N4 waveguide (`sin`; 0.12 dB/cm C band from a R 150 um ring,
`author_estimate`).

Not entered: misalignment tolerance without extra loss ~1.4 um at 1480 nm and 1.7 um at 1635 nm (p.1, p.10; no
transition tolerance parameter); simulated tip mode-mismatch losses < 0.04 / < 0.075 / < 0.25 dB (p.3-4) and < 0.1 dB
for +/- 100 nm spacer variation (p.5) (sub-terms / sensitivity); Si3N4 taper end thickness ~30 nm and angle ~0.013 deg
(no parameter); reference waveguide 14.4 / 11.1 dB at 1460 / 1635 nm (plain diced facets plus system loss, p.8);
Al2O3 thickness non-uniformity < 7 % (p.5); intro values (0.1 dB/cm Si3N4, 20 dB gain) cited.

Fab: org_university_of_twente on the coupler and Al2O3 spiral rows (first-person own process: "in-house CMP process"
p.2, "our current developed process" p.5, "In our process" p.6; all authors at one institution). Si3N4 waveguide row fab
empty. process_name "Triplex platform (Lionix International) ..." as printed.

Judgment calls:
1. LioniX International not set as fab: the paper says "The Triplex platform provided by Lionix International was
   utilized" (p.5), which does not say LioniX patterned the Si3N4 waveguides (garciablanco2025 "based on TriPleX"
   precedent, fab empty). If the auditor reads "platform provided by" as foundry fabrication of the Si3N4 layer, add
   org_lionix_international to the coupler and Si3N4 rows (D440 foundry + post-process pattern).
2. University of Twente fab from first-person process wording (D84a); org id org_university_of_twente rather than
   org_mesa_plus_institute_for_nanotechnology (both in the affiliation line; no facility named in the acknowledgment).
3. One coupler row for the whole misalignment series (lateral offset is a condition), not one row per mask offset.
4. Coupler losses `measured` with method `cutback` (cascade averaging over 2 / 6 / 12 couplers printed by the authors;
   propagation loss of the coupling region and half bridge subtracted); excludes text states both subtractions.
5. 0.6 dB entered as `misalignment_excess_loss_db` (abstract wording "increase of the coupler loss"); the conclusion's
   "less than 0.6 dB loss" and the p.9 "less than 0.8 dB loss per coupler" disagree in wording; the 0.8 dB is a separate
   `transition_loss_db` row.
6. Fig. 11(c) point positions on the broken wavelength axis read as ~1550 and ~1630 nm (+/- 5 nm).
7. Si3N4 ring-extracted loss `author_estimate` (extraction inputs not printed), test_structure true.

Missing orgs: none (LioniX International registered as org_lionix_international; note only).

## yamada2006a

Rows: FWM wavelength converter (`frequency_converter.other`, soi; internal conversion efficiency -10.6 dB -> 8.71 %
`derived`, net -19 to -17 dB -> 1.26-2.0 % `author_estimate`, length 2.8 cm), Si photonic wire (`waveguide_platform.straight`;
2.3 dB/cm TE, mode area 0.037 um2 simulated, 460 x 200 nm, 10 um bends), SSC (`fiber_chip_coupler.edge`, silica;
0.5 dB typical per facet `author_estimate`, > 23.0 dBm power handling `author_estimate`, 80 nm tip).

Not entered: 3-dB conversion bandwidth ~17 nm (p.2; registry gap, already on the owner list as "FWM conversion
bandwidth"); FCA-induced loss 2.4 dB/cm at 100 mW (p.3, Liang's-equation estimate, not a waveguide property);
projected -4 dB / -5.4 dB efficiencies for a 0.5 dB/cm waveguide (p.3, hypothetical design); n2 9e-18 m2/W (p.2-3, from
the authors' ref. [10]); free-carrier lifetime 700 ps (p.1, measured; no parameter, gap `carrier_lifetime_ps` on
waveguide_platform); 10 Gb/s eye (no converter parameter).

Fab: empty (no fabrication statement naming an org; "we developed a high-performance SSC [12], [13]" only).

Judgment calls:
1. SSC coupling loss printed "typically 0.5 dB/cm": read as a per-connection loss (dB/cm is not meaningful for a
   coupling loss); `author_estimate` because no measurement is described and the SSC is credited to refs. [12], [13].
   Delete if the auditor treats it as cited (D80i).
2. SSC platform `silica` (fiber-facing mode in the "silica-based" second core, D82f); `other` would be the alternative
   if the core is a doped / Si-rich oxide (not stated).
3. Efficiency in dB converted to % in `power_conversion_efficiency_pct` (gu2012 / ayan2023 FWM precedent), wavelength =
   pump wavelength.
4. Waveguide loss and mode area wavelength 1550 nm inferred (single-mode design "around 1550 nm").

## torounidis2006 (stopped: out of scope)

Fiber-optical parametric amplifier (HNLF spools, EDFA-pumped): fiber amplifiers are out of scope (D80f), 0 rows. The only
passive fiber parts (10-dB fused fiber coupler, OBPFs, VOA, PMs) are setup equipment with no reported component
performance; HNLF parameters (0.7 dB/km loss, 12 um2 effective area, zero-dispersion wavelengths) are the purchased
fiber's specification (supplied by Sumitomo Electric Industries, acknowledgment p.3) and the amplifier medium, not an
atlas component (li2013c thulium fiber amplifier precedent).

## stankovic2011

Rows: four `laser.heterogeneous` rows (platform other) by cavity length: 800 um (CW thresholds 92 / 68 mA at 20 / 10 C,
3830 / 2830 A/cm2, max power 1.71 / 5.21 mW, slope ~0.05 / 0.1 W/A, CW max operating 20 C, simulated confinement > 70 %
Si / > 3 % MQW, cross-section geometry), 600 um (64 / 45 mA, 3550 / 2500 A/cm2, 1.09 / 2.95 mW, CW max 20 C), 700 um
(peak wavelength 1318.18 nm, mode spacing 0.37 nm, 41.3 pm/mW self-heating shift, 420 pm/K, thermal impedance 95.3 K/W),
900 um (pulsed lasing up to >= 50 C).

Not entered: group index 3.35 (p.3; no laser parameter, gap `group_index` on laser); BCB thickness ~50 nm / 45 nm SEM
(no laser parameter; in core_material / notes); trench width 3.5 um; n-spacer 240 nm / SCH 325 nm (in core_material);
pulsed peak powers (Fig. 4 only, sweep-limited); 41.8 K/W of the direct-bonded laser (cited, ref. [10]).

Fab: empty (passive fabrication; "we developed a die-to-die bonding process" with ref. [9]; authors at Ghent
University-IMEC and Intel).

Judgment calls:
1. Thermal impedance: printed 95.3 K/W, but 41.3 nm/W / 0.42 nm/C = 98.3 K/W; entered as printed with the mismatch in
   notes (`derived`).
2. The Fig. 5 wavelength-shift insets assigned to the 700 um device (printed inside its figure; the text does not repeat
   the device for them). Delete the three thermal rows (D159) if the auditor judges the device identity ambiguous.
3. 41.3 nm/W -> pm/mW (numerically equal) marked `derived` as a unit change.
4. Max operating temperatures `derived` (+273.15, lamponi2011 precedent); 900 um pulsed row qualifier `ge` (no failure
   temperature reported).
5. Cross-section geometry and confinement on the 800 um row only, cross-noted on the siblings.
