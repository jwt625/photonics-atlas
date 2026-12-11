# Parameter sheet: Murakowski et al. 2024, silicon AWG spectrometer chip (passive die)

Source: J. Murakowski et al., "Ultra-Wideband RF-Photonics Technology for Microwave Spectrometry", IEEE Journal of
Selected Topics in Applied Earth Observations and Remote Sensing 17, 16100 (2024), doi 10.1109/JSTARS.2024.3452033,
CC BY 4.0 (printed on p.1). Page numbers are PDF pages 1-8 (journal pages 16100-16107).

Tags: `[paper: locator]` stated in the paper; `[measured]` read on the picture (Fig. 8); `[estimate: range]` derived
from stated and measured values; `[assumed]` not stated, chosen, with a reason. Machine-readable copies with the same
tags: `config/awg.yaml`, `config/scale.yaml`, `config/checks.yaml`, `config/discs.yaml`, `config/bands.yaml`,
`config/strip.yaml`, `config/logos.yaml`.

## Picture

| Item | Value |
|---|---|
| Figure | Fig. 8, p.5, caption "Fabricated passive AWG chip." |
| File | embedded image `img_p05_2.png` of the local paper cache, 1700 x 2006 px, colour macro photo, top view |
| Scale bar | none |
| Die edges | left, right and top at the photo crop; bottom edge read at the light band y 1935-1960 px (die drawn to y 1955 px); the picture ends at y 1992 px |
| Other content | four logos below the spiral rows (NASA, Phase Sensitive Innovations, Sandia, JPL; drawn); a row of 51 photodiode sites at y 1871 px (positions drawn as waveguide ends); a thin grey curve behind the logos (not drawn) |
| Text about the die | p.4: "a wafer was pulled out from the fabrication process before completing active components and depositing the metal layer. Accordingly, these samples contained no germanium for the PDs or doping for the phase adjustment"; p.5: "Fig. 8 shows an image of one die ready for optical testing" |
| Enhancement for reading | per-channel 2-99 percentile stretch of the die area, gamma 0.7, unsharp mask 0.6 at sigma 1.5 px (`measure.py enhance`) |

## Stated values

| Quantity | Value | Locator |
|---|---|---|
| Material platform | silicon-on-insulator | p.1 abstract |
| Component | arrayed-waveguide grating (AWG) PIC, "the size of a fingernail" | p.1 |
| Arrayed waveguides | 127 | p.3 ("we chose 127 waveguides"; "adjusting the phases in the waveguides (127)") |
| Total waveguide length | "about seven meters" | p.3 |
| Footprint | "less than 2 cm2" | p.3 |
| Longest minus shortest delay | "1 ns or longer" | p.3 |
| Corresponding length | "about 8.8 cm" at refractive index about 3.4, 1550 nm | p.3 (index is the material index, not a group index) |
| Arm lengths | "increment linearly from the shortest to the longest" | p.2 |
| Phase adjustment | one PIN diode segment per waveguide, 2 mm long, full 2 pi below 8 V reverse bias | p.3 |
| Photodiodes | 51 integrated PDs | p.3 |
| Optical input | a single optical connection | p.3 |
| Coupling in test | polarization-maintaining fiber to the OBR | p.5 |
| Free spectral range | 81 GHz | p.1 abstract |
| Free spectral range (measured peak) | 80.78 GHz | p.5, Fig. 9 label |
| Star couplers | input and output star couplers (block diagram) | p.2, Fig. 2 |
| Wavelength | 1550 nm | p.3 |

## Unstated values (assumed or estimated here)

| Quantity | Value used | Tag and reason |
|---|---|---|
| Group index | 4.2 (range 3.7-4.4) | `[assumed]` SOI strip near 1550 nm; not stated; the companion paper implies about 3.6-3.7 (below) |
| Adjacent arm length step dL | 883.62 um | `[estimate]` c / (ng FSR) with 80.78 GHz and ng 4.2; 843-1003 um over ng 3.7-4.4 |
| Waveguide width | 0.5 um | `[assumed]` gdsfactory strip default; the companion paper uses 1 um straights and 0.4 um bends; sub-pixel here |
| Bend radius | 6 um, the minimum radius of every route bend | `[assumed: companion paper, different chip]` |
| Bend shape | partial Euler bend, p = 0.5 (the curve of gdsfactory `euler` with the radius as minimum radius), at most 1 deg per vertex; 762 arm-route corners of 0.02-90 deg | `[assumed]` the picture does not resolve bend shapes; Euler bends by default (no curvature jump at the bend ends) |
| Photodiode route corners | 18 um minimum radius (3x the bend radius), partial Euler, p = 0.5: all 204 corners of the 51 routes; the straight after each output stub is 20 um (as the arm fan leads) so the first corner fits | `[assumed]` the picture does not resolve the radius; rule: the largest of 18 and 12 um that fits on its segments and keeps each pair of neighbouring routes no closer than with 6 um corners |
| Spiral centre S-bend | curvature continuous: each half goes from the arm's curvature at its inner end to zero at the centre; minimum radius 54.6 um over the 127 spirals | `[assumed]` the picture does not resolve the centre |
| Scale | 6.5 um/px (4.8-8.9) | `[estimate]` see `config/scale.yaml` |
| Spiral waveguide pitch | 6.143 um | `[estimate]` equal to the side-bundle pitch 0.945 px x 6.5 um/px |
| Common arm length L0 | 18.179 mm | `[estimate]` set so the median spiral inner radius equals the measured dark disc centre (24.5 px) |
| Spiral inner radius | 19.95-29.45 px | `[estimate: solved for the arm length; the picture shows a 23-28 px flat centre]` |
| Band pitch, unresolved ends | 0.945 px | `[assumed]` side-bundle pitch (inputs of lines 10-11, outputs of lines 11-12) |
| Band steps | one S-bend per step at the midpoint between discs, at least 20 um long, rise over run at most 0.25: two opposite Euler halves (p = 0.5) meeting at the inflection, no straight between (1432 steps: run 20.0-73.1 um, minimum radius 14.25-2051 um, length 20.0-76.5 um) | `[assumed]` not resolved |
| Star-coupler array pitch | 2.4 um | `[estimate: 2.35-2.6]` funnel neck width 46-51 px over 127 arms |
| Input slab length | 669.5 um | `[assumed]` equal to the measured output slab; the input slab is not resolved |
| Slab arc shape | Rowland geometry | `[assumed]` |
| Taper length / width | 15 um / 1.5 um | `[assumed]` |
| Output pitch | 2.4 um | `[assumed]` equal to the array pitch |
| Output bus track pitch and fan bends | 1.224 px per waveguide (from the bus envelope), Euler bends of 6 um minimum radius | `[assumed]` tracks not resolved |

## Measured on the picture

| Quantity | Value | Method |
|---|---|---|
| Delay discs | 127, rows of 8, 9, 9, 10, 10, 11, 11, 12, 13, 15, 19 (top to bottom) | count; rows 1-10 rim fits, row 11 between the band edges with bottoms on the lower band (`measure.py discs`, `config/discs.yaml`) |
| Arm order | size grows left to right in a row and from the bottom row to the top row | disc radii continue smoothly across rows |
| Dark disc centre radius | 24.5 px (row medians 23.7-26.0 px) | half-intensity radius |
| Side bundles | 0.945 px per waveguide | band width against the cumulative arm count, both sides |
| Horizontal bands | inputs 1.37, 1.33, 1.44, 1.48, 1.47, 1.37, 1.19, 1.00, 0.72 px per waveguide (lines 1-9); outputs 0.98, 0.94, 0.90, 0.90, 0.84, 0.84, 0.86, 0.82, 0.95 px (lines 2-10) | half-maximum band thickness minus 2 px over the waveguide count (`measure.py bands`) |
| Bus lines | 12 lines, y 144-1573 px | bright line edge |
| Star-coupler necks | left (71.5, 1645) px, right (1615, 1645) px, 46-51 px wide | funnel necks at the bottom corners |
| Output slab | dark slab y 1650-1748 px centred at x 1613 px; neck to output apex 103 px | enhanced picture at 3x |
| Output fan | lower inverted V, apex (1612, 1748) px, arm ends (1555, 1795) and (1680, 1795) px | enhanced picture at 3x |
| Output bus | top edge y 1799 px, thickness 4.08 + 1.224 n px for n waveguides, x 182-1538 px | half-maximum thickness against the sites passed (`measure.py strip`) |
| Photodiode sites | 51, x 168.3 + 27.67 i px, y 1871 px, about 9 x 10 px, largest residual 3.9 px | peak fit along the site row (`config/strip.yaml`) |
| Input waveguide | faint line x 66-74 px, y 1750-1770 px, heading down | enhanced picture at 3x |
| Logos | NASA disc centre (305.5, 1689.5) px r 67.5 px; PSI square x 622-758, y 1617-1750 px; Sandia frame x 948-1083, y 1616-1748 px; JPL lettering x 1252-1523, y 1645-1727 px | hand-read at 2-3x (`config/logos.yaml`) |
| Die (visible) | x 13-1689 px, y 15-1955 px | edges and crop |

## Companion paper (different chip, values flagged)

M. Gehl, D. Trotter, A. Starbuck, A. Pomerene, A. L. Lentine, C. DeRose, "Active phase correction of high resolution
silicon photonic arrayed waveguide gratings", Opt. Express 25, 6320 (2017) (reference [15] of the source; Gehl is a
co-author of both). That earlier AWG uses 6 um bends, 1 um wide straights narrowed to 0.4 um in the bends and a
250 nm silicon layer (p.4), and its waveguides are about 2.5 times shorter than silica ones (p.5), which implies a
group index of about 3.6-3.7. Used here only for the bend radius and the device-layer note in `config/layers.yaml`,
both `[assumed: companion paper, different chip]`.

## Consistency of the stated counts

- 127 arms: 127 discs counted on the picture; 127 spirals, 254 routes and 127 star ports each side in the layout.
- 51 outputs: 51 sites counted on the picture; 51 output waveguides from the output star coupler end there
  (allowlisted open ends; photodiodes withheld).
- 1 ns or longer: drawn span 126 dL = 11.13 cm = 1.560 ns at ng 4.2 (meets it; 1 ns needs 7.1 cm at ng 4.2).
- Less than 2 cm2: visible die 10.9 x 12.6 mm = 1.37 cm2 at 6.5 um/px (scale ceiling 8.86 um/px from this bound on
  the array region).
- About seven meters: two paper values in tension. The length increments alone sum to 8001 dL = 7.07 m at ng 4.2
  (6.75-8.0 m for ng 3.7-4.4); the routing from the star couplers to the spirals adds about 1 m or more; drawn total
  9.379 m (common length 18.179 mm per arm). The stated total may count the increments only [speculation].
