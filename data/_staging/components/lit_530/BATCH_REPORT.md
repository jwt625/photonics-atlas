# lit_530 batch report (distill, 2026-12-09)

Papers: lit:zhou2012, lit:hafezi2012, lit:zhao2019a, lit:pintus2011. Each cached text was checked against its source
row (page-1 title matches; none is an erratum). Output: 10 components, 51 metric rows, 8 modulator attribute rows
(`component_attributes.csv`, as in earlier lit batches with modulator rows). Dry run
`merge_component_staging.py data/_staging/components/lit_530 --dry-run`: +10 components, +51 metrics, +8 attributes,
0 errors (the 5 duplicate-value warnings are in already merged batches). No fab or facility org entered in this batch;
no org missing from the registry.

## lit:zhou2012 (Opt. Express 2012, analytical NRPS in 1-D magneto-optical waveguides): 0 components / 0 metrics

Theory paper: transfer-matrix and Cauchy-contour calculation of nonreciprocal phase shift (NRPS) in 1-D multilayer
slab waveguides, an upper bound for NRPS, and re-examination of gap-, slot- and plasmon-enhanced MO waveguides
(assumed eps_xz = 0.005, indices assumed, p.8). No integrated component is designed. Not entered:
- NRPS curves of three-layer slabs (Fig. 2, p.9), the Ce:YIG/air-gap/Si/SiO2 map (Fig. 3, p.10), the slot /
  compensation-wall comparison (max 6 rad/mm, stabilizing at 5 rad/mm, Fig. 4, p.11), the 22 rad/mm upper bound and
  |dgamma| < 13.7 rad/mm (p.10): no NRPS parameter (registry gap, below), and they are slab (1-D) or waveguide
  cross-section properties, not components.
- Cu/MO bilayer surface plasmon at 1.55 um: L_pi 618 um, L_1dB 2.15 um, 288 dB insertion loss (Ag: 705 um, 4.07 um,
  173 dB) (p.14); the case (7) L_pi about 100 um at d about 10 nm (p.14). These are idealized 1-D (laterally
  infinite) structures with assumed material data, not an integrated device; judgment call, see Q3.
- The 52 rad/mm and 100 rad/mm claims are other papers' values (refs. [7], [8]; rule 3).

## lit:hafezi2012 (Opt. Express 2012, optomechanically induced non-reciprocity in microrings): 0 components / 0 metrics

Theory proposal. Every result (transmission spectra, phase shift, operating bandwidth 4 kappa, noise) is in units of
the ring decay rate kappa with assumed ratios (Figs. 2, 4-7); no material, geometry or wavelength is designed. The
only dimensional numbers (omega_m/2pi 78 MHz, g0/2pi 3.4 kHz, G/2pi 11.4 MHz, kappa_t/2pi 7.1 MHz, p.10-11) are the
cited toroid experiment of ref. [26] (rule 3), and the "few MHz" bandwidth (p.12) is a statement about current
experimental settings. Nothing enterable.

## lit:pintus2011 (IEEE PTL 2011, FEM design of a Ce:YIG / Si ring isolator): 1 component / 5 metrics

`cmp_lit_pintus2011_ceyig_si_ring_isolator_design`, `nonreciprocal.isolator`, row_kind design, platform `soi`
(pintus2017 precedent for the bonded Ce:YIG / Si ring), no fab (design only).
- Entered: TM resonance split 0.63 nm (simulated, 1550 nm), isolation > 20 dB within 15 % of the optimum coupling
  (simulated), ring width 600 nm and Si thickness 215 nm (design_target), Ce:YIG 350 nm as `cladding_thickness_um`
  0.35 (derived, nm -> um; the Ce:YIG is the bonded upper cladding).
- Not entered: ring radius R = 92.5 um and FSR = 1.26 nm (no `radius_um` / `fsr_nm` for nonreciprocal; kept in
  notes, same as pintus2013 / pintus2017); FWHM bandwidth vs coupling (Fig. 4, 13-80 pm over the plotted range; no
  isolator parameter for a resonance FWHM; readings in notes); optimum couplings about 0.06 / 0.12 / 0.175 (Fig. 4
  reading; no coupling parameter for nonreciprocal); isolation at the optimum (runs beyond the 80 dB axis, ideal
  model); Faraday rotation 7e-3 rad/um and the 50 G saturation field (cited from ref. [6], rule 3); TE split
  (negligible, no number); Fig. 3 contour map (only the chosen design point entered).
- Judgment: the isolation bound is entered at 1550 nm (design wavelength stated p.1) with all three assumed ring
  losses in one condition, since the paper states the 15 % / 20 dB result for the loss family as a whole.

## lit:zhao2019a (IEEE JSTQE 2019 invited, high-power InP PIC transmitters, UCSB): 9 components / 46 metrics, 8 attributes

Offset-QW (OQW) transmitter, epitaxy S1:
- `oqw_sgdbr_laser` (`laser.tunable`): threshold 45 mA, 15 mW at 100 mA (`author_estimate`: converted with the
  "estimated responsivity 0.9 A/W" of SOA 1), SMSR 55 dB near 1550 nm, 44 nm tuning 1521-1565 nm, SMSR > 45 dB over
  the range.
- `oqw_soa1` (`amplifier.soa`, 3 x 400 um): 6 dB gain at 10 kA/cm2, 1560 nm; S1 3-um ridge confinement 4.15 % and
  mode area 2.19 um2 (simulated, Fig. 1(b)); width, length.
- `oqw_booster_soa` (`amplifier.soa`, 350 + 500 um, flare 3-5 um): transmitter off-chip power 14.5 dBm (best, chip);
  section lengths and widths.
- `oqw_mzm` (`modulator.mzm`, 1 mm, Franz-Keldysh): 7 Gb/s NRZ OOK at -2.2 V / 3 Vpp, eye ER 11.5 / 11.7 / 8.5 / 7.3 dB
  at 2 / 4 / 6 / 7 Gb/s (Fig. 18 labels), drive 3 Vpp, length 1000 um (derived); 5 attributes.
Quantum-well-intermixing (QWI) transmitter, epitaxy S2:
- `qwi_dbr_laser` (`laser.dbr`): threshold 65 mA, 20 mW at 150 mA (`author_estimate`, see Q2), SMSR 40 dB near
  1556 nm, front / back mirror lengths 50 / 120 um.
- `qwi_eam` (`modulator.eam`, 250 um): 20 Gb/s NRZ OOK, eye ER 5.4 / 5.8 / 5.8 / 5.3 dB at 5 / 10 / 15 / 20 Gb/s
  (Fig. 27 labels); 3 attributes (no `eo_effect`: the mechanism is not named for the EAM; no drive / electrode type).
- `qwi_booster_soa` (`amplifier.soa`, 2 x 500 um, 3 um): off-chip power 19.4 dBm (best, chip; abstract and conclusion
  print 19.5 dBm, Sec. V value entered), gain about 14 dB read off Fig. 25 (`extracted_from_figure`, wavelength
  1556 nm inferred from the integrated laser), S2 3-um ridge confinement 3.73 % and mode area 3.37 um2 (simulated).
Designs (Fig. 3, row_kind design): `s2_single_ridge_soa_design` (1.5 um ridge into WG2: confinement 0.41 %, mode area
10.97 um2), `s2_double_ridge_soa_design` (w1 1.0 / w2 1.5 um labels: 0.35 %, 11.37 um2).

Not entered: sampled-grating burst widths / periods (the sentence cites ref. [42], rule 3; note); transmitter
footprints 5.5 x 0.36 mm, 3.5 x 0.36 mm and "8 mm x 0.36 um" (Fig. 28, unit misprint) (whole-PIC footprints, no
transmitter row; in notes); expected > 25 dBm with the ultralow-confinement SOA (p.9; prediction for a fabricated but
uncharacterized chip whose SOA design, single or double ridge, is not stated; in the design rows' notes); PL peaks
1550 / 1490 / 1450 nm (Fig. 7; no parameter; in core_material); stage-1 confinement "3 % ~ 4 %" (p.6; general
statement, the Fig. 2(b) value is entered); QWI SOA 1 (3 x 500 um, no metric of its own; mentioned in notes);
1x2 MMI (Fig. 10(b), no metric); laser LIV voltages and the Fig. 23 maximum about 22.5 mW (not stated in text);
SOA 1 used as photodetector (estimated 0.9 A/W; not a separate photodetector row, as for isaac2019: the value is a
conversion estimate, not a characterization; see Q4). Fab / facility: none (passive process description, all authors
at UCSB; the bio of one author names a UCSB facility role, which is not an acknowledgment).

## Judgment calls for the auditor

1. zhao2019a own-earlier-work risk (D259 / D408): the invited paper "summarizes development" and cites its own
   earlier reports (refs. [15], [29]: free-space experiment with the OQW PICs; refs. [16], [25]) but attaches no
   citation to any value sentence entered here, so all values are kept (watts2011 3.5 um disk precedent, residual
   risk noted in the component notes). Also note: the OQW SGDBR threshold 45 mA and 15 mW at 100 mA equal the merged
   `cmp_lit_isaac2019_sgdbr_laser` values (same group); zhao2019a does not say it is the same laser, so no cross-note
   was written. Recommendation: keep; if the auditor reads the strict line, the OQW rows would be the candidates.
2. Laser powers measured through the integrated SOA photocurrent: OQW 15 mW `author_estimate` (printed estimated
   responsivity); QWI 20 mW also `author_estimate` (conversion factor not stated for that chip). The merged isaac2019
   15 mW row is `measured` with "responsivity not stated"; one of the two conventions should be applied to both.
3. zhou2012 / hafezi2012 0 rows (theory without an integrated device design). Alternative for zhou2012: a design
   row for the Cu/MO plasmonic MZ isolator arm (L_pi 618 um, 288 dB), rejected as a 1-D idealization.
4. pintus2011 / zhao2019a design rows: zhao2019a Fig. 3 SOAs kept as `design` although a chip with an
   ultralow-confinement SOA was fabricated (Fig. 28), because the paper does not say which design it carries.
5. zhao2019a booster SOA rows carry the whole transmitter's off-chip output power (`output_power_dbm`, ref_plane
   chip, laser and upstream sections in the condition), the booster being the output element.
6. zhao2019a MZM `eo_material` set to `other` (bulk InGaAsP, Franz-Keldysh); `inp_mqw` would be the alternative.
7. Fig. 3(b) double-ridge widths `extracted_from_figure` (labels only); the single-ridge 1.5 um is in the text
   (`design_target`).

## Registry gaps

- NRPS per length for nonreciprocal / waveguide rows (zhou2012 p.10-11, 5-22 rad/mm calculated; earlier proposals
  `nrps_rad_per_mm` in lit_12 / lit_33 / lit_353): "nonreciprocal phase shift per unit length between forward and
  backward modes, rad/mm; magnetization and mode in condition".
- `radius_um` and `fsr_nm` for nonreciprocal (pintus2011 R = 92.5 um, FSR 1.26 nm, p.3; also pintus2013 /
  pintus2017).
- Resonance FWHM bandwidth for nonreciprocal resonators (pintus2011 Fig. 4 FWHMB, pm): allow `bw_fwhm_nm`.
- Ring-bus power coupling for nonreciprocal (pintus2011 Fig. 4 optimum kappa): allow `power_coupling_pct`.
