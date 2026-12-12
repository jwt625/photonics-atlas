"""Shared harness for reconstructed PIC layouts. One chip per process: `chipcfg.use(<chip folder>)` makes its
`config/*.yaml` active; every module reads the active config. Modules:

    chipcfg     per-chip config loader, Frame (image px <-> GDS um)
    geom        px <-> um helpers on the active config
    tiles       picture tiles, ROI crops, deskewed copies, web copy
    enhance     enhanced reading copy of a picture (stretch, CLAHE, gamma, unsharp)
    pdfscale    PDF vector scale bars over an embedded figure, measured in image px
    render      layout rasterized in the picture frame; picture | layout | overlay figures; layout preview
    checks      WG overlaps, optical continuity, metal shorts / opens / spacing, open ports, bend radii (+ self-test)
    gds_tree    raw GDSII reader, gdsjam C1 instance paths (+ self-test)
    schematic   netlist.yaml (pic-netlist/2) -> validation, LVS registry, gdsjam schematic block, SVG / PNG
    lvs_export  gdsjam LVS manifest (gdsjam.lvs/1) and golden paths; strict checks by default
    lvs_conn    connectivity LVS: drawn optical connections and electrical connection nets vs the netlist
                (checks classes conn, nets)
    lyp         KLayout layer properties for the gdsjam viewer
    publish     stage and verify the Hugging Face files
    negtest     negative tests of the checks on GDS / config copies
    run         chip runner: build, checks, lvs, lyp, preview, negtests, all

Conventions: pic_layouts/harness/CONVENTIONS.md. Workflow: .claude/skills/pic-layout-reconstruct/SKILL.md.
"""
