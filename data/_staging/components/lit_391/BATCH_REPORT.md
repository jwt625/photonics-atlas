# lit_391 batch report

Distilled 2026-12-02. Papers: lit:mckinnon2009, lit:wang2017e, lit:rabiei2002, lit:yang2018c, lit:sun2018a, lit:little1997a.
Totals: 27 components, 197 metric rows. `merge_component_staging.py data/_staging/components/lit_391 --dry-run`: +27 / +197,
0 errors. One warning: `cmp_lit_yang2018c_adc_mode_mux_4mode-m8` vs `-m7` have the same value and conditions apart from
`mode` (simulated TE2 and TE3 loss, both 0.05-0.16 dB as printed). Both rows are intended.

Page-1 titles checked against the source rows: all six cached texts are the right paper. No correction or erratum files.
Figure values were read from the PDF vector data (marker centres calibrated on the axis ticks) where the plots are vector
(mckinnon2009 Figs. 3, 4, 6, 8, 9). Otherwise they were read from zoomed page renders (wang2017e Fig. 3(b)).

## lit:mckinnon2009 (8 components / 64 metrics)

- Method paper: ring loss and self-coupling coefficients (alpha, t) from single-resonance finesse and extinction. SOI
  photonic wires (0.26 um Si, 2 um BOX, nominally 0.45 um wide). The alpha and t values exist only as plots.
- Rows (`resonator.ring`, platform `soi`):
  - folded (hairpin) rings, 367.08 um and 1112.7 um;
  - R 50 um racetrack;
  - five of the six Fig. 9 racetracks (R, Lc, Sc).
- `roundtrip_loss_db` = -20 log10(alpha) at 1550 nm, `extracted_from_figure` from the vector markers. It includes ring
  propagation and coupler loss (alpha, Eq. 14) and excludes the outcoupling.
  - 367 um: 1.6 dB.
  - 1112.7 um: 2.97 dB.
  - R 50: 1.27 dB.
  - (5,5,0.4): 0.29 dB.
  - (2,5,0.4): 1.96 dB.
  - (5,1,0.5): 0.37 dB.
  - (5,5,0.5): 0.22 dB.
  - (2,5,0.5): 1.97 dB.
- 367 um ring: finesse and extinction at 1469.6 and 1550.6 nm from the Fig. 3 vector markers (10.0 / 4.9; 19.1 / 6.5 dB).
- 1112.7 um ring: the printed critical-coupling extinction "E about -25 dB" is entered as 25 dB approx, measured. The
  wavelength (1517 nm) is inferred from the alpha / t crossing in Fig. 6.
- Geometry: cavity lengths, coupler length, nominal gaps, minimum bend radius, width, Si thickness and BOX.
  - um -> nm values are `derived` (D157).
- Not entered:
  - The (5, 1, 0.4) device: the paper calls its alpha / t assignment arbitrary (p.11). No row.
  - t (self-coupling) curves: no registry key for an amplitude self-coupling coefficient. power_coupling_pct = 1 - t^2
    would be a computed reinterpretation, so it is not entered.
  - Fit constants a0 / a1.
  - "FSR about 15 nm" for the "smallest resonators (radius 5 um)" (p.5): it is not tied to one of the four R 5 um
    devices (D159), and the text conflicts with the R 2 um devices of Fig. 9.
  - Setup loss of about -5 dB (setup, not a component).
  - Fig. 9 racetrack cavity lengths: not printed.
- Fab / facility: fabricated "as described in Ref. [3]", with no org named. Fab is empty (D80b). The wafer prints as
  "Unibond SOI" (note only).
- Judgment calls:
  - (a) A figure read with a dB conversion is kept as `extracted_from_figure`, not `derived`. The conversion and the
    read alpha are in the notes.
  - (b) A wavelength read from a plot axis is `wavelength_inferred: true`.
  - (c) The platform is `soi`, not `soi_strip`: the etch depth of the "photonic wire" is not stated.

## lit:wang2017e (6 components / 34 metrics)

- Rows:
  - dual-stage MZI switch element and single-stage MZI switch element (both `switch_fabric.other`, D158);
  - thermo-optic VOA (`phase_shifter.thermo_optic`, VOA precedent abediasl2015 / chung2017);
  - dual-ring delay section (`resonator.other`: two all-pass rings in series on one bus, not coupled to each other);
  - whole switchable delay line chip (`switch_fabric.other`, using `group_delay_ps`);
  - 60 nm thin-Si strip waveguide (`waveguide_platform.straight`).
  - Platform: `soi_strip` (Fig. 1(b) 1 um x 60 nm strip).
- Key values:
  - Dual-stage switch:
    - ER > 25 dB over 1520-1580 nm; peak about 35 dB from Fig. 3(b);
    - IL <= 0.5 dB (author_estimate, origin not stated);
    - average P_switch 12.24 mW; phase-error correction power 1.26 mW;
    - rise / fall 18.97 / 13.01 us.
  - Single-stage switch: ER about 30 dB peak and about 15 dB at 1520 nm (Fig. 3(b)).
  - VOA: about 20 dB at 2.1 V; 0.15 dB budget term.
  - Rings:
    - 23 ps delay range;
    - 12-33 mW tuning power;
    - 1.1 dB resonance loss at 10 ps.
  - Delay line:
    - delays: 1270 ps switchable, 10 ps step, 1280 ps total;
    - on-chip IL: 8.5 / 11.3 / 12.4 dB (`device_total`, author_estimate because grating-coupler de-embedding is not
      stated, D460);
    - GDD <= 25 ps/nm;
    - chip 28.62 mm2.
  - Waveguide: about 0.35 dB/cm (author_estimate: deduced from the stage 6/7 difference, length not printed); simulated
    n_eff 1.80.
- Not entered:
  - Cited from the authors' earlier work (rule 3, D259):
    - 0.61 dB/cm and 0.015 dB / 180 deg at R 30 um (ref. [38]);
    - 0.9 dB/cm for 220 nm Si (ref. [33]).
  - Ring "bandwidth of 60 GHz (about 0.48 nm)": no level stated.
  - OTDM / QAWG peak ratios (Tables 5 and later): system demos.
  - Per-switch Table 1 powers: entered only as the printed averages.
  - Eye-diagram jitter.
  - Table 2 / Table 4 rows of other works.
  - Grating couplers (127 um pitch): no performance values.
- Fab / facility: the chip "was fabricated" with CMOS-compatible processes and no org named. Fab is empty (D80b).
- Judgment calls:
  - (a) The switchable delay line is `switch_fabric.other` with `group_delay_ps` (registry definition covers switch
    paths).
  - (b) P_switch and correction power go in `power_consumption_w`, not `p_pi_mw`: a two-MZI cell, and the averages do not
    equal a pi power.
  - (c) The ring pair is one `resonator.other` row.

## lit:rabiei2002 (6 components / 43 metrics)

- Rows (`resonator.ring`, platform `polymer`, all TM-like):
  - 64 um and 55 um diameter rings (index difference 0.3, SU-8 / Teflon);
  - 440 um and 660 um diameter rings (index difference 0.1);
  - 500 um diameter ring (coupling estimate only);
  - EO-polymer (CLD1/APC) ring of the resonant modulator, R 750 um.
- Table II, read from the page render: FSR and finesse are `measured`. The "Loss*" column (scattering loss, excluding
  material loss) goes in `prop_loss_db_per_cm` as `author_estimate`: it assumes small bending loss and subtracts the
  Table I film loss.
- 55 um ring: thermal drift -112.2 pm/K. Derived from the printed 14 GHz/C at 1550 nm (chauhan2022 / orcutt2011
  conversion precedent); sign from the Fig. 7 blue shift.
- Modulator ring:
  - q_loaded 6.2e4 at 1300 nm;
  - FWHM about 4 GHz (`linewidth_mhz` 4000, derived);
  - 5.2 dB/cm (author_estimate, calculated from Q);
  - calculated coupling 3 % (simulated);
  - geometry.
  - Tagged `eo_atlas_candidate`.
- Not entered:
  - Abstract "Q as high as 1.3e5 at 1300 nm": not tied to a device in the text (D159). FSR / finesse arithmetic points to
    the 440 um ring, but the 500 um ring (Fig. 6, 1300 nm, Q not printed) cannot be excluded. The value is noted on the
    rows.
  - Modulator values (EO-atlas candidate):
    - V_FWHM 4.85 V at 1300 nm / 16 V at 1550 nm; 9 V for the R 300 um device;
    - 0.82 GHz/V;
    - r33;
    - > 2 GHz bandwidth;
    - 1 Gb/s eye;
    - 61 fF.
  - "Q at 1.55 um about half": not a printed value.
  - Table I film losses and indices (liquid out-coupling, ellipsometry): material films, not components.
  - Design curves (Fig. 1) and expected scattering losses (about 20 / 2 dB/cm): design estimates with no device.
- Fab:
  - The passive rings have fab `org_university_of_southern_california`. Basis: first-person "We have fabricated two
    different sets of devices" (p.3); all authors were at USC at the time (two now elsewhere, per the footnote) (D72).
  - The modulator ring fab is empty: its fabrication is described only in the passive voice ("similar to passive
    structures", D80b).
  - No facility.
- Judgment calls:
  - (a) Single add-drop filter rings are `resonator.ring`, not `wdm.mrr` (D400: no WDM path).
  - (b) The 0.1-set ring core is taken as SU-8 because only the cladding and channel materials are stated as changed.
    This is said in core_material.
  - (c) Fig. 4 labels (5 um width, 0.5 um vertical gap) are entered as figure labels, unit-converted, `derived`.

## lit:yang2018c (5 components / 44 metrics)

- Rows:
  - type-III 2x2 four-mode switch (`switch_fabric.other`);
  - MZI switch unit (`switch_fabric.mzi_mesh`, a cell characterized in the 8x8 Benes mesh, D158);
  - ADC 1x4 mode (de)multiplexer (`mode_converter.mdm_mux`);
  - waveguide crossing (`crossing.other`, platform `soi`: crossing design not stated);
  - edge coupler: inverse taper under an air-bridge SiO2 waveguide (`fiber_chip_coupler.edge`, platform `silica`, D82f).
- Key values:
  - Link IL ranges: 15.2-22.5 / 16.0-20.9 / 15.3-21.5 dB, `fiber_to_fiber`, including about 6 dB coupling.
  - Crosstalk-limited "optical SNR": > 15.3 / 17.1 / 16.9 dB.
  - Heater power: 430-1018 mW.
  - Switch unit:
    - 0.5-1.2 dB loss (simulated 0.4 dB);
    - crosstalk < -30 dB (cross) and < -28.3 dB (bar);
    - response about 20 us.
  - Mode (de)mux:
    - per-mode IL ranges and simulated values;
    - cascaded mux + demux crosstalk;
    - widths and coupling lengths.
  - Crossing: 0.3 dB (author_estimate, loss-breakdown term); crosstalk < -35 dB.
  - Edge coupler: about 3 dB/facet, scope `loopback_half`. Taken from the reference straight waveguide with halving not
    shown (D880 park2013 precedent).
- Fab: `org_astar_ime` on all rows ("fabricated ... at the Institute of Microelectronics, Singapore", p.3; "180 nm CMOS
  foundry of IME", p.5). process_name "180 nm CMOS foundry of IME, 248 nm DUV lithography". No facility.
- Not entered:
  - Received power penalties at BER 1e-9: link metric.
  - Routing-state counts.
  - MMI 6 x 43 um geometry: no MMI performance, so no splitter row. The dimensions are in core_material.
  - Single-mode rib waveguide: no loss printed.
- Judgment calls:
  - (a) The printed "optical signal-to-noise ratio" is signal minus the summed leakage of the seven non-established
    links. It is entered as `crosstalk_db`, not `osnr_db` (all osnr_db precedents are amplifier / ASE noise).
  - (b) Per-component switch / mux losses and crosstalk are `measured`; the paper states them as measured ranges but
    gives no method.
  - (c) Crossing 0.3 dB is read as per crossing: links differ in their crossing count, so a common path total is
    impossible.

## lit:sun2018a (2 components / 12 metrics)

- Rows:
  - The microring modulator's ring (`resonator.ring`, `soi_rib`). Only passive values:
    - q_loaded 5500;
    - FSR 6.6 nm;
    - ER > 20 dB;
    - heater tuning range > 1 FSR (6.6 nm);
    - geometry R 10 um, 400 x 300 nm ridge, 100 nm slab, etch 200 nm derived.
  - The integrated doped-Si heater (`phase_shifter.thermo_optic`): P_pi 19.5 mW measured / 18.1 mW simulated, 10 um long.
  - D396 cross-notes between the two rows.
- Wavelength: not printed in the text. 1281 nm is inferred from the Fig. 2(a) axis (O band).
- Fab: `org_intel` ("fabricated using Intel's silicon photonic process", p.2). process_name "Intel silicon photonic
  process" (printed wording). No facility.
- Not entered (EO-atlas candidate, rule 2): VpiL 0.52 / 0.4 V cm, EO bandwidth 50 GHz, 45 fF / 24 ohm, RC bandwidth
  148 GHz, NRZ / PAM4 ER and IL, TDECQ, fJ/bit.
- Also not entered:
  - Design Q about 5000.
  - "Photon-lifetime-limited optical bandwidth about 42 GHz": it numerically equals the resonance FWHM, but the paper
    does not call it that.
  - Laser-MRM walk-off < 40 pm/C: an estimate for a DFB laser vs the ring, not a device value.
  - Fig. 8 calculations (model).

## lit:little1997a (0 components / 0 metrics)

- Theory letter (design rules for maximally flat two-coupler Mach-Zehnder power dividers and a Sagnac loop mirror). It
  has no fabricated or dimensioned device, platform, wavelength or loss.
- The printed results are normalized:
  - flat response over about +/-20 % coupling deviation;
  - loop leakage 3000x lower than a quarter-beat coupler over 10 % detuning.
- No registry parameter fits. 0 rows (yariv2000 D781 / miller2012 D864 precedent).

## Missing fab / facility orgs

None. All named fabricating orgs map to existing ids: org_astar_ime, org_intel, org_university_of_southern_california.

## Registry gaps

- Ring amplitude self-coupling coefficient t (mckinnon2009 Figs. 4, 6, 8, 9): for example t about 0.62 at 1550 nm for the
  367 um ring, p.8 Fig. 4.
  - Proposed: `self_coupling_t` (unit 1, resonator): field self-coupling of the bus-ring coupler per pass, as extracted.
  - Only one paper so far: no addition proposed now.
- Delay bandwidth of a tunable delay line at an unstated level (wang2017e 60 GHz, p.4): no addition proposed (level
  undefined).
- Received power penalty at a BER for a switch path (yang2018c 1.0-5.6 dB at 40 Gb/s, p.7): link-level. No addition
  proposed.
