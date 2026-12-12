# Batch lit_568 report

Distilled 2026-12-11. Papers: xu2019e, komljenovic2018a, aihara2019, kohno2019 (all Optics Express OA). Totals:
14 components, 78 metric rows, 0 attribute rows. Validation: `merge_component_staging.py
data/_staging/components/lit_568 --dry-run` -> +14 components, +78 metrics, errors 0 (the 5 warnings printed belong
to other merged papers). Page-1 titles of all four cached texts match their source rows; no correction / erratum; no
garbled-text flag. xu2019e (text p.2-3, p.8-13) and kohno2019 (p.2-6) have column-fragmented text layers: all values
on those pages were read from the page renders. No paper had existing rows in `data/components/`.

## xu2019e (OE 2019, aliasing-free OPA with a plateau envelope, SJTU, AMF-fabricated)

- Components 5 / metrics 27.
  - `cmp_lit_xu2019e_opa16_cwa_cavity` (free_space_emitter.other, soi, 13 rows): steering ~64 deg (-32 to 32 deg,
    measured), main-lobe FWHM 6.71 deg measured / 6.28 deg simulated, SLSR >= 9.37 dB worst case (measured), median
    ~10.5 dB read off Fig. 12(e) (extracted_from_figure, n 14), simulated noise level ~12 dB (Fig. 9), insertion
    loss ~12.4 dB device_total `author_estimate` (loss budget incl. an estimated 3 dB facet reflection term), 16
    channels, 0.8 um pitch, chip footprint 1.4 x 1.7 mm (derived), 220 nm Si / 2 um BOX / 1.5 um cladding.
  - `cmp_lit_xu2019e_input_gc` (fiber_chip_coupler.grating): ~6 dB per coupler, typical, reference devices; 70 nm
    etch, 220 nm Si, 2 um BOX.
  - `cmp_lit_xu2019e_mmi_stage` (splitter.mmi): ~0.4 dB per stage as excess_loss_db (printed "insertion loss";
    the 4-stage budget term 1.6 dB excludes the split).
  - `cmp_lit_xu2019e_si_wg` (waveguide_platform.straight): ~3 dB/cm typical, reference devices.
  - `cmp_lit_xu2019e_curved_wg_array` (waveguide_platform.other, test_structure): back-to-back reference device
    mean IL 1.93 dB (n 16, device_total), per-array 0.9 dB as printed (loopback_half, derived), adjacent crosstalk
    12.6-27.5 dB (range, 1550 nm) and median ~14 dB from Fig. 11(b); width 500 nm (Fig. 10(c) label 0.5 um,
    derived), innermost radius 5 um.
- Wavelength: only the crosstalk is printed at 1550 nm; loss rows carry 1550 nm `wavelength_inferred` (design
  wavelength from the half-wavelength 0.775 um, p.4). Beam-steering rows carry no wavelength (not printed).
- Not entered: peak-intensity fluctuation < 0.45 dB over -30 to 30 deg and energy concentration 46 % (FWHM) / 63 %
  (main lobe) (no registry parameter, see gaps); simulated relative "transmittance" values (Figs. 4-8, the paper
  defines them as relative); simulated aliasing near 70 deg (theory 75 deg) and 0.4 dB simulated fluctuation; Fig. 3
  element plateau +/- 30.4 deg; projected < 3 dB optimized loss and the 0.58 dB/facet, 0.2 dB/cm, 0.06 dB/stage
  values (cited refs. 24-27); Fig. 2 generic simulation (0.5 um emitter, 1.8 um pitch). TiN heaters (120 nm,
  no performance value) and the MMI tree geometry: no rows (geometry only / not printed).
- Fab / facility: fab `org_amf` on all 5 rows (acknowledgment "for device fabrication", p.14; Advanced Micro
  Foundry kept as printed, acquired company stays its own org). No facility. `process_name` empty (DUV
  photolithography with RIE, no named process).
- Judgment calls: (1) per-CWA 0.9 dB entered as printed with basis derived (1.93 / 2 = 0.97; the paper rounds
  down), next to the measured 1.93 dB back-to-back value. (2) CWA scope `device_total` for the back-to-back value;
  whether the grating couplers / access waveguides are normalized out is not stated (in notes). (3) Worst-case SLSR
  as `ge` (no "minimum" statistic). (4) CWA class waveguide_platform.other (crosstalk_db definition covers arrays;
  dangel2008 precedent); its 0.8 um pitch is in notes (pitch_um not allowed for waveguide_platform).

## komljenovic2018a (OE 2018, on-chip calibration and control of OPAs, UCSB; theory only)

- Components 2 / metrics 12, both `row_kind: design`, platform empty (none stated for the designs; komljenovic2017
  precedent).
  - `cmp_lit_komljenovic2018a_opa512_model` (free_space_emitter.other): 512 channels, 1.25 um pitch, steering
    about +/- 13.9 deg until a grating lobe appears (simulated, 1550 nm), SMSR from Table 1 for three control
    algorithms on one row (24.07 dB DSGD, 21.12 dB PSO, 15.11 dB SPGD; simulated, algorithm and evaluation count
    in condition).
  - `cmp_lit_komljenovic2018a_mmi_40to1` (splitter.mmi): ~89 % coupled -> excess loss 0.51 dB (simulated, converted,
    1550 nm inferred), 50 um wide, 127 um long (tapers excluded), 40 inputs at 1.25 um pitch, 1 output.
- Not entered: Table 1 "power in main beam" 0.58 / 0.22 / 0.76 (no parameter; in notes); evaluation counts and
  calibration timing (algorithm properties); the 32-channel 6-bit illustrative case (no device values); the 30 um
  wide MMI of Fig. 8 (12 peaks at 158 um, 2.5 um pitch, 2 um input: geometry only, in the MMI row notes);
  per-waveguide power spread of Fig. 9(b) (simulated, not printed; a figure read would be about 0.015-0.031, left
  out); component-count scaling formulas.
- Fab / facility: none (no fabrication).
- Judgment call: the abstract array model (omnidirectional emitters, crosstalk ignored) kept as a design row, as
  the merged komljenovic2017 theory-only OPA rows; it carries the paper's quantitative SMSR / steering results.

## aihara2019 (OE 2019, membrane BH DFB laser on an optically coupled III-V/Si waveguide, NTT)

- Components 4 / metrics 24.
  - `cmp_lit_aihara2019_bh_dfb_500um` (laser.heterogeneous, inp_membrane, 17 rows): threshold 3.5 mA (25 C) and
    7.5 mA (80 C), max fiber output 7.9 mW (25 C) and 3.3 mW (80 C; sum of both facets, ref_plane fiber), SMSR 50 dB
    and lasing 1552 nm at 40 mA, max operating temperature >= 393.15 K (120 C, derived), thermal impedance 189 K/W
    (derived from the two measured slopes), self-heating shift 16.2 pm/mW and 85.4 pm/K (derived unit conversions of
    0.0162 nm/mW / 0.0854 nm/K), kappa 33 1/cm (simulated), cavity 500 um, MQW width 0.6 um (SEM, derived), Si width
    840 nm and III-V thickness 230 nm (SEM, measured), SiN grating depth 20 nm (AFM), BOX 2 um.
  - `cmp_lit_aihara2019_inp_taper` (waveguide_platform.transition, platform other): < 0.1 dB calculated transition
    loss (simulated, C band inferred), 100 nm tip, 50 um.
  - `cmp_lit_aihara2019_siox_ssc` (fiber_chip_coupler.edge, platform other): 2 dB per facet to an HNAF (derived
    from the L-I curves with and without fibers, method indirect, 1552 nm inferred).
  - `cmp_lit_aihara2019_siox_wg` (waveguide_platform.straight, platform other): calculated substrate leakage
    1 dB/cm for 2 um BOX (printed 0.1 dB/mm, simulated); the 1 um BOX value (2 dB/mm) is in notes (not fabricated).
- Not entered: Fig. 1(a) effective indices 3.20 / 2.64 (calculated for reference waveguides, the 2 um III-V one from
  ref. 16); calculated 1/e2 horizontal mode width 0.87 um and metal distance > 1.9 um (design); Fig. 2(a) filling
  factors (no printed values); 0.6 C temperature rise at threshold; 7 % simulated Si / active temperature difference
  (in condition); critical thickness ~430 nm (cited ref. 26).
- Fab / facility: fab `org_ntt` on all rows (abstract "To fabricate the BH ... we used direct wafer bonding and
  regrowth", all authors at NTT Device Technology Labs; matsuo2014 precedent). No facility.
- Judgment calls: (1) laser platform inp_membrane as the merged NTT membrane lasers (matsuo2014, eo:aihara2026),
  the Si waveguide in core_material; (2) SiOx parts platform other (bakir2010 precedent); (3) the fiber coupling
  loss `derived` (comparison of two own measurements, the paper's word "estimated" quoted).

## kohno2019 (OE 2019, ghost imaging with a 128-channel Si OPA, University of Tokyo, IME MPW)

- Components 3 / metrics 15.
  - `cmp_lit_kohno2019_opa128` (free_space_emitter.other, soi, 9 rows): 128 channels, 2 um pitch, far-field FSR
    45.6 deg (+/- 22.8 deg, calculated, simulated), beam FWHM < 0.5 deg at 1550 nm TE (measured), total insertion
    loss 10.9 dB device_total (measured, incl. ~3 dB lensed-fiber coupling), chip 4 x 4 mm (derived), 210 nm Si /
    2 um BOX, 400 nm width (derived from 0.4 um).
  - `cmp_lit_kohno2019_tin_ps` (phase_shifter.thermo_optic): P_pi 18.5 mW (derived from ~37 mW per 2 pi on a test
    MZI), heater ~1 kOhm (author_estimate, consistent with 6.1 V / 6.1 mA), response ~20 us (rise_time_us, measured,
    definition not stated), heater 5 x 200 um.
  - `cmp_lit_kohno2019_input_edge_coupler` (fiber_chip_coupler.edge): ~3 dB lensed-fiber coupling, author_estimate
    (isolation method not stated), per_coupler.
- Not entered: > 90 resolvable points and the 0.4 deg imaging-resolution equivalent (no parameter); ghost-imaging
  PSNR / N values (system); 100 us pattern switching (setup); wavelength scan 1498.8-1517.0 nm (off-chip grating
  steers that axis); projected > 100 MHz / > 10 GHz switching and ~500 resolvable points (refs. 14, 15, 18); heater
  12 um separation and 4 um grooves (notes). The 1x2 MMI splitters: no value, no row.
- Fab / facility: fab `org_astar_ime` on all 3 rows (MPW foundry service "provided by Institute of
  Microelectronics (IME)", p.3); `process_name` "8-inch silicon-on-insulator (SOI) multi-project wafer foundry service
  (IME)". No facility.
- Judgment call: the test-MZI P_2pi entered on the OPA phase-shifter row (the paper presents the test MZI as the
  characterization of its heaters; same 5 x 200 um TiN design implied, not stated explicitly; in notes).

## Missing fab / facility orgs

None: `org_amf`, `org_ntt`, `org_astar_ime` exist in the registry.

## Registry gaps (skipped values)

1. `free_space_emitter` main-lobe intensity variation over the steering range: xu2019e < 0.45 dB from -30 to 30 deg
   (p.1, p.13 Fig. 12(e)). Proposed `steering_power_variation_db` (dB, max minus min main-lobe peak over the stated
   steering span; span in condition). chen2024c "less than 3-dB beam power variation" is a further example.
2. `free_space_emitter` main-lobe power fraction: xu2019e 46 % within the FWHM / 63 % within the main lobe (p.13);
   komljenovic2018a 0.76 / 0.58 / 0.22 "power in main beam" (p.7 Table 1, simulated). Proposed
   `main_lobe_power_fraction_pct` (%, far-field power in the main lobe over the total, lobe definition in condition).
3. `free_space_emitter` number of resolvable points: kohno2019 > 90 (p.4); derivable from FSR / FWHM, so low
   priority.
