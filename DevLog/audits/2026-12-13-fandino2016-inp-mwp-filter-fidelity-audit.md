---
title: "Fidelity audit: fandino2016-inp-mwp-filter"
date: 2026-12-13
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: fandino2016-inp-mwp-filter (2026-12-13)

Chip `pic_layouts/chips/fandino2016-inp-mwp-filter/`, paper Fandino et al., Nature Photonics (2016),
doi:10.1038/nphoton.2016.233, arXiv copy `references/fandino2016/` (page locators = arXiv pages). Built GDS
`outputs/layout.gds` (2026-12-13 19:52), manifest and report `outputs/lvs/` (19:51). Picture: `references/fig1d.png`
(780 x 520 px; verified byte-identical to `img_p04_1.png` box (926, 792, 1706, 1312)). All px below are image px of
that crop; um at 7.81 um/px. Crops and helper scripts stay in the audit session's scratch folder `fandino_fid/`
(not committed; below `FF/`; scripts in `FF/scripts/`: `gradw.py` max-gradient widths, `duty.py` bundle half-level widths,
`pads.py`, `circ.py` picture circle fits, `layfit.py` the same fit on the layout rendered at 8x).

## Summary

| # | Severity | Finding |
|---|---|---|
| F1 | high | DC leads are about 30 um wide on the picture; drawn 10 um |
| F2 | medium | Routing corners drawn as Euler bends of 108-144 um effective radius; the picture's corners are circles of 143-158 um (apex 1-2.4 px inside) |
| F3 | medium | DC pads 11.9 px (93 um) wide on the picture; drawn 10 x 9 px (78 x 70 um) |
| F4 | medium | MZM west electrode drawn y 150-290.6 px; the picture shows bare waveguide at y 163-196 and gold only at y 197-287 |
| F5 | medium | 3 dB coupler (Input / PM) body is y 261-309 px on the picture, drawn 257-320; its 51-54 um output bend is an artefact |
| F6 | medium | Right-facet aux inputs are angled spot-size converters (Fig. 1(c)); the guides run straight at 6.8 deg to the facet, drawn as S-bends ending at 0 deg |
| F7 | medium | The "bright bands" along the north and south edges are waveguide bundles (about 4 guides each, facet to facet), not unidentified edge features |
| F8 | medium | Laser leads t07-t09 and t13-t15 drawn as one diagonal; the picture shows down / 45 deg jog / horizontal run at y 46-48 / rounded corner down (offsets up to 4-5 px) |
| F9 | low | Scale: the right and bottom die edges are photo cuts; both die lines are one-sided bounds |
| F10 | low | Electrode widths 25-33 um measured, drawn 20 um; params RF-line FWHM "about 5.5 px" reads 4.2-4.5 px |
| F11 | low | RF pad numbering is by function; "numbered in the same order on the die" is wrong (Fig. 1(b) runs top to bottom); pad 2 vs 3 arm assignment [assumed] |
| F12 | low | RF pad 3 line bump drawn as a trapezoid; picture shows a rounded omega bump |
| F13 | low | Logo letters are hollow outlines on the picture, drawn filled |
| F14 | low | params.md says laser section functions are not stated; the paper names a phase (PS) section |
| F15 | low | Four bright dots on the lower-arm heater leads are not listed |
| F16 | low | Small route offsets (1.5-2 px) at aux input 1, the 2 x 3 MZI verticals and the Input row corner |

Counts: 1 high, 7 medium, 8 low.

## Passed checks

| Item | Result | Evidence |
|---|---|---|
| Stated counts | 2 lasers, 4 PDs, 4 RF pads, 6 RAMZI heaters, 2 RAMZI 3 dB couplers, 2 MZM phase shifters, 3 PDs at the 2 x 3 MZI: all equal the paper | p.3, p.4 Fig. 1(b), p.9 ("6 thermo-optic heaters", "RF pads 2 and 3"); `outputs/lvs/report.md` |
| Stated values at their locators | 150 um bend radius (p.9), 1.5 um width (p.9), 3.6 um etch (p.9), 5.5 dB/cm (p.4, p.9), FSR 20 GHz (p.4), 6 x 4 mm2 die (p.3 line "6x4mm2 die", p.5 caption), 48 DC / 4 RF pads (p.9), angled SSCs < 1 dB (p.9), tapered-body 2 x 2 MMI ring couplers (p.4) | `text.md` read at each page |
| Component identities vs Fig. 1(b) / 1(c) | TL 1 -> MZM -> RAMZI; TL 2 -> PM -> 3 dB coupler; Input -> 3 dB coupler -> RAMZI; MZM second output and Aux in 1 -> 2 x 2, Aux in 2 -> 3 x 3 (Fig. 1(b) draws the third input joining at the second coupler); taps -> Aux out 1-3 and PD 1-3; RAMZI -> PD 4 and Output | netlist walk (below), `FF/fig1c_2x.png` |
| Lanes end to end (netlist) | tl1 -> r_tl1 -> mzm_split -> ps1/ps2 -> mzm_comb -> (x_c682) -> rz_mmi_e; mzm_comb -> x_o2_* -> x_r_a2 -> mzi_mmi2 -> (delay via x1, heated arm) -> mzi_mmi3 -> pdc1-3 -> pd1-3 and ssc_ao1-3; tl2 -> pm -> x_o2_pm -> cpl3; ssc_in -> x_in -> cpl3 -> x_c682 -> rz_mmi_e; rz_mmi_w -> ssc_out and -> x_in -> ... -> pd4; RF 1-4 and 25 DC leads each to a device terminal; no breaks | own walk over `netlist.yaml` connections |
| Pads without leads | t11, t12, b10-b14 have no lead on the picture and none in Fig. 1(c) (two isolated pads between the laser groups, five between the PD and MZI-heater pads) | `FF/cmp_padsN.png`, `FF/cmp_bl.png`, `FF/fig1c_2x.png` |
| RF pads | 4 round pads, vertical extent 13.0 px on three of them (drawn 13 px) | `gradw`-style edge read, `FF/cmp_mzm.png` |
| RF lines | half-level / max-gradient width 31-38 um (pad 2 line 33-38, pad 3 33-39, pad 4 stub 31-33); drawn 30 um | `FF/scripts/gradw.py` |
| PM electrode | gold on x 746 from y 106 to 196 px (drawn 108-200.3) | colour read R-B along x 746 |
| Racetracks | turns fit circles of 31.3-33.0 px (244-257 um, rms 0.15-0.7 px); four racetracks equal (vertex spans 224.2-224.9 px) | `FF/scripts/circ.py` |
| Placement, overall | full-die overlay within about 1-2 px on routes, rings, PDs, taps, pads | `FF/die_cmp.png`, `FF/cmp_right.png`, `FF/cmp_bl.png`, `FF/cmp_mzi23.png` |
| Plain-word text | chip.yaml, manifest, golden paths: no DevLog refs, decision ids, local paths, agent words, non-ASCII (netlist `source` fields hold `cmp_` ids and config paths; not in the manifest) | grep |

## Coordinator questions

1. Metal widths. DC leads: about 30 um (F1), drawn 10 um. RF lines 31-38 um (drawn 30, fine). Electrodes 25-33 um
   (drawn 20, F10). DC pads 11.9 px = 93 um wide (drawn 78 um, F3); RF pads 13 px (fine).
2. Bends. Resolved corners (clean circle fits, rms 0.06-0.26 px): r_tl1 (3 corners, 146-154 um), r_mo1_1 U (155),
   r_mo2_5 U (149 / 157), r_pm_1 (169), r_c3_2 loop (143 / 153), r_in_2 and r_pd4_2 corner pairs (145 / 152; 130 / 142
   at the north-east pair, the 130 um one has a guide 3-6 px away), r_pd4_2 lower corners (158, 184), 2 x 3 MZI loop
   tops (153 second loop; first loop 166-179 north-west and 136 north-east, rms 0.42-0.56 with the second loop 4-6 px
   away). Not resolved as shapes: MZM arm S-bends, filter-arm S-bends at the 3 dB couplers,
   tap-to-photodiode S-bends, exits of the 3 x 3 MMI (the guides there do dive within 5-12 px of the face: lower guide
   y 438 -> 449-453 px over x 464-476, so tight bends there are real at this resolution). No isolated corner is
   clearly tighter than 150 um (143-146 um readings are within fit bias and the scale range); the two low readings
   (130 and 136 um) are both corners with another guide 3-6 px away, where the ray centroid is pulled, so they do not
   establish a sub-150 um bend. The layout corners at
   the same places fit 108-144 um (F2). The 33-cell exception list is mostly self-inflicted: the 100 um floor class
   (r_tl1/2, r_in_2, r_pd4_*, r_c3_2, mzi_d2/3, r_mo2_5, r_pm_1, r_ao*) reads 143-184 um on the picture; the
   cpl3 class (51-54 um) is an artefact of a misplaced coupler face (F5).
3. Electrical regions: see the table at the end. 7 pads without leads confirmed (picture and Fig. 1(c)). RF pad order
   F11. Laser strips: acceptable as withheld. Blue patches: acceptable as withheld, identity can be narrowed. Laser
   sections: F14.
4. Withheld optical items. Left-facet SSCs: only the angled guides (7.4-7.9 deg, x 14-50 px) are on the picture, no
   taper outline; withheld taper is right. Right facet: resolvable (F6). 3 dB coupler stub tip: an orange spot about
   3 x 8-10 px at (648-649, 228-238) px is visible; its identity (absorber or metal) and layer are not, so withholding
   it with that measurement is acceptable.
5. Ring geometry: consistent. Picture: turn centres 152.4 / 311.8 px (straight 159.4 px), R 31.3-33.0 px; perimeter
   about 520-522 px = 4061-4077 um at 7.81 (4025-4110 um over 7.74-7.88); FSR 20 GHz (p.4) implies a group index of
   3.65-3.73, typical of InP deep-etched guides; the paper states neither the perimeter nor the index, so this stays
   a consistency check, not a scale line. Coupler straight 1254 um and turns about 250 um agree with the picture.
6. Edge bands: misclassed (F7). Logo / text: correctly classed as marks, not connected; letter style F13; the two
   green glyphs could read "28" (rotated) but are not legible enough to assert; withheld is fine.

## Findings

### F1 (high) DC leads about 30 um wide, drawn 10 um
Measurement:
- Bundles (the robust reading, as for chen2012a): south-west vertical bus x 178-216 px, rows 350-365: five leads at
  6.0-6.5 px pitch, half-level widths 4.24-4.43 px; gap floor 52 against lead peaks 95-99 and background 41, i.e. 20 %
  of the lead contrast. Horizontal rows at x 225-250 (y 326-352): widths 3.58-3.88 px at 5-6 px pitch. North rows
  t01-t06 at x 300-340 (y 82-122): 4.38-4.54 px at 6-7 px pitch. South-west verticals x 98-142 (y 440-470): 4.08-4.31
  px. (`FF/scripts/duty.py`)
- Single leads, max-gradient edge pair (the method that gives the pads 11.9 px): t01-t06 verticals 4.12-4.25 px,
  t03 row 3.97-4.05, lower-arm heater leads 3.86-4.01, b07 row 3.60-4.00, b15 3.43-4.00 px: 27-33 um.
  (`FF/scripts/gradw.py`)
- Every lead shows an edge doublet in all three colour channels (t01 R: 129 / 113 / 127 across x 55-57; bus peaks in
  pairs 2 px apart at 183/185, 189/191, ...), so the lead is wider than the blur; the resolved 3.5 px waveguide pair at
  y 289 / 292.5 (x 440-470; dip 153 against peaks 235) bounds the blur at about 2.4 px FWHM.
- A 10 um lead (1.3 px) blurred to the observed 4.2-4.7 px FWHM would leave the gaps of a 6.3 px pitch bus at 42-56 %
  of the lead contrast; the picture has 20 %. A 30 um lead with that blur gives 12-20 %.
- Caveat stated: isolated waveguides also read 4.2-4.8 px FWHM, so isolated-line FWHM alone is not evidence; the
  bundle gaps and edge doublets are.
- Lead corners are rounded on the picture (outer radius about 3-5 px), drawn sharp (`FF/cmp_bus.png`, `FF/cmp_tl1.png`).
Crops: `FF/cmp_bus.png` (picture | layout | overlay, x 95-260, y 300-420, 5x), `FF/enh_tl.png` (6x enhanced),
`FF/cmp_tl.png`, `FF/nn_tl.png` (10x nearest), `FF/cmp_bl.png`.
Fix: `cells.yaml trace.lead_width` 30 um, tag `[measured: half-level widths 3.6-4.4 px in the lead bundles at 6.0-6.5
px pitch, gaps at 20 % of the lead contrast; max-gradient widths 3.4-4.3 px on single leads; 27-34 um]`; recheck
`metal.min_spacing_um` and SPACING (bus gaps are about 2.3 px = 18 um edge to edge); round lead corners only if cheap.

### F2 (medium) Routing corners tighter than the picture
Measurement (picture vs layout, same ray-centroid circle fit; the layout rendered at 8x, `FF/scripts/layfit.py`):

| Corner (px) | Picture R | Layout R |
|---|---|---|
| r_tl1 rise top (628, 34) | 19.77 px, 154 um | 14.17 px, 111 um |
| r_tl1 row east (720, 34) | 18.69 px, 146 um | 19.57 px, 153 um |
| r_tl1 rise foot (628, 73.6) | 19.05 px, 149 um | 14.16 px, 111 um |
| r_in_2 north-west (128, 290) | 18.62 px, 145 um | 14.47 px, 113 um |
| r_mo2_5 U east (720, 496) | 19.10 px, 149 um | 17.33 px, 135 um |
| r_mo2_5 U west (648.6, 496) | 20.14 px, 157 um | 17.33 px, 135 um |
| r_pm_1 (746.4, 385.4) | 21.66 px, 169 um | 17.69 px, 138 um |
| r_c3_2 loop east (707, 168.7) | 18.27 px, 143 um | 14.46 px, 113 um |
| r_c3_2 loop west (666.5, 168.7) | 19.54 px, 153 um | 13.88 px, 108 um |
| r_pd4_2 (567, 344) | 20.18 px, 158 um | 18.42 px, 144 um |
| mzi_d3 second loop top | 19.59 px, 153 um | 19.60 px, 153 um |

Picture fits rms 0.06-0.26 px. An Euler (p 0.5) corner with the circle's 19.2 px tangent length has a 106 um minimum
radius and its apex sits 6.1 px from the vertex against 8.0 px for a 150 um circle: 1.9 px inside, which the fits
resolve. Crop: `FF/cmp_corner_tl1.png` (8x).
Fix (coordinator ruling): circular arcs at the measured radius on every resolved corner (list in question 2), 150 um
where the fit reads 143-158 um, tagged `[measured: circle fit R, rms]`; keep Euler / S-bends only where the picture
does not resolve the shape; then drop the 100 um floor class from `bends.exceptions` and re-derive the remaining
exceptions (3 x 3 MMI exits, tap-to-photodiode S-bends, filter-arm and MZM-arm S-bends) from measured offsets.

### F3 (medium) DC pads larger than drawn
Measurement: max-gradient edges on all 32 pads (north rows 23-29, south rows 504-510): width median 11.91 px (IQR
11.70-12.00), 93 um; half-level crossings give 12.9 px (101 um). North pad bottom edges at y 31.3 px (drawn 29.5); the
top edges are under the edge bundle (band ends at y 21.5). South pad top edges at y 502.8 (drawn 503.0); bottoms under
the south bundle. Crops: `FF/cmp_padsN.png`, `FF/cmp_padsS.png` (picture pads visibly wider than the drawn squares).
Fix: `pad_dc.size_px` [12.0, 12.0] (94 um; tag the width as measured, the height as measured to at least 10 px with
the rest under the edge bundle), north pad centres y 25.3 (bottom 31.3), south centres 508.8 (top 502.8).

### F4 (medium) MZM west electrode overdrawn by about 45 px
Measurement: colour along each arm (R-B of the brightest px, 3 px steps): west arm x 710-717: gold from y 199 to
285 (R-B 72-89), bare white guide y 163-196 (R-B 5-16), a short gold segment y 151-160; east arm x 724-731: gold y
160-238 (R-B 90-98), white y 250-280, gold again only where the pad 2 line crosses (283-292). So the electrodes span
about y 197-288 (west, 91 px, 710 um) and y 151-245 (east, 94 px, 734 um): equal within 3 px, as a symmetric
dual-drive MZM should be (p.3), and equal to the PM electrode (y 106-196, 90 px). Drawn: west 150-290.6 (140.6 px,
1098 um), east 150-245.6. Crops: `FF/cmp_mzm_el.png` (5x; white segment on the west arm between the splitter and the
gold), `FF/cmp_mzm.png`.
Fix: `placement.yaml mzm_ps1.y` [197.0, 290.6] (lead end at the pad 2 line unchanged); the gold segment at y 151-160
on the west arm stays undrawn with a specific withheld entry (identity not resolved).

### F5 (medium) 3 dB coupler (Input / PM) body misplaced; its tight output bend is an artefact
Measurement: row peaks across x 640-665: two separate guides at x 647-648 and 653-654 from y 328 up to 312 (the Input
guide joining from the west), one body y 264-300 (peaks 652 / 654), two outputs again from y 256 (x 650 and 657) to
the stub (x 648-649 at y 236-248) and the east branch (x 660-663 at y 252). Body about y 261-309 (48 px, 375 um);
drawn 257-320 (63 px, 492 um). The east output reaches the row y 247.6 by x 670-675; a circle fit of that bend reads
21.6 px (169 um, rms 0.58). The built 51-54 um corner (`bends.exceptions` cpl3 class) comes from the coupler face
placed at y 257. Crop: `FF/cmp_cpl3.png` (6x).
Fix: `cpl3` at [653.2, 285.0], `length_px` 48; r_c3_1 as a measured 150-170 um corner; c3_stub as an S-bend over
y 261-248; remove the `wg_(c3_stub|r_c3_1)` exception.

### F6 (medium) Right-facet aux inputs are angled spot-size converters, drawn as S-bends
Measurement: ridge centroids of both guides are straight from x 733 to the facet: aux 1 y 437.8 -> 433.1, aux 2 y
469.8 -> 465.0, slope -0.120 / -0.119 = 6.8 deg (close to the 7.4-7.9 deg of the left-facet converters); horizontal
west of x 733 (aux 1 at y 437.3-437.9, not 435.5, see F16). Fig. 1(c) draws two blue converter triangles at the right
facet at these guides (`FF/fig1c_2x.png`, right edge), the same symbol as the five on the left facet. The layout ends
both guides with an S-bend at 0 deg (`FF/cmp_rfacet.png`, 8x). The netlist calls them "Right-facet guide end" with
"any converter there is not resolved and not described".
Fix: straight guides at 6.8 deg from x 733 px to the facet, horizontal west of it; rename `fe_ai1/2` to spot-size
converters, aux inputs 1 and 2, source `[paper: p.4 Fig. 1(c) converter symbols at the right facet] [measured: 6.8 deg
guides x 733-774 px]`; taper plan view stays withheld. p.9 limits fibre coupling to the left facet; the right-facet
converters serve the auxiliary inputs used in characterization, which the text does not detail.

### F7 (medium) Edge bands are waveguide bundles
Measurement: at the west corners the north band fans into separate lines that reach the left facet over y 23-40 px
(x 14; 3-4 local maxima between x 14 and 34) and the south band over y 495-511 (x 14; maxima 497 / 501 / 504 / 508);
at the north-east corner about 4 lines fan down to the right facet over y 22-38 px (`FF/enh_corner_tl.png`,
`FF/enh_corner_tr.png`, 8x enhanced; `FF/nn_corners.png`). Along the run the band is saturated (north y 13-21, south
y 508-519, cut by the photo edge at the bottom). Fig. 1(c) draws both as bundles of about 4 grey lines, grey being
its waveguide colour, running along the north and south edges and curving to the facets at the corners
(`FF/fig1c_tl4x.png`). They are unconnected test or alignment waveguides, not described in the paper.
Fix: reclass in the netlist and params (waveguide bundles along the north and south edges, facet to facet, not in
the paper's circuit); draw them on the waveguide layer as about 4 guides per edge, `[estimate: 3-5 lines from the
corner fans and Fig. 1(c)]`, paths from the corner fans and the band envelope, as an unconnected block with its own
port allowlist; if the coordinator judges the count too uncertain, keep them withheld but with this identity and
the specific reason (line count along the run not resolved, band saturated).

### F8 (medium) Laser lead paths
Measurement: on `FF/cmp_tl1.png` / `FF/cmp_tl2.png` (5x) each lead to sections 1-3 of both lasers runs down from its
pad, takes a short 45 deg jog, runs horizontally at y 46-48 px (t07 48.7-50.0, t08 46.4-47.6, t09 about 46, t13 46-47,
t15 about 46), then turns down through a rounded corner onto the electrode. The build draws one straight diagonal
from y 38.5-40.5 to the landing point: at t07 x 256 the layout is at y 44.6 against 48.7; at t08 x 290, y 42.8 against
47.6 (4-5 px, 31-39 um). The t10 / t16 leads (horizontal at y 38.5 / 36.5, then down) match.
Fix: route t07-t09 and t13-t15 as down -> 45 deg -> horizontal at the measured row -> corner down at the landing x,
waypoints from `FF/cmp_tl1.png` / `FF/cmp_tl2.png`.

### F9 (low) Scale: die lines are one-sided
Measurement: the photo is cut by the panel at x 775.5 (page white from source column 1702) and at y 519.5 (white from
source row 1312); the top and left edges show the yellow edge line at y / x 7.5-11. No edge line is seen at the right
or the bottom: at the south-east corner (x 770) rows 512-518 are dark die surface up to the cut. So width >= 767 px and
height >= 511 px, i.e. <= 7.82 um/px on both axes; "518.5-522" and "774.5-779" in `scale.yaml` are beyond the photo.
A lower bound: if the south pad row is inset like the north row (pad centre 16.5 px from the edge line), the height is
about 515.5 px, 7.76 um/px. 7.81 stays inside 7.74-7.88; effect on placement under 3 px across the die.
Fix: record both die lines as upper bounds on um/px, add the pad-row symmetry line (estimate), say in `die_px` and
chip.yaml `scale_note` that the right and bottom edges are photo cuts.

### F10 (low) Electrode widths and the RF-line FWHM note
Measurement (max-gradient, G / R channels): MZM west 3.61 / 4.23 px, east 3.23 / 4.06, PM 3.14 / 4.11 px: 25-33 um;
drawn `phase.electrode_width` 20 um [estimate 10-30]. RF-line FWHM 4.16-4.47 px, not "about 5.5 px" as params.md and
cells.yaml say; the drawn 30 um is right on the max-gradient reading.
Fix: electrode width 28 um `[measured: 25-33 um]`; correct the FWHM note.

### F11 (low) RF pad numbering wording
The die has, south to north, the pads to PD 4, the west MZM arm, the east MZM arm and the PM. Fig. 1(b) draws RF pad 1
(PD 4) at the top and pad 4 (PM) at the bottom, so the die order is the reverse of the drawing; the numbering follows
the functions (pad 1 PD 4 from Fig. 1(b), pads 2-3 MZM from p.9, pad 4 PM from Fig. 1(b)), which is right. Which MZM
arm is pad 2 and which pad 3 is not fixed (Fig. 3(a) draws pad 2 on the upper arm of a schematic). The netlist source
says "[measured: ... numbered in the same order on the die (south to north)]".
Fix: "numbered by function from Fig. 1(b) and p.9; on the die they run south to north; the arm of pads 2 and 3 is
[assumed]".

### F12 (low) Pad 3 RF line bump shape
The bump at x 733-743 px is a rounded omega (semicircular top, about 5 px across) on `FF/cmp_mzm_el.png`; drawn as a
trapezoid with sharp corners. Fix: two arcs with the measured top y 234.5.

### F13 (low) Logo glyphs filled
"VLC" and "PHOTONICS" are hollow outlines (stroke about 1 px) on `FF/cmp_logo.png`; drawn as filled default-font
glyphs (documented in `marks.yaml`). Fix optional: outline the glyph region (glyph minus its inward-sized copy,
split to avoid holes).

### F14 (low) Laser section roles in params.md
p.6 (Fig. 3 caption) and p.7 name a phase shifting section (PS) of TL 1 tuned 0-150 uA. The netlist source cites it;
params.md says "section functions not stated". Fix: "a phase section is stated (p.6 Fig. 3 caption, p.7); which of
the four electrodes it is, and the other sections' roles, are not stated".

### F15 (low) Unlisted dots on the lower-arm heater leads
Bright yellow dots on the two leads at (361.5, 256), (388.5, 263), (361.5, 280.5), (388.5, 285.5) px
(`FF/cmp_armheat.png`); no waveguide crosses there on the picture or in the layout. Fix: list as withheld marks
with the measured positions, identity not resolved.

### F16 (low) Small route offsets
Aux input 1 row y 437.3-437.9 px at x 690-730, drawn on mzi_mmi2.o3 near 435.5-436; 2 x 3 MZI verticals at y 455-460
read x 472.5 (r_ai2_3) and 476.0 (mzi_lo1), drawn 471.0 / 474.0; r_in_2 north-east vertical x 572.2, drawn 574.0
(r_pd4_2 at 566.2 is right). Fix: move the waypoints.

## Electrical regions of the die

| Region | Picture | Build | Ruling |
|---|---|---|---|
| North pad row (16) | 16 pads, 11.9 px wide; t11, t12 no lead | drawn, 10 x 9 px | drawn; size F3 |
| North leads to heaters (t01-t06) | 6 leads, 27-34 um | drawn 10 um | F1 |
| North leads to lasers (t07-t10, t13-t16) | 8 leads | drawn; 6 with wrong path | F1, F8 |
| South pad row (16) | 16 pads; b10-b14 no lead | drawn | size F3 |
| South leads (b01-b06 bus, b07-b09 PDs, b15-b16 MZI heater) | 11 leads | drawn 10 um | F1 |
| RF column (4 pads, lines) | round pads 13 px, lines 31-38 um | drawn 13 px / 30 um | correct; numbering wording F11; bump F12 |
| MZM electrodes | west y 197-288, east 151-245, 25-33 um | west 150-290.6, east 150-245.6, 20 um | F4, F10 |
| PM electrode | y 106-196 | 108-200.3 | correct; width F10 |
| Laser section electrodes (2 x 4) | as drawn | drawn | correct |
| Strips between laser sections 3 and 4 | thin line at the electrode bottoms, x 357-382 / 548-572.5 px | withheld | acceptable: whether it joins two separately padded sections is not resolved, drawing it on a conductor would short them; could go on a non-conducting mark layer |
| Blue patches at laser east ends | blue on the guide at x 381-401 / 572-592 px | withheld | acceptable; Fig. 1(c) draws the laser rows on a blue band that extends past the last electrode, so the reason can say "end of the laser's blue region in Fig. 1(c), function not stated" |
| Heaters (6 RAMZI + 1 MZI) | lead pairs, strip visible | drawn | correct (strip and contacts [assumed]) |
| PD contacts (PD 1-4) | gold contacts | drawn | correct |
| Substrate (n-side) return | not on the picture | withheld | correct |
| Dots on lower-arm heater leads | 4 dots | not listed | F15 |
