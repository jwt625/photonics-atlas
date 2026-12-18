# lit_658 batch report

Distilled 2026-12-18. Papers: lit:dwivedi2015a, lit:lu2015d, lit:baxter2006, lit:pascar2015. All four cached texts match
their source rows (page-1 titles checked). Totals: 10 components, 88 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_658 --dry-run` -> +10 components, +88 metrics, 0 errors,
no warnings on this batch's rows.

## dwivedi2015a (IEEE PTL 2015, width- and thermal-tolerant Si FIR filters) - 3 components / 38 metrics

- `cmp_lit_dwivedi2015a_mzi_width_tolerant` (wdm.cascaded_mzi, fabricated, 15 metrics): width sensitivity < 60 pm/nm and std ~15 pm/nm
  (n = 4), thermal drift ~80 pm/K, ER > 25 dB and IL < 0.3 dB over the C band, FSR ~5 nm, design / SEM arm widths and lengths,
  220 nm nominal / 215 nm measured Si, 2 um BOX.
- `cmp_lit_dwivedi2015a_mzi_width_thermal_tolerant` (wdm.cascaded_mzi, fabricated, 14 metrics): width sensitivity < +/-65 pm/nm
  (std ~15, n = 4) and thermal drift < +/-15 pm/K (std ~3) over 1501-1540 nm, design FSR 10 nm (author_estimate), design / SEM
  TE and TM arm widths, arm lengths, Si / BOX thickness.
- `cmp_lit_dwivedi2015a_demux_4ch_design` (wdm.cascaded_mzi, design, 9 metrics): simulated 30 pm/nm and 8 pm/K,
  designed spacing 6.4 nm and first-stage FSR 12.8 nm (author_estimate), 4 channels, 2 stages, first-stage arm lengths, k = 0.5.
- Fab: `org_imec;org_epixfab`, process "IMEC standard passive platform via the ePIXfab MPW service (200 mm SOI)" (p.2 Sec. III,
  "fabricated in IMEC's standard passive platform using the ePIXfab MPW service"). Design row: fab empty.
- Not entered: the ~1 nm/nm sensitivity of a conventional MZI (simulated, Fig. 1(c)) and the "20-fold" ratio; SPR (splitter
  polarization rotator) per-port transmission Fig. 7 (~-3 dB per port, a split deviation of a 50 / 50 splitter, no other value,
  so no SPR row); shallow-etch MMI (no value); insensitive point ~1525 nm (no parameter); Fig. 6(c)(d) points outside 1501-1540 nm
  (in notes).
- Judgment calls: (1) wavelength span of the width-tolerant rows (1530-1570 nm) taken from the Fig. 4(b)/(d) axes with
  wavelength_inferred (text: "over the entire spectrum"); (2) printed "+/-65 pm/nm" and "+/-15 pm/K" stored as magnitudes with
  qualifier lt and the sign change in condition; (3) IL < 0.3 dB scope unspecified (normalization reference not stated);
  (4) design-stated FSR of the TE/TM filter and the demux spacing / FSR as author_estimate (merged practice for design-stated performance);
  (5) the SPR and filter concept come from the authors' earlier papers (refs. [6], [7]) but all entered values are this paper's
  own new measurements.

## lu2015d (IEEE PTL 2015, 4 x 4 Si Benes switch of DR-MZIs) - 5 components / 37 metrics

- `cmp_lit_lu2015d_benes_4x4` (switch_fabric.mzi_mesh, 11 metrics): on-chip IL ~4.0 dB (all-cross) and ~5.8 dB (all-bar),
  crosstalk ~20 dB (all-cross) and >= 18.4 dB (all-bar, worst), 3-dB bandwidth ~35 GHz, total TO alignment power 22.37 mW and
  max EO power 1.38 mW (as W), per-element EO switching power 0.197-0.259 mW (Table I, p_pi_mw range, n = 6), 4 / 4 ports,
  footprint 5.44 mm2 (derived).
- `cmp_lit_lu2015d_dr_mzi_mrr` (resonator.ring, 14 metrics): TO tuning 215 pm/mW (derived from 0.215 nm/mW), ~40.9 mW per FSR,
  four q_loaded reads off Fig. 3(c)(d) (TO 0.41 / 4.63 mW, EO 0.26 / 2.71 mW), R 10 um, gap 200 nm, coupling length 2.7 um,
  cross-section.
- `cmp_lit_lu2015d_mmi_crossing` (crossing.mmi, 3): 0.17 dB per crossing (cutback 10 / 20 / 30), 1x1 MMI 1.15 x 4.77 um.
- `cmp_lit_lu2015d_rib_wg` (waveguide_platform.straight, 5): ~2.4 dB/cm, cross-section.
- `cmp_lit_lu2015d_gc` (fiber_chip_coupler.grating, 4): ~6.7 dB/facet at 1550 nm, period 630 nm, etch 70 nm.
- Fab: `org_astar_ime` ("The whole fabrication process was done in IME Singapore", p.2; acknowledgment p.4), process
  "CMOS-compatible processes in IME Singapore, 248-nm DUV photolithography". No facility.
- Not entered: output-tap directional coupler (200 nm gap, 13 um) 6.2 dB splitting loss (FDTD; a port transmission of a tap with
  no fitting parameter, so the coupler has no row; the value is in the fabric notes as the subtracted term); element bar-state
  optical bandwidth 0.315-0.348 nm (Fig. 3(f); bandwidth definition not stated, and bw_3db_nm is not a switch_fabric
  parameter - registry gap, same as the merged guo2017a element); EO resonance shift (non-linear); Table I per-heater alignment
  powers (fabrication-error dependent; their sum is entered); Table II (other works); 2 x 2 MMI 5 x 31.5 um (no metric; geometry only,
  and mmi_* parameters are not allowed on switch_fabric).
- Judgment calls: (1) both fabric IL rows author_estimate: they rest on subtracting the FDTD-simulated 6.2 dB tap loss; scope
  de_embedded, method reference_structure; (2) no separate switch-element row: Fig. 3 element data go on the MRR row (tuning, Q),
  Table I in-fabric EO powers on the fabric row (guo2017a precedent), so the class question of the element (other vs mzi_mesh) does
  not arise; (3) 40.9 mW/FSR kept `measured` with "how obtained not stated" in notes (auditor may prefer author_estimate);
  (4) operating wavelength 1555.62 nm set with wavelength_inferred on the IL, bandwidth and p_pi rows (printed with the crosstalk
  only); crossing and waveguide loss band C inferred; (5) Fig. 3(c) and 3(d) Q curves do not share a low-power point (7750 vs 5500)
  - entered per panel with a note.

## baxter2006 (OFC 2006 OTuF2, LCOS WSS, Engana) - 1 component / 6 metrics

- `cmp_lit_baxter2006_lcos_wss_1x9` (switch_fabric.wss, platform other): IL < 4.65 dB fiber-to-fiber incl. connectors, extinction
  > 40 dB across blocked channels, 0.5-dB bandwidth > 80 GHz single node (measured) and > 52 GHz after 24 concatenated nodes
  (derived), 1 input / 9 outputs as configured.
- Fab empty: no fabrication or maker statement; all authors at "Engana Pty Ltd" (p.1 header). Engana is not in the registry
  (affiliation only, no fab / facility role under the current rules; listed for the header batch / org round if wanted).
- Not entered: 50 / 100 GHz channel spacing (configurable grid; channel_spacing_ghz not allowed on switch_fabric), > 5 THz bandwidth,
  10 ports total, 0.1 dB attenuation resolution / +/-0.3 dB accuracy (no parameters).
- Judgment calls: (1) in scope as a free-space WSS with fiber in and out on an LCOS chip (D424 logic); (2) the 24-node "simulated
  concatenation" basis `derived` (computed from the unit's measured channel shapes) rather than `simulated`; (3) C band inferred from
  the Fig. 3 measurement for IL / extinction / bandwidth rows.

## pascar2015 (Photonics in Switching 2015, port-reconfigurable WSS array) - 1 component / 7 metrics

- `cmp_lit_pascar2015_port_reconfig_wss_7x21` (switch_fabric.wss, platform other): best IL ~13 dB (central WSS), most IL < 20 dB,
  crosstalk > 30 dB in most cases and ~20 dB in the worst cases, 7 inputs / 21 outputs as configured, 32 fiber ports in the design.
- Fab empty: "realized on an optical table using commercial off the shelf components" (p.2), no maker named. No facility.
- Not entered: loss-budget terms (2 dB per LCoS pass, 2.5 dB tilt, 2-3 dB collimator array, 1.5 dB grating; origin not stated) -
  in notes; ~1 dB A/R ripple, ~10 GHz optical resolution, 1100 gr/mm grating, 1 mm fiber pitch, 15:1 anamorphic ratio (no
  switch_fabric parameters) - in component notes.
- Judgment calls: (1) scope: a bench-top assembly of purchased parts, but fiber in and fiber out on LCoS chips, so kept under the
  free-space WSS ruling (not the camera-output exclusion); auditor should confirm; (2) "most losses better than -20 dB" and "most
  crosstalk below -30 dB" stored with statistic typical; (3) n_channels 32 used for the design fiber-port count (28 realized) - drop if
  the auditor prefers only n_inputs / n_outputs.

## Registry gaps

- `bw_3db_nm` (or an unqualified optical bandwidth in nm) on switch_fabric: lu2015d element 0.315-0.348 nm (p.3 Fig. 3(f)); type of
  bandwidth not stated, so not entered even with the parameter.
- `channel_spacing_ghz` on switch_fabric (WSS grid setting): baxter2006 50 / 100 GHz (p.1, p.2).
- WSS attenuation resolution / accuracy (dB): baxter2006 0.1 dB / +/-0.3 dB (p.3).
- Passband ripple (dB peak-peak) on switch_fabric: pascar2015 ~1 dB (p.3).

## Missing orgs

- None with a fab or facility role. Affiliation-only: "Engana Pty Ltd" (baxter2006 p.1), not in organizations.csv.
