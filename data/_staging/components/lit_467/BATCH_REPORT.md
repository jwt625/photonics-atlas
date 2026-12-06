# lit_467 batch report

Distilled 2026-12-05. Papers: lit:xiao2013b, lit:miller2012a, lit:martens2014, lit:shibata2003, lit:lee2008a. Totals:
7 components, 84 metric rows, 0 attribute rows (no modulator rows). `merge_component_staging.py
data/_staging/components/lit_467 --dry-run`: 0 errors (3 pre-existing duplicate warnings on other batches' rows).
Page-1 titles of all five cached texts match their source rows; none is a correction or another paper; no garbled text
flags. Table / inset values were read from page renders at 300-500 dpi (martens2014 Table I, lee2008a Fig. 3 inset,
shibata2003 Fig. 4); the text layer drops minus signs (lee2008a "-6 dBm" appears as "6 dBm").

## lit:xiao2013b (Opto-VLSI-based N x M wavelength selective switch)

Components / metrics:
- `cmp_lit_xiao2013b_wss_2x3_optovlsi` (switch_fabric.wss, platform other): 5 metrics (insertion loss about 15 dB and
  maximum 17 dB device_total, crosstalk > 40 dB, 2 inputs, 3 outputs).

Not entered and why:
- Loss breakdown of the 17 dB (collimator ~2, grating ~3, lens aberration ~2, Opto-VLSI ~10 dB, p.9): bulk-optics terms
  of unstated origin; in component notes only.
- Extra loss of about 6 dB with 16-pixel (0.84 nm) channels (p.8): an increment relative to wide channels, no parameter;
  notes.
- Spectral resolution 0.052 nm per pixel (p.5): no registry parameter (same gap as the yu2023a LCOS WSS); notes.
- Opto-VLSI typical response time about 10 ms and 256 phase levels / 3.3 V (p.3): general description of the processor,
  definition of response time not stated, sentence block closes with a citation of the authors' earlier paper; notes.
- 0.84 nm channel width: set by the pixel count, not a measured passband width.
- Wavelength: no value is stated with a wavelength; the C-band ASE input is the stated operating band (`band c_band`,
  `wavelength_inferred true`).

Missing fab / facility orgs: none (no fabrication statement; the Opto-VLSI maker is not named; no acknowledgment).

Judgment calls:
- Kept in scope as an LCoS free-space switch fabric with fiber I/O (same treatment as merged LCOS WSS rows).
- "Maximum measured total insertion loss 17 dB" entered with `qualifier le`; "around 15 dB" (abstract, conclusion) as
  `approx`; both `measured`, `device_total`.

## lit:miller2012a (All linear optical devices are mode converters)

- 0 components, 0 metrics. Theory paper (singular value decomposition of the device operator, alignment tolerance of
  mode couplers, impossibility of loss-less combining of orthogonal modes). No fabricated or designed component with a
  reported value; nothing entered.

## lit:martens2014 (Compact Si3N4 AWGs for very near-infrared wavelengths)

Components / metrics:
- `cmp_lit_martens2014_awg_12ch_2nm` (wdm.awg, sin; AWG 1): 18 metrics (IL 1.21 dB de_embedded, non-uniformity 1.28 dB,
  conventional crosstalk 20.1 dB, cumulative 16.9 dB, measured spacing 1.991 nm, centre 890.6 nm, design spacing 2 nm,
  3-dB bandwidth 0.59 nm, footprint 0.45 x 0.75 mm2, 12 channels, 60 arms, Si3N4 220 nm, oxide 2.6 um, etch 220 / 70 nm,
  widths 900 / 700 nm).
- `cmp_lit_martens2014_awg_12ch_1nm` (AWG 2): 16 metrics (IL 2.26 dB, 0.85 dB, 19.5 / 14.7 dB, 0.988 nm, 905.41 nm,
  design 1 nm, shared design / stack geometry).
- `cmp_lit_martens2014_awg_12ch_0p5nm` (AWG 3): 16 metrics (IL 3.99 dB, 0.96 dB, 8.2 / 4.2 dB, 0.498 nm, 905.38 nm,
  design 0.5 nm, shared design / stack geometry).

Not entered and why:
- Aperture widths 1.5 / 1.8 / 2.0 um (p.2): the paper does not say which width each Table I device uses; notes.
- Table II: comparison with other works not entered; its this-work column (892 nm, 0.34 mm2) differs slightly from
  Table I / text (890.6 nm, 0.45 x 0.75 mm2) and is quoted in notes.
- < 1 dB/cm waveguide loss at 900 nm (p.1): cited from the authors' earlier paper [17].
- Grating couplers: no performance value; not a row.
- 3-dB bandwidth and footprint of AWG 2 / AWG 3: not stated.

Missing fab / facility orgs: none. Fab `org_imec` on all three rows: the acknowledgment thanks "imec Leuven for Si3N4
processing" (p.4), a stated place of processing.

Judgment calls:
- Insertion loss scope `de_embedded` + `reference_structure` (each channel normalized to a two-GC reference with a short
  straight waveguide, p.2 Sec. IV; merged AWG majority convention). Abstract wording "after the subtraction of
  waveguides loss" quoted in the scope reasoning only.
- "Conventional crosstalk" (worst channel, peak minus highest other-channel peak within the 10-dB band) entered as
  `crosstalk_db` with the definition in condition (pathak2014 precedent, same group), not as adjacent crosstalk.
- Design channel spacings entered as `author_estimate` (design performance value, not stated as simulated).
- Widths printed in um converted to nm (`derived`).

## lit:shibata2003 (Silica-based 16 x 16 optical switch module with driving circuits)

Components / metrics:
- `cmp_lit_shibata2003_plc_switch_16x16_module` (switch_fabric.mzi_mesh, silica): 13 metrics (IL mean 5.6 dB and range
  5.3-6.3 dB over N = 256, ER mean 58.9 dB and range 51.5-62.7 dB, ER > 40 dB over 1500-1600 nm, PDL 0.11 dB mean,
  switching power 0.85 W per unit mean and 13.6 W total (derived, printed as 0.85 W x 16), switching time < 4.1 ms,
  16 x 16 ports, chip 100 x 100 mm).

Not entered and why:
- Driving-circuit values (1 MHz / 5 MHz clock, 0.26 ms idling time, three control terminals), module size 165 x 160 x
  23 mm, 66 cm waveguide-array length: electronics / packaging or no parameter; notes.
- Platform `silica` (paper: "silica-based", 0.75 % delta, PLC on a 6-in Si wafer); the Ge-doped core of the related
  goh2001 rows is not stated in this paper, so `ge_silica` was not used.

Missing fab / facility orgs: none missing from the registry ("NTT Photonics Laboratories" -> `org_ntt`, "NTT
Electronics Corporation" -> `org_ntt_innovative_devices` by alias).

Judgment calls (auditor):
1. Fab left empty: first-person "We fabricated waveguides ... using PLC technology" (p.2), but authors are split between
   NTT Photonics Laboratories (7, one formerly) and NTT Electronics Corporation (3); the registry has no parent link
   between the two orgs. Alternative: `org_ntt` for the chip (majority of authors; the 16 x 16 chip work of the same
   lab is fab `org_ntt` in goh2001). Recommendation: keep empty unless the coordinator treats NTT Electronics as an NTT
   sub-unit (D154 parent rule).
2. Module insertion loss scope `unspecified`: the paper does not state the reference planes (pigtails / connectors).
3. Switching time "< 4.1 ms" in `rise_time_us` (4100, `lt`, derived from ms) with "definition not stated".
4. PDL row carries 1550 nm `wavelength_inferred` (the paragraph's measurement wavelength).

## lit:lee2008a (All-optical comb switch for multiwavelength routing in Si photonic networks)

Components / metrics:
- `cmp_lit_lee2008a_comb_switch_1x2` (switch_fabric.other, platform empty): 18 metrics (passive through-port ER mean /
  std / range 23.0 / 3.2 / 16.9-28.6 dB and drop-port ER 16.7 / 1.2 / 14.5-18.7 dB over 47 resonances; drop-port IL
  1.4 / 0.5 / 0.6-2.4 dB de_embedded against the reference waveguide; active ER mean 5.6 dB and range 4.5-7.0 dB over
  20 channels; 20 channels switched; 1 input, 2 outputs).
- `cmp_lit_lee2008a_ring_d200um` (resonator.ring, platform empty): 6 metrics (FSR 0.8 nm and 104 GHz, 3-dB bandwidth
  10.6 GHz, radius 100 um derived from 200 um diameter, width 450 nm, height 250 nm).

Not entered and why:
- Power penalties 1 dB (through) and 2.3 dB (drop) at 10 Gb/s under active switching (p.3): no registry parameter
  (registry gap below).
- Passive 16 x 10 Gb/s (160 Gb/s) drop-port BER result, peak power about -6 dBm per channel (p.2): the sentence cites the
  authors' earlier conference paper [8], and no switch_fabric data-rate parameter exists; notes.
- Through-port passive IL: printed only as "negligible" (Fig. 3 inset).
- Transition times: "nanosecond" (no number); "less than 100 ps" is a projection for another pumping scheme.
- Pump 12.8 ns pulses / 102.4 ns period / about 100 mW before injection: conditions, not device metrics.

Missing fab / facility orgs: none (no fabrication statement; no facility acknowledgment; authors at Columbia
University and Cornell University).

Judgment calls (auditor):
1. Class `switch_fabric.other` (single 1x2 switch element, all-optical TPA pumping, not electro-optic, so not a
   modulator row) plus a `resonator.ring` row for the same physical ring (one row per class with a cross-note) to hold
   FSR, bandwidth and ring geometry, which switch_fabric does not allow.
2. FSR 0.8 nm / 104 GHz `author_estimate` (origin not stated; consistent with Fig. 2). 3-dB bandwidth 10.6 GHz entered as
   `author_estimate` because the sentence also cites refs. [2], [8] (borderline own value); alternative: drop it.
3. Platform empty: the paper never states SOI, a buried oxide or a cladding for this device (only general SOI remarks in
   the introduction).
4. Active ER rows `polarization tm` (TE discarded by a polarizer after the chip, p.2); passive statistics have no stated
   polarization.
5. The device was reported in the authors' earlier papers [7]-[9]; the 47-resonance statistics (Fig. 3 inset, "obtained
   from data shown in Fig. 2") and the 20-channel active results are claimed as this letter's results and were kept.

## Registry gaps

- Power penalty of a switch / filter path at a stated BER and line rate (lee2008a p.3: 1.0 dB through port, 2.3 dB drop
  port, 10 Gb/s NRZ, error-free criterion BER < 1e-12, p.3). Proposed `power_penalty_db` (switch_fabric, wdm, resonator):
  receiver sensitivity difference versus back-to-back at the stated BER, rate and format, positive dB.
- Spectral resolution / pixel bandwidth of an LCoS / Opto-VLSI WSS (xiao2013b p.5: 0.052 nm per pixel). Proposed
  `pixel_bandwidth_pm` (switch_fabric): optical bandwidth mapped onto one pixel column of the dispersive switch plane.
