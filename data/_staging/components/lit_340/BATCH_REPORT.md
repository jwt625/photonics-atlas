# lit_340 batch report

Distilled 2026-11-29. Papers: lit:bradley2014, lit:zaske2012, lit:jones2005, lit:sharping2006.
Result: 9 component rows, 55 metric rows; `merge_component_staging.py --dry-run`: +9 components, +55 metrics,
0 errors (the 2 warnings name merged rows of other batches). Page-1 titles match the source rows; none is another
paper or an erratum. `garbled_text_layer` false for all four; figure values checked on the page renders. No
modulator metrics (rule 2). No existing rows for these sources in `data/components/`. Registry used: D851.

## lit:bradley2014 (Optics Express 2014, monolithic Er- and Yb-doped Al2O3 microring lasers on SiNx)

Components: 5 (platform `al2o3`; fab `org_college_of_nanoscale_science_and_engineering;org_mit`, facility
`org_mit_microsystems_technology_laboratory`, `process_name` "300-mm CMOS foundry with a 65-nm technology node").
Metric rows: 32.
- `cmp_lit_bradley2014_undoped_ring_w400_g700` (`resonator.ring`, test ring, 980 nm), 10 rows: Qi 3.8e5 (TE1) and
  2.7e5 (TM1) `derived`; 1.3 / 1.8 dB/cm `author_estimate`; FSR 1.10 / 1.12 nm `measured`; radius 80 um, bus width
  400 nm, gap 700 nm, bottom cladding 6 um.
- `cmp_lit_bradley2014_undoped_ring_w900_g1000` (`resonator.ring`, test ring, 1550 nm), 8 rows: Qi ~5.7e5 (TE1) and
  ~4.2e5 (TM1) `author_estimate`; 0.5 / 0.7 dB/cm `author_estimate`; geometry as above with 900 nm bus, 1000 nm gap.
- `cmp_lit_bradley2014_er_ring_laser_n3e20_g300` (`laser.other`), 4 rows: 1559.82 nm single mode (TM-like),
  SMSR > 30 dB, up to 27 uW on chip, radius.
- `cmp_lit_bradley2014_er_ring_laser_n2e20_g500` (`laser.other`), 4 rows: threshold 0.5 mW, double-sided slope 0.3 %,
  up to 2.4 uW, radius.
- `cmp_lit_bradley2014_yb_ring_laser_g400` (`laser.other`), 6 rows: 1042.74 nm, SMSR > 40 dB, threshold 0.7 mW,
  > 100 uW, slope 8.4 % (statistic `typical`: "typical Yb-doped microring laser measurements", p.10), radius.

Not entered and why:
- Er laser free-space -3 dB linewidth < 20 pm (p.9): below the 20 pm OSA resolution (D250).
- Self-pulsing at about 1 MHz (Er) and up to 2 MHz (Yb near threshold) (p.9-10): no parameter.
- Er lasing range 1530-1565 nm across gaps; Yb lasing 1020-1045 nm on multiple modes (p.9-10): populations.
- Gap series of Fig. 3 (coupled pump power vs gap, optimum near 0.5 um): figure-only relative values.
- Peak gain coefficients 2.0 dB/cm (Er, 1532 nm) and 2.5 dB/cm (Yb, 1020 nm) (p.7): cited from refs. [39, 40]
  (rule 3). Comparisons in Sec. 4 (250 um bend in ref. [45], 500x footprint, 20x shorter cavity) cite other work.
- Ring feature width 0.6 um and separation 0.4 um: per SiNx segment of the five-ring composite, not a ring waveguide
  width; kept in `core_material` (a `width_nm` would be drawn as the ring width). SiNx thickness 240 nm, Al2O3
  2 um, trench depth 4 um likewise in `core_material` (composite cross-section; `core_thickness_nm` ambiguous).
- `gap_nm` is not allowed on `laser`: laser bus gaps are in the labels.

Judgment calls:
1. 980 nm Qi `derived`, not `author_estimate`: the paper calls the w 0.4 / g 0.7 ring under-coupled and its own
   Fig. 3 gap series at the same bus width puts critical coupling near 0.5 um (regime determined from the data,
   D403). The 1550 nm ring (g 1.0 um, w 0.9 um) has no stated or shown regime: `author_estimate`.
2. Resonance wavelengths of the Q / loss rows read off the Fig. 4 / Fig. 5 bottom axes (977.27, 977.08, 1551.67,
   1550.60 nm; about +/- 0.01 nm), noted per row.
3. Laser on-chip powers, thresholds and slope efficiencies `author_estimate` (D460, franken2025): the paper gives
   on-chip pump and output powers without saying how the fiber-chip coupling loss was removed. The merged
   shtyrkova2019 laser rows kept similar on-chip values as `measured`; the coordinator may prefer one convention.
4. Fab: first-person "We fabricated ... using a 300-mm CMOS foundry" with the foundry unnamed, plus the acknowledgment
   naming CNSE (SUNY) and MIT MTL as places where fabrication was carried out (D448): fab CNSE + MIT, facility MTL on
   every row (all rows carry the post-foundry Al2O3 deposition; shtyrkova2019 precedent). Post-processing (dicing,
   co-sputtered Al2O3) noted (D440).
5. Platform `al2o3` for the composite trench rings (lasing and pump modes TE1 / TM1 designed for high overlap with
   the Al2O3 layer, p.3 / p.7; shtyrkova2019 precedent); SiNx stack in `core_material`.

Missing orgs: none (CNSE, MIT, MIT MTL in the registry).

## lit:zaske2012 (arXiv v1 preprint of the Physical Review Letters 2012 paper, visible-to-telecom QFC of QD photons)

Page 1 is arXiv:1204.6253v1, same title and authors as the source row; values only from the preprint (D433); the
journal version and the Supplementary Information are not cached.

Components: 1 (`frequency_converter.sfg_dfg`, platform `other`, fab empty). Metric rows: 6.
- `cmp_lit_zaske2012_znppln_ridge_dfg`: normalized efficiency 115 %/W/cm2 (`measured`, fit parameter of own data,
  D80a); total setup photon conversion efficiency ~32 % (`derived`, fraction x100, ref_plane fiber); internal
  efficiency >= 64 % (`author_estimate`, setup losses not stated); phase-matched input 710.74 nm at 28.05 C
  (`measured`); QPM period 14.88 um (`design_target`); length 40000 um (`derived`).

Not entered and why:
- DFG acceptance bandwidth 0.092 nm / 54.6 GHz FWHM (p.2, Fig. 1(c), sinc^2 fit): registry gap (below).
- SNR > 20:1 (setup-level), coherence times 42 / 49 ps, lifetimes 2.6 / 2.9 ns, g(2)(0) 0.39 / 0.24 / 0.44
  (properties of the QD light before and after conversion), QD emission 690-715 nm: no component parameter; the QD
  mesa sample is a quantum emitter, not a PIC component class.
- Setup parts (rule 13): cw OPO pump (1202-1564 nm idler), FBG at 1312.714 nm (-1.0 dB reflection bandwidth
  0.755 nm), WDMs, circulator, 56 um silica etalon (finesse ~42, FSR 1.85 THz), Si-APDs, NbN SSPDs (QE 12.2 %).

Judgment calls:
1. The ~0.32 setup efficiency includes bulk optics and fiber filters (prism, pinhole, FBG, WDMs); kept on the
   converter row with the full path in `condition` and `ref_plane` fiber (yang2026 / lu2019b photon-flux
   precedent for `power_conversion_efficiency_pct`).
2. Platform `other`: a Zn:PPLN ridge waveguide of the direct-bonded type (ref. [21]), not thin-film LN.
3. Fab empty: no fabrication statement for the waveguide chip; ref. [21] (Nishida et al., Electronics Letters 2003) is
   cited only for the waveguide type (D80b, rule 1).

Missing orgs: none (no fab / facility statement).

## lit:jones2005 (Optics Express 2005, net CW Raman gain in an SOI p-i-n rib waveguide)

Components: 2 (both `soi_rib`, fab empty). Metric rows: 14.
- `cmp_lit_jones2005_si_pin_raman_amp_4p8cm` (`amplifier.other`), 6 rows: net gain > 3 dB at 25 V and > 700 mW
  (`derived`), ~2 dB at 5 V (`derived`), 1.9 dB Fig. 5 peak at 511 mW (`extracted_from_figure`), net-gain pump-
  wavelength span 0.5 nm (`gain_bandwidth_nm`, `measured`, criterion in condition), length 48000 um, ridge 1.5 um.
- `cmp_lit_jones2005_si_pin_rib_wg_4p8cm` (`waveguide_platform.straight`), 8 rows: 0.4 +/- 0.1 dB/cm (Fabry-Perot,
  `measured`, 1550 nm inferred), A_eff ~1.6 um2 (`simulated`), width 1500 nm, rib height 1550 nm, etch 700 nm, slab
  850 nm (`derived`), bend radius 400 um, length 48000 um.

Not entered and why:
- Raman gain coefficient gr 9.5 cm/GW (model fit), effective carrier lifetimes 16 / 6.8 / ~1 ns (model fits using the
  cited beta = 0.5 cm/GW and FCA cross sections), 3 dB SRS linewidth ~100 GHz: no registry parameter (gaps below).
- Open-circuit saturated output ~180 mW (Fig. 2, nonlinear transmission; not a damage limit, so not
  `power_handling_dbm`).
- Pump power values: operating points only (pump power inside the waveguide rests on an unstated coupling loss).

Judgment calls:
1. Net gain `derived`: Ps(0) is the pump-off transmitted probe with the source's own linear loss factored out (p.5).
2. Reverse bias stored negative (-25 / -5 V) as reverse bias, printed positive (Fig. 1 "V>0"); ahmadi2022 convention.
3. `gain_bandwidth_nm` 0.5 nm is a pump-wavelength span at a fixed probe (Fig. 5 shows positive net gain about
   1548.1-1548.6 nm); stated in the condition. Drop it if the coordinator reads the parameter as signal-side only.
4. Fab empty: passive fabrication sentence; all authors at Intel Corporation; the acknowledgment thanks two people
   for "assistance in device fabrication" without an affiliation, so D84b (an org's own staff) is not met.

Missing orgs: none (Intel would be `org_intel` if the coordinator places fab there).

## lit:sharping2006 (Optics Express 2006, correlated photons from FWM in nanoscale Si waveguides)

Components: 1. Metric rows: 3.
- `cmp_lit_sharping2006_si_inverse_taper_output` (`fiber_chip_coupler.edge`, `soi`, facility
  `org_cornell_nanoscale_facility`): output coupling ~40 % including the collection lens (`per_facet`,
  `author_estimate`, origin not stated), waveguide width 600 nm and thickness 300 nm (`design_target`).

Not entered and why:
- Linear waveguide loss ~-1.1 dB (p.4): cited from the authors' ref. [6] (Foster et al., Nature 2006; rule 3, D259),
  so the 9.11 mm waveguide has no performance metric and is not a row (geometry in the coupler's `core_material`).
- CAR ~25 at ~0.05 pairs per pulse, CAR ~17 without the polarizer, CAR vs detuning (Fig. 3): no registry parameter
  for photon-pair metrics (javid2021 / clemmen2009 precedent; gap below).
- gamma ~100,000 (W km)^-1 and carrier lifetimes 450-900 ps: cited (refs. [20, 21, 23]).
- Setup: IMRA fiber laser, filters, EDFA, InGaAs APDs (QE ~20 %), 20 % free-space-to-fiber coupling, 1.3 % total
  detection efficiency.

Judgment calls:
1. Platform `soi` (not `soi_strip`): the text gives only "silicon-on-insulator waveguide ... 600 nm x 300 nm"; the
   Fig. 2 inset is a schematic of a buried rectangle and p.6 refers to another work's "600-by-300 nm rib".
2. Fab empty ("Fabricated using CMOS-compatible technology", no org; authors at two universities); the Center for
   Nanoscale Systems appears only as an NSF award (grant, Contract v4).

Missing orgs: none (Cornell NanoScale Facility in the registry).

## Registry gaps (skipped value + locator + proposed definition)

1. `bw_fwhm_nm` / `bw_fwhm_ghz` on `frequency_converter`: zaske2012 DFG acceptance 0.092 nm / 54.6 GHz FWHM (p.2,
   Fig. 1(c)). Proposed: "full width at half maximum of the phase-matching (acceptance) curve of the stated input
   wave, as fitted (sinc^2)". Already a candidate since D429 (kasture2016 0.21 nm).
2. Photon-pair source metrics (coincidence-to-accidental ratio, pair generation probability per pulse):
   sharping2006 CAR ~25 at ~0.05 pairs / pulse (p.1, p.5 Fig. 3). Proposed: `car` (unitless, pump / rate condition)
   and `pair_probability_per_pulse`; open since javid2021 / clemmen2009.
3. Raman amplifier: gain coefficient (cm/GW) jones2005 9.5 cm/GW (p.6 Fig. 4); effective free-carrier lifetime (ns)
   16 / 6.8 / ~1 ns vs bias (p.4); `bw_3db_ghz` on `amplifier` (~100 GHz SRS linewidth, p.6). Same keys as the
   ahmadi2022 report (6.2 cm/GW, 0.5-1 ns, 60 GHz).
