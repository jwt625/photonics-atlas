# lit_668 batch report

Distilled 2026-12-19. Papers: lit:djordjevic2013, lit:luo2010, lit:xiao2007a. Page-1 titles match the source rows.
Totals: 17 components, 112 metric rows, 8 attribute rows. `merge_component_staging.py --dry-run`: 0 errors (the
5 warnings belong to other, merged sources).

## lit:djordjevic2013 (Opt. Express 2013, athermal Si ring modulators clad with a-TiO2)

Components / metrics (15 / 77):

| component | class | metrics |
|---|---|---|
| mod_ring_275nm | modulator.ring | 10 (static ER 35 dB at 193.295 THz and 2.3 V; 3-dB EO bandwidth ~2 GHz and 6-dB 2.7 GHz at 1.5 V, 0.3 Vpp; 8 dB/cm near-athermal loss; geometry) + 8 attributes |
| ring_275nm | resonator.ring | 6 (thermal drift -1.60 pm/K; geometry) |
| ring_250nm / 300nm / 350nm / 400nm | resonator.ring | 8 each (Q 6150 / 4075 / 12380 / 16500, photon lifetime, thermal drift, geometry) |
| wg_sio2_250 / 500 / 750 / 1000nm | waveguide_platform.straight | 3 each |
| wg_tio2_250 / 500nm | waveguide_platform.straight | 3 each |
| wg_tio2_750 / 1000nm | waveguide_platform.straight | 4 each (as sputtered and annealed) |
| cantilever_edge_coupler | fiber_chip_coupler.edge | 3 (~3 dB per facet to lensed SMF; tip 115 nm; Si 250 nm) |

Judgment calls:
- The 275 nm ring appears twice by width only: as the modulator (p.10-11) and as the near-athermal ring (p.10). One
  modulator row plus one resonator row with cross-notes (one physical device in two classes), because
  `thermal_drift_pm_per_k` is not allowed for `modulator`.
- Width series 250-400 nm: all rings on the die are P-i-N modulators, but only passive / thermal results are printed
  for them, so they are `resonator.ring` (test / width-series rings). The 250 nm row carries the printed -11.3 pm/C;
  300 / 350 / 400 nm drifts are slopes read from the Fig. 7(b) fit lines in GHz/C (-0.69 / -2.13 / -4.0) converted with
  8.0 pm/GHz (the paper's own -11.3 pm/C = 1.41 GHz/C pair), `extracted_from_figure`, approx.
- Radii: the mask rule (340 um at 250 nm, minus 25 um per 25 nm width step, p.7) gives 315 / 290 / 240 / 190 um,
  entered `derived`; 340 um `design_target`.
- Q is unqualified in the paper: `q_loaded` with a note. Photon lifetimes are the authors' Q-to-lifetime arithmetic:
  `derived`, ps -> ns.
- Propagation loss: printed sentence values (4.8, ~1, 9, 3.5 dB/cm) `measured`; the other Fig. 6(c) points (750 /
  1000 nm, both claddings, both a-TiO2 states) `extracted_from_figure`. Method printed as "OTDR similar to ref. 23
  using the OVNA": `method` unspecified (no OTDR value; not relabelled OFDR), wording in notes.
- 8 dB/cm "near the athermal condition" (conclusion) entered on the modulator row as `author_estimate` (no test
  structure of that width; origin not stated).
- Static ER 35 dB: Fig. 8(a) shows it is the OFF-state dip vs the 2.3 V ON state at 193.295 THz (dc on/off
  extinction); wavelength 1550.96 nm converted from the printed frequency.
- Wavelengths of Q, drift and loss rows: not printed; C band inferred from the frequency axes of Figs. 6(b), 7(a),
  8(a) (193.3-194.4 THz), `wavelength_inferred` true.
- Edge-coupler tip 115 nm (after oxidation) and all mask / film thicknesses `design_target` (no SEM or AFM
  measurement stated for them).
- Fab: "We fabricated the devices" (p.7) by authors at UC Davis (5) and Intel (3); the acknowledgment states the
  devices were fabricated in the Marvell Nanolab facility (UC Berkeley) and the North California Nanotechnology Center
  (UC Davis) (p.11). Entered fab `org_university_of_california_davis` (borderline, as the fu2023 / shang2015 rows of
  the same group), facility `org_marvell_nanofabrication_laboratory` + `org_north_california_nanotechnology_center`;
  UC Berkeley not fab (only its facility is named; D634 / D653 precedent). Coordinator may prefer fab empty because
  the authors span two orgs.
- Journal extension of the authors' OIC 2013 paper (ref. 11) and CLEO 2013 paper (ref. 10): values kept; no value
  sentence attributes a number to them.

Not entered:
- TiO2 film results (100 nm test films on Si substrates, not components): n = 2.420 and TOC -2.15e-4 /K at 360 W /
  12 % O2 (p.6), Fig. 3 index / TOC vs O2 and RF power curves, AFM roughness 0.463 / 0.226 / 0.237 nm rms (p.6 Fig. 3
  caption), XRD phase results.
- Design calculation: confinement-factor ratio 0.837 and athermal design width 305 nm (p.6, Fig. 1); predicted
  acceptable radius 80 um for Q > 5000 (p.7); expected athermal width 280-285 nm (p.10, an inference).
- > 70 dB/cm after rutile formation (anneal >= 750 C, p.10): estimate from chip insertion loss, width not stated;
  kept in TiO2 waveguide notes.
- P-i-N forward resistance 28 ohm at 1.5 V and turn-on voltage 0.9 V (p.10 Sec. 5): no modulator parameter (registry
  gap below). Sharp cut-off "around 4.5 GHz" (p.11): no parameter. Fig. 6(b) ring extinctions: not printed.

## lit:luo2010 (Opt. Express 2010, high-bandwidth silicon ring-assisted MZI interleaver)

Components / metrics (1 / 23): `cmp_lit_luo2010_triple_ring_mzi_interleaver`, `wdm.interleaver`, fabricated, soi_strip.
Measured (TE): 3-dB bandwidth 120 GHz (ideal and non-ideal regimes, Fig. 7(b) / 8(b) labels), adjacent-channel
crosstalk 20 dB best at 1550 nm, 10 dB at 1530 nm, 6 dB at 1600 nm, non-ideal regime 5 dB (bar) / 10 dB (cross),
insertion loss 8 dB device_total (fiber in, lens-collected out), reconfiguration power 5 mW. Simulated crosstalk 40 dB
(optimum) and 12 dB (kappa1 0.8). Design: FSR 250 GHz and group index 4.3 (`author_estimate`), path difference 279 um,
footprint 0.36 mm2 (derived to um2), waveguide / BOX / cladding / DC gap and length / heater geometry.

Judgment calls:
- The paper defines channel crosstalk as the extinction between the passband of one channel and the stopband of the
  adjacent channel: `crosstalk_adjacent_db` (narasimha2007 precedent).
- 3-dB bandwidth and non-ideal-regime crosstalks have no printed wavelength: 1548-1558 nm from the zoom axes,
  `wavelength_inferred`. IL 8 dB: 1530-1600 nm inferred from Fig. 7(a) (passband peaks near -8 dB), scope device_total,
  ref_plane unspecified (output collected by a lens onto the detector, not a fiber).
- Fab empty: "We fabricate the fully reconfigurable interleaver" (p.7) by authors at Cornell University and UC Davis
  (two orgs). Facility `org_cornell_nanoscale_facility` ("performed in part at", p.9).

Not entered:
- 20-dB bandwidth 142 GHz (= 0.57 FSR) (p.8, Fig. 7(b)): no parameter (registry gap; candidate already listed in D443).
- Simulated 20-dB bandwidths of the single / double / triple ring designs 0.72 / 0.61 / 0.55 FSR (p.4, Fig. 2(d)):
  normalized, the single / double designs not fabricated.
- Design coupling coefficients kappa1-3 (0.96 / 0.68 / 0.25; single / double optima 0.89, 0.97 / 0.62): model
  optima reached by thermal tuning; in notes only. Racetrack length 558 um: no parameter, in notes.
- Ring loss cases 2 / 4 dB per ring (Fig. 3): model inputs.
- Heaters and 3-dB directional couplers: geometry only, no own performance, not separate rows.

## lit:xiao2007a (Opt. Express 2007, MMI 1.30 / 1.55 um demultiplexer in slot waveguides)

Components / metrics (1 / 12): `cmp_lit_xiao2007a_slot_mmi_demux_1300_1550`, `wdm.other`, `row_kind: design`.
Simulated quasi-TM: contrast 26.03 dB (1.30 um) and 28.14 dB (1.55 um) as `extinction_db`; IL < 0.2 dB at both
wavelengths (one row, band unspecified, both wavelengths in notes); effective index 1.9978 / 1.7423 of the access slot
waveguide. Design geometry: LMMI 119.8 um, WMMI 3.0 um, wf 250 nm, taper 250 -> 500 nm over 10 um, slot height
100 nm (`slot_width_nm`, horizontal slot in condition), Si layers 200 nm.

Judgment calls:
- Platform empty: the paper names Si wires, a low-index slot (n = 1.60) and SiO2 cladding but no SOI / buried oxide
  for the device (SOI only in the introduction's general text; D423).
- The horizontal slot height hs entered as `slot_width_nm` (definition allows horizontal slots, orientation in
  condition); each Si layer hf as `core_thickness_nm`.

Not entered: beat lengths 23.90 / 19.96 um and ratio 1.197 (no parameter); S-bend output gap 3 um and bend length
40 um (no parameter); Fig. 4 sweeps (curves only); 435.5 um conventional SiON MMI length (another device, computed
with ref. 4's method).

## Missing fab / facility orgs

- "Marvell Nanolab facility, University of California, Berkeley" (lit:djordjevic2013 p.11 Acknowledgments, facility):
  mapped to `org_marvell_nanofabrication_laboratory`; the printed alias "Marvell Nanolab facility" is still not in
  `org_aliases.csv` (already queued for the org round in D653).
- No other missing orgs (North California Nanotechnology Center, UC Davis, Cornell NanoScale Facility are in the
  registry).

## Registry gaps

| value | locator | proposed parameter | definition |
|---|---|---|---|
| 28 ohm at 1.5 V forward bias (P-i-N injection trenches) | djordjevic2013 p.10 Sec. 5 | widen `series_resistance_ohm` to `modulator` | series / forward resistance of the modulator diode at the stated bias |
| 0.9 V turn-on | djordjevic2013 p.10 Sec. 5 | `turn_on_voltage_v` (modulator) | forward turn-on voltage of an injection-diode modulator |
| 142 GHz 20-dB bandwidth | luo2010 p.8 Sec. 4; p.9 Fig. 7(b) | `bw_20db_ghz` (wdm) | full passband width at -20 dB in frequency (D443 candidate) |
| -2.15e-4 /K TOC of the a-TiO2 film | djordjevic2013 p.6 | none proposed | material property of a test film, out of component scope |
| 1.41 / 0.20 GHz/C | djordjevic2013 p.10 | `thermal_drift_ghz_per_k` (D443 candidate) | resonance frequency drift per kelvin; here the pm/K form is printed too, so nothing is lost |
