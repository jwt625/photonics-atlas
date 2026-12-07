# lit_481 batch report

Distilled 2026-12-06. Papers: lit:douglas2016, lit:schneider2018, lit:dangel2008, lit:kasahara2008.
Result: 18 component rows, 92 metric rows, 0 attribute rows. `merge_component_staging.py --dry-run`: +18 / +92,
0 errors (the three WARN lines name rows of other merged papers, not this batch).

Page-1 titles match the source rows for all four; none is a correction / erratum. No garbled text layer flagged, but
the dangel2008 text layer drops most math-set numbers (loss bounds, pitches, link-budget terms): every dangel2008 value
was read from fresh page renders (p.2-p.5, p.7). kasahara2008 values were checked against the p.2 page render.
douglas2016 Figs. 3, 4, 8, 9 and Table 1 and schneider2018 Fig. 8 were read from renders. Renders are scratch only.

## lit:douglas2016 (PECVD SiNx:H waveguide loss vs precursors; Sandia)

Components: 4 (`waveguide_platform.straight`, platform `sin`, one per Table 1 deposition recipe, Samples 1-4).
Metric rows: 30.

- Per sample: Table 1 loss at 1.55 um (`measured`, cutback, printed with negative sign, +/- error in notes);
  Fig. 8 value at 1.60 um and (Samples 1-3) the maximum near 1.515-1.52 um (N-H overtone), `extracted_from_figure`
  (+/-0.1 dB/cm; Sample 2 +/-0.3, noisy); geometry 1.2 um width (`derived`, um -> nm), 225 nm SiNx, 3.4 um lower SiO2,
  3 um HDP top oxide (`design_target`).
- Sample 4 also carries the conclusion's "< 2.5 dB/cm across 1.5-1.6 um" (`lt`, `measured`, 1500-1600 nm).
- Refractive index at 633 nm: Sample 1 recipe 2.14 (text, SiH4 sweep endpoint, `measured`) and Sample 2 recipe about
  2.105 (Fig. 4(b) at NH3 = 0, `extracted_from_figure`). Blanket films of the same recipe, not the waveguide wafers.

Not entered:
- Sample 4 Fig. 8 maximum (reads about 2.55 dB/cm near 1.524 um): would sit beside the printed "< 2.5" bound; the
  reading is noted on the bound row instead.
- Fig. 9(d) "material loss" vs width (propagation loss divided by a simulated confinement factor, cladding loss
  assumed zero): not a component propagation loss, and the first width point is plotted at 1.0 um while the modes
  shown are for 1.2 / 2.0 / 3.0 um. Not entered.
- N-H / Si-H bond densities, stress, deposition rate, uniformity, film index of the other sweep points (blanket films,
  no registry parameter or not a waveguide recipe); Fig. 10 linear trend. No rows.
- Samples 3 and 4 refractive index: their recipes (3.5 Torr; N2 5000 sccm) are not points of any plotted sweep.

Fab / facility: fab empty on all rows (all authors at Sandia, but fabrication is stated only in the passive voice and
no org is named). No facility named. No missing orgs.

## lit:schneider2018 (GaP-on-SiO2 photonic devices; IBM Research - Zurich; arXiv v1 of the JLT paper)

Components: 4. Metric rows: 27.

- `fiber_chip_coupler.grating` focusing GC, 764 nm / 80 %: 4.8 dB per coupler (`loopback_half`, `measured`,
  statistic `best`; the paper halves the two-coupler loss itself and prints no total, the lorenzen2026-type case),
  center 1553 nm at 20 deg fiber angle, 3-dB width of the two-coupler Gaussian fit about 41 nm
  (`extracted_from_figure`, +/-3 nm, loopback width), design angle 10 deg, period, fill factor 0.8, 19 lines, 35 um,
  295 nm GaP (XRD, `measured`), 2 um oxide.
- `resonator.ring` r = 12.5 um: loaded Q 17000 (+/-2000, `best`), 1553 nm inferred from the Fig. 8(c) axis
  (about 193.0 THz).
- `resonator.ring` r = 15 um, 240 nm gap: FSR 830 GHz (printed 0.83 THz, `derived`), simulated FSR 6.3 nm (printed
  nm form kept to avoid a THz conversion), simulated n_g 4.00 and n_eff 1.9375 at 1550 nm, geometry.
- `waveguide_platform.straight` 400 nm GaP waveguide: propagation loss <= 10 dB/cm (`author_estimate`,
  `ring_extraction`, C band inferred; calculation not shown).

Not entered:
- Second GC design (728 nm / 85 %): "similar transmission performance", no number; no row.
- SHG at 770 nm and THG near 513 nm (3.7 mW in the device, pump 1539 nm; Fig. 10 power / wavelength dependence):
  no efficiency or output power printed (spectrometer counts only); no frequency_converter row.
- Etch rates, selectivities, XRD rocking width, dislocation density, supplement etch tables: process data.
- Literature indices n_GaP 3.05 / n_SiO2 1.44 (cited ref. 13).

Fab: org_ibm_research_zurich on all 4 rows (all authors at IBM Research - Zurich; first-person process statements
p.2-p.3). Staff thanks (e-beam lithography, bonding, ICP-RIE) set no facility. No missing orgs.

## lit:dangel2008 (polymer-waveguide board-level optical interconnect; IBM Zurich, Varioprint, Intexys, IBM procurement)

Components: 6. Metric rows: 17.

- `waveguide_platform.straight` silsesquioxane 50 x 50 um, 100-cm spiral on FR4, 850 nm: "< 0.05 dB/cm" after
  > 9000 h at 85 C / 85 % RH (`measured`); Fig. 9 start value 0.044 dB/cm and the 1000-9100 h range 0.035-0.041
  dB/cm (`extracted_from_figure`, n = 9); width / thickness / spiral length (`derived` unit conversions).
- `waveguide_platform.other` waveguide array, 35 um channels at 62.5 um pitch: adjacent crosstalk > 30 dB (printed
  "below -30 dB"; 850 nm inferred).
- `waveguide_platform.straight` embedded demonstrator waveguides: 0.04 dB/cm (`author_estimate`, link-budget term).
- `fiber_interface.connector` MT adapter: waveguide-to-fiber 2 dB and fiber-to-waveguide 1 dB (`author_estimate`,
  `per_interface`, budget terms), MT-pin misalignment std about 5 um (`measured`), 12 channels.
- `fiber_interface.other` TX module interface 2 dB and RX module interface 3 dB (`author_estimate`, budget terms).

Not entered:
- "For candidates of three polymer classes ... < 0.05 dB/cm at 850 nm, with the best value below 0.03 dB/cm" (p.3):
  one bound stated for a family (no row per polyurethane / acrylate candidate; not put on the siloxane row); the
  0.03 dB/cm best is not tied to a material (sample identity ambiguous). Both in the spiral row notes.
- Total link loss 9 dB (p.7): a whole card-to-card link, not a component.
- 12.5 Gb/s BER over the 100 cm spiral and 12 x 10 Gb/s link eyes: no data-rate parameter for waveguide /
  fiber_interface; modules not characterized on their own.
- 4 x 12 multilayer array at 250 um pitch, 16 channels/mm density, 50 x 50 cm processing area, tool accuracy
  (< 1 um, 0.1 um thickness resolution): geometry / tool data without a performance metric.
- "Requirement" of < 0.05 dB/cm (p.2-p.3) and the 10 dB budget: targets, not results.

Fab: empty on all 6 rows. The first-person "we manufactured" (p.3) spans four orgs; the only specific attribution is
the first author's biography (p.8: responsible for polymer waveguide fabrication in the IBM Zurich group). The MT
connector was a collaboration with IBM Tokyo Research Laboratory colleagues (acknowledgment). No facility.
Missing orgs (for the org round, not used on rows): "Varioprint AG" (p.1 footnote; p.2 Sec. I-C), "Intexys Photonics"
/ "Intexys Photonics SA" (p.1 footnote; p.2 Sec. I-C), "IBM Integrated Supply Chain Procurement" (p.1 footnote; unit
of IBM). "IBM Research GmbH, Zurich Research Laboratory" maps to existing aliases.

## lit:kasahara2008 (0.6 mW TO switch, Si-silica hybrid; NTT Photonics Laboratories; ECOC 2008, 2 pages)

Components: 4. Metric rows: 18.

- `switch_fabric.other` hybrid MZI switch (platform `other`: silica PLC with Si-wire arms): switching power 0.6 mW
  (TE), extinction about 15 dB (both polarizations), fiber-to-fiber IL about 8.4 dB (ON state; includes 3.8 dB fiber
  coupling and 1.8 dB DC splitting-error excess), PDL about 0.3 dB, rise / fall 3.6 ms (`derived` to us), heater
  500 um, claddings 20 / 8 um.
- `switch_fabric.other` conventional suspended-ridge switch (reference, platform `silica`): 10.3 mW; IL about 5.6 dB
  (`derived`: 8.4 - 2.8).
- `waveguide_platform.transition` Si-wire / silica hybrid arm section: 2.8 dB excess (`derived`, printed as a
  difference of the two switches, `reference_structure`) and about 0.5 dB per joint (`author_estimate`, halved from the
  "roughly estimated" 1 dB for two joints); Si wire about 0.3 x 0.3 um.
- `fiber_chip_coupler.edge` SMF to 2.5 % delta silica facet: 1.9 dB per facet (`author_estimate`, origin not stated).

Not entered: Si-wire propagation "about 2 dB" (no Si length printed, no dB/cm); the 1/18, 1/20, 1/200 comparisons
(the last two against cited / commercial switches). The paper states no wavelength anywhere: all wavelength-conditioned
rows carry `band: unspecified` with a note.

Fab: org_ntt on all 4 rows ("We fabricated two switches", all authors NTT Photonics Laboratories, registry alias
-> org_ntt). No named process ("conventional PLC switch fabrication process" in notes only). No missing orgs.

## Judgment calls (for the auditor)

1. dangel2008 fab left empty despite the first author's biography naming him responsible for polymer waveguide
   fabrication at IBM Zurich; alternative: org_ibm_research_zurich on the waveguide rows (dangel2013 precedent had an
   explicit "performed at IBM" caption, this paper does not).
2. dangel2008 three-polymer-class bound kept off the siloxane spiral row (family value); the silsesquioxane-specific
   85/85 text bound and Fig. 9 points are entered instead.
3. dangel2008 link-budget terms entered as `author_estimate` on per-interface rows (TX module, MT adapter both
   directions, RX module, embedded waveguide 0.04 dB/cm); class `fiber_interface.other` for the module interfaces
   (VCSEL / PD module with MT-ferrule fiber stub butt-coupled to the board waveguides).
4. douglas2016 blanket-film refractive indices assigned to Samples 1 and 2 by identical recipe (the paper says the
   waveguide films were chosen from the sweep films, p.3); delete if recipe identity is not enough.
5. douglas2016 Fig. 8 figure reads (peak near 1.52 um and 1.60 um) added per sample; Sample 4 peak withheld (bound
   row covers it).
6. schneider2018 4.8 dB per coupler `measured` / `loopback_half` (paper prints only the halved value); GC 3-dB width
   is the two-coupler response width.
7. schneider2018 fill factor 0.8 from "duty cycle 80 %" (definition not printed).
8. kasahara2008 hybrid switch platform `other` (silica PLC with Si-wire phase arms); the transition row also `other`
   (no Si-on-silica-PLC enum).
9. kasahara2008 conventional switch IL 5.6 dB computed from two "about" values (`derived`, `approx`).

## Registry gaps

- Data rate over a passive waveguide / board link (dangel2008 12.5 Gb/s over 100 cm spiral, p.3 Fig. 8; 10 Gb/s per
  channel card-to-card, p.7 Fig. 23): `data_rate_gbps` is not allowed on `waveguide_platform` / `fiber_interface`.
  Proposed: allow `data_rate_gbps` on those classes with the test link in condition (measured eye / BER).
- Material loss (propagation loss / confinement factor) for film-loss studies (douglas2016 Fig. 9(d), p.11):
  proposed `material_loss_db_per_cm`, `waveguide_platform`, basis usually `author_estimate` (simulated confinement).
- Pitch on waveguide arrays (dangel2008 62.5 um, p.3): `pitch_um` is not allowed on `waveguide_platform`; kept in
  condition.
