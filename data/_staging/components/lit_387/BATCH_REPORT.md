# lit_387 batch report

Distilled 2026-12-02 under the pic-component-distill skill (contracts v4-v7). Papers: lit:elshaari2020, lit:asano2006,
lit:yamada2005. Totals: 6 components, 35 metric rows. `merge_component_staging.py --dry-run`: +6 components,
+35 metrics, 0 errors (two pre-existing warnings on other batches). Page-1 titles match the source rows for all three
papers; no correction / erratum files.

## lit:elshaari2020 (Hybrid integrated quantum photonic circuits, Nature Photonics 2020; NIST repository author manuscript)

- Components: 0. Metric rows: 0.
- Values not entered: every number in the text is attributed to cited work (rule 3, D259 / D408): >98 % evanescent
  coupling efficiency [41], 16 pair sources [46], 4-fold Purcell reduction [20], emission-rate enhancement > 650 [74],
  50 / 100 Gb/s modulation [80] / [81], waveguide SNSPD > 90 % / < 1 Hz / < 20 ps [35], 100 % flip-chip yield [60],
  12 % frequency-conversion efficiency [10], 120 us spin coherence [28], 72 colour centres [88]. Table 1 is a
  qualitative platform comparison (no values). All figure panels (Figs. 1-5) are reproduced from cited works; Fig. 4(d)
  is a compilation of other works.
- Missing orgs: none (no fab or facility statements).
- Judgment calls: none beyond treating the review as having no own results.

## lit:asano2006 (Analysis of the experimental Q factors (~1 million) of photonic crystal nanocavities, OE 2006)

- Components: 2. Metric rows: 15.
  - `cmp_lit_asano2006_hetero_nanocavity` (resonator.photonic_crystal, soi, air-bridge): 13 rows - linewidth 1.8-2.1 pm
    (Lorentzian FWHM), q_loaded 750,000-880,000 (measured, D80a), q_intrinsic 820,000-950,000 (derived, Qexp = Qloaded
    / sqrt(T), T ~0.85 from the own transmittance spectrum; ashida2018 precedent), q_intrinsic 16,000,000 (simulated
    Qdesign), center wavelength 1582.770 nm (extracted_from_figure, Fig. 2), lattice constants 410-420 nm, slab 250 nm,
    hole diameter 236 nm (derived from radius 118 nm), air-hole wall roughness sigma ~2 nm (SEM), slab roughness 0.1-0.2
    nm (AFM), sidewall angle > 87 deg (derived from tilt < 3 deg), q_absorption 600e6 (free carriers) and ~4e6
    (adsorbed water), both author_estimate.
  - `cmp_lit_asano2006_hetero_nanocavity_set` (population of more than 30 cavities with Qdesign > 15e6): 2 rows -
    maximum Qexp ~1,000,000 (q_intrinsic, best, derived) and Qdesign > 15,000,000 (simulated, gt).
- Values not entered and why:
  - Qimperfect 860,000-1,010,000 (p.4) and theoretical Qimperfect ~900,000 (p.6): no registry parameter.
  - Table 1 radiation-loss Q per imperfection (free-space / TM-like slab modes: wall roughness 8e6 / 24e6, slab roughness
    3.4e9 / 2.0e9, radius variation 3e6, position variation 17e6, wall tilt 3e6 for 3 deg; p.6): no registry parameter.
  - Radius and position variation sigma < 1 nm (below the SEM limit): no registry parameter.
  - Ref. 1 cavity values (Qdesign 2,000,000, Qexp 600,000, Qimperfect 850,000; p.2): the authors' earlier work (D259).
  - 80 pm/K resonance temperature dependence (note 7, ref. 14): cited.
  - Excitation-waveguide transmittance T ~0.85: an input of the Qexp derivation, not a component loss.
- Missing orgs: none. Fab `org_kyoto_university` on the Fig. 1 cavity ("we fabricated a cavity", p.3; all authors at
  Kyoto University, D72). No facility named; acknowledgments are grants only (MEXT, JST CREST).
- Judgment calls (auditor):
  1. Separate population row for the "more than 30 cavities having Qdesign > 15,000,000" (p.4) instead of a `best` row
     on the Fig. 1 cavity: the population may include other designs (Qdesign > 15e6 vs 16e6). Alternative: D159 (value
     only in notes). Fab left empty on that row (passive "were fabricated", D80b).
  2. q_absorption entered per mechanism (B1 free carriers, B2 water) with the mechanism in condition; the registry
     definition says "Q of the absorption loss alone", and the paper prints no combined absorption Q.
  3. Wavelength of the Q / linewidth rows: 1582.77 nm read off the Fig. 2 axis, `wavelength_inferred: true`; the
     simulated Qdesign row carries the same inferred wavelength with a note.
  4. Table 1 numbers the roughness rows A1 = air-hole walls (SEM) and A2 = slab (AFM), the p.4 text list the reverse;
     the quantity / method pairing is consistent, so values are entered by surface (sidewall vs slab) with a note.
  5. Linewidth entered as the 1.8-2.1 pm range (main text, Fig. 2) with the best fit 1.95 pm (note 7) in notes; note 7 is
     the paper's own endnote, not cited work.
- Registry gaps:
  - Scattering / imperfection-limited Q (e.g. `q_scattering`: Q of radiation / scattering loss from fabrication
    imperfections alone, radiation channel and imperfection in condition): Qimperfect 860,000-1,010,000 (p.4),
    ~900,000 theoretical (p.6), Table 1 per-imperfection Q (p.6).

## lit:yamada2005 (Optical directional coupler based on Si-wire waveguides, IEEE PTL 2005)

- Components: 4. Metric rows: 20.
  - `cmp_lit_yamada2005_si_wire_wg` (waveguide_platform.straight, soi_strip): 18.9 dB/cm (derived from 1.89 dB/mm,
    cutback, 1510-1640 nm, E perpendicular to the substrate) + 4 geometry rows (0.3 x 0.3 um core, 1 um BOX, 1.0 um
    SiO2 cladding).
  - `cmp_lit_yamada2005_facet_tapered_fiber` (fiber_chip_coupler.edge): 6.1 dB per facet (cutback, tapered fiber).
  - `cmp_lit_yamada2005_dc_100um` (splitter.directional_coupler): extinction > 20 dB, insertion loss ~15 dB
    fiber-to-fiber around 1550 nm + 5 geometry rows (gap 300 nm, width 300 nm, thickness 300 nm, L 100 um, S-bend
    radius 10 um).
  - `cmp_lit_yamada2005_dc_800um` (wdm.interleaver): 2.5 nm spacing between parallel- and cross-port maxima,
    extinction > 10 dB + 5 geometry rows.
- Values not entered and why:
  - Measured coupling (full-transfer) length ~10 um (E perpendicular) and ~11 um (E parallel) from the 0-10 um DC
    length series (p.2 Sec. III, Fig. 3); S-bend contribution equivalent to L = 2 um; simulated coupling lengths 10.0 um
    (0.3 um gap) and 4.9 um (0.2 um gap, simulation only; p.2 Fig. 2): no registry parameter for a transfer length
    (`coupling_length_um` is the physical length of the coupled section). The short-DC series therefore has no row
    (no other performance value; output powers in uW only).
  - Losses for E parallel to the substrate: "a little higher", no number.
  - 800 um DC insertion loss: only "not greater than" that of the 100 um device (p.3); in notes.
  - 100 um DC port maxima 1549 nm (parallel) / 1569 nm (cross): in notes (center_wavelength_nm not allowed on splitter).
  - Calculated responses (Fig. 4(b)) and the 10 %-narrower-core comparison: no value.
- Missing orgs (fab role, not entered): the abstract says "we fabricated", but the authors are at NEC Corporation
  (Fundamental and Environmental Research Laboratories) / Optoelectronic Industry and Technology Development
  Association (OITDA) and the Nanoelectronics Collaborative Research Center (NCRC), IIS and RCAST, University of Tokyo
  (p.1 affiliation footnote); the fabrication sentences (p.1 Sec. II) are passive and name no org, so fab is empty
  (D72 / D80b: org ambiguous). `org_nec` and `org_the_university_of_tokyo` exist; OITDA is not in the registry
  (affiliation only, header batch scope). No facility named.
- Judgment calls (auditor):
  1. Polarization `tm` for "electric field perpendicular to the substrate" (the paper never says TE / TM); printed
     wording quoted in every note.
  2. Class split of the long DCs: 100 um -> `splitter.directional_coupler` (extinction + IL), 800 um -> `wdm.interleaver`
     (the paper proposes it as a DWDM mux / demux or interleaver, p.3; 2.5 nm port spacing in `channel_spacing_nm`).
     The abstract says demultiplexing was demonstrated "for devices with a long coupled waveguide", so the 100 um device
     could also be `wdm.interleaver`.
  3. Per-facet coupling loss 6.1 dB carries the 1510-1640 nm cutback range with `wavelength_inferred: true` (the
     constancy statement covers only the propagation loss).
  4. Fiber-to-fiber IL "around 1550 nm" entered at 1550 nm, not inferred (D393).
  5. Platform `soi_strip` ("etched down to the SiO2 layer", densmore2009 precedent).
- Registry gaps:
  - Transfer / coupling length as a performance quantity (e.g. `transfer_length_um`: length of coupled section for
    complete power transfer to the cross port, measured from a length series or simulated; classes splitter,
    polarization, mode_converter): ~10 / ~11 um measured, 10.0 / 4.9 um simulated (p.2).
