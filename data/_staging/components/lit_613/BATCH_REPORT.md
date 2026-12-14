# lit_613 batch report

Distilled 2026-12-13. Papers: lit:dupuis2016, lit:lee2009a, lit:jeong2015, lit:stabile2011. Totals: 12 components, 88 metrics, 0 attributes (no modulator rows: the EO switch fabrics are `switch_fabric`, following the dupuis2015 / dupuis2015a precedent).
Validation: `merge_component_staging.py data/_staging/components/lit_613 --dry-run`: +12 components, +88 metrics, 0 errors (the only warnings are about rows already merged from other batches).
Page-1 titles checked: all four cached texts are the listed papers (publisher PDFs; dupuis2016 is the JLT 2017 issue version of the 2016 early-access paper, same DOI). stabile2011 has no `page_01.png` render and its text layer drops the symbols and numbers in the abstract; every abstract value is restated in the body (p.4, p.6), which was read from the page renders.

## lit:dupuis2016 (JLT invited paper): 3 components, 12 metrics

- `mzs_fabric_4x4` switch_fabric.mzi_mesh: on-chip IL 1-3 dB over 16 paths (de_embedded, normalized to a straight waveguide), crosstalk about 23 dB, 4 x 4 ports. Fig. 6(a), p.5.
- `mzs_fabric_8x8` switch_fabric.mzi_mesh: IL 1-3.6 dB over 64 paths, crosstalk 15 dB, 8 x 8 ports, dynamic power 142 mW total and 14 mW for the driver output stages (derived, mW -> W). Fig. 6(b), p.5-6.
- `mmi_crossing` crossing.mmi (separate test site): about 0.2 dB per crossing, crosstalk 38 dB at 1270 nm. p.5.
- Fab org_ibm (first person "we designed and fabricated" with IBM's CMOS9WG named, all authors at IBM). Platform soi (see Q2).
- Fabric wavelengths: O band, inferred (Fig. 6 axis 1.21-1.32 um); TE (same setup as Sec. II-C).
- Not entered:
  - Sec. II values. These are the 2 x 2 MZS crosstalk -27 / -23 dB, IL about 1 dB, the 12 / 57 nm crosstalk bandwidths, 1 mW per pi/2, about 25 mW/pi heaters, < 4 ns transients, the NMZS -34.5 dB / about 2 dB / 0.5 dB VOA at 0.6 mA, and the Fig. 1 single-ended / push-pull limits. The section reviews the devices of refs. [21] / [22]: the fabrication sentence cites [21], and Figs. 1-3 are "after reference [21] / [22]". Those devices are already merged as lit:dupuis2015 (see Q1).
  - The 3 dB/cm reference waveguide (p.3). It is part of the Sec. II-C setup description of the [21] measurements.
  - VOS mean 1.025 V, std 4 mV over 24 diodes (p.5). It is attributed to ref. [23], and there is no parameter (pi/2 drive voltage).
  - The 5 x 3 mm die (Fig. 4, after ref. [23]).
  - The nanosecond-scale switching in Fig. 8. No transition time is printed.

## lit:lee2009a (JLT 2009): 2 components, 18 metrics

- `ring_switch_2x2` switch_fabric.other (all-optical, two-photon-absorption pump):
  - Measured: ER 11.5 / 7.8 dB (in0-out0 / in0-out1) and port-to-port crosstalk 12.3 / 7.0 dB (the paper's own definition, p.6). The cross-state IL is about 4 dB above the bar state (`il_nonuniformity_db`, approx). Rise and fall times are < 2 ns (derived, ns -> us).
  - Ports 2 x 2 and 6 WDM channels. BOX 3 um and cladding 3 um.
  - Quasi-TM (polarizer after the chip, p.4). C band, inferred (the CW probe channel of the dynamic test is not named).
- `ring_d100um` resonator.ring (same physical rings, cross-noted):
  - Radius 50 um (derived from the 100 um diameter).
  - FSR 1.6 nm and 3-dB bandwidth 0.1 nm / 12.5 GHz on average: author_estimate (see Q4).
  - Waveguide 450 x 250 nm.
- Fab and facility org_cornell_nanoscale_facility. The text says "fabricated at the Cornell Nanofabrication Facility", which is a registry alias, so the facility is named as the place of fabrication (fab and facility, as for baehrjones2010). Platform soi: etch-through is not stated.
- Journal version of the authors' ECOC 2008 paper (ref. [19]), so its values are kept.
- Not entered:
  - Static power penalties (Table I) and dynamic penalties of 1.9 / 3.5 dB (p.6). No parameter (registry gap).
  - Sensitivity shift of about 0.1 dB and negligible interchannel crosstalk up to 23 mW (p.5). No parameter.
  - Ring IL of about 1-2 dB. It is cited to ref. [16].
  - Pump powers of 18 / 17 dBm. These are setup values, kept in the notes.
  - The tapered crossing and the inverse tapers. They have no values.

## lit:jeong2015 (JLT 2015): 3 components, 29 metrics

- `mrr_delayline_demux_1x4` wdm.other:
  - Measured: 1-dB width about 5.1 nm per channel, crosstalk < 10 dB on all channels, about 8 dB at 1550 nm.
  - Simulated: crosstalk > 30 dB (Fig. 3).
  - Design: 800 GHz spacing (author_estimate), dL 11 um, 4 channels, footprint 27300 um2 (derived from 130 x 210 um), and the geometry (R 9 um, Lc 15.5 um, gaps 250 / 190 / 200 nm derived from um).
  - Design kappa 0.47 / 0.94 / 0.78 entered as `power_coupling_pct` 47 / 94 / 78, author_estimate.
  - Also: MMI 1.6 x 2.2 um, Si 440 x 220 nm, BOX 2 um.
- `cross_junction_taper` and `cross_junction_plain` crossing.other (4 x 4 Banyan test structures):
  - FDTD for the taper junction: < 0.1 dB and leakage > 30 dB (simulated).
  - Values from matching the calculated spectra to the measurements: taper junction about 0.1 dB / about 30 dB, plain junction 1.6 dB / about 7 dB. These are entered as derived, method indirect (see Q5).
- Fab org AIST (borderline) and facility org_tia_super_clean_room. The acknowledgment thanks the TIA-Super Clean Room Management Office, AIST, for device fabrication. This follows the hatori2014 handling. The fabrication sentence is passive and all authors are at PETRA.
- Not entered:
  - Shape factor (1-dB / 10-dB bandwidth ratio): measured about 0.80 (proposed), 0.31 / 0.59 (the two conventional DMZI DeMUXs, fabricated); calculated 0.87 / 0.32 / 0.66. No parameter (registry gap).
  - The two conventional DeMUXs as rows. Shape factor and size (0.03 / 0.113 mm2) are their only values, so they have no performance metric that fits.
  - Temperature tolerance of +/-40 K. It is inferred from the 1-dB width and has no parameter.
  - Insertion loss. The spectra are shown normalized and no value is printed.
  - Fig. 10 / Fig. 11 sensitivity calculations. These are hypothetical parameter sets (e.g. the assumed -1.5 dB / -5 dB junction).

## lit:stabile2011 (JLT 2011, simulation paper): 4 design components, 29 metrics

- `wg_microbend_r20`, `r15`, `r10`, `r5` waveguide_platform.bend, row_kind design, platform inp (InP / Q deep-etched, air-clad), fab empty.
- Loss per 180-degree bend as `insertion_loss_db`, scope per_component (includes junction coupling and in-plane radiation; excludes substrate leakage and scattering):
  - r20: about 0.2 dB (text).
  - r15 / r10 / r5: 0.34 / 0.78 / 1.19 dB, read off Fig. 4 (simulated, +/-0.03 dB).
- Polarization conversion as `intermode_crosstalk_db` (TE-like to TM-like, 90-degree bend): > 25 dB for tilt < 2 deg and about 35 dB residual at vertical sidewalls. These go on the r20 and r5 rows (the two Fig. 7 designs; the sentence is generic to both, see Q6).
- Geometry design_target on every row: outer radius as `min_bend_radius_um`, 1.5 um input width, Q 650 nm, InP upper cladding 2 um, etch 2800 nm. Vertical effective index 3.28 (simulated) is on r20 only.
- Not entered:
  - Loss variation for a +/-100 nm width variation: +/-0.01 vs +/-0.10 dB at 20 um, +/-0.35 vs +/-0.07 dB at 5 um (p.4). This is the paper's headline result. There is no parameter, and `width_tolerance_nm` is not allowed for waveguide_platform and is a window, not a slope (registry gap).
  - Fig. 4 coupling / radiation split, Table I mode powers, 1.2 % / 0.2 % / 1.4 % loss shares, azimuthal mode numbers. These are kept in the notes.
  - Fig. 5 whispering-gallery plateaus (inner radius > 0, other designs) and the Fig. 4 points at 3 / 8 / 25 / 30 um. These are other designs with no text statement.
  - Polarization-conversion lengths of 200 / 150 um. These are cited to ref. [21].

## Missing fab / facility orgs

- None. org_ibm, org_cornell_nanoscale_facility ("Cornell Nanofabrication Facility" is an existing alias), org_national_institute_of_advanced_industrial_science_and_technology and org_tia_super_clean_room are all in the registry.

## Judgment calls for the auditor

1. dupuis2016 Sec. II is excluded as a whole, including uncited sentences such as 1 mW per pi/2, about 25 mW/pi, the 0.6 mA VOA giving 0.5 dB, and the 3 dB/cm reference. The reason is that the section reviews the devices of refs. [21] / [22]: the fabrication sentence cites [21], and Figs. 1-3 are reproduced. The alternative is to apply the reproduced-value exclusion only sentence by sentence, as the dupuis2015a heater row did. Recommendation: keep it excluded. The same values already sit on the lit:dupuis2015 rows.
2. dupuis2016 4 x 4 fabric values are entered. The paper calls the 4 x 4 a review of its ref. [23], but neither Fig. 6(a) nor the value sentence attributes the data to it. The printed values also differ from the merged lit:dupuis2015a row (1-3 vs 1.5-3 dB, about -23 vs -25 dB). Recommendation: keep.
3. dupuis2016 has two fabric rows (4 x 4 and 8 x 8). The paper says it "designed and fabricated a 4 x 4 and 8 x 8 switch fabric", and the die holds two switch devices. It does not say whether the 4 x 4 and 8 x 8 data come from one physical fabric used in two configurations. Recommendation: keep two rows (different port counts and topology use).
4. dupuis2016 platform soi. The paper only says "silicon photonic", plus its Sec. IV remark that the couplers and phase shifters inherit the SOI waveguide birefringence. The stricter alternative is to leave the platform empty. Recommendation: keep soi.
5. lee2009a ring FSR and 3-dB bandwidth (0.1 nm / 12.5 GHz "on average") are author_estimate because their origin is not stated (lee2008a precedent). Measured is arguable from "on average". Recommendation: keep author_estimate.
6. jeong2015 crossing values come from matching analytic spectra to the measured test-structure spectra. They are entered as `derived`, method indirect, following the jeong2013 fitted-kappa precedent. A "standard fit of own data" reading would make them `measured`.
7. jeong2015 design kappa (0.47 / 0.94 / 0.78) is entered as `power_coupling_pct` author_estimate. It could equally be left as design notes.
8. stabile2011 polarization-conversion statements are generic to the two Fig. 7 radii, so they are entered on both the r20 and r5 rows. The Fig. 7 readings at 2 deg (about -25.5 / -29 dB) are consistent.
9. lee2009a `il_nonuniformity_db` 4 dB: the cross-state minus bar-state path loss is used as a port-loss spread.

## Registry gaps (skipped value, locator, proposed definition)

- `shape_factor` (wdm, unit 1): jeong2015 about 0.80 measured (p.5, Fig. 8(b)), 0.87 calculated (p.3). Definition: ratio of the -1 dB to the -10 dB passband width of a filter channel, as defined by the source.
- `loss_sensitivity_db_per_width` or a loss-variation-for-width-window pair (waveguide_platform, splitter, ...): stabile2011 +/-0.01 dB for +/-100 nm (20 um, whispering gallery) and related values (p.4). Definition: loss change over a stated lateral-dimension window (window in condition).
- `power_penalty_db` (switch_fabric, modulator, wdm): lee2009a Table I and dynamic 1.9 / 3.5 dB at 10 Gb/s (p.5-6). Definition: receiver-sensitivity penalty at the stated BER and rate against a back-to-back reference. The lee2008a batch hit the same gap.
