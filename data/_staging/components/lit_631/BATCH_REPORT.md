# lit_631 batch report

Distilled 2026-12-15. Papers: lit:juodawlkis2011, lit:norman2019, lit:tol2017, lit:kurczveil2011. Totals: 22 components, 135 metrics, 0 attributes (no modulator rows).
Validation: `merge_component_staging.py data/_staging/components/lit_631 --dry-run`: 0 errors.
Page-1 titles checked: all four cached texts are the listed papers. No rows for these papers existed in `data/components/`.

Rule used for restated results: a value is left out when its sentence, figure or device description points to an earlier paper of the authors, or when the same device is already in `data/components/`. A value with no reference is entered, and the note says that an earlier publication is not excluded where that is a real risk (zaman2008 precedent, D945; D259 / D408).

## lit:juodawlkis2011 (JSTQE 2011, invited, SCOW emitters): 3 components, 14 metrics

- `scowa_high_gamma` amplifier.soa (8): packaged 1 % confinement device of Fig. 12. 30 dB gain, 0.4 W saturation power.
- `scowa_hi1060_butt` fiber_chip_coupler.edge (4): > 80 % butt coupling to HI1060 Flex fiber, typical mode widths.
- `scowecl_second` laser.ecl (2): second improved external-cavity laser of Fig. 22. 330 mW, RIN about -163 dB/Hz.
- Not entered, restated:
  - Low-confinement packaged SCOWA (Figs. 6, 8-12: 14.9 dB, > 100 nm, NF 4.6 / 5.5 dB, 0.8 W, 17-18 dB TE/TM, > 90 % lensed-fiber coupling): ref. [8], already in as juodawlkis2009. NF method: refs. [10], [46].
  - First bench SCOWA 0.63 W and 55 % coupling [7]; SMF-28 coupling 55-60 % (its lower end is the [7] value) and 70-75 % from overlap integrals; early packaged device NF 9 dB, 4 dB coupling loss [47].
  - Two-section SCOWA: 14.3 % efficiency, 28.5 dBm [48].
  - Mode-locked lasers: 4.3 GHz, 250 mW, 10 ps [54], [55]; 8.6 GHz colliding-pulse [60]; 10.24 GHz fiber ring, 0.38 fs and 7.3 fs jitter [61]-[64].
  - External-cavity lasers: 88 mW, 130 kHz [66]; 0.37 W, 0.9 A, 35 kHz / 1.75 kHz, -162 dB/Hz, SMSR > 80 dB [67]; 0.46 W with the 10 % grating [68].
  - SCOW lasers 0.6-1.8 W, internal loss about 0.5 cm-1 [28]-[31].
- Not entered, model values: simulated Fig. 7 curves, two-photon absorption and recombination coefficients, typical series resistance 0.12 ohm and turn-on voltage 0.89 V (simulation inputs, p.5).
- Conversion efficiency (11 % low, 8 % high confinement, p.9): no amplifier parameter, see gaps.
- Fab / facility: none stated. No missing org.

## lit:norman2019 (JQE 2019, invited review, QD lasers on Si): 3 components, 36 metrics

- `qd_soa_on_si_3mm` amplifier.soa (6): 25.4 dB, 30-40 nm, p.6 and Fig. 11, no reference cited.
- `qd_fp_width_series` laser.other (24): thresholds of Fig. 13 (three lengths, 2-10 um ridges), vector marker positions.
- `qd_microring_pmd_series` laser.other (6): thresholds of Fig. 14 (radius 15-50 um), image reading.
- Not entered, restated or adapted: Fig. 5 [29], Fig. 6 [34], Fig. 8 [44], Fig. 15 [56], Fig. 16 [58] (4.1 Tb/s, 286 fs, -133 dB/Hz; device already in as liu2019b); 220 C lasing [5]; sub-mA rings [55] (wan2017a); lifetimes [53]; all other cited values.
- Not entered, no parameter: linewidth enhancement factor, Fig. 7; its text also cites [41]. Extrapolated lifetime about 100,000 h at 60 C ("some devices", p.8).
- Fab / facility: none stated. Template supplier as printed: NAsPIII/V, GmbH (p.3), a wafer supplier, not a fab.

## lit:tol2017 (JSTQE 2018, invited overview, IMOS): 8 components, 30 metrics

- Table I rows without a reference: `imos_awg` (3), `imos_ring_r7` (2), `imos_mmi_1x2` (4), `imos_gc_dielectric` (4).
- `imos_gc_nanoantenna` (4): 13 dB, 36 nm, "preliminary characterization", p.3-4.
- `imos_dbr_laser` (5) and `imos_dbr_mirror` (6), p.5. `imos_pin_pd` (2), p.5.
- Not entered, restated:
  - Waveguide 2.5 dB/cm [19], [20]; bend [24]; planar concave grating [25], [26]; polarization converter [27]; metal grating coupler [28].
  - Twin-guide amplifier: 55 %, 45 cm-1, 97 % taper [34]. Ring laser: 200 mA, 135 uW, 25 dB [35].
  - UTC detector [36], already in as shen2016. 17.4 Gb/s on the p-i-n detector [37].
  - Slot converter 0.2 dB [39]; simulated slot modulator [38], absorption modulator [41] and low-reflection MMI -38 dB [31].
- Not entered, no parameter: simulated back-reflection of the UTC (-29 dB) and p-i-n (-25 dB) detectors, p.6.
- Facility org_nanolab_tu_e on all rows (p.1 acknowledgment of cleanroom use). Fab empty. No missing org.

## lit:kurczveil2011 (JSTQE 2011, original research): 8 components, 55 metrics

- `awg_laser_4ch` (15), `fp_laser` (6), `hybrid_soa` (8), `awg_8ch_360ghz` (8), `si_rib_wg_2um` (9), `si_rib_wg_protected` (3), `si_hybrid_taper` (5), `si_facet_fiber` (1).
- Not entered:
  - 4.5 dB/cm for the unprotected AWG waveguides: assumed (p.3).
  - Taper loss about 1 dB: cited [13]. "Loss reduced by about 5 to about 1 dB/cm" for 2 um against 1 um width (p.2): ambiguous.
  - Threshold of about 100 mA after process fixes (p.6): projection.
  - Split of the extra 6 dB cavity loss (p.5): estimate.
- Not entered, no parameter: rise / fall time 190 / 240 ps, eye extinction 7.7 (7.8 in the text) dB at 1 GHz and 3 dB at 2.5 GHz.
- heck2012 (later review) restates this laser; it has no rows for it, so there is no duplicate.
- Fab: org_intel and org_numonyx only on the protected waveguide (silicon etch, p.3 and p.6). All other rows empty (passive wording). No missing org.

## Judgment calls for the auditor

1. norman2019 input saturation power: printed "10.9 dBm", entered as -10.9 dBm (`derived`). The page image has no minus sign, but the Fig. 11 input axis ends near -7 dBm and the gain is already compressed there. Alternative: drop it. Recommendation: keep.
2. norman2019 Figs. 13 and 14: one row per series with the dimensions in the conditions (shang2021a precedent). Fig. 13 platform is empty because its caption does not name the substrate.
3. norman2019 Fig. 14: text says "approaching 2 mA" at 15 um, the marker reads 2.7 mA. Figure value entered.
4. tol2017 Table I rows without a reference: the group's 2014 overview [14] is not in the corpus and could hold some of them. Recommendation: keep with the note.
5. tol2017 DBR laser and p-i-n detector: kept because their value sentences cite nothing; the ring laser is out because [35] introduces it. The section could also be read as all belonging to [35].
6. tol2017 nano-antenna: text gives measured values, while the Fig. 4(a) caption says the pictured device did not work. Drop the row if the two are taken as the same device.
7. juodawlkis2011 HI1060 Flex coupling: own result with no reference, but possibly older.
8. juodawlkis2011 RIN: printed "~163 dB/Hz" entered as -163; the plotted trace lies 1-2 dB higher.
9. kurczveil2011 AWG crosstalk 9 dB is the crossing level of neighbouring passbands (Fig. 5 marking), entered as printed in `crosstalk_db` with the definition in the condition.
10. kurczveil2011 laser subtype `laser.heterogeneous`; no multiwavelength subtype exists.

## Registry gaps

- Electrical-to-optical conversion efficiency of an amplifier: 8 % and 11 % (juodawlkis2011 p.9). `wpe_pct` is limited to lasers. Proposal: allow amplifier (added optical power over electrical input power). Known from liu2019.
- Eye extinction ratio of a directly modulated laser: 7.7 dB at 1 GHz (kurczveil2011 Fig. 12). `dynamic_extinction_db` is limited to modulators. Proposal: allow laser.
- Turn-on / turn-off time of a directly modulated laser: 190 / 240 ps (kurczveil2011 p.5). `rise_time_us` and `fall_time_us` are limited to phase shifters and switches. Proposal: allow laser.
- Linewidth enhancement factor of a laser or amplifier (norman2019 Fig. 7). Proposal: new parameter, unit 1, below or above threshold in the condition.
- Back-reflection of a photodetector: -25 dB and -29 dB, simulated (tol2017 p.6). Proposal: allow photodetector in `back_reflection_db`.
