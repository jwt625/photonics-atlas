# lit_439 batch report

Distilled 2026-12-04. Papers: lit:mcmanamon2009, lit:voloshin2021, lit:laer2015, lit:fang2007, lit:richter1986.
Totals: 17 components, 100 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors (the 3
duplicate warnings are on already-merged rows of other papers). Page-1 titles of all five cached texts match their
source rows; no correction / erratum; no `garbled_text_layer`. fang2007 Tables 1-2 and figure labels read from the
page renders (p.4, p.6; the text layer drops the table bodies).

## lit:fang2007 (Optics Express 2007, hybrid AlGaInAs-Si racetrack laser + photodetector): 9 components / 79 metrics

- 4 `laser.heterogeneous` racetrack lasers (R 200 um with 600 / 400 um coupler, R 100 um with 300 / 100 um coupler):
  Table 2 threshold (measured), maximum output power and differential efficiency (`author_estimate`: power from
  photocurrent with the assumed 1.25 A/W responsivity), maximum operating temperature (C -> K, derived); joint
  threshold-fit injection efficiency 70 % and modal loss 15 /cm (derived) on all four rows; calculated mode overlaps
  64 % Si / 4.2 % QW (simulated); geometry (radius, cavity length, 10 um mesa, Si rib 1.65 x 0.69 um, 0.5 um etch,
  1 um BOX). R 200 / 400 um row also: 175 mA at 15 C, T0 55 K, threshold voltage 1.75 V, series resistance 3.5 ohm
  (p.5 text names this laser).
- 4 `splitter.directional_coupler` rows (racetrack-to-bus coupler of each laser): computed feedback coupling 3 /
  12.6 / 36 / 85 % (simulated, Table 1), gap 0.5 um, interaction length.
- 1 `photodetector.iii_v_on_platform` (440 um hybrid PD): fiber-coupled responsivity 0.25 A/W at 1580 nm (measured),
  waveguide-referred 1.11-1.25 A/W and QE 86-97 % (`author_estimate`, rest on an estimated coupling loss), length.
- Not entered: dark current 200 uA (p.5; bias not stated for that measurement, the parameter needs a bias); additional
  bend loss 0 / 50 /cm (fit) and 22 /cm (simulated) at R 200 / 100 um and g0 1500 /cm (no parameter, see gaps); lasing
  spectrum values 1592.5 nm, 0.21 nm mode spacing, group index 3.67 (Fig. 5 caption names an "R = 100, L = 400"
  laser that is not one of the four Table 1 designs; not entered on any row); Fig. 3 simulated bend-loss curve.
- Fab / facility: none. Passive fabrication, authors at UCSB and Intel, thanks to three named individuals for help
  with device fabrication without an org (p.8). No missing orgs.

## lit:voloshin2021 (Nature Communications 2021; arXiv v5 read): 5 components / 13 metrics

- `resonator.ring` 30.6 GHz chip: FSR 30.6 GHz, Q0 > 1e7 (p.2 ties the bound to the 30 GHz device; `author_estimate`).
- `resonator.ring` 35.4 GHz chip: FSR 35.4 GHz.
- `laser.dfb` commercial DFB (free-running): Lorentzian linewidth 119 kHz (measured, Fig. 3(c)); 120 kHz and 120 mW as
  stated for the purchased diode (`specification`).
- `laser.comb` SIL soliton microcomb, 30.6 GHz: repetition rate, 30 dB span 36.5 nm, P_soliton 1.4 mW, SIL Lorentzian
  linewidth 1.1 kHz, FROG pulse width < 1 ps.
- `laser.comb` SIL soliton microcomb, 35.4 GHz: repetition rate, phase noise -96 dBc/Hz at 10 kHz.
- Not entered: Methods resonance fit (kappa_0/2pi 20.7 MHz, kappa_ex/2pi 48.6 MHz, gamma/2pi 11.8 MHz, kappa/2pi
  69.3 MHz, eta 0.70; p.9) because "the pumped microresonator" is not tied to either chip (sample-identity rule);
  total insertion loss 7 dB (diode free-space output to lensed fiber; chip not named; path total, no component
  scope); 3 dB comb width 0.584 THz (no frequency comb-width parameter; nm conversion would need a wavelength);
  P_pump 20 mW label (operating point); theory values (K0, Gamma, f; simulations).
- Fab: resonator rows `org_epfl` ("J.L. designed and fabricated the Si3N4 chip devices", p.10; J.L. at EPFL) +
  facility `org_center_of_micronanotechnology` (p.10 acknowledgments); `process_name` "photonic Damascene reflow
  process" (p.5, as printed). SIL comb rows: fab empty (assembly on stages, no maker). DFB: fab empty (vendor not
  named).
- Missing facility org: "VNIIOFI center of the shared use (VNIIOFI CSU)" (p.10 acknowledgments, "DFB diode
  characterisation was made at"), facility role for the DFB row; not in organizations.csv / org_aliases.csv.

## lit:laer2015 (Nature Photonics 2015; arXiv v1 read): 3 components / 8 metrics

- `waveguide_platform.straight` pillar-supported Si wire: loss as low as 2.6 dB/cm at 1550 nm TE (best), width 450 nm
  and height 230 nm (SEM cross-section, measured), pillar 15 nm (`min_feature_nm`, SEM).
- `amplifier.other` 2.7 mm wire: on/off Brillouin gain 0.6 dB below the TPA threshold (`signal_enhancement_db`).
- `amplifier.other` 4 cm spiral: peak on/off gain 4.4 dB at 35 mW pump.
- Not entered: 2 gamma_SBS = 3218 /W/m (gain fit) and 3055 /W/m (XPM; rests on a cited Kerr parameter), mechanical Q
  306 / 249 / > 250, phonon frequency 9.2 GHz (estimate 9.4 GHz), lifetime 5.3 ns, Brillouin linewidth 40 MHz (Fig.
  2(a)), 2 gamma_SBS / Qm ~ 12 /W/m, frequency sensitivity 19.2 MHz/nm (measured) and 2.3 MHz/nm (calculated):
  no amplifier / waveguide parameter (registry gaps below). XPM Q 249 also has no stated wire length (Leff 1.2 cm).
  Kerr parameter 611 /W/m: simulated scaling of a cited 566 /W/m (cited input). Effective length 1.7 cm (derived
  from the loss).
- Fab: `org_epixfab` (MPW service named for the DUV fabrication, p.2) + `org_ghent_university` (first-person oxide
  underetch "we perform an additional oxide etch", p.2; "R.V.L. performed the fabrication", p.5). `process_name`
  "ePIXfab MPW, deep UV lithography". Foundry behind ePIXfab not named in the text (cited ref. 30).

## lit:mcmanamon2009 (Proc. IEEE 2009 review, nonmechanical beam steering): 0 components

- Review of free-space steering: LC OPAs, volume holograms, birefringent prisms, LC polarization gratings, lenslet
  arrays, MEMS mirrors, electrowetting prisms, V-COPA. Every quantitative value is cited (e.g. LCPG > 99.5 %
  efficiency, < 0.3 % scatter, refs. [63]-[67], authors' own earlier work; V-COPA ~99.5 %, ref. [100]) or a design
  illustration (e.g. the 10 cm aperture / 5 cm OPD prism example). Fig. 15-16 (LCPG) and Fig. 26 (Kent
  State V-COPA steering of a 1.5 um beam) carry no number of their own. The devices are also free-space
  (non-integrated) optics outside the atlas scope. Nothing entered.

## lit:richter1986 (IEEE JQE 1986 letter, self-heterodyne linewidth method): 0 components

- The only device is a bench-top external-cavity diode laser (RCA CDH-LOC diode, collimating objective, 80 %
  output coupler, 0.25 mm etalon) used to test the measurement method: bench assembly of purchased bulk parts, out
  of scope. It reports no linewidth value; coherence-time fit estimates 4.1 / 6.5 us, range 3-10 us (p.5, Fig. 10),
  and a theoretical subkilohertz prediction (cited ref. [5]). Nothing entered.

## Judgment calls (for the auditor)

1. fang2007 Table 2 vs text: text and Fig. 4 give 29 mW at 15 C for the R 200 / 400 um laser; Table 2 lists 29 mW for
   600 um and 27.5 mW for 400 um (and eta_d 13 % / 17 %). Table 2 entered on each row, conflict in both notes. A
   possible row swap in Table 2 cannot be settled from the paper.
2. fang2007 joint-fit values (injection efficiency 70 %, modal loss 15 /cm) entered on all four laser rows (fit over
   the four designs), basis derived. Alternative: keep only in notes.
3. fang2007 directional couplers as separate `splitter.directional_coupler` rows carrying only the computed coupling
   (simulated) plus gap / length; platform `other` (hybrid waveguide under the mesa per the Fig. 2(a) layout sketch).
4. fang2007 output power / eta_d basis `author_estimate` (assumed 1.25 A/W responsivity); threshold `measured`.
5. voloshin2021 chip attribution: Fig. 3(b)-(c) values (1.1 kHz SIL linewidth, span, P_soliton) and the FROG pulse
   width put on the 30.6 GHz comb row (p.2 names the 30 GHz device as the experimental one; Fig. 3(a) shows the
   30 GHz chip); -96 dBc on the 35.4 GHz row by sentence order. The Methods resonance fit was held back as
   ambiguous between the two chips; if the auditor reads it as the 30 GHz device (same reasoning as the Fig. 3
   values), it fits `kappa_intrinsic_mhz` 20.7, `kappa_ext_mhz` 48.6, `linewidth_mhz` 69.3 (derived sum),
   `mode_splitting_ghz` 0.0118 (gamma labelled "mode splitting") on the 30.6 GHz ring row (p.9 Methods).
6. voloshin2021 DFB 120 kHz / 120 mW as `specification` (stated properties of the commercial diode, origin not
   stated); 119 kHz measured (printed kHz -> Hz, derived).
7. laer2015 on/off gain entered as `signal_enhancement_db` (pump-on / pump-off, not net); `amplifier.other` per wire
   length (2.7 mm straight, 4 cm spiral), following the merged forward-SBS amplifier rows.
8. laer2015 fab: Ghent University (not imec) for the authors' post-processing, since the fabricating author's two
   affiliations share Ghent University; ePIXfab as MPW fab.
9. laer2015 platform `soi` (wire etch type not worded; pillar under the wire).

## Registry gaps (skipped value + locator + proposed definition)

- Brillouin gain coefficient G_B = 2 gamma_SBS (1/W/m) on amplifier / waveguide_platform: laer2015 3218 /W/m (p.2),
  3055 /W/m (p.3). Already listed as an open gap (Brillouin gain / shift / linewidth). Proposed
  `brillouin_gain_per_w_m`: "Brillouin gain coefficient G_B (2 gamma_SBS) of the guided mode at the phonon resonance,
  method (gain sweep, XPM) in condition".
- Mechanical (phonon) frequency and Q on amplifier: laer2015 9.2 GHz, Q 306 / > 250 (p.2, Fig. 4(a)); widen
  `mech_frequency_mhz` and `mech_q` to amplifier and waveguide_platform.
- Brillouin linewidth (MHz) on amplifier: laer2015 40 MHz (Fig. 2(a) label).
- Bend excess loss per length (1/cm) of a laser / gain waveguide: fang2007 0 and 50 /cm fitted, 22 /cm simulated
  (p.6-7); proposed widening of `internal_loss_per_cm` condition text or a `bend_excess_loss_per_cm` parameter.
- Gain parameter g0 (1/cm) of a laser threshold fit: fang2007 1500 /cm (p.6); single value, defer.
- Comb 3-dB width in THz / GHz: voloshin2021 0.584 THz (Fig. 3(b)); proposed `comb_bw_3db_ghz` or allow `bw_3db_ghz`
  on laser.
- Pump coupling efficiency eta = kappa_ex / kappa (resonator): voloshin2021 0.70 (p.9; also held back by item 5).
