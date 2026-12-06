# lit_459 batch report

Papers: lit:parra2024, lit:kachris2012, lit:wan2020a, lit:alasaarela2011. Verified 2026-12-05.
Totals: 15 components, 136 metric rows, 0 attribute rows. `merge_component_staging.py lit_459 --dry-run`: 0 errors
(the 3 warnings are pre-existing rows of other batches).

Page-1 title check: parra2024, kachris2012, alasaarela2011 match their source rows. wan2020a is the arXiv v1 preprint
("Large-scale integration of near-indistinguishable artificial atoms in hybrid photonic circuits") of the listed
Nature paper; main text only, no Supplementary Information in this copy.

## lit:parra2024 (Advanced Photonics Nexus review, silicon thermo-optic phase shifters): 0 components / 0 metrics

- Review. Every device value (Tables 1-5, Secs. 3-5) is credited to cited works, including the authors' own earlier
  papers (refs. 20 and 105, J. Parra et al.); not entered (cited values, and values the authors restate from their
  own earlier work).
- The authors' own content is illustrative COMSOL heat simulations of generic phase shifters (Figs. 1(c), 2(c), 3(c),
  4(b): 500 nm x 220 nm Si waveguide, 2 um x 100 nm Ti or ITO heater, 1 um or 100 nm gap). The temperature maps and
  the Fig. 1(d) pre-emphasis response carry only Hot / Cold and arbitrary-unit axes: no performance value, so no
  design row (geometry-only items are not rows). The FOM column (P_pi x switching time) is arithmetic on cited values.

## lit:kachris2012 (IEEE Communications Surveys & Tutorials, data-center optical interconnects): 0 / 0

- Survey of network architectures; all component and system figures are cited. The paper's own analysis (Sec. VI,
  p.13-14, Fig. 15) is a CAPEX / OPEX return-on-investment model for a 1536-server data center with assumed relative
  costs and electricity price: system-level, no photonic component. Nothing entered.

## lit:wan2020a (diamond quantum micro-chiplets in AlN-on-sapphire PIC): 1 component / 8 metrics

- `cmp_lit_wan2020a_qmc_aln_taper` (chip_chip_coupler.evanescent, platform `other`): simulated coupling efficiency
  97 % at 602 nm and 98 % at 737 nm (per_interface), transverse placement error 0.038 um from the printed
  (38 +/- 16) nm (derived, nm -> um, statistic single), simulated 0.46 dB excess loss for that offset
  (misalignment_excess_loss_db, wavelength not stated), diamond 340 x 200 nm and AlN 800 x 200 nm waveguide
  dimensions (design_target). All p.3.
- Not entered: transfer success rate 90 % (p.3; no parameter, see registry gaps); 3 um channel pitch labelled in
  Fig. 2(g) (`pitch_um` not allowed for chip_chip_coupler); emitter results (GeV / SiV linewidths 54 / 146 MHz, g2,
  resonance fluorescence 18 dB above background, coherent extinction 38 %, cooperativity 0.27, beta >= 0.55,
  inhomogeneous distributions 85 / 30 / 88 GHz, p.4-6) and the strain tuning of emitter transitions by the
  capacitive actuator (up to 100 GHz, 24.5 V crossing, p.6): no atlas class for solid-state quantum emitters or
  emitter tuning; AlN waveguide loss and fiber interface coupling are not reported (AlN platform credited to ref. 16);
  QMC defect-free yield 40 % (emitter yield, p.2); diamond photonic-crystal Q > 1e4 (p.7, from refs. 25, 26).
- Fab: `org_mit` (first-person "We fabricated the QMCs" p.2 and "We fabricated this PIC" p.3; 11 of 12 authors at
  MIT, the Sandia author supplied the ion implantation).
- Facility: the focused-ion-beam implantation "was performed at the Center for Integrated Nanotechnologies"
  (`org_center_for_integrated_nanotechnologies`, p.7) is not entered on the coupler row (judgment call 3).

## lit:alasaarela2011 (Si strip and slot waveguides with ALD TiO2 cover): 14 components / 128 metrics

- `..._gc`: grating coupler insertion loss 5.5 dB per coupler (printed "2 x 5.5 dB"), cutback on uncoated chips of
  the same run, 1550 nm TE (p.5); Si 220 nm, BOX 2 um.
- Strips (waveguide_platform.straight, soi_strip): 230 nm (bare > 50 dB/cm measured; 50 nm TiO2 5.7 dB/cm), 320 nm
  (bare 11 dB/cm), 450 nm (50 nm TiO2 2 dB/cm, best); calculated neff about 1.65 / 1.65 / 2.45; width, Si thickness,
  BOX.
- Slots (waveguide_platform.straight, soi_slot): the ten guides whose losses the text prints (nos. 2, 5, 7, 10, 12,
  15, 17, 20, 22, 25; p.8): bare and 50 nm TiO2 loss per guide, Table 1 neff for 20 / 30 / 50 nm covers (simulated,
  FMM), designed and estimated actual rail / slot widths, Si thickness, BOX.
- Fab `org_epixfab` ("fabricated on SOI wafers using the ePIXfab shuttle service", p.4), process_name "ePIXfab
  shuttle service". The ALD coating is the authors' own post-processing ("we used an ALD process", p.3-4) but the
  authors are at Aalto, KIT and Eastern Finland and the ALD site is not stated, so no authors' org is added. No
  facility named.
- Not entered:
  - Slot guide 25 with 50 nm TiO2: the p.8 list gives 7 dB/cm but Fig. 4(c) shows about 9-10 dB/cm at its
    t = 50 nm neff (1.724) and the text puts the 7 dB/cm minimum at guide 20 (source conflict; both readings in the
    component notes).
  - Averages over the five-guide sets (71 +8/-6, 9 +1/-2, 84 +/- 7, 13.5 +/- 1.5 dB/cm, p.8): means over different
    designs, kept in component notes only.
  - Figure-only data: all other Fig. 3 strip points and Fig. 4 / Fig. 5 slot points (15 further slot designs, the
    20 / 30 nm cover losses of the ten entered guides, loss versus remaining air-slot width).
  - Table 1 guides with no printed loss (nos. 1, 3, 4, 6, 8, 9, 11, 13, 14, 16, 18, 19, 21, 23, 24): geometry and
    neff only, no rows. The Fig. 2 SEM (designed 260 / 140 nm, measured rails 214 nm and slot 191 nm, 30 nm TiO2,
    p.5) belongs to guide 23: geometry only, not entered.
  - Fig. 1 ALD smoothing simulation (assumed 5 nm RMS initial roughness, 15 nm correlation length): a model
    surface, no component. TiO2 index 2.27 at 1.55 um is from the authors' earlier work (ref. 6).

## Judgment calls for the auditor

1. alasaarela2011 basis: bare strip losses `measured` (grating-coupler loss from a cutback on uncoated chips of the
   same run); every TiO2-coated loss `author_estimate`, because the coupler loss was "estimated to be the same" after
   coating (assumed input); every slot loss `author_estimate`, because the 1.9 mm strip-feed loss deducted (p.5) is
   of unstated value. This makes the abstract values 2 and 7 dB/cm `author_estimate`. Alternative: `measured`
   throughout (the paper calls them measured losses), uncertainties in notes.
2. alasaarela2011 slot guide 20 coated value: 7 dB/cm entered from the text (named by neff 1.69, wr 207 nm,
   ws 230 nm, repeated in the abstract and conclusions, lowest t = 50 nm point of Fig. 4(a)) against 8 dB/cm in the
   p.8 per-guide list; guide 25 coated left out (list 7, figure about 9-10). The p.8 list order of the first set
   appears inconsistent with Fig. 4 for guides 15 / 20 / 25; the bare-guide list of that set cannot be checked
   against a figure and was entered as printed.
3. wan2020a facility: CINT (implantation of the colour centres) not entered on the coupler row because the
   implantation makes the emitters, not the coupler; enter it if facility statements apply paper-wide.
4. alasaarela2011 strip widths `author_estimate` (the paper estimates actual widths from SEM but not for every
   guide); coating thickness kept as a metric condition on one row per waveguide design (pre- and post-coating values
   of the same design), not as separate components.
5. wan2020a placement error: entered as one value (statistic single) with the +/- 16 nm in notes, since the paper
   does not say whether it is a channel spread or an uncertainty; stacking (diamond over AlN) taken from Fig. 2(g)
   for the width_nm / lower_width_nm roles.

## Missing orgs

- "Shared Experimental Facilities supported in part by the MRSEC Program of the National Science Foundation under
  award number DMR-1419807" (lit:wan2020a p.7 Acknowledgements, "made use of"): facility role; the printed name does
  not name the host institution, not in `organizations.csv` / `org_aliases.csv` under this name (registry has
  `org_materials_research_laboratory_at_mit`; mapping is the org round's call). Not entered.

## Registry gaps

- Assembly / transfer yield: wan2020a micro-chiplet transfer success rate 90 % (p.3). Proposed
  `assembly_yield_pct` (chip_chip_coupler, laser, fiber_interface, micro_optics): percentage of placement / transfer
  attempts that produced an assembled part; population size in n_samples.
- `pitch_um` for chip_chip_coupler: wan2020a 3 um channel pitch of the 8-channel diamond-AlN interface (Fig. 2(g)
  label).
