"""Toy chip for the pic_layouts harness tests: the template configs and template netlist plus a small GDS whose
instance names equal the netlist ids (gdstk; instance names as GDS property 0, as gdsfactory writes them)."""

from __future__ import annotations

import importlib
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = REPO_ROOT / "pic_layouts" / "harness" / "templates"

# instance name -> (block, cell, x, y) in um; block "" = top level
PLACEMENT: dict[str, tuple[str, str, float, float]] = {
    "laser": ("src", "dfb", 0, 0), "soa": ("src", "soa_cell", 300, 0), "wg_1": ("src", "wg_straight", 550, 0),
    "split": ("mzm", "mmi1x2", 0, 0), "ps_top": ("mzm", "heater_ps", 150, 40),
    "ps_bot": ("mzm", "heater_ps", 150, -40), "comb": ("mzm", "mmi1x2", 650, 0),
    "pad_top": ("mzm", "pad_100", 200, 150), "pad_bot": ("mzm", "pad_100", 200, -250),
    "tap": ("out", "dc_tap", 0, 0), "mpd": ("out", "pd_cell", 200, 30), "ec": ("out", "edge_cpl", 200, -30),
}
BLOCKS: dict[str, tuple[float, float]] = {"src": (100, 1000), "mzm": (900, 1000), "out": (1800, 1000)}
LEAVES: dict[str, list[tuple[float, ...]]] = {  # cell -> [(layer, datatype, x0, y0, x1, y1)]
    "dfb": [(1, 0, 0, -1, 250, 1)], "soa_cell": [(1, 0, 0, -1, 250, 1)], "wg_straight": [(1, 0, 0, -0.25, 240, 0.25)],
    "mmi1x2": [(1, 0, 0, -5, 100, 5)], "heater_ps": [(1, 0, 0, -0.25, 400, 0.25), (47, 0, 0, -1, 400, 1)],
    "pad_100": [(49, 0, 0, 0, 100, 100), (46, 0, 5, 5, 95, 95)], "dc_tap": [(1, 0, 0, -3, 150, 3)],
    "pd_cell": [(1, 0, 0, -5, 50, 5)], "edge_cpl": [(1, 0, 0, -0.5, 100, 0.5)],
}


def build_gds(path: Path, placement: dict[str, tuple[str, str, float, float]] | None = None,
              big_polygon_vertices: int = 0) -> Path:
    """Toy GDS. placement: extra or replacement instances (same format as PLACEMENT; a key
    `<name>#<tag>` adds another instance named <name>). big_polygon_vertices > 0 adds
    one WG polygon with that many vertices to the top cell, written with multi-XY records (KLayout), the only way a
    GDS BOUNDARY exceeds the 8190-vertex limit."""
    gdstk = importlib.import_module("gdstk")

    lib = gdstk.Library(unit=1e-6, precision=1e-9)
    leaf = {}
    for name, rects in LEAVES.items():
        c = lib.new_cell(name)
        for ly, dt, x0, y0, x1, y1 in rects:
            c.add(gdstk.rectangle((x0, y0), (x1, y1), layer=int(ly), datatype=int(dt)))
        leaf[name] = c
    blocks = {b: lib.new_cell(b) for b in BLOCKS}
    for inst, (b, cell, x, y) in {**PLACEMENT, **(placement or {})}.items():
        r = gdstk.Reference(leaf[cell], (x, y))
        r.set_gds_property(0, inst.split("#")[0])  # "<name>#<tag>" keys place a second instance with the same name
        blocks[b].add(r)
    blocks["mzm"].add(gdstk.Label("ps_top_e1", (250, 200), layer=90, texttype=0))
    blocks["mzm"].add(gdstk.Label("ps_bot_e1", (250, -200), layer=90, texttype=0))
    top = lib.new_cell("toy_tx")
    top.add(gdstk.rectangle((0, 0), (2400, 2000), layer=64, datatype=0))
    for b, (x, y) in BLOCKS.items():
        r = gdstk.Reference(blocks[b], (x, y))
        r.set_gds_property(0, b)
        top.add(r)
    path.parent.mkdir(parents=True, exist_ok=True)
    lib.write_gds(str(path))
    if big_polygon_vertices:
        kdb = importlib.import_module("klayout.db")
        ly = kdb.Layout()
        ly.read(str(path))
        n = big_polygon_vertices
        pts = [kdb.Point(k * 10, (k % 2) * 1000) for k in range(n - 2)] + [kdb.Point((n - 3) * 10, -5000),
                                                                           kdb.Point(0, -5000)]
        ly.cell("toy_tx").shapes(ly.layer(1, 0)).insert(kdb.Polygon(pts))
        opt = kdb.SaveLayoutOptions()
        opt.gds2_multi_xy_records = True
        ly.write(str(path), opt)
    return path


def make_chip(root: Path, placement: dict[str, tuple[str, str, float, float]] | None = None,
              big_polygon_vertices: int = 0) -> Path:
    """Chip folder from the templates: config/*.yaml, netlist.yaml, outputs/layout.gds."""
    shutil.copytree(TEMPLATES / "config", root / "config")
    shutil.copy(TEMPLATES / "netlist.yaml", root / "netlist.yaml")
    build_gds(root / "outputs" / "layout.gds", placement, big_polygon_vertices)
    return root
