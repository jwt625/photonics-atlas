# lit_641 batch report

Distilled 2026-12-16. Paper: lit:pasquazi2017 ("Micro-combs: A novel generation of optical sources", Physics Reports
729 (2018) 1-81). Result: 0 component rows, 0 metric rows (header-only CSVs). Page-1 title matches the source row; the
cached file is the published review, not a correction. The text layer is clean; there are no tables.

## lit:pasquazi2017 (review)

Components: 0. Metric rows: 0.

Method: read the text of p.1-p.74 (Sec. 1-9, acknowledgements, Appendices A-B; p.74-p.81 are the reference list), all
60 figure captions, and a scan for first-person and "fabricated by / data from / photographed by" wording. Page renders
viewed for p.7, 9, 10, 38, 41 and 48, and at reduced size for p.5, 31-37, 39, 40, 52, 55, 72 and 73, which covers the
figures without a plain "After Ref." credit. The abstract states that the review "will summarise the recent exciting
achievements"; no section reports a new device or measurement of the authors.

### Figures without a plain "After Ref." credit

| Figure | Page | Content | Why no row |
|---|---|---|---|
| 1 | 5 | drawing of resonator types | illustration |
| 4 | 7 | photograph of a MgF2 disc, FEMTO-ST | no value |
| 6 | 9 | four Si3N4 resonators "as fabricated by Purdue University", FSR 231 / 75 / 37 / 25 GHz | caption and p.10 text credit the geometries to ref. [137] (Liu et al., Optica 2014); see judgment call (a) |
| 7 | 10 | photograph of a Si3N4 ring, FEMTO-ST, labelled 2 mm diameter | geometry only, no performance value ("small FSR", no number) |
| 18, 20-23 | 31-36 | Lugiato-Lefever equation solutions | normalised model quantities, no device |
| 19 | 32 | simulated detuning scan, 35.2 GHz MgF2, 9.3 mW | parameters of ref. [50]; normalised output |
| 25, 26 | 37-39 | simulated comb in a 226 GHz Si3N4 resonator | see judgment call (b) |
| 27 | 40 | laser sweep scheme | schematic, arbitrary units |
| 28 | 41 | MgF2 soliton, 35.2 GHz, 28.4 ps period | "Data from T. Herr and T.J. Kippenberg and co-workers" (not authors of this review); ref. [50] is the cached herr2014, which prints the same 35.2 GHz and 28.4 ps |
| 38 | 48 | self-injection locking, 25 GHz silica micro-rod | "by Del'Haye and co-workers", text cites ref. [55]: an author's earlier work |
| 42 | 52 | filter-driven four-wave-mixing laser, simulations | scheme and model of ref. [58]; model ratios only |
| 44, 59 | 55, 72 | f-2f scheme, sphere coordinates | schematic |
| 60 | 73 | calculated mode of a 2.5 mm radius CaF2 sphere at 1560.5 nm | textbook example, no performance value |

### Cited values not entered

Every other device value has a reference, the authors' own earlier papers included (rule 3, D259 / D408), e.g.:

- Hydex ring, Q 1.2e6, FSR 200 GHz, radius 135 um, OPO at about 54 mW (p.10-11, p.24-25, [12]); Hydex loss 5-7 dB/m (p.10, [94]).
- Si3N4 loss 0.4 dB/cm (p.9, [11, 115]), parametric gain 3.6 dB (p.9, [11]), intrinsic Q 7e6 (p.9, [143]), ring Q 500,000
  and FSR 403 GHz (p.23-25, [11]).
- Purdue combs: line-by-line shaping (p.25-27, [10]), mode coupling and dispersion (p.44-45, [137]), dark pulses (p.46,
  [51]), dual coupled rings (p.46-47, [261]), RF filter (p.58-59, [63]).
- Filter-driven laser, 200 GHz (p.53-54, [58, 59]); the p.53 detail (16 mW at the ring, 64-65 MHz main cavity) belongs to
  the same experiments (Fig. 43 "After Refs. [58,59]").
- Hilbert transformer, 20 taps, 0.3-16.4 GHz (p.58-60, [64]); MgF2 microwave source (p.60-61, [62]).
- Photon-pair sources and squeezing (p.65-71, [128, 270, 271, 312-314, 326, 333, 335]).
- Bulk resonator Q values (p.5-6, p.16, [84, 85, 99, 108-114]).

## Judgment calls

(a) Fig. 6 (p.9): the fabricator is named and an FSR is a performance value, so four `resonator` rows would be possible.
Not entered: caption and text tie the devices to ref. [137]. That paper is not cached, so it was not checked whether all
four FSR values are printed there. Recommendation: take them from the original (liu2014b, in the retrieval queue).

(b) Figs. 25-26 (p.37-39): dispersive-wave peak about 2166 nm (2167 nm from Eq. 61) and zero dispersion near 1765 nm are
printed without a credit. Not entered: the dispersion profile only approximates a 226 GHz Si3N4 resonator, and the other
inputs (finesse 350, 760 mW pump) are "approximated from the experiments in Ref. [25]", so the result is computed from
another paper's values (rule 3), with no cross-section or design given. The design rows kept for jankowski2021a (D1197)
differ: own geometries. A comb span would also have to be read off at an arbitrary level.

## Missing fab / facility orgs

None needed (no rows).

## Registry gaps

None proposed. The dispersive-wave wavelength has no parameter, but no row here needs it.
