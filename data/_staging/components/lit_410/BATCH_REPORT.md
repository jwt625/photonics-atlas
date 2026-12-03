# lit_410 batch report

Distilled 2026-12-02. Papers: lit:marsili2013, lit:sabella2019, lit:padmaraju2012, lit:li2012d, lit:zhang2015b.
Totals: 7 components, 55 metric rows. `merge_component_staging.py data/_staging/components/lit_410 --dry-run`: 0 errors
(the 3 warnings it prints are for rows of earlier batches, not this one).
Every cached text matches its source row (page-1 title checked). No paper has `garbled_text_layer`; figure values
come from the page renders or from vector coordinates in the PDF (li2012d Fig. 4(b)).

## lit:marsili2013 (Nature Photonics 2013, arXiv text)

1 component, 22 metrics: `cmp_lit_marsili2013_wsi_snspd` (photodetector.snspd, platform empty).

- SDE (quantum_efficiency_pct, ref_plane module as reddy2020): 93.2 % SDEmax and 80.5 % SDEmin at 1550 nm, 3 uA,
  120 mK (p.3); > 90 % over 1520-1610 nm (abstract, Fig. 2(c)); about 93 % up to 2 K (p.7).
- pdl_db (derived): 0.899 dB at 1510 nm (R = 1.23), 0.334 dB at 1625 nm (R = 1.08), 0.636 dB at 1550 nm
  (93.2 / 80.5).
- Dark counts: DDCR about 0.01 cps (abstract), < 1 cps for most of the bias range, about 20 cps at ISW (120 mK),
  about 10 kcps at ISW (2 K), < 10 cps up to 2 K; SDCR about 1 kcps. The kcps values are entered as Hz (`derived`).
- Timing jitter 150 / 250 ps FWHM (system values); reset time 40 ns (statistic best, "as low as"); 90-10 % pulse
  decay time about 120 ns; ISW 4 uA; design absorption > 99 % (`author_estimate`).
- Geometry: WSi 4.5 nm thick, 120 nm wide (SEM), 15 um active-area side.

Not entered: Tc 3.7 K and Ico 1.5 uA (no parameter); nanowire pitch 200 nm (pitch_um means a channel pitch); stack
layer thicknesses (in core_material); zirconia-sleeve alignment +/- 3 um (cited, ref. 19); AR-fiber reflectivity
< 0.3 % (setup fiber); NbN comparison values (cited); projections for a cold filter or a SNAP architecture.
Fab / facility: none stated. Authors at NIST and JPL (both in the registry); "After fabrication" (p.14) is passive.
No missing orgs.

## lit:sabella2019 (IEEE JSTQE 2019, invited review)

0 components. This is a single-author vision / review paper. Every quantitative device value is cited:
- [35]: 1.0 GHz filter, 25 dB rejection, 16.5 GHz FSR.
- [32]: Bragg filter, 40 dB rejection, 288 dB/nm.
- [36]: 480 GS/s ADC.
- [43]: PICs "below 3 dB/cm", neff about 2.4, ng about 4.2, 5 um bend radius.
- [51]: 70 mW laser.
- Generic: grating couplers "> 2 dB".
None of these are entered (rule 3). No fab / facility statements.

## lit:padmaraju2012 (Optics Express 2012)

1 component, 8 metrics: `cmp_lit_padmaraju2012_ring_r6_pin` (resonator.ring, soi_rib). This is the passive ring of
the carrier-injection ring modulator, following the xu2007a / dong2009 precedent.
- Thermal drift 110 pm/K (printed 0.11 nm/K): `author_estimate`, because it is calculated from a literature
  thermo-optic coefficient and the simulated neff.
- neff 2.52 (`simulated`).
- Fiber-to-fiber loss 33 dB, C band inferred from the about 1548.9 nm operating point in Fig. 3(b).
- Geometry: R 6 um; ring and bus 450 x 260 nm; 50 nm slab.

Not entered:
- Modulator and link metrics (rule 2; EO-atlas candidate, listed in the component notes).
- The 18 kHz bandwidth of the 647 nm heating laser (setup).
- Etch depth: not printed, and 260 - 50 would be a computed value.

Facility: org_cornell_nanoscale_facility. The paper says "fabricated at the Cornell Nanofabrication Facility" (p.3),
which is a registry alias. Fab is empty: the sentence is passive and names only the shared facility (D80b; sapra2019 /
almeida2003 precedents).

## lit:li2012d (Optics Express 2012)

5 components, 19 metrics. All are resonator.disk on the silica platform.

- `cmp_lit_li2012d_wedge_disk_6mm`:
  - FSR 10.8230 GHz (mean of 10 measurements, +/- 109 kHz).
  - Q 200 million (q_loaded, `author_estimate`, origin not stated).
  - Loaded linewidth 1.03 MHz (fundamental TE mode G, Lorentzian fit). The wavelength is not printed for Fig. 3, so
    band is `unspecified`.
  - Wedge angle about 12 deg and oxide about 10 um, both SEM-measured.
- `cmp_lit_li2012d_wedge_disk_2mm_a20`:
  - FSR 32.9382 GHz around 1550 nm.
  - Q 150 million (`author_estimate`).
  - d2_khz 12.2 kHz measured (the printed Delta FSR per FSR) and 12.8 kHz simulated.
  - -16.1 kHz at 1310 nm, read off Fig. 4(b).
- `_a10` and `_a30`: d2_khz at 1550 / 1310 nm read off Fig. 4(b): +1.2 / -22.0 and +25.0 / -12.7 kHz.
  - The values come from the vector marker coordinates in the PDF, uncertainty about +/- 0.5 kHz. Calibration check:
    the alpha 20 deg marker reads 12.2 kHz, the printed value.
- Each 2 mm row also has wedge angle (`design_target`, not stated as measured) and T about 8 um (`derived`, um -> nm).

Not entered:
- radius_um: the paper prints "6 mm" / "2 mm" without saying diameter or radius.
- Q range "several hundred million to nearly 1 billion": devices of ref. 10, the authors' own earlier paper
  (D259 / D408).
- Per-transverse-mode FSRs of Fig. 3(c), and the about 1 MHz spacing between neighbouring mode families. There is no
  per-family parameter, and the paper says the mapping for orders 4-6 is uncertain.
- FEM-simulated FSRs and Delta FSR curves.
- The D (ps/nm/km) values of Fig. 4(c): no parameter (gvd_ps2_per_km is beta2, and D is not converted).
- FSR measurement precision (180 kHz rms, 5.5e-6): this is method precision.

Fab / facility: empty. Fabrication is described passively, and the details are in ref. 10. The Kavli NanoScience
Institute (org_kavli_nanoscience_institute, a registry facility) appears only in the list of financial support, so it is
treated as a program acknowledgment (D80c).

## lit:zhang2015b (Optics Express 2015)

1 component, 5 metrics: `cmp_lit_zhang2015b_ingaas_mqw_laser_2um` (laser.other, inp). This is a population row for
the eight 2 um transmitter lasers (D165).
- bw3db_ghz: > 5.1 GHz at 1992.5 nm (Fig. 2(a), peak near 80 mA). Also <= 3.8 GHz, the average of the 4 directly
  modulated lasers at < 33 mA. Both are measured with the 2 um PD, not de-embedded.
- SMSR > 40 dB "in most cases" (statistic typical), measured after the first TDFA.
- Lasing wavelengths 1967.6-2003.9 nm (range, n = 8).
- data_rate_gbps 10: 4-ASK Fast-OFDM direct modulation, 9.3 Gbit/s net, BER below 1e-3.

Not entered:
- The commercial LiNbO3 MZM (Vpi 9.5 V) and the 2 um PD: setup / EO atlas.
- The combined MZM + PD bandwidth of about 10 GHz.
- TDFA gains (about 30 / 28 dB) and the 2 dBm/channel output: fiber amplifiers are out of scope (D80f).
- The tunable filter (setup), OSNR requirements and penalties (link-level), and the 100 Gbit/s aggregate.
- The fibers (judgment call 4 below):
  - HC-PBGF: 2.8 dB/km at 1990 nm, 85 nm 3-dB bandwidth, 11.5 dB total IL incl. splices at 1987 nm, PDL < 0.3 dB.
  - SCF: typical values are cited (ref. 13).

Fab: empty. No fabrication or vendor statement is made for the lasers; three co-authors are at Eblana Photonics
(org_eblana_photonics exists) and ref. 10 is an Eblana laser paper. Contract v7 does not allow fab from affiliation alone.

## Judgment calls for the auditor

1. marsili2013: the Fig. 2 (wavelength / polarization map) device is not named. It is treated as the same detector as
   Figs. 1, 3 and 4 (one detector system; ISW 4 uA and bias 3.8 uA are consistent). The alternative under D159 would be
   to drop the 1510 / 1625 nm PDL rows and the > 90 % band row.
2. marsili2013: SDE ref_plane `module` follows reddy2020: photons in the input fiber chain of the cryostat, coupling
   included. `fiber` is the alternative.
3. li2012d: the p.4 precision example ("6 mm disk, Q 200 million, 10.8230 GHz") is put on the Fig. 3 wedge row. Fig.
   3(c) uses the same FSR reference, but the example does not restate the wedge angle. The two Q values are
   `author_estimate` (no measurement shown). d2_khz is used for the printed Delta FSR = FSR_m - FSR_(m-1) (kHz/FSR),
   which matches the registry definition (FSR change per mode).
4. zhang2015b: a km-length transmission fiber (HC-PBGF made by ORC co-authors) is not treated as a component. The
   alternative is a waveguide_platform or fiber_interface row with its dB/km loss, 3-dB bandwidth, total IL and PDL.
   The eight lasers are one population row (D165) rather than eight sibling rows, and the subtype is `other` because
   DFB / discrete-mode is not stated.
5. padmaraju2012: the 33 dB fiber-to-fiber value is on the ring row (D83a). On / off resonance is not stated.

## Missing orgs

None. All needed ids exist: org_cornell_nanoscale_facility, with the alias "Cornell Nanofabrication Facility".

## Registry gaps (values skipped for lack of a parameter)

- Superconducting critical temperature Tc (marsili2013 3.7 K, p.7). Proposed `critical_temperature_k`: photodetector,
  the film / nanowire superconducting transition temperature.
- Chromatic dispersion parameter D in ps/nm/km of a resonator mode family (li2012d Fig. 4(c); figure-only, converted
  by the authors from Delta FSR). Low priority: d2_khz already carries the measured quantity.
