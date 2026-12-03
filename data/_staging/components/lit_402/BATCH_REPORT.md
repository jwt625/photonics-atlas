# lit_402 batch report

Distilled 2026-12-02. Papers: lit:heck2010, lit:kashiwazaki2020, lit:perez2023. Page-1 titles checked against the
source rows: heck2010 and kashiwazaki2020 match; perez2023 is the arXiv v1 preprint (2209.07443, dated 2022-09-16)
titled "High-performance microresonator optical parametric oscillator on a silicon chip" of the Nature Communications
paper whose registry title adds "Kerr" (same work, D430 / D433; journal version unread; every row note says so). No
file is a correction or another paper. Values were checked on the page renders (kashiwazaki2020 p.5 Fig. 1; perez2023
p.4 Fig. 2, p.6 Fig. 4, p.11 Supp. Fig. S1 / S2 / Table S1, rendered from the cached PDF into the scratch folder).

Validation: `merge_component_staging.py data/_staging/components/lit_402 --dry-run` -> +4 components, +31 metrics,
0 errors (the three warnings are on unrelated merged rows: guo2024a, ni2025b, yang2018c).

| paper | components | metric rows |
|---|---|---|
| heck2010 | 0 | 0 |
| kashiwazaki2020 | 1 | 8 |
| perez2023 | 3 | 23 |
| total | 4 | 31 |

## lit:heck2010 (invited review, UCSB / Intel; JSTQE 17(2), 2011)

0 rows. The paper states it reviews the hybrid silicon platform ("In this paper, we review", p.1; "We have reviewed
the work on sources, modulators, and receivers", p.11), and every device section points to the authors' own original
paper. Read at section level under D259 / D259a / D408 / D789 (invited progress review; review precedents D786, D829,
D831, D855, D865). Section by section:

- Hybrid III-V / Si taper, 0.6-1.2 dB typical transition loss, ~0.5 um tip (p.3 Sec. II-A): the cause sentence cites
  [26] and the Fig. 1(c) taper SEM is credited to [26] (= lit:park2007a); the same "0.6 to 1.2 dB" typical range is
  merged as `cmp_lit_park2007a_iii_v_taper-m2`. Reproduced.
- Hybrid DFB laser (p.3-4, Fig. 3-4, 7): paragraph ends "More details can be found in [32]"; values identical to merged
  lit:fang2008a (`cmp_lit_fang2008a_dfb_sel`: 25 mA at 10 C, 1.4 kA/cm2, 50 C, 13 ohm, 1599.3 nm, 50 dB SMSR, 3.6 MHz
  from 7.16 MHz, kappa ~247 cm-1); only the output power differs (4.3 mW here vs 5.4 mW there) and the grating length
  (360 vs 340 um). Reproduced.
- DBR laser (p.4-5, Fig. 5-7): device paragraph ends "More details can be found in [32]"; the Fig. 10 caption credits
  the 2.5 GHz DBR bandwidth to [35]; the 2.5 / 4.0 Gb/s sentence cites [32]. Values not entered: 65 mA threshold,
  11 mW front-mirror power, 15 % differential QE, 45 C, 2.6 V turn-on, 11.5 ohm, 1597.5 nm at 200 mA, 50 dB SMSR,
  2 pF / 7 GHz RC limit, ~2.5 GHz at 105 mA, kappa 80 cm-1, mirror reflectivities 97 % / 44 %, taper 1.2 dB.
- Microring lasers (p.5-6, Fig. 8-10): device paragraph "More details about the device design and fabrication can be
  found in [34]"; Fig. 10 is a calculation "using parameters and assumptions as mentioned in [34]". Values not
  entered: thresholds 8.37 / 5.97 mA at 10 C (150 / 250 nm gap), 2.02 / 1.43 kA/cm2, 1.39 / 1.33 V at 20 C, 31.4 ohm
  mean of 24 devices, 40 / 65 C maximum, confinement 15.2 % / 51.7 % (BPM). This is the one section whose original
  ([34], Liang et al. Opt. Express 2009) is not in the corpus, so the reprint could not be checked value by value:
  see question 1.
- Mode-locked lasers (p.6-7, Fig. 11-12): the device-introducing sentence cites [43] / [44] (D789). Not entered: RF
  linewidth 2-3 MHz at -20 dB, 0.36 ps jitter at 14 dBm RF, 6-10 ps pulses, < 1 nm / 9 nm 3-dB optical bandwidths,
  ~225 MHz optical linewidth, 100 kHz under injection ("preliminary experiments", device not named, D159).
- EAM and MZM (Sec. IV): EO-atlas scope (skill rule 2), and introduced with [48] / [49]. The 3.6 dB/mm hybrid
  waveguide loss and ~3 dB EAM on-chip loss belong to the EAM section.
- Preamplified receiver (p.9, Fig. 18-19): "Further device details can be found in [26]"; values identical to merged
  lit:park2007a (9.5 dB at 300 mA, 50 % QE, 5.7 A/W, 0.5 dB compression at 25 mA, 3 GHz, -17.5 dBm with [26]).
- SG-DBR-EAM with QWI (p.10-11, Fig. 20-24): "Details of this work can be found in [54]" (= lit:sysak2008); values
  identical to merged `cmp_lit_sysak2008_sgdbr_eam_laser` (0.5 mW at 170 mA / 10 C, 45 C, supermodes 1512-1554 nm with
  > 35 dB [54]); the "165 cm-1 and 3 dB/100 um" grating pair is the same printed pair sysak2008 left out.

Missing orgs: none needed (no rows).

## lit:kashiwazaki2020 (NTT Device Technology Labs + The University of Tokyo; APL Photonics 2020, CC BY)

1 component, 8 metric rows: `cmp_lit_kashiwazaki2020_ppln_wg1_45mm` (frequency_converter.shg, platform other as the
merged kazama2021 / kashiwazaki2021a ZnO:PPLN-on-LiTaO3 rows): SHG efficiency 1160 %/W at 1552 nm, 45 C, 3 mW
(measured); Eq. (1) fit a = 1210 %/W from the squeezing vs pump data (measured, kashiwazaki2021a m2 precedent);
phase-matching peak 1552 nm; poling period ~18 um, 45 mm length, ~6.0 um top width, 5.0 um core, 73.5 deg sidewall.

Not entered and why:
- Squeezing 6.3 +/- 0.1 dB, anti-squeezing 14.7 +/- 0.1 dB (20 MHz, 304 mW pump; p.7, Fig. 3), > 4.5 dB up to
  250 MHz (p.9, Fig. 4), parametric-fluorescence bandwidth 2.5 THz HWHM (p.9, Fig. 5(b)): no registry parameter
  (registry gap, below).
- Fitted detection efficiency eta = 0.79 (setup-level) and effective waveguide loss L_WG = 0.16 (p.7): L_WG rests on
  nominal homodyne terms (PD QE "about 99 %", 0.97 optics, 0.98 visibility) and is an effective loss for light
  generated along the guide, not an insertion or propagation loss; no OPA gain is printed, so no amplifier.parametric
  row (it would have no metric).
- Normalized efficiency in %/W/cm2: not printed, and the poled length is not stated (only the 45 mm waveguide).
- Photorefractive durability "over-100-mW CW pump at 20 C" (p.3): no parameter on frequency_converter.

Judgment calls:
- Fab empty: first-person "We fabricated ... by direct bonding and dry etching" (p.5, ref. 35) with authors at two
  unrelated orgs (NTT, The University of Tokyo; D80b, qi2024; same ruling as merged kashiwazaki2021a).
- 73.5 deg sidewall `design_target`: stated for "our waveguide" and used in the calculation, method not stated (the
  Fig. 1(c) SEM prints no angle). 5.0 um core is the calculation assumption also labelled on the Fig. 1(a) schematic
  of the fabricated waveguide (`derived`, um -> nm).
- PPLN-WG2 (LO mode shaper) has "the same structure" as WG1: one design row.

Missing orgs: none.

## lit:perez2023 (JQI / NIST; arXiv v1 preprint of Nat. Commun. 2023, CC BY)

3 components, 23 metric rows:
- `cmp_lit_perez2023_sin_ring_r23_gap300` (resonator.ring, sin): Fig. 2(d) idler / pump / signal Q_int, Q_ext and
  loaded linewidths (810 / 190 / 90 MHz) at the 300 nm gap; outer radius 23 um, FIB width 3060 / 2600 nm, 890 nm
  thickness, sidewall 74 deg (16 deg from vertical), gap 300 nm.
- `cmp_lit_perez2023_hopo_gap300` (frequency_converter.other, D396 function row of the same design): Fig. 3(a) device
  13.8 mW idler / 21 % (photon flux) at 87.3 mW on-chip pump; Fig. 4(b) device 18.3 mW / 29 % (best) at 84.5 mW;
  idler 1303 nm and signal 777 nm (Fig. 3(a) axis labels for 230 / 386 THz).
- `cmp_lit_perez2023_hopo_gap200` (frequency_converter.other, 200 nm gap sibling): 20.9 mW idler (best) / 15 % at
  190 mW on-chip pump (Fig. 4(a)).

Fab `org_ligentec` on all three ("Our devices were fabricated by Ligentec [15] through a photonic damascene process
[11]", p.3); `process_name` "photonic damascene process" as printed. No facility (FIB help thanked to a person).

Not entered and why: coupling parameters K vs gap (Fig. 2(c), ratio, no parameter, figure only); dispersion D in
ps/nm/km (Fig. 2(b); `gvd_ps2_per_km` is beta2, D not converted); frequency mismatch (Fig. 2(a)); "an FSR of 1 THz"
(p.5, comparison sentence citing [17], attribution ambiguous, D80i); signal-idler separation > 150 THz (THz only, no
parameter; `comb_span_nm` excludes THz-only spans); parasitic-sideband suppression > 40 dB / > 14 dB (Fig. 4(b), no
parameter); Fig. 3(b)-(d) gap-series and pump-power curves (figure only, no printed values); no threshold printed;
Table S1 setup path losses (setup, not a component).

Judgment calls:
- On-chip powers and efficiencies `author_estimate`: they are referred to inside the chip with the Table S1 "typical"
  path losses; A -> B (4.5 dB at 980 nm, 3.7 dB at 1300 nm) spans both facets and the split between input and output
  facets is not stated (hausmann2014 / li2025a precedent, D462). Alternative: `derived` under D394 if the auditor
  reads the calibration as the paper's own measured coupling loss.
- Q_int / Q_ext `author_estimate` (D403 / D418): the Fig. 2(d) Lorentzian fits are symmetric in Q_int / Q_ext and the
  paper does not describe how the regime was assigned, although the gap series (Fig. 2(c)) is consistent with it.
  Linewidths `measured` (printed fit labels).
- Idler Q_int: Fig. 2(d) label 3.3e6 entered; text p.5 prints 3.5e6 (D417 note). 200 nm gap efficiency: Fig. 4(a)
  label 0.15 +/- 0.02 entered; caption "about 0.14" (D417 note).
- Photon-flux efficiency stored in `power_conversion_efficiency_pct` with the definition in the condition
  (raghunathan2025 / zaske2012 precedent).
- Signal wavelengths of the Fig. 2(d) rows (777 nm) and the Fig. 4 idler wavelengths (1303 nm) are
  `wavelength_inferred` (axis ticks, resonance not printed); the Fig. 3(a) idler 1303 nm is stated (230 THz in the
  text, nm on the printed axis).
- Two 300 nm gap OPOs (Fig. 3(a), Fig. 4(b)) on one design row (rule 9), device named in each condition.

Missing orgs: none (`org_ligentec` exists).

## Questions for the auditor

1. heck2010 0 rows: confirm the section-level reading (D789). The microring-laser section is the only one whose
   original ([34]) is not in the corpus to verify the reprint; its device paragraph points to [34] for "design and
   fabrication" only. If ruled kept, the candidate rows are listed above (two gap designs, laser.heterogeneous or
   laser.other, platform other, fab empty: no fabrication statement).
2. perez2023 on-chip powers / efficiencies: `author_estimate` (facet split not stated) vs `derived` (D394).
3. perez2023 Q_int / Q_ext: `author_estimate` (D403) vs `measured` (gap series as regime evidence).

## Registry gaps (confirmed skipped values)

- `squeezing_db` (frequency_converter / amplifier.parametric): measured quadrature squeezing below shot noise at a
  stated sideband frequency and pump power; kashiwazaki2020 6.3 dB at 20 MHz, 304 mW (p.7, Fig. 3(a)); also merged
  kashiwazaki2021a notes (6.4 dB). Companion `antisqueezing_db` (14.7 dB).
- Generated-light / parametric bandwidth on frequency_converter (`bw_hwhm_thz` or a THz bandwidth with the criterion
  in the condition): kashiwazaki2020 2.5 THz HWHM (p.9, Fig. 5(b)).
- Signal-idler frequency separation on frequency_converter (`span_thz`): perez2023 > 150 THz (p.1, p.7); D575 lists
  "OPO span" as an open gap.
- Coupling ratio K = kappa_ext / kappa_int on resonator: perez2023 Fig. 2(c) (figure only).
