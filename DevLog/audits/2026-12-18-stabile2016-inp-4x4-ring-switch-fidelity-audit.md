---
title: "Fidelity audit: stabile2016-inp-4x4-ring-switch"
date: 2026-12-18
mode: fresh-context, read-only (skill step j, fidelity lens)
---

# Fidelity audit: stabile2016-inp-4x4-ring-switch (2026-12-18)

Chip `pic_layouts/chips/stabile2016-inp-4x4-ring-switch/`. Source: R. Stabile, P. DasMahapatra and K. A. Williams, "4 x 4 InP Switch Matrix
With Electro-Optically Actuated Higher Order Micro-Ring Resonators", IEEE PTL 28(24), 2874 (2016), read in `references/stabile2016/text.md`
(pp.1-4), `img_p01_1.png` (Fig. 1(a)-(c) element drawings), `img_p02_1.png` (Fig. 2(a) mask drawing, Fig. 2(b) photograph); `img_p03_*` and
`img_p04_*` are spectra, colour maps, BER and time traces (no layout content). Audited: `outputs/layout.gds`, the LVS manifest and `report.md`,
`netlist.yaml`, `netlist_gen.py`, `config/`, `cells/devices.py`, `blocks/geo.py`, `params.md`, `chip.yaml`. Nothing rebuilt, edited or committed.

Method: harness `render --die-compare` and `--compare` at 4x (west, north-west, north, east, south-west, south-east) and 8x `--no-grow` (east
fan); a red-minus-grey map of the drawing with the GDS M3 outline rasterized in picture px (6-8x crops); a metal mask comparison (picture red
mask against the GDS M3 raster, distance transforms per region); a ridge follower on the red map for fan tracks; RGB 10-14x crops of the
calibration boxes and the tap photodiodes; column and row profiles of Fig. 1(b) and 1(c); a net-label probe on the GDS M3 islands; a graph walk
of the netlist. Scripts and figures: scratchpad `stab_fid/`.

## Verdict

Pass after F1-F3. No high finding. Every stated count (16 elements, three racetracks each at 1305.02 um, 48 electrodes, 8 SOAs of 500 um, 850 x
250 um pitch, 4 x 4.6 mm cell), the element topology of Fig. 1, all 72 pads (positions within 1 px), the lane paths, the output-line and
column assignment, the 16 photodiodes at the 16 PIN labels and the scale agree with the paper and the mask drawing. The three medium findings:
the calibration circuits are withheld although 12x crops resolve their guide topology (F1); the electrode fan tracks follow one generic S
profile and sit up to 13 px (117 um) off the drawn tracks (F2); three short metal stubs at the tap photodiodes are neither drawn nor listed (F3).

| Id | Severity | Finding |
|---|---|---|
| F1 | medium | Calibration circuits withheld as "lines and joins not resolved"; 12x crops resolve a single racetrack add-drop ring of the element design with a folded input guide and a hooked termination |
| F2 | medium | Fan tracks (above row 1, below the calibration boxes) drawn with one generic trapezoid-slope profile; 20 % of the drawn fan metal lies more than 2 px from the layout, maximum 13.4 px (column 4 east fan) |
| F3 | medium | Short vertical metal stubs under the tap 1-3 photodiode arrows (about 26 x 90-115 um) not drawn and not listed |
| F4 | low | Electrode length 466 um rests on a Fig. 1(c) scale of 1.25 um/px; the horizontal extent of the racetracks gives 1.20 um/px, at which the electrode is 448 um = the stated 450 um coupler |
| F5 | low | Deep-etch transition windows missing on the vertical arm of the drop-guide 90 deg bends (Fig. 1(a) shades both arms) |
| F6 | low | Crossing plan view tagged "not resolved (1 px)"; Fig. 1(a) / 1(c) at about 1.2 um/px show a plain 90 deg intersection |
| F7 | low | Withheld notes in the manifest carry coordinate shorthand ("x c-37 to c+41 px") |
| F8 | low | Cell-ID reason: the photograph shows a framed, bright text block at the same place (illegible) |

## Stated values against the build

| Paper value | Locator (opened) | Build | Result |
|---|---|---|---|
| 4 x 4 crosspoint, 16 identical third-order elements on 4 rows x 4 columns | p.1 Abstract; p.2 Sec. II | 16 `sw<i><j>_ring` (stated_counts pass) | pass |
| Input bus left to right, output bus vertical on the right; couplers to the switching elements | p.1 Sec. II, Fig. 1(a) | bus at y 0; drop guide b over ring 3, folded through a 180 deg bend into a, out north; rows 2-4 receive the column bus from the south through the crossing (Fig. 1(a) right crop: 4 left U-bends, 3 right U-bends, two 90 deg bends) | pass |
| Three racetracks, circumference 1305 um, FSR 62.5 GHz; four tapers and two bends per ring | p.1 Sec. II; p.3 | 1305.02 um (guards); taper / S-bend split see F4 | pass |
| Directional couplers 450 um, two 2 um guides; gaps 1.1 um (bus) and 1.56 um (ring-ring) | p.1-2 Sec. II | coupler 450 um, gaps as stated | pass |
| 20 um deep-etched whispering-gallery bends; deep etch shaded in Fig. 1(a) | p.1 Sec. II, Fig. 1 | WGM bends r 20 um, DEEP windows from Fig. 1(c) | pass; F5 |
| Three electrodes per element on the four couplers: one on each outer coupler, the third on the two inner arms | p.2 Sec. II, Fig. 1(c) | e1 117.5-165 um (coupler 4), e2 31-102.5 (couplers 2, 3), e3 -35-15 (coupler 1); Fig. 1(c) profile: E1 y 615-650 px, E2 666-724, E3 738-773, guide lines 607 / 640.5 / 676 / 711 / 747 px | pass; length F4 |
| 48 control electrodes, tracks to the chip edges for wire bonding | p.2 Sec. II, Fig. 2(a) | 48 electrodes, 48 tracks, all on pads | pass |
| 850 um horizontal, 250 um vertical pitch | p.2 Sec. II | lattice exact | pass |
| SOAs 500 um after each input-output port (8) | p.2 Sec. II | 8 SOAs, metal boxes x 143.5-200.5 px = 495.6 um | pass |
| Single generic cell 4 x 4.6 mm2; calibration and monitoring circuitry | p.2 Sec. II | die 4598 x 3993 um; taps and 16 photodiodes drawn; calibration circuits withheld | F1 |
| 6 dB/cm, 0.2 dB taper and bend, 1.7 dB per ring | p.2-3 | params.md only | pass |

Scale: three stated lines (column pitch 97.78 px, row pitch 28.84 px, cell frame 528.85 px) intersect at 8.68-8.71 um/px; I re-derived the
column pitch from the scale.yaml bend and bus positions (three steps, 0.15 px spread). Pad pitch 23.02 px from the 22 measured top-row pads
(160.5-644 px). Accepted.

Lanes end to end: walking the 96 optical connections (ring o1/o2/o3/o4, crossings o1-o3 / o2-o4, tap o1-o2-o3, SOA o1-o2), each input facet
reaches all four output facets and the 16 photodiodes; the only open optical ends are the four tap hooks (`tap<j>.o4`, terminations, as drawn).
Output j is column j: output line 1 (189.65 px) turns south at 236.3 px into column 1 row 1, lines 2-4 at the column 2-4 turns (4x crops). Tap
before SOA on the way out (tap 213-231 px east of the SOA box), as the drawing shows.

## Placement

Die compare and 4x overlays: rings, buses, crossings, vertical buses, output lines, tap loops, photodiode arrows, SOA boxes, the eight east
pads and the calibration routes A1-A8 within 1-2 px. Pads by row profile: top outer 22, top inner 9, bottom inner 11, bottom outer 22, east 8 =
72; every pad the profile resolves (the PIN-labelled pads are masked by their black text) lies within 0.5-1 px of the drawn centre. Metal mask
comparison (picture red mask against the GDS M3 raster): in the lane band (y 200-330 px) p99 distance 2 px both ways; in the fans see F2.
Track order spot check on column 4 (net-label probe plus ridge follower): the lead at 613.5 px reaches the column 4 direct track at 586.6 px
(`sw14_e1`), the lead at 605.7 px descends to column 3 lane 5 (`sw23_e3`), the inner pad at 632 px to lane 1 (`sw14_e2`); all as built.

## Electrical regions of the mask drawing

| Region | Status | Check |
|---|---|---|
| 72 pads in five groups | drawn | counts and positions as above |
| 48 coupler electrodes (three bands per element) | drawn | over their couplers per Fig. 1(c); length F4 |
| Electrode strips east of each element and five vertical lanes per column | drawn | lane band p99 2 px |
| Direct tracks (row 1 electrode 1 up, row 4 electrode 3 down) | drawn | at c+20.5 / c-8.2 px |
| Fan tracks above row 1 (y 106-194) and below the calibration boxes (y 338-384) | drawn, shape generic | F2 |
| 8 SOA metal boxes and their tracks (soa_in1-4 and soa_out1-4 leads) | drawn | 4x overlays west and north-west |
| Tap photodiode tracks (4) and their arrow tips | drawn | within 2-3 px |
| Metal stubs under the tap 1-3 arrows | not drawn, not listed | F3 |
| East through-port photodiodes on the PIN pads (4) | drawn | arrow tips 630-631 px |
| Calibration photodiodes (8) and their tracks to the lower pads | drawn | 4x overlay south-west / south-east |
| East pad tracks (column 4 lanes 3-5, bottom lane 5) | drawn | 8x crop |
| High-speed lines | none on the die | electrodes are lumped DC/ns-switched pads (p.4 Fig. 6, switching limited by the drive electronics); no transmission line drawn on the mask |

Active devices: every electrode band covers its coupler (element cell), SOA metal over every SOA guide, photodiode contact over its active box.

User-facing text: component names are plain words ("Guide, input SOA 1 to element 1x1", "Track, input SOA 1"); no decision ids, DevLog
references, local paths, `cmp_` or `lit:` tokens in the manifest or chip.yaml (grep); only F7.

## Rulings on the five questions

1. Panel (a) for placement, panel (b) qualitative: keep. Panel (a) is the design drawing with 1-px line work; panel (b) is a blurred oblique
   photograph with glare. Panel (b) agrees in arrangement (pad rows, inner pad rows with gold frames, the west SOA bars, four element blocks)
   and adds one item: a framed text block at the Cell-ID position (F8). No placement value should come from it.
2. 13 withheld items. Facets (8): keep; the drawing runs every port guide straight to the green frame with no angle, flare or converter at
   8.7 um/px. Calibration circuits (4): the drawing resolves the guide topology (F1); draw them or rewrite the reason. Cell-ID text: keep
   withheld (a label of the generic cell, illegible on the photograph); update the reason (F8).
3. Pad pitch: not stated; it is measured (22 pad centres, 23.02 px = 200.2 um at the pitch scale). The "200 um" in scale.yaml is an assumed
   standard used only as a consistency line, correctly marked; it carries no weight. Keep; optionally add "the drawn pitch is measured, not
   assumed" to the evidence note.
4. Tap gap 1.1 um [assumed] (not stated, sub-pixel): keep. Tap coupler length: measured (213-231 px, 157 um), correctly tagged. Crossing: the
   plan view is resolved by Fig. 1 as a plain 90 deg intersection (F6); arm length 10 um is irrelevant to it. SOA stripe width 2 um [assumed]:
   keep; the drawing shows only the metal box.
5. Only the deep-etch windows drawn (no shallow-etch layer): keep; the paper says shallow etch "for most of the optical circuitry" and the one
   core layer represents it. Complete the windows on the vertical arms of the 90 deg bends (F5).

## Findings

### F1 (medium) Calibration circuits: the drawing resolves their topology

Locator: netlist `cal1`-`cal4` `withheld` ("the lines and their joins are not resolved at 8.7 um/px"), params.md Withheld, placement.yaml `cal`.
Boxes (px): column 3 x 427-517, y 300-345; column 4 x 525-615, y 300-345 (RGB 12x crops `cal3rgb.png`, `cal4rgb.png`), column 1 x 228-322.

Evidence (column 4; column 3 identical): the vertical output bus at x 608-610 px comes down from row 4 and turns west at y 314 into line 1;
line 1 runs west to x 531 and joins line 2 (y 319.5) through a left 180 deg bend; line 2 runs east and turns south at x 607-608 into the east
output. A racetrack sits between line 2 and line 3 (y 324.5): left U-bend at x 531 and right U-bend at x 603-606 between y 320 and 325. Line 3
continues west of the ring and turns south at x 530 into the west output; its east end bends south at x 605 and hooks back west at y 333 (to
x 589), a termination. The lines span x 531-606 (column 3: 432-506), the same x extent as the ring bends of the elements above (scale.yaml:
left ring bends 432.5 / 530.5, right 504.5 / 602.0 px), at the element line pitch of 5 px (44 um). Reading: a first-order add-drop racetrack
of the element design, input from the south end of the column bus, through port to the east photodiode, drop port to the west photodiode,
drop guide terminated by a hook. Pale segments at both ends of line 3 (x 535-545 and 590-600) are the deep-shallow transitions seen on the
element arms.

Fix: draw each calibration circuit from the element cell's parts: one racetrack (circumference 1305 um and gaps 1.1 um [assumed: same design
as the switch elements]), the folded input guide (line 1 + 180 deg bend + line 2), the through turn south, the drop guide with its west turn
and east hook; tag topology `[measured: Fig. 2(a) 12x crops]`; keep `cal<j>` as the block with ports o1 / o2 / o3 and add the ring as an
instance (or a `count`ed sub-instance). If the coordinator keeps them withheld, replace the reason with the reading above and "drawn as a
box because the ring dimensions are not stated".

### F2 (medium) Fan tracks follow a generic profile, not the drawn curves

Locator: `blocks/geo.py` `_s_curve` (one trapezoidal slope profile for every track between `fan_top` / `fan_bot` y limits), placement.yaml
`electrodes.fan_top`, `fan_top_col4`, `fan_bot`; params.md "each track traced from its pad to its electrode".

Evidence: picture red mask against the GDS M3 raster. Top fan (y 106-196): 20.0 % of the drawn metal lies more than 2 px from layout metal, p99
8.9 px, maximum 13.4 px; bottom fan (y 336-386): 19.6 %, p99 7.6, maximum 9.8; lane band (y 200-330) 0.4 %, maximum 6 px. Largest regions (px):
x 614-652, y 118-158 (13.4 px, column 4 east fan: the tracks from the lead at 651.6 px and the inner pad at 632 px stay vertical to y about 120
and then slant, the build slants them from y 106; ridge trace of the 651.6 track: y 127 at 645.6, y 137 at 636.5, y 147 at 624.5, build about
10-13 px west); x 470-506, y 129-159 (10.0); x 369-411, y 133-164 (9.8); x 487-498, y 330-349 (9.8); x 338-348, y 331-353 (8.6). Track order
is right where checked (spot check above); only the shape is off. At 30 um track width and 4.5-5.3 px lane pitch these are real visible
deviations, not blur.

Fix: trace each fan track's centre line with the ridge follower the builder already used for the leads (step 1 px, window +-1.5 px, restart
at each crossing-free segment), store per-track polylines in placement.yaml (as `leads` are stored), draw them with smoothed corners; recheck
with the mask comparison (target: maximum under 3 px, fewer than 5 % of picture fan metal over 2 px). If not traced, retag the fan shape
`[estimate: generic S profile, up to 13 px off the drawing]` in params.md and correct "each track traced".

### F3 (medium) Metal stubs at the tap photodiodes

Locator: tap photodiode arrows (placement.yaml `taps.arrow`); RGB 14x crops `tap1rgb.png`, `tap2rgb.png`, metal comparison blobs.
Boxes (px): tap 1 x 228-232, y 167-180; tap 2 x 219-223, y 139-150; tap 3 x 213-218, y 113-121 (picture metal 8.5-10 px from any layout
metal). Each is a short vertical red bar, about 3 px wide (26 um) and 9-13 px long (80-115 um), running south from the arrow tip, inside the
tap loop. Tap 4 (arrow heading north at 198, 81 px) has none. They are on the red metal layer of the drawing, so the skill rule applies:
drawn, or withheld with a specific reason.

Fix: draw each stub as M3 at its measured box on the photodiode's net (`pin_tap<j>`, joined to the photodiode contact at the arrow tip),
tagged `[measured: Fig. 2(a) 14x]`, or list them in params.md Withheld as "metal bar under the tap 1-3 photodiode arrows, function not stated
(second contact or contact extension)". Recommend drawing them on the photodiode net.

### F4 (low) Electrode length and the Fig. 1 scales

Locator: cells.yaml `electrode.length_um` 466 [measured: Fig. 1(c), 373 px] and header "0.32 um per px on Fig. 1(b), 1.25 um per px on
Fig. 1(c)"; `ring.taper_um` / `sbend_um` comments.

Evidence: Fig. 1(c) profiles: electrodes x 195-568 px (373 px); racetrack outer bend apexes x 118-644 px (526 px); guide lines 35.1 px apart.
The model's outer racetrack width is 2 x 294.84 + 2 x 21 = 631.7 um, so the horizontal scale is 1.201 um/px; the line pitch (44 um) gives
1.254 um/px, 4 % apart (the drawing is not isotropic). On the horizontal scale the electrode is 448 um, the stated coupler length, and the paper
places the p+ contact "throughout the length of the directional couplers" (p.2). The shaded transition boxes along each arm on Fig. 1(c) are
about 37.5 px (45 um), which supports the 44.1 um taper; the stated split "48 and 28 px at 0.32 um/px" (15 and 9 um) does not, so the taper /
S-bend split is fixed by the circumference and the shaded length, not by those px values.

Fix: electrode length 450 um `[paper: p.2 contact along the 450 um couplers] [measured: Fig. 1(c) 373 px at 1.20 um/px from the racetrack
width]`; header: "Fig. 1(c) 1.20 um/px horizontal (racetrack width), 1.25 vertical (line pitch)"; taper comment: "deep-shallow transition 45 um
(shaded length on Fig. 1(c)); S-bend takes the rest of the 69.84 um per end". The mask drawing cannot separate 450 from 466 (26.0 vs 26.8 px).

### F5 (low) Deep-etch windows on the vertical arms of the 90 deg bends

Locator: `cells/devices.py` `ring_element` (windows on the horizontal side only: `box(xd - R - t, yb - hw, xd - R, yb + hw)` and the a-side
equivalent). GDS `ring3` DEEP: windows end at y 116 below the b turn and start at y 167 above the a turn. Fig. 1(a) right crop: shaded boxes
on the vertical arm below the b bend (about 37 px, 45 um) and on the output bus above the a bend.

Fix: add `box(xd - hw, yb - R - t, xd + hw, yb - R)` and `box(xd - hw, ya + R, xd + hw, ya + R + t)` (and the row 1 north turn at `xo`), minus
the core.

### F6 (low) Crossing plan view

Locator: cells.yaml `ring.crossing_arm_um` and `devices.crossing` docstring "[assumed: plan view not resolved]"; params.md Assumed values.
Fig. 1(a) ("WG crossings", right crop) and 1(c) show the vertical bus crossing the input bus as a plain perpendicular intersection of two
guides at about 1.2 um/px, with no MMI, taper or widening. Fix: retag "plain 90 deg crossing of two 2 um guides [measured: Fig. 1(a), 1(c)];
arm length 10 um [assumed]".

### F7 (low) Coordinate shorthand in user-facing notes

Locator: netlist `cal1`-`cal4` `withheld` text, shown in the manifest ("circuit in the box x c-37 to c+41 px, y 312-334 px below row 4 ...").
"c" is undefined for a reader. Fix (if F1 is not drawn): "below row 4 of column j, about 680 x 190 um: ...". Same for `cell_id` ("about
(548-580, 168-174) px" -> "between columns 3 and 4 above row 1").

### F8 (low) Cell-ID reason

Locator: netlist `cell_id` withheld reason "layer not known". The photograph at about (1205-1240, 160-180) px of `img_p02_1.png` (relative
position 0.82 / 0.35 of the die against 0.79 / 0.33 on the mask) shows a framed bright text block, illegible. Fix: "cell label of the
generic cell; on the photograph a bright framed text block at this place, text illegible; not drawn".

## Not findings (checked)

- Element topology: Fig. 1(a) 4 left U-bends (ring 1-3 and the b-to-a fold) and 3 right U-bends, b turning south and a turning north at the
  output bus, input bus straight through the crossing; row 1 drop turning north 36.5 px west of the ring centre (4x crops, all four columns).
- Electrode assignment: E1 over coupler 4, E2 over couplers 2 and 3, E3 over coupler 1 (Fig. 1(c) bands and guide lines); tracks east of the
  bands at the strip heights.
- Tap topology: loop from the tap guide's west end to the arrow above its own output line, coupler 18 px, east-end hook as termination; the
  light runs west, so the hooked end is the unused port.
- Photodiode count 16 = 4 tap + 4 through-port + 8 calibration, matching the 16 PIN labels (4 top, 4 east, 8 bottom).
- Column 4 lanes at 36-54 px from the column centre: picture peaks at 587 (direct), 602-615 px at y 175-185, as built.
- Fig. 1(b): guides 6-7 px wide (2 um at 0.32 um/px), adjacent arms 13 px (4.2 um) apart at the bends: end pitch 4 um confirmed.
- Photograph extras not on the mask drawing (a small text near the lower west corner): not part of the drawn design; not required.
- Optical continuity, stated counts, nets: report.md 0 strict findings, 72 nets matched, 16 / 48 / 8 counts pass.
