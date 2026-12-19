---
title: "Fidelity audit: ding2017-inp-4x4-mzi-soa-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: ding2017-inp-4x4-mzi-soa-switch (2026-12-18)

Chip `pic_layouts/chips/ding2017-inp-4x4-mzi-soa-switch/`. Source: M. Ding, A. Wonfor, Q. Cheng, R. V. Penty and I. H. White, "Hybrid MZI-SOA
InGaAs/InP Photonic Integrated Switches", IEEE JSTQE 24(1), 3600108 (2018), read in `references/ding2017/text.md` (all pages), the page render
`page_03.png` (Figs. 1-3) and the embedded `img_p03_1.png` (Fig. 3(a) layout drawing, Fig. 3(b) photograph). `img_p03_2.png` and `img_p03_3.png`
are drawing fragments (an MZI glyph and a grid of grey dots), not die pictures. Audited: `outputs/layout.gds`, the LVS manifest and `report.md`,
`netlist.yaml`, `netlist_gen.py`, `config/`, `cells/devices.py`, `guards.py`, `picture.py`, `params.md`, `chip.yaml`, the schematic views (rendered to
scratch). Nothing rebuilt, edited or committed.

Frame: px of `references/fig3b_work.png` (1850 x 1232, panel (b) stretched vertically by 1.0862), 3.448 um/px. "Printed panel" = the unstretched
crop `references/fig3b_panel.png` (1850 x 1134), the same pixels as the embedded image. Crops: harness `render --compare` on an `enhance` copy at
2-8x, `--no-grow` at 3-8x, `enhance --clahe` at 6x; measurement scripts in the scratch folder (pad ellipse fits, diagonal slopes, band ends, lead
centroids, foot widths).

## Verdict

Pass after F1-F2. No high finding. Topology (Figs. 1-3), every stated count and length, the modulator length classes, the SOA length classes, the
shuffle mapping and its eight crossings, the in-block crossings, all 64 round pads, 64 leads, 32 L pads and all lanes agree with the paper and the
photograph; every input guide reaches every output guide through the netlist. The two medium findings are the scale record (a contrary evidence
line the record omits) and 160 waveguide names in the manifest that carry instance ids.

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | Vertical stretch 1.0862: the round pads read round on the printed panel (x/y 1.02) and 7 percent tall on the working copy; the in-block diagonals support the stretch. The record says nothing else checks the vertical scale |
| F2 | medium | 160 manifest component names carry instance ids ("Guide, in12 c soa2 to sh x7", "Guide, fin1u to in12 a mmi1", "..., in12_a") |
| F3 | low | L-pad foot drawn at the stated SOA length (230 / 250 um); the photograph resolves shorter gold feet (203-214 / 237-245 um); tagged [measured] |
| F4 | low | Facet pairs: the paper itself explains the 8 + 8 guide ends (dilated pairs, p.3); params.md calls it "not stated" and lists no 4 + 4 port count |
| F5 | low | Pad-opening reason: "how the pads are contacted is not stated"; the photograph shows bare gold, which is the evidence for an opening |
| F6 | low | In-block corner radius 100 um tagged [assumed] while the same picture resolves the shuffle corners of similar size as [measured] |
| F7 | low | Three dark spots and a dark dash in the shuffle field not listed (debris, not features) |
| F8 | low | Two pads per electrode: the p.3 sentence on omitted transmission-line terminations supports this reading and is not cited |

## Stated values against the build

| Paper value | Locator (opened) | Build | Result |
|---|---|---|---|
| 4 x 4 dilated Benes, four 2 x 2 dilated blocks, each 4 MZIs and 8 SOAs (16, 32) | p.3 Fig. 2 caption, Sec. III | 16 `_mmi1`, 32 SOA (stated_counts pass); 4 blocks x 4 stages | pass |
| MZI: 2 x 2 MMI, both arms biased, 2 x 2 MMI; an SOA on each output | p.3 Fig. 1, Sec. III | stage = mmi1, pm1 / pm2, mmi2, soa1 / soa2 | pass |
| QCSE modulators 1000 um, or 900 um where needed to fit | p.3 Sec. III; p.4 Sec. IV-A (Vpi 9 / 9.5 V) | 10 arms 1000 um (in12 x 4 stages, out34_b), 22 arms 900 um. My band-end profile (R - B along each lane) ends within 1-5 px of the pad columns on 12 of 16 stages (others contaminated by leads or transitions), so the pad span is the electrode span; spans 285.5-289.7 px vs 258.6-261.4 px | pass |
| SOAs 230 um after each MZI, 250 um for those connected to the shuffle | p.3 Sec. III; p.5 Sec. IV-C (first stage 230, second stage 250) | GDS SOA sections: 24 x 230 um, 8 x 250 um (in-block second switches); every SOA section under one gold island | pass; foot see F3 |
| Strong-to-weak transitions between SOAs and deep-etched guides | p.3 Sec. III | TRANS 75 um both sides of every SOA; dark red segments seen both sides on the 2x crops of all four block types | pass |
| Four inputs and four outputs at one edge, shuffle at the opposing end | p.3 Sec. III | 8 input and 8 output guide ends at the west facet, shuffle east | pass; record see F4 |
| Die / sector 4 mm x 6 mm | p.1 Abstract; p.3 Sec. III; Fig. 3(b) arrows | die box 5999 x 4000 um | see F1 |
| Path elements: S-bends, circular bends, MMIs, modulators, transitions | p.4 Sec. IV-A, Fig. 5 | Euler S-bends, circular corners (shuffle 110 um measured, in-block 100 um assumed) | pass; see F6 |
| Shuffle topology | p.3 Fig. 3(a) | traced on a 2x crop of Fig. 3(a): IN guides 1-8 (top to bottom) go to OUT guides 8, 4, 6, 2, 7, 3, 5, 1; netlist: in12_c1 -> out34_b o2, in12_c2 -> out12_b o2, in12_d1 -> out34_a o2, in12_d2 -> out12_a o2, in34_c1 -> out34_b o1, in34_c2 -> out12_b o1, in34_d1 -> out34_a o1, in34_d2 -> out12_a o1. Crossings by horizontal: 0, 3, 1, 3, 0, 1, 0, 0 = 8; netlist path in12_c2 passes x7, x6, x5 (3) | pass |
| In-block crossing, one per block | p.3 Figs. 2, 3(a) | 4 crossings; a_soa1 -> c, a_soa2 -> X -> d, b_soa1 -> X -> c, b_soa2 -> d, as drawn | pass |
| 0.5 pF per MZI, lensed fibres 2.5 um spot, 6 dB/cm | p.7 Sec. V-C; p.4 Sec. IV | params.md only | pass |

Lanes end to end: walking the netlist graph (160 optical connections, couplers o1 / o2 -> o3 / o4, crossings o1-o3 / o2-o4), each of the 8
input guides reaches all 8 output guides. Schematic: root view (In 1-2, In 3-4 -> Shuffle -> Out 1-2, Out 3-4, x4 wires each), a stage view
(pads dashed, optical solid, facet and next-stage terminators) and the shuffle view (8 crossings) looked at; kinds correct.

Placement: 64 GDS round-pad centres against 64 gold-mask centroids on the working picture: median 0.84 px, max 2.28 px (the lead pulls the
centroid). Region overlays at 2x (both input blocks west, middle, east; output blocks west, middle, east), 3x (three shuffle windows), 5x (in12
crossing), 6x (input 1 facet) and 8x (modulator ends): pads, L pads, transitions, fans, crossings, shuffle verticals and corners within 1-2 px.
Shuffle verticals re-profiled: peaks at 1695 / 1705 (rows 300-450), 1751 / 1757 and 1760 where the build puts 1694.6 / 1703, 1751 / 1759.8.

## Electrical regions of the photograph

| Region | Status | Check |
|---|---|---|
| 64 round pads, four per MZI (above and below the lane at both modulator ends) | drawn | 64 found, 64 drawn, centres within 2.3 px |
| 64 brown leads, pad to the end of the modulator band | drawn | lead centroid 6.1 px inward of the pad centre at mid-run (IQR 5.2-6.9), 69 deg from horizontal; implies a landing about 30 um inside the electrode end, the drawn 20 um is at the edge of its [estimate: 15-30]; not a finding |
| 16 modulator bands (two electrodes each) | drawn | band = pad span (see table); two arms not resolved, both drawn [estimate] |
| 32 L pads, foot over the SOA, bar as probe area | drawn | bar north at the west end (upper SOA), south at the east end (lower SOA) in all four block types; foot length F3 |
| 32 SOA contact strips under the feet | drawn, assumed | active section under gold verified on the GDS (32 / 32) |
| Common (substrate) contact | not drawn | not stated and nothing on the front of the die; correct |
| High-speed lines | none on the die | the modulators switch in ns (p.5 Fig. 8) but are fed through the round pads and short leads; no line runs on the die; the paper's transmission line runs from the drivers to the chip (p.7 Sec. V-C) |
| Reddish lattice square and pale glyph between the blocks | withheld | 6x CLAHE crop: block artifacts, no legible letters; the glyph straddles the annotation line; reason adequate |

Active devices: every modulator electrode lies on its arm (built in one cell with its guide) and every SOA contact strip on its guide; gold over
every SOA section verified in the GDS.

User-facing text: chip.yaml, block names, component names other than guides, descriptions and provenance are plain words with real citations;
no decision ids, DevLog references, local paths or emoji (grep). Net names (`in12_a/pm1`) follow the other chips' identifier style. Only F2.

## Rulings on the builder's open questions

1. Two guides per lane at the west facet (16 facet ports "input / output N upper / lower") while the paper counts 4 + 4: keep all 16. Fig. 3(a)
   draws both guides of every input and output lane to the edge, the photograph shows the input pairs merging 9-12 px apart near the edge and the
   output pairs running straight at the SOA pitch, and p.3 Sec. III explains it: "Although the 2 x 2 dilated building block has four inputs and
   four outputs, only one of each pair will be on at a time which means the outer input and output ports function as 1 x 2 and 2 x 1". A counted
   port is the pair. Names may stay; record per F4.
2. Assumed pad openings so the metal check accepts the pads: keep. The pads are bright bare gold on the photograph, so an opening (or no
   passivation) over the probe area is seen; only its extent (5 um inset) is assumed. Retag the reason per F5; do not drop PADOPEN (the checks would
   then read every pad island as unreachable).
3. Vertical stretch 1.0862: keep it. Two lines support it, the 4 mm arrow over the die (1.086 from edges, 1.099 from ticks) and the eight in-block
   diagonals (printed slopes 0.896-0.930, mean 0.917; 45.0 +- 0.7 deg after the stretch, an implied stretch 1.075-1.116 if the design uses 45 deg
   diagonals for a 90 deg crossing). One line contradicts it: the 64 round pads are round on the printed panel (ellipse fit x/y median 1.019, IQR
   0.957-1.103; second moments 1.018) and 7 percent tall on the working copy (0.937). The vertical scale is therefore right to about +-4 percent, not
   "tied to the 4 mm arrow alone". Record per F1; no rebuild.
4. Circular corners: the paper names "circular bends" on the path (p.4 Sec. IV-A, Fig. 5), which makes circular arcs a paper-backed exception to
   the Euler default; the shuffle 110 um (29-38 px, 100-131 um) stays [measured]. The in-block 100 um corners match the 5x overlay within the blur
   (crossing centre 1.6 px off, corner starts within 2-3 px); keep 100 um, but measure it like the shuffle corners or state why it cannot be (F6).

## Findings

### F1 (medium) The vertical scale has a contrary line and a supporting line the record omits

Locator: `config/scale.yaml` `method` and `evidence`, `picture.py` docstring, params.md Scale and Open points, chip.yaml `die_note` / `scale_note`.
Panel (b), all 64 round pads, all 8 in-block diagonals.

Evidence. Round pads, gold mask (R > 200, G > 150, B < 140), contour at half level of (R + G) / 2 - B, lead side cut 3 px past the centroid, axis
aligned ellipse fit: printed panel 20.50 x 20.21 px, x/y 1.019 (IQR 0.957-1.103); working copy 20.50 x 21.96 px, x/y 0.937 (IQR 0.874-1.010).
Mask second moments give 1.018 and 0.935. Diagonals: ridge of G - (R + B) / 2 along each arm, windows 14-40 px from the crossing, slopes on the
printed panel +0.929 / -0.896 (in12), +0.930 / -0.914 (in34), +0.923 / -0.912 (out12), +0.927 / -0.902 (out34), stable across windows; times
1.0862 they are 0.973-1.011. The shuffle corners could not be fitted (neighbouring guides 9 px apart; fits unstable). The record says "the vertical
scale is tied to the stated 4 mm, which nothing else on the die checks" and chip.yaml states the squeeze as fact.

Fix (record only, no rebuild): add two evidence entries to scale.yaml (`diagonals_45deg`, strength medium, implied stretch 1.075-1.116, "if the
in-block crossings are 90 deg"; `round_pads`, strength medium, implied stretch 0.96-1.10, median 1.02, "contradicts; pads may be drawn
non-circular or the die may be about 3.7 mm tall"); replace "which nothing else on the die checks" in scale.yaml `method`, picture.py and params.md
with the two lines; chip.yaml `die_note`: "... the printed panel reads squeezed vertically (die outline 1739.9 x 1067.9 px against the 6 mm and
4 mm arrows; the in-block 45 deg crossings agree, the round pads do not), so the working copy is stretched to the stated 4 mm"; params.md Round pads
row: "71 x 76 um on the working copy, round on the printed panel; drawn as 66 um circles".

### F2 (medium) Instance ids in 160 component names

Locator: `netlist_gen.py` `wire()` callers: the six stage fans (`f"{what}, {sid}"`) and every route (`f"{a.replace('_', ' ')} to {z.replace('_', '
')}"`). Manifest examples: "Guide, 2 x 2 MMI to the upper arm, in12_a", "Guide, fin1u to in12 a mmi1", "Guide, in12 c soa2 to sh x7", "Guide,
out12 c soa1 to fout1u". These names show in gdsjam's component list and hover.

Fix: build guide names from the plain names already in the generator: stage `sid` -> `f"{BNAME[b].lower()}, {ROLE[k]}"`; route ends through a
small map: `fin<N><u|l>` -> "input N facet, upper / lower guide", `fout...` -> "output N facet, ...", `<sid>_soa<j>` -> "upper / lower SOA of the
<ROLE>, <block name>", `<sid>_mmi1` -> "input coupler of the <ROLE>, <block name>", `<block>_x` -> "crossing of the <block name>", `sh_x<N>` ->
"shuffle crossing N". Regenerate the netlist, rerun LVS, grep the manifest names for `\b(in|out)\d\d|fin\d|fout\d|sh x|soa\d|mmi\d` (must be 0).

### F3 (low) L-pad foot length

Locator: `cells/devices.py` `lpad` (foot = `ln`, the SOA length), params.md "L pads | foot = SOA length x 50 um ... [measured]", cells.yaml
`soa.length_250_um` comment. Half-height widths of (R + G) / 2 - B along each foot, 4 px off the guide: 230 um class 58.9 px median (57.2-61.4, 24
feet) = 203 um; 250 um class 68.8 px (64.3-71.5, 8 feet) = 237 um. The builder's own reading was 62 / 71 px (214 / 245 um). On the 2x overlays the
drawn 230 um feet overhang the picture by about 2 px each end.

Fix: either draw the foot at the measured length (205-215 um and 237-245 um, centred on the SOA; the active section then extends 8-12 um past the
gold at each end, so relax the guard to "contact strip under the gold") or keep it and retag params.md: "foot drawn at the stated SOA length
[paper: p.3]; the photograph shows 203-214 um and 237-245 um gold feet [measured]". I recommend the retag (the electrical identity does not change).

### F4 (low) Facet pairs and the port count

Locator: params.md Open points ("Which of the two facet guides ... is not stated"), Stated values table, netlist facet `source`. p.3 Sec. III states
why each port is a pair (quoted under ruling 1) and states 4 inputs and 4 outputs.

Fix: params.md Stated values: add "Ports | 4 inputs, 4 outputs at one edge; each the outer pair of a dilated block (one of each pair on at a time)
| [paper: p.3 Sec. III]"; replace the open point with "drawn as 8 + 8 guide ends, two per counted port, both used by the dilated blocks (p.3 Sec.
III, Fig. 3(a))"; add the same clause to the facet `source` in netlist_gen.py.

### F5 (low) Pad-opening reason

Locator: `cells/devices.py` `OPEN_INSET_UM` comment, layers.yaml PADOPEN `desc`, params.md Drawn values. Fix: "[measured: bare gold on the
photograph] opening over the probe area; inset 5 um [assumed: not resolved]".

### F6 (low) In-block corner radius

Locator: cells.yaml `waveguide.diag_radius_um` [assumed]. The shuffle corners (110 um, about 32 px) are [measured] on the same picture; the
in-block corners are about 29 px and equally visible (5x crop x 760-960, y 140-290). Fix: fit them the way the shuffle corners were fitted and tag
[measured] with the range, or state "not separable from the 45 deg diagonal start at 3.4 um/px" as the reason.

### F7 (low) Unlisted marks in the shuffle field

Boxes (working px): dark spots at about (1673, 890), (1678, 949) and (1753, 422); a dark diagonal dash about 8 px long at about (1651, 1143) beside
the in34_c1 corner. All are isolated dark specks without a guide or metal shape; read as debris. Fix: one line in params.md Picture findings:
"dark specks and a short dark dash in the shuffle field: debris, not drawn".

### F8 (low) Two pads per electrode: cite the paper

Locator: netlist header and params.md Picture findings ("two round pads per modulator arm, one at each end"). p.3 Sec. III: "The matched impedance
used in the conventional transmission line can be omitted in this design as the reflections from the terminations are not significant", i.e. each
electrode is a line with a feed and an unterminated end. Fix: add "[paper: p.3 Sec. III, transmission-line electrodes without matched
terminations]" to the pad and lead sources and the params.md row.

## Not findings (checked)

- Modulator length classes: in12 all four stages and out34_b at 1000 um, the rest 900 um; the 1000 um pad columns of out34_b east (1449 px) stand
  out on the photograph against 1421 px of out34_a.
- SOA length classes follow the paper and the gold-foot widths (the 250 um feet are 10 px wider, all eight in the in-block second switches).
- In-block crossing positions within 1.6 px (in12, 5x); crossing angle 90 deg on the working copy.
- Die box 1739.9 x 1160.2 px = 5999 x 4000 um; both die edges and the dark rim are inside the image (top 1240, bottom 2308 of 2314 px).
- MMI positions: the darker, wider segments west of each input modulator (x 115-205 px, in12) and east of each output modulator fall on the drawn
  couplers; sizes stay assumed.
- Lead landing (see the electrical table), round-pad diameter (20.5 px half-height on both axes of the printed panel against the drawn 66 um =
  19.1 px: within blur), facet stubs and the absence of spot-size converters.
- `img_p03_2.png` / `img_p03_3.png` are drawing fragments; the page render shows Fig. 3(b) printed at the same aspect as the embedded image.
