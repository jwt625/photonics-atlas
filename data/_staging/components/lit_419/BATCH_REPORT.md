# Batch lit_419: distill report

Date: 2026-12-02. Papers: lit:poon2009, lit:seok2015, lit:suzuki2019, lit:janz2004, lit:brouckaert2008. Each cached text
matches its source row (page-1 title checked). None flagged `garbled_text_layer`; symbols dropped by the text layer
(janz2004 R = 0.9, index step 0.012, C band; suzuki2019 Fig. 5 labels and Table I; brouckaert2008 Fig. 5 labels; poon2009
Table 3) were read from the page renders.

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_419 --dry-run` ->
+25 components, +181 metrics, 0 errors (no warnings on this batch's rows).

| paper | components | metric rows |
|---|---|---|
| poon2009 | 7 (4 fabricated, 3 design) | 48 |
| seok2015 | 6 | 34 |
| suzuki2019 | 6 | 31 |
| janz2004 | 3 | 30 |
| brouckaert2008 | 3 | 38 |
| total | 25 | 181 |

## poon2009 (Proc. IEEE 2009, invited review of the authors' cascaded microring matrix switch)

Components: `ring_switch_element` (switch_fabric.other, measured rise / fall 1.3 / 1.2 ns, 600 uW, ~20 dB normalized IL),
its ring twin `ring_switch_element_ring` (resonator.ring: Q 3500, FWHM 0.45 nm, 1544.24 nm, geometry), `matrix_2x2`
(switch_fabric.other: drop-port -30 to -40 dB, four per-ring dc powers 2220 / 300 / 960 / 290 uW), its ring twin
`matrix_2x2_rings` (Q 4500 typical, FWHM 0.35 nm, misalignment 0.9 / 0.3 nm), and three design rows from Sec. III / Table 3:
`single_ring_element_design`, `third_order_element_design`, `matrix_5x5_design`.

Not entered:
- MMI crossing 0.12 dB / > 40 dB crosstalk (Fig. 2, "Reproduced with permission from OSA [52]", D259a); 1.1 x 4.3 um MMI of
  ref. [61]; Table 1-2 comparisons; IBM 1.7 dB/cm and other cited values (rule 3).
- 5x5 path losses 4.7 / 1.76 dB (Table 4) and 3.7 dB Iwest -> Osouth: Eq. (7) uses the 0.12 dB crossing value from the
  reproduced Fig. 2(b) (rule 3, computed from cited values). Sec. IV network scaling (36 GHz link bandwidth, 28 dB link loss,
  7 x 7 tile limit, power penalties): network-level, not a component.
- Fiber-to-waveguide coupling "estimated to exceed 13 dB [72]" (cited). 56 / 44 GHz printed bandwidths = the FWHM in
  frequency (not a stated 3-dB width; FWHM kept in linewidth_pm). Resonance shift 0.56 nm at 0.95 V (no parameter for a
  carrier-injection ring shift; the diode response is non-linear). 5 Gb/s data routing (data_rate_gbps not allowed on
  switch_fabric). Per-length powers 18.1 / 2.44 / 7.8 / 2.36 uW/um kept in conditions. MEDICI 1.4 uA/um and 1.3 uW/um design
  values (per-length, notes level). MMI crossing fabricated on the chip has no own value: no row.

Fab / facility: org_the_hong_kong_university_of_science_and_technology (first-person "We fabricate", all authors HKUST,
p.16) + org_nanoelectronics_fabrication_facility (acknowledgment names the HKUST NFF nanofabrication, p.20). No missing org.
process_name "i-line (365 nm) photolithography, CF4-based reactive ion plasma etch" (as printed, p.17).

## seok2015 (JLT 2016, 50x50 digital MEMS switch)

Components: `mems_switch_50x50` (switch_fabric.mems: 8.5 dB longest-path on-chip loss derived from the fit, 50 / 50 ports,
7.6 x 7.6 mm), `mems_switch_cell` (Ls 0.7 dB, Lu 0.080 dB mean, ER > 65 dB, 0.85 / 0.47 us, pull-in 31 V, simulated ER
> 45 dB and crosstalk 32 dB, 125 nm gap, 145 x 145 um), `vertical_adiabatic_coupler` (waveguide_platform.transition,
simulated 0.01 dB and < 0.05 dB over +/-25 nm gap, geometry), `mmi_crossing` (crossing.mmi, simulated 0.011 dB, geometry),
`gc_io` (~5 dB author_estimate, D651), `polysilicon_wg` (20 dB/cm author_estimate).

Not entered: 0.17 dB/port normalized loss (no parameter); 85 nm flat ON response (laser-limited, no switch_fabric nm width);
OFF coupling < -50 dB at 1 um (statement, no data); "a few microwatts per cell" (no number); release voltage 21 V (no
parameter, notes); Fig. 1 / Fig. 3 architecture projections (assumed cited 0.01 dB crossing / 0.25 dB element). Si rib bus
waveguide: no own number (geometry-only, not a row; geometry on the crossing / coupler rows).

Fab / facility: "fabricated on six-inch wafers in Berkeley's Marvell Nanofabrication Lab" (passive, names the place, p.4):
fab org_university_of_california_berkeley + facility org_marvell_nanofabrication_laboratory (D448; seok2016 precedent).
process_name empty (no named process; seok2016 precedent). No missing org.

## suzuki2019 (JLT 2020, polarization-diversity 32x32 PILOSS switch with SiN overpass)

Components: `pd_piloss_32x32` (switch_fabric.mzi_mesh, platform si_sin_multilayer: on-chip 35 dB mean / 27 dB min
author_estimate (rests on the ~10 dB/facet estimate), PDL 3.5 dB mean / 0.32 dB min, worst-state crosstalk 8.8 / 3.7 dB,
32 x 32, 22.5 x 10 mm), `sin_si_transfer_coupler` (1.6 dB per transfer by cutback, Fig. 5 geometry), `sin_intersection`
(0.06 dB by cutback, MMI geometry), `sin_waveguide` (4.3 dB/cm at 1550 nm), `psr` (3 dB Table I term, author_estimate),
`edge_coupler` (~10 dB/facet author_estimate, 127 um pitch, 74 ports).

Not entered: DGD 1.7 ps (dgd_ps not allowed on switch_fabric; registry gap below); "75 % of paths PDL < 3 dB" (notes);
Table I routing WG 0.6 dB and SiN WG 8.5 dB (lengths not stated; notes); Table I switch-matrix 6.1 dB (origin not stated
and identical to the minimum-path on-chip loss of the authors' earlier 32 x 32 switch, lit:suzuki2018 Table I: kept out as
a D259 caution, notes); ref. [6] 10.8 dB fiber-to-fiber of the earlier switch (rule 3); transfer-coupler 3-dB bandwidth
"covers the C and L bands" (no number). Element MZ switches / heaters: no values (no row).

Fab / facility: org_national_institute_of_advanced_industrial_science_and_technology ("our CMOS pilot line", all authors
AIST, D84a) + org_tia_super_clean_room (footnote, suzuki2018 precedent). process_name "300-mm SOI, CMOS pilot line with
immersion ArF scanner; PECVD SiN overpass layer". No missing org.

## janz2004 (PTL 2004, silica echelle gratings)

Components: `eg_48ch` (wdm.eg: 4 dB fiber-to-fiber, adjacent crosstalk > 35 dB, 1 dB uniformity, PDL < 0.2 dB, PD shift
<= 10 pm, geometry, wall angle 89-90 deg, Al-wall R > 90 %, die 18 x 17 mm), `eg_256ch` (10 dB central channels,
crosstalk 30 dB, PDL < 0.2 dB, PD shift <= 10 pm, geometry, die 20 x 40 mm), `eg_uniform_metal` (earlier uniform-coating
variant: PDL 3 dB at 1560 nm).

Not entered: rms side-wall roughness < 25 nm (sidewall_roughness_rms_nm not allowed on wdm); grating focal lengths 7.5 /
30 mm (focal_length_um not allowed on wdm); facet widths 6 / 10.7 um and index step 0.012 (no parameter); Fig. 3
calculated modal reflectivity vs tilt (design calculation); "five times the area" AWG comparison (cites ref. [11]).

Fab empty: first-person / "our devices" statements by authors at NRC Canada, LNL Optenia Inc., Laval University and
Concordia University (D154 / D395); no acknowledgment. No facility.

## brouckaert2008 (PTL 2008, SOI PCG with DBR facets)

Components: `pcg_flat` (wdm.eg: ~6.3 dB mean central-channel on-chip IL, four per-channel values derived from the Fig. 5
labels, design geometry, ~10 deg facet tilt author_estimate), `pcg_dbr` (four per-channel on-chip IL labels 2.6 / 1.9 /
2.4 / 3.6 dB, crosstalk > 25 dB, design geometry), `dbr_facet` (reflector.bragg: simulated 0.4 dB mean, < 0.5 dB, 0.5 dB
as-fabricated; 600 nm period, 4 periods, trench 130 nm design / 150 nm SEM, sidewall tilts).

Not entered: loss breakdown 4.6 + 0.3 = 4.9 dB (CAMFR, sentence cites ref. [3], same values as the earlier paper), 0.5 dB
diffraction loss, 0.9 dB excess (notes); facet reflection loss "from 4.9 dB down to 1.0 dB" (1.0 = 4.9 - 3.9, computed
from the cited 4.9 dB: rule 3, notes); 7.5 dB of the earlier device (ref. [3]); BOX 1 um (only in the sentence describing
ref. [3]); 1.8 dB metal-coated PCG of ref. [6] (cited).

Fab empty: "we fabricated" by authors with the single affiliation Ghent University-IMEC and no processing place
acknowledged (brouckaert2007 / mangal2018 precedent). No facility. process_name "193 nm DUV lithography, ICP-RIE; deep
(220 nm) + shallow (70 nm) etch".

## Judgment calls for the auditor

1. janz2004 PDL < 0.2 dB entered on both the 48- and 256-channel rows from the abstract ("The devices have ..."), though
   the body states it for "an EG device"; wall angle 89-90 deg and Al-wall R > 0.9 (process-level, sample not identified)
   entered on both fabricated rows (D159 vs process-level statement).
2. janz2004 256-channel 10 dB IL scope `unspecified` (the sentence does not restate fiber-to-fiber, the preceding 48-channel
   sentence does). Alternative: fiber_to_fiber.
3. janz2004 `eg_uniform_metal`: separate row for the uniform-coating variant (3 dB PDL at 1560 nm), channel count not
   stated. Alternative: notes only.
4. brouckaert2008 DBR facet 1.0 dB left out under rule 3 (computed from the ref.-[3] 4.9 dB); the authors present it as
   their result. Alternative: enter as author_estimate on the reflector row.
5. brouckaert2008 flat-facet per-channel IL 6.6 / 5.6 / 6.7 / 7.2 dB derived from the Fig. 5 labels (DBR peak + improvement);
   channel wavelengths read off the axis (inferred, +/- 2 nm).
6. suzuki2019 SiN/Si transfer 1.6 dB entered as printed per transfer (Si -> SiN -> Si, both transitions in `includes`), not
   halved per transition.
7. suzuki2019 Table I switch-matrix 6.1 dB kept out (D259 caution, equals lit:suzuki2018); PSR 3 dB kept as author_estimate
   (origin not stated, D428 / D544). Abstract PDL average 3.2 dB vs body 3.5 dB (D417, body entered).
8. poon2009 ring twins (resonator.ring) next to the switch_fabric.other element / matrix rows (D396; D722 dasmahapatra2014
   precedent) rather than leaving Q / FWHM in notes (D407).
9. poon2009 design rows (single-ring, third-order, 5x5) entered with simulated / author_estimate values from this paper's
   own Sec. III calculations; matrix path losses excluded under rule 3 (reproduced 0.12 dB crossing input).
10. seok2015 polysilicon 20 dB/cm row (author_estimate, coefficient used in an estimate, platform `other`) and GC ~5 dB
    author_estimate (D651). Alternative: notes only.

## Missing fab / facility orgs

None: every fab / facility org named by these papers is in the registry (AIST, TIA Super Clean-Room, UC Berkeley, Marvell
Nanofabrication Laboratory, HKUST, HKUST Nanoelectronics Fabrication Facility). Printed but not entered as orgs: LNL
Optenia Inc. (janz2004 author affiliation only, p.1; no fabrication statement naming it).

## Registry gaps

| proposed change | skipped value + locator | proposed definition |
|---|---|---|
| widen `dgd_ps` to switch_fabric | suzuki2019 1.7 ps on the lowest-PDL path 23 -> 23' (p.5 Sec. III-C, Fig. 10) | differential group delay between the polarization (or mode) eigenstates through a stated switch path (path in condition) |
| widen `sidewall_roughness_rms_nm` to wdm | janz2004 echelle grating wall rms roughness < 25 nm (p.2 Sec. II) | rms roughness of an etched grating / facet sidewall of a WDM device (method in condition) |
| widen `focal_length_um` to wdm | janz2004 grating focal length 7.5 mm (48-ch) and 30 mm (256-ch) (p.3 Sec. II) | focal length of a concave (Rowland / echelle) grating; distinct from fpr_length_um |
| widen `data_rate_gbps` to switch_fabric | poon2009 5 Gb/s NRZ PRBS through the switch element and the 2x2 matrix (p.17, Fig. 9(d), Fig. 10(e)-(f)) | line rate routed through one switch element / fabric with the stated eye criterion |
| new `release_voltage_v` (switch_fabric, phase_shifter) | seok2015 switch-off at 21 V after pull-in at 31 V (p.5 Sec. IV, Fig. 8); seok2016 merged notes 24 V | voltage at which a bistable electrostatic MEMS actuator releases (hysteresis partner of pull_in_voltage_v) |
