# lit_559 batch report

Papers: lit:perez2016, lit:renaud1996, lit:wang2015i. verified_on 2026-12-10. Totals: 3 components, 53 metric rows,
0 attribute rows. `merge_component_staging.py data/_staging/components/lit_559 --dry-run`: 0 errors (the warnings it
prints belong to other batches).

Page-1 title check: all three cached texts match their source rows (perez2016 "Reconfigurable lattice mesh designs for
programmable photonic processors"; renaud1996 "Semiconductor Optical Space Switches"; wang2015i "Low crosstalk Bragg
grating/Mach-Zehnder interferometer optical add-drop multiplexer in silicon photonics"). No correction / erratum; no
garbled text layer. Two-column renaud1996 tables (Table I-IV) are images: read from the page renders.

## lit:perez2016 (0 components, 0 metrics)

Theory / architecture paper: compares hexagonal, triangular and square MZI-mesh lattices by figures of merit (spatial
tuning resolution step in basic-unit lengths (BUL), reconfiguration performance, switching elements per unit area
3.96 / 2.40 / 1.52, replication ratio, access length and bend radius ratios; Tables 1-3, p.5-10). No device was
fabricated.

Not entered and why:
- Every device number is an assumed input, not a result: "if we assume ... IL of 0.2 dB for each TBU" (p.4); the
  application case "assume[s]" 2.5 dB/cm and n_g = 4.2933 at 1550 nm, MMI excess loss 0.1 dB each, BUL 700 um,
  12.25 mm2 chip area (p.10-11, Sec. 4). Bend radius ranges per platform (p.8) are generic statements.
- Mesh figures of merit (counts, ratios in BUL units) have no atlas parameter.
- Fig. 10 / Fig. 12 spectra (p.12, p.14) and "one BUL corresponds to a FSR of 100 GHz ... 100/k GHz" (p.12) are
  simulated responses of configurations programmed into a hypothetical mesh, built only on the assumed inputs above.
  A `row_kind: design` row for the 5 x 5 BUL2 hexagonal mesh (38 TBUs, p.11) would carry no performance metric of its
  own: `fsr_ghz` is not allowed on switch_fabric, and an FSR of a programmed filter is a property of the
  configuration, not of a component design. See judgment call (a).

Missing orgs: none (no fabrication; acknowledgments are grants only).

## lit:renaud1996 (0 components, 0 metrics)

Invited review of III-V space switches (directional couplers, MZI, digital optical switches, SOA gates). Every device
value is credited to cited work (Tables I-IV, all with a reference column; Figs. 5, 9, 10, 15, 18, 19 captions carry
references).

Not entered and why:
- Cited values (rule: values from earlier work not entered), including the authors' own Alcatel work: DOS results
  [53]-[63], 4-SOA modules [80]-[82], 4x4 clamped-gain SOA switch [91].
- Clamped-gain SOA (14 dB clamped fiber-to-fiber gain, < 0.5 dB polarization dependence, lasing 1508 nm, gain peak
  1538 nm, constant gain to +12 dBm at 200 mA, 1 dB gain variation over 25 nm; p.8-9, Figs. 18-21): the paragraph
  assigns the device to ref. [90] (Bachmann et al., Electron. Lett., "to be published"), a forthcoming paper of an
  author; Figs. 20-21 have no caption reference but describe the same device. Not entered (values the paper assigns to
  another, even forthcoming, paper of the authors).
- Traveling-wave SOA gain almost 30 dB at 200 mA and 9.5 dBm output saturation power (p.8, Figs. 16-17): no reference
  and no device identity (structure, wavelength, origin not stated). Not entered (source not stated; akiyama2007
  precedent for an unsourced comparison SOA in a review).
- InP DOS with integrated mode converter, crosstalk in the -30 dB range (p.7 Fig. 12): the surrounding text credits
  this design to ref. [63]. Not entered.
- InP waveguide loss "as low as 0.2 dB/cm" and "below 1 dB/cm" with electrodes (p.2-3): credited to refs. [19], [20].

Missing orgs: none needed (no rows).

## lit:wang2015i (3 components, 53 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2015i_bg_mzi_oadm_d1 (conventional BG/MZI OADM, Design #1) | wdm.bragg_cdc | 25 (12 performance, 13 geometry) |
| cmp_lit_wang2015i_bg_mzi_oadm_d2 (cascaded BG/MZI OADM, Design #2) | wdm.bragg_cdc | 25 (12 performance, 13 geometry) |
| cmp_lit_wang2015i_vgc_pair (TE focusing VGC pair) | fiber_chip_coupler.grating | 3 |

Performance per OADM: insertion loss above the VGC losses (de_embedded, reference_structure) input-drop and add-through
at the Bragg wavelength and input-through out of band; passband centre; 3-dB bandwidth; transmission isolation as
`extinction_db` (gt); interferometric crosstalk as `crosstalk_db` (point values at the 1558.1 nm launch wavelength,
Fig. 4, and mean / std over the 3-dB band, Fig. 5; liu2019g precedent for interferometric crosstalk). Geometry
(design_target, p.4 Sec. 2): 500 x 220 nm strip, 3 um BOX, 2 um cladding, period 320 nm, 3000 periods, corrugation
depth 10 nm (printed as (W1 - W2) / 2), MMI 6 x 128 um with 1.5 um / 20 um access tapers, 5 um S-bend radius;
footprint derived from the printed 391 um x 1.4 mm / 3.6 mm. VGC pair: 16 dB typical fiber-to-fiber, 127 um pitch,
875 um2 footprint (derived).

Not entered and why:
- Non-drop-channel rejection "as low as only 10 dB" (p.8 Sec. 3.3, Fig. 7): printed once for both designs, detuning not
  stated (sample identity ambiguous); in both component notes.
- Utilization factors 0.84 / 0.95 (p.7): no atlas parameter (registry gap below).
- BER power penalties (< 1 dB through and interchannel, ~1.5 / 2.0 / 1.6 / 1.2 dB, up to 0.6 dB difference; p.8):
  system-level measurements, no parameter.
- Grating length 960 um: no grating-length parameter for wdm (`grating_length_um` is not allowed on wdm); kept in
  notes (equals period x periods).
- Arm separation 23 um: no parameter; in notes.
- Cited values: 8 dB isolation of ref. [22], 40 dB / ~0.5 nm spiral BGs of refs. [27, 28], silica / FBG comparisons
  [12-14] (p.2-5).

Fab / facility: fab `org_university_washington`, facility `org_washington_nanofabrication_facility` (p.4 Sec. 2 and p.10
Acknowledgments: fabricated at the University of Washington Nanofabrication Facility (WNF) by a named staff member);
same as the naghdi2016 / chen2015 / lu2015a rows. No missing orgs. `process_name` empty (only "electron beam
lithography with a single full etch", no named process).

## Judgment calls

- (a) perez2016 entered with 0 rows (architecture / figure-of-merit study on assumed inputs; no fabricated device, no
  performance metric of a component design). Alternative: a `row_kind: design` switch_fabric.mzi_mesh row for the
  hexagonal 5 x 5 BUL2 application case (poon2009 precedent for proposed designs), which would need a performance
  parameter that the registry does not allow on switch_fabric.
- (b) wang2015i input-to-through "~7 dB" (Design #1) and "~13 dB" (Design #2) read as the out-of-band express-path loss
  (at the Bragg wavelength this path is the > 40 / > 45 dB isolation); band c_band inferred from the Fig. 3 span.
- (c) wang2015i "~6 dB and 7 dB" (and "~5 dB and 6 dB"): the approximate sign entered on both values (qualifier approx).
- (d) Transmission isolation entered as `extinction_db` (through-port suppression at the Bragg wavelength; naghdi2016
  precedent for through-port notch depth), not `crosstalk_db`.
- (e) Polarization TE on every wang2015i row from the TE-optimized couplers (p.4); the measurement polarization is not
  otherwise stated.
- (f) Crosstalk point values carry wavelength 1558.1 nm, printed as an example launch wavelength ("e.g., at
  1558.1 nm", p.6) for both designs; Fig. 4 peaks agree.
- (g) The Fig. 5 mean / std crosstalk rows carry the device's Bragg wavelength with "across the 3-dB reflection band" in
  the condition (no range computed).
- (h) Geometry rows duplicated on both OADMs (p.5: both designs use the same grating parameters); Design #2 has 5
  gratings (Fig. 1(b)).
- (i) renaud1996 clamped-gain SOA values left out although Figs. 20-21 carry no reference: the paragraph assigns the
  device to the authors' forthcoming ref. [90].

## Registry gaps

- OADM / add-drop utilization factor (wang2015i p.7: 0.84 and 0.95, ratio of the bandwidth at a stated interferometric
  crosstalk level to the 20-dB reflection bandwidth). Proposed `xt_utilization_factor` (unit 1, wdm): "ratio of the
  bandwidth within which interferometric crosstalk stays below the stated level to the stated reference bandwidth of
  the filter response (levels in condition)". Low priority (one example).
- `grating_length_um` not allowed on wdm (wang2015i 960 um Bragg grating inside an OADM, p.4). Proposed: widen
  `grating_length_um` classes to wdm (grating length of a Bragg / grating-assisted filter section).
