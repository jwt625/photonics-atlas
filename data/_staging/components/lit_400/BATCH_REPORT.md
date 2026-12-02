# lit_400 batch report

Distilled 2026-12-02. Papers: lit:hibino2002, lit:okuno1999, lit:heyn2013, lit:dong2010c. All four cached texts match
their source rows (page-1 titles checked); none is a correction or another paper. Values were checked against the page
renders (hibino Fig. 6, 7, 9, 14; okuno Fig. 7, 9, 11, 12, 16 and Table I; heyn page 1 abstract (rendered from the
PDF), Table I, Fig. 2-7, 9, 11, 12; dong Fig. 1-4).

Validation: `merge_component_staging.py data/_staging/components/lit_400 --dry-run` -> +18 components, +141 metrics,
0 errors (the two warnings are on unrelated merged rows: guo2024a, ni2025b).

| paper | components | metric rows |
|---|---|---|
| hibino2002 | 5 | 23 |
| okuno1999 | 7 | 35 |
| heyn2013 | 2 | 56 |
| dong2010c | 4 | 27 |
| total | 18 | 141 |

## lit:hibino2002 (invited review, single author, NTT Photonics Laboratories)

Rows: 1.5 %-Delta and 2.5 %-Delta GeO2-silica waveguides (cutback loss Fig. 6, bend loss read off Fig. 7, minimum
bend radius by the paper's 0.05 dB/90 deg definition); compact 100-GHz 16-channel AWG (Sec. IV.A: design spacing /
FSR / path difference / footprint, TE-TM shift < 0.01 nm, peak IL 2.5-3.0 dB read off Fig. 9, scope unspecified);
enlarged-core SSC (< 0.2 dB/point, PDL < 0.04 dB, 2 mm taper, 11 x 11 um facet core, 6.5 um shadow-mask etch);
direct SMF butt coupling without SSC (1.6 dB/point).

Read at section level under D408 / D789 (invited progress review). Not entered because the device or value sentence
cites earlier work:
- 0.07 dB/cm 1.5 %-Delta (ref. [8]), 0.02 dB/cm 0.75 %-Delta 10 m waveguide (ref. [17]), half-waveplate < 0.4 dB
  (ref. [12] context), Fig. 3 bend radius vs Delta (ref. [4]).
- 256-channel AWG (2.7-4.7 dB, -20 / -40 dB, 0.03 nm; ref. [9]) and 400-channel AWG (3.8-6.4 dB; ref. [20]),
  Tables I-II.
- High-NA fiber TEC splice method and the 16-channel module (0.2 dB/point, 1.8-2.2 dB, heater < 1.2 W, 84 x 32 x
  11 mm; ref. [21]); 256-channel module with intermediate fan-out PLC (1.1 dB packaging excess, 0.1 / 0.3 / 0.4 dB
  connections, < -40 dB, 0.4 dB PDL, 127 um pitch arrays; ref. [21] / [22]).
- AWG with SSCs (3.9 -> 0.7 dB, 0.7-0.9 dB, -40 dB; ref. [10]).
- Sec. V tandem AWG work (primary AWG 2.5 dB, UV phase-error compensation to -37 dB, 1080-channel 4.5-10 dB /
  -32 to -25 dB / -24 to -18 dB; refs. [32]-[37], other NTT authors).
- Fig. 4 / Fig. 5 circuit-size curves (design), Fig. 14 Delta dependence (origin not stated), Fig. 16 TEC curve
  (ref. [21] method), Fig. 9 background crosstalk (reference level not stated).

Judgment calls (audit questions):
1. Waveguide rows (Sec. III.B.2) and SSC row (Sec. IV.C third method) are kept because their sections' device
   sentences are first-person and uncited, but the Introduction (p.1) says the authors are reducing "the propagation
   [9] and connection losses with newly developed SSCs [10]". A stricter D789 reading would delete both
   (wg_1p5pct, wg_2p5pct, ssc_enlarged_core, smf_butt_1p5pct). The 16-channel AWG sentence is uncited, the next
   density sentence cites [9]: same question.
2. fab `org_ntt` on all rows except smf_butt_1p5pct: first-person "We fabricated" (AWG p.4, SSC p.9) and "We were able
   to reduce waveguide losses" (process improvement, borderline D84a) by the single NTT author.
3. smf_butt_1p5pct: 1.6 dB/point (SSC comparison, p.9) entered; "about 2.0 dB/point" (p.5) and Fig. 14 (~1.7 dB)
   noted as a D417 conflict.
4. Loss wavelengths are not stated: 1550 nm `wavelength_inferred` (near-field patterns at 1.55 um, C-band AWGs).

Missing orgs: none.

## lit:okuno1999 (NTT Opto-Electronics Laboratories)

Rows: 8x8 matrix switch at 1.31 um (IL 7.3 / 7.5 dB TE / TM fiber-to-fiber, std 0.3 dB; ER mean and range per
polarization; switching power 371 / 357 mW; 1.2 ms response; ER > 20 dB over >= 100 nm; heater 4 mm x 50 um; 15 um
upper cladding; chip footprint); 8x8 switch at 1.55 um (6.3 dB, std 0.2 dB, ER 32.5 dB mean / 27.3 dB minimum,
377 mW); 30 deg crossing test circuit (0.14 dB, crosstalk < -60 dB); fiber butt coupling 0.4 dB/point; 0.75 %-Delta
waveguide ~0.1 dB/cm (includes curvature and DC losses); directional couplers set to 30 % and 45 %.

Not entered:
- Switch modules (6-8.7 dB, 23.6-36.5 dB, 100 x 100 x 22 mm): Sec. V.G device sentence cites ref. [16] (authors'
  JLT 1994 module paper; D408).
- Earlier switch values in Sec. I / II (3.8 dB, > 22 dB, 0.8 dB coupling; ref. [10]), refs. [11] / [12] values,
  previous-device thermal crosstalk 43 dB and 1.3 um +/- 25 nm range.
- Fig. 6 calculated excess loss / ER curves and the derived DC-penalty terms (0.8 dB, 0.04 dB); Fig. 13 calculated
  ER vs temperature (2 dB, 25 -> 100 C) and the 25 / 35 / 45 C points (no parameter); effective-index temperature fit.
- On / offset powers (no parameter; in component notes).
- Fig. 7 losses / crosstalk at other intersection angles (sibling designs).
- DC wavelength dependence k = 1.853 lambda - 1.927: gives ~0.5 at 1.31 um, so it does not describe the 30 % DC of
  the measured switch; device not identified (D159).

Judgment calls:
1. Switching power: text p.5 prints 0.037 / 0.036 W and the Conclusion assigns 0.037 / 0.036 W to the offset power;
   Fig. 9(c) labels Ave. 0.371 / 0.357 W, consistent with on minus offset (0.417 - 0.043) and with the 1.55 um
   switch's 0.377 W "almost the same". Entered from the Fig. 9(c) labels as p_pi_mw (`derived`, W -> mW) with a D417
   note.
2. fab: 1.55 um switch and its DC `org_ntt` (first-person "we fabricated", p.8 / p.9, all authors NTT). 1.31 um switch
   and its test structures fab empty (passive "were fabricated"; acknowledgment thanks named people for help in
   device fabrication without an org; D80b / D84b). The auditor may prefer org_ntt on all rows.
3. 1.55 um switch IL scope `unspecified` (coupling setup not restated); 1.31 um values are fiber-to-fiber (they
   include the 0.8 dB butt coupling).
4. Fiber coupling 0.4 dB and ~0.1 dB/cm `measured` with method `loss_breakdown` ("estimated from measuring
   test-circuits"); crossing 0.14 dB `measured` (test circuit, Fig. 7(a)).
5. DC split ratios 30 % / 45 % `author_estimate` (origin, design or measured, not stated).
6. Minimum ER of the 1.55 um switch: Sec. VI 27.3 dB entered (`ge`); Conclusion "over 27.6 dB" in notes.

Missing orgs: none.

## lit:heyn2013 (Ghent University-IMEC / imec)

Rows: 4-channel cascaded 1RR and 2RR ring WDM demux (wdm.mrr, soi_strip). Per design: design grid / FSR / geometry
(R 5 um, Lc 9 um, 450 x 220 nm, gaps, design power coupling, 2 um BOX, 1 um heater); Table I wafer means (1-dB and
3-dB width, XT at 2.4 nm, IL) with P10 / P90 in the condition; Fig. 2 typical channel; Fig. 7 wafer-mean collective
tuning efficiency and power per FSR, per-channel power per FSR; Fig. 12 worst-channel IL / XT after collective tuning
(146 dies) and the Fig. 11 example device; 1RR channel-position spread (0.17 / 0.26 nm) and group index 2.56; 2RR
footprint < 50 x 50 um2 per channel.

Not entered:
- Fig. 3 worst-channel IL histograms before collective tuning (no printed statistics).
- Fig. 4 wafer-scale centre-wavelength spread (30 nm, 23 nm without edge dies): the design is not identified (D159).
- Measured FSR "on average 11.35 nm" (stated once for both designs, D254; in notes), Fig. 6 FSR marker 11.25 nm.
- Fig. 5 / Fig. 6 single-device efficiencies and powers (0.0374 / 0.0273 nm/mW, 302 / 411 mW, pi-phase 38 / 51 mW):
  wafer means entered instead; example values in notes.
- 3.7 / 5.07 pJ/bit (assumed 20 Gb/s per channel) and the cited 89 mW/FSR, 2.4 mW/FSR, 15 fJ/bit (refs. [8], [10],
  [11]).
- Si-thickness sensitivity ~2 nm shift per nm thickness (registry gap, below).

Judgment calls:
1. Text p.4 swaps the wafer-mean efficiencies (1RR 0.028, 2RR 0.038 nm/mW); the Fig. 7(a) table (1RR 0.0383, 2RR
   0.0279) and the 296 / 407 mW per FSR agree with 1RR being more efficient. Entered from the table (`derived`,
   nm -> pm) with a D417 note.
2. fab `org_imec` with process_name "subset of processing modules from imec's Silicon-Photonics Platform (iSiPP)"
   (p.2) plus the acknowledgment of IMEC's 200 mm p-line (D448: fab, not facility). Journal extension of the
   authors' GFP 2012 paper (ref. [9]): values kept (D408).
3. IL scope `de_embedded` (grating-coupler envelope fitted and subtracted, p.2). Table I "XT at 2.4 nm" as
   crosstalk_adjacent_db; Fig. 11 / 12 worst-channel XT as crosstalk_db (type not stated).
4. P10 / P90 percentiles have no statistic enum: kept in the condition text of each mean row.
5. Wafer-mean IL / XT rows carry band c_band inferred (Fig. 11 channels at 1558-1567 nm); Table I rows 1540 nm
   (analysis window stated in Sec. IV).
6. Heater 1.2 um from the inner ring edge is an edge gap; heater_offset_um (centre offset) not derived.

Missing orgs: none (org_imec exists).

## lit:dong2010c (Kotura Inc. and Telcordia Technologies)

Rows: shallow-ridge Si waveguide (0.48 dB/cm one chip, 0.507 dB/cm mean and 0.015 std over 10 chips, simulated
neff ~2.9 / ng ~3.8, geometry); 100 um bend (design row, simulated ~1e-4 dB/cm radiation loss); second-order ring
filter (1.0 GHz 3-dB, 2 dB IL excluding fiber coupling, 51 dB rejection, ~25 dB at 2 f3dB, FSR 50 GHz / 0.4 nm,
5.56 pm/mW derived from 1.44 mW/GHz, ~72 mW per FSR, R 248 um); fifth-order ring filter (1.9 GHz, 3.5 dB, 53 dB,
~46 dB at 2 f3dB, FSR 50 GHz author_estimate, ~360 mW for five rings over one FSR).

Not entered:
- Ring round-trip loss ~0.1 dB (roundtrip_loss_db not allowed for wdm; noted).
- Theoretical sensitivities 4 / 26 / 150 GHz per nm of width / etch depth / Si thickness and the 9.6 GHz/K estimate
  (stated for the rings in general; GHz form needs a wavelength conversion; thickness / etch forms have no parameter).
- Thermal crosstalk 7.3 % (registry gap).
- Design targets FSR 50 GHz and bandwidth 1 GHz (in notes; measured values entered).
- Cited values (~0.1 dB/cm large-core, > 1 dB/cm submicron, > 100 GHz high-order filters).

Judgment calls:
1. fab empty: "We fabricated the devices" (p.3) with authors at two orgs (Kotura 8, Telcordia 5): org not unambiguous
   (rule 12 / D80b). The merged lit:dong2010 rows carry org_kotura from a staff-fabrication acknowledgment, which
   this paper does not have.
2. Class `wdm.mrr` for the GHz-bandwidth RF channelizing filters (ring filters used as channel filters, rule 10;
   jeong2013 CROW precedent); platform soi_rib (60 nm etch of 250 nm).
3. Tuning efficiency 5.56 pm/mW `derived` from the printed 1.44 mW/GHz with the paper's own 0.4 nm = 50 GHz.
4. Fifth-order FSR 50 GHz `author_estimate` (Conclusion statement; no fifth-order spectrum spans an FSR).
5. IL wavelength 1550 nm inferred (2nd order: Fig. 3(a) resonances at 1550.3-1550.9 nm); 5th order c_band inferred.

Missing orgs: none (org_kotura and org_telcordia exist, but neither is entered).

## Registry gaps

1. Thermal crosstalk between neighbouring heaters (dong2010c 7.3 %, p.4 Sec. 4; ratio of the unheated ring's
   resonance shift to the heated ring's shift). Proposed `thermal_crosstalk_pct` (phase_shifter, resonator, wdm,
   switch_fabric): "resonance / phase shift of an unheated neighbour divided by that of the heated element, %;
   pair and spacing in condition".
2. Resonance sensitivity to film thickness / etch depth (dong2010c 26 GHz/nm etch depth and 150 GHz/nm Si thickness,
   theoretical, p.5; heyn2013 about 2 nm shift per nm Si thickness, p.4). Proposed
   `wavelength_sensitivity_thickness_pm_per_nm` (wdm, resonator, fiber_chip_coupler): "shift of the centre / resonance
   wavelength per nm change of a vertical dimension (film thickness, etch depth; which in condition)"; GHz/nm values
   only where the paper fixes the wavelength.
3. roundtrip_loss_db allowance for wdm (dong2010c ring round-trip loss about 0.1 dB, p.3 Sec. 3).
