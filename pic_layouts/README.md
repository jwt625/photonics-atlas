# pic_layouts

Reconstructed photonic integrated circuit layouts: a hierarchical gdsfactory GDS per chip, rebuilt from a paper's
figures (or a die micrograph), with a netlist, layout checks, a gdsjam LVS manifest and KLayout layer properties.
The atlas Chips tab (`/chips`) lists them; GDS, manifest and `.lyp` are published on Hugging Face (`jwt625/gdsii`).

| Path | What |
|---|---|
| `SCHEMA.md` | `chip.yaml` fields (the atlas entry of a chip) and the image rules |
| `chips/<slug>/` | One chip: `chip.yaml`, `netlist.yaml`, `config/*.yaml`, cell and block code, build script |
| `harness/` | Shared Python package `pic_layouts.harness` (modules listed in `harness/__init__.py`) |
| `harness/CONVENTIONS.md` | Provenance tags, frame and units, config files, layers, names, ports, checks |
| `harness/templates/` | Template `config/*.yaml` and `netlist.yaml` (a toy chip; the tests build it) |
| `render_preview.py` | Chips-tab preview PNG from a published GDS and `.lyp` (layout aspect by default) |

Workflow (paper intake to publication): `.claude/skills/pic-layout-reconstruct/SKILL.md`.

## Setup and commands

```sh
uv sync --extra layout --extra dev --inexact   # gdsfactory, kfactory, klayout, gdstk (Python < 3.14)
C=pic_layouts/chips/<slug>
uv run python -m pic_layouts.harness.run --chip $C all                               # build, checks, lvs, lyp, preview, negtests
uv run python -m pic_layouts.harness.run --chip $C build checks                      # single steps; logs in $C/.scratch/
uv run python -m pic_layouts.harness.schematic $C/netlist.yaml --svg <out.svg>       # validate netlist, preview schematic
                                                     # (with schematic.views: one file per view, <out>.<view id>.svg)
uv run python -m pic_layouts.harness.checks --chip $C $C/outputs/layout.gds         # layout checks (exit 1 on issues)
uv run python -m pic_layouts.harness.checks --selftest                              # checker self-test (62 cases)
uv run python -m pic_layouts.harness.render --chip $C $C/outputs/layout.gds --die-compare --out <png>
uv run python -m pic_layouts.harness.lvs_export --chip $C                           # manifest + golden paths + strict check
uv run python -m pic_layouts.harness.lyp --chip $C --check                          # verify the .lyp + KLayout round trip
uv run python -m pic_layouts.harness.publish --chip $C stage --date YYYY-MM-DD      # published names, size, sha256
uv run python -m pic_layouts.harness.publish --chip $C verify                       # after upload: resolve URLs
uv run pytest tests/test_pic_layouts_harness.py tests/test_pic_layouts_frame.py     # harness tests (skip without the extra)
```
