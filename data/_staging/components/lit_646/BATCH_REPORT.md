# lit_646 batch report

Date 2026-12-16. Papers: xie2020b, fang2021a, lee2013b, lee2005, rasras2009a. Total 14 components, 97 metric rows, 0 attribute rows (no modulator). Page-1 title checked for each paper. Dry-run merge: 0 errors.

## lit:xie2020b: 0 components

Invited review of thermally reconfigurable silicon photonics. Every device value in the text, Tables I-III and Figs. 1-13 carries a reference, the authors' own devices included (refs. [18]-[22], [69], [111], [120], [134], [155]). Uncited numbers are general statements only (about 0.1 nm per deg C ring tuning, p.14; 10-20 mW/FSR for doped-Si and graphene heaters, p.3, a summary of Table I). Conversions to mW/FSR are arithmetic on cited values.

## lit:fang2021a: 0 components

Invited overview of phase-change-material silicon photonics. Device figures are captioned as reprinted from cited papers (Figs. 2-11), the authors' own included (refs. [13], [14], [26], [36], [60], [73]).

- Table I (p.3), refractive-index and extinction contrast at 633 / 1310 / 1550 nm: GeTe, GST and GSST rows cite papers; the Sb2Se3 and Sb2S3 rows print no reference in the table, but they are bare-film contrasts with no device and the text cites refs. [38], [39], [59]. No component to attach them to.
- GeSe annealing (p.4): index change about 0.3 is cited ([62]); the authors' own remark that the transition is not reversible has no number.
- Typical losses of amorphous / crystalline GST (about 0.1 and 1 dB/um, p.15) and microring switch loss >= 1 dB: general statements.

## lit:lee2013b: 5 components, 29 metrics

- `si_wg_540`, `si_wg_700`, `polysi_wg`, `si_gc`, `ridge_ring`.
- Not entered:
  - Substrate leakage 0.2 dB/cm at 1550 nm (p.2, calculated): one part of the loss; in the notes of `si_wg_540`.
  - Coupler bandwidth: Fig. 4 shows two couplers plus 1.4 mm of waveguide with ripple; no width printed.
  - Poly-Si grating coupler and the 50 um bends: no separate value.
  - Comparison losses of refs. [10], [16], [17] (p.2).

## lit:lee2005: 1 component, 11 metrics

- `mems_microdisk`.
- Not entered:
  - Fig. 1(b) calculated add-drop response (assumes Q = 1e6; not this device).
  - 70 V for full 1.4 um displacement (p.2, simulated) and actuator spacing 4.5 um: in component notes.
  - 5.7 and 5.2 dB dips of other modes at 61 V (Fig. 4(b)): in the note of the 9 dB row.

## lit:rasras2009a: 8 components, 57 metrics

- `vernier_pole_zero_filter`, `tunable_apf_ring`, `wg_w0p5um`, `wg_w2um`, `facet_coupler`, `ge_pd_l100`, `ge_pd_l40`, `ge_pd_l20`. Different chip from the merged rasras2009 (BAE Systems foundry, 3 um oxide, 0.2 um core).
- Not entered: calculated filter response (Fig. 1(b)); OSNR values of the error-rate curves (receiver-side OSNR is outside `osnr_db`); responsivity points at other wavelengths of Fig. 7; the 30 GHz step between the tuned passbands of Fig. 4 (a setting).

## Judgment calls for the auditor

1. lee2013b gate-layer waveguide: one row for the 540 and 700 nm designs (`width_nm` 540..700), because Table I prints one value for both. Two rows would repeat the same number.
2. lee2013b grating coupler 5.8 dB entered `per_coupler`, `measured`, with one bend in `includes`: half of the Fig. 3 intercept (about 11.5 dB, two couplers plus two bends) is 5.75 dB. The paper does not state the halving.
3. lee2013b ring loss 3.3 dB "extrinsic round-trip loss": `author_estimate`. Not reproduced: Q 5000 with the printed FSR and an extinction above 20 dB gives about 4.8 dB intrinsic loss per round trip; Q > 5000 is a bound, so the two can still be consistent.
4. lee2005 Q 7700 and width 0.23 nm disagree (1535.75 / 0.23 = about 6700); both entered as printed, with a note. The paper's unqualified Q is stored as loaded Q; the paper says the disk is under-coupled.
5. lee2005 90 nm gap at 61 V: `author_estimate` (from the coupling model). It conflicts with Fig. 4(a), which gives about 0.55 um at 61 V; in the note.
6. rasras2009a filter class `wdm.other`, as the merged rasras2009 filter; munk2019 (ring-nested MZI tree) is `wdm.cascaded_mzi`.
7. rasras2009a passband loss 9.2 / 8 dB read from Figs. 4-5 with scope `unspecified`: the reference level of the plotted transmittance is not stated.
8. rasras2009a conflicts: Fig. 3 caption 50 GHz vs plot label and text 25 GHz (25 used); chip 10 x 1 mm in text vs 5 x 1 mm2 label in Fig. 2 (text used); crosstalk 30 dB in text (> 30) and abstract (about 30) vs > 29 dB in the caption; 21 dB in text vs 22 dB in the caption (text used).
9. rasras2009a waveguide losses `author_estimate` ("estimated as", no data or method). The heater power (< 200 mW per filter) and tuning range (> 12 nm) are `measured` as stated results although no data are plotted.
10. rasras2009a detector with "vertical" in the text but lateral implants in the process description: class `photodetector.ge_waveguide`; conflict in notes.
11. rasras2009a responsivity: the printed 0.75 A/W plus figure readings at 1550 and 1570 nm for each length.
12. rasras2009a error-rate and eye results entered as `data_rate_gbps` on the 100 um detector, although the light passes the filter first.
13. Lengths printed in um and stored in nm are `derived`.

## Missing orgs

- None missing from the registry for entered rows (`org_ibm`, `org_mosis`, `org_university_of_california_los_angeles`).
- rasras2009a: foundry unnamed ("a CMOS foundry", 300 mm SOI wafers, p.2 Sec. III); fab left empty, all authors at Alcatel-Lucent / Bell Laboratories.
- fang2021a acknowledges the Washington Nanofabrication Facility and the Molecular Analysis Facility (p.1); no rows, so not used.

## Registry gaps

- Actuation voltage of a continuously tuned MEMS coupler (lee2005: 61 V for 9 dB, p.3; about 70 V simulated for the full 1.4 um stroke, p.2). `pull_in_voltage_v` excludes drive voltages. Proposal: `actuation_voltage_v`, unit V, classes resonator, phase_shifter, switch_fabric, splitter: voltage of a MEMS actuator for a stated state or displacement (state in condition, basis measured or simulated).
