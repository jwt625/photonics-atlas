# Batch lit_451 report (2026-12-04)

Papers: lit:vazimali2022, lit:lee2009, lit:dupuis2015. Page-1 titles match the source rows for all three.
Validation: `merge_component_staging.py data/_staging/components/lit_451 --dry-run` -> +6 components, +48 metrics,
0 errors. No component_attributes.csv (no modulator rows).

| paper | components | metric rows |
|---|---|---|
| vazimali2022 | 0 | 0 |
| lee2009 | 0 | 0 |
| dupuis2015 | 6 | 48 |

## lit:vazimali2022 (Advanced Photonics review, TFLN nonlinear photonics)

- 0 rows. Review article ("Review Article", p.1). Every device value in the text, Tables 1-3 and Figs. 3-8 is
  credited to a numbered reference; the authors' own group results are also cited (refs. 82, 40, 129, 130, 137,
  139, 166, 167: e.g. 4600 %/W/cm2 SHG p.6, SFG bandwidth about 20 nm p.8, nonlinear isolator > 150 nm / 40 dB p.8).
  Figs. 1-2 (p.3) are generic schematics (mode area about 30 um2 vs < 1 um2, index contrast) with no device of this
  paper. Nothing presented as new in this paper (rule 3, D259 / D408; boes2023 precedent D812).
- Missing orgs: none needed.

## lit:lee2009 (IEEE JSTQE invited paper, Columbia)

- 0 rows. Invited paper; every device section is introduced by a citation of the authors' own earlier papers, so
  the values count as reproduced (D789 refinement for invited progress reviews; heck2010 precedent D936):
  - Four-ring cascaded microring modulator (p.5-6, Figs. 3-5: radii 4.98-5.04 um, FWHM about 0.1 nm, ER 5-16 dB,
    4 x 4 Gb/s error-free, about 5 Vpp): "measurements were taken on a four-ring cascade ... [57]", device "originally
    reported in [58]", setup in [57] (Lee et al., PTL 2007).
  - 1 x 2 all-optical comb ring switch (p.7-9, Figs. 6-10: 200 um diameter, FSR about 104 GHz, 100 ps / 0.93 ns
    rise / fall, active ER average 5.6 dB, drop ER 7 dB, 250 Gb/s, penalties 2.3-4.1 dB): device [63], results
    "reviewed" from [64], [65].
  - 2 x 2 ring switch (p.9-12, Figs. 11-15: 100 um rings, 0.1 nm 3-dB width, FSR 1.6 nm, ER 11.5 / 7.8 dB,
    interport crosstalk -12.3 / -7.0 dB, rise / fall < 2 ns, penalties): "experimentally investigated [67], [68]"
    (ECOC 2008, JLT 2009), setup details in [68].
  - 4 x 4 nonblocking router (p.13-15, Figs. 16-20: 10 um rings, 0.3 nm 3-dB width, simulated crossing 0.18 dB /
    < -20 dB, penalties about 1.3 dB and < 1 dB): fabricated "by Sherwood-Droz et al. [72]" (co-authored), setup
    details in [74] (OFC 2009).
  - Passive components and detectors (Sec. IV-A / IV-B, p.4-5): literature review with citations.
- Judgment call: the 4 x 4 router section could be read as the journal version of the OFC 2009 paper [74] (D408
  would then keep its values); I applied the invited-review rule because the device sentence cites [72] and the
  setup and results point to [74]. Auditor to confirm.
- Missing orgs (none entered; for completeness): "Cornell Nanofabrication Facility" (p.5, p.7, p.9, p.13) is the
  stated fabrication place of all devices; not needed while lee2009 has no rows.

## lit:dupuis2015 (JLT 2015, IBM 2 x 2 MZ switches, O band)

Components (all fab `org_ibm`, process "IBM CMOS Integrated Nano Photonics technology CMOS9WG (90 nm
photonics-enabled CMOS)"; fab sentence p.5 Sec. III-A "We designed and fabricated the MZS devices in IBM's ...
CMOS9WG", all authors IBM T. J. Watson; `org_ibm` as in the lee2013 / horst2013 precedents that name IBM's process):

| component | class | metrics |
|---|---|---|
| cmp_lit_dupuis2015_dc_mzs | switch_fabric.other | 17 (IL / crosstalk / -20 dB band, measured SE and PP; analytic IL / crosstalk at 1310 nm and simulated bands; gap, width, thickness, ports) |
| cmp_lit_dupuis2015_bbc_mzs | switch_fabric.other | 14 (IL / crosstalk / -20 and -23 dB bands measured; simulated -20 / -25 dB bands; width, thickness, ports) |
| cmp_lit_dupuis2015_pin_phase_shifter | phase_shifter.other | 10 (dc Vpi 1.11 V, P_pi 3.3 mW derived, length 250 um, ridge 320 nm / 100 nm step / 50 nm slab from Fig. 4(e), 10-90 % transitions SE and PP) |
| cmp_lit_dupuis2015_silicide_heater | phase_shifter.thermo_optic | 3 (about 25 mW/pi, length 50 um, trim power 2-25 mW range) |
| cmp_lit_dupuis2015_inverse_taper_edge | fiber_chip_coupler.edge | 1 (about 3 dB per facet) |
| cmp_lit_dupuis2015_si_wg_passive | waveguide_platform.straight | 3 (about 3 dB/cm at 1310 nm, 350 x 150 nm) |

Values not entered and why:
- Measured switch centre wavelength 1297 nm (p.6): no centre-wavelength parameter for switch_fabric (in notes).
- Contact resistance Rf = 15 ohm for a 250 um phase shifter (p.5): no resistance parameter for phase_shifter
  (registry gap below).
- Push-pull dc Vpi/2 = 1 V, 1.03 mA, 1 mW per arm (p.6; abstract "average phase shifter consumption of 1 mW"): a
  pi/2 value, not v_pi_v / p_pi_mw; no switch-level power row because the switch design is not named (notes).
- Analytic design inputs: confinement 0.7 (assumed), carrier densities 1.29e18 / 5.73e17 cm-3, FCA 18.65 / 8.31 /cm
  (p.3): model inputs, kept in conditions / notes.
- 3-dB coupling length 9.6 um at 1310 nm (simulated, p.4), about 18 % length reduction / factor 0.82 for the
  6.5 um bends (p.5, p.8): coupling_length_um and min_bend_radius_um are not allowed for switch_fabric, and the
  coupler has no measured performance of its own, so no splitter row; in the DC switch notes.
- Fig. 4(e) n++ to p++ spacing 1.96 um: no parameter (core_material text).
- Rib-to-ridge 20 um linear taper (p.5): geometry only, no row.
- Ref. [7] C-band 110 nm / -17 dB and ref. [26] 0.6 mW/pi (p.5-6): cited work.

Judgment calls for the auditor:
1. Phase-shifter drive values (dc Vpi 1.11 V, 3 mA, 3.3 mW) and the switching transients (Fig. 7) are printed for
   "the MZS" without saying whether the directional-coupler or the BBC switch was measured. Both switches use the
   same 250 um p-i-n design, so I put these values on one shared `phase_shifter.other` row instead of either switch
   (strict D159 would leave them out). The transient laser at 1297 nm equals the measured centre of the
   directional-coupler switch, a hint but not a statement.
2. Class of the p-i-n phase shifter: `phase_shifter.other`, following the many lit precedents for forward-biased
   carrier-injection phase shifters (lu2016a, kang2019, guan2014b, aflatouni2015); `modulator.phase` would need
   attributes and does not allow p_pi_mw / rise_time_us.
3. P_pi 3.3 mW `derived` (the paper prints it as 1.11 V x 3 mA, "leading to"), per D80a; the DevLog-021 modulator
   ruling (printed product = measured) was not applied because this is not a modulator row.
4. "Minimum crosstalk" entered as `crosstalk_db` with `statistic: best`. For the BBC push-pull switch the printed
   minimum (-23 dB) equals the level of the printed 46 nm band (and the abstract's "smaller than -23 dB over
   45 nm"), so "minimum" may mean the worst-port level at the best wavelength; condition says "as printed".
5. Measured IL / crosstalk wavelengths: O band, `wavelength_inferred: true` (source 1310 nm SOA, spectra
   1.21-1.37 um); the BBC push-pull rows cite the abstract's "in the O-band" and are not flagged inferred.
6. Analytic IL 0.7 / 0.3 dB and crosstalk 21.8 / 28.8 dB (Eqs. 8-9, p.3) entered only on the directional-coupler
   switch, because p.4 ties them to that switch at its 1310 nm centre; scope `device_total` with the FCA-only
   inclusion.
7. Platform `soi` for the switches, waveguide and edge coupler: the paper calls the passive waveguide a "rib", but
   Fig. 4(d) draws a rectangle with no slab; `soi_strip` vs `soi_rib` not chosen. Phase shifter and heater
   `soi_rib` (Fig. 4(e) slab).
8. Edge-coupler 3 dB per facet and waveguide 3 dB/cm `measured` (stated directly, method not stated; D167 analogue).

Missing orgs: none (org_ibm in the registry). Facility: none (acknowledgment thanks IBM teams for the CMOS9WG
development and a person for dicing; not a facility statement).

## Registry gaps

- `series_resistance_ohm` for phase_shifter: dupuis2015 p.5 Sec. III-A, typical contact resistance Rf = 15 ohm of a
  250 um forward-biased p-i-n phase shifter. Proposed: allow `series_resistance_ohm` for phase_shifter (forward
  resistance / contact resistance of an injection diode, method in condition).
- `center_wavelength_nm` for switch_fabric: dupuis2015 p.6 Sec. III-B, measured MZ switch centre 1297 nm (design
  1310 nm); campenhout2009 precedent (1530 nm) also in notes. Proposed: allow for switch_fabric ("centre of the
  low-crosstalk band").
