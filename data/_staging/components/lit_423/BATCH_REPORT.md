# lit_423 batch report (distill, 2026-12-04)

Papers: lit:hjelme1991, lit:guo2022a, lit:kurczveil2016, lit:pezeshki2014. Totals: 16 components, 78 metric rows, 0
attribute rows (no modulator rows). `merge_component_staging.py data/_staging/components/lit_423 --dry-run`: 0 errors.

Page-1 check: all four cached texts are their source rows' papers. guo2022a is the arXiv v1 text (2203.16739) of the
Science Advances article (same title, CC BY 4.0); locators use the arXiv text pages.

## hjelme1991 (Semiconductor laser stabilization by external optical feedback, IEEE JQE 1991)

- 0 components / 0 metrics.
- General theory (generalized Langevin rate equation, linewidth / FM / RIN spectra) applied to normalized cases
  (mirror feedback, high-Q cavity feedback; free-spectral range in units of the relaxation-oscillation frequency,
  feedback levels -30 to -60 dB, Figs. 4-13). No device is designed, built or measured; nothing entered
  (theory precedent: miller2012, yariv2000).

## guo2022a (Chip-based laser with 1-hertz integrated linewidth)

- 4 components / 14 metrics:
  - `edbr_laser` (laser.heterogeneous, platform other): free-running integrated linewidth 1.4 MHz (beta line) and
    8.9 kHz (1/pi), both derived (MHz / kHz -> Hz); design kappa 0.875 /cm (kappa*Lg 1.75 over 20 mm, author_estimate).
  - `sil_spiral` (laser.sil, other): 8.7 kHz (beta line, derived), 620 Hz (1/pi, measured), 1 mW fiber-coupled output
    at the setup SOA input (measured, ref_plane fiber).
  - `spiral_135mhz` (resonator.other, sin): FSR 0.135 GHz (derived), q_intrinsic 164 million (author_estimate),
    0.0017 dB/cm (author_estimate, from Q), length 1.41 m, footprint 9.2 x 7.2 mm, design minimum bend radius 2 mm.
  - `res_5ghz` (resonator.other, sin): Q 30 million (unqualified -> q_loaded), FSR 5 GHz.
- Not entered:
  - The Pound-Drever-Hall-locked system (SIL laser locked through an AOM to a separately housed 8 mL vacuum-gap
    Fabry-Perot cavity, 10 mm ULE spacer, in a vacuum enclosure on an isolation platform): 1.1 Hz Gaussian FWHM of the
    heterodyne beat (p.5 Fig. 4(a)), 5.6 Hz beta-line and 1.3 Hz 1/pi integrated linewidths (p.5), frequency noise near
    1 Hz2/Hz at 1 Hz and 1E-3 Hz2/Hz at 4 kHz (p.1), phase noise about -65 / -106 dBc/Hz at 100 Hz / 10 kHz and floor
    below -115 dBc/Hz (p.4-5), fractional instability below 1E-14 from 1 ms to 1 s after removing 2.8 Hz/s drift
    (p.5 Fig. 4(b)). Treated as a bench-top stabilization assembly, out of component scope (same reasoning as the
    bench-top laser exclusions resan2005 / kim2004 / boyraz2004); values listed in the SIL row notes. See question 1.
  - Reference cavity finesse 920 000, Q 11.8 billion, 16 kHz linewidth, 1.1 m micromirror radius, > 99.999 %
    coatings: p.7 credits them to the companion paper ref. 13 (same authors); simulated cavity noise floor 0.72/f
    Hz2/Hz; cavity is a bench part anyway.
  - E-DBR instantaneous linewidth 400 Hz and on-chip power > 10 mW (p.3, ref. 10, the authors' earlier paper).
  - E-DBR "measured ~5 GHz reflection bandwidth" (p.6): no level stated and no GHz width parameter for laser /
    reflector (registry gap below).
  - Spiral loaded Q: 126 million (p.3, in a sentence carrying ref. 12; p.6 Methods) vs 151 million (p.3 text and
    Fig. 3(b) legend) for the same 135 MHz resonator: source conflict, left empty (both in component notes). Spiral core
    thickness 100 nm (p.6, sentence citing ref. 12) vs 90 nm Si3N4 of the laser with "the same cross-sectional
    geometry": not entered. Tuning rate ~GHz/K: cited refs. 11, 12.
  - Free-running / SIL frequency-noise curves and the Fig. 2 tuning map: figure only, no printed values.
  - Noise-reduction factors (11 orders at 1 Hz, 6 / 6 / 3 orders after PDH): no parameter.
- Orgs: E-DBR fab `org_ucsb` (borderline: passive fabrication sentence; acknowledgments thank Jonathan Peters (UCSB)
  for contributions to design / fabrication / packaging, p.7; laser authors at UCSB). Spiral resonators "fabricated
  on 200 mm wafers at a CMOS foundry" (p.3, p.6), foundry not named: fab empty. No facility statement. No missing orgs.

## kurczveil2016 (Robust hybrid quantum dot laser for integrated silicon photonics, OE 2016)

- 8 components / 54 metrics:
  - `qd_m6_si0p7_l3mm` (main design: 6 um mesa, 0.7 um Si, QD confinement 55 %, 2 mm gain, 3 mm cavity; the Fig. 2
    laser and the Fig. 4(a) 55 % devices): threshold 32 / 78 mA at 20 / 100 C (Fig. 2(b) readings), T0 333 / 125 /
    61 K (20-40 / 40-60 / 60-100 C), lasing up to 100 C (ge, derived K), output up to 12 mW single facet, Jth 271 A/cm2
    (printed, best, Wafer 1) and ~360 A/cm2 (Wafer 2, figure), confinement 55 % (simulated), facet reflectivity ~34 %
    (author_estimate), geometry (mesa 6 um, Si 0.7 um, cavity 3 mm, Si 400 nm, BOX 1 um, etch 320 nm).
  - `qd_m6_si1p3_l3mm`, `qd_m6_si1p8_l3mm`: Fig. 4(a) siblings (confinement 25 / 14 %, simulated); Jth per wafer read
    off the figure (280 / 535 and 330 / 520 A/cm2, +/- 10).
  - `qd_m4_l2mm`, `qd_m6_l2mm`, `qd_m8_l2mm`: Fig. 4(b) mesa-width series (1.4 mm gain, 2 mm cavity); Jth per wafer
    read off the figure.
  - `qd_m8_fig3`: Fig. 3 multimode device (8 um mesa, 55 %): mode spacing 0.08 nm / 14.3 GHz (printed), strongest
    line ~1301 nm (figure).
  - `two_level_taper` (waveguide_platform.transition, other): design conversion efficiency > 80 % whole / ~90 % per
    level, ~90 % Si overlap after level 1 (author_estimate), taper lengths 120 / 72 um, Si 0.7 -> 2 um, III-V 6 um ->
    ~0.2 um tip.
- Not entered: Fig. 3(c) ground-state lasing at 100 C (device not stated, D159-type ambiguity); slope / LI curve values
  beyond the printed 12 mW; the proposed ~860 um / 50 GHz cavity (projection, not built); high series resistance (no
  value); values cited from other groups (T0 comparisons, refs. 2-4, 17, 24).
- Orgs: fab empty on all rows (all authors at Hewlett Packard Labs, but only passive "devices were fabricated", p.4;
  thanks for dicing only, p.8). Soitec SOI and QD Laser, Inc. GaAs QD wafers are purchased material (notes only).
  No facility statement. No missing orgs.

## pezeshki2014 (High performance MEMS-based micro-optic assembly for multi-lane transceivers, JLT 2014)

- 4 components / 10 metrics (classes follow the liu2019c TOSA precedent):
  - `mems_lens_laser_plc` (chip_chip_coupler.other): laser-to-PLC coupling loss 1-1.5 dB typical (derived:
    integrating-sphere laser power minus PLC output and PLC loss, about 3000 parts, ~0.25 dB error), 0.6 dB extra
    loss at 20 um initial x error (author_estimate), ~0.1 dB per 1 um solder shift (measured).
  - `plc_awg_4ch` (wdm.awg, silica): ~3 dB PLC loss (measured, scope unspecified), 4 channels.
  - `plc_fiber_lens` (micro_optics.other): 0.5-1 dB PLC-to-fiber (author_estimate, origin not stated, per_coupler).
  - `dml_dfb_4ch` (laser.dfb, purchased, maker not named): 2-3 mW fiber-coupled TOSA output at 40 mA (module),
    10 Gb/s per lane eye-mask test (40 samples), 4 channels, 20 nm nominal spacing (specification).
- Not entered: uncooled coupling change < 0.25 dB (no parameter); lever / lens resonance ~10 kHz (no parameter for
  chip_chip_coupler); diebond tolerance +/- 10-20 um (tool capability, not a measured placement); laser heating < 5 C
  with molten solder; ~1 mm lens pitch (no pitch_um for chip_chip_coupler); 10 x 10 Gb/s EML transceiver results
  (-12 dBm worst-case sensitivity at 1E-12 BER after 80 km, < 1 dB dispersion penalty; link / transceiver level with
  purchased EMLs, no device-level EML value, so no modulator row); 1550 nm coupling "similar" (no value); 10-channel
  AWG (no value); Telcordia qualification; abstract "typically 1 to 2 dB" (general, kept in notes).
- Orgs: fab empty (all authors at Kaiam, registry `org_kaiam`, but no fabrication statement; "we have developed a
  platform"; acknowledgment thanks the Kaiam team for development). PLC suppliers and laser / EML makers not named.
  No missing orgs.

## Registry gaps (value, locator, proposed definition)

- `allan_deviation` (laser): fractional frequency instability < 1E-14 from 1 ms to 1 s (guo2022a p.5 Fig. 4(b); system
  row not entered): "overlapping Allan deviation of the laser frequency at the averaging time in condition".
- `phase_noise_dbc_per_hz` for an optical carrier: -65 / -106 dBc/Hz at 100 Hz / 10 kHz (guo2022a p.4-5): the current
  definition covers only repetition-rate / photodetected RF carriers.
- `frequency_drift_hz_per_s` (laser): 2.8 Hz/s linear drift removed (guo2022a p.5).
- GHz reflection bandwidth for reflector / laser (`bw_3db_ghz` allowance): E-DBR ~5 GHz reflection bandwidth (guo2022a
  p.6; level not stated, so it would still need a level).
- `il_temperature_change_db` (chip_chip_coupler / micro_optics): coupling change < 0.25 dB over the uncooled range
  (pezeshki2014 p.3); D71 rejected it earlier, re-listed as a second example.
- `mech_resonance_khz` allowance for chip_chip_coupler: lever / lens resonance ~10 kHz (pezeshki2014 p.4).
- `pitch_um` allowance for chip_chip_coupler: lens platforms ~1 mm apart (pezeshki2014 p.2; D437 candidate).
- `gain_length_um` (laser, amplifier): gain-section length distinct from cavity length (kurczveil2016 2 mm / 1.4 mm,
  p.5, p.7; guo2022a 1.5 mm, p.6); now only in condition / notes.

## Questions for the auditor (judgment calls)

1. guo2022a: the PDH-locked cavity-stabilized laser (the paper's headline 1.1 Hz result) is not a row (bench-top
   vacuum cavity + AOM / EOM servo). Alternative: a `laser.other` row with the 1.1 / 5.6 / 1.3 Hz linewidths and the
   frequency-noise values (values and locators are in the SIL row notes). Recommendation: keep out.
2. guo2022a spiral: q_loaded left empty (126 vs 151 million); q_intrinsic 164 million and 0.17 dB/m entered as
   author_estimate although the p.3 126-million sentence carries ref. 12 (authors' earlier paper). Geometry from the
   p.6 sentence that cites ref. 12 for the design entered as this device's dimensions. Recommendation: keep, or delete
   q_intrinsic / loss if the auditor reads the Q pair as restated from ref. 12.
3. guo2022a E-DBR fab `org_ucsb` via the acknowledgment thanks (borderline). Recommendation: keep with the note.
4. pezeshki2014: coupling loss basis `derived` (subtraction of three own measurements) rather than `measured`;
   0.6 dB at 20 um `author_estimate` (calculated vs experimental not stated); PLC ~3 dB `measured` approx; DML
   10 Gb/s data_rate entered while the EML link results are left out. Recommendation: keep.
5. kurczveil2016: Fig. 4 siblings entered as five extra rows from figure readings; the Fig. 4(b) confinement conflict
   (caption 55 % vs text 14 %) is in their notes; the Fig. 3 8-um device is a separate row (cavity length not
   stated). Recommendation: keep.
6. kurczveil2016 and pezeshki2014 fab empty although all authors sit at one org (Hewlett Packard Labs; Kaiam), since
   neither paper states who fabricated. Recommendation: keep empty.
