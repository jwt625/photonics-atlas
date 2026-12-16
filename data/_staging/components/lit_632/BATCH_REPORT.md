# lit_632 batch report (2026-12-15)

| paper | components | metrics | attributes |
|---|---|---|---|
| tan2023a | 1 | 4 | 0 |
| nelson2003 | 2 | 14 | 10 |
| total | 3 | 18 | 10 |

Both cached texts are their source rows' papers (page-1 titles checked). No earlier rows of either paper in `data/components`.

## tan2023a (multi-author co-packaged optics review, 40 p)

Entered: the 1310 nm CW laser of Sec. 3.3 (p.6, "we have developed", no reference): 80 mW at 50 C (text) and the top-bias
points of Fig. 6 at 20 / 50 / 70 C. It is the only own photonic device result found in the 12 sections.

Not entered:
- Table 1 (p.5) link budget: connector 0.5 dB, mid-board connector 0.5 dB, chip input / output 1.6 / 1.5 dB, routing
  0.5 dB, split 6 dB, modulator 7 dB, multiplexer 3 dB, laser-to-fiber 1.5 dB; 21.8 / 23.0 / 24.5 dBm per fiber / laser.
  Planning terms and requirements for an assumed 6.4 Tb/s engine, no device behind them.
- Table 2 (p.6) external laser source package about 18 W (8 x 0.96 W lasers, 4 x 1.2 W coolers), efficiency about 0.3 (p.5):
  budget for the same assumed package, input values assumed.
- Sec. 4 to 8, 11 and 12: every device value is credited to a numbered reference or is a generic requirement; SerDes, driver
  and receiver electronics are out of scope.
- Sec. 7.2 (p.14) VpiL about 1.5 V cm: cited. Sec. 7.3 (p.16) delays 11 / 10 / 21 ps: ref. [142].
- Sec. 9.3 (p.20) micro-bump pitch 40 um, TSV 10 x 100 um, solder-ball pitch 150 um, 67 GHz line: electrical packaging, the
  line result is credited to ref. [24] (no loss value printed).
- Sec. 13.2 (p.28) 151.76 C switch-chip temperature: thermal simulation of an electronic chip.

## nelson2003 (WDM interconnect with short pulses, 6 p)

Entered: the surface-normal GaAs MQW diode as a modulator (contrast ratio from text and Fig. 4, 3.3 V swing, device eye,
80 Mb/s link, size) and as a photodiode (two data results, array geometry).

Not entered:
- Gratings (about 60 % efficiency, 158 lines/mm), lenses, beamsplitters, Ti:sapphire laser: bulk optics and setup.
- 17 % of incident light modulated, 36 % / 4 % chip-to-chip signal transmission, 10 % fiber transmission, 0.5 nm channel
  separation (p.3, p.5): system values set by bulk optics.
- Fiber link below 10 Mb/s (p.4): limited by fiber coupling loss of the bench, not by the devices.
- 35 uW per diode at 400 Mb/s in a non-WDM link and the scaled 7 uW (p.5): receiver power, see gaps.
- 700 MHz (p.2): bandwidth of the test detector, not a device bandwidth.

## Judgment calls for the auditor

1. tan2023a laser kept although the paper is a review: own, uncited statement and figure. Class `laser.other`, platform
   empty (neither stated); the DFB entry of Table 2 is the assumed package, not this device.
2. Fig. 6 prints no unit on either axis. mW is taken from the text that cites the figure; the current unit is left as
   "not printed". Text (80 mW at 50 C) and figure (about 95 at the top bias) disagree; both kept with notes.
3. nelson2003 modulator as `modulator.free_space` (registry: free-space, surface-normal) rather than `eam`.
4. The same diode has one modulator and one photodiode row; the photodiode row rests on receiver data results only.
5. "950 MHz" / "700 MHz" data entered as 0.95 / 0.7 Gb/s, one bit per cycle, supported by the abstract's "approaching
   1 Gb/s"; basis `derived`.
6. Figure-read contrast ratios converted to dB keep `extracted_from_figure`; the printed 2:1 is `derived` (3.01 dB).
7. Row spacing 125 um ("separated by") read as center-to-center pitch.
8. `electrode_type` lumped is inferred from the two-pad diode drawing.
9. keeler2003 (lit_634, same group and issue) prints about 2:1 at 850 nm for 3.3 V and about 250 fF, apparently for the same
   diode design. nelson2003 holds the measured spectra (Fig. 4); the coordinator should compare the two batches so the
   contrast ratio is not counted twice.

## Missing orgs

None needed. MOSIS is `org_mosis`, but the paper names it only for the CMOS chip (p.1 Sec. II-A), so it is a note.
Hisense Broadband Multimedia Technologies is `org_hisense_broadband`; not entered as fab (no fabrication statement).

## Registry gaps

- Receiver power per diode at a stated rate (photodetector, uW or dBm): nelson2003 about 6 uW at 80 Mb/s (p.4), 35 uW at
  400 Mb/s (p.5). Proposed `receiver_sensitivity_dbm`: received optical power needed for the stated rate, criterion and
  average / differential definition in condition. The 6 uW is kept in a condition text.
- Optical bandwidth of a modulator's contrast ratio: nelson2003 approximately 5 nm (p.2). Proposed: allow
  `extinction_bw_nm` for `modulator`.
- Bonding / device yield: nelson2003 up to 98 % after flip-chip bonding (p.3). Proposed `yield_pct`.
