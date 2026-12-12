# Fix-pass audit: hu2025a-mems-benes-switch (2026-12-12)

Fresh-context, read-only audit of the uncommitted fix pass on `pic_layouts/chips/hu2025a-mems-benes-switch/`
(`outputs/layout.gds` built 2026-12-12 06:58, after every changed source file; checks / LVS logs of that build PASS).
Owner reports checked: (1) "the waveguide crossings are all missing"; (2) switch cell: "the tether and the waveguides
should be on the same layer, and there are two additional small square that should be removed". Standing requirements
checked: a through etch for the MEMS, strip guides near the MEMS with rib guides elsewhere and tapers between, and
parallel-guided multi-beam tethers.

Method: a KLayout-python renderer (scratchpad `audit/rend.py`) draws the visible layers in gdsjam's order: ascending
(layer, datatype) (WG 1/0, SHALLOW_ETCH 2/6, FULL_ETCH 3/0, M3 49/0; SI_FIELD, PADOPEN and NET_LABEL hidden as the
lyp sets them). Every layer is opaque and M3 is filled, which is stricter than gdsjam's Pattern mode, where the lyp's
I1 draws M3 as an outline. The canvas is #1a1a1a. Paper panels come from `references/hu2025a/figures/img_p25_1.png`
(Fig. 4b 0.2783, 4c 0.644, 4d 0.235 um/px), `img_p24_1.png` (Fig. 3b, about 4.35 nm/px), `img_p44_1.png` (S16),
`img_p35_1.png` (S7a) and `img_p22_1.png` (Fig. 1). Each comparison is at the panel's own um/px. Figs. 4c and 4d (and
S16b/c) are printed rotated 90 deg against Fig. 4a: box c on Fig. 4a is tall, panel c is wide. They were rotated back
for comparison. Without the rotation the lattice looks transposed. Geometry checks run as flat KLayout region
booleans on the whole die.
Evidence images are in the session scratchpad (`audit/`, not committed) (below `audit/`).

## Verdict

Both owner reports are fixed, and every standing requirement is met. One high finding remains, and it was exposed by
the layer merge: each lower-spring anchor abuts the signal island at y -88 um, which is the assumed cavity bottom. Now
that the MEMS and the island are on one WG layer, the grounded shuttle and the signal island are one piece of silicon
as drawn. The checker cannot see this because WG is not a conductor in `layers.yaml`. Fix this before release. The
medium finding is about appearance: the unreleased silicon inside each cell opening is not drawn. In gdsjam it shows as
an empty void, the upper anchors look like floating squares, and each rib guide has a dark band where Figs. 4b and 4d
show light silicon. All other findings are low or info.

What passes:

- Crossings. 1824 `crossing_varied_width` instances. Over the whole die, no SHALLOW_ETCH or FULL_ETCH lies on any core
  outside the 66 gratings (the only overlap is the 27 grating trenches per coupler, 11,405 um2 in all). M3 lies on WG
  only at the 352 signal pads and island metal, which is gold on the island silicon. The core is one piece through
  each crossing. In gdsjam order the crossing and its core are visible and continuous. Rotated Fig. 4d and Fig. 4c
  match in band layout, crossing angle (90 deg between the guides, 45 deg to the tracks) and lattice pitch (2D = 71 um
  across, P = 84 um along a layer).
- Crossing shape per S16f/g. Arm L 5.7403 um. Widths w1..w10 measured on the drawn arm are within 2 nm of
  1.200 ... 1.871 um. w11..w13 are covered by the other arms at the centre, as in S16f.
- No keyhole or holed polygon on any layer in any cell (every polygon merges to one hole-free polygon).
- One silicon layer. 82/0 (MEMS) and 83/0 (TRENCH) are gone. WG carries the guides, SWX halves, shuttle, aligners,
  springs, anchors, combs and island. The isolation ring is on FULL_ETCH. SHALLOW_ETCH and FULL_ETCH never overlap.
- Two small squares. The published 2026-12-11 cell had two 0.29 x 0.315 um bumps at the ends of the lower (movable)
  facet's tooth row, which matches D1401's "inner edge of the lower comb tooth row". They are gone, and params.md and
  cells.yaml now list them as withheld with the reason.
- Tethers. Per side, four 0.2 um beams at a 1.7 um pitch: the inner pair runs from the shuttle to the end truss, the
  outer pair from the truss back to the anchors. This matches Fig. 4b (beam pitch 1.75 um read), S7a and Fig. 1c.
- Strip and rib. Near the MEMS, 0.4 um strips with 2 um FULL_ETCH trenches. Elsewhere, 1.2 um rib guides with
  2.9 um SHALLOW_ETCH trenches. Each converter is a slab taper with FULL_ETCH blades on both sides, which matches the
  Fig. 4b wedge.
- Combs, release holes and island gold sit within a picture pixel of Fig. 4b.

## Findings

| id | sev | finding | evidence image | suggested fix |
|---|---|---|---|---|
| F1 | high | The lower-spring anchors abut the signal island. In each switch cell the anchors below the lower beams (x +-5.0..12.0 um, anchor height 5.8 um) end at y -88.0 um. That is `island_cavity_bottom: -88.0`, which is [assumed]. The contact is a 7 um edge per side with no trench. With the MEMS and the island now on one WG layer, the merged WG of the cell is one polygon: the grounded shuttle (through the beams and anchors) and the signal island (stationary comb) are one silicon piece. This contradicts p.8, which says all silicon except the stationary comb is grounded and the island is isolated. It existed before, when the MEMS was on 82/0, and was hidden there. The conductor model (`connectivity: conductors: [M3, SI_FIELD]`) does not include WG, so `checks` cannot see it. | `audit/i_lower_anchor_touches_island.png` (cyan = island outline; light anchor squares touch it); `audit/d_lower_spring_vs_fig4b_4x.png` | Keep a through-etch gap (at least `full_etch_trench` 2 um) between the lower anchors and the island. Either move the assumed cavity bottom below the anchors, or end the anchors short of it. Both are outside the Fig. 4b panel (-88.8 um), so tag them and state the reason. Add a check that the SI_FIELD island touches no other WG (or make WG a conductor), plus a negative test that bridges anchor and island. |
| F2 | medium | The unreleased silicon inside each cell opening is not drawn. On Fig. 4b everything gold-free and not dark-etched inside the opening is light, unetched silicon: around the X arms, between the converter blades and the spring box, above and below the upper spring box, and between the spring box and the ring. On Fig. 4d the band between each purple trench and the gold is the same light silicon. In the layout these areas are on no visible layer (SI_FIELD excludes the openings and is hidden), so gdsjam draws the canvas there. The upper-spring anchors, which on Fig. 4b run into the field silicon, show as isolated squares, and every rib guide gets a dark ring. Electrically, the upper anchors connect to nothing. | `audit/d_upper_spring_vs_fig4b_4x.png`, `audit/c_switch_cell_noM3_vs_fig4b.png`, `audit/a_crossing_vs_fig4d_rotcw.png`, `audit/d_swx_vs_fig4b_4x.png` | Draw the unreleased silicon on the silicon layer as (cell opening and rib margins) minus FULL_ETCH minus SHALLOW_ETCH minus cores, joined to the upper anchors. If the `conn` check must keep cores-only WG, use a second datatype of layer 1 (for example 1/1: it sorts above the cores and below both etches in gdsjam). Extend SI_FIELD (the ground conductor) the same way. Record the choice in params.md. |
| F3 | low | The SWX facet teeth run all the way to the X edge (a partial tooth is cut by the edge at each end). Fig. 3b shows both halves ending in a flat facet past the last tooth (at mid-depth, at least 0.4 um long, running out of the frame). The 15 nm stopper step is correctly withheld, but full-length teeth are also a guess that Fig. 3b contradicts. | `audit/e_swx_facet_right_vs_fig3b.png`, `audit/h_swx_facet_published_vs_current.png` | Either end the teeth before each end and run the facet flat at mid-depth (length [estimate: Fig. 3b, at least 0.4 um], no stopper step), or note in params.md that the tooth run to the edge is [assumed] against Fig. 3b. |
| F4 | low | The switch's port-group separation is now off (`separate: false`). The 0.9 um SWX gap is held only by a build assertion in `_swx()`, so `checks` no longer catches a bridged SWX (halves joined on WG), and no negative test covers it. | `config/checks.yaml` port_groups (diff) | Check the gap on the SWX halves alone, for example as their own sub-cell with `separate: true`, or as a spacing rule on a marker. Add a negtest that bridges the halves. |
| F5 | low | Ground-field M3 overlaps the FULL_ETCH converter blade tips at their outer end (x +-35.42..35.90 um): 6 slivers per cell, 0.48 x 0.17 um each (2112 in all, 85.9 um2). In gdsjam order the gold covers the blade tips. | flat `M3 & FULL_ETCH` (script `audit/ov2.py`); `audit/d_converter_e_vs_fig4b_4x.png` | Subtract FULL_ETCH (grown by the opening margin) from the ground field, or clip the blades at the opening edge. |
| F6 | low | Assumed geometry outside every close-up is drawn: the ring's lower side (`island_ring_bottom_gap`), the cavity bottom (-88 um, the cause of F1) and the shuttle's lower end. These are tagged [assumed] / [estimate] and needed for topology, but they are guesses in plan view. | `audit/c_switch_cell_full_0p2.png` | Keep them only where topology needs them (ring closed, island isolated), check them against Fig. 4a at 7.25 um/px, and state in params.md that they are drawn for topology. |
| F7 | low | Two params.md rows ("Crossing-to-crossing segment", "Entry / exit") carry the tag "derived" without a bracket tag. Every other row is tagged. | `params.md` lines 73-74 | Tag as `[estimate: derived from D, P, Rmin, L]` or cite the config readings. |
| F8 | low | The grating draws 27 trench lines (gdsfactory draws n_periods + 1) at a 0.573 um on-axis period. params.md says "26 teeth". | `audit/gc.py` output (27 SHALLOW_ETCH arcs per coupler, outer edges 11.002 ... 25.899 um) | Say in params.md whether Fig. S18b's 26 are teeth or trenches, and set `n_periods` to match. |
| F9 | low | DIE (64/0) is a die box above every device layer. Its I1 (hollow) is honoured only in gdsjam Pattern mode. In Solid mode (a toolbar button) it draws filled at alpha 0.7 over the whole die. | gdsjam `glBackend.ts` draw loop (pattern mode only skips hollow fills) | Accept, or note it in the example description. A layer below 1/0 would avoid it but breaks the generic FLOORPLAN number. |
| F10 | info | 0.0006 um2 FULL_ETCH sliver per cell on WG where the ring crosses the shuttle's diagonal truss (x +-1.4 um, y -47.3..-48.9 um). It comes from rounding in `fe - wg_all`. | `audit/geo.py` output | Ignore, or snap before subtracting. |
| F11 | info | At each crossing's four port planes, about 0.10 um2 per crossing of the ideal 2.9 um trench is missing in sub-0.2 um wedges, where the crossing trench (sized from the 1.77 um bulge) meets the flat-ended route trench. Not visible at Fig. 4d scale. | `audit/xt.py` output (40 sampled crossings) | None needed. |

## Evidence images (all under the session scratchpad (`audit/`, not committed))

- `a_crossing_vs_fig4d_rotcw.png`: one crossing against Fig. 4d (rotated 90 deg to the Fig. 4a orientation), 0.235 um/px.
- `a_crossing_core_only_0p02.png`, `a_crossing_core_0p02.png`: crossing core at 0.02 um/px (shape against S16f).
- `b_shuffle_vs_fig4c_rotcw.png`: shuffle lattice against Fig. 4c (rotated), 0.644 um/px.
- `c_switch_cell_vs_fig4b.png`, `c_switch_cell_noM3_vs_fig4b.png`, `c_switch_cell_full_0p2.png`: whole switch cell
  against Fig. 4b, 0.2783 um/px.
- `d_swx_vs_fig4b_4x.png`, `d_upper_spring_vs_fig4b_4x.png`, `d_lower_spring_vs_fig4b_4x.png`,
  `d_converter_e_vs_fig4b_4x.png`, plus `d_*_layout_0p04_noM3.png`: SWX, tethers and strip/rib transitions.
- `e_swx_facet_right_vs_fig3b.png`, `e_swx_facet_left_vs_fig3b.png`: SWX facet against the Fig. 3b SEM at its scale.
- `f_comb_inner_vs_fig4b_6x.png`, `f_comb_inner_published_6x.png`: comb row and release holes.
- `g_lower_cell_published_vs_current.png`, `h_swx_facet_published_vs_current.png`: published 2026-12-11 against the
  current build. The second shows the two removed stopper squares.
- `i_lower_anchor_touches_island.png`: F1.
