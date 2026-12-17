# Conventions (reconstructed PIC layouts)

Shared by every chip under `pic_layouts/chips/<slug>/`. Workflow: `.claude/skills/pic-layout-reconstruct/SKILL.md`.
Environment: `uv sync --extra layout --extra dev --inexact` (gdsfactory 9.23.0, kfactory 2.1.0, klayout 0.30.5,
gdstk 0.9.61). Run from the repository root: `uv run python -m pic_layouts.harness.<module> --chip pic_layouts/chips/<slug> ...`.

## Provenance tags
Every value in `config/*.yaml`, `netlist.yaml` and cell docstrings carries the strongest tag that applies:

| Tag | Meaning | Example |
|---|---|---|
| `[paper: p.N Fig/Table/eq]` | Stated by the source paper at that locator | `[paper: p.3 Fig. 2(b)]`, `[paper: p.5 Table 1]` |
| `[atlas: component_id]` | A component row in this atlas (itself sourced) | `[atlas: cmp_...]` in config only, never in UI text |
| `[measured: how]` | Measured on the picture: what, where (px), how | `[measured: 9x9 median at (1200, 340)]` |
| `[estimate: range]` | Derived from measured and assumed values, with its range | `[estimate: 0.26-0.32 um/px]` |
| `[assumed]` | Chosen, not seen: gdsfactory default, typical value; say why | `[assumed] gdsfactory strip 0.5 um` |

A plan view the source does not fix is withheld, not drawn as a guess. Unstated dimensions use gdsfactory defaults,
tagged `[assumed]`.

## Units and frame
- Image px: full-resolution display-orientation px of the chip picture, x right, y down. All picture measurements are
  taken and stored in image px.
- GDS um: origin at the image bottom-left corner, x right, y up: `x_um = x_px * s`, `y_um = (H - y_px) * s`,
  `s = um_per_px` from `config/scale.yaml` (the one knob; no fallback). Convert only through `chipcfg.Frame` /
  `geom` (`px_to_um`, `pts_px_to_um`, `bbox_px_to_um`, `len_px_to_um` and inverses). Never hard-code `s`.
- Rotation: degrees CCW on screen. Port orientation: gdsfactory convention, 0 = east, 90 = north on screen.
- Picture tilt: `scale.yaml` `rotation_deg` (CCW on screen about the image centre, PIL `Image.rotate` sign; `Frame`
  applies it before the px -> um map), or a deskewed copy (`tiles deskew`) measured with rotation_deg 0.
- Die box: `scale.yaml` `die_px` (single source; required, `whole_image` allowed). Every picture read (image.path,
  tiles, `--picture`) must be exactly `image_px`; pictures above 100 Mpx are read through tiles only.

## Config files (`config/`, assumptions only, no logic)
| File | Reader | Holds |
|---|---|---|
| `scale.yaml` | chipcfg | `um_per_px` + range + evidence, `image_px`, `die_px`, `rotation_deg`, `image` (path, tiles), `figure_bbox_px` |
| `layers.yaml` | chipcfg, checks, lyp | layer map; `role: etch \| other` on every layer (unset: a name ending in ETCH is etch), `over_core:` reason on a non-etch layer drawn over the optical core; `connectivity` (conductors, vias); validated at checks startup; list only drawn layers |
| `render.yaml` | render, lyp | background, render classes (color, alpha, grow_px), `no_edge_classes` |
| `checks.yaml` | checks | `containers` regex (required), `conn` (optional `layers`: optical core, default [WG]; `kinds`: per-kind port groups with a reason; `kind_allow`: ids, full match), `etch` (`sliver_um`, `overlap_allow` with optional `layers` and `max_area_um2`), `bends` (optional `smooth`: centre-line tangent-break and radius check of the cells its `cells` regex names; a `bends.exceptions` entry with a `cell` regex and no `path` sets those cells' floor radius there too, so measured tight bends stay checked for kinks), `metal` (`floating_metal_allow`, `floating_metal`), `ports` (`width_tol_um`, `optical_open_allow`, `electrical_open_allow`, `port_groups`), `active` (`devices`: `cells` regex, contact / heater `layers`, `min_overlap_um` or `max_gap_um`, optional `pieces: each \| any`, `core: cell \| chip`); every list entry has a `reason` |
| `lvs.yaml` | lvs_export, publish | GDS, top cell, registry / schematic source, names, provenance (`generated_at`), golden paths |
| `lyp.yaml` | lyp, publish | KLayout layer properties: groups, patterns, visibility, output names (`output`, `hf_name`); required for publish |
| `cells.yaml` | the chip's cells | unit-cell dimensions in um, each tagged (template pattern) |
| `placement.yaml` | the chip's blocks / plan, netlist generator | anchors in image px, each `[measured: how]`; never values read back from the build |

Templates: `pic_layouts/harness/templates/config/*.yaml` and `templates/netlist.yaml` (a toy chip the tests build).
Paths in config: chip-relative, or `repo:` + repository-relative. No absolute local paths in committed files.

## Layers
Generic gdsfactory layers keep their number and name (WG 1/0, SLAB90 3/0, HEATER 47/0, M1 41/0, VIA1 44/0, M2 45/0,
VIA2 43/0, M3 49/0, PADOPEN 46/0, TEXT 66/0, DIE = FLOORPLAN 64/0). Chip-specific layers take 80-99 (unused by the
generic PDK). NET_LABEL 90/0 holds net-name texts for the checks and the LVS nets list. Adding a layer means a
`layers.yaml` entry, a `render.yaml` class and a `lyp.yaml` entry.

## Names and ports
- Instance names = netlist ids: `c.add_ref(cell, name="<netlist id>")`. The LVS export then matches exactly (and
  strict mode requires one path per id); anything else needs a `gds_path` in the netlist or an alias table. Ids:
  letters, digits, `_`, `-`; no dots; unique ignoring case. A leaf repeated inside copies of one block cell gets the
  joined id `<block instance>_<leaf>` in the netlist and the GDS.
- Netlist (`pic-netlist/2`): `withheld: <reason>` for components the source describes but does not fix in plan view
  (no layout), `count: N` for aggregates, `stated_counts` (the paper's counts, checked), `nets` (expected NET_LABEL
  names). Electrical connections carry `net: <qualified NET_LABEL name>` (required where their metal is labelled and
  `nets` is listed; checked against the label on each end's island). A withheld part drawn as its parent names the
  parent port it stands for in `parent_port:` (else the nearest parent port to its bbox_px). A metal route the source
  does not show (pad to device lead, common ground) is a withheld line instance between the drawn ends, each
  connection with the same `net:`: the metal check then reads the drawn end islands as one node (no split) and their end terminals as continuing (not OPEN), the nets
  check still checks each drawn end's label. `route: flow` on an electrical connection (default absent; an error on
  optical ones) is a drawing hint: the schematic lays the wire out left to right like an optical link, but it stays
  electrical (dashed, own wire). Never write `kind: optical` to get that layout. Repeated structures come from a
  committed generator script in the chip folder, not hand-copied entries.
- Schematic of new chips: `schematic: {views: true, clear_wires: true}`. With `clear_wires` (needs `views`, replaces
  `fit_ports`; default false, and then the output is unchanged) every view is placed and routed so that no wire passes
  through or along a box, symbol or name that is not its own, two connections never share a line and keep a visible
  gap (right-angle crossings are fine), and every wire ends on the drawn outline of its own box or symbol, the
  terminator circle included. A wire leaves on the right and enters on the left; electrical links between neighbours
  of one column run straight between them. Order in a column: netlist order unless it adds crossings, so list parallel
  lanes in die order. What the router could not solve is a strict finding of the LVS export, with the view and the two
  names. `schematic <netlist> --clashes` lists the same for any netlist, with or without the setting. There are no
  buses: above about 40 wires in a view, split the block or leave the setting off (`fit_ports: true` then keeps wire
  ends on their box; the export warns about ends beside it).
- Build: `build.py` with `main()` (argparse defaults) and package-relative imports, run through
  `python -m pic_layouts.harness.run --chip <chip> build` (importlib, so hyphenated slugs work). New chips: no
  `sys.path` edits (a chip-local `cells` module name would collide across chips in one process).
- Unit cells `<family>_<variant>` (lower snake case, `@gf.cell`); block (subsystem) cells match the `checks.yaml`
  `containers` regex, whose direct children are checked against each other.
- Ports: optical `o1, o2, ...`, electrical `e1, e2, ...` (`port_type="electrical"`), gdsfactory numbering. Block ports
  carry role prefixes (`o_in`, `o_out`, `e_rf1`, ...) and are listed in the block docstring: they are the seams between
  agents.

## Checks (`checks.py`)
WG overlap between siblings and cut cores (both under `wg`; cut core: pieces of the optical core that face each other
across a gap of up to 10 nm without touching within 2 um of it, reported with position and gap, on every chip without
configuration); optical continuity (WG inside each port face, two-port passives on one WG piece); metal
nets (SHORT, split, OPEN, FLOATING, SPACING, HEATER contact; HEATER is a resistor, so its two ends are two nets);
unmated optical ports and mated ports of different width (under `ports`); port groups of multi-port cells;
electrical ports without metal; floating metal islands (no label, no terminal); expected netlist `nets` against the
label names; bends below the project minimum radius; with `bends.smooth`, tangent breaks and local radius on the
rebuilt centre lines of the named cells. Connectivity LVS against the netlist (`lvs_conn.py`): `conn` extracts wire
pieces (optical core, `checks.yaml conn.layers`, outside the netlist device cells) and port mates, and requires each
netlist optical connection to join exactly its ports, each drawn `via` to lie on its connection, every connection id
drawn (MISSING), the GDS top to be lvs.yaml `top_cell` (TOP), and each device to join its optical ports as its kind
rule says (`conn.kinds`, built-in for crossings: one piece) or, without a rule, like the other members of its kind
(`conn.kind_allow` with a reason exempts); `nets` requires the `net:` of each electrical connection on the metal
island of each drawn end (an end without a port: the one labelled island its instance's metal touches, else
AMBIGUOUS: give line cells ports at their ends). `etch`: no layer over the optical core unless declared (gdsjam paints
layers in (layer, datatype) order, so a layer over the core hides it): etch layers only inside `etch.overlap_allow`
cells (grating teeth), other layers only with an `over_core:` reason; pieces thinner than `etch.sliver_um` are grid
slivers; holes or keyhole cut lines fail on the core layers and warn on the others (gdsjam fills some keyholes
solid). `active`: contact / heater metal of the cells named in `active.devices` over their own core (or the chip's
core under them, `core: chip`): each connected piece on the entry's `layers` overlaps the core by a strip at least
`min_overlap_um` wide (OFF-CORE with the gap in um, THIN), or lies within `max_gap_um` of it (electrodes beside the
guide); `pieces: any` needs only one piece (ground contacts beside the guide); a matched cell without that metal or
without core fails; findings name the instance path. No `active` section: not checked (info); `--only active`
without `active.devices` raises; `devices: []` declares none. Every exception or allowlist entry carries a reason (startup error otherwise)
and reports its use count; unused entries warn. No silent fallbacks: missing `containers`, `die_px`
or a wrong picture size raise. Net names: `checks.net_label(component, "name", (x_um, y_um))`, qualified by the holding
instance path; declared joins in a top-level `net_joins:` list of any config file. `--selftest` runs 143 known-bad /
known-good cases in a temp folder. Negative tests: `harness/negtest.py` (GDS / config copies under
`<chip>/.scratch/negtests/`, removed by the helper when every case is caught, kept otherwise), `--only <class>`;
`swap_names`, `rewire` and `swap_labels` make the route-name swap, crossing-to-bar and consistent net swap cases;
`shift_layer` (one layer of a cell moved, children kept) makes the heater-off-its-arm / contact-beside-the-guide case.

## Figures
- Compare: `render --compare` (picture | layout | overlay, cyan outlines). `grow=True` emulates picture appearance and
  closes narrow gaps; judge alignment on the outlines and gaps / widths on `--no-grow` or `--roi`. Region figures
  render true geometry at the target zoom, never an upscaled render. `--picture P` compares against an enhanced copy
  of the same size (`enhance`).
- Read the picture only through `tiles.crop` / `render.micrograph`; never load a huge picture whole.
- Chips-tab preview: `pic_layouts/render_preview.py` with the published `.lyp`, layout aspect by default (see
  `pic_layouts/SCHEMA.md`).
- GDS limits: a BOUNDARY holds at most 8190 vertices (the LVS export fails above it).

## Files
- Chip folder (recommended): `chip.yaml` (atlas entry, `pic_layouts/SCHEMA.md`), `params.md` (parameter sheet with
  locators), `netlist.yaml` (+ `netlist_gen.py`), `config/`, `cells/`, `blocks/`, `build.py`, `negtests.py`. Generated `outputs/` and the local `references/` (pictures, tiles) are not committed;
  the published GDS / LVS / lyp live on Hugging Face and the web images in `app/static/pic_layouts/<slug>/`.
- One agent per module file; shared files (harness, `layers.yaml`, `render.yaml`) change only through the coordinator.
- Logs with a timestamp in the file name (the runner writes `<chip>/.scratch/run_<step>_<ts>.log`); `.scratch/` is
  not committed.
