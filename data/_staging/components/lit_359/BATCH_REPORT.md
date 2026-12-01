# lit_359 batch report

Distilled 2026-11-30. Papers: lit:chen2018b, lit:bonaccorso2010, lit:sherwooddroz2011, lit:li2012b. Totals: 9 components,
49 metric rows. Validator: `merge_component_staging.py data/_staging/components/lit_359 --dry-run` -> +9 components,
+49 metrics, 0 errors (the two WARN lines name rows of other batches).

Page-1 titles match the source rows for all four papers (bonaccorso2010 is the arXiv v1 of the Nature Photonics paper;
no erratum, no other paper). Figure readings were taken from 300 / 600 dpi renders of the cached PDFs with pixel
calibration against the axis grid (helper scripts in the session scratchpad only).

## lit:chen2018b (The Emergence of Silicon Photonics as a Flexible Technology Platform, Proc. IEEE 2018): 0 components

Historical review (University of Southampton ORC). No figures or tables; every device number carries a reference
(rule 3, D259 / D408 for the authors' own earlier modulators and detectors). Sentences with numbers and no bracket in
the same sentence were checked: the 4.5 dB angled-fiber coupling (p.8) belongs to ref. [252], the 1.7 dB photonic wire
bond to refs. [253], [254], the 56 Gb/s / 300 mW and 575 mW driver figures (p.8-9) to the cited transceivers, the
0.7 / 0.1 dB/cm conclusion values (p.10) restate cited earlier text; the 0.4 um BOX threshold (p.2) is attributed to Rickman et al.
Nothing entered.

## lit:bonaccorso2010 (Graphene photonics and optoelectronics, arXiv version of Nat. Photonics 2010): 0 components

Review (University of Cambridge); `garbled_text_layer` on pages 14-15 (reference list only). Not entered:
- Graphene photodetector values (40 GHz, ~640 GHz RC limit, 6.1 mA/W, IPCE 15-30 %, p.8): cited (refs. 111-115).
- Fig. 6(a)-(b) graphene-PVA saturable absorber (absorbance, ~1.3 % transmission change vs pump, p.11-12): credited to
  refs. 13, 14, 125 (the authors' own earlier work, D259 / D408); also no registry class or parameter for a saturable
  absorber / modulation depth.
- Fig. 6(c)-(e) mode-locked Er fiber lasers (1526-1559 nm tuning, ~743 fs GO-mode-locked pulse): fiber lasers are out
  of scope (Contract v4); Fig. 6(c) is credited to ref. 125; the Fig. 6 table is a comparison of cited lasers.
- Fig. 5 deterministic placement of a flake on a fiber core (no value); Fig. 2 / Fig. 4 transparent-conductor,
  touch-panel and smart-window content (cited, not photonic components); the T / Rs worked example (p.6) is a
  calculation with assumed n and mobility.

## lit:sherwooddroz2011 (Scalable 3D dense integration of photonics on bulk silicon, Opt. Express 2011): 3 components, 16 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_sherwooddroz2011_pecvd_sin_wg | waveguide_platform.straight | 4 |
| cmp_lit_sherwooddroz2011_vertical_crossing | crossing.multilevel | 2 |
| cmp_lit_sherwooddroz2011_vertical_ring_filter | wdm.mrr | 8 |

Fab `org_cornell_university` (first-person "We fabricated", p.5; both authors Cornell, D72 / D80b); facility
`org_cornell_nanoscale_facility` ("performed in part at the Cornell NanoScale Facility", p.8; CNF recipes Table 1, p.4).

Values not entered and why:
- Crossing vertical separation 800 nm (p.6, Fig. 4(b)): edge-to-edge vs centre-to-centre not stated, so no `gap_nm`
  (no guessed geometry); value in component notes. Ring vertical / horizontal offsets of Fig. 3(b): no values printed.
- Bottom oxide 3 um and final cladding 3 um (p.4): the cutback waveguides' layer (L1 or L2) is not stated, so neither
  thickness is tied to the waveguide row; in notes.
- Recipe-trial improvements ~1-2 dB/cm with ~100 nm thickness non-uniformity (p.4): not this waveguide.
- PECVD recipe parameters (Table 1): process, in core_material text only. Inverse-taper edge couplers (p.5): no values.
- Cited: LPCVD SiN 0.1 dB/cm (ref. [22]), single-layer Si crossing comparison (ref. [26]).

Judgment calls:
- Waveguide "400 nm x 1 um" (p.6) / "400 nm x 1000 nm" (Fig. 4 caption): entered as thickness 400 nm and width
  1000 nm because the Fig. 3(b) mode plot and the Fig. 3(d) SEM show a core wider than tall (nothing measured off the
  images). Auditor may prefer to withhold both if the assignment counts as a guess.
- Propagation loss: "just over 1 dB/cm for most of the L-band" -> 1 dB/cm `gt`, band l_band, cutback, `measured`
  ("we estimate" quoted); plus a Fig. 4(a) reading 2.9 dB/cm at 1550 nm (`extracted_from_figure`, +/- 0.15).
- Crossing 0.04 dB `measured` per_component with method cutback (incremented crossing count); +/- 0.002 meaning not
  stated, statistic left empty; wavelength 1550-1600 nm inferred from the Fig. 4(b) axis.
- Ring used as the WDM drop filter of the two-layer link -> `wdm.mrr` (D400). "Channel bandwidth 25 GHz" ->
  `bw_3db_ghz` under the unqualified-bandwidth convention (D675). Extinction 24 dB assigned to the through port (Fig.
  4(c) dip). Drop-port "insertion loss -0.6 dB" -> `drop_loss_db` 0.6.
- `q_intrinsic` > 1e5 `derived` (D403): the TCMT fit uses both the through and the drop port normalized to the input,
  which fixes the coupling regime. If the auditor reads the fit as regime-assumed, `author_estimate`.
- Resonance wavelength about 1572.1 nm read off Fig. 4(c) (`center_wavelength_nm`, extracted) and used as the
  inferred wavelength of the ring rows.

Missing orgs: none (Cornell University, Cornell NanoScale Facility in the registry).

## lit:li2012b (Improving CMOS-compatible Germanium photodetectors, Opt. Express 2012): 6 components, 33 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_li2012b_ge_pd_10um | photodetector.ge_waveguide | 9 |
| cmp_lit_li2012b_ge_pd_15um_nodbr | photodetector.ge_waveguide | 5 |
| cmp_lit_li2012b_ge_pd_15um_dbr | photodetector.ge_waveguide | 5 |
| cmp_lit_li2012b_ge_pd_15um_dbr_finger | photodetector.ge_waveguide | 5 |
| cmp_lit_li2012b_ge_pd_15um_dbr_finger_cs2 | photodetector.ge_waveguide | 5 |
| cmp_lit_li2012b_si_dbr | reflector.bragg | 6 |

Fab `org_luxtera` + `org_freescale_semiconductor`, process_name "Luxtera/Freescale 130nm CMOS Photonics technology"
("Our Ge PD was manufactured with Luxtera/Freescale's 130nm CMOS Photonics technology", p.2 Sec. 2).

Values not entered and why:
- PD bandwidth 14-19 GHz "measured for multiple samples at 0.5V bias" and transit-time limit "estimated to be
  <21 GHz" (p.5): the samples are not tied to the 10 um or the 15 um devices (D159); in component notes. RC limit
  ~40 GHz (p.5): a calculation from the fitted R and C.
- Simulated single-pass absorption ~90 % (15 um) / ~75 % (10 um) and the predicted DBR gains 10 % / 25 % (p.4,
  Fig. 3(b)): no registry parameter (absorbed fraction; registry gap already listed in D417); in notes.
- Measured DBR gain "only a few percent at 1550 nm" (p.4): no number.
- Baseline 28 um PD 0.85 A/W at 1550 nm, 1 V, 3 uA dark current (p.3): cited from refs. [3, 4] (rule 3).
- ~1 fF analytic capacitances (p.5): cited refs. [5, 11]. Ge thickness, contact spacings cs1 / cs2, number of DBR
  periods: not printed.

Judgment calls:
- Fab both orgs: the sentence names the technology as "Luxtera/Freescale's" (Contract v7 "name the org with the
  process"). Precedent lit:mekis2010 carries only `org_freescale_semiconductor` because that paper states the wafers
  are processed in Freescale's fab; this paper does not say where. Auditor may drop Luxtera (technology owner) or keep
  both.
- Four 15 um design variants (Fig. 4 legend: DBR yes / no, contact spacing cs1 / cs2, continuous / fingered M1) as
  separate rows (rule 9). Their only per-device values are Fig. 4 readings at 1550 nm (0.83 / 0.85 / 0.90 / 0.945 A/W,
  +/- 0.01, 0.5 V). Capacitance ~9 fF and series resistance ~350 ohm are printed for "the 15 um PDs" as a group and are
  entered on each of the four rows; the dark-current range 0.3-0.5 uA is printed "for all these devices" and entered
  on all five PD rows (range, uA -> nA). If the auditor prefers one carrier row, the red (final) 15 um variant is the
  natural one.
- 10 um PD: ">0.8 A/W over the entire C-band (up to 1565 nm)" as `gt`, band c_band, `measured`; Fig. 5 bias is not
  stated (Fig. 4 is at 0.5 V), so no bias on those rows. Fig. 5 reading 0.895 A/W at 1550 nm.
- Capacitance 6.7 fF and 9 fF from combined RF testing and circuit-model fitting `measured` (standard fit of own data,
  D76 / D80a); calculated plate-capacitor 0.6 fF `simulated` (D82a). Bias written as -0.5 V (reverse; buf2015 sign
  convention).
- DBR reflectivity "almost 100 % over the C-band" from "both simulation and test results": two rows (`measured` and
  `simulated`, approx 100 %, band c_band); test data not shown. Duty cycle 50 % -> fill_factor 0.5 (same value under
  either duty-cycle definition).
- Platform `soi` for the Ge PDs (Si waveguide stack guiding the light into the evanescently coupled Ge; buf2015
  precedent) and the DBR.

Missing orgs: none (`org_luxtera`, `org_freescale_semiconductor` registered).

## Registry gaps

- Absorbed fraction (single-pass) of a waveguide PD: li2012b simulated ~90 % (15 um) / ~75 % (10 um) at 1550 nm, TE
  (p.4, Fig. 3(b)). Proposed `absorbed_fraction_pct` (photodetector; % of the guided power absorbed in the absorber
  over its length, single pass unless stated; method in condition). Already a D417 candidate.
- Saturable-absorber modulation depth (bonaccorso2010 Fig. 6(b) ~1.3 %): not proposed (no in-scope class; values are
  the authors' earlier work).
