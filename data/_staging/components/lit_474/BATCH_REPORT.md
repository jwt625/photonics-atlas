# lit_474 batch report

Distilled 2026-12-06. Paper: lit:kovach2020 ("Emerging material systems for integrated optical Kerr frequency combs",
Advances in Optics and Photonics 2020, arXiv 2001.00650 v1, 84 pages). Result: 0 component rows, 0 metric rows
(header-only CSVs). Page-1 title matches the source row; the cached file is the paper itself, not a correction /
erratum. Garbled text layer only on p.2 (table of contents, no values).

## lit:kovach2020 (review)

Components: 0. Metric rows: 0.

Method: read the abstract, table of contents and every figure / table caption; scanned all first-person passages
("we", "our", "this work", "here") for own measurements or simulations; checked each figure caption for a reprint
credit; viewed the page renders of Fig. 5 (p.8), Table 1 (p.33) and Table 2 (p.46).

The paper is a review (abstract: "This paper reviews the latest achievements ..."). It reports no own fabricated or
measured device. Values not entered and why:

- Every device result in Sec. 4 (metal fluorides, silica, doped silica, SiOxNy, Si3N4, diamond, Si, LN, AlN, GaP,
  AlGaAs, hybrid / coated cavities incl. the Zr-doped silica toroid of Fig. 32, packaging Sec. 5.2) is attributed to
  cited references; the captions of Figs. 1, 4, 6 and 19-34 carry "Reprinted" / "Adapted" / "courtesy" credits
  (26 credit lines in all); Figs. 2, 3, 7 are schematics without values. Rule 3. The Fig. 32 hybrid cavity is the senior author's own earlier work
  ("Adapted from [269]"): D259 / D408.
- Table 1 (p.33) and Table 2 (p.46): diameter, cross-section, indices, Q and n2 per material are literature values
  with a reference per row (footnote: "All values and geometries are based on literature values"). Rule 3.
- Table 1 / Table 2 Pcirc column: computed by the authors (critical coupling, 1550 nm, 1 mW input, Eq. 2) from the
  cited Q and geometry of each row: a value computed from cited inputs, rule 3. Circulating power is also not a
  registry parameter.
- Fig. 5 (p.8): the authors' own FEM / Eq. 2 parametric sweep of circulating power vs neff (1.4-2.0) and toroid major
  diameter (to 1000 um) for an assumed Q of 1e8 at 1550 nm and 1 mW. A design-space illustration with an assumed
  Q, not a specific component design; no registry parameter (circulating power). Not entered.
- Figs. 8-18 (Sec. 3, p.13-p.30): the authors' own schematic / theory figures; Figs. 13, 15, 17, 18 are LLE
  integrations in normalized units (e.g. Fig. 13: F = sqrt(20), alpha = 19, d2 = -0.1; 41 / 128 modes). No physical
  device, no dimensional performance value. Not entered.
- Sec. 4.4 microsphere SHG example (Q 8.9e6, 50-100 molecules, p.56): cited [407]. Rule 3.

Missing fab / facility orgs: none needed (no rows).

## Judgment calls

1. Pcirc in Tables 1 / 2 treated as computed from cited values (not an own result), so excluded under rule 3, even
   though the authors computed it themselves.
2. Fig. 5 parametric FEM sweep treated as an illustration, not a `row_kind: design` resonator (no single design, Q
   assumed).

## Registry gaps

- Circulating power (Pcirc, W) at a stated input power / coupling for resonators: no registry parameter. Not needed
  for this batch (no qualifying value); listed only because the paper's tables carry it (Table 1 p.33, Table 2 p.46,
  Fig. 5 p.8). Proposed definition if ever wanted: `circulating_power_w`, intracavity power at a stated input power
  and coupling condition, basis usually `simulated` / `author_estimate`.
