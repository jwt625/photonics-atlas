# Batch lit_576 report

Distilled 2026-12-11. Papers: shani1991, pan2019, elkus2019, lentine2015, soldano1994, xia2001. Totals: 28 components,
176 metric rows, 0 attribute rows. Validation: `merge_component_staging.py data/_staging/components/lit_576 --dry-run`
-> +28 components, +176 metrics, errors 0 (the 5 warnings printed belong to other merged papers). Page-1 titles of
all six cached texts match their source rows; no correction / erratum; no garbled-text flag. None of the papers had
rows in `data/components/`. Table values of the three IEEE scans (shani1991 Tables I-V, soldano1994 p.3, xia2001
Table I and symbols) were read from the page renders because the text layer drops table structure and symbols.

| paper | components | metrics |
|---|---|---|
| shani1991 | 15 | 94 |
| soldano1994 | 4 | 23 |
| xia2001 | 5 | 33 |
| pan2019 | 2 | 15 |
| elkus2019 | 2 | 11 |
| lentine2015 | 0 | 0 |

## shani1991 (IEEE JQE 1991, adiabatic devices in doped silica / Si3N4 on Si, AT&T Bell Labs)

- Components 15 / metrics 94:
  - `full_coupler`, `coupler_3db` (splitter.adiabatic, silica): crosstalk about 25 dB (1.55 um) / 10 dB (1.3 um),
    fiber-to-fiber IL about 3.5 / 3.0 dB (full coupler); 3 dB coupler excess loss 1.7 dB fiber to fiber (TE 1.55 um,
    the paper's 4.7 - 3 dB arithmetic, derived), imbalance ranges per polarization / wavelength computed from Table II
    (derived), simulated imbalance 0.25 / 2.2 dB and odd-mode crosstalk 32 / 18 dB; simulated full-coupler crosstalk
    24 / 12 dB; widths, 2 um gap, 3 / 1.5 mm interaction, 15 / 16 mm lengths, stack thicknesses.
  - `pbs_single`, `pbs_double` (polarization.pbs, platform other): IL TE 1.5 / TM 1.2 dB (1.55 um), 2.6 / 2.2 dB
    (1.3 um) fiber to fiber on both rows (printed once for both versions); crosstalk 15-25 dB (single, 1.3 um),
    35-45 dB (double, 1.55 um), 25-30 dB (double, 1.3 um); lengths 14 / 19 mm.
  - `wdm_single`, `wdm_double` (wdm.other): 1.3 / 1.55 um band splitter, crosstalk 25 / 10 dB and 39 / 6 dB, port
    IL from Table III (9 / 8 dB and 3 / 10 dB), nitride width 2.5 um.
  - `taper_l2000`, `taper_l1000`, `taper_l500`, `taper_l250` (waveguide_platform.other, test structures): Table IV
    measured and calculated per-taper loss (series of eight tapers), taper length, 7 / 49 um widths.
  - `wedge_l200`, `wedge_l500`, `wedge_l1000` (waveguide_platform.transition): Table V TE / TM upper bounds and
    calculated TE loss, 55 nm Si3N4, 7 um core.
  - `mode_transformer` (transition): 0.2 dB measured, 0.01 dB calculated (TE, 1.55 um), 1 mm.
  - `pglass_wg` (waveguide_platform.straight): about 1.1 dB fiber to fiber (reference straight waveguide).
- Not entered: P-glass 0.03 dB/cm and nitride < 0.3 dB/cm loss and the 0.75 / 0.6-0.8 dB fiber-to-fiber results
  (cited refs. 23-26); Y-branch < 0.05 dB (cited ref. 2); single-filtering polarization-splitter crosstalk at 1.55 um
  (-20 to -30 dB: its figure, Fig. 7(a), carries the citation to the authors' earlier letter, ref. 2); the 2 um wide
  0.1 um thick laser-coupling nitride wedge (3.1 vs 11 dB laser-to-fiber loss cited to ref. 1; its far field, Fig. 13,
  cited to ref. 1; 0.5 dB TE / 0.2 dB TM wedge loss from a series of 10 wedges, calculated 0.15 dB, far fields 11 / 14
  and 9 / 8 deg: the sentence carries no citation but describes the ref. 1 device and result, left out as earlier work);
  Landau-Zener estimates (-45 / -25 dB); 3 dB coupler "within 5 % of 50 %" (absolute vs relative not stated);
  additional 1 / 2.5 dB loss of the 3-to-3 um path (in notes); multiplexer simulated crosstalk (not tied to one
  version, in notes); mode-transformer 0.1 dB calculated for a 200 um version (not fabricated); mode stripper
  (qualitative only); Fig. 8 crosstalk vs branching angle and Figs. 14-15 crosstalk vs misalignment (no printed values);
  taper far-field narrowing 5.5 to 2 deg (no parameter for waveguide_platform; in notes).
- Fab / facility: none. Only passive "were fabricated"; all authors at AT&T Bell Laboratories (org_bell_labs exists).
- Judgment calls: (1) double-filtering crosstalk at 1.55 um (35-45 dB) entered although the Fig. 7(a) caption cites
  ref. 2: the double-filtering device (Fig. 6) is introduced in this paper ("also fabricated"), while ref. 2 is the
  single-filtering splitter of Fig. 5; the auditor may prefer to drop it. (2) Crosstalk entered as `crosstalk_db`
  (paper's term) for the polarization splitters and band splitter, not per_db / extinction. (3) Sibling taper and
  wedge lengths as separate rows (one design each). (4) Taper loss `measured`, method cutback, since Table IV prints
  per-taper values without showing the division (series of eight). (5) Silica-plus-nitride devices platform `other`
  with the stack in core_material; pure P-glass devices `silica`. (6) Printed mm / um dimensions converted to the
  registry unit as `derived`.

## soldano1994 (IEEE PTL 1994, MZI polarization splitter in InGaAsP/InP, Delft)

- Components 4 / metrics 23: `mzi_pbs` (polarization.pbs, inp): IL 1.5 dB typical vs straight reference waveguides
  (de_embedded, 1507 nm FP laser), extinction (per_db) TE 19 / TM 15 dB at 1510 nm, best TE 19 dB at 1500 nm and TM
  17 dB at 1470 nm, 60 nm extinction bandwidth at > 16 dB (TE) and > 13 dB (TM), 3.3 mm length, 2 um access width,
  1 mm bend radius. `mmi_3db` (splitter.mmi, test series): excess loss < 1.0 dB, imbalance <= 0.5 dB, width tolerance
  +/-0.2 um (200 nm) for those criteria, LM 425 / WM 16.0 um, 2 um ports. `strip_loaded_wg` (straight): 1.2 TE / 2.8
  TM dB/cm (author_estimate: rests on calculated mode mismatch and facet reflectivity), 300 nm etch. `metal_clad_wg`:
  3.3 TE / 3.7 TM dB/cm (author_estimate, method not stated), 120 nm SiO2 buffer.
- Not entered: calculated metal penalty 1.8 / 0.8 dB/cm (a penalty, not a total; in notes); design delta N values,
  LD = 1.76 mm (no parameter for an MZI arm length on a pbs; in notes); +/-10 % SiO2 -> 5 dB extinction penalty
  (calculated sensitivity, no parameter); MMI length tolerance +/-5 um (no length-tolerance parameter; condition text).
- Fab / facility: none. "We fabricated" is first person but the authors are at two orgs (Delft University of
  Technology and Royal PTT Nederland, PTT Research). Wafer grown by "IMEC, University of Gent" (p.4 acknowledgment):
  wafer supplier, in notes. No facility statement.
- Judgment calls: (1) splitter extinction ratios as `per_db` (merged pbs precedent, 195 rows). (2) MMI and waveguide
  rows without a printed wavelength carry 1510 nm `wavelength_inferred` (design wavelength of the paper's devices).
  (3) MMI excess loss scope `unspecified` (reference not stated).

## xia2001 (IEEE PTL 2001, asymmetric twin-waveguide photodiode, Princeton / ASIP)

- Components 5 / metrics 33: four photodetector.other rows (inp, InP-native waveguide PD): `pd_30_tapered` (150 um2:
  0.75 A/W fiber-referred at 1550 nm, 42 GHz at -3 V, 47 fF and 29 ohm from the S11 fit, PDL <= 0.4 dB, breakdown -11 V
  typical, calculated 35 fF, absorption 3300-3500 dB/cm derived from the printed 0.33-0.35 dB/um, absorber 30 um x 4-6 um
  x 525 nm), `pd_30_rect` (0.75 A/W, -11 V, 42 fF calc), `pd_60_rect` / `pd_90_rect` (0.83 A/W, -9 / -8 V, 84 / 126 fF
  calc). `fiber_guide_coupler` (fiber_chip_coupler.edge, same physical device, cross-note): 1-dB alignment tolerance
  1.1 um vertical / 1.3 um horizontal (measured on the PD response), estimated coupling 90 % (author_estimate),
  calculated far-field FWHM 19 / 20 deg, 5 um wide, 3 um deep.
- Not entered: dark currents 15 / 30 / 50 nA (bias not printed; `dark_current_na` needs a bias); Table I RC-bandwidth
  limits (43 / 40 / 27 / 20 GHz and 72 / 61 / 34 / 24 GHz) and the > 70 GHz / about 50 GHz projections (models with
  assumed or cited parasitics; not the device's measured 3-dB bandwidth); transit-time limit about 60 GHz; RC limit
  about 43 GHz from the measured C and R; 5-8 % responsivity drop with 400 um tapers (relative only); simulated
  responsivity about 0.2 A/W higher; lateral taper coupler (no own loss value; taper geometry and simulated width
  tolerance 0.3 / 0.2 um in the coupler notes; `taper_length_um` / `width_tolerance_nm` are not allowed on
  photodetector rows).
- Fab / facility: none (process described without a fabricator; authors at Princeton University and ASIP Inc.).
- Judgment calls: (1) responsivity `ref_plane fiber` (measured with the lensed fiber, AR-coated facet, estimated 90 %
  coupling not divided out). (2) PDL and polarization data assigned to the 30 um tapered device (the abstract states
  them for the same device as 0.75 A/W); measurement wavelength inferred 1550 nm. (3) Absorption coefficient entered
  once, on the 30 um tapered row, as `derived` (model inference from the length series plus a unit conversion).

## pan2019 (OE 2019, TE0-TM0 hybridization in an x-cut LNOI ridge, HUST)

- Components 2 / metrics 15: `ring_r100` (resonator.ring, lnoi_rib): loaded Q 1.78e6 at 1572.6 nm (TE0, Lorentzian
  fit, 7 dB extinction) and 1.4e6 at 1538.0 nm (hybrid mode), extinction 7 dB, FSR 205 GHz (TE0) / 195 GHz (TM0),
  R 100 um, width 1.4 um, bus 1.4 um, gap 570 nm, 700 nm film, 400 nm etch, 72 deg sidewall, 1.8 um BOX.
  `gc_te` (fiber_chip_coupler.grating): 20 % / 6.9 dB per coupler, TE, C band inferred.
- Not entered: mode-hybridization wavelength (observed 1537 nm, designed 1562 nm; no registry parameter, see gaps);
  simulated mode-index maps, anti-crossing gaps (Fig. 2), group-index / FSR curves (Fig. 3) and the 1689 nm shift with
  SiO2 cladding (design study, no device metric); LN material indices (textbook values used in simulation); cited LNOI
  loss 2.7 dB/m.
- Fab / facility: fab `org_huazhong_university_of_science_and_technology` ("our fabrication process", "We have
  optimized the etching conditions"; all authors at WNLO, HUST); facility
  `org_center_of_micro_fabrication_and_characterization` (CMFC of WNLO of HUST thanked "for the facility support",
  p.10). NANOLN film supplier in notes.
- Judgment calls: (1) GC efficiency `measured` (printed directly for the coupler on this chip; the design is cited).
  (2) GC platform empty (grating etch depth not stated); ring `lnoi_rib` (400 nm of 700 nm etched).

## elkus2019 (OE 2019, photon pairs in a short thin-film PPLN waveguide, Northwestern / CREOL)

- Components 2 / metrics 11: `ppln_wg` (frequency_converter.shg): SHG normalized efficiency about 2000 %/W/cm2 at the
  phase-matching peak (author_estimate: read off Fig. 3(a), rests on the assumed 6.5 dB SH coupling loss), phase
  matching around 1541 nm (fundamental) / about 771 nm (SH), 1.5 um x 0.3 um, 1.5 mm long. `facet_lensed_fiber`
  (fiber_chip_coupler.edge): about 4 dB half fiber-to-fiber (1490-1610 nm, inferred endpoints), 6-7.5 dB half IL at the
  772.2 nm pump, 6.5 dB SH (assumed), < 5 dB pump at 1541 nm (origin not stated), about 4.5 dB C-band estimate.
- Not entered: phase-matching bandwidth "nearly 15 nm" (no frequency_converter bandwidth parameter, see gaps);
  photon-pair metrics (normalized brightness, CAR, coincidence rates, heralding efficiency; no registry parameters,
  D250-type deferral); Fig. 3(c) pump facet loss 4.85-5.25 dB at 1500-1502 nm (how obtained not stated); system losses
  10.8-14.7 dB and detector efficiencies / dark counts (setup); cited 4600 %/W/cm2 and 150 %/W/cm2.
- Fab / facility: none (fabrication details deferred to the cited earlier paper; authors at Northwestern University and
  CREOL, University of Central Florida). No facility.
- Judgment calls: (1) platform empty on both rows: the conclusion names LNOI but the ridge etch (rib vs strip) is not
  stated. (2) The SHG efficiency is a figure reading resting on an assumed loss: basis `author_estimate` with the
  figure locator and reading uncertainty in notes. (3) Subtype `shg` (the entered metrics are SHG; SPDC use in notes).
  (4) Journal extension of the authors' Frontiers in Optics paper: values kept.

## lentine2015 (IEEE Aerospace 2015, Sandia silicon photonics platform review)

- Components 0 / metrics 0. The paper is a review of Sandia's platform; every device value is cited to earlier work
  in the sentence or paragraph: resonant modulator < 1 fJ/bit (ref. 25) and 1-3 fJ/bit (continuation of the ref. 25
  description), MZM 24 GHz (ref. 27), Ge detector 45 GHz (ref. 19) with "typical dark currents ~10 nA" (continuation
  of the ref. 19 paragraph; no bias printed either), thermal lock over 55 C (ref. 39). The flip-chip bonded transmitter
  (5 Gb/s at 80 fJ/bit, IBM 45 nm CMOS driver, 14 um pads on 50 um pitch, Fig. 7) is a subsystem value that includes
  driver and leakage of over 50 transceivers (not a component metric); the modulator design is not described. The
  10 Gb/s receiver at < 3 fJ/bit is simulated system energy. Nothing to enter.
- Process statement for the org view (not a component row): process implemented in Sandia's MESA Complex, certified
  as a Trusted Foundry by the DoD in 2011 (p.3).

## Registry gaps

- Mode-hybridization (anti-crossing) wavelength of a waveguide / resonator: pan2019 observed 1537 nm vs designed
  1562 nm (p.1 Abstract, p.8). Proposed `hybridization_wavelength_nm` (resonator, waveguide_platform, polarization):
  wavelength where two orthogonally polarized guided modes anti-cross, designed vs observed in basis. Single example;
  low priority.
- Phase-matching bandwidth of a frequency converter: elkus2019 "nearly 15-nm-wide phase-matching bandwidth" around
  1541 nm (p.3, Fig. 3(a)), level not stated. Proposed: allow `bw_3db_nm` / a `phase_matching_bw_nm` for
  frequency_converter with the level and which wave in condition.
- Taper / width tolerance on photodetector rows: xia2001 simulated lateral-taper width tolerance 0.3 um (400 um taper)
  and 0.2 um (250 um taper) for < 0.2 dB responsivity change (p.2). Proposed: allow `taper_length_um` and
  `width_tolerance_nm` for photodetector (integrated taper couplers of waveguide PDs).
- MMI length tolerance: soldano1994 +/-5 um length window for excess loss < 1 dB and imbalance +/-0.5 dB (p.3). Proposed
  `length_tolerance_um` (splitter, crossing, wdm) mirroring `width_tolerance_nm`.

## Missing orgs

- None needed for fab / facility. Printed orgs for the org round, if wanted: "IMEC, University of Gent" (soldano1994
  p.4, wafer grower, not a fab role); "Royal PTT Nederland N.V., PTT Research" (soldano1994 p.1 affiliation); "ASIP
  Inc." (xia2001 p.1 affiliation); "Microsystems and Engineering Sciences Applications (MESA) Complex" at Sandia
  (lentine2015 p.3; D422 lists "Sandia MESA" for an org round, but no MESA id is in `organizations.csv` today, only
  `org_sandia_national_laboratories`; no component rows here, so nothing waits on it).
