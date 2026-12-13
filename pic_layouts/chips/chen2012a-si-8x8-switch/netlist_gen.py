"""Generate netlist.yaml (schema pic-netlist/2) of the Chen et al. 8 x 8 switch-and-select silicon switch.

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances and connections come from
the placement plan (blocks/plan.py: config/placement.yaml measured anchors + config/cells.yaml dimensions), the same
geometry the build draws; bbox_px are image px of references/fig2a.png computed from that plan (anchors measured on
the picture, extents from the stated or measured dimensions), so every box is conf I.

Each run walks all 64 input-output paths through the connections (coupler -> 1x8 unit -> row -> joint -> vertical ->
8x1 unit -> coupler; a 1x2 cell joins either west port to either east port) and counts the crossings on each path's
own row and vertical; it stops when a path breaks or a count differs from the topology (I1-O1 0, I1-O8 49).

Schematic views: root = inputs, input units, network, output units, outputs, the two pad sides and the two
ground pads with their buses (top level, so every view draws each heater's ground end apart from its pad); each unit splits
into its seven switch cells (each cell with its two heaters); the network splits
into eight groups by input port and those into one block per path (its row, crossings on its row, joint, vertical);
each pad side into one group per unit (its 14 pads and signal lines).

Run from the repository root:
    uv run python -m pic_layouts.chips.chen2012a-si-8x8-switch.netlist_gen
"""

from __future__ import annotations

import json
from collections import defaultdict, deque
from pathlib import Path

import numpy as np

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "chen2012a_si_8x8_switch"

CATS = {
    "mzi": ("1x2 switch cell", "#ffd740", "symmetric MZI with two adiabatic 50/50 splitters and two TiN phase shifters"),
    "heater": ("Heater", "#ff8a65", "TiN thermo-optic phase shifter on one MZI arm"),
    "crossing": ("Crossing", "#b388ff", "crossing of two 6 um shallow-etched ridge waveguides"),
    "taper": ("Ridge-rib transition", "#80cbc4", "exponential taper between the 6 um ridge and the narrow rib"),
    "coupler": ("Edge coupler", "#69f0ae", "silicon inverse taper with a SiO2 cantilever at the die edge"),
    "pad": ("Probe pad", "#ffcc80", "heater probe pads and the two shared ground pads"),
    "trace": ("Metal line", "#ffab40", "heater leads, bus lanes and ground buses"),
    "wg": ("Waveguide", "#4dd0e1", "routed waveguides: unit hairpins and S-bends, ridge segments, joints, fan routes"),
}
BOX_SRC = " [picture box: plan geometry at the measured anchors]"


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


def bb_px(b: tuple[float, float, float, float]) -> list[float]:
    x0, y0, x1, y1 = geom.bbox_um_to_px(b)
    return [round(float(min(x0, x1)), 2), round(float(min(y0, y1)), 2), round(float(max(x0, x1)), 2),
            round(float(max(y0, y1)), 2)]


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks.assemble import _cell
    from .blocks.plan import N, crossings_per_path, plan

    p = plan()
    cbox: dict[tuple, tuple[float, float, float, float]] = {}

    def dev_bbox(d) -> tuple[float, float, float, float]:
        key = (d.kind, d.variant)
        if key not in cbox:
            b = _cell(d).dbbox()
            cbox[key] = (b.left, b.bottom, b.right, b.top)
        x0, y0, x1, y1 = cbox[key]
        pts = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
        c, s = np.cos(np.radians(d.rot)), np.sin(np.radians(d.rot))
        P = pts @ np.array([[c, s], [-s, c]]) + np.array(d.xy)
        return float(P[:, 0].min()), float(P[:, 1].min()), float(P[:, 0].max()), float(P[:, 1].max())

    XG = 8  # row crossings per schematic sub-block
    chunk: dict[str, str] = {}
    for (u, k), info in p.paths.items():
        if info["row_x"] <= XG:
            continue
        xids = [d.id for d in p.devs.values() if d.kind == "crossing" and d.id.startswith(f"x{u}{k}_")]
        xids.sort(key=lambda i: p.devs[i].xy[0])
        for i, xid in enumerate(xids):
            chunk[xid] = f"net_p{u}{k}_c{i // XG + 1}"
            chunk[f"p{u}{k}_r{i + 1}"] = chunk[xid]  # the row segment east of crossing i

    def group_of(dev_or_wire_id: str, block: str, sub: str | None) -> str:
        if dev_or_wire_id in chunk:
            return chunk[dev_or_wire_id]
        if sub:
            return sub
        if block in ("metal_in", "metal_out"):
            side = "in" if block == "metal_in" else "out"
            if dev_or_wire_id.startswith(("gpad", "gnd")):
                return f"{block}_gnd"
            hid = dev_or_wire_id
            if hid.startswith("s_"):
                hid = hid[2:]
            elif hid.startswith(("pt", "pr")):
                hid = pad_heater[dev_or_wire_id]
            return f"{block}_{hid.split('_')[0][len(side):]}"
        return block

    pad_heater = {}
    for e in p.econn:
        a, b = e["from"].split(".")[0], e["to"].split(".")[0]
        if b.startswith(("pt", "pr")):
            pad_heater[b] = a

    L: list[str] = []
    w = L.append
    w("# Netlist of the 8 x 8 switch-and-select silicon optical switch of Chen et al. (schema pic-netlist/2; reference:")
    w("# pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one. Instance id = GDS")
    w("# instance name. Locators: Chen and Chen, Opt. Express 20(17), 18977 (2012), page numbers of the 9-page article.")
    w("# bbox_px: image px of Fig. 2(a) (references/fig2a.png) from blocks/plan.py (measured anchors, stated or")
    w("# measured extents). Optical connections follow the light from input to output.")
    w("schema: pic-netlist/2")
    w(f"chip: {fmt({'id': TOP, 'name': '8 x 8 silicon switch-and-select optical switch (Chen et al. 2012)'})}")
    w("\ncategories:")
    for k, (n, c, dsc) in CATS.items():
        w(f"  {k}: {fmt({'name': n, 'color': c, 'desc': dsc})}")

    S_ARCH = "[paper: p.2-3 Sec. 2, switch-and-select architecture of N 1xN and N Nx1 units and a passive crossover, Fig. 1]"

    def cell_blocks(unit: str) -> None:
        """One schematic group per switch cell of a unit: the cell and its two heaters side by side."""
        for cid, (nm, sh) in p.misc["cell_names"].items():
            if cid.rsplit("_", 1)[0] == unit:
                blocks.append({"id": cid, "name": nm, "short": sh, "parent": unit, "color": "#ffd740",
                               "source": "[paper: p.4 Sec. 3.1, each 1x2 cell with two thermo-optic phase shifters]"})

    blocks: list[dict] = [
        {"id": "inputs", "name": "Input couplers and routes", "short": "Inputs", "color": "#69f0ae",
         "gds_path": ["/inputs"], "source": "[paper: p.6 inverse-taper couplers] [measured: Fig. 2(a) left edge]"},
        {"id": "in_array", "name": "Input switch array (eight 1x8 units)", "short": "Input units", "color": "#ffd740",
         "source": S_ARCH},
    ]
    for u in range(1, N + 1):
        blocks.append({"id": f"in{u}", "name": f"1x8 switch unit of input I{u}", "short": f"I{u} unit",
                       "parent": "in_array", "color": "#ffd740", "gds_path": [f"/in{u}"],
                       "source": "[paper: p.4 Sec. 3.1, Fig. 2(b)] [measured: Fig. 2(a) left column]"})
        cell_blocks(f"in{u}")
    blocks.append({"id": "network", "name": "Passive crossover network", "short": "Network", "color": "#b388ff",
                   "gds_path": ["/network"], "source": "[paper: p.5 Sec. 3.2, Fig. 2(d)] [measured: Fig. 2(a)]"})
    for h, (u0, u1) in enumerate(((1, 4), (5, 8)), start=1):
        blocks.append({"id": f"net_h{h}", "name": f"Rows of inputs I{u0}-I{u1}", "short": f"I{u0}-I{u1} rows",
                       "parent": "network", "color": "#b388ff",
                       "source": "[paper: p.2 Fig. 1, output k of input unit u to output unit k]"})
    for u in range(1, N + 1):
        blocks.append({"id": f"net_u{u}", "name": f"Rows of input I{u}", "short": f"I{u} rows",
                       "parent": f"net_h{1 if u <= 4 else 2}",
                       "color": "#b388ff", "source": "[paper: p.2 Fig. 1, output k of input unit u to output unit k]"})
        for gq, (k0, k1) in enumerate(((1, 4), (5, 8))):  # two groups of four paths: shorter chains per view
            blocks.append({"id": f"net_u{u}_{'ab'[gq]}", "name": f"Rows of input I{u} to outputs O{k0}-O{k1}",
                           "short": f"I{u} to O{k0}-O{k1}", "parent": f"net_u{u}", "color": "#b388ff",
                           "source": "[paper: p.2 Fig. 1, output k of input unit u to output unit k]"})
        for k in range(1, N + 1):
            blocks.append({"id": f"net_p{u}{k}", "name": f"Path I{u} to O{k}: row, joint and vertical",
                           "short": f"I{u}-O{k}", "parent": f"net_u{u}_{'a' if k <= 4 else 'b'}", "color": "#b388ff",
                           "source": "[paper: p.2 Fig. 1] [measured: Fig. 2(a) row and vertical of this path]"})
            nx = p.paths[(u, k)]["row_x"]
            if nx > XG:
                nc = -(-nx // XG)
                half = -(-nc // 2) if nc > 4 else nc  # more than four chunks: two halves of chunks
                for gi in range(2 if nc > 4 else 0):
                    c0, c1 = gi * half * XG + 1, min(nx, (gi + 1) * half * XG)
                    blocks.append({"id": f"net_p{u}{k}_g{gi + 1}",
                                   "name": f"Path I{u} to O{k}: row crossings {c0}-{c1}",
                                   "short": f"Crossings {c0}-{c1}", "parent": f"net_p{u}{k}",
                                   "color": "#b388ff", "source": "[measured: Fig. 2(a) row of this path]"})
                for c0 in range(0, nx, XG):
                    ci = c0 // XG
                    par = f"net_p{u}{k}_g{ci // half + 1}" if nc > 4 else f"net_p{u}{k}"
                    blocks.append({"id": f"net_p{u}{k}_c{ci + 1}",
                                   "name": f"Path I{u} to O{k}: row crossings {c0 + 1}-{min(nx, c0 + XG)}",
                                   "short": f"Crossings {c0 + 1}-{min(nx, c0 + XG)}", "parent": par,
                                   "color": "#b388ff", "source": "[measured: Fig. 2(a) row of this path]"})
    blocks.append({"id": "out_array", "name": "Output switch array (eight 8x1 units)", "short": "Output units",
                   "color": "#ffd740", "source": S_ARCH})
    for k in range(1, N + 1):
        blocks.append({"id": f"out{k}", "name": f"8x1 switch unit of output O{k}", "short": f"O{k} unit",
                       "parent": "out_array", "color": "#ffd740", "gds_path": [f"/out{k}"],
                       "source": "[paper: p.2-4 Sec. 2-3.1] [measured: Fig. 2(a) bottom row]"})
        cell_blocks(f"out{k}")
    blocks.append({"id": "outputs", "name": "Output routes and couplers", "short": "Outputs", "color": "#69f0ae",
                   "gds_path": ["/outputs"], "source": "[paper: p.6 inverse-taper couplers] [measured: Fig. 2(a) bottom edge]"})
    for side, nm, _pads in (("in", "Input-array heater pads and buses (top)", "top"),
                           ("out", "Output-array heater pads and buses (right)", "right")):
        blk = f"metal_{side}"
        blocks.append({"id": blk, "name": nm, "short": f"{'Top' if side == 'in' else 'Right'} pads",
                       "color": "#ffcc80", "gds_path": [f"/{blk}"],
                       "source": "[paper: p.4 224 heaters on two shared ground pads] [measured: Fig. 2(a) pad rows]"})
        for i in range(1, N + 1):
            lbl = f"I{i}" if side == "in" else f"O{i}"
            blocks.append({"id": f"{blk}_{i}", "name": f"Pads and signal lines of the {lbl} unit heaters",
                           "short": f"{lbl} unit pads", "parent": blk, "color": "#ffcc80",
                           "source": "[measured: Fig. 2(a) bus fan-out and pad row]"})
        blocks.append({"id": f"{blk}_gnd", "name": f"Ground pad and bus of the {'input' if side == 'in' else 'output'} array",
                       "short": f"{'Top' if side == 'in' else 'Right'} ground pad and bus", "color": "#ffab40",
                       "source": "[paper: p.4 two shared ground pads] [measured: Fig. 2(a)-(b) ground bus]"})

    w("\nblocks:")
    for b in blocks:
        d = {k: b[k] for k in ("id", "name", "short", "color", "source")}
        for k in ("parent", "gds_path"):
            if b.get(k):
                d[k] = b[k]
        w(f"  - {fmt(d)}")

    sym = {"mzi": "mzi", "heater": "phase", "crossing": "crossing", "taper": "box", "coupler": "edge", "pad": "pad",
           "gpad": "pad"}
    ports = {"mzi": ["o1", "o2", "o3", "o4"], "heater": {"electrical": ["e1", "e2"]}, "crossing": ["o1", "o2", "o3", "o4"],
             "taper": ["o1", "o2"], "coupler": ["o1"], "pad": {"electrical": ["e1"]}, "gpad": {"electrical": ["e1"]}}
    short = {"mzi": "SW", "heater": "H", "crossing": "X", "taper": "T", "coupler": "EC", "pad": "P", "gpad": "GND"}
    w("\ninstances:")
    used: set[str] = set()
    for d in p.devs.values():
        cat = "pad" if d.kind == "gpad" else d.kind
        e = {"id": d.id, "name": d.name, "short": short[d.kind], "category": cat,
             "block": group_of(d.id, d.block, d.sub), "symbol": sym[d.kind], "ports": ports[d.kind], "conf": "I",
             "bbox_px": bb_px(dev_bbox(d)), "source": d.src + BOX_SRC}
        w(f"  - {fmt(e)}")
        used.add(d.id)
    parent = {b["id"]: b.get("parent") for b in blocks}

    def chain(b: str) -> list[str]:
        out = [b]
        while parent.get(out[-1]):
            out.append(str(parent[out[-1]]))
        return out

    def out_node(view: str, grp: str) -> tuple[str, str]:
        """Where a device of block `grp` sits seen from the view of block `view` (schematic.py Hy.loc rule)."""
        ch = chain(grp)
        if view in ch:
            return ("in", grp)
        for a in chain(view)[1:]:
            if a in ch:
                return ("out", grp if grp == a else ch[ch.index(a) - 1])
        return ("out", "")

    def via_block(wi) -> str:
        """The wire's own group, unless both its end devices sit behind the same outside node of that group's view
        (a vertical between two row crossings of one other half or input): the schematic would drop that wire, so it
        goes to the block of its first end crossing, where it is drawn from the crossing to an outside port. A wire
        with an end in a sub-block of its group (the row segment west of the first row crossing) goes into that
        sub-block."""
        g = group_of(wi.id, wi.block, wi.sub)
        ends = [group_of(d, p.devs[d].block, p.devs[d].sub) for d in (wi.a[0], wi.b[0])]
        la, lb = out_node(g, ends[0]), out_node(g, ends[1])
        if la == lb and la[0] == "out":
            return ends[0]
        for x in ends:  # an end inside a sub-block of g: g's own view and the sub-block's port would both carry it
            if x != g and g in chain(x):
                return x
        return g

    for wi in p.wires:
        P = wi.pts
        hw = wi.width / 2 + wi.slab
        bb = (float(P[:, 0].min() - hw), float(P[:, 1].min() - hw), float(P[:, 0].max() + hw), float(P[:, 1].max() + hw))
        e = {"id": wi.id, "name": wi.name, "short": "w", "category": "wg", "block": via_block(wi),
             "symbol": "box", "conf": "I", "bbox_px": bb_px(bb), "source": wi.src + BOX_SRC}
        w(f"  - {fmt(e)}")
        used.add(wi.id)
    for m in p.metal:
        A = np.vstack(m.lines)
        hw = max(m.widths) / 2
        bb = (float(A[:, 0].min() - hw), float(A[:, 1].min() - hw), float(A[:, 0].max() + hw), float(A[:, 1].max() + hw))
        e = {"id": m.id, "name": m.name, "short": "m", "category": "trace", "block": group_of(m.id, m.block, None),
             "conf": "I", "schematic": False, "bbox_px": bb_px(bb), "source": m.src + BOX_SRC}
        w(f"  - {fmt(e)}")
        used.add(m.id)

    w("\nconnections:")
    for wi in p.wires:
        w(f"  - {fmt({'from': f'{wi.a[0]}.{wi.a[1]}', 'to': f'{wi.b[0]}.{wi.b[1]}', 'via': wi.id, 'source': wi.src})}")
    for e in p.econn:
        w(f"  - {fmt({'from': e['from'], 'to': e['to'], 'kind': 'electrical', 'net': e['net'], 'source': e['source']})}")

    w("\nstated_counts:")
    sc = [
        ("switch_cells", 112, "category: mzi", "[paper: p.3 Table 1, 2N(N-1) = 112 MZI switch cells for N = 8]"),
        ("heaters", 224, "category: heater", "[paper: p.4, the chip has 224 heaters]"),
        ("ground_pads", 2, "ids: '^gpad_(in|out)$'", "[paper: p.4, all heaters connected to two shared ground pads]"),
        ("inputs", 8, "ids: '^ci[1-8]$'", "[paper: p.1 8 x 8 switch, inputs I1-I8 (Fig. 1)]"),
        ("outputs", 8, "ids: '^co[1-8]$'", "[paper: p.1 8 x 8 switch, outputs O1-O8 (Fig. 1)]"),
        ("transitions", 256, "category: taper",
         "[paper: p.6 Fig. 4(b), four ridge-rib transitions on the I1-O1 path] x 64 paths, one row and one vertical each"),
    ]
    for k, n, sel, src in sc:
        w(f"  {k}: {{count: {n}, {sel}, source: {q(src)}}}")
    w("\nnets:")
    for e in p.econn:
        if e["net"].endswith("/gnd"):
            continue
        w(f"  - {fmt({'name': e['net'], 'source': '[paper: p.4 TiN heater, about 1 kOhm] signal end of the heater, to its pad'})}")
    for side in ("in", "out"):
        w(f"  - {fmt({'name': f'metal_{side}/gnd', 'source': '[paper: p.4 all heaters connected to two shared ground pads]'})}")
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true}")
    out = CHIP / "netlist.yaml"
    out.write_text("\n".join(L) + "\n")

    # ---- path walk ------------------------------------------------------------------------------------------------
    adj: dict[tuple[str, str], set] = defaultdict(set)
    for wi in p.wires:
        adj[wi.a].add(wi.b)
        adj[wi.b].add(wi.a)
    inner = {"mzi": {"o1": ["o3", "o4"], "o2": ["o3", "o4"], "o3": ["o1", "o2"], "o4": ["o1", "o2"]},
             "crossing": {"o1": ["o3"], "o3": ["o1"], "o2": ["o4"], "o4": ["o2"]},
             "taper": {"o1": ["o2"], "o2": ["o1"]}, "coupler": {"o1": []}}
    cp = crossings_per_path()
    bad = []
    for u in range(1, N + 1):
        # breadth-first from the input coupler; record predecessor to recover the path to each output coupler
        start = (f"ci{u}", "o1")
        prev = {start: None}
        dq = deque([start])
        while dq:
            node = dq.popleft()
            nxt = set(adj[node])
            d = p.devs.get(node[0])
            if d is not None and node != start:
                nxt |= {(node[0], pp) for pp in inner[d.kind][node[1]]}
            for nb in nxt:
                if nb not in prev:
                    prev[nb] = node
                    dq.append(nb)
        for k in range(1, N + 1):
            end = (f"co{k}", "o1")
            if end not in prev:
                bad.append(f"I{u}-O{k}: no path")
                continue
            walk, nd = [], end
            while nd is not None:
                walk.append(nd)
                nd = prev[nd]
            nx = len({n[0] for n in walk if n[0].startswith("x")})
            if nx != cp[(u, k)]:
                bad.append(f"I{u}-O{k}: {nx} crossings walked, {cp[(u, k)]} expected")
    if bad:
        raise SystemExit("path walk: " + "; ".join(bad[:10]))
    print(f"wrote {out.name}: {len(used)} instances, {len(p.wires)} optical + {len(p.econn)} electrical connections; "
          f"64 paths walked end to end, crossings per path {min(cp.values())}-{max(cp.values())} "
          f"(I1-O1 {cp[(1, 1)]}, I1-O8 {cp[(1, 8)]}), total crossings {sum(1 for d in p.devs.values() if d.kind == 'crossing')}")


if __name__ == "__main__":
    main()
