# lit_384 batch report

Distilled 2026-12-02. Papers: lit:mueller2010, lit:stojanovic2018, lit:geis2004. Totals: 16 components, 54 metric
rows. Validator: `merge_component_staging.py data/_staging/components/lit_384 --dry-run` -> +16 components,
+54 metrics, 0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all three papers (no erratum, no other paper). None had merged rows.
mueller2010 is the arXiv preprint of the Nature Photonics paper: values and page locators are from the preprint
(noted on every row). geis2004 page 1 has no figure render in `figures/`: the page-1 text (inequality signs, units
lost in the text layer) was read from a page render made in the scratch folder.

## lit:geis2004 (directly heated SOI thermo-optic MZI switch, IEEE PTL 2004): 6 components, 26 metrics

- `direct_heated_si_arm` (phase_shifter.thermo_optic, 10): P_pi 6 mW (Fig. 1 single-heated-arm device), tau_0 0.45 us
  (small-signal, "these devices"), rise times 0.6 us (10-90 %, Fig. 2(b)), ~0.05 us over-driven (Fig. 2(c)),
  1.2 us to 20-dB extinction (2.8 tau_0, author_estimate), 0.01 us at ~23 mW (model extrapolation, author_estimate,
  D435); width 400 nm / Si 260 nm (derived, D157), BOX 1 um, length 110 um.
- `sw_single_arm` (switch_fabric.other, 2): ER > 20 dB typical ("usually", polarization dependent), length 110 um.
- `sw_diff_bias` (switch_fabric.other, 5): V_pi 12 V (signal terminal), P_Diff 0.5 mW, bias power ~20 mW, IL 2-3 dB
  (scope unspecified), 115 um (Fig. 2(a) label).
- `sw_9contact` (Fig. 3, 4): V_pi 3 V, P_Diff < 0.1 mW, P_Static 90 mW, IL 9-14 dB.
- `sw_17contact_500um` (3): V_pi 8 V at +/-10 V bias, 0.8 V at +/-100 V bias, heated length 500 um.
- `si_stub_contact` (waveguide_platform.other, 2): 1 dB (in-plane field, TE) and 1.5 dB (out-of-plane, TM) per contact,
  author_estimate (origin not stated).

Not entered: ~36 C arm temperature difference (rests on cited dn/dT, ref. [7]); failure at >= 300 V / > 340 C (no
parameter); ~1e4 ohm per um resistance (per-length, no parameter); free-carrier index change 1e-4 and 0.04 deg phase at
100 V (no parameter); calculated 1.4 tau_0 rise (duplicates the measured 600 ns); 19 % of T(t) from < 100 ns constants;
Sec. I platform comparisons (100-300 mW, 3-100 us, ~2 W overdrive [8]) are cited work; < 20 um turning radius and 1 m
waveguides (ref. [1]); 3 um contact-stub label (role not stated).
Fab / facility: none. All authors at Lincoln Laboratory, MIT; fabrication in passive voice (D80b); acknowledgment
thanks named staff only. Unibond wafers (ref. [6]) noted as wafer supply.

## lit:mueller2010 (graphene MGM photodetector, Nature Photonics 2010, arXiv copy): 4 components, 19 metrics

- `mgm_bilayer` (photodetector.graphene, platform other, 11): responsivity 6.1 mA/W max at V_B ~0.4 V (best,
  derived mA/W -> A/W), 1.5 mA/W at zero bias (linear to 10 mW), Fig. 3(c) bi-layer mean ~1.44 mA/W (n = 5,
  extracted), 3-dB bandwidth 16 GHz, 10 Gb/s open eye (error-free, BER not printed), saturation onset ~10 dBm,
  ~5 % vertical-incidence absorption (author_estimate), R_g 140 ohm max at V_G -5 V (series_resistance_ohm, li2017a
  precedent), 6 x 6 um active area, 250 nm finger width.
- `mgm_monolayer`, `mgm_trilayer` (1 each): Fig. 3(c) average responsivity ~0.64 / ~1.55 mA/W (n = 3 each,
  extracted, +/- 0.05 mA/W).
- `waveguide_pd_design` (row_kind design, platform soi, 6): simulated > 70 % absorption after 20 um at 1.55 um;
  graphene 0.55 x 20 um, Si wire 550 x 220 nm, 11 um2 active area.

Not entered: internal efficiency 15-30 % and 10-25 % at 633 nm (cited, refs. 6, 7, 9); > 500 GHz potential (ref. 17);
300 nm-6 um wavelength range (refs. 10, 11; claim); responses at 0.514 / 0.633 / 2.4 um (no values); ~50 meV built-in
potential (no parameter); 1 um finger spacing, 80 x 80 um pads, 10 nm oxide spacer of the design (no parameter);
photocurrent 15 uA at 10 mW (not defined as saturation photocurrent); dark current (ohmic I-V only, no value at a
bias); Fig. 1(e)/(f) two-finger FETs (no performance value); 0.6 um / 5 um spot sizes (setup).
Fab / facility: none. "Our MGM photodetectors are fabricated on ..." is passive with no org (D80b, D84a); all
authors at IBM T. J. Watson Research Center; acknowledgment is technical assistance and equipment loans.

## lit:stojanovic2018 (zero-change 45 / 32 nm SOI CMOS photonics, OE invited review 2018): 6 components, 9 metrics

Review rule: only values printed without a citation are entered (rule 3, D259; errandoherranz2019 / fontaine2022
precedents). Confirmed by repo data: the "227 k / 112 k intrinsic Q of 7 um undoped rings" (p.10, sentence without a
citation, after a ref. [19] sentence) are the merged lit:orcutt2012 values (ref. [19]; q_intrinsic 227000 at 1280 nm,
112000 at 1550 nm), so they are restated and left out; the 45 nm passive paragraph is treated as a summary of [19].

- `esige_ring_pd_32nm` (photodetector.ge_waveguide, 1): 0.06 A/W at 1310 nm.
- `csige_ring_pd_32nm` (photodetector.ge_waveguide, 2): 0.13 A/W at -8 V (1310 nm from Table 3), > 12.5 GHz (13.5 GHz
  VNA limit).
- `pd_ring_32nm` (resonator.ring, 2): Q_L 6.5 k, Q_i > 15 k (author_estimate, D403), O band inferred.
- `si_wg_32nm` (waveguide_platform.straight, 1): 25 dB/cm at 1310 nm (Table 3).
- `gc_bidir_32nm` (fiber_chip_coupler.grating, 2): 4.9 dB per coupler, 84 nm 1-dB bandwidth (Table 3, bidirectional).
- `gc_bidir_45nm_1550` (fiber_chip_coupler.grating, 1): 10 dB per coupler at 1550 nm (Table 3, bidirectional).

Not entered: Tables 1 and 2 (other platforms; the "This platform" column summarizes cited work); 45 nm waveguide 3.7 /
4.6 dB/cm and ~3 dB/cm after substrate removal (ref. [19] paragraph); GC 1.5 dB / 78 nm / 2.5 dB pigtailed and Fig. 4
(refs. [24]-[26]); active-microring Q_i 18 k / Q_L 10 k / 3.2 THz FSR (refs. [28]-[30]), 20 pm/V and the ring heater
500 ohm / 3.8 uW/GHz (modulator, rule 2, and continuation of the cited [28]-[30] description); 45 nm eSiGe PD 0.55 /
0.5 A/W, 20 pA, 5 GHz (refs. [26, 33]); defect-based PD 0.15 A/W / 10 GHz (ref. [35]); C-band modulator Q_L 13 k
(ref. [34], modulator); 40 Gb/s NRZ / PAM4 transmitters, Q 5500, ER / IL, fJ/b (modulators / system, rule 2; PAM4 ref.
[31]); thermal tuner 5.4 mW / 8.2 nm / 3.53 uW/GHz (refs. [26, 38], [31]); receiver 8.6 uApp / 0.36 pJ/b (ref. [40]);
WDM links 11 channels / 3.2 THz, 2 nm spacing, 109 mW (refs. [38], [26]); Fig. 5(b) 11-channel row (modulator bank,
qualitative variation statement only); 32 nm dark current 150 nA (no bias stated, the parameter requires one); 32 nm
modulation 13.5 Gb/s (modulator).

Missing orgs (fab role, p.16 acknowledgment "the Trusted Foundries, MOSIS and the IBM/GlobalFoundries staff involved in
handling the design submissions"):
- "MOSIS" (MPW service; fab candidate under D398 / Contract v7; also missing for lit:abediasl2015).
- "Trusted Foundries" (printed program name; not the registered Trusted Access Program Office of lit:orcutt2012 by
  name; alias or new org for the org round).
Facility: "Berkeley Wireless Research Center (BWRC) staff" thanked (p.16): staff thanks, not entered (D72).

## Judgment calls for the auditor

1. stojanovic2018 fab = org_ibm + org_globalfoundries on all 6 rows as borderline (D84b): the only basis is the
   acknowledgment of IBM/GlobalFoundries staff handling the design submissions plus the "GF 45RF / GF 32nm" process
   labels of Fig. 1; no fabrication sentence names a foundry. Alternative: fab empty with process_name kept (D433).
2. stojanovic2018 32 nm values (PD responsivities, bandwidth, ring Q, Table 3 waveguide / GC) are entered because no
   citation is printed next to them, although Sec. 3.1 cites refs. [22, 23] for the 32 nm platform. The 45 nm 1550 nm
   GC 10 dB (Table 3) is entered on the same basis though the rest of that column is credited to [19] / [34] / [35] in
   the text; both are possible D259 removals if the auditor reads Table 3 as a summary of cited work.
3. stojanovic2018 "These devices exhibit a >12.5 GHz ... and 150 nA" (p.12): bandwidth put on the cSiGe row only
   (Table 3 pairs it with 0.13 A/W; either reading of "these devices" includes cSiGe), not on eSiGe (D159 note).
4. stojanovic2018 resonant SiGe PDs classed photodetector.ge_waveguide (de2020 precedent for the same kind of device).
5. geis2004 split: one phase_shifter row for the directly heated arm (P_pi, tau_0 and all switching times, D396 /
   espinola2003 pattern) and four switch_fabric.other rows by contact layout. The phase-shifter row combines the
   Fig. 1 device (P_pi) and the Fig. 2 device (times); the arm design is the same strip waveguide, the contact layouts
   differ. Auditor may prefer the timing rows on `sw_diff_bias`.
6. geis2004 wavelength: 1500 nm with `wavelength_inferred` (abstract "operating at 1.5 um", no wavelength with the
   values, rule 8). P_Diff signal-terminal powers entered as p_pi_mw with the bias power in the condition and a separate
   power_consumption_w row.
7. geis2004 per-contact loss as a `waveguide_platform.other` component (author_estimate, origin not stated); in-plane /
   out-of-plane field read as TE / TM.
8. mueller2010 Fig. 3(c) populations: single- and tri-layer as their own rows, the bi-layer mean on the main bi-layer
   row (same design class; whether it includes the main device is not stated). Platform `other` for the vertical-
   incidence device (graphene on SiO2 / Si, no guiding stack).

## Registry gaps

- Photodetector finger / electrode gap of an MSM or MGM detector (mueller2010 1 um, p.2): `gap_nm` is not allowed on
  photodetector; proposed: allow `gap_nm` on photodetector as "electrode / finger spacing of an MSM-type detector".
- Heater resistance per unit length (geis2004 ~1e4 ohm per um, p.1): proposed `heater_resistance_per_length_ohm_per_um`
  (phase_shifter) or leave in notes.
- Maximum operating (failure) temperature / voltage of a heater (geis2004 >= 300 V, > 340 C, p.1): no parameter;
  low priority.
- Dark current with unstated bias (stojanovic2018 150 nA, p.12): `dark_current_na` requires a bias; no route to record
  a printed value whose bias is not stated.
