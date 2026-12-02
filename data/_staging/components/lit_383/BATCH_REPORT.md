# lit_383 batch report

Distilled 2026-12-02. Papers: lit:soref1993, lit:corbett2017. Result: 0 component rows, 0 metric rows (header-only
CSVs). Page-1 titles match both source rows; neither cached file is a correction / erratum. corbett2017 is a repository
copy: p.1 is the repository cover sheet, p.2-p.18 the published Progress in Quantum Electronics layout (same work).

## lit:soref1993 (Proc. IEEE invited review, 20 pages, single author)

Components: 0. Metric rows: 0.

Method: read the body (p.1-p.16) and every figure caption; scanned for first-person statements ("we have simulated",
"our idea", "I have estimated", "our estimates") and for numbers with units not tied to a reference.

Values not entered and why:
- Waveguide losses 0.5 / 0.6 dB/cm (TE / TM, 1.32 um, CVD SiGe ribs), 0.3 dB/cm (Ge-indiffused ribs), ~0.4 dB/cm
  (SOI / SIMOX ribs) (p.8 Sec. IX-A): cited refs. [73], [87], [80], rule 3. The "< 1 dB/cm" defect-density condition
  is cited [85]. The ~6 um x 6 um rib-to-fiber mode match (p.8) is a generic statement ("experiments indicate"), no
  device, no loss value.
- SiGe waveguide photodetectors (p.8-p.9 Sec. IX-B: TU Berlin MSM 0.2 A/W at 1.3 um, 500 pA/um2 dark; AT&T p-i-n
  50 % internal / 7 % external QE, 200 nA at -15 V, 1.5 Gb/s eye; IBM p-i-n 50 % internal QE, 200 ps impulse
  response, 10 pA/um2): cited refs. [95]-[98], rule 3.
- Light emitters (p.9: a-SiC LED 0.03 % EQE [103], SiGe QW LED internal QE [105], Er:Si estimates [109]): cited, rule 3.
- Thermo-optic SiGe MZI 8 dB extinction, 6.3 K, 245 mW, 4 us rise vs SOI 50 us at 30 mW (p.13 Sec. IX-G): cited
  refs. [149], [150], rule 3.
- 2 x 2 Si switches (p.12 Sec. IX-F, Fig. 22; ~50 % switched power, 2 deg crossing): cited refs. [145]-[148], rule 3.
- MEMS grating light modulator 30 % modulation, 20 ns, 3.5 V rms (p.13 Sec. IX-I): cited ref. [157], rule 3.
- Plasma-dispersion modulators (p.10-p.11 Sec. IX-D: Drude estimates Fig. 17, 200 MHz speeds, surface-plasmon
  modulator delta-n 4e-4 at 1.4 A/cm2, simulated MOSFET / DIFET / JFET / HBT modulators, AQW electroabsorption
  modulator with calculated 10 dB extinction, Figs. 19-21): modulator metrics belong to the EO atlas (rule 2); the
  author's own simulations and the AQW proposal are his earlier papers [112], [119], [120], [133]-[135] (D259 / D408);
  Fig. 17 is a material (Drude) estimate, not a component.
- Pockels coefficient estimates r41 = 6.9 pm/V and figure of merit 184 pm/V for ordered SiGe (p.11): material
  estimates from the author's earlier ref. [129] built on the measured beta-SiC value of ref. [128]; material data, EO
  scope, rule 3.
- Figs. 4-11 (absorption, index, free-carrier absorption, bandgap / lattice, band offsets): material data from refs.
  [20]-[22], [34], [38], plus the author's own bandgap estimates (Fig. 7): material properties, not components.
- Fig. 23 micromechanical waveguide modulators: proposal from ref. [152] (author's own earlier work), no values.
- Hybrid integration section (p.14-p.15: polyimide MZM Pockels 10-20 pm/V [177], waferboard [185], ELO arrays
  [171]-[174]): cited, rule 3 (and EO scope for the modulator).

Missing fab / facility orgs: none needed (no rows).

## lit:corbett2017 (Progress in Quantum Electronics review, 18 pages incl. repository cover)

Components: 0. Metric rows: 0.

Method: read the body (p.2-p.15) and all captions; checked each value paragraph for the work it summarizes.

Values not entered and why:
- Transfer-print placement accuracy +/- 1.5 um at 3 sigma (p.6 and p.8): cited refs. [26], [47], rule 3 (would
  otherwise be `placement_error_um`).
- Transfer-printed 824 nm edge-emitting lasers on Si, > 5 mW at 100 mA, 100 deg C (p.7): cited ref. [38] (the
  first author's earlier paper), rule 3 / D259 / D408. Pre-fabricated GaAs lasers on In / Ag paste: ref. [39], same.
- 1550 nm etched-facet InP lasers transfer printed to Si, FeCl3 selectivity > 2000 (p.8, Fig. 6 SEM images): summary of
  ref. [45] (the authors' own earlier paper); Fig. 6 carries no reprint credit but shows only SEM images, no values;
  D259 / D408.
- III-V-on-SOI optically pumped emitter (p.8): cited ref. [46], no value.
- Si membrane-reflector VCSEL, > 99 % reflectivity, cavity < 2 um (p.9): cited ref. [48] (authors' own earlier work),
  rule 3 / D259.
- Flexible GaN LEDs on PET (p.9-p.13, Figs. 7-9: < 10 % power drop, 457 -> 455 nm peak): reprinted from ref. [50]
  (D259 / D408); LEDs are also not a registry class.
- Flexible InP NM photodiode, 1 uA dark at -0.5 V, 0.12 A/W at 533 nm, bending to 38.1 mm (p.13, Figs. 10-12):
  reprinted from ref. [57], D259 / D408.
- Si NM flexible phototransistor 51 / 41 / 18 A/W (red / green / blue), 0.04 A/W at low bias, 1e5 photo-to-dark ratio,
  simulated absorption 20.2 % -> 48 % (p.14-p.15, Figs. 13-15): "Recently, we demonstrated ... [62]", figures reprinted
  from [62], D259 / D408.
- Si NM / pentacene diode 0.7 A/W at 532 nm, EQE 21.9 % at 632 nm, ~15 % EQE increase at 1.08 % strain (p.15-p.16,
  Figs. 16-18): reprinted from refs. [63] / [66], D259 / D408.
- PV-cell efficiencies (27.6 %, 13.5 %, > 30 %, 35.5 %, 43.9 %, 44.1 %), XeF2 etch rates, LED current densities: cited
  and out of scope (not PIC components).

Missing fab / facility orgs: none needed (no rows). Acknowledgments name only funders (Science Foundation Ireland /
IPIC, EU Horizon 2020 TOP-HIT, US NSF, ARO, AFOSR), not facilities.

## Judgment calls

- Both papers treated as reviews whose device values all come from cited works, including the authors' own earlier
  papers (D259 / D408; precedents D793, D795, D812, D837, D855 empty batches).
- corbett2017 Fig. 6 (InP lasers on Si, SEM) has no reprint credit; it illustrates ref. [45] and holds no value, so no
  row either way.
- soref1993 material-level own estimates (Drude plasma effect, ordered-SiGe r41, alloy bandgaps) are not component
  results and are EO / material scope.

## Registry gaps

None.
