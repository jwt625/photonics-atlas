# lit_581 batch report

Papers: lit:vaidya2020, lit:dellmann2007. verified_on 2026-12-12. Dry run
(`merge_component_staging.py data/_staging/components/lit_581 --dry-run`): +8 components, +23 metrics, +0 attributes,
0 errors (the 5 warnings are on rows of other batches).

The page-1 titles match both source rows; neither file is a correction or another paper. vaidya2020 is the arXiv v4
preprint of the Science Advances paper (journal version not read; locators are preprint pages). Its
`garbled_text_layer` flag covers pages 24-25 (reference list) only; the values used come from clean passages on
pp.4-22 and pp.27-36 and from the p.5 render (Fig. 1(d)). The dellmann2007 text layer splits words one per line in places;
values were checked against the page renders (p.2 Fig. 3, p.5 text).

## lit:vaidya2020 (4 components, 14 metric rows)

Xanadu / ORNL / NIST: SFWM squeezed light from Si3N4 microrings. Fab `org_ligentec` on all four rows: "Fabrication
was carried out by a commercial foundry (Ligentec SA)" (p.4). No process name and no facility statement.

- `cmp_lit_vaidya2020_ring_r120_quad` (resonator.ring, quadrature-squeezing device): loaded Q ~2e5 at the
  1548.7-1551.7 nm pump / signal / idler resonances, TE (measured, p.21); FSR ~190 GHz (measured, p.21 / p.9); three
  dip depths 7.6 / 7.1 / 5.2 dB from Fig. 1(d) (extracted_from_figure, +/-0.3 dB); R 120 um, width 1000 nm,
  thickness 800 nm (design_target).
- `cmp_lit_vaidya2020_ring_r200_pnr` (resonator.ring, photon-number device): loaded Q ~8e5 at 1551.4-1557.0 nm
  (measured, p.13 / p.22); R 200 um, width 1650 nm, thickness 800 nm (design_target).
- `cmp_lit_vaidya2020_edge_coupler_uhna7` (fiber_chip_coupler.edge): ~1.5 dB output coupling loss to UHNA7 fiber,
  per_facet, measured (direct statement of the device's own value, no arithmetic shown; D167), C band inferred.
- `cmp_lit_vaidya2020_sin_wire` (waveguide_platform.straight): nonlinear parameter ~1 /W/m, author_estimate (platform
  statement, origin not stated), C band inferred.

Not entered:
- Ring 2 FSR: printed "approximately 175 GHz" (p.22, Materials and methods) and "The 117 GHz free spectral range"
  (p.36, Supp. S2) for the same photon-number experiment. The paper gives no way to pick one, so neither is entered
  and the conflict is in the component notes.
- Escape efficiency ~75 % (ring 1, p.10 / p.21) and ~80 % (ring 2, p.13 / p.22): no resonator parameter (registry
  gap below). Arrazola2021 handled its 75 % the same way.
- Quantum-source metrics (no parameter, D250): 1.0(1) dB quadrature squeezing at a 20 MHz sideband, ~4 dB inferred
  on chip, squeezing up to the 1 GHz detector limit (Fig. 2-3); 1.5(3) dB photon-number-difference squeezing, noise
  reduction factor 0.704(5), ~7 dB inferred on chip (Fig. 4, p.15); g(2) 1.95(1) / 1.87(1) (p.19); ten-photon
  coincidences 9.6(3) x 10^2 /s (p.15). These are listed in the ring notes.
- Off-chip parts are setup equipment (rule 13): pump-cleanup 100 GHz DWDM filters (> 80 dB rejection, typical
  0.5 dB IL, a vendor part, p.34-35), post-chip WDM stack (> 120 dB pump extinction, < 2 dB loss, p.14; path loss
  ~1 dB, p.36), 1540-1560 nm bandpass filter, NIST TES detectors, balanced receiver, modulators and EDFAs.
- 0.5 dB outcoupling goal and the 5 dB / 10 dB squeezing bounds (p.19-20): projections. "Over 10 dB ... with under
  100 mW" (p.20) cites ref. (15) (rule 3).
- Microheaters: present on both rings, no values printed.

Judgment calls:
- Width vs thickness: the paper prints "800 nm x 1000 nm" and "800 nm x 1650 nm" without labels; p.13 calls the
  1650 nm one the "wider cross-section", so the differing dimension is the width and 800 nm the thickness. This is
  noted on the geometry rows.
- Fig. 1(d) is captioned "representative". Its resonances (1548.7 / 1550.2 / 1551.7 nm, ~1.5 nm spacing) match the
  quadrature device's stated pump / signal / idler wavelengths and 190 GHz FSR, so the dips go on ring 1. If the
  auditor reads "representative" as making the sample identity ambiguous, drop m3-m5 (D159).
- Ring 1 Q is unqualified at p.21, but the paper uses it as the loaded Q (p.8 model, p.13 comparison), so it is
  entered as `q_loaded` with a note.
- One edge-coupler row: "in our case" covers both experiments, and the paper does not separate the chips' couplers.
- The gamma ~1 /W/m is a platform-level sentence ("This platform was selected for ..."). It goes on its own
  `waveguide_platform.straight` row and is not copied onto either ring, because it is not tied to a cross-section.
  Dropping the row would also be defensible.

Missing orgs: none (LIGENTEC is `org_ligentec`). Registry gaps: `escape_efficiency_pct` on resonator (fraction of
the cavity loss rate into the bus, kappa_ext / kappa_total; skipped 75 % ring 1 p.21, 80 % ring 2 p.22); quantum-source
metrics (squeezing_db, g2_unheralded, noise_reduction_factor) stay deferred under D250.

## lit:dellmann2007 (4 components, 9 metric rows)

IBM Research - Zurich / IBM Italy / Intexys Photonics / Varioprint, ECTC 2007: 12 x 10 Gb/s card-to-card link
over polyurethane-acrylate waveguides embedded in FR4 PCBs, with passively aligned MT adapters and butt-coupled
VCSEL / PD modules. This is the conference counterpart of lit:dangel2008 (same link, same 9 dB breakdown). The rows
follow the merged dangel2008 structure and bases, and each component note carries a cross-note to that paper (D438).

- `cmp_lit_dellmann2007_demo_embedded_wg` (waveguide_platform.straight): 0.04 dB/cm link-budget term
  (author_estimate, loss_breakdown, 850 nm inferred).
- `cmp_lit_dellmann2007_mt_adapter` (fiber_interface.connector): waveguide-to-fiber 2 dB and fiber-to-waveguide
  1 dB per_interface (author_estimate, loss_breakdown); MT-pin misalignment ~5 um std (measured, p.3); 12 channels.
- `cmp_lit_dellmann2007_tx_module_interface` (fiber_interface.other): transmitter-to-waveguide 2 dB per_interface
  (includes VCSEL-to-fiber coupling inside the module); 12 channels.
- `cmp_lit_dellmann2007_rx_module_interface` (fiber_interface.other): waveguide-to-receiver 3 dB per_interface;
  12 channels.

Not entered:
- "Typical attenuations of our waveguides were between 0.03 and 0.05 dB/cm at a wavelength of 850 nm [4]" (p.2):
  the sentence cites the authors' earlier LEOS 2004 paper (rule 3 / D259). "< 0.05 dB/cm" on p.1 is a requirement
  and the conclusions restate it.
- Waveguide cross-sections 50 x 50 / 35 x 35 um, pitches 250 / 100 um, up to four layers (p.1, Fig. 3): these are not
  tied to the demonstrator and carry no performance metric of their own. They are in the waveguide row's notes.
- RF transmission line: simulated ~1.5 dB loss and -25 dB reflection up to 10 GHz (p.4, Fig. 15). This is electrical,
  not a photonic component.
- 10 Gb/s open eyes on all 12 links (Fig. 19): a link-level result. `data_rate_gbps` is not allowed on fiber_interface,
  and the VCSELs / PDs are undescribed module parts (dangel2008 precedent: not entered).
- 15 um indium bumps, 125 um fiber holes, 50 x 50 cm board size: process / geometry facts with no metric. They are in
  the notes where relevant.

Judgment calls: the link-budget terms are `author_estimate` + `loss_breakdown`, as in the audited dangel2008 rows
("preliminary coupling loss measurements" without saying how each interface was isolated). Fab is empty on all rows
(passive "have been fabricated", authors at four orgs; "developed in collaboration with Intexys Photonics" is not a
fabrication statement). No facility.

Missing orgs: none needed (no fab / facility statement). Printed author orgs Intexys Photonics, Varioprint AG and
IBM Italy are affiliations only (header batches). Registry gaps: none.
