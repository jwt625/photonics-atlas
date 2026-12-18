# Parameter sheet: silicon seven-core, two-wavelength, polarization-diversity receiver (Doerr and Taunay, 2011)

Paper: C. R. Doerr and T. F. Taunay, "Silicon Photonics Core-, Wavelength-, and Polarization-Diversity Receiver", IEEE
Photon. Technol. Lett. 23(9), 597 (2011), doi:10.1109/LPT.2011.2118748, 3 pages. License as printed (p.1): "1041-1135/$26.00
© 2011 IEEE". Fabrication: Institute of Microelectronics (acknowledgment, p.3).

Tags: `[paper: p.N ...]`, `[atlas: component_id]`, `[measured: ...]` (image px of `references/fig4_deskew.png`, origin top
left, y down), `[estimate: range]`, `[assumed: reason]`. Scale 4.028 um/px. Full per-value tags: config/cells.yaml (um),
config/placement.yaml (px), config/scale.yaml.

## Figures

| Figure | Embedded image | Use |
|---|---|---|
| Fig. 4, p.2, photograph of the PIC, "Chip size is 4.0 mm x 1.5 mm" | img_p02_1.png, 1025 x 464 px, no scale bar | die picture: placement, metal, pads, heaters |
| Fig. 3, p.2, "Complete waveguide layout", with grating inset and a 4.0 mm arrow | img_p02_2.png | guide shapes: stack, MZI arms, couplers, photodiode tapers; grating offsets from the inset |
| Fig. 2, p.2, "Schematic of the receiver" | img_p02_4.png | topology check: 7 gratings, 7 TE and 7 TM MZIs, 14 PDs |

## Die picture and frame

| Item | Value | Tag |
|---|---|---|
| Working picture | 1025 x 464 px, the embedded photograph turned 0.25 deg counter-clockwise about its centre by picture.py (one bicubic resample, white fill) | [measured: the pad rows and the capacitor bar edge are level after the turn to 0.06 deg] |
| Die outline | x 4.15-1020.45 px, y 38.0-420.6 px | [measured: half-intensity edges] |
| Orientation | as published: fibre tilted toward the right, TE light runs west, TM east | [paper: p.2 Sec. II] |
| Pixel convention | x_um = x_px * s, y_um = (464 - y_px) * s | |

## Scale (no scale bar)

| Line | px | physical | implied um/px | Use |
|---|---|---|---|---|
| Lower pad pitch (29 pads, rms 0.2 px) | 31.03 | 125 um [paper: p.2 Sec. II] | 4.026-4.030 | primary |
| 4.0 mm arrow of Fig. 3, through the drawing-to-photo PD pitch ratio 0.9764 | 989 | 4.0 mm [paper: p.2 Fig. 3] | 3.99-4.09 | agrees |
| Die height | 382.6 | 1.5 mm [paper: p.2 Fig. 4 caption] | 3.79-4.05 (3.92 at 1.5 mm) | agrees only through the rounding allowance |
| Die width | 1016.3 | 4.0 mm [paper: p.2 Fig. 4 caption] | 3.886-3.984 | disagrees, not used |

Used: 4.028 um/px, range 4.01-4.05 (widened for the turn and pad-edge blur). Open disagreement: at the pad-pitch scale the
die outline is 4.09 mm wide against the stated 4.0 mm (2.3 percent); at 4.0 mm the pad pitch would be 121-124 um. The
stated pitch is kept. The height reads the same way: 382.6 px = 1.54 mm, 2.7 percent over 1.5 mm. Width and height together
prefer 3.92-3.94 um/px, so the photograph outline is 2.3-2.7 percent over the caption in both directions, a uniform ratio rather
than a dicing margin. The pad pitch (125 um, the probe standard the text states) and the Fig. 3 arrow (4.0 mm across the outer
U-turns, not the die edges) are kept; no scale change.

## Stated values

| Quantity | Value | Tag |
|---|---|---|
| Function | 7-core fibre, 2 CWDM channels per core, polarization-diverse; 14 signals received | [paper: p.1 abstract] |
| Chip size | 4.0 mm x 1.5 mm | [paper: p.2 Fig. 4 caption] |
| Gratings | 1-D, 220 nm Si, 15 grooves, pitch 770 nm; TE couples to the left, TM to the right; fibre tilted 10 deg to the right | [paper: p.1-2 Sec. II] [atlas: cmp_lit_doerr2011b_mcf_pol_div_gc] |
| Groove depth | 170 nm as fabricated (deeper than desired) | [paper: p.2 Sec. III] |
| Guides at the gratings | 11 um wide, 1.4 um gap | [paper: p.2 Sec. II] |
| Guide width | 1.3 um for most of the circuit; 0.6 um before and after the MMI couplers | [paper: p.2 Sec. II] |
| Demultiplexers | MZIs, two-channel CWDM, 20 nm spacing; TE (left) and TM (right) designed differently; thermo-optic phase shifters | [paper: p.2 Sec. II] [atlas: cmp_lit_doerr2011b_mzi_demux_te] [atlas: cmp_lit_doerr2011b_mzi_demux_tm] |
| Channels | 1491 and 1511 nm | [paper: p.2 Sec. III] |
| Photodiodes | 14, Ge on Si, 8 um x 21 um x 0.85 um; each gets TE from the left and TM from the right | [paper: p.2 Sec. II, dimensions read from the page render] [atlas: cmp_lit_doerr2011b_ge_pd] |
| Electrical | GSG high-speed connections at 125 um pitch; on-chip bias tees | [paper: p.2 Sec. II] |
| Figure labels | "Thermooptic phase shifter", "PD Bias", "Capacitor" | [paper: p.2 Fig. 4] |
| Fibre lattice | cores on a triangular lattice, lattice rotated so the 7 cores are evenly spaced across the guides | [paper: p.1 Sec. II, Fig. 1] |

Not stated: MMI widths and lengths, arm path differences, heater width and length, metal layers, pad sizes, via plan,
photodiode contact plan, bend radii, guide spacing outside the grating stack.

## Measured on the photograph and on Fig. 3 (um at 4.028 um/px)

| Quantity | Value | Tag |
|---|---|---|
| Grating stack | centre (518.5, 265.0) px; plateau 290 um, tapers 230 um (11 to 1.3 um) | [measured: Fig. 3] |
| Grating offsets along the guides | +7.31, -29.4, +36.7, 0, -36.9, +29.2, -7.31 um (guide 1 to 7, + toward TM) | [measured: Fig. 3 inset, 0.3848 um per inset px]; the stated lattice gives +7.30, -29.1, +36.5, 0, -36.5, +29.1, -7.30 |
| TE MZI | 2 x 2 length 125, 1 x 2 length 42, couplers 442 apart; upper arm 49 north, lower arm 69 south (drawn 67, see below); heater 175 | [measured: photograph and Euler S-bend fits on Fig. 3] |
| TM MZI | 2 x 2 length 89, 1 x 2 length 35, couplers 417 apart; upper arm 48.7 north, lower arm 66.1 south (drawn 65.1, see below); heater 171 | [measured: same] |
| MZI rows | TE 2 x 2 centres x 184.97 + 33.2 (k - 4.5), y 100.32 + 26.47 (k - 1) px; TM x 860.4 - 33.32 (k - 4), y 101.05 + 26.32 (k - 1) px | [measured: fits of rows 2-7] |
| Output lanes | 14 lanes, y 350.36 - 5.154 (j - 7.5) px; U-turns at the die edges | [measured] |
| Lower pads | 29 GSG pads, 103 x 86 um, centres 83.97 + 31.03 i px | [measured] |
| Upper pads | 14 heater pads and 2 corner pads (PD Bias), 101 x 80 um | [measured] |
| Leads, bars, bias lines | heater leads 35 um, return bars 36 um (TE 38.7 deg, TM 141.7 deg), bias lines 37 um | [measured] |
| Capacitor | upper-metal bar (80.5-957.4, 283.5-306.0) px over a lower-metal plate seen as dark frames at both ends and tabs above each bias line | [measured] |
| Heater contacts | via dots 1.5-2.5 px north of the arm at each heater end; drawn as an 8 um tab, residual 0.5-1.5 px | [measured] |
| Smallest drawn bend | 30.0 um centre-line radius (fan corners); the bend check reads 29.35 um (TM guide 7 fan) from the polygon | [measured: build] |
| Bend floors in the checks | 30 um project floor (fan corners); 40 um for the output U-turns and lane corners; 75 um for the arm S-bends (drawn 80.2-82.9 um, read up to 6.4 percent low) | [measured: build] |
| Grating grooves | 15 white grooves 4.7-5.8 px wide (mean 5.41 px) at a 10.41 px period on the Fig. 3 close-up (drawing x 145-296 px): duty 0.52 (0.45-0.56), drawn 0.40 um of the 0.77 um period | [measured: Fig. 3 close-up, half-intensity edges] |

## Wiring traced on enhanced crops

- Each photodiode: south contact -> signal taper -> signal pad of its GSG triple; north contact -> bias line -> tab of the
  bias plate (via) -> bias plate -> via squares at both plate ends -> vertical bias lines -> corner pads (PD Bias).
- Ground pads: leads up to the capacitor bar; the bar is the ground electrode of the bias tees.
- Heaters: one end of each lower arm heater goes through a lead to its own upper pad; the other end sits under the diagonal
  return bar, which ends on the corner pad. The heater return and the photodiode bias are therefore one net (both corner
  pads feed the bar and the vertical bias line). [measured]

## Assumed (not resolved at 4 um/px)

MMI width 6 um (self-imaging lengths near the measured 125 and 42 um), port offset, 15 um tapers, the 3 to 6 um output
S-bend; photodiode silicon body 25 x 16 um and its contact and via plan; pad openings (5 um
inset); heater width 8 um (estimate 6-12); vias at heater ends, with the heater tab 1 um past each via; the bias plate taken as the bar outline.

## Drawn but not fitted

- Arm path difference [estimate]: a two-channel demultiplexer with 20 nm channel spacing (p.2) has a 40 nm free spectral
  range, so the path difference is lambda^2 / (40 nm x n_g) = 1.501^2 / (0.040 x n_g) = 56.3 um / n_g at 1.501 um (the mean
  of the 1491 / 1511 nm channels, p.2). Group index of a 1.3 x 0.22 um silicon guide in oxide at 1.501 um (effective-index
  method): about 3.78 TE (3.7-3.95), 4.15 TM (4.0-4.2). Target 14.9 um TE (14.3-15.2), 13.6 um TM (13.4-14.1). The arm
  fits gave 17.27 / 14.72 um (implied n_g 3.26 / 3.83); the difference changes by 1.15 um per um of lower-arm offset and the
  fits read the offset to about half a photograph px (2 um), so the picture cannot fix it. Lower-arm offset drawn 67.0 um
  TE (fit 69.0, 0.5 px) and 65.1 um TM (fit 66.1, 0.25 px): drawn path differences 14.96 um TE (n_g 3.76) and 13.59 um TM
  (n_g 4.14), lower-arm radius 81.9 um. The paper states neither the path difference nor the group index.

## Withheld

- Die text: two glyphs about 9 x 4 px each at about (455-490, 185-220) px between the fans, seen on an 8x enhanced crop as
  outlines only (a thin step edge, likely silicon or oxide, not the filled bright metal of the pads and leads); they read as
  a serif I and a D or A turned 90 deg, letters not certain at 4 um/px. Not drawn.
- Photodiode spots: a bright spot about 2 px (8 um) across on the lane about 5 px (20 um) beyond each end of the germanium,
  on all 14 photodiodes (intensity rows through photodiodes 1, 4, 7, 10, 14: peaks 95-146 against a field of 88-122; 12x
  crop of photodiode 7). Identity not resolved at 4 um/px (taper ends or contact vias); not drawn, and the contact plan
  (north bias, south signal) stays assumed.

## Conflicts between text and picture

- Die width: see Scale.
- Photodiode count: 14 (Fig. 2, Fig. 3, Fig. 4 and the text agree), each fed from both sides.
