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
