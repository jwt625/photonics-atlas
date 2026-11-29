# lit_326 batch report

Distilled 2026-11-29. Papers: lit:pintus2013, lit:zhang2018a, lit:turner2006, lit:lu2020a.
Result: 20 component rows, 150 metric rows. `merge_component_staging.py --dry-run` gives +20 components,
+150 metrics, 0 errors. The 2 warnings point at rows already merged from other batches (guo2024a, ni2025b).
Page-1 titles match the source rows. None of the four is another paper or an erratum. `garbled_text_layer` is false
for all four, and figure values were checked on the page renders and embedded rasters. None of the four sources has
rows in `data/components/` yet, and none is in the EO atlas (`../eo-modulator-atlas/data/papers.csv`).
`host_device_ids` is empty on every row (lit corpus).

## lit:pintus2013 (Optics Express 2013, TE and TM circulators on Si3N4)

Optica publisher copy. Design and simulation only: FEM modal analysis plus transfer-matrix S-parameters. Nothing
is fabricated, so every row is `row_kind: design` with no fab and no facility.

Components: 12 (`nonreciprocal.circulator`, platform `sin`). Metric rows: 96.
- Rows per (cross-section / material, ring radius, number of rings), as in Tables 1-3:
  - TE Ce:YIG R 25 um x 1 / 3 / 5 rings
  - TE Ce:YIG R 300 um x 1 / 3 / 5 rings
  - TM Ce:YIG R 25 um x 1 / 3 / 5 rings
  - TE BiCeIG (Table 3) R 25 um x 1 / 3 / 5 rings
- Each row has 6 performance metrics, all `simulated`, one set for each assumed ring loss (1 and 3 dB/cm):
  - `insertion_loss_db` |S14| and |S43|, scope `device_total` (the paper calls these the insertion losses between
    connected ports, p.10)
  - `isolation_db` |S12| = |S41|, following the pintus2017 precedent (IR12 = IR41 entered as isolation)
- Geometry, `design_target`:
  - TE: `width_nm` 550 (w_SiN) and `core_thickness_nm` 400
  - TM: `width_nm` 850 and `core_thickness_nm` 200 (h_SiN)
  - The Ce:YIG width 350 nm and thickness 175 nm, the 25 nm YIG seed and the 50 nm residual Si3N4 are in
    `core_material`, because those parameters are not allowed for nonreciprocal.

Judgment calls:
- Row granularity: the ring count and radius change the physical design (rule 9). The two assumed ring-loss cases
  also re-optimize kappa, which means a different bus-ring gap, but they are kept on one row with alpha_rr and kappa
  in each metric condition. Otherwise there would be 24 rows. The auditor may prefer one row per Table line.
- Wavelength: no wavelength is printed with the tables. The Fig. 6 axis (TE, R 25 um, 1 ring) puts the CW resonance
  near 1548.2 nm, so all rows use `band: c_band` with `wavelength_inferred: true` and a note.
- Platform `sin`: the bus waveguides and most of the ring mode are in Si3N4; the field confinement in the
  magneto-optic material is below 24 % (TE) and 22 % (TM), p.8. This follows the Ce:YIG-on-SOI `soi` precedent
  (pintus2017, huang2016).
- Table 1, R 300 um, 3 rings: |S14| is printed "-0.54B" (typo for dB) and entered as 0.54 dB.

Values not entered and why:
- 3-dB bandwidths (Table 1-3 BW3dB, 4.7-25.7 GHz): `bw_3db_ghz` is not allowed for nonreciprocal (registry gap 1).
  They are listed in each row's notes.
- Ring radius 25 / 300 um and the maximal radius R_M (306.5 um TE, 284.5 um TM): `radius_um` is not allowed for
  nonreciprocal (registry gap 2). In label and notes.
- Nonreciprocal resonance split: 0.29 / 0.292 nm (~36 GHz) TE, 0.325 nm TM, > 0.8 nm BiCeIG, and the FEM optimum
  cross-section (w_SiN 440 nm). There is no split parameter (registry gap 3); in notes.
- Assumed model inputs (ring loss 1 / 3 dB/cm, bus 0.1 dB/cm, 4 dB/cm absorption from ref. [30], ~50 Gauss
  saturation from ref. [13]): model assumptions or cited values (rule 3).
- Fig. 6 / Fig. 8 curves: illustration of the same optima. Fig. 7 repeats the Table 1 R 25 um, 1-ring optimum, so it
  is not entered twice.
- Faraday rotation values (4000 deg/cm etc.): cited material data.

Missing orgs: none (design only).

## lit:zhang2018a (Nature Photonics 2019, electronically programmable photonic molecule; arXiv v1 preprint)

Cached copy is arXiv 1809.08638v1 (dated 2018-09-23) with the supplement on p.7-12. The title matches. Values are
from the preprint only.

Components: 1 (`resonator.coupled_rings`, platform `lnoi_rib`). Metric rows: 15.
- Fab `org_harvard_university`, facility `org_center_for_nanoscale_systems`. The basis is "Device fabrication was
  performed at CNS at Harvard University" (p.6), which is a stated place (D448; wang2017a uses the same wording and
  the same assignment).
- Performance:
  - `mode_splitting_ghz` 7: measured.
  - `linewidth_mhz` 96: measured.
  - `q_loaded` 1.9e6: measured.
  - `q_intrinsic` 2.5e6: `author_estimate` (D403). The coupling regime comes from the design: "designed to be
    critically-coupled" (p.5).
  - `fsr_nm` ~2.2: measured, Supp. Fig. S3.
  - `tuning_efficiency_pm_per_v` ~4.43: `derived`, converted from the printed 0.5 GHz/V at 1630 nm (churaev2023
    precedent).
- Geometry: R 80 um; ring width 1.4 um (stored as 1400 nm, `derived`); ring-ring gap 500 nm; bus 800 nm; LN 600 nm;
  etch 350 nm; slab 250 nm; BOX 2 um; cladding 1.6 um.

Judgment calls:
- Wavelength: Fig. 1(c, d) give only detuning. The setup laser is "centered around 1630 nm" (Fig. S2 caption, p.8),
  while the typical spectrum (Fig. S3) spans 1598-1612 nm. Q, linewidth and tuning use 1630 nm with
  `wavelength_inferred: true`. At 1605 nm the tuning conversion would give 4.30 pm/V instead of 4.43 pm/V (in
  notes). The coordinator may prefer to keep the GHz/V value out until there is a GHz/V parameter (registry gap 4).
- Printed conflicts (D417):
  - Q_i: 2.5e6 in the text (p.2) and 2.3e6 in the Fig. 1 caption. The text value is entered.
  - Coupling gap: 500 nm in the main text (p.2). The supplement (p.7) says the rings "vary coupling gaps of
    ~700 nm" without saying which gap. 500 nm is entered as the ring-ring gap; 700 nm is in notes.
- Fab: the authors also hold second affiliations (CityU, Tsinghua, Howard, UESTC), and S. Fan is at Stanford. The
  stated-place rule (D448) is used rather than the author-affiliation rule. desiatov2019 and shamsansari2022 left fab
  empty with similar acknowledgment wording, but their fabrication sentences differ ("we fabricated" across orgs /
  "Fabrication is performed at"). Flag for the audit.

Values not entered and why:
- Dark-mode lifetime 2 ns, cavity / coherence lifetime ~1.6 ns: no photon-lifetime parameter.
- Rabi frequency 1.1 GHz at Vp 1.1 V and Autler-Townes splitting up to several GHz: dynamics, no parameter.
- "large electrical bandwidth (> 30 GHz)" (p.1-2): no measurement is shown. It is an EO modulation figure, so it is
  an EO-atlas candidate (rule 2) and is kept in notes.
- Projected > 800 ns delay at Q ~1e9 (p.12): theory.
- 60 devices on a 10 x 8 mm chip: notes.
- Electrode offset 2.5 um from the ring edge: no electrode parameter on resonator; in core_material.
- Setup lasers and detectors (Santec, New Focus, Tektronix): rule 13.

Missing orgs: none (Harvard and CNS are in the registry).

## lit:turner2006 (Optics Express 2006, tailored anomalous GVD in Si channel waveguides)

Optica publisher copy.

Components: 4 (`waveguide_platform.straight`, platform `soi`): the sibling widths 300 x 500 / 550 / 600 / 650 nm.
Metric rows: 20.
- Fab `org_cornell_university`: "we fabricate four waveguides" (p.4); all authors are at Cornell (two schools, D154).
- Facility `org_cornell_nanoscale_facility`: "performed in part at the Cornell NanoScale Facility" (p.6).
- Each row has:
  - `group_index`, `extracted_from_figure`, read from Fig. 3(a) at the last measured point (about 1.555 um on the
    axis, `wavelength_inferred`): 4.35 / 4.14 / 4.07 / 4.03, reading uncertainty about +/-0.005.
  - `width_nm` and `core_thickness_nm` 300, `design_target`.
  - `box_thickness_um` 1, `design_target`.
  - `length_um` 6400, `derived` from the printed 6.4 mm.

Judgment calls:
- Propagation loss: "1.1 to 1.4 dB/cm" (p.4) is one range over the four waveguides. No width, wavelength or method
  is given, so it goes in every row's notes and not on any row (D552 / D592 family-range rule). A family row could
  carry it instead if the coordinator prefers.
- Platform `soi`, not `soi_strip`: the paper says "channel waveguides" etched by RIE but never states an etch to the
  BOX (D434).
- Group index is the only performance metric each row can carry. The values are figure reads of the measured
  symbols, not of the simulated lines.
- The NSF "Center for Nanoscale Systems" award at Cornell is a grant (D80c). It is not entered, and it is not Harvard
  CNS (`org_center_for_nanoscale_systems`).

Values not entered and why:
- Measured GVD at 1.55 um, from about 200 ps/(nm km) (300 x 650 nm) to 1100 ps/(nm km) (300 x 500 nm); -300 to
  1100 ps/(nm km) over 1.35-1.55 um. Simulated GVD of Figs. 1-2 (e.g. 1856 ps/(nm km) peak for 300 x 300 nm,
  -160 ps/(nm km) for 212 x 425 nm). There is no dispersion parameter (D250 deferred; registry gap 5); in notes.
- Dispersion length 18 cm for a 0.5 ps pulse: derived quantity, no parameter.
- Inverse tapers at both ends: no metric, so not a row (rule 9).
- Setup (OPO, lensed fiber, OSA): rule 13.

Missing orgs: none.

## lit:lu2020a (Optica 2020, PPLN microring single-photon nonlinearity; arXiv v1 preprint)

Cached copy is arXiv 2007.07411v1 (dated 2020-07-15). The preprint title "Towards 1% single photon nonlinearity
with periodically-poled lithium niobate microring resonators" differs in wording from the registry title ("Toward 1%
single-photon anharmonicity ..."). Authors, device and numbers are the same work, so this is not a D397 stop
(mohanty2020 / nie2019 precedent). Values are from the preprint only.

Components: 3. Metric rows: 19. Fab and facility empty on all three:
- the ring process is referred to ref. [26];
- poling is described passively;
- two people are thanked for "assistance in device fabrication" without an org (D84b needs one);
- the authors are at Yale and USTC.

- `cmp_lit_lu2020a_ppln_ring_resonator` (`resonator.ring`, `lnoi_rib`, 13 rows):
  - Pump TM00 (~1503.5 nm): Q_L 5.4e5 measured, Q_0 1.8e6 and Q_1 7.8e5 `author_estimate` (D403; lu2019
    precedent).
  - SH TM00 (~751.7 nm): Q_L 4.5e5 measured, Q_0 5.8e5 and Q_1 2.0e6 `author_estimate`.
  - Geometry: R 70 um (`design_target`). From the Fig. 2(a) inset labels: width 1.8 um (`derived`), LN 600 nm, slab
    180 nm, sidewall 60 deg, BOX 1.9 um. Etch 420 nm `derived`.
- `cmp_lit_lu2020a_ppln_ring_shg` (`frequency_converter.shg`, D396 twin, 4 rows):
  - On-chip normalized efficiency 5,000,000 %/W (+/-1,200,000, in notes), `derived`.
  - Poling period 2.95 um `simulated`.
  - Width and core as on the twin row.
- `cmp_lit_lu2020a_facet_coupler` (`fiber_chip_coupler.edge`, 2 rows): calibrated insertion loss 8.5 dB per facet
  (pump) and 10.0 dB per facet (SH), `measured` (D167), scope `per_facet`.

Judgment calls:
- Wavelengths: converted (c/f) from the measured Fig. 3(b) pump-frequency axis (199.399 THz -> 1503.5 nm; SH
  751.7 nm). The text says "around 199 THz". This conflicts with the 1560 / 780 nm phase-matching design (p.2), and
  the conflict is noted on every row (D417).
- SHG efficiency basis `derived`: on-chip powers are de-embedded with the authors' own calibrated per-facet losses
  (D394). The same group's lu2019 row kept `measured` only because its calibration sat in an uncached supplement.
  Flag for the audit.
- Dissipation rates kappa_a,0/2pi 55.4 MHz, kappa_b,0/2pi 343.8 MHz and kappa_a/2pi 184 MHz are printed in a
  half-width convention (kappa/2pi = omega/(4 pi Q)). Entering them in `kappa_intrinsic_mhz` / `linewidth_mhz`
  (full energy decay rate / full width) would need a factor of 2, so they are left in notes.
- Coupler subtype `edge`: based on "dB/facet" and the tapered waveguide ends reaching the chip edge in Fig. 3(a).
  The coupling structure is not described.
- Poling period ~2.95 um and ~50 % duty cycle were confirmed on an HF-etched duplicate mock-up, not on the measured
  ring. The value is not entered as measured (D159 spirit); it is in notes.

Values not entered and why:
- Single-photon coupling rate g/2pi 1.2 MHz (fit) vs 1.78 MHz (calculated), FOM g/kappa 0.7e-2, internal FOM 0.02:
  no parameter (registry gap 6).
- Maximum on-chip SH power 55.6 nW at 1.05 uW pump: the ratio is not printed as an efficiency; an output-power
  parameter for converters is the D514 open gap.
- Quadratic slope 1.92 and the photorefractive decay above ~10 uW: notes.
- Fig. 4(b) proposal (R 40 um, Q 5e6, g/2pi 2.35 MHz, kappa/2pi 19.2 MHz, FOM 0.12): theoretical, not a component.
- Fig. 4(a) comparison values of other platforms: cited (rule 3).

Missing orgs: none named. The acknowledgment names individuals only.

## Registry gaps (with skipped value + locator, proposed definition)

1. `bw_3db_ghz` on `nonreciprocal`: pintus2013 Tables 1-3 BW3dB, e.g. 6.3 GHz for TE, R 25 um, 1 ring, 1 dB/cm
   (p.11). Definition: 3-dB passband width of the circulating / isolating resonance in frequency.
2. `radius_um` (and `gap_nm` / `power_coupling_pct`) on `nonreciprocal`: pintus2013 R 25 / 300 um and kappa
   0.42-28.2 % (p.11-12). This is already on the owner list (pintus2017 note, D700-era "nonreciprocal parameters").
3. `nonreciprocal_split_nm` (resonance split between CW and CCW modes) on `nonreciprocal`: pintus2013 0.292 nm TE,
   0.325 nm TM (p.11), > 0.8 nm BiCeIG (p.7).
4. Tuning efficiency in frequency per volt (`tuning_efficiency_ghz_per_v`) on resonator / phase_shifter / laser:
   zhang2018a 0.5 GHz/V (p.3, Fig. 1(d)). It would replace the wavelength-dependent pm/V conversion (churaev2023
   30 MHz/V is the same case).
5. Waveguide group-velocity dispersion `gvd_ps_per_nm_km` on `waveguide_platform`: turner2006 200-1100 ps/(nm km)
   at 1.55 um (p.6, Fig. 3(b)). D250 / D81 deferred dispersion; this paper is a dispersion-engineering paper whose
   main result cannot be entered.
6. Single-photon nonlinear coupling rate `g0_mhz` on `frequency_converter`: lu2020a g/2pi 1.2 MHz (p.3, Fig. 3(b)).
   This joins the deferred photon-level / quantum metric list (D250, D812).
7. Photon / mode lifetime `photon_lifetime_ns` on `resonator`: zhang2018a dark-mode lifetime 2 ns (p.5, Fig. 4(d)).
   Optional, since a linewidth expresses the same physics.

## Source metadata

- lit:lu2020a: the registry title ("Toward 1% single-photon anharmonicity ...") is the journal title; the preprint
  prints "Towards 1% single photon nonlinearity ...". No change needed, recorded for the audit.
