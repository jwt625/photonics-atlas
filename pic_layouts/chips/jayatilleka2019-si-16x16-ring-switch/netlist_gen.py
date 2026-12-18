"""Generate netlist.yaml (schema pic-netlist/2) of the 16 x 16 ring switch of Jayatilleka et al. (Optica 6, 84 (2019)).

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances and connections come from the
placement plan (blocks/plan.py), the same geometry the build draws; bbox_px are image px of the Fig. 5 picture computed
from that plan (measured lattice, stated or close-up dimensions), so every drawn box is conf I.

Topology [paper: p.4-5, Fig. 5]: a cross grid of 256 unit cells; inputs I1-I16 enter the 16 column guides at the top,
bar outputs B1-B16 leave them at the bottom, cross outputs C1-C16 leave the 16 row guides at the right. Each cell holds
an add-drop ring between its column guide (west of the ring) and its row guide (south of it) and the crossing of the two
guides. Each run checks the graph: light from I1 reaches C1 through one ring (route L1), C16 through one ring (route
L16), and C16 along the diagonal through 31 rings and 30 crossings (p.4-5); it stops when one fails.

Schematic views: root = 4 bands of 4 rows, the ground network and the marks; a band holds 8 tiles of 2 x 4 cells (the
size at which every tile view reaches the pane text target); a tile holds its cells (each a block of seven parts), the
bus guides into its cells and the optical ports on its edge. The electrical chains of each cell (heater -> lead -> pad,
heater -> ground tap) are laid out left to right (`route: flow`, still electrical and dashed). Every view is routed with
`clear_wires` (no wire through or along a foreign box or name). The tile and band views follow the longest optical
path, so a 2 x 4 grid of cells is drawn as a sheared grid (each lower row one column to the right); the harness has no
placement hint for the boxes of a view.

Run from the repository root:
    uv run python -m pic_layouts.chips.jayatilleka2019-si-16x16-ring-switch.netlist_gen
"""

from __future__ import annotations

import json
from collections import deque
from pathlib import Path

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "jayatilleka2019-si-16x16-ring-switch"
N = 16

CATS = {
    "ring": ("Ring resonator", "#40c4ff", "add-drop ring, 8 um radius, between the column and row guides of its cell"),
    "xing": ("Crossing", "#80deea", "crossing of the column and row guides of a cell"),
    "heater": ("Photoconductive heater", "#ff8a65", "n-doped quarter of the ring with two contacts; tunes the ring and reads its light"),
    "lead": ("Lead", "#ffcc80", "lower-metal lead from the inner heater contact to the pad"),
    "pad": ("Contact pad", "#ffe0b2", "80 um x 80 um contact pad, one per ring"),
    "gnd": ("Ground", "#ffab40", "ground taps, row ground strips and the ground bus"),
    "mark": ("Not identified", "#9fa8da", "features seen on the pictures whose nature is not identified"),
    "io": ("Optical port", "#69f0ae", "inputs, bar and cross outputs; their couplers are not on the picture"),
    "wg": ("Waveguide", "#4dd0e1", "bus guides between the cells and to the picture edges"),
}
BOX = " [picture box: plan geometry at the measured lattice]"
SRC_CELL = "[paper: p.4-5 Sec. 3, Fig. 5, 256 unit cells in a cross grid] [measured: Fig. 5 pad lattice]"


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=True)


def fmt(d: dict) -> str:
    parts = []
    for k, v in d.items():
        if isinstance(v, str):
            parts.append(f"{k}: {q(v)}")
        elif isinstance(v, bool):
            parts.append(f"{k}: {'true' if v else 'false'}")
        elif isinstance(v, list):
            parts.append(f"{k}: [{', '.join(q(x) if isinstance(x, str) else repr(x) for x in v)}]")
        elif isinstance(v, dict):
            parts.append(f"{k}: {fmt(v)}")
        else:
            parts.append(f"{k}: {v}")
    return "{" + ", ".join(parts) + "}"


def bb_px(b) -> list[float]:
    x0, y0, x1, y1 = geom.bbox_um_to_px(b)
    return [round(float(min(x0, x1)), 2), round(float(min(y0, y1)), 2), round(float(max(x0, x1)), 2),
            round(float(max(y0, y1)), 2)]


def guide_cell(gid: str) -> str:
    """Unit cell holding bus guide `gid`: wv_R_C / wh_R_C -> cell (R, C), wb_C -> (16, C), wr_R -> (R, 1)."""
    k = gid.split("_")
    if k[0] in ("wv", "wh"):
        return f"u{k[1]}_{k[2]}"
    return f"u{N:02d}_{k[1]}" if k[0] == "wb" else f"u{k[1]}_01"


BAND = 4  # rows of cells per band (schematic grouping only)
TR, TC = 2, 4  # rows and columns of cells per tile


def tile(i: int, j: int) -> str:
    return f"t{i // TR + 1}_{j // TC + 1}"


def band(i: int) -> str:
    """Band of cell row i."""
    return f"b{i // BAND + 1}"


def check_graph(conns: list[dict]) -> str:
    """Routes of the paper through the drawn graph. Off resonance a ring passes the column guide (o1 -> o2) and the row
    guide (o3 -> o4); on resonance it drops o1 -> o4 and o3 -> o2 (the ring turns counter-clockwise between a row guide
    south of it and a column guide west of it); a crossing passes o1 -> o3 and o2 -> o4. Breadth-first search over (port, rings, xings)
    with every ring free to be on or off."""
    nxt: dict[str, str] = {}
    for c in conns:
        if c.get("kind") == "electrical":
            continue
        nxt[c["from"]] = c["to"]
        nxt[c["to"]] = c["from"]

    def paths(start: str, goal: str, on: set[str] | None) -> list[tuple[int, int]]:
        out, dq = [], deque([(nxt[start], 0, 0)])
        while dq:
            p, nr, nx = dq.popleft()
            if p == goal:
                out.append((nr, nx))
                continue
            inst, port = p.split(".")
            if inst.endswith("_ring"):
                cell = inst[:-5]
                res = on is None or cell in on
                outs = {"o1": ["o2"] + (["o4"] if res else []), "o3": ["o4"] + (["o2"] if res else [])}.get(port, [])
                for o in outs:
                    q_ = nxt.get(f"{inst}.{o}")
                    if q_:
                        dq.append((q_, nr + ((port, o) in (("o1", "o4"), ("o3", "o2"))), nx))
            elif inst.endswith("_xing"):
                o = {"o1": "o3", "o2": "o4"}.get(port)
                q_ = nxt.get(f"{inst}.{o}") if o else None
                if q_:
                    dq.append((q_, nr, nx + 1))
            if len(out) > 4:
                break
        return out

    def run(start: str, goal: str, on: set[str]) -> tuple[int, int]:
        got = paths(start, goal, on)
        if not got:
            raise SystemExit(f"graph: no route from {start} to {goal} with rings {sorted(on)[:4]} on")
        return got[0]

    l1 = run("in01.o1", "cr01.o1", {"u01_01"})
    l16 = run("in01.o1", "cr16.o1", {"u16_01"})
    diag = {f"u{k // 2 + 1:02d}_{(k + 1) // 2 + 1:02d}" for k in range(31)}
    d = run("in01.o1", "cr16.o1", diag)
    # rings passed off resonance are not counted: drops only
    if l1[0] != 1 or l16[0] != 1:
        raise SystemExit(f"graph: routes L1 / L16 drop at {l1[0]} / {l16[0]} rings, the paper says one (p.5)")
    if d != (31, 30):
        raise SystemExit(f"graph: diagonal I1 -> C16 drops at {d[0]} rings through {d[1]} crossings; the paper says 31 and 30 (p.4-5)")
    return f"routes: L1 {l1}, L16 {l16}, diagonal {d} (rings dropped, crossings passed)"


def main() -> None:
    chipcfg.use(CHIP)
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    from .blocks.plan import plan, uid
    from .cells import devices as dv
    from .cells.common import params

    p = plan()
    pc = [float(v) for v in params("pad")["centre"]]

    def cbox(c, dx: float = 0.0, dy: float = 0.0):
        b = c.dbbox()
        return (b.left + dx, b.bottom + dy, b.right + dx, b.top + dy)

    leaf_cells = {"ring": (dv.ring_adddrop(), (0.0, 0.0)), "xing": (dv.crossing(), (0.0, 0.0)), "pch": (dv.pc_heater(), (0.0, 0.0)),
                  "lead": (dv.lead_sig(), (0.0, 0.0)), "pad": (dv.pad80(), tuple(pc)), "gtap": (dv.ground_tap(), (0.0, 0.0)),
                  "dots": (dv.dot_row(), (0.0, 0.0))}
    leaf_box = {k: cbox(c, *o) for k, (c, o) in leaf_cells.items()}

    blocks: list[dict] = []
    inst: list[dict] = []
    conns: list[dict] = []
    nets: list[dict] = []

    cell_guides: dict[str, list[str]] = {uid(i, j): [] for i in range(N) for j in range(N)}
    for gu in p.guides:  # each bus guide belongs to the unit cell whose ring or crossing it serves
        cell_guides[guide_cell(gu.id)].append(gu.id)

    for bi in range(N // BAND):
        blocks.append({"id": band(bi * BAND), "name": f"Cells of rows {BAND * bi + 1}-{BAND * bi + BAND}",
                       "short": f"Rows {BAND * bi + 1}-{BAND * bi + BAND}", "color": "#40c4ff",
                       "source": f"[assumed] band of {BAND} rows of cells for the schematic only, not in the paper"})
        for ti in range(BAND * bi // TR, BAND * (bi + 1) // TR):
            for tj in range(N // TC):
                r0, c0 = TR * ti + 1, TC * tj + 1
                rows = f"rows {r0}-{r0 + TR - 1}" if TR > 1 else f"row {r0}"
                blocks.append({"id": f"t{ti + 1}_{tj + 1}", "name": f"Cells of {rows}, columns {c0}-{c0 + TC - 1}",
                               "short": f"R{r0}-{r0 + TR - 1} col{c0}-{c0 + TC - 1}", "color": "#40c4ff",
                               "parent": band(TR * ti),
                               "source": f"[assumed] grouping of {TR} x {TC} cells for the schematic only, not in the paper"})
    for i in range(N):
        for j in range(N):
            u = uid(i, j)
            blocks.append({"id": u, "name": f"Unit cell, row {i + 1}, column {j + 1} (input I{j + 1}, cross output C{i + 1})",
                           "short": f"R{i + 1} C{j + 1}", "color": "#40c4ff", "source": SRC_CELL, "parent": tile(i, j),
                           "gds_path": [f"/{u}"] + [f"/guides/{g}" for g in cell_guides[u]]})
    blocks.append({"id": "ground", "name": "Ground: row strips and ground bus", "short": "Ground", "color": "#ffab40",
                   "source": "[measured: Fig. 5 die, strips between the pad rows and the bright bus at the right edge; close-up, ground tap and ground symbol]",
                   "gds_path": ["/ground"]})
    blocks.append({"id": "marks", "name": "Dark rectangles east of the last pad column (not identified)", "short": "Marks",
                   "color": "#9fa8da", "source": "[measured: Fig. 5 die]", "gds_path": ["/marks"]})

    for i in range(N):
        for j in range(N):
            u = uid(i, j)
            x, y = p.cell(i, j)
            loc = f"row {i + 1}, column {j + 1}"

            def add(leaf: str, u: str = u, x: float = x, y: float = y, **kw) -> None:
                b = leaf_box[leaf]
                inst.append({"id": f"{u}_{leaf}", **kw, "block": u, "conf": "I",
                             "bbox_px": bb_px((b[0] + x, b[1] + y, b[2] + x, b[3] + y)), "source": kw["source"] + BOX})

            add("ring", name=f"Ring, {loc}", short="Ring", category="ring", symbol="ring", ports=["o1", "o2", "o3", "o4"],
                source="[paper: p.4 Sec. 3, 8 um radius ring in each unit cell] [measured: close-up, ring north-east of the crossing]")
            add("xing", name=f"Crossing, {loc}", short="X", category="xing", symbol="crossing", ports=["o1", "o2", "o3", "o4"],
                source="[paper: p.4 Sec. 3, waveguide crossing in each unit cell; p.5 Fig. 5 inset] [assumed: core design not stated]")
            add("pch", name=f"Photoconductive heater, {loc}", short="Heater", category="heater", symbol="phase",
                ports={"electrical": ["e1", "e2"]},
                source="[paper: p.3-4 Sec. 2B, n-doped quarter of the ring, 12.55 um, one contact pad for sensing and tuning; p.5 Fig. 5 resistor] [measured: close-up contacts]")
            add("lead", name=f"Lead to the pad, {loc}", short="Lead", category="lead", ports={"electrical": ["e1", "e2"]},
                source="[measured: close-up, lead from the ring centre to the vias under the pad]", symbol="box")
            add("pad", name=f"Contact pad, {loc}", short="Pad", category="pad", symbol="pad", ports={"electrical": ["e1"]},
                source="[paper: p.4 Sec. 3, 80 um x 80 um contact pads] [measured: Fig. 5 pad lattice]")
            add("gtap", name=f"Ground tap, {loc}", short="GND tap", category="gnd", ports={"electrical": ["e1", "e2"]},
                source="[measured: close-up, metal between two dark lines from the outer contact to the row strip; ground symbol of Fig. 5]",
                symbol="box")
            add("dots", name=f"Dot row west of the pad, {loc} (not identified)", short="Dots", category="mark",
                source="[measured: close-up, dark bar with eight light squares]", symbol="box", ports=[])
            sig = f"{u}_sig"
            src_e = "[paper: p.4, the same contact pad reads the photocurrent and drives the heater] [measured: close-up, lead and vias]"
            conns.append({"from": f"{u}_pch.e1", "to": f"{u}_lead.e1", "kind": "electrical", "net": sig, "route": "flow", "source": src_e})
            conns.append({"from": f"{u}_lead.e2", "to": f"{u}_pad.e1", "kind": "electrical", "net": sig, "route": "flow", "source": src_e})
            conns.append({"from": f"{u}_pch.e2", "to": f"{u}_gtap.e1", "kind": "electrical", "net": "gnd", "route": "flow",
                          "source": "[paper: p.5 Fig. 5, ground symbol on the heater] [measured: close-up, outer contact under the ground tap]"})
            conns.append({"from": f"{u}_gtap.e2", "to": f"strip_{i + 1:02d}.e{j + 1}", "kind": "electrical", "net": "gnd",
                          "source": "[measured: close-up and die, the tap joins the strip above the pad row]"})
            conns.append({"from": f"{u}_ring.o2", "to": f"{u}_xing.o2",
                          "source": "[paper: p.4-5 Fig. 5, column guide past the ring into the crossing]"})
            conns.append({"from": f"{u}_xing.o3", "to": f"{u}_ring.o3",
                          "source": "[paper: p.4-5 Fig. 5, row guide from the crossing past the ring]"})
            nets.append({"name": sig, "source": "[paper: p.4, one contact pad per ring] [measured: close-up]"})
    nets.append({"name": "gnd", "source": "[paper: p.5 Fig. 5, ground symbol] [measured: die, strips joined under the ground bus]"})

    for gu in p.guides:
        L = gu.length
        if gu.vertical:
            b = (gu.xy[0] - 1.0, gu.xy[1], gu.xy[0] + 1.0, gu.xy[1] + L)
        else:
            b = (gu.xy[0], gu.xy[1] - 1.0, gu.xy[0] + L, gu.xy[1] + 1.0)
        k = gu.id.split("_")
        if k[0] == "wv":
            i, j = int(k[1]) - 1, int(k[2]) - 1
            nm = f"Column guide {j + 1} into the ring of row {i + 1}" + (" (from the top edge)" if i == 0 else "")
        elif k[0] == "wh":
            i, j = int(k[1]) - 1, int(k[2]) - 1
            nm = f"Row guide {i + 1} out of the ring of column {j + 1}" + (" (to the right edge)" if j == N - 1 else "")
        elif k[0] == "wb":
            i, j = N - 1, int(k[1]) - 1
            nm = f"Column guide {j + 1} to the bottom edge"
        else:
            i, j = int(k[1]) - 1, 0
            nm = f"West end of row guide {i + 1}"
        inst.append({"id": gu.id, "name": nm, "short": "w", "category": "wg", "block": guide_cell(gu.id), "conf": "I", "symbol": "box",
                     "bbox_px": bb_px(b), "source": "[paper: p.4-5 Fig. 5, cross grid of bus guides] [measured: Fig. 5]" + BOX})
        if gu.a and gu.b:
            conns.append({"from": gu.a, "to": gu.b, "via": gu.id, "source": "[paper: p.4-5 Fig. 5, cross grid] [measured: Fig. 5 lattice]"})
        elif gu.b:
            conns.append({"from": f"{gu.id}.o2", "to": gu.b, "source": "[measured: Fig. 5, the row guide runs on to the left edge]"})

    withheld = "the coupler of this port is not on the picture (the guide is drawn to the picture edge); the paper does not state the coupling"
    for j in range(N):
        inst.append({"id": f"in{j + 1:02d}", "name": f"Input I{j + 1} (coupler not drawn)", "short": f"I{j + 1}", "category": "io",
                     "block": tile(0, j), "symbol": "terminator", "ports": ["o1"], "withheld": withheld,
                     "source": f"[paper: p.5 Fig. 5, input I{j + 1} at the top of column {j + 1}]"})
        inst.append({"id": f"bar{j + 1:02d}", "name": f"Bar output B{j + 1} (coupler not drawn)", "short": f"B{j + 1}", "category": "io",
                     "block": tile(N - 1, j), "symbol": "terminator", "ports": ["o1"], "withheld": withheld,
                     "source": f"[paper: p.5 Fig. 5, bar output B{j + 1} at the bottom of column {j + 1}]"})
    for i in range(N):
        inst.append({"id": f"cr{i + 1:02d}", "name": f"Cross output C{i + 1} (coupler not drawn)", "short": f"C{i + 1}", "category": "io",
                     "block": tile(i, N - 1), "symbol": "terminator", "ports": ["o1"], "withheld": withheld,
                     "source": f"[paper: p.5 Fig. 5, cross output C{i + 1} at the right of row {i + 1}]"})

    for i, st in enumerate(p.strips):
        nm = f"Ground strip above pad row {i + 1}" + (" (cut by the top edge of the picture)" if st["cut"] else "")
        inst.append({"id": st["id"], "name": nm, "short": f"Strip {i + 1}", "category": "gnd", "block": "ground", "conf": "I",
                     "symbol": "box", "ports": {"electrical": [f"e{k}" for k in range(1, N + 2)]}, "bbox_px": bb_px(st["box"]),
                     "source": "[measured: Fig. 5 die, two dark edge lines 28.5 um apart between the pad rows, run into the ground bus; close-up, lower edge]" + BOX})
        conns.append({"from": f"{st['id']}.e{N + 1}", "to": f"gbus.e{i + 1}", "kind": "electrical", "net": "gnd",
                      "source": "[measured: Fig. 5 die, the strip edges run into the bright bus and end on a lighter joint]"})
    inst.append({"id": "gbus", "name": "Ground bus along the right edge", "short": "GND bus", "category": "gnd", "block": "ground",
                 "conf": "I", "symbol": "pad", "ports": {"electrical": [f"e{k}" for k in range(1, N + 1)]}, "bbox_px": bb_px(p.bus),
                 "source": "[measured: Fig. 5 die, bright bus x 1337.5-1379.5 px over the full height] [assumed: pad metal with an opening, like the pads]" + BOX})
    for k, b in enumerate(p.marks, start=1):
        inst.append({"id": f"mark_{k:02d}", "name": f"Dark rectangle east of row {k} (not identified)", "short": f"Mark {k}",
                     "category": "mark", "block": "marks", "conf": "I", "symbol": "box", "ports": [], "bbox_px": bb_px(b),
                     "source": "[measured: Fig. 5 die, dark rectangle 37 x 75 um]" + BOX})

    note = check_graph(conns)

    L: list[str] = []
    w = L.append
    w("# Netlist of the 16 x 16 silicon ring switch of Jayatilleka et al. (schema pic-netlist/2; reference:")
    w("# pic_layouts/harness/schematic.py). Generated by netlist_gen.py, do not edit: edit that file, not this one.")
    w("# Instance id = GDS instance name, or <unit cell>_<part>. Locators: pages of the Optica article (p.1 = page 84).")
    w(f"# bbox_px: image px of Fig. 5 (references/fig5_die.png). Graph check: {note}.")
    w("schema: pic-netlist/2")
    w(f"chip: {fmt({'id': TOP, 'name': '16 x 16 silicon ring resonator switch with photoconductive heaters (Jayatilleka et al. 2019)'})}")
    w("\ncategories:")
    for k, (n, c, dsc) in CATS.items():
        w(f"  {k}: {fmt({'name': n, 'color': c, 'desc': dsc})}")
    w("\nblocks:")
    for b in blocks:
        w(f"  - {fmt(b)}")
    w("\ninstances:")
    for e in inst:
        w(f"  - {fmt(e)}")
    w("\nconnections:")
    for c in conns:
        w(f"  - {fmt(c)}")
    w("\nstated_counts:")
    w(f"  unit_cells: {fmt({'count': 256, 'ids': '^u[0-9][0-9]_[0-9][0-9]_ring$', 'source': '[paper: p.4 Sec. 3, 256 unit cells] one ring in each'})}")
    w(f"  rings: {fmt({'count': 256, 'category': 'ring', 'source': '[paper: p.4 Sec. 3, 256 unit cells, each with one 8 um ring]'})}")
    w(f"  crossings: {fmt({'count': 256, 'category': 'xing', 'source': '[paper: p.4 Sec. 3, ring and waveguide crossing in each unit cell]'})}")
    w(f"  heaters: {fmt({'count': 256, 'category': 'heater', 'source': '[paper: p.3-4, a photoconductive heater in each ring]'})}")
    w(f"  pads: {fmt({'count': 256, 'category': 'pad', 'source': '[paper: p.4, 80 um x 80 um contact pads, one per ring (p.3)]'})}")
    w(f"  inputs: {fmt({'count': 16, 'ids': '^in[0-9][0-9]$', 'source': '[paper: p.5 Fig. 5, inputs I1-I16]'})}")
    w(f"  bar_outputs: {fmt({'count': 16, 'ids': '^bar[0-9][0-9]$', 'source': '[paper: p.5 Fig. 5, bar outputs B1-B16]'})}")
    w(f"  cross_outputs: {fmt({'count': 16, 'ids': '^cr[0-9][0-9]$', 'source': '[paper: p.5 Fig. 5, cross outputs C1-C16]'})}")
    w("\nnets:")
    for n in nets:
        w(f"  - {fmt(n)}")
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true, clear_wires: true}")
    (CHIP / "netlist.yaml").write_text("\n".join(L) + "\n")
    print(f"wrote netlist.yaml: {len(blocks)} blocks, {len(inst)} instances, {len(conns)} connections, {len(nets)} nets; {note}")


if __name__ == "__main__":
    main()
