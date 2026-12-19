# lit_661 batch report

Distilled 2026-12-19. Papers: lit:liu2010c, lit:pfeiffer2017a, lit:deubel2004, lit:warren2019. All four cached texts match
their source rows (page-1 titles checked; liu2010c is the 24-page accepted manuscript of the Nature Photonics 2010 paper,
same title and authors). Totals: 14 components, 57 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_661 --dry-run` -> +14 components, +57 metrics, 0 errors,
no warnings on this batch's rows. Helper script: scratchpad `lit_661/build.py`.

## liu2010c (Nature Photonics 2010, all-optical flip-flop from one InP microdisk laser on SOI) - 3 components / 13 metrics

- `cmp_lit_liu2010c_microdisk_laser_d7p5` (laser.heterogeneous, inp_membrane, 8 metrics): threshold 0.33 mA (best, "as low as"),
  max 21 uW in the SOI waveguide (0.021 mW, on_chip, author_estimate: referred through a grating-coupler efficiency that is not
  printed), SMSR > 40 dB at 3.8 mA, FSR 30.4 nm (Fig. 2(b) label), lasing 1572.198 nm (Fig. 3 caption), radius 3.75 um (derived
  from 7.5 um diameter), III-V 583 nm, n-InP contact layer 90 nm.
- `cmp_lit_liu2010c_aoff_microdisk` (switch_fabric.other, 4 metrics): the same device as a flip-flop (D396 one row per class,
  cross-notes both ways): ER about 13 dB static (360 nW CW injection) and 11 dB dynamic (100 ps pulses, 18 uW peak), switch-off
  60 ps (fall_time_us 6e-5, derived), switch-on < 100 ps (rise_time_us 1e-4 lt, author_estimate).
- `cmp_lit_liu2010c_soi_grating_coupler` (fiber_chip_coupler.grating, soi, 1 metric): simulated back-reflection about 22 dB,
  L band inferred from the 1572 nm laser.
- Fab: laser and flip-flop rows `org_ghent_university;org_eindhoven_university_of_technology;org_institut_des_nanotechnologies_de_lyon`
  (p.16 author contributions: "L.L., R.K., T.S., G.R., E.G., T.d.V., and P.R. fabricated the devices"; affiliations Ghent
  University-IMEC, COBRA Research Institute TU Eindhoven, INL Lyon; D80b multi-org contributions). Ghent University-IMEC maps by
  alias to both Ghent University and imec; only Ghent University entered (the authors' lab; imec not named for fabrication).
  Grating coupler: `org_epixfab`, process "ePIXfab silicon photonics platform, 193 nm deep-UV lithography" (p.10); ePIXfab kept
  off the laser rows (named for the SOI circuit only, mentioned in their notes). Staff thanks (p.15, assistance during device
  fabrication) not used. No facility.
- Not entered: optical switching energy 1.8 fJ (switching_energy_pj is electrical energy only), 360 nW CW switching power,
  unidirectional-bistability onset 1.7 mA, thermal rollover ~3.8 mA, disk-waveguide coupling ratio ~1 % (estimated), DVS-BCB
  ~250 nm (gap_nm not allowed for laser), CW-CCW mode coupling 1.8e9 1/s, "few mW" electrical power (no number), SOI wire
  500 x 220 nm (geometry only, no Si waveguide row); Table 1 other-device values (cited work, rule 3).
- Judgment calls: (1) flip-flop entered as switch_fabric.other (fitsios2014 precedent for all-optical function units), with the
  laser row for the laser metrics; (2) Fig. 4 caption labels (c) switch-on / (d) switch-off but the text uses (c) for switch-off
  and (d) for switch-on; text followed, conflict in note; (3) platform inp_membrane (the WGM is in the bonded 583 nm III-V
  membrane; merged heterogeneous lasers often use `other`) - coordinator may prefer `other`.

## pfeiffer2017a (Optica 2017, octave-spanning DKS combs in 1 THz Si3N4 Damascene rings) - 8 components / 34 metrics

- Six `resonator.ring` rows (sin), each with radius ~23 um (design_target), FSR ~1000 GHz (author_estimate, as chiles2018) and
  typical intrinsic linewidth kappa_0/2pi 150 MHz (author_estimate, method and wavelength not stated, band unspecified):
  - `_ring_1thz_w1425`, `_w1375`, `_w1325` (1.3 um pump, Fig. 3(b)): measured D2/2pi 7.08 / 14.15 / 37.2 MHz as d2_khz
    7080 / 14150 / 37200 (derived, MHz -> kHz), design widths and 0.74 um target height (derived um -> nm). Mapping: the text lists
    the D2 values "from top to bottom" and the Fig. 3(b) panels are labelled w = 1.425 / 1.375 / 1.325 um top to bottom.
  - `_ring_1thz_1550_three_gaps` (Fig. 4(f)): D2 7.2 MHz, kappa_tot/2pi ~1 GHz (linewidth_mhz 1000 approx, 1550 inferred); one
    row for three rings with different (unprinted) bus distances because both values are stated for all three.
  - `_ring_1thz_fig5a`: D2 49.7 MHz, linewidth ~1 GHz (p.7, both single-soliton devices), 1550 inferred.
  - `_ring_1thz_fig5b`: linewidth ~1 GHz, 1300 inferred; D159-style note that the paper does not say whether it is a Fig. 3 sample.
- `cmp_lit_pfeiffer2017a_soliton_comb_fig5a` (laser.comb, 1 metric): 12.7 fs pulse computed by the authors from the 24.85 THz sech2
  fit (derived, D84c).
- `cmp_lit_pfeiffer2017a_inverse_taper_lensed_fiber` (fiber_chip_coupler.edge, 1 metric): ~3 dB per facet, measured, method
  unspecified (guo2016b / chiles2018 precedent), 1300 nm inferred (sentence describes the 1.3 um setup).
- Fab `org_epfl`, facility `org_center_of_micronanotechnology` (p.7 "fabricated in the Center of MicroNanoTechnology (CMi) at
  EPFL"; merged EPFL CMi precedent, e.g. guo2016b, herr2012), process "Photonic Damascene process (ref. 27) with optimized CMP
  planarization".
- Not entered: comb spans (octave, ~200 THz) and the sech2 3-dB widths 24.85 / 19.9 THz (printed only in THz: comb_span_nm and
  bw_3db_nm need nm; registry gap below); dispersive wave at 850 nm (no parameter); loaded finesse ~10^4 "at critical coupling"
  (hypothetical regime, the devices are overcoupled); simulated LLE inputs (kappa/2pi 200 MHz, 75 mW) and the simulated 10 nm
  height -> 5 THz DW shift; bus waveguide cross-section "0.5 um x 0.67 um" (Fig. 2(f); which ring design it belongs to and the
  width / height order not stated); heterodyne beat SNR > 20 dB in 100 kHz (rf_beat_snr_db excludes heterodyne ratios); ~8 GHz
  subcomb splitting; cavity detunings (comb-state conditions, in notes); wafer bow values (process, no component); the Fig. 5(b)
  comb itself (no enterable metric, values in the fig5b ring note).
- Judgment calls: (1) shared statements (FSR, radius, kappa_0) repeated on each ring row instead of a generic row; (2) the Fig. 5(a)
  fit trace is not labelled; the text fits after raising the pump to 455 mW, stated in condition; (3) 82 deg sidewall kept in
  core_material only (a simulation input, not a stated fabricated value).

## deubel2004 (Nature Materials 2004, DLW SU-8 woodpile photonic-crystal templates) - 3 components / 10 metrics

- In scope as lithographic free-space micro-structures (D763 lee2014a precedent; not bulk optics): three `reflector.other` rows
  (platform polymer), a = 1.0 / 0.9 / 0.8 um, 24 layers. Each: stop-band center 1700 / 1500 / 1300 nm (approx, derived um -> nm
  from the printed 1.7 / 1.5 / 1.3 um), stop-band extinction 5.5 / 5.2 / 5.4 dB (derived, -10 log10 of the Fig. 3 minimum
  transmission 0.28 / 0.30 / 0.29 relative to the bare-slide reference), period (in-plane rod spacing). a = 1.0 um also: measured
  reflection peak about 59 % near 1690 nm (Fig. 4, extracted_from_figure).
- Fab / facility empty: first-person "we fabricate" but authors at Forschungszentrum Karlsruhe (INT), Universitaet Karlsruhe,
  UCF and Ames Lab / Iowa State, no contributions statement; the CFN acknowledgment is DFG program support, not a facility.
- Not entered: fitted SU-8 index 1.56 and imaginary parts (refractive_index not allowed for reflector), simulated spectra (Figs. 4,
  5), rod diameters 180-250 nm and ~35 % filling fraction (in core_material: not tied to one sample), 40-layer a = 0.8 um sample
  of Fig. 1 and the a = 0.5 / 0.65 / 1.5 um samples (no optical data), ~10 nm roughness (scale estimate from SEM), sample area.
- Judgment calls: (1) class reflector.other rather than phc_mirror / band_stop (a 3D stop-band test template, not a waveguide
  band-stop or a designed mirror); (2) extinction referenced to the bare cover slide, condition says so; coordinator may drop
  these three rows if a stop-band depth relative to the out-of-band level is preferred.

## warren2019 (VLSI Symposium 2019 invited paper, automotive LIDAR overview) - 0 components / 0 metrics

- Review of system requirements and technology options by TriLumina; no characterized device. Table 1 is a suggested system
  specification, the 0.3 nm/C (Fabry-Perot) and 0.07 nm/C (VCSEL / DFB) drifts are generic technology statements, the SPAD gain
  ~1e6 is generic, Fig. 3 image is from ref. [3].

## Missing orgs

- None. All fab / facility orgs exist in the registry. Alias candidate (already on the owner list): "COBRA Research Institute"
  -> org_eindhoven_university_of_technology (liu2010c p.1 affiliation also prints "Technische Universiteit Eindhoven").

## Registry gaps

1. Comb span / sech2 bandwidth in frequency (pfeiffer2017a p.6 Fig. 5, p.7): "200 THz" single-soliton span, 3-dB sech2 widths
   24.85 THz and 19.9 THz. Proposed `comb_span_thz` (full spectral extent in THz at the stated level) and `bw_3db_thz` for laser
   (sech2 3-dB width of a comb envelope).
2. All-optical switching energy (liu2010c p.8): 1.8 fJ optical pulse energy to switch a flip-flop / bistable device. Proposed
   `optical_switching_energy_fj` for switch_fabric / laser (optical energy delivered per state change, pulse width in condition).
3. Bonding-layer gap for heterogeneous lasers (liu2010c p.6): DVS-BCB ~250 nm between Si waveguide and III-V disk; allow `gap_nm`
   for laser (vertical laser-to-waveguide spacing).
4. Laser-to-waveguide coupling ratio (liu2010c p.6): ~1 % estimated; allow `power_coupling_pct` for laser.
