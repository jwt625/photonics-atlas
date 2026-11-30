# lit_343 batch report

Distilled 2026-11-29. Paper: lit:abdollahramezani2020 (arXiv 2001.06335 v1, 47 pages, dated 2020-01-17; registry row
is the Nanophotonics 2020 review, DOI 10.1515/nanoph-2020-0039). The page-1 title matches the source row ("Tunable
nanophotonics enabled by chalcogenide phase-change materials"). It is not a correction or erratum, and
`garbled_text_layer` is false. Kept as the arXiv preprint of the listed journal work (D433); the journal version was not
read. Dry run `merge_component_staging.py data/_staging/components/lit_343 --dry-run`: +0 components, +0 metrics,
0 errors.

| paper | components | metric rows |
|---|---|---|
| abdollahramezani2020 | 0 | 0 |

## lit:abdollahramezani2020 (review, no own device)

No rows. The paper calls itself a review (abstract, p.1; Sec. I, p.2). It has no methods or fabrication section and
no supplement. Pages 39-47 are references. Every device value is credited to cited work (rule 3, D259 / D408;
lit_231 fontaine2022, lit_296 zhu2021 and lit_304 shekhar2024 precedents). Items checked:

- p.2-6 Sec. II material properties (GST Delta n ~1.5 at 405 nm, ~20 ns crystallization, Tg / Tm, GSST
  transparency 1-18.5 um, Delta n ~2): material data, not components, and cited ([70], [94], [98]-[111]).
  Fig. 1(C-E) is "adopted from" [99], [100], [98]. Fig. 2 (n, k and FOM of GeTe, GST, GSST, Sb2S3): the authors
  re-plot optical constants from [70], [111], [112], so the Fig. 2(E) FOM is computed from cited inputs (rule 3)
  and is a material figure of merit with no component.
- p.6-20 Secs. III-IV (PCM metasurfaces for amplitude and phase control, Figs. 3-12): every result is credited to
  [115]-[175] (e.g. 77 % MD / 20 dB ER [126], 29.5 dB switching contrast metalens [169], 315 deg phase shift [171]).
  The Fig. 12 caption has no reference number, but the text credits panel (A) to [172] and panel (B) to [173]
  (p.19-20). These are free-space metasurfaces, so they also fall outside D411 integrated scope in most cases.
- p.20-35 Sec. V (PCM PICs, Figs. 13-19): switches, modulators, memories, arithmetic and synapse devices are all
  credited: [189], [190], [188], [111], [194], [195], [183], [184], [186], [106], [191], [196], [197], [187], [198],
  [199], [200] / [203], [201], [207], [185], [87], [208], [209], [202], [211], [213], [214]. Examples: GSST
  directional-coupler switch IL 0.01-0.4 dB and crosstalk > 15 dB [111]; GSST ring switch IL < 0.5 dB and 42 dB
  contrast [106]; eight-level memory 13.4 pJ [185]; 34 levels [209].
- p.35-37 Sec. VI (deep learning, Figs. 20-21): Fig. 20 is from [224] / [236]. The Fig. 21 / text results
  (10x200 problem reduced to 5x10 with < 0.01 % error from 5000 simulations; band-stop reflective filter
  1500-1700 nm) come from the authors' own earlier works [234], [235] (Kiarashinejad et al.), so they are removed
  (D259 / D259a / D408). They are a free-space metasurface design with no printed component metric in any case.
- p.37-39 Sec. VII (perspective): 50 pJ to a few nJ switching energy [185, 187, 191, 209], 0.1 pJ electronic PCM
  [270], ~1 mW/um2 amorphization intensity [262]: cited, generic or outlook. No component.

Missing fab / facility orgs: none needed (no component rows). The acknowledgment (p.39) names only a grant (Office of
Naval Research), which is not a facility (Contract v4).

Judgment calls: Fig. 2 counts as a re-plot of cited material data, not the authors' own result (rule 3). The
Fig. 21 deep-learning metasurface results count as the authors' own earlier work (D259 / D408).

Registry gaps: none.
