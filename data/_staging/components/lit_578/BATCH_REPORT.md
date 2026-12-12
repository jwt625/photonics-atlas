# lit_578 batch report

Papers: lit:mukherjee2000, lit:dragone1991, lit:soole1996, lit:hryniewicz2000. verified_on 2026-12-11.
Totals: 12 components, 63 metric rows, 0 attributes. `merge_component_staging.py --dry-run`: 0 errors.
Page-1 title check: all four cached files carry the listed works (dragone1991: see below).

## mukherjee2000 (WDM optical communication networks: progress and challenges, IEEE JSAC 2000)

- 0 components, 0 metric rows.
- Invited review of WDM network architecture, carrier strategies (AT&T, MCI Worldcom) and research trends
  (control, fault management, multicasting, IP over WDM, grooming, optical packet switching). No device of its own;
  the only numbers are generic fiber facts with citations (0.2 dB/km attenuation, about 50 Tb/s bandwidth, p.1,
  refs. [1], [2]; EDFA window 1530-1560 nm, p.5) and carrier traffic / switch-size figures (p.8). Nothing entered
  (values cited; fiber amplifiers out of scope).

## dragone1991 (Integrated optics N x N multiplexer on silicon, IEEE PTL 1991)

- 2 components, 25 metric rows: `awg_7x7_m15` (16 rows), `awg_11x11_m11` (9 rows), class wdm.awg, platform silica.
- Cached file: page 1 starts with the end of the previous letter in the issue (InP electroabsorption modulator:
  conclusion, acknowledgment, refs. [1]-[12]); page 4 carries the start of the next letter (Sakata and Takeuchi,
  AlGaAs/GaAs grating-assisted directional coupler filters). Neither is distilled.
- Values (all TM unless noted, fiber to fiber, central input p = 0):
  - 7x7: IL about 2.3 dB TM and about 2.5 dB TE (p.3, printed as efficiencies of about -2.3 / -2.5 dB); excess loss
    about 1.7 dB after removing about 0.7 dB of fiber coupling and bend losses (`author_estimate`: the 0.7 dB term has
    no stated origin and 2.3 - 0.7 = 1.6, not 1.7); per-output IL from the printed linear efficiencies 0.58 / 0.57 /
    0.44 for |q| = 1 / 2 / 3 -> 2.37 / 2.44 / 3.57 dB (`derived`); IL non-uniformity 1.20 dB (`derived`, 10 log10
    0.58/0.44); crosstalk > 25 dB (sidelobes below -25 dB); channel spacing 3.3 nm (Fig. 3); period (FSR) about 23.1 nm;
    TE-TM peak shift about 6 A = 0.6 nm (`derived`, `pd_wavelength_shift_nm`); N = 7, M = 15; W about 10 um, t about
    6 um (input array, `derived` from um).
  - 11x11: channel spacing 1.5 nm (Fig. 2), period 16.5 nm, N = M = 11, W = W' = 5 um, t = t' = 3 um; IL about 3.1 dB
    and highest sidelobe about -16.3 dB read off Fig. 2 (`extracted_from_figure`; the paper prints no loss or
    crosstalk number for this design).
- Wavelength: no wavelength printed with any value; figure axes span about 1275-1325 nm, so loss / crosstalk rows carry
  1300 nm, O band, `wavelength_inferred: true`.
- Not entered: abstract summary "insertion loss typically lower than 2.5 dB" (same data as the TM / TE rows, quoted in
  notes); projected sidelobes below -32 dB (calculated from grating-arm powers measured on a cleaved device with phase
  errors removed: a hypothetical device, not this one); N = 7 sibling devices with M = 11 and 13 ("similar
  performance", no values; no rows); channel-spacing-to-width ratio factor 1.7; index difference 0.0035 (no
  parameter for an index contrast; in core_material).
- Judgment calls: the |q| = 1..3 efficiencies are entered with polarization empty (the sentence does not say TM; the
  q = 0 value matches the TM figure, noted). Crosstalk for 11x11 read as the absolute sidelobe level, the same measure
  the paper uses for its N = 7 crosstalk claim.
- Fab / facility: empty. Passive "have been fabricated"; all authors at AT&T Bell Laboratories (registry
  `org_bell_labs` via alias "AT&T Bell Laboratories"), but no fabrication statement names an org. No facility.

## soole1996 (Use of MMI couplers to broaden the passband of wavelength-dispersive integrated WDM filters, IEEE PTL 1996)

- 3 components, 10 metric rows: `awg_no_mmi` (2), `awg_mmi_4p5um` (4), `awg_mmi_6p0um` (4); wdm.awg, platform inp,
  InGaAsP core 0.2 um (bandgap wavelength 1.25 um), InP cladding.
- Values: 1-dB passband widths read off Figs. 4, 5(a), 5(b) (`extracted_from_figure`): about 0.2 nm (no MMI), about
  0.55 nm (W_MMI 4.5 um), about 0.7 nm (W_MMI 6.0 um), reading uncertainties 0.03 / 0.1 / 0.1 nm; cross-checked
  against the printed shape ratios (my 1-dB / 20-dB readings give about 18 % and 27 % against the printed about 15 %
  and 25 %). MMI widths 4.5 / 6.0 um (`design_target`), guide widths about 2 / 3 um and core thickness 0.2 um
  (`derived` from um). 1.5 um operating wavelength from the abstract, `wavelength_inferred: true` (figure axes are
  relative wavelength).
- Not entered: the printed passband ratios, about 15 % (-1 dB / -20 dB, no MMI), about 25 % (-1 dB / -20 dB, first
  MMI), about 40 % (-1 dB / -30 dB, second MMI) (p.3, Figs. 4-5): no registry parameter (gap below); design f values
  (0.7 sqrt 2, 0.9 sqrt 2) and X_MMI about 1.4 x_i / 1.8 x_i (design ratios, in notes); theory ratios of the ideal
  double Gaussian (35 % / 50 %, p.2); channel count, spacing and loss are not printed. The paper warns the filters had
  different dispersions, so absolute widths are not comparable across the three rows (in notes).
- Fab / facility: empty. First-person "We fabricated InP arrayed waveguide filters" (p.2), but the authors are at two
  orgs: Bellcore (8 authors) and University of Illinois Urbana-Champaign (CCSM, Beckman Institute; 2 authors), so no
  single own org. Bellcore is not in the registry under that name (`org_telcordia` exists, typed unknown; the
  successor name dates from 1999); not needed here since fab stays empty.

## hryniewicz2000 (Higher order filter response in coupled microring resonators, IEEE PTL 2000)

- 7 components, 28 metric rows, platform gaas (GaAs core 0.5 um, Al0.5Ga0.5As claddings 3 um / 0.3 um, 2 um deep
  CAIBE etch; Al fractions read from the page render):
  - `single_racetrack_filter` (wdm.mrr): drop loss 6 dB (printed -6 dB), R 4.5 um.
  - `single_racetrack_resonator` (resonator.ring, same physical resonator, cross-noted): round-trip loss 0.56 dB from
    the authors' estimate of 12 % per round trip (`author_estimate`, -10 log10(0.88)); `roundtrip_loss_db` is not
    allowed on wdm, hence the second row.
  - `double_racetrack_fig2` (wdm.mrr): TM wide-scan device; FSR about 13.9 nm read off Fig. 2 (peaks near 1522.0,
    1535.7, 1549.4, 1563.6 nm); W 0.52 um, R 4.5 um, straight 10 um, bus gap 0.2 um, ring-ring gap 0.26 um, stack and
    etch depth.
  - `double_racetrack_fig3` (wdm.mrr): drop loss 9.8 dB (printed -9.8 dB; -3.8 dB penalty against the single filter).
  - `double_racetrack_gap260` (wdm.mrr): optimum of the Fig. 4 inter-resonator gap series; 3-dB width about 1.0 nm read
    off Fig. 4.
  - `triple_racetrack_fig5` (wdm.mrr): drop loss 12.8 dB (`derived`: 9.8 dB + printed further -3 dB penalty); 3-dB
    width about 0.70 nm read off Fig. 5.
  - `deep_etched_waveguide` (waveguide_platform.straight): loss < 10 dB/cm (`measured`, method unspecified; printed as
    the loss of fabricated waveguides), widths 0.42-0.62 um, stack.
- Wavelength: 1550 nm `wavelength_inferred: true` on the loss rows (material designed for the 1.55 um band, p.1).
- Not entered: Fig. 4 gap 0.20 um and 0.32 um devices (split / double peaks, no value; no rows, described on the gap
  0.26 um row); Fig. 3 normalized-detuning shapes (no absolute width); "rolloff twice as fast" (qualitative); triple
  filter background level (scattered slab light, not a filter property); tuning estimate "0.1 % index change tunes
  1.5 nm" (calculation, no device actuator); device-family ranges (straight 0-10 um, gaps 0.18-0.32 um) beyond the
  rows above.
- Judgment calls: sample identity of the Fig. 2, Fig. 3 and Fig. 4 double filters is not stated; kept as three rows
  (the Fig. 4 resonance near 1561.5 nm does not match the Fig. 2 peaks), each note says so. Drop-loss rows use method
  `reference_structure` (drop on resonance referenced to the through port off resonance, as the paper defines it).
- Fab / facility: fab `org_laboratory_for_physical_sciences` on all 7 rows, borderline: the fabrication text is
  passive, but the acknowledgment places the electron-beam lithography on the system at the Laboratory for Physical
  Sciences, University of Maryland (p.3, thanks to an Army Research Laboratory staff member for assistance and
  access); all authors are at LPS and the UMD ECE department. Coordinator may prefer fab empty if the acknowledgment
  is read as staff thanks only. No facility entered.

## Registry gaps

1. Passband shape factor (ratio of the -1 dB width to the -20 dB or -30 dB width, %): soole1996 about 15 % (-1/-20 dB,
   no MMI, p.3 Fig. 4), about 25 % (-1/-20 dB, W_MMI 4.5 um, p.3 Fig. 5(a)), about 40 % (-1/-30 dB, W_MMI 6.0 um,
   p.3 Fig. 5(b)). Proposed `passband_shape_factor_pct` for wdm: "-1 dB (or stated) passband width divided by the
   -20 / -30 dB width as printed, levels in condition".
2. `roundtrip_loss_db` on wdm (ring filters): hryniewicz2000 12 % per round trip (p.2); handled here with a
   resonator.ring row for the same resonator.

## Missing orgs

- None needed for fab / facility in this batch. For the header / org rounds: "Bellcore" (soole1996 p.1 footnote) has no
  registry name match (only `org_telcordia`); "Army Research Laboratory" (hryniewicz2000 p.3, staff thanks only, no
  role).
