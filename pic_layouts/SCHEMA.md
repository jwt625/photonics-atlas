# chip.yaml: one reconstructed PIC layout

One file per chip, `pic_layouts/chips/<slug>/chip.yaml`. `scripts/build_pic_layouts.py` validates every file (Pydantic
model `Chip` in that script) and writes `app/static/data/pic_layouts.json`, read by the Chips tab (`/chips`). In the
served JSON `license` is renamed `rights` (a `license` key is reserved for source records by the served-data gate), and
image paths become paths under `app/static/` with their pixel size (`preview_px`, `micrograph.px`).
Images live in `app/static/pic_layouts/<slug>/` (web-sized). GDS, LVS manifest and layer properties live on Hugging Face
(`jwt625/gdsii`) as `<slug-or-design>_layout_<YYYYMMDD>.{gds,lvs.json,lyp}`.

Rules: a field the sources do not state is omitted (never guessed); every value is in plain words, years and real
citations (no decision ids, DevLog references or internal ids in text fields); dates ISO `YYYY-MM-DD`.

| Field | Req | Type | Meaning |
|---|---|---|---|
| `slug` | yes | `[a-z0-9-]+` | Equals the folder name; deep link `/chips?id=<slug>` |
| `name` | yes | str | Plain-language chip name, shown as the title |
| `citation` | one of | object | Source paper: `text` (full reference), `short` (list label, e.g. `Rizzo, Nat. Photon.`), `doi`, `url`, `year` (int). `text` and `short` required |
| `source` | one of | object | When there is no paper: `label` (list label), `url`, `note` (hover) |
| `paper_id` | no | str | Atlas source id of the paper (`data/registry/sources.csv`). The build lists the atlas components distilled from it (links to `/components#<component_id>`) |
| `platform` | no | str | Material platform as stated by the source |
| `die_um` | no | `[w, h]` | Die size in um |
| `die_note` | no | str | How the die size was obtained (hover) |
| `scale_um_per_px` | no | float | Micrograph scale |
| `scale_note` | no | str | How the scale was obtained, with its range (hover) |
| `counts` | no | object | `cells` (GDS cells), `components` (LVS manifest components), `connections` (LVS manifest connections); ints |
| `license` | yes | str | License or use note of the reconstruction |
| `attribution` | yes | str | Credit line of the reconstruction |
| `files` | yes | object | `gds` (required), `lvs`, `lyp`: https URLs |
| `preview` | yes | str | File name in `app/static/pic_layouts/<slug>/`: layout render that paints before the viewer loads |
| `micrograph` | no | object | `path` (file name in the same folder), `credit` (required), `url` (original image), `locator` (figure or file), `license` (as printed in the source; omit when not stated). Published with the entry; the Chips tab hides it by default and shows the layout preview (the user can switch it on) |
| `gdsjam_example_id` | no | str | Id in the gdsjam.com examples gallery |
| `date` | yes | date | Date of the published GDS / LVS files |

## Netlist schematic options

The chip's `netlist.yaml` (schema `pic-netlist/2`, full reference in the docstring of `harness/schematic.py`) sets the
LVS schematic in its `schematic:` mapping: `dx`, `dy` (column and row pitch), `block_frames`, `title`, and `views`.
`views: true` writes a hierarchical schematic (gdsjam C4 amendment "schematic views"): a root view with one subsystem
box per top-level block (name, component count, an "opens" glyph) and wires merged per block pair (labelled `xN`),
plus one view per block with its own instances, nested blocks as boxes and boundary ports labelled with the outside
block or instance. Each view stays within 1:3 to 3:1. Use it above about 60 drawn instances or when the flat
schematic is beyond 1:3; without it the flat schematic is unchanged. Views are sized for the gdsjam pane: `pane`
(default `[540, 250]` css px, the Chips-tab embed at a 1600 x 900 window) and `min_px` (default `[9, 7]`: block,
device and port labels, then counts and `xN`) set the per-view font search, which tries label wrapping and
sub-column wraps and keeps the smallest font that meets `min_px` when the view is fitted (contain) into `pane`,
preferring 1.5:1 to 2.5:1. A block's optional `short:` is the label drawn on its box and boundary ports (e.g.
`Spiral row 5`); the full `name` stays as the hover title. An instance's `short:` labels its device box.
A stack of 3 or more parallel members fed by one source and/or draining into one sink is drawn Simulink style: a
thick trunk (`xN` of all members), one vertical bus per sub-column (its own `xN` when wrapped), a short tap per member.
Trunks and buses carry no components; each tap carries its member wire's components (e.g. a via waveguide) and
highlights the path back to the trunk. Isolated nodes (e.g. logos) sit at the bottom left. Views draw no title
(the gdsjam view-path bar shows each view's `title`); the flat schematic keeps its drawn title.
`fit_ports: true` (views only, default false, recommended for new chips) widens port, block and label boxes to the
number of electrical wires that enter their bottom side, so every wire ends on its box; without it the LVS export
prints a warning with the number of wire ends beside their box. Electrical wires are dashed, optical ones solid;
`route: flow` on an electrical connection lays it out left to right like an optical one and keeps it dashed.

## Images

- `preview`: rendered from the published GDS with its `.lyp` by KLayout, so it matches what the gdsjam viewer shows:
  `uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/<slug> preview`, i.e. `pic_layouts/render_preview.py
  <gds> <lyp> app/static/pic_layouts/<slug>/layout.png` (1600 px wide at the layout's own aspect plus a 2 % margin;
  `--square` for 1600 x 1600 KLayout zoom-fit; background `#0d0d0d`, text layers hidden).
- `micrograph`: the source picture downscaled to at most 4096 px on the long side, JPEG quality about 80-85, under
  about 2.5 MB; EXIF orientation applied. The source file itself stays local.

## Build

```sh
uv run python scripts/build_pic_layouts.py            # writes app/static/data/pic_layouts.json
uv run python scripts/build_pic_layouts.py --check    # validate only
```
