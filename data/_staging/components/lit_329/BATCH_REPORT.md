# lit_329 batch report

Distilled 2026-11-29. Papers: lit:jin2018, lit:coddington2016, lit:fang2008a, lit:roelkens2006a.
Result: 9 component rows, 69 metric rows; `merge_component_staging.py --dry-run`: +9 components, +69 metrics,
0 errors (the 2 warnings name merged rows of other batches). Page-1 titles match the source rows. jin2018 page 1 is
Jin, Polcawich, Morton, Bowers, "Piezoelectrically tuned silicon nitride ring resonator", Optics Express 26(3) 3174
(2018), so the corrected title is the cached paper; no stop. None of the four is another paper or an erratum.
`garbled_text_layer` false for all; figure values checked on the page renders. No EO-modulator metrics (rule 2). No
rows for these sources were in `data/components/` before this batch.

## lit:jin2018 (Optics Express 2018, piezoelectrically tuned SiN ring)

Components: 5 (3 fabricated, 2 design). Metric rows: 35. Journal extension of the authors' IPC 2017 paper (ref. [8],
merged as lit:jin2017): values kept under the D408 journal-extension clause, cross-noted. Fig. 5(b) carries the same
"1 FSR = 0.412 nm" label as jin2017.
- `cmp_lit_jin2018_sin_ring_r580` (`resonator.ring`, sin, 11): Q 8.6e4 TM and 1.0e6 TE (`q_loaded`, measured,
  unqualified Q); propagation-loss upper bounds 0.30-0.35 dB/cm TE and 0.65-0.75 dB/cm TM (`le` + range, `derived`
  from the fitted round-trip losses, includes add / drop coupling losses); FSR 0.412 nm (`author_estimate`, figure
  label, measured or calculated not stated, jin2017 precedent); tuning range 0.412 nm at 16 V (`derived`, jin2017
  precedent); geometry 5 (R 580 um, 2.2 um -> 2200 nm, 175 nm, BOX 4 um, cladding 1.5 um after CMP).
- `cmp_lit_jin2018_pzt_actuator` (`phase_shifter.other`, sin, 12): full-FSR (2 pi) tuning at 16 V
  (`phase_shift_pi` 2, measured); V_pi about 10 V TM and 10 V TE; capacitance 10 nF -> 1e7 fF (`derived`);
  measured mechanical resonances of the small-signal response: 265, 359, 430 kHz (group A), 600-1000 kHz range
  (group B), 1384 and 1700 kHz (group C); simulated fundamental resonance 550 kHz at 0 V and 16 V (Table 1).
- `cmp_lit_jin2018_design_dual_stripe_r80` (`phase_shifter.other`, design, sin, 6): simulated full-FSR tuning at
  30 V at R 80 um; V_pi about 20 V (`author_estimate`); simulated resonance 500 kHz (0 V) and 720 kHz (30 V); stripe
  1.5 um x 170 nm (figure labels).
- `cmp_lit_jin2018_design_soi_r45` (`phase_shifter.other`, design, soi, 5): simulated full-FSR tuning at 30 V at
  R 45 um; simulated resonance 780 kHz (0 V) and 1100 kHz (30 V); Si 600 x 250 nm (figure labels).
- `cmp_lit_jin2018_released_wg_no_pzt` (`waveguide_platform.straight`, sin, 1): 0.12 dB/cm TE by OBR (method
  `ofdr`), released waveguide without PZT processing.

Judgment calls:
- One physical device, two classes (D396): the ring (optical metrics, geometry) and the PZT actuator (tuning, electrical
  and mechanical metrics), cross-noted, as in jin2017 / dong2019.
- The static values come from the "best device" (undercut about 86 um / > 200 um), the small-signal response from the
  Fig. 4(d) device (about 75 um / > 155 um). The paper does not say whether these are two samples. Same design, so
  same component rows (rule 9); the device is named in each condition. Q values do not name a device.
- V_pi: the paper says the condition "is met for about 10 V in Fig. 6(a)", but Fig. 6(a) is the frequency response.
  The figure reference is kept as printed in notes.
- Proposed designs entered as `row_kind design` rows with Table 1 simulated values. The ring radius (80 / 45 um) is in
  the label and notes because `radius_um` is not allowed for phase_shifter. Polarization TE on the design
  `phase_shift_pi` rows comes from the Fig. 2 mode plots; Table 1 does not name it (noted).
- Fab `org_devcom_army_research_laboratory` on the ring and actuator rows, borderline (D84b): the acknowledgment
  thanks three US Army Research Laboratory staff for "contributions to the device fabrication and electrical
  characterization" (p.14). The fabrication text is passive. Not set on the unprocessed reference waveguide: the
  thanks are not tied to it. No facility named. Laser Doppler vibrometer use credited to individuals (not a facility).
- Platform of the SOI design is `soi`: "deeply etched" without a stated slab.

Values not entered and why:
- VpiL 3.6 V cm and VpiL-alpha 1.1 V dB (fabricated); estimated VpiL 1 V cm / VpiL-alpha 0.09 V dB (dual-stripe) and
  0.57 V cm / 0.57 V dB (SOI): no registry parameter (registry gap 1). The abstract prints "VpiL = 3.6 V dB", a unit
  typo against 3.6 V cm on p.11 (noted).
- Leakage ("tuning") current below 10 nA under 5 V, limited by equipment, p.1 / p.10: no current parameter, and the
  paper prints no power (registry gap 2). Rising leakage above 5-10 V and instantaneous failure at 25 V: notes.
- "Unattenuated tuning response up to 1 MHz" and the roll-off beyond 1 MHz: no 3-dB point stated, so `bw3db_khz` is
  not entered. RC corners of 300 kHz and about 1.3 MHz (shunted) are computed from the capacitance and the circuit,
  not measured.
- Ring round-trip losses 0.11-0.12 dB TE / 0.25-0.27 dB TM: no parameter. The dB/cm bounds derived from them are
  entered.
- Excess loss from PZT processing (0.1-0.2 dB/cm TE, 0.5-0.6 dB/cm TM) is a difference the authors attribute in part
  to coupling losses. Top-cladding roughness (RMS 20 nm, > 200 nm peak-to-peak) has no parameter. Fig. 5(a) notch
  depth: the notches reach the plot frame and may be clipped.
- Fig. 5(b) tuning slope: nonlinear and hysteretic. V_FSR and V_pi are entered instead; the 15 V / 20 V readings
  (about -0.40 / -0.45 nm) are in notes.
- Photoelastic penalty of 15-30 % (simulated), expected 1-10 us switching time, PZT e31,f (cited, ref. [13]),
  dielectric-constant hysteresis (Fig. 5(c)), actuator / trench offsets of 8 / 6 um (no parameter), Fig. 2 layer
  labels not tied to named layers (D156).

## lit:coddington2016 (Optica 2016, "Dual-comb spectroscopy", review)

Components: 0. Metric rows: 0. This is a review article on dual-comb spectroscopy (NIST authors). The authors
characterize no integrated or chip-scale photonic component. Every device value it mentions (microresonator, EOM and
QCL combs at repetition rates > 10 GHz; QCL dual-comb at 7-8.5 um with 64 teeth at 15 GHz; SNR and bandwidth
summaries in Fig. 6) comes from cited work (rules 1 and 3). The comb sources discussed are mostly mode-locked fiber
lasers (out of scope, D80f). Not stopped: the cached file is the correct paper; it simply has nothing to distill.

## lit:fang2008a (Optics Express 2008, DFB silicon evanescent laser)

Components: 1. Metric rows: 20.
- `cmp_lit_fang2008a_dfb_sel` (`laser.heterogeneous`, platform `other`, D47 / fang2006 and aihara2026 precedent;
  tag `dfb`): threshold 25 mA at 10 C; maximum output 5.4 mW (`author_estimate`: assumes 100 % internal QE of the
  on-chip photodetectors, ref_plane on_chip); series resistance 13 ohm; turn-on voltage about 1.8 V
  (`forward_voltage_v`, turn-on precedent); lasing peak 1599.3 nm and SMSR 50 dB at 90 mA; linewidth 3.6 MHz ->
  3.6e6 Hz (`derived`, best, halved from the 7.16 MHz self-heterodyne width by the authors); thermal impedance
  132 K/W (`derived`, ratio of the two measured slopes); self-heating shift 12.849 nm/W -> pm/mW and d-lambda/dT
  0.0971 nm/C -> 97.1 pm/K (`derived`, D256 / D80j); kappa about 247 cm-1 (`simulated`, FMM); grating pitch 238 nm,
  duty cycle 0.71 (definition not stated, D253), grating depth about 25 nm, rib etch 500 nm, Si width 1500 nm,
  height 700 nm, III-V mesa 14 um, gain length 200 um and grating length 340 um (two `length_um` rows, role in
  condition).

Judgment calls:
- `laser.heterogeneous` rather than `laser.dfb`: bonded III-V on Si follows the merged heterogeneous DFB rows
  (aihara2026, dong2025). DFB in label and tags.
- Two `etch_depth_nm` rows (grating corrugation vs rib etch) and two `length_um` rows (gain vs grating), told apart
  by `condition`.
- Fab empty: passive "fabricated on the silicon evanescent device platform [6]" (p.2). The acknowledgment thanks two
  named individuals for help with device fabrication but names no org. All authors are at UCSB, with no first-person
  fabrication statement (D80b).

Values not entered and why:
- Threshold current density 1.4 kA/cm2 and maximum lasing temperature 50 C: no parameter (registry gap 3, the
  owner-list "laser threshold current density" candidate).
- Taper loss about 1.2 dB per taper and reflection about 6e-4: cited from ref. [6] (rule 3). The 73 cm-1 kappa of
  passive Si rib gratings and the 4.5 ohm / 40 C/W of 800-850 um Fabry-Perot SELs belong to other devices whose
  measurement is not described here.
- QW / Si confinement factors (5.2 % / 59.2 %) and FMM indices: simulated inputs, no parameter.
- Integrated silicon evanescent photodetectors (240 um incl. two 80 um tapers): no performance reported (100 %
  internal QE assumed). Geometry only, so not a row.

## lit:roelkens2006a (Optics Express 2006, InP/InGaAsP laser and PD bonded on SOI)

Components: 3. Metric rows: 14.
- `cmp_lit_roelkens2006a_fp_laser_l500` (`laser.heterogeneous`, other, 5): 0.9 mW coupled into the SOI waveguide
  (`author_estimate`: theoretical fiber-SOI coupling efficiency assumed; pulsed; 20 C from the Fig. 7 label);
  threshold about 180 mA (`extracted_from_figure`, Fig. 7 knee, +/- 10 mA); length 500 um; ridge 3 um (text) and
  2.8 um (Fig. 7 label of the measured device), two rows with notes.
- `cmp_lit_roelkens2006a_pd_l50` (`photodetector.iii_v_on_platform`, other, 3): responsivity >= 0.23 A/W at 1555 nm
  (`author_estimate`, lower bound per the authors, waveguide-referred, ref_plane on_chip); dark current about 50 nA
  at -2 V; length 50 um.
- `cmp_lit_roelkens2006a_soi_polymer_iii_v_coupler` (`waveguide_platform.transition`, other, 6): simulated
  polymer/III-V butt-coupling loss 1.4 dB at the optimum 1.3 um polyimide height (incl. about 0.6 dB reflection;
  excludes the SOI inverted-taper section; c_band inferred); polyimide height 1300 nm, polymer width 3000 nm, taper
  length 175 um (Fig. 3 labels), Si 220 nm, BOX 1 um.

Judgment calls:
- The coupler is an on-chip transition between bonded layers on one die, so `waveguide_platform.transition` (rule 10 /
  D48). It is `fabricated` although only simulated values exist (D80e).
- Threshold current read from Fig. 7: the paper prints only the density. 10.4 kA/cm2 x 500 um x 3 um would give about
  156 mA against the ~180 mA knee. Not converted, because the current-spreading area is not stated (noted).
- Responsivity bias: the paper gives none. Fig. 8 shows the illuminated plateau from about -0.5 to -2 V (condition /
  notes).
- Fab empty: passive process description. Authors at Ghent University and TU Eindhoven (two unrelated orgs, D80b).
  The acknowledgment names funding programs only.

Values not entered and why:
- Threshold current density 10.4 kA/cm2: no parameter (registry gap 3). Residual absorber doping 2e16 cm-3: no
  parameter. DVS-BCB / SiO2 thermal conductivities: material values.
- Fig. 3 labels 590 nm, 390 nm and 175 nm cannot be tied unambiguously to the taper start width, an intermediate
  width, the tip or the BCB spacer (D156). The 300 nm aggregate BCB bonding layer is not a stated Si-to-III-V gap.
- The inverted taper's "high efficiency and large optical bandwidth" is cited (ref. [12]).

## Missing fab / facility orgs

- None missing as a new org. Alias gap: "US Army Research Laboratory" / "U.S. Army Research Laboratory" (jin2018 p.1
  affiliation and p.14 acknowledgment, fab role, borderline D84b) -> existing `org_devcom_army_research_laboratory`
  (renamed DEVCOM ARL). Neither printed former name is in `org_aliases.csv`. Proposed alias type: former name.
- General Technical Services (jin2018 p.14, employer of one staff member thanked for fabrication contributions): not
  entered (staff thanks, the fabrication place is ARL). Listed for the org round only if the coordinator wants it.

## Registry gaps (skipped value + locator, proposed definition)

1. `vpi_l_v_cm` on phase_shifter (already a candidate, D438): jin2018 VpiL 3.6 V cm (p.11; consistent with V_pi 10 V x
   ring circumference 2 pi x 580 um = 0.364 cm; the paper does not print L), design estimates 1 and 0.57 V cm (p.13). Proposed: "voltage-length product
   V_pi x L of a non-EO phase shifter as defined by the paper (length definition in condition)". A companion
   `vpi_l_alpha_v_db` (VpiL-alpha 1.1 V dB, p.1 / p.11) only if the coordinator wants loss-weighted figures of merit.
2. `leakage_current_na` on phase_shifter: jin2018 tuning (leakage) current < 10 nA below 5 V (p.1, p.10; equipment
   limited). Proposed: "DC leakage / holding current of a capacitive (piezo, ferroelectric, electrostatic) actuator
   at the stated voltage". Precedents put printed leakage power in `tuning_power_mw`; no power is printed here.
3. `threshold_current_density_ka_per_cm2` on laser: fang2008a 1.4 kA/cm2 (p.4), roelkens2006a 10.4 kA/cm2 (p.5).
   Proposed: "threshold current density as printed (area definition in condition)". Already on the day-206 owner list.
