# lit_652 batch report

Distilled 2026-12-18. Papers: lit:morioka2012, lit:yee1966, lit:gasse2019a, lit:welch1967. Result: 0 component rows,
0 metric rows, 0 attribute rows (header-only `components.csv` and `component_metrics.csv`; no modulator rows, so no
`component_attributes.csv`). Page-1 titles match the source rows for all four; none is a correction or erratum.
Text layers are clean enough to read (no `garbled_text_layer` flag); for yee1966 page 1 starts with the end of the
preceding article in the same journal issue (a surface-wave paper's conclusion and references), then Yee's title and
abstract follow on the same page: the cached file is the right paper.

## lit:morioka2012 (IEEE Communications Magazine review, 2012)

Components: 0. Metric rows: 0.

Read p.1-p.12 in full (text, figure captions, biographies) and the Fig. 3 render (p.4). The article states that it
"reviews the most recent research efforts" (abstract) and "describe[s] some of the large-scale research projects"
(p.2). Every device value is tied to a cited paper, several of them by co-authors of this article (Awaji at NICT, Ryf
and Winzer at Bell Labs, Richardson and Poletti at Southampton), and most of the hardware is out of the atlas scope
anyway (transmission fibers, bulk free-space optics, fiber amplifiers).

Values not entered and why:

| Value | Locator | Credit | Why not entered |
|---|---|---|---|
| Lens-based MCF fan-in / fan-out, total interchannel crosstalk < -53 dB with 16.8 km MCF; accumulated loss 5.1-5.4 dB at 1550 nm (2 APC connectors, 2 FIFO facets, fiber) | p.3, Fig. 3 (p.4) | refs. [8, 12] (NICT, co-author's group) | cited earlier work; bulk free-space lens optics; the loss lumps connectors, facets and fiber |
| Sumitomo MCF crosstalk -77.6 dB over 17.4 km | p.3 | ref. [12] | transmission fiber (no component class); cited |
| Phase-plate mode multiplexer, theoretical minimum 5.5 dB, "typical loss of 8-10 dB ... in our experiments"; LP01-LP11 crosstalk suppression > 28 dB (2 m FMF), about -18 / -11 dB after 33 / 96 km | p.6 | ref. [28] (Ryf et al., co-author's paper), ref. [32] for the phase-plate method | the experiment is the authors' own earlier paper reproduced here; the M-MUX is a bulk free-space assembly (collimators, beam splitters, phase plates), outside the chip-scale / fiber-coupled passive scope; fiber crosstalk is a transmission-fiber property |
| 6-mode FMF: MDGD < 2.601 +/- 0.111 ns over 96 km, 0.205 dB/km at 1550 nm, Aeff 155 / 159 um2 | p.5-6 | ref. [28] | transmission fiber; cited |
| Distributed Raman gain in 6-mode FMF, mode-independent 8 dB with 2 W pump at 1455 nm; 137 km span | p.7, Fig. 5(f) | ref. [31] | distributed fiber amplification, not an integrated or fiber-coupled passive part; cited |
| 3-core coupled-core fiber: 29.4 um core pitch, 0.181 dB/km, Aeff (129 +/- 2) um2, 600 ps impulse width at 60 km | p.7-8 | refs. [34, 35] | transmission fiber; cited |
| Coupled-core S-MUX (three collimators imaged on the facet): loss < 2 dB, crosstalk < -40 dB | p.8 | ref. [35] (Bell Labs, co-authors) | bulk free-space optics; cited |
| Few-mode erbium-doped fiber amplifier, gain about 25 dB, modal gain differential 2-3 dB | p.8, Fig. 7 | ref. [36] (Southampton) | fiber amplifier (fiber amplifiers and lasers are out of scope); cited |
| Hollow-core photonic bandgap fiber loss about 1.2 dB/km; predicted < 0.1 dB/km | p.9, Fig. 8 caption (p.10) | ref. [38] (Bath); prediction uncredited | transmission fiber; cited; the prediction is a projection, no device |
| LG-mode launch beam about 110 um diameter into 7-core MCF | p.4 | ref. [22] (NICT, co-author's group) | geometry of a bulk launch, no performance value; cited |

## lit:yee1966 (FDTD method, 1966)

Components: 0. Metric rows: 0.

Methods paper: the finite-difference time-domain scheme for Maxwell's equations, with a numerical example of an
electromagnetic pulse scattered by a perfectly conducting cylinder (p.1-p.6, Figs. 1-11 on the page renders). No
photonic component, no fabricated device and no component performance value.

## lit:gasse2019a (mode-locked laser diode review, IEEE PTL 2019)

Components: 0. Metric rows: 0.

Invited review ("we give a review of these novel devices and compare their performance", abstract). Read p.1-p.4 and
the Table I render (p.3). Every device value carries a reference, including the authors' own earlier papers (Ghent and
Eindhoven groups): Table I rows are keyed by reference ([8], [4], [3], [5], [19], [27], [31]); the text values (InP ring
MLL 20 GHz / 900 fs / 11.5 nm [5]; 1 GHz MIR laser [15]; 25 GHz MIR laser with 3 SAs [16]; 50-450 GHz harmonic ring
[19]; Si waveguide 0.7 dB/cm and 5 GHz anti-colliding-pulse MLL [6]; 4.7 GHz MLL [24]; 2 GHz ring MLL [25]; 20 GHz MLL
with ring filter [26]; 1 GHz III-V-on-Si MLL with 450 Hz RF linewidth [27]; 1.3 um 17 GHz MLL with 4 cm feedback line
[28]; 3 QW / 6 QW amplifiers about 50 mW [29, 30]; 20 GHz MLL 0.9 ps / 1.1 kHz [31]; QD MLL [32]; SiN cavity MLL [33])
are all cited. Fig. 1 is an artistic rendering of devices from [4], [5], [6]. No new measurement.

## lit:welch1967 (spectral estimation method, 1967)

Components: 0. Metric rows: 0.

Methods paper: Welch's averaged modified-periodogram estimator of power spectra and cross spectra via the FFT,
with variance and window analysis (p.1-p.4). No photonic component and no device data.

## Judgment calls

(a) morioka2012 "typical loss of 8-10 dB ... in our experiments" for the phase-plate mode multiplexer (p.6) is
first-person, but the section reports the experiments of ref. [28] (Ryf et al., a co-author's paper) and the device is a
bulk free-space assembly of collimators, beam splitters and phase plates. Not entered on both grounds (the authors'
own earlier work reproduced; scope as for the LCoS mode sorter removed in an earlier audit).

(b) Transmission fibers (MCF, FMF, coupled-core fiber, hollow-core PBGF) have no component class in the registry and
are not treated as fiber-coupled passive parts here; their values are also all cited. Recorded for the auditor in case
the coordinator wants a fiber class later; no registry gap proposed because no value here would qualify (all cited).

## Missing fab / facility orgs

None needed (no rows).

## Registry gaps

None proposed.
