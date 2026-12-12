# Batch lit_572 report

Distilled 2026-12-11. Papers: gao2021b (arXiv preprint), wang2021d (OE 2021), wolf2018 (OE 2018), yariv2002 (IEEE
PTL 2002). Totals: 10 components, 80 metric rows, 0 attribute rows. Validation: `merge_component_staging.py
data/_staging/components/lit_572 --dry-run` -> +10 components, +80 metrics, errors 0 (the 5 warnings printed belong
to other merged papers). Page-1 titles of all four cached texts match their source rows; no correction / erratum; no
garbled-text flag. No paper had existing rows in `data/components/`. Notes grepped for component ids, decision ids,
rule numbers, e-mail addresses and URLs: 0 hits. Helper script: scratchpad `lit_572/build.py` (not in the repo).

## gao2021b (arXiv 2102.00399v2, X-cut LN microdisks of Q above 10^8; NJP DOI in the source row)

- Distilled as cached (preprint dated 2021-03-11; main text p.1-19 with figures on p.16-19, Supplemental materials
  p.20-27). The version is stated in each component note.
- Text layer drops the micro sign throughout ("19.6 W", "1030 m", "5 W", "3.16 m"): every unit was read from page
  renders made from source.pdf (p.5, 6, 8, 9) and the cached figure pages (p.16-19, 23). Values: 19.6 / 22.5 / 20.6 uW,
  1030 / 130 / 240 um, 5 uW, 8 deg.
- Components 7 / metrics 31.
  - `cmp_lit_gao2021b_ln_microdisk_d1030` (resonator.disk, suspended_lnoi, 9 rows): Q_L 7.5e7 at 1551.52 nm
    measured; linewidth 0.0207 pm measured (best); Q_i 1.20e8 (transmission) and 1.23e8 (ring-down) `author_estimate`
    (Q_i < 2 Q_L although the coupling was set "to obtain critical coupling": a regime was assumed, not determined
    from the data); photon lifetime 64.3 ns measured; radius 515 um derived; wedge angle 8 deg measured (stated with
    the side-view SEM); thickness 3.5 um near the center measured (SEM) and 600 nm at the mode position
    `author_estimate`.
  - `cmp_lit_gao2021b_ln_microdisk_d130` / `_d240` (resonator.disk, 4 rows each, Supp. Fig. S3): Q_L 5.6e7 / 6.5e7
    measured, Q_i 0.9e8 `author_estimate`, lifetimes 46.7 / 55.3 ns measured (figure labels), radius derived;
    wavelengths about 1550.0 / 1553.99 nm read off the Fig. S3 axes (`wavelength_inferred`).
  - `_d1030_shg` (frequency_converter.shg, 4 rows): 602 %/mW -> 602000 %/W derived; "~600 %/mW" across the
    1530-1570 nm pump sweep (approx, derived); absolute efficiency 66 % at 0.11 mW in-coupled pump measured (best);
    SH output about 0.073 mW off Fig. 2(b).
  - `_d1030_thg_fhg` (frequency_converter.other, 2 rows): THG output about 0.4 uW off Fig. 2(c); FHG at 388.8 nm.
  - `_d1030_opo` (frequency_converter.other, 7 rows): thresholds 19.6 uW (best) / 22.5 uW -> mW derived; slope
    ("gain rate") 20.0 % / 18.7 % in `optical_slope_efficiency_pct` measured; signal 1517.2 nm, idler 1565.2 nm;
    output about 1.1 uW off Fig. 4(b).
  - `_d1030_raman_comb` (laser.comb, 1 row): line spacing 7.9 THz -> 7900 GHz derived (channel_spacing_ghz: the
    paper calls it comb line spacing and does not characterize pulses).
- One physical disk in four classes: one row per class, cross-noted in plain words. SHG and THG / FHG / OPO split by
  subtype (surya2018 THG row and yang2021a OPO row precedents).
- Not entered: THG normalized efficiency 30 %/mW2 (registry gap below); FHG output "3.16 um" (unit misprinted;
  Fig. 3(b) FHG lines near -45 dBm do not match 3.16 uW = -25 dBm; conflict noted in the THG / FHG component notes); average surface
  roughness < 0.5 nm (credited to refs. [30,31] and an average, not rms); Q ~2e8 absorption limit (cited, ref. [29]);
  93 uW and 15 % comparison values (cited); d_eff Fourier components (+/-1942, +/-5825 1/m: crystal-symmetry
  calculation); the collapsed 700 nm ion-sliced LNOI comparison disk (Supp. Fig. S2, no value); OPO signal / idler
  wavelengths at 776.5 nm pump (not printed).
- Fab / facility: fab empty. "Our fabrication method" (p.5) but authors at SIOM (CAS), East China Normal University,
  Nankai University and Zhejiang University; no org named for fabrication (gao2021 precedent, same group). No facility
  acknowledged. Process acronym PLACE (photolithography assisted chemo-mechanical etching, Supp. p.21) kept in
  `core_material`, not in `process_name` (authors' technique, not a foundry process).
- Judgment calls: platform `suspended_lnoi` (rim undercut 100 um onto a silica pillar; film is CMP-thinned bonded bulk
  LN, not ion-sliced LNOI; luo2017 precedent); cladding left empty (air not stated); Q polarization not stated, left
  empty; "as high as / as low as / as narrow as" -> `statistic: best`.
- Missing orgs: none needed (no fab / facility to enter).

## wang2021d (OE 2021, silicon three-mode multiplexer on a shallow-etched MMI, SJTU)

- Components 2 / metrics 28.
  - `cmp_lit_wang2021d_three_mode_mux` (mode_converter.mdm_mux, soi, 22 rows): simulated IL 1.1 / 0.8 / 0.9 dB
    per_component and crosstalk 19.1 / 13.9 / 14.8 dB at 1550 nm, < -10 dB over 1510-1600 nm; measured IL 2.4 / 1.8 /
    2.3 dB and crosstalk 15.6 / 15.7 / 14.2 dB at 1550 nm, < -10 dB over 1510-1580 nm; simulated W32 width tolerance
    -50 to +40 nm (crosstalk < -10 dB); geometry: bus 2 um, length 17.05 um, footprint 34.1 um2 derived, port width
    0.6 um, 60 nm etch, 220 nm Si, 3 um BOX.
  - `cmp_lit_wang2021d_te_grating_coupler` (fiber_chip_coupler.grating, 6 rows): 6.1 dB/port at 1550 nm per_coupler,
    method unspecified (he2018 precedent, same group); period 630 nm, fill factor 0.5, 60 nm etch, 220 nm Si, 3 um BOX.
- Judgment call: measured IL is from two multiplexers cascaded back to back, normalized to a GC pair; the paper does
  not say whether the printed IL is per multiplexer (it compares it with the single-device simulation, Table 2 lists
  2.4 dB as the device IL) -> scope `unspecified`, includes / excludes filled (D709 back-to-back precedent; D593 used
  `device_total` for a pair, coordinator may prefer that).
- Not entered: trench widths / lengths W31 435 nm, W32 332 nm, L31 8.403 um, L32 8.653 um (no parameter that a layout
  could read unambiguously; in notes); simulated L31 / L32 tolerance -50 to +50 nm ("negligibly" degrades: no
  length-tolerance parameter); PSO FOM 0.96; Table 1 eigenmode powers; Table 2 other works (cited); the 1-2 dB
  measured-vs-simulated gap (explanation).
- Fab / facility: fab empty (passive "was used to fabricate", no org named; he2018a precedent); facility
  `org_center_for_advanced_electronic_materials_and_devices` ("for the support of device fabrication", p.8).

## wolf2018 (OE 2018, sidewall-polished LNOI ridge waveguides, Freiburg)

- Components 1 / metrics 21.
  - `cmp_lit_wolf2018_ln_ring_r100_polished` (resonator.ring, lnoi_strip): loss 1.10 / 0.66 / 0.18 / 0.11 / 0.04
    dB/cm (Fig. 5(b) labels) `author_estimate` (from loaded Q with n_eff not stated and coupling neglected in the
    undercoupled regime; D76 / D1049 figure-read-of-estimate precedent); five loaded Q values off Fig. 5(b) and five
    off Fig. 5(a) (polishing series at 980 nm, polishing time-pressure product as condition, D1049 one-row-per-design
    with process state as condition), all `extracted_from_figure`; geometry: R 100 um, width 8 um, film 1 um, BOX 2
    um, ridge height 3 um (design_target), RIE sidewall angle up to 70 deg (`author_estimate`, method not stated).
- Figure reading: Fig. 5 is vector; marker and tick-label positions taken from the PDF drawing. Wavelength axis is
  logarithmic: points at about 513, 713, 976, 1099 and 1549 nm (+/-2 %), entered as 513 / 713 / 980 / 1100 / 1550 nm
  with `wavelength_inferred` (980 nm is the wavelength the text names for the TE series; the plotted point sits at
  ~976 nm). Q read on the log axis (+/-5 %); consistency check alpha = 2 pi n_eff / (Q lambda) gives n_eff 2.1-2.3 for
  all five points.
- Not entered: TM Q values ("equal to TE" for least / most polished at 980 nm; no number printed, in notes); power-law
  exponent 2.2; mode-to-mode Q variation up to 2.5e5 (in notes); 4 um straight waveguides (not measured); introduction
  / discussion losses of other works (cited); LN absorption 1e-3 dB/cm (cited).
- Fab: `org_university_of_freiburg` (first-person "we use standard semiconductor fabrication techniques", "we developed
  a chemo-mechanical polishing postprocess", p.3; all four authors at the University of Freiburg, two also at
  Fraunhofer IPM). No facility. Wafer supplier NanoLN and Logitech / Buehler / MasterMet consumables in notes.
- Judgment call: one row for the polishing series (process state as a metric condition) rather than one row per
  polished sample; the polished samples share one mask design.

## yariv2002 (IEEE PTL 2002, critical coupling and its control in waveguide-ring systems)

- Components 0 / metrics 0. Theory letter: coupling-control schemes and transmission relations, no fabricated or
  designed device. The only numbers are an illustrative calculation (2 pi R = 0.1 cm, alpha^2 = t^2 = 0.99,
  lambda = 1.5 um, n = 1.5 -> Q = 3e5, delta f = 1e9 Hz, p.3 Eq. (12)) and plot parameters of Figs. 2 and 4; not a
  component (yariv2000 precedent: theory letter, no device). The experiment it mentions is ref. [6] (cited).

## Registry gaps

1. THG normalized conversion efficiency (%/W2 or %/mW2) on frequency_converter: gao2021b 30 %/mW2 = 3e7 %/W2 (p.7,
   Fig. 2(c)). Proposed `conversion_efficiency_thg_pct_per_w2`: "normalized third-harmonic conversion efficiency
   P_3w / P_w^3 as reported (pump reference plane in condition)".
2. Length tolerance of a trench / section (mode_converter): wang2021d L31 / L32 -50 to +50 nm with negligible
   degradation (p.7, Fig. 8(d)-(i)). Proposed `length_tolerance_nm` (mirror of width_tolerance_nm). Low priority.
3. Crosstalk bandwidth on mode_converter (xt_bandwidth_nm is switch_fabric only): wang2021d > 70 nm with crosstalk
   < -10 dB (abstract, Table 2); currently carried by the crosstalk_db row with a 1510-1580 nm range.

## Missing orgs

None.
