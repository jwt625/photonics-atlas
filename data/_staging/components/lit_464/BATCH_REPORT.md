# lit_464 batch report

Distilled 2026-12-05. Papers: lit:halir2014a, lit:xiao2013a, lit:zhu2011, lit:chen2008, lit:lamponi2011. Totals:
6 components, 62 metric rows, 0 attribute rows (no modulator rows). `merge_component_staging.py
data/_staging/components/lit_464 --dry-run`: 0 errors (3 pre-existing duplicate-value warnings on other batches' rows).
Page-1 titles of all five cached texts match their source rows; none is a correction or another paper; no garbled
text flags. Equation and table text of xiao2013a is fragmented in the text layer: Table 1 and Fig. 3 values were read
from the page renders (p.7, p.8). No existing rows for these sources in `data/components`.

## lit:halir2014a (invited review: Si waveguide devices with sub-wavelength gratings)

- 0 components, 0 metrics. Invited review; every device result is credited to a cited paper: SWG grating couplers
  (-4.2 dB / ~60 nm / 1.5 % reflection and the apodized -3.7 dB / 55 nm device, ref. [7], the authors' own 2010 paper;
  -5 dB DUV [28]; [29]-[41], [49], [54]; Table I overview), SWG-cladding MMI hybrid [60], SWG-slot MMI [11],
  colorless directional coupler [12], wavelength-independent MMI [13]. Values reproduced from the authors' own
  earlier papers and from other groups are cited values and are not entered.
- Generic simulated overlaps in Sec. III (fully etched grating p_ol 35 %, uniform SWG 73 % and apodized 94 % [49])
  describe no specific component with geometry; not entered.

## lit:xiao2013a (bandwidth analysis of waveguide grating couplers, theory)

Components / metrics:
- `cmp_lit_xiao2013a_sin_gc_c4` (fiber_chip_coupler.grating, row_kind design, sin): 8 metrics (simulated peak
  efficiency 45 % with BOX 2.2 um, simulated total 1-dB bandwidth 86 nm, emission rate 5142 dB/cm converted from the
  FDTD field decay 0.0592 per um, 8 deg incidence, period 1140 nm, fill factor 0.5, SiN 400 nm, BOX 2.2 um).

Not entered and why:
- C-I (poly-Si overlay GC, ref. [5]), C-II (shallow-etch GC, ref. [13]) and C-III (slot-waveguide TM GC, ref. [8],
  the authors' own 2012 paper): devices of cited papers. Their Table 1 FDTD / experimental bandwidths and efficiencies
  are cited; the formula bandwidths 48 / 44 / 56 nm and decay rates computed here rest on the cited structures, and
  the Sec. 3 parameter sweeps (Figs. 4, 5, 7: bandwidth vs fiber position, beam waist, decay rate) are all on C-I.
  Judgment call: no rows for C-I to C-III.
- C-IV grating dispersion dn_w/dlambda -0.078 per um (no parameter; component notes), fiber x-position 3.8 um and beam
  waist 5.2 um (simulation inputs, in condition).
- Wavelength and polarization of the C-IV values are not stated: efficiency and emission rows carry `band
  unspecified` with a note.

## lit:zhu2011 (112 Tb/s SDM-DWDM transmission over a 76.8 km seven-core fiber)

Components / metrics:
- `cmp_lit_zhu2011_tmc` (fiber_interface.fan_out, platform empty): 9 metrics (per-core insertion loss 0.45-2.77 dB
  over both TMCs, means 1.48 / 1.26 dB, inter-core crosstalk 45-49 dB, means 47.4 / 47.1 dB, 7 channels, 46.8 um MCF
  core pitch, MCF core MFD 9.6 um at 1550 nm as author_estimate).

Not entered and why:
- The seven-core MCF itself (attenuation 0.23 / 0.37 dB/km center core and 0.26 / 0.40 dB/km outer-core average at
  1550 / 1300 nm, crosstalk below -40 dB over 1525-1575 nm on 23.5 km, cutoff ~1.44 um, dispersion 16.5 ps/km-nm,
  slope 0.06 ps/km-nm2, 9 um cores, 186.5 um cladding): a transmission fiber, not a chip-scale or fiber-coupled
  passive part (same treatment as link fibers in earlier batches). Judgment call for the auditor.
- Link values that include the MCF: total link crosstalk below -36.6 dB, worst-case center-core crosstalk below
  -30.6 dB, span loss 21-25 dB (includes the optical switch); transmission results (OSNR, Q2, BER, capacity):
  system-level, not component values.
- Per-core Table 1 values (14 IL, 12 crosstalk) entered only as range and per-unit means.
- No wavelength is stated for the Table 1 measurements: IL rows carry `band cl_band` inferred (connectors serve the
  C+L link), with a note.

Missing fab / facility orgs: none needed (fab empty: passive "was fabricated", authors at OFS Labs and Bell Labs,
Alcatel-Lucent; registry has `org_ofs_labs` and `org_alcatel_lucent_bell_labs` if a fab is ever assigned).

## lit:chen2008 (fabrication-tolerant chirped GC for a perfectly vertical fiber)

Components / metrics:
- `cmp_lit_chen2008_chirped_vertical_gc` (fiber_chip_coupler.grating, soi, fab `org_imec`, process_name
  "193-nm optical lithography at IMEC"): 18 metrics (CE > 34 % loopback_half at 1550 nm TE, 3-dB bandwidth 45 nm,
  back reflection into the fiber 12 dB at 1550 nm, duty-cycle sample range 31.5-35 % (n 6) and 40-45 nm bandwidth
  range from Fig. 4, simulated 42 % / 48 nm, centre ~1550 nm, vertical fiber 0 deg, 22 periods, ~13 um long, 12 um
  wide, 70 nm etch, Si 220 nm, BOX 2 um, top oxide 0.75 um, average period 580 nm and rear period 590 nm).
- `cmp_lit_chen2008_uniform_vertical_gc` (fiber_chip_coupler.grating, comparison device, platform and fab empty):
  2 metrics (back reflection 8 dB at 1550 nm, peak CE ~19 % near 1526 nm read off Fig. 3).

Not entered and why:
- Duty cycle "53% slot:tooth" (front) / 66 % (rear): the definition is not unambiguous (slot fraction vs ratio), so no
  fill_factor (note on the component). Chirp parameter -120 nm and chirped-period count 9 (best simulated; not
  restated for the fabricated device): notes.
- ~5 dB lower back reflection into the waveguide than the uniform grating (relative, from FP fringe contrast) and the
  angular tolerance < 0.5 dB change for 2.9 deg (no parameter for an angular tolerance): notes.
- Fig. 2 simulated back reflection vs chirp parameter and Fig. 2(i) efficiency vs chirped-period count: design sweeps,
  not entered. SEM slot-width variation about 20 nm: note.

Judgment calls: loopback evaluation ("assuming the waveguide and tapers are lossless and that input and output
couplers have the same coupling loss") entered as `loopback_half` / `measured` (printed per-coupler number from the
paper's own pair measurement); the uniform comparison GC gets its own row with platform and fab empty because its
wafer and fabrication are not described.

Missing fab / facility orgs: none (`org_imec` exists).

## lit:lamponi2011 (low-threshold DVS-BCB bonded InP/SOI lasers with a double adiabatic taper)

Components / metrics:
- `cmp_lit_lamponi2011_fp_laser` (laser.heterogeneous, platform other): 13 metrics (threshold 30 mA at 20 C,
  4.5 mW max single-facet CW at 20 C, > 1 mW at 60 C, series resistance 5 ohm, slope efficiency 0.043 W/A, T0 69 K,
  CW up to 70 C = 343.15 K derived, simulated MQW confinement 11.3 %, emission peak
  ~1591 nm from Fig. 5, ridge 1.7 um, cavity 1700 um, gain section 490 um, BOX 2 um).
- `cmp_lit_lamponi2011_double_taper` (waveguide_platform.transition, platform other): 12 metrics (coupling ~80 % and
  power reflection 3 % = 15.2 dB, both author_estimate; SEM tip ~0.8 um measured; III-V start width 1.7 um, taper
  parts 30 / 150 um, Si 350 nm to 1 um, Si 400 nm, 180 nm etch, DVS-BCB ~80 nm as gap_nm, coupling section 230 um).

Not entered and why:
- Fig. 2 simulated coupling vs double-taper length for 0.4 / 0.8 / 1.0 um tips: the plotted length axis is not tied to
  the fabricated 30 + 150 um sections; designed 0.4 um tip not fabricated. Component note only.
- T1 = 94 K of the external efficiency (p.3 Sec. III): no parameter (registry gap below), as earlier T1 values.
- Threshold "larger than 50 mA in most published results" and the lowest-threshold claim: comparison with other work.

Judgment calls: coupling and reflection estimates have no stated wavelength: `band l_band` inferred from the
lasing spectrum (Fig. 5, about 1585-1595 nm). Confinement and estimates on a laser near 1590 nm put in L band.

Missing fab / facility orgs: none needed (fab empty: passive fabrication sentences, authors at IEF (CNRS), Ghent
University-IMEC and the III-V Laboratory). SOITEC named only as the SOI wafer maker (note).

## Registry gaps

- `characteristic_temperature_k` covers only T0 of the threshold; lamponi2011 T1 = 94 K (external efficiency,
  p.3 Sec. III) not entered. Proposed: widen the definition ("T0 of the
  threshold or T1 of the slope / external efficiency, which one in condition") or add `characteristic_temperature_t1_k`
  (K, laser).
- Angular misalignment tolerance of a grating coupler: chen2008 < 0.5 dB for 2.9 deg (p.2 Sec. IV, Fig. 3(ii)).
  Proposed `tol_angle_db_per_deg` is ill-posed; better `tol_0p5db_angle_deg` or a generic `tol_angle_deg` with the dB
  criterion in condition (deg, fiber_chip_coupler).
- Grating dispersion dn_w/dlambda (xiao2013a C-IV -0.078 per um, Table 1): no parameter; proposed
  `grating_dispersion_per_um` (1/um, fiber_chip_coupler), low priority.
