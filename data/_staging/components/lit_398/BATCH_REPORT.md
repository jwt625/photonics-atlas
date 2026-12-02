# lit_398 batch report

Distilled 2026-12-02. Papers: lit:horikawa2018, lit:augustin2017, lit:adar1993, lit:chen2011a. Page-1 titles match the
source rows. All four text layers are clean enough; figure values and Table I of augustin2017 / adar1993 were read on
the page renders. Totals: 30 components, 112 metric rows. `merge_component_staging.py --dry-run`: errors 0 (the two
WARN lines belong to merged batches guo2024a / ni2025b). Builder script (scratchpad only): `lit_398/build.py`.

## lit:chen2011a (5 components / 19 metrics)

40-channel Si3N4 AWG receiver with Ge-on-Si waveguide PDs (Alcatel-Lucent Bell Labs, PTL 2011).

- `sin_awg_40ch` (wdm.awg, sin): 40 ch, order 15, 154 arms (design); 200 GHz design spacing (author_estimate); fitted 198
  GHz / ~1.6 nm; channel centres 1503.9-1564.5 nm (range, n 40); 1-dB width 1.03 nm / 128 GHz (mean, n 40); adjacent
  crosstalk outer ~20 dB, inner ~10-17 dB (Fig. 2(e) wording); AWG diffraction loss 3 dB (budget term, author_estimate).
- `ge_wgpd` (photodetector.ge_waveguide, soi): fiber-referred responsivity 0.15-0.22 A/W (range, n 40, includes the
  whole receiver path); dark current ~60 nA at 1 V (bias -1, reverse implied); 3-dB bandwidth < 20 GHz with 25 ohm
  (author_estimate, "we estimated"); 40 Gb/s eye with packaged SiGe TIA (channel 40, 1564.5 nm, 5 V bias).
- `cantilever_ssc` (fiber_chip_coupler.edge, sin) ~1 dB per_coupler; `sin_si_transition` (waveguide_platform.transition,
  si_sin_multilayer) 0.5 dB; `routing_wg` (waveguide_platform.other) 2-3 dB device_total over ~1.0-1.5 cm. All budget
  terms author_estimate / loss_breakdown (D428 / D544, doerr2014a precedent D702).
- Not entered: "background noise less than 25 dB" (reference level and type unclear); 7.6-9.3 dB total path loss
  (computed against an ideal detector, no component scope); 1.0-1.5 dB "detector responsivity loss" (no parameter);
  "> 30 GHz" bandwidth of devices from a previous batch (other devices); dB(A/W) restatement of responsivity.
- Fab / facility: none. Only "monolithically integrated on a 200-mm-diameter wafer using CMOS compatible processes"
  (p.2); no org named (D80b / D433). process_name empty (generic wording).

## lit:adar1993 (6 components / 47 metrics)

Low-order broadband silica-on-Si array multiplexers (AT&T Bell Labs, JLT 1993).

- Three wdm.awg rows (platform silica), one per order: m = 3 (1.31 / 1.53 um), m = 8 (1.47 / 1.55 um), m = 1 (1.03 /
  1.55 um). m = 3: fiber-to-fiber IL 2.15 dB at 1.31 and 1.7 dB at 1.53 um (measured); crosstalk ~35 dB (one row for
  both channels, rule 7); 1-dB / 3-dB widths 54 / 93 nm (1.53) and 46 / 78 nm (1.31); array-coupler pair 0.8 dB
  (excess_loss_db de_embedded, author_estimate because the remainder subtracts the cited 0.15 dB propagation term);
  simulated 0.5 dB coupler pair and ~45 dB crosstalk; design geometry (n = 8, r = 600 um as fpr_length_um, a = 9 um
  pitch, W = 15 um port width, 6.5 x 3 um core, 15 um base oxide, 7 um top cladding, R_min 15 mm, length ~25 mm).
  m = 8: widths 20.6 / 35 and 20 / 33 nm, crosstalk 20-25 dB, PDL <= 0.2 dB (accuracy-limited bound), peak IL ~3.7 /
  ~3.3 dB read off Fig. 8 (extracted_from_figure, +/- 0.5 dB). m = 1: IL 3.0 dB (1.03) / 2.5 dB (1.55), crosstalk > 27
  dB (1.55) and ~25 dB (1.03).
- `butt_coupling` (fiber_chip_coupler.edge): Table I 0.45 dB for both facets halved to 0.225 dB loopback_half,
  author_estimate (rests on the cited 0.15 dB propagation estimate).
- `straight_ref_5p5cm` (test structure): ~0.6 dB fiber-to-fiber for 5.5 cm (measured). `bend_ref` (test structure):
  0.3 dB bend + bend-to-straight loss of the top-array-waveguide shape, per_component, reference_structure.
- Not entered: 0.15 dB propagation loss ("based on previous results [10]", rule 3); 60 dB vs 20 dB idealized-array
  crosstalk of Fig. 3 (generic model comparison); length increment s (no number printed); m = 8 / m = 1 core
  dimensions (only the 3-4 um / 4.5-6.5 um ranges of the run, recorded in core_material).
- Fab: `org_bell_labs` ("We fabricated the array multiplexers using our phosphorus doped glass waveguides", p.5; all
  authors AT&T Bell Laboratories, registry alias). No facility.

## lit:horikawa2018 (1 component / 7 metrics)

Invited review of the PETRA 300-mm Si photonics platform (JSTQE 2018). Almost every device figure and value is credited
to the authors' earlier papers and is removed under D259 / D259a: wire waveguides 0.40 / 1.28 dB/cm and Fig. 7 ([99]);
AWG 1.2 dB IL / 16 dB ER, Fig. 8 ([49]); 5th-order CROW 0.4 dB excess loss, > 40 dB rejection, ~2 nm flat band, Fig. 9
([43], already merged as lit:jeong2013) and its 0.67 nm wafer std ([72]); DMZI crosstalk / 0.5-dB widths, Fig. 10 ([53]);
polarization-rotator Bragg grating, Fig. 11 ([60]); width / SOI-thickness statistics ([72]); probing-system alignment
([81], setup); Fig. 13 group index vs resonance ([73]); O-band grating coupler -2.99 +/- 0.07 dB, 1302.3 +/- 1.9 nm,
31.1 +/- 0.8 nm 1-dB width over 64 GCs and Fig. 16 geometry (Fig. 16 / 17 captions credit [76]).

- Kept: `ring_teg_r6` (resonator.ring, soi, test structure): resonant-wavelength std 0.2 nm chip-scale (n 10) and 1.0 nm
  wafer-scale (n 64) from the Fig. 12 labels; FSR ~15 nm read off Fig. 12(a); R = 6 um, 200 nm gap, 2 um BOX and
  over-cladding (design).
- Fab `org_photonics_electronics_technology_research_association` ("waveguide devices fabricated using a PETRA's 300-mm
  silicon photonics platform", p.2); process_name "PETRA 300-mm silicon photonics platform (40-nm CMOS technology, ArF
  immersion lithography)". NEDO acknowledgement is a program, not a facility.
- Not entered: Table II and Figs. 14-15 extracted vs measured width / height deviations (sigma_H 0.28 / 0.24 nm, sigma_W
  1.45 / 1.30 nm; process statistics, no component parameter); Fig. 12 caption waveguide "height 480 nm and width 200 nm"
  (conflicts with the 220 nm SOI and the 200 nm gap; likely a caption swap, not entered).

## lit:augustin2017 (18 components / 39 metrics)

Invited paper on the SMART Photonics InP generic foundry platform (JSTQE 2018).

- Table I building blocks (11 rows, fab `org_smart_photonics`, process_name "SMART Photonics generic InP integration
  platform (MPW building blocks, PDK)", author_estimate + statistic typical, 1550 nm inferred): shallow wg 2 dB/cm,
  deep wg 3 dB/cm, deep bend 0.1 dB/90 deg, crossing 0.2 dB (+ back reflection ~50 dB), mode filter 0.15 dB
  (mode_converter.other, alboresmejia2010 precedent), shallow-deep transition 0.1 dB (+ back reflection > 40 dB), SOA
  26 dB/mm entered as 260 dB/cm (D256a keeps author_estimate), PIN PD (photodetector.other, D152) 0.85 A/W TE, PDL < 0.3
  dB (Receiver / Sensor option), bandwidth > 20 GHz (SI substrate options), DBR kappa 50 cm-1, 1x2 and 2x2 MMI split
  50 % and 1 dB excess loss.
- ArF lithography rows (fab empty, see judgment calls): deep wg 2.5 dB/cm "as low as" (TE, Fabry-Perot, widths 1.3-1.7
  um) and the i-line comparison ~3.95 dB/cm mean read off Fig. 6; high-resolution AWG ~0.5 dB IL vs reference
  waveguides, crosstalk > 25 dB, spacing ~1.57 nm read off Fig. 8, 100 nm FPR-output gap (mask); DBR series row (5
  periods 236.3-240.1 nm design, lengths 200-600 um, duty cycle ~0.5, mean Bragg wavelengths 1545.9-1567.1 nm read off
  Fig. 10(b)) and three length rows with peak reflectivity ~45 / 60 / 90 % (L = 200 / 400 / 600 um, Fig. 10(a)).
- Not entered: EO phase modulator (9 / > 20 GHz), MZI Vpi 7.5 V / 4 dB IL / > 30 dB ER, EAM (also cited [28]), QCSE Vpi
  (EO atlas, rule 2); PIN PD dark current < 20 nA (bias not printed; required condition); butt joint ~0.1 dB / < -40 dB
  (sentence cites [6]); 1x2 MMI reflection -34 dB ([8], [9]); process statistics (120 nm spaces 3-sigma 10 nm, CD
  3-sigma < 20 nm vs 150 nm, TTV 1.4 / < 1.5 um); Sec. III-B examples removed under D259 / D259a: widely tunable
  AMZI laser (363 kHz, 74.3 nm, 48 fm; "has been presented [15]", Photon. J. 2015), 2.5 GHz ring mode-locked laser
  (3 nm comb, 6.13 kHz beat; [16] Opt. Lett. 2015, [17]), 6 x 30 Gb/s WDM transmitter (22 nm tuning, SMSR > 30 dB,
  BER; [18], [19]); Fig. 21 simulations (design-flow demo); MPW statistics (not component data).

## Judgment calls for the audit

1. horikawa2018 ring Fig. 12 kept under D408 although Sec. V-A opens "we describe ... [73], [79]" (authors' 2017
   conference papers); value sentence and Fig. 12 caption carry no citation. Strict D259a would delete it (then
   horikawa2018 = 0 rows).
2. augustin2017 DBR rows kept under D408 although the subsection opens "for the first time [11]" (co-author symposium
   paper); Sec. III-B laser / transmitter examples removed because each paragraph assigns the device to an earlier
   journal or conference paper ("has been presented [15]", "has been realized ... [16]", "[18]").
3. augustin2017 ArF / i-line rows: fab left empty ("we have fabricated" spans SMART Photonics, TU/e IPI, VPI, PhoeniX;
   scanner site not stated). The abstract frames the ArF work as a SMART Photonics platform development; the auditor
   may prefer `org_smart_photonics`.
4. augustin2017 Table I values: author_estimate / typical (velha2016 D544 precedent), not specification. Back-reflection
   rows (crossing ~50 dB, transitions > 40 dB) are borderline D80i (neighbouring sentence cites [6], [7]).
5. augustin2017 AWG: text values (~0.5 dB IL, < -25 dB crosstalk) conflict with Fig. 8 (peaks 0-2.3 dB below the
   reference, sidelobes ~20 dB down); entered as printed with the conflict in component notes (D417).
6. augustin2017 PIN PD: one building-block row; process-option dependence (Receiver / Sensor / Transmitter, SI
   substrate) recorded in each metric condition rather than split into option rows (D159 for the unattached 0.85 A/W).
7. adar1993: array-coupler 0.8 dB as excess_loss_db scope de_embedded on the AWG row; butt-coupling 0.45 dB halved to
   0.225 dB loopback_half; Fig. 8 peak IL readings added (no text value).
8. chen2011a: bias sign -1 / -5 V (reverse implied, "1 V bias", "5-V detector bias"); 40 Gb/s eye is the receiver with
   TIA (condition says so).

## Missing orgs

None. Registry hits: `org_bell_labs` (alias "AT&T Bell Laboratories"), `org_photonics_electronics_technology_research_association`
(alias PETRA), `org_smart_photonics`. If the auditor sets fab on the augustin2017 ArF rows, `org_smart_photonics` and
`org_institute_for_photonic_integration` already exist.

## Registry gaps

- reflector `wavelength_spread_nm`: augustin2017 p.5, standard deviation of the Bragg wavelength from the linear
  period fit "smaller than 0.5 nm" over 40 samples on a wafer (std, lt 0.5). Proposed: allow `wavelength_spread_nm` for
  reflector (spread of the Bragg / stopband centre across devices, statistic in column).
- Not proposed (process statistics, not component metrics): horikawa2018 Table II sigma_W / sigma_H extracted vs
  measured; augustin2017 CD 3-sigma and TTV.
