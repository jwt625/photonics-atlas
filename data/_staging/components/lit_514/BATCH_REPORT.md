# lit_514 batch report

Distilled 2026-12-08 (verified_on). Papers: leuthold2013, jiang2011, latkowski2015, ward2005. Page-1 titles match the
source rows for all four. Validation: `merge_component_staging.py data/_staging/components/lit_514 --dry-run`:
+7 components, +44 metrics, 0 errors. No modulator rows, so no `component_attributes.csv`.

| paper | components | metric rows |
|---|---|---|
| leuthold2013 | 0 | 0 |
| jiang2011 | 0 | 0 |
| latkowski2015 | 5 | 24 |
| ward2005 | 2 | 20 |

## lit:leuthold2013 (invited review, SOH electro-optic devices): 0 rows

Every device value is reprinted from the authors' own earlier or forthcoming papers (rule 3, D259 / D408 / D789 review
precedent):
- Strip-to-slot converter 0.02 dB per converter, 30-pair cascade, section lengths 4 / 8 um, 240 nm strip, 45 nm
  stripload (p.3-4, Fig. 2): "We summarize the results of this publication and refer the reader to [28]" (Palmer et
  al., IEEE Photonics J. 2013); caption also cites [28].
- 100 GHz SOH phase modulator (500 um, gate field 0.2 V/nm, p.6 Fig. 5(b), (c)): "taken from [48]" (authors' "to be
  published" paper).
- 1.5 mm SOH MZM: Vpi 2.5 Vpp, 800 mVpp drive, 320 fJ/bit terminated, 60 fJ/bit unterminated, C_MZM 378 fF, leakage
  < 2 nA / < 100 fA (p.8): "we recently characterized ... [52]".
- MZM 28 GBd BPSK / 4-ASK / 8-ASK 84 Gbit/s with EVM / BER (p.9 Fig. 9): [63]. IQ modulator QPSK 56 Gbit/s, 16QAM
  112 Gbit/s, EVM 14.2 % / 10.3 %, BER 1.2e-3 (p.9 Fig. 10): "reported also in [47]". IMEC / CEA-Leti fab sentence
  (p.8) belongs to the [47] device description.
- Liquid-crystal slot phase shifter 1.7 mm, VpiL 0.06 V mm, 80 pi, < 1 pJ, ~0.1 pF, 20 GOhm (p.9-10 Fig. 11): "In
  this section we report on a phase shifter ... [67]" (authors' SPIE 2013 paper); CEA-Leti fab sentence points to [16].
- Table I (p.3) interaction factors 0.33 / 0.82 / 0.30 / 0.62 / 0.23 are illustrative simulated waveguide examples, RF
  attenuation values cited to [32]; waveguide losses p.2 cited to [21]-[23].
- Not an EO-atlas row (no entry in `data/eo/papers.csv`). Judgment for the auditor: the review is strictly a summary of
  refs. [16], [28], [47], [48], [52], [63], [67]; if any of these is in the corpus, its values belong there.

## lit:jiang2011 (arXiv preprint of the Nature Photonics paper): 0 rows

Cavity-stabilized 578 nm laser on two 29 cm ULE Fabry-Perot reference cavities with fused-silica mirrors (2e-16
instability, 250 mHz linewidth, CTE zero crossings 32.2 / 31.1 C) and a Yb lattice clock. Bulk table-top optics, out
of the atlas scope (D411, bulk discrete resonators; D1081 bench-top free-space cavities). The 578 nm laser source is
not described. Nothing entered; arXiv copy is a preprint of the listed work (kept).

## lit:latkowski2015 (InP AMZI-tuned ring laser): 5 components / 24 metrics

- `cmp_lit_latkowski2015_amzi_ring_laser` (laser.tunable, inp; 18 rows): threshold 68 mA, slope resistance 5.36 ohm,
  SMSR 43 dB, linewidth 363 kHz (Hz, derived), SMSR > 30 dB (p.3 summary), tuning range 74.3 nm, 3 mW ex-facet
  (author_estimate), 1.05 mW in fiber at 140 mA (Fig. 3(b) read), mode spacing 5.4 GHz, AMZI FSRs 66 / 900 / 9000 GHz,
  simulated SMSR > 40 / > 30 / about 23 dB, simulated tuning > 40 nm, cavity passive loss 8 dB (roundtrip_loss_db,
  author_estimate), cavity length 16000 um (derived).
- `cmp_lit_latkowski2015_shallow_wg`, `_deep_wg` (waveguide_platform.straight, specification): 1-2 and 3-5 dB/cm
  typical, guaranteed 1530-1565 nm; deep min bend radius 75 um.
- `cmp_lit_latkowski2015_mmi` (splitter.mmi): typical 0.5 dB per MMI, `excess_loss_db`, author_estimate.
- `cmp_lit_latkowski2015_output_edge_coupler` (fiber_chip_coupler.edge): typical about 5 dB per facet to the lensed
  fiber (author_estimate), facet angle 7 deg (design).

Not entered and why:
- ERM 2 pi voltage -11.5 V for the 2 mm sections (p.6, p.7): `v_pi_v` holds pi values only (2 pi values in notes); in
  the laser notes. No separate modulator row (no other ERM value of its own).
- Platform ERM efficiency 15 deg/(V mm) (p.4) cited to ref. [18]; ERM speed "several GHz" and power < 10 uW (p.3) are
  technology statements without a device measurement.
- 9.6 THz tuning span (same quantity as 74.3 nm); 0.89 GHz (6.9 pm) acetylene line width (gas property);
  6.27 MHz (48 fm) scan step (registry gap below); specific contact resistance 5.36e-9 ohm m2 (no parameter);
  AMZI path-length unbalances 1263 / 97 / 9 um and the 0.7 um lithography definition (no parameter; notes).
- SOA (1 mm, 4 InGaAs QWs) and MIR: no own performance value; geometry in core_material.
- 40 nm SOA 3-dB gain bandwidth (p.5): simulation input of unstated origin, notes only.
- Simulated cavity mode spacing 0.05 nm (5 GHz, Fig. 2(a) inset): duplicate of the measured mode spacing.

Judgment calls:
1. Fab: three orgs on all 5 rows (Eindhoven University of Technology for the COBRA set, SMART Photonics, JePPIX as MPW
   broker): p.9 states two chip sets of the same design, one fabricated at COBRA and one via SMART Photonics through
   JePPIX, without saying which set produced the data. Alternative: fab empty on the laser rows (D159 analogue for
   sample identity). process_name "COBRA / SMART Photonics InP generic active-passive integration platform (MPW)".
2. SOA current conflict for the SMSR / linewidth point: text 134 mA (p.7), Fig. 4 panel labels 140 mA; kept in the
   condition, no `bias`. Mode spacing: caption 5.4 GHz vs inset label "FSR = 5 GHz"; 5.4 entered as measured.
3. Lasing wavelength 1546.2 nm on the SMSR / linewidth rows read from the Fig. 4(a) inset axis (`wavelength_inferred`).
4. AMZI FSRs: the text calls AMZI3 the smallest-FSR stage while assigning 66 GHz to AMZI1 (1263 um); rows name the
   unbalance, not the stage number. 0.9 / 9 THz converted to GHz -> `derived` (printed values calculated from design).
5. 3 mW ex-facet `author_estimate` (fiber power plus the typical ~5 dB coupling loss, Fig. 3(b) caption gives ~1.05 mW
   in fiber at 140 mA); kept with ref_plane chip.
6. Platform waveguide losses `specification` (p.6 "guaranteed in the C-band"; catalalahoz2026a / rombouts2024 style);
   MMI 0.5 dB as `excess_loss_db` (used per MMI in a loss budget beyond the ideal split; printed "insertion loss").
7. SMSR > 30 dB from the introduction summary (p.3) entered as measured with band unspecified.

Missing org alias: "COBRA Research Institute" (p.2 affiliation 1, p.6 Sec. 4, p.9 Sec. 6), a research institute of
Eindhoven University of Technology: alias candidate for `org_eindhoven_university_of_technology` (fab role).

## lit:ward2005 (Bookham DS-DBR laser with integrated SOA): 2 components / 20 metrics

- `cmp_lit_ward2005_ds_dbr_soa_laser` (laser.tunable, inp; 18 rows): fiber power > 14 dBm over 119 channels
  (1522.11-1569.12 nm), figure range 14.0-15.6 dBm, > 16 dBm best (channel 39, Fig. 10), 11.7 dBm lowest channel at
  45 C, 1.5 dB variation within a supermode, SMSR > 40 dB (25 C) and about 40 dB or better (45 C), RIN < -150 dB/Hz and
  figure range -156.5 to -152.3 dB/Hz, Lorentzian linewidth < 1 MHz (derived) and figure range 0.35-0.6 MHz,
  continuous tuning about 45 nm (typical device), calibrated span 47.01 nm (derived), 119 channels, rear-comb peak
  spacing 6.8 nm (design, simulated), facet coatings < 0.2 % (author_estimate), ridge about 2 um, facet angle 7 deg.
- `cmp_lit_ward2005_soa` (amplifier.soa; 2 rows): modelled gain 3-4 dB for 300-400 um (simulated), length 350 um.

Not entered and why:
- 3-4 dB SOA power boost (p.1 introduction): cited to the authors' OFC 2004 paper [6] (rule 3). The rest of the paper
  is a journal extension of that work and keeps its values (D408).
- Phase-current fine tuning of at least +/-17.4 GHz per channel before SMSR < 40 dB (p.6 Fig. 14): no GHz tuning-range
  parameter (registry gap below); notes.
- 2.3 dB power drop 25 to 45 C (p.7): no parameter; notes.
- Front chirped grating: designed total reflector bandwidth about 70 nm (central 50 nm aligned), measured flat over
  about 45 nm (Fig. 5), 300 um long; rear phase grating measured comb (Fig. 4, no absolute reflectivity scale): no
  separate reflector rows (no reflector-class value beyond these widths, which are not 3-dB or stopband widths);
  section lengths 500 / 100 / 300 / 350 um in core_material.
- Fig. 9 simulated linewidth / SMSR vs SOA current / length and the 5.0e-5 facet-reflection requirement: model
  requirements, not device values (SOA notes).
- "Typical power requirement specification 13 dBm" (p.4): customer requirement. Subband "typically 7 nm" (p.3),
  tuning "typically 45 nm or more" (p.2): general design statements; the measured 45 nm is entered.
- Reliability (Telcordia GR-468 qualification of the related three-section DBR process, p.7): no value.

Judgment calls:
8. Fab Bookham (`org_bookham`) on both rows as a borderline case: all authors at Bookham Inc., acknowledgment thanks
   the Bookham Caswell fabrication staff for the manufacture of these devices, process described in first person
   ("we have integrated", p.1-2). Alternative: empty (D80b strict reading).
9. Class `laser.tunable` for the DS-DBR (widely tunable DBR with comb reflector), consistent with andreou2019 /
   sampled-grating precedent; the SOA as a separate `amplifier.soa` row (D396) with only a simulated gain.
10. Tuning map / Fig. 6 data are from "a typical device", the channel results from "one of our modules" (Figs. 10-11,
    13-14) and the temperature study from "a DS-DBR module" (Figs. 15-16); one component row for the design with the
    device stated in conditions (no D159 conflict: each value is tied to its device in the text).
11. Linewidth bound and figure range `derived` / `extracted_from_figure` (MHz -> Hz conversion); the Lorentzian is
    inferred from MZI frequency-discriminator noise (method in condition).
12. Fig. 10 temperature not stated; set to 298.15 K from the module results at 25 C (note says so). Auditor may
    prefer empty.

Missing orgs: none beyond the COBRA alias above (Bookham Inc. -> `org_bookham`, SMART Photonics, JePPIX, Eindhoven
University of Technology are in the registry). Bookham Paignton (packaging site) is assembly only, not entered.

## Registry gaps

- Laser fine-tuning range in frequency, e.g. `fine_tuning_range_ghz` ("continuous frequency excursion around a set
  point using one actuator, criterion in condition"): ward2005 +/-17.4 GHz (p.6 Fig. 14).
- Laser wavelength / frequency scan step, e.g. `tuning_step_mhz` ("smallest demonstrated frequency step of a tuning
  sweep"): latkowski2015 6.27 MHz (48 fm), p.8-9.
- Laser output-power temperature sensitivity, e.g. `power_drop_db` over a stated temperature span: ward2005 2.3 dB
  over 25-45 C (p.7).
- Specific contact resistance (ohm m2) for laser / amplifier: latkowski2015 5.36e-9 ohm m2 (p.7).
- AMZI path-length unbalance `delta_l_um` for laser intracavity filters / wdm.cascaded_mzi: latkowski2015 1263 / 97 /
  9 um (p.6).
