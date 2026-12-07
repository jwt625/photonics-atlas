# lit_476 batch report

Distilled 2026-12-06. Papers: lit:derickson1992, lit:kemal2019, lit:huang2006b, lit:coddington2008, lit:debregeas2014.
Result: 14 components, 66 metric rows, 8 attribute rows (`component_attributes.csv` for the one modulator row, as the
skill's modulator rules require). `merge_component_staging.py data/_staging/components/lit_476 --dry-run`: 0 errors
(the 3 warnings it prints belong to other batches). Page-1 titles match the source rows for all five cached files; none
is a correction or erratum. Notes grep: no rule numbers, decision ids, batch ids, e-mail or postal addresses.

| paper | components | metric rows | attributes |
|---|---|---|---|
| derickson1992 | 9 | 41 | 0 |
| huang2006b | 3 | 9 | 8 |
| kemal2019 | 1 | 9 | 0 |
| debregeas2014 | 1 | 7 | 0 |
| coddington2008 | 0 | 0 | 0 |

## lit:derickson1992 (IEEE JQE 1992, invited paper, IEEE scan)

Most of the paper reviews the UCSB group's earlier results with citations; only values without a credit were entered.
All numbers checked on the page renders (p.5, p.6 Table I, p.7 Fig. 8, p.8 Table II, p.9 Fig. 10); the
acknowledgment (p.15) and reference list (p.16) were checked on renders made in the scratch folder from `source.pdf`
(the `figures/` folder stops at page 14).

Rows:
- `mon_hml_21ghz` (laser.comb): three-segment monolithic hybrid ML 4-QW InGaAs laser, 2 mm, 40 um absorber: 21 GHz,
  2.1 ps, 0.04 pJ, 1580 nm, lengths (6 rows). p.5 "was fabricated and tested"; Table I row has no reference.
- `mon_pml_11ghz` (laser.comb): Table I row with no reference, no text description: 11 GHz, 5.5 ps, 0.53 pJ, 840 nm (4).
- `gs_qs_2seg_150um` (laser.other): two-segment bulk GaAs laser, 150 um / 16 um: gain-switched 13 ps / 3.4 pJ / 822 nm,
  Q-switched 15 ps / 4.0 pJ / 825 nm, lengths (8). p.5 "were fabricated and tested"; Table I rows without reference.
- `mon_ml_13ghz_bulk` (laser.comb): 2.75 mm bulk GaAs monolithic, 16 um segments, 13 GHz; pulse widths read off the
  log axis of Fig. 10 (active about 13.5 ps, hybrid about 6 ps) (5).
- `ecl_aml_grating_1p3um` (laser.ecl): Fig. 8 grating-closed external cavity: 7.5 ps (1).
- Table II (p.8) devices, all 5.5 GHz, same GaAs-AlGaAs QW wafer: `mon_2seg_qw_5p5ghz` (active + passive, 5 rows),
  `mon_3seg_qw_5p5ghz` (hybrid, 3), `ext_1seg_qw_5p5ghz` (active, laser.ecl, 4 incl. the 12 ps pulse width from p.7),
  `ext_2seg_qw_5p5ghz` (passive + hybrid, laser.ecl, 5): absolute / residual rms timing jitter and RIN at 100 MHz.

Not entered and why:
- Cited results: 0.6 ps / 0.024 pJ single-segment active ML [5]; 1.4 ps [7] and 3.5 pJ [8]; 2.5 ps / 0.7 pJ two-section
  passive [16]; pump-probe absorber recovery under about 15 ps (Fig. 4, [17]); Fig. 5 absorber photocurrent (device of
  [16]); 5.5 GHz [22] and 350 GHz [18] monolithic; Fig. 7 compression 3.5 ps to 0.5 ps at 2 GHz [27]; 0.5 ps jitter of
  [7]; Table I rows credited to [7], [16]/[27], [22], [38]; Fig. 14-16 colliding-pulse study (section opens with [27]).
- External three-segment hybrid ML laser, p.4 "was tested" (500 um, 16 um segments, 2.85 ps autocorrelation, 1.9 ps,
  1 THz, 0.18 pJ, 6 GHz): Table I credits the same row (1.9 ps, 0.18 pJ, 6 GHz, bulk) to refs. [16], [27] (own earlier
  work), and the text and table disagree on the spectral width (1 THz vs 900 GHz). Not entered.
- External-cavity device of Fig. 10 (500 um, 6.5 GHz in the text p.9, 6.1 GHz in the caption): repetition rate
  conflicts and its hybrid curve matches the credited Table I row above; pulse widths figure-only. Not entered.
- Fig. 3 two-segment active ML lasers of 450 um and 1000 um (round-trip 10 ps / 22 ps): autocorrelation traces only,
  no stated device value.
- p.11 40 GHz monolithic laser that self-pulsates at 1-2 GHz with an 80 um absorber and mode-locks with 40 um: no
  performance value.
- Table II passive external residual jitter printed "612.2 ps" (1.5 kHz-50 MHz), larger than the 12.2 ps absolute value
  of the same row: treated as a print error, not entered.
- Spectral widths in GHz / THz and time-bandwidth products of every own row (no laser parameter, see registry gaps);
  Fig. 8 0.22 nm spectral width (level not stated; `bw_fwhm_nm` is not allowed for lasers); Fig. 9 phase-noise curves;
  Fig. 10 repetition-rate detuning range.
- Sec. IV-V simulations (Figs. 11-13, 15, 17): generic models, no specific design.

Fab / facility:
- `org_palo_alto_research_center` set (borderline, noted) on the two bulk GaAs rows: acknowledgment p.15 "R. Thornton at
  the Xerox Palo Alto Research Center for providing 0.85 um devices", and the bulk GaAs active region is cited to
  Thornton et al. [20]. QW rows (0.84 um, Table II wafer) left empty with a note: only the wavelength links them.
- Missing alias: "Xerox Palo Alto Research Center" (p.15 acknowledgment) -> `org_palo_alto_research_center` (fab role).
- Missing org: "Rockwell International" (p.15 acknowledgment, "R. T. Huang at Rockwell International for providing
  1.3 um devices"; fab role for `ecl_aml_grating_1p3um`, the Fig. 8 device at 1.31 um). Fab left empty.
- 1.55 um material from "T. Tanbun-Ek, D. Coblentz, and R. Logan" (p.15): org not printed; material supplier, note only.

## lit:huang2006b (ISSCC 2006, Luxtera, IEEE scan)

Rows: `holographic_lens` (fiber_chip_coupler.grating, < 1.5 dB, scope unspecified, C band inferred; 1),
`mzm_2mm` (modulator.mzm: length, 10 Gb/s BER 1e-12, VpiL about 3.6 V cm per arm derived from about 5 deg/mm/V/arm,
loaded line 25 ohm, 2.6 mm2 total area; 5 + 8 attributes), `awg_4ch` (wdm.awg: 4 channels, spacing about 1.7 nm
read off Fig. 13.7.6, area < 0.6 mm2; 3). Values checked on the page-1 render and the Fig. 13.7.6 render (zoomed).

Not entered: AWG crosstalk improvement "over 16 dB" (an improvement, not a level; per-channel levels in Fig. 13.7.6
range widely); AWG tuner efficiency 90 deg/mA per 100 um arm (no parameter); driver active area 0.08 mm2 (electronics);
unloaded line impedance "> 25 ohm" (note only); modulator IL / ER (not stated); `drive` attribute (not stated).
`process_name` "0.13 um SOI CMOS process for PowerPC processors" as printed; the foundry is not named and there is no
fabrication statement, so fab is empty on all three rows (all authors at Luxtera). No missing orgs.

## lit:kemal2019 (Optics Express 2019; cached arXiv 1909.11174 v1)

Row: `qdash_mlld_25ghz` (laser.comb, inp): 25 GHz line spacing, 1545 nm centre, facet power > 18 mW (Tx, 300 mA) and
12 mW peak (LO, 200 mA), 9 dBm into the first EDFA (Tx, 278 mA), RF linewidth < 20 kHz at the WDM operating points,
combined Tx-LO beat Lorentzian linewidth 5.1 MHz, ridge 1.0 um, length 1710 um (9 rows). Locators are pages of the
arXiv version (the source row lists the arXiv id).

Not entered: Fig. 2(d) FSR / RF-linewidth curves; 1.4 MHz FSR difference of the two chips; Fig. 2(e) spectra (no width
stated); WDM link results (external IQ modulators; aggregate rates are not device values); BER vs OCNR (Fig. 6).
Ref. [10] is the authors' OFC 2017 paper on the same experiment: the journal extension keeps its values. Fab empty (no
fabrication statement; authors at KIT, C2N, one now at Almae Technologies). No missing orgs.

## lit:coddington2008 (PRL 2008; cached arXiv 0710.3404 preprint)

0 rows. Values in the preprint: 100 MHz combs (fr = 100,016 / 100,017 kHz) from mode-locked ring fiber lasers,
155,000 lines over 1495-1620 nm, relative linewidth below 1 Hz, lock phase jitter 0.27-0.47 rad (0.22-0.38 fs),
35 dB broadband SNR, 1.6 mrad phase scatter, 20 pW-2 nW per tooth, AOM-limited 125 nm bandwidth, HCN cell line centres.
All belong to fiber mode-locked lasers (fiber lasers are out of scope) or to the spectroscopy measurement (HCN gas
cell, not a component). Had any value been entered it would carry a note that it comes from the arXiv preprint.

## lit:debregeas2014 (ISLC 2014, Alcatel-Lucent Bell Labs, IEEE scan)

Row: `rsoa_plc_tunable_laser` (laser.tunable, platform other as for other hybrid gain-chip lasers): threshold 10 mA,
+5 dBm at 200 mA, SMSR > 60 dB (all "typically"), 35 nm tuning, linewidth as low as 2 kHz, Rref FSR about 25 GHz and
Sagnac feedback about 25 % (design, author_estimate) (7 rows). `figures/` holds only `page_02.png`: page 1 was checked
on a scratch render of `source.pdf` (delta-n = 2 %, coupling 10 %, FSR 25 GHz, Sagnac 25 %, RSOA 1 mm, 10 deg facet).

Not entered: simulated 7 dB / 18 dB reflectivity contrast between Vernier coincidences (Fig. 1(c)); ring power coupling
10 % (laser row cannot carry `power_coupling_pct`; kept in notes); 5 nm Vernier coincidence spacing (notes). Fab empty:
the RSOA is "commercially available" with no vendor named, and the PLC fabrication is not described. No missing orgs.

## Judgment calls (for the auditor)

1. derickson1992 Table II (jitter, RIN) entered: no reference is printed on the table or its sentences (D408 reading),
   but Table I credits the pulse data of the same 5.5 GHz configurations to ref. [22], whose title is the same
   external-vs-monolithic jitter comparison. If the coordinator reads this as reproduced work (D259a), delete the four
   Table II components (`mon_2seg_qw_5p5ghz`, `mon_3seg_qw_5p5ghz`, `ext_1seg_qw_5p5ghz`, `ext_2seg_qw_5p5ghz`).
2. Table II configurations grouped by cavity type and segment count (4 rows, technique in condition) rather than six
   rows; the paper does not say whether active and passive two-segment runs used one chip.
3. derickson1992 21 GHz device: text (2.1 ps, 0.04 pJ) and Table I (2.2 ps, 0.03 pJ) disagree; text values entered,
   conflict noted. Gain-/Q-switched energies taken from Table I (the text names the gain-switched device twice). Text
   p.7 jitter (< 0.06 ps / 0.25 ps) vs Table II (65 / 240 fs): Table II entered.
4. Table I rows without a reference (11 GHz passive, 21 GHz hybrid, gain / Q switch) treated as the paper's own results.
5. External-cavity lasers with bulk lens / mirror / grating cavities kept as `laser.ecl` (semiconductor chip lasers);
   Fig. 8 grating result 7.5 ps entered (not credited), the 1.4 ps mirror result of the same device excluded ([7]).
6. Fig. 10 pulse widths read off a log axis (+/- 1.5 ps and +/- 0.7 ps).
7. PARC as borderline fab on the bulk GaAs rows only (acknowledgment + ref. [20]).
8. kemal2019: one component for both chips (same design and wafer, chip in condition); the 5.1 MHz combined beat
   linewidth entered as `linewidth_hz` with "combined" in condition; facet powers `author_estimate` (corrected by the
   stated 2 dB + 1 dB losses whose origin is not given); line spacing as `channel_spacing_ghz` (no pulse
   characterization).
9. huang2006b: holographic-lens loss `measured` (stated device value, method not described); VpiL derived from the
   printed deg/mm/V/arm; loaded line impedance `author_estimate` (measured or design not stated); `integration`
   attribute `monolithic` (photonics and driver in one CMOS process); AWG spacing from the figure.
10. debregeas2014: "typically" applied as `statistic: typical` to threshold, power and SMSR (one sentence).

## Registry gaps

- `pulse_spectral_width_ghz` (laser): optical spectral width of a pulsed / mode-locked laser in frequency as printed
  (derickson1992 Table I p.6: 500 GHz at 21 GHz, 550 GHz at 11 GHz, 4000 / 2400 GHz gain / Q switch).
- `time_bandwidth_product` (laser, unitless): pulse duration x spectral width as printed (derickson1992 Table I 1.1, 3.0,
  52, 36; p.7 0.30 with the grating).
- `phase_efficiency_deg_per_ma` (phase_shifter / wdm tuners): phase shift per mA of drive current at a stated length
  (huang2006b p.1: 90 deg/mA for a 100 um forward-biased PIN arm).
- `repetition_rate_tuning_range_mhz` (laser): detuning range of the drive frequency over which mode locking stays stable
  (derickson1992 Fig. 10, figure only, about +/-100 MHz).
- `bw_fwhm_nm` for lasers (derickson1992 Fig. 8 label 0.22 nm "spectral width"; level not stated, so it would still need
  a definition).
