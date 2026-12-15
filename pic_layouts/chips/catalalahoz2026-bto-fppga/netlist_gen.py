"""Generate netlist.yaml (schema pic-netlist/2) of the barium titanate programmable mesh of Catala-Lahoz et al. (2026).

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances and connections come from the
placement plan (blocks/plan.py), the same geometry the build draws. bbox_px are image px of the Fig. 1(e) picture
computed from that plan (measured anchors, stated or measured extents), so drawn boxes are conf I; the fill is conf L.

Each run checks the graph against the paper: 58 cells, 99 links, 34 free ends; the routed path of the supplement's
Fig. S3 (input 3 through cells 0, 1, 9, 15, 22, 28, 29, 30, 31, 32 to output 16) must be a chain of links between the
right ports; the four paths of Fig. 4(b) must be reachable; and every optical port must reach others through the cells
(light entering a cell at one end leaves at the other). It stops when one fails.

Schematic views: root = three groups of three columns, the ground cross bars, the test structures and the fill. A
column holds its unit cells (two couplers, two phase shifters, the shared electrode), the links and optical ports at its
right cell ends, those that stay at its left cell ends, and its leads with pads and ground strip. Every guide between two
cells is a device with two ends, so a wire always runs from the right end of a cell to a link and from there to the left
end of a cell, as on the picture, and no wire has to pass a box (the mesh itself is reciprocal).

Run from the repository root:
    uv run python -m pic_layouts.chips.catalalahoz2026-bto-fppga.netlist_gen
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict, deque
from pathlib import Path

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "catalalahoz2026_bto_fppga"

CATS = {
    "mmi": ("2 x 2 coupler", "#ffd740", "50:50 multimode interference coupler at one end of a unit cell"),
    "ps": ("Phase shifter", "#ff8a65", "non-volatile barium titanate phase shifter, 350 um long, one per arm"),
    "com": (
        "Centre electrode",
        "#ffab91",
        "electrode shared by the two phase shifters of a cell, tied to the ground strip",
    ),
    "bto": ("BTO window", "#80cbc4", "barium titanate film window over both arms of a cell"),
    "gc": ("Grating coupler", "#69f0ae", "grating couplers of the 34 optical ports (under the fibre array, not drawn)"),
    "lead": ("Lead", "#ffcc80", "metal line from one phase shifter to its bond pad or to the picture edge"),
    "pad": ("Bond pad", "#ffe0b2", "die-edge bond pads; those beyond the picture are not drawn"),
    "strip": ("Ground strip", "#ffab40", "gold strip joining the centre electrodes of one column"),
    "test": (
        "Test structure",
        "#b388ff",
        "test couplers, pad and lines at the top of the picture, not part of the mesh",
    ),
    "fill": ("Fill and edge", "#9fa8da", "dummy fill and die-edge lines"),
    "link": ("Link", "#80deea", "guide between two cell ends"),
    "wg": ("Waveguide", "#4dd0e1", "cell arms, port guides and test guides"),
}
BOX = " [picture box: plan geometry at the measured anchors]"
COLOR = {"col": "#ffd740", "ports": "#69f0ae", "ground": "#ffab40", "tests": "#b388ff", "field": "#9fa8da"}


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
    return [
        round(float(min(x0, x1)), 2),
        round(float(min(y0, y1)), 2),
        round(float(max(x0, x1)), 2),
        round(float(max(y0, y1)), 2),
    ]


def check_graph(p) -> str:
    """The stated counts and routed paths against the link list (see the module text)."""
    if (len(p.units), len(p.links), len(p.ports)) != (58, 99, 34):
        raise SystemExit(f"graph: {len(p.units)} cells, {len(p.links)} links, {len(p.ports)} ports")
    other = {}
    for a, b in p.links:
        if a in other or b in other:
            raise SystemExit(f"graph: {a} or {b} used twice")
        other[a], other[b] = b, a
    end_port = {d["end"]: k for k, d in p.ports.items()}
    joined = {frozenset((a.split(".")[0], b.split(".")[0])) for a, b in p.links}
    path = [0, 1, 9, 15, 22, 28, 29, 30, 31, 32]
    for a, b in zip(path[:-1], path[1:], strict=True):
        if frozenset((f"u{a:02d}", f"u{b:02d}")) not in joined:
            raise SystemExit(f"graph: the routed path needs a link between cells {a} and {b}")
    if p.ports["P3"]["end"][:3] != "u00" or p.ports["P16"]["end"][:3] != "u32":
        raise SystemExit("graph: input 3 or output 16 is on the wrong cell")

    def reach(pid: str) -> set[str]:
        start = p.ports[pid]["end"]
        seen, dq, out = {start}, deque([start]), set()
        while dq:
            u, e = dq.popleft().split(".")  # light enters cell u at end e
            for lev in "ns":
                x = f"{u}.{lev}{'e' if e[1] == 'w' else 'w'}"
                if x in end_port:
                    out.add(end_port[x])
                elif other[x] not in seen:
                    seen.add(other[x])
                    dq.append(other[x])
        return out

    n = {pid: reach(pid) - {pid} for pid in p.ports}
    for a, b in (("P3", "P16"), ("P2", "P15"), ("P7", "P27"), ("P10", "P24"), ("P32", "P19")):
        if b not in n[a]:
            raise SystemExit(f"graph: no path from port {a[1:]} to port {b[1:]}")
    lo = min(len(v) for v in n.values())
    if lo == 0:
        raise SystemExit("graph: a port reaches no other port")
    return f"every port reaches at least {lo} ports through the cells; the five routed paths of the paper exist"


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks.plan import COLS, columns, plan
    from .cells import devices as dv
    from .cells.common import params

    p = plan()
    note = check_graph(p)
    L: list[str] = []
    w = L.append
    w("# Netlist of the barium titanate programmable mesh of Catala-Lahoz et al. (schema pic-netlist/2; reference:")
    w(
        "# pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one. Instance id = GDS"
    )
    w("# instance name, or <unit cell>_<part>. Locators: page numbers of the 24-page arXiv version 2601.07456 of the")
    w("# Nature Photonics paper (doi:10.1038/s41566-026-01934-y). bbox_px: image px of Fig. 1(e).")
    w("schema: pic-netlist/2")
    w(f"chip: {fmt({'id': TOP, 'name': 'Barium titanate programmable photonic mesh (Catala-Lahoz et al. 2026)'})}")
    w("\ncategories:")
    for k, (n, c, dsc) in CATS.items():
        w(f"  {k}: {fmt({'name': n, 'color': c, 'desc': dsc})}")

    cols = columns()

    def home(wi) -> str:
        """Block of a link or port guide: at a right cell end the block "right" of that column, else (both ends are
        left cell ends, or a port at a left cell end) the block "left" of its column, in two halves except for
        column 1 (the wires from the column before pass between the halves); in a column of five the
        guides of its two ports belong to their cells."""
        ends = [e[0] for e in (wi.a, wi.b) if "_mmi_" in e[0]]
        right = [u for u in ends if u.endswith("_mmi_e")]
        if right:
            return f"right_{COLS[p.units[right[0][:3]]['col']]}"
        us = [p.units[u[:3]] for u in ends]
        k = us[0]["col"]
        if k == 0:
            return "left_a"
        if len(cols[k]) < 8:
            return ends[0][:3]
        return f"left_{COLS[k]}_{'u' if sum(u['row'] for u in us) / len(us) < 4 else 'l'}"

    held_in: dict[str, list[str]] = defaultdict(list)  # GDS paths of the guides of each block
    for wi in p.wires:
        if wi.block in ("links", "ports"):
            held_in[home(wi)].append(f"/{wi.block}/{wi.id}")
    blocks: list[dict] = []
    for g in range(3):  # three groups of three columns keep the top view readable
        blocks.append(
            {
                "id": f"group_{g + 1}",
                "name": f"Columns {3 * g + 1}-{3 * g + 3}: unit cells {cols[3 * g][0]}-{cols[3 * g + 2][-1]}",
                "short": f"Cols {3 * g + 1}-{3 * g + 3}",
                "color": COLOR["col"],
                "source": "[assumed] grouping for the schematic only, not in the paper",
            }
        )
    for k, ns in enumerate(cols):
        cid = f"col_{COLS[k]}"
        blocks.append(
            {
                "id": cid,
                "parent": f"group_{k // 3 + 1}",
                "name": f"Column {k + 1}: unit cells {ns[0]}-{ns[-1]}",
                "short": f"Col {k + 1}",
                "color": COLOR["col"],
                "source": "[paper: p.4; p.19 Fig. S3] [measured: Fig. 1(e), column of cells]",
            }
        )
        for n in ns:
            blocks.append(
                {
                    "id": f"u{n:02d}",
                    "name": f"Unit cell {n}",
                    "short": f"Cell {n}",
                    "parent": cid,
                    "gds_path": [f"/u{n:02d}", *held_in[f"u{n:02d}"]],
                    "color": COLOR["col"],
                    "source": "[paper: p.3 Fig. 1(d); number from p.19 Fig. S3] [measured: Fig. 1(e)]",
                }
            )
        for bid, where, sh in (
            (f"left_{COLS[k]}", "left", "Links left"),
            (f"left_{COLS[k]}_u", "left, upper half", "Upper-left"),
            (f"left_{COLS[k]}_l", "left, lower half", "Lower-left"),
            (f"right_{COLS[k]}", "right", "Links right"),
        ):
            if bid in held_in:
                blocks.append(
                    {
                        "id": bid,
                        "name": f"Links and optical ports of column {k + 1}, {where}",
                        "parent": cid,
                        "short": sh,
                        "gds_path": held_in[bid],
                        "color": COLOR["ports"],
                        "source": "[paper: p.19 Fig. S3; p.8 Fig. 4(b), port numbers] [measured: Fig. 1(e)]",
                    }
                )
        blocks.append(
            {
                "id": f"el_{COLS[k]}",
                "name": f"Leads, bond pads and ground strip of column {k + 1}",
                "short": "Leads",
                "parent": cid,
                "color": CATS["lead"][1],
                "source": "[measured: Fig. 1(e), dark lines and pads]",
            }
        )
    blocks += [
        {
            "id": "ground",
            "name": "Cross bars joining the ground strips",
            "short": "Ground",
            "color": COLOR["ground"],
            "source": "[measured: Fig. 1(c) and 1(e), gold bars]",
        },
        {
            "id": "tests",
            "name": "Test structures at the top of the picture",
            "short": "Tests",
            "color": COLOR["tests"],
            "gds_path": ["/tests"],
            "source": "[paper: p.11, test structures on the same chip] [measured: Fig. 1(e)]",
        },
        {
            "id": "field",
            "name": "Dummy fill and die-edge lines",
            "short": "Fill",
            "color": COLOR["field"],
            "source": "[measured: Fig. 1(e)]",
        },
    ]
    w("\nblocks:")
    for b in blocks:
        d = {k: b[k] for k in ("id", "name", "short", "color", "source")}
        for k in ("parent", "gds_path"):
            if b.get(k):
                d[k] = b[k]
        w(f"  - {fmt(d)}")

    inst: list[dict] = []
    conn: list[dict] = []
    el = lambda *a: {"electrical": list(a)}  # noqa: E731

    def cell_box(c) -> tuple[float, float, float, float]:
        b = c.dbbox()
        return b.left, b.bottom, b.right, b.top

    boxes = {
        "mmi": cell_box(dv.mmi_2x2()),
        "ps": cell_box(dv.ps()),
        "com": cell_box(dv.com()),
        "bto": cell_box(dv.bto()),
        "sb": cell_box(dv.arm_sbend()),
        "gc": cell_box(dv.gc_test()),
    }

    def at(b, xy, mx=False, my=False) -> list[float]:
        x0, y0, x1, y1 = b
        if mx:
            x0, x1 = -x1, -x0
        if my:
            y0, y1 = -y1, -y0
        return bb_px((x0 + xy[0], y0 + xy[1], x1 + xy[0], y1 + xy[1]))

    xm = float(params("mmi")["x"])
    sbx, sby = dv.g(-xm + dv.mmi_half()), dv.mmi_dy()
    group_of = {k: s.group for s in p.strips for k in s.cols}
    S_CELL = "[paper: p.3, balanced interferometer of two 50:50 couplers with a phase shifter on each arm]"
    for u, d in p.units.items():
        n, xy, k = d["n"], d["xy"], d["col"] + 1
        gnd = f"metal/gnd_{group_of[k]}"
        for part, sx, nm in (("mmi_w", -1, "left"), ("mmi_e", 1, "right")):
            inst.append(
                {
                    "id": f"{u}_{part}",
                    "name": f"Coupler, cell {n}, {nm} end",
                    "short": "2x2",
                    "category": "mmi",
                    "block": u,
                    "symbol": "mmi",
                    "ports": ["o1", "o2", "o3", "o4"],
                    "conf": "I",
                    "bbox_px": at(boxes["mmi"], (xy[0] + sx * xm, xy[1])),
                    "source": S_CELL + " [measured: Fig. 1(d), bar at the cell end] [estimate: 5.8 um wide]" + BOX,
                }
            )
        for arm, nm in (("n", "upper"), ("s", "lower")):
            inst.append(
                {
                    "id": f"{u}_ps_{arm}",
                    "name": f"Phase shifter, cell {n}, {nm} arm",
                    "short": "PS",
                    "category": "ps",
                    "block": u,
                    "symbol": "phase",
                    "ports": {"optical": ["o1", "o2"], "electrical": ["e1", "e2"]},
                    "conf": "I",
                    "bbox_px": at(boxes["ps"], xy, my=arm == "s"),
                    "source": "[paper: p.4, 116 barium titanate phase shifters; p.5, 350 um long] [measured: "
                    "Fig. 1(d), electrodes]" + BOX,
                }
            )
        inst.append(
            {
                "id": f"{u}_com",
                "name": f"Shared centre electrode, cell {n}",
                "short": "GND",
                "category": "com",
                "block": u,
                "ports": el("e1", "e2"),
                "conf": "I",
                "bbox_px": at(boxes["com"], xy),
                "source": "[measured: Fig. 1(d) centre electrode, Fig. 1(e) its dark tail onto the gold strip]" + BOX,
            }
        )
        inst.append(
            {
                "id": f"{u}_bto",
                "name": f"Barium titanate window, cell {n}",
                "short": "BTO",
                "category": "bto",
                "block": u,
                "ports": [],
                "conf": "I",
                "bbox_px": at(boxes["bto"], xy),
                "source": "[paper: p.11, transferred barium titanate layer] [measured: Fig. 1(d), pale box]" + BOX,
            }
        )
        for part, mx, my in (
            ("sb_nw", False, False),
            ("sb_sw", False, True),
            ("sb_ne", True, False),
            ("sb_se", True, True),
        ):
            b = tuple(v + o for v, o in zip(boxes["sb"], (sbx, sby, sbx, sby), strict=True))
            inst.append(
                {
                    "id": f"{u}_{part}",
                    "name": f"Arm bend, cell {n}",
                    "short": "w",
                    "category": "wg",
                    "block": u,
                    "conf": "I",
                    "bbox_px": at(b, xy, mx, my),
                    "source": "[measured: Fig. 1(d), guides between coupler and electrodes]" + BOX,
                }
            )
        for arm, a, b in (("n", "o3", "o2"), ("s", "o4", "o1")):
            conn.append({"from": f"{u}_mmi_w.{a}", "to": f"{u}_ps_{arm}.o1", "via": f"{u}_sb_{arm}w", "source": S_CELL})
            conn.append({"from": f"{u}_ps_{arm}.o2", "to": f"{u}_mmi_e.{b}", "via": f"{u}_sb_{arm}e", "source": S_CELL})
            conn.append(
                {
                    "from": f"{u}_ps_{arm}.e2",
                    "to": f"{u}_com.e1",
                    "kind": "electrical",
                    "net": gnd,
                    "source": "[measured: Fig. 1(d), one centre electrode between the two arms]",
                }
            )
        conn.append(
            {
                "from": f"{u}_com.e2",
                "to": f"strip_{k}.e1",
                "kind": "electrical",
                "net": gnd,
                "source": "[measured: Fig. 1(e), dark tail from the centre electrode over the gold strip]",
            }
        )

    # ---- waveguides between cells, to the ports and in the tests
    for wi in p.wires:
        bb = bb_px(
            (
                float(wi.pts[:, 0].min()) - 0.3,
                float(wi.pts[:, 1].min()) - 0.3,
                float(wi.pts[:, 0].max()) + 0.3,
                float(wi.pts[:, 1].max()) + 0.3,
            )
        )
        blk = "tests" if wi.block == "tests" else home(wi)
        if wi.block == "links":
            na, nb = sorted(int(e[0][1:3]) for e in (wi.a, wi.b))
            inst.append(
                {
                    "id": wi.id,
                    "name": wi.name,
                    "short": f"{na}-{nb}",
                    "category": "link",
                    "block": blk,
                    "ports": ["o1", "o2"],
                    "conf": "I",
                    "bbox_px": bb,
                    "source": wi.src + BOX,
                }
            )
            for (u, o), q_ in ((wi.a, "o1"), (wi.b, "o2")):  # right cell end -> link, link -> left cell end
                e, k_ = f"{u}.{o}", f"{wi.id}.{q_}"
                conn.append(
                    {
                        "from": e if u.endswith("_mmi_e") else k_,
                        "to": k_ if u.endswith("_mmi_e") else e,
                        "source": wi.src,
                    }
                )
            continue
        a, b = (wi.b, wi.a) if wi.a[0].endswith("_mmi_w") else (wi.a, wi.b)
        inst.append(
            {
                "id": wi.id,
                "name": wi.name,
                "short": "w",
                "category": "wg",
                "block": blk,
                "conf": "I",
                "bbox_px": bb,
                "source": wi.src + BOX,
            }
        )
        conn.append({"from": f"{a[0]}.{a[1]}", "to": f"{b[0]}.{b[1]}", "via": wi.id, "source": wi.src})
    port_at = {}  # block of each port's grating coupler: with its guide, but beside the cells where that is a cell
    for wi in p.wires:
        if wi.block == "ports":
            h = home(wi)
            port_at[int(wi.id[3:])] = f"col_{COLS[p.units[h]['col']]}" if h in p.units else h
    for pid in sorted(p.ports, key=lambda k_: p.ports[k_]["end"][:3]):  # top to bottom within a column
        k = int(pid[1:])
        inst.append(
            {
                "id": f"gc_{k:02d}",
                "name": f"Grating coupler, optical port {k} (not drawn)",
                "short": f"P{k}",
                "category": "gc",
                "block": port_at[k],
                "symbol": "box" if port_at[k].startswith("col_") else "gc",
                "ports": ["o1"],
                "withheld": "the couplers of the mesh sit under the fibre array at the far die edge (Fig. 1(c)), "
                "outside the detailed picture; the guide is drawn to the picture's bottom edge",
                "source": "[paper: p.4, 34 optical ports; p.6, grating couplers at 1565 nm; p.8 Fig. 4(b), port "
                f"{k}] [measured: Fig. 1(c), guides ending under the fibre array]",
                "desc": f"optical port {k}",
            }
        )

    # ---- leads and pads
    pw, ph = float(params("pad")["w"]) / 2, float(params("pad")["h"]) / 2
    lw = float(params("lead")["width"]) / 2

    def pad_inst(pid: str, blk: str, sh: str, name: str, src: str) -> None:
        pd = p.pads[pid]
        top = pd.xy[1] + (ph if pd.cut is None else pd.cut)
        inst.append(
            {
                "id": pid,
                "name": name,
                "short": sh,
                "category": "pad",
                "block": blk,
                "ports": el(dv.PAD_PORT[pd.side]),
                "conf": "I",
                "bbox_px": bb_px((pd.xy[0] - pw, pd.xy[1] - ph, pd.xy[0] + pw, top)),
                "source": src + BOX,
            }
        )

    outside = {pd.net: pd for pd in p.pads.values() if pd.lead is None}  # joined to their lead beyond the picture
    S_PAD = "[measured: Fig. 1(e), dark square at the die edge with its bond wire; Fig. 1(c), the pad rows]"
    for ld in p.leads:
        u = p.units[ld.unit]
        blk, net = f"el_{COLS[u['col']]}", f"{ld.unit}/{ld.arm}"
        nm = f"cell {u['n']}, {'upper' if ld.arm == 'n' else 'lower'} arm"
        xs, ys = [a for a, _ in ld.pts], [b for _, b in ld.pts]
        inst.append(
            {
                "id": ld.id,
                "name": f"Lead, {nm}",
                "short": "w",
                "category": "lead",
                "block": blk,
                "conf": "I",
                "bbox_px": bb_px((min(xs) - lw, min(ys), max(xs) + lw, max(ys))),
                "source": ld.src + BOX,
            }
        )
        sh = f"{u['n']}{'u' if ld.arm == 'n' else 'l'}"
        if ld.end in p.pads:
            side = "left" if "_l" in ld.end else "right"
            pad_inst(
                ld.end,
                blk,
                sh,
                name=f"Bond pad, {nm} ({side} die edge, number {int(ld.end[-2:])} from the top)",
                src=S_PAD,
            )
            pid, pe = ld.end, dv.PAD_PORT[p.pads[ld.end].side]
        elif net in outside:
            pd = outside[net]
            pad_inst(
                pd.id,
                blk,
                sh,
                name=f"Bond pad, {nm} (top left corner, cut by the picture's top edge)",
                src="[measured: Fig. 1(e), lower part of a dark square at the top left; Fig. 1(c), the pad rows]",
            )
            pid, pe = f"wj_{ld.unit}_{ld.arm}", "e1"
            S_J = "[measured: Fig. 1(c), the lead turns into the first pad of the left row]"
            inst.append(
                {
                    "id": pid,
                    "name": f"Joint of lead and pad, {nm} (not drawn)",
                    "short": "joint",
                    "category": "lead",
                    "block": blk,
                    "ports": el("e1", "e2"),
                    "withheld": "just above the picture's top edge, seen on Fig. 1(c) at 19 um per pixel",
                    "source": S_J,
                    "desc": f"last run of the lead of {nm}",
                }
            )
            conn.append(
                {
                    "from": f"{pid}.e2",
                    "to": f"{pd.id}.{dv.PAD_PORT[pd.side]}",
                    "kind": "electrical",
                    "net": net,
                    "source": S_J,
                }
            )
        else:
            pe = "e1"
            pid = f"wp_{ld.unit}_{ld.arm}"
            inst.append(
                {
                    "id": pid,
                    "name": f"Bond pad, {nm} (not drawn)",
                    "short": sh,
                    "category": "pad",
                    "block": blk,
                    "ports": el("e1"),
                    "withheld": f"the lead leaves the detailed picture at its {ld.end} edge; the rest of the line "
                    "and its pad are on the packaged-chip photograph only (Fig. 1(c), 19 um per "
                    "pixel), where the lines of one bundle are not separated",
                    "source": "[measured: Fig. 1(c), bond pads along three die edges]",
                    "desc": f"pad of {nm}",
                }
            )
        conn.append(
            {
                "from": f"{ld.unit}_ps_{ld.arm}.e1",
                "to": f"{pid}.{pe}",
                "via": ld.id,
                "kind": "electrical",
                "net": net,
                "source": ld.src,
            }
        )

    # ---- ground
    for s in p.strips:
        bar = s.id == "strip_bar"
        inst.append(
            {
                "id": s.id,
                "name": "Cross bar of ground strips 3-5" if bar else f"Ground strip, column {s.cols[0]}",
                "short": "bar" if bar else f"S{s.cols[0]}",
                "category": "strip",
                "block": "ground" if bar else f"el_{COLS[s.cols[0] - 1]}",
                "ports": el("e1", "e2", "e3"),
                "conf": "I",
                "bbox_px": bb_px(s.box),
                "source": "[measured: Fig. 1(e), gold "
                + ("bar above columns 4 and 5]" if bar else "strip over the cell tails of the column]")
                + BOX,
            }
        )
    for k in (3, 4, 5):
        conn.append(
            {
                "from": f"strip_{k}.e1",
                "to": "strip_bar.e1",
                "kind": "electrical",
                "net": "metal/gnd_b",
                "source": "[measured: Fig. 1(e), the bar joins strips 3, 4 and 5]",
            }
        )
    held = {
        "a": ([("1", "e3"), ("2", "e3")], "strips 1 and 2", "their cross bar beyond the top edge"),
        "b": ([("4", "e3")], "strips 3 to 5", "the rest of strip 4 and its end bar beyond the top edge"),
        "c": (
            [("6", "e2"), ("7", "e2"), ("6", "e3")],
            "strips 6 and 7",
            "their cross bar beyond the bottom edge and the end bar of strip 6 beyond the top edge",
        ),
        "d": ([("8", "e3"), ("9", "e3")], "strips 8 and 9", "their cross bar beyond the top edge"),
    }
    for k, (ends, nm, what) in held.items():
        ps = [f"e{i + 1}" for i in range(len(ends))]
        inst.append(
            {
                "id": f"gl_{k}",
                "name": f"Ground connection of {nm} (not drawn)",
                "short": f"G-{k.upper()}",
                "category": "strip",
                "block": "ground",
                "ports": el(*ps),
                "withheld": f"{what} of the detailed picture: seen only on the packaged-chip photograph (Fig. 1(c), "
                "19 um per pixel), which fixes the joint but not the outline or the pad it ends on",
                "source": "[measured: Fig. 1(c), white strips and cross bars]",
                "desc": f"joins {nm}",
            }
        )
        for pn, (s, sp) in zip(ps, ends, strict=True):
            conn.append(
                {
                    "from": f"strip_{s}.{sp}",
                    "to": f"gl_{k}.{pn}",
                    "kind": "electrical",
                    "net": f"metal/gnd_{k}",
                    "source": "[measured: Fig. 1(c), strip and cross bar]",
                }
            )

    # ---- tests
    S_T = "[paper: p.11, test structures on the same chip] [measured: Fig. 1(e), top edge]"
    n_in = Counter(g_["group"] for g_ in p.gcs)
    for g_ in p.gcs:
        inst.append(
            {
                "id": g_["id"],
                "name": f"Test grating coupler {g_['id'].split('_')[-1]}",
                "short": "GC",
                "category": "test",
                "block": "tests",
                "ports": ["o1"],
                "conf": "I",
                "bbox_px": at(boxes["gc"], g_["xy"]),
                "source": S_T + BOX,
            }
        )
    names = chipcfg.active().load("placement.yaml")["tests"]
    for gr, n in n_in.items():
        inst.append(
            {
                "id": f"rest_{gr}",
                "name": f"Rest of the test structure, {names[gr]['name']} (not drawn)",
                "short": "rest",
                "category": "test",
                "block": "tests",
                "ports": [f"o{i + 1}" for i in range(n)],
                "withheld": "the guides leave the detailed picture at its top edge; the structure beyond is on the "
                "packaged-chip photograph only (Fig. 1(c), 19 um per pixel)",
                "source": S_T,
                "desc": "test structure, not part of the mesh",
            }
        )
    tp = p.misc["test_pad"]["xy"]
    inst.append(
        {
            "id": "tp_1",
            "name": "Test pad",
            "short": "pad",
            "category": "test",
            "block": "tests",
            "ports": el("e4"),
            "conf": "I",
            "bbox_px": bb_px((tp[0] - pw, tp[1] - ph, tp[0] + pw, tp[1] + ph)),
            "source": "[measured: Fig. 1(e), dark square at the top edge]" + BOX,
        }
    )
    for lid, pts in p.misc["test_leads"].items():
        xs, ys = [a for a, _ in pts], [b for _, b in pts]
        inst.append(
            {
                "id": lid,
                "name": f"Test line {lid[-1]}",
                "short": f"L{lid[-1]}",
                "category": "test",
                "block": "tests",
                "ports": el("e1", "e2"),
                "conf": "I",
                "bbox_px": bb_px((min(xs) - lw, min(ys) - lw, max(xs) + lw, max(ys))),
                "source": "[measured: Fig. 1(e), dark line at the top edge]" + BOX,
            }
        )
    inst.append(
        {
            "id": "rest_metal",
            "name": "Rest of the test lines (not drawn)",
            "short": "rest",
            "category": "test",
            "block": "tests",
            "ports": el("e1", "e2", "e3"),
            "withheld": "the test lines leave the detailed picture at its top edge; their rest is on the "
            "packaged-chip photograph only (Fig. 1(c))",
            "source": S_T,
            "desc": "test lines",
        }
    )
    for a, b, net in (
        ("tp_1.e4", "tl_1.e1", "tests/test_1"),
        ("tl_1.e2", "rest_metal.e1", "tests/test_1"),
        ("tl_2.e1", "rest_metal.e2", "tests/test_2"),
        ("tl_2.e2", "rest_metal.e3", "tests/test_2"),
    ):
        conn.append({"from": a, "to": b, "kind": "electrical", "net": net, "source": "[measured: Fig. 1(e), top edge]"})

    # ---- field
    fy = chipcfg.active().load("fill.yaml")
    sq = [(x, y) for y, xs in fy["squares"] for x in xs]
    nd = sum(len(xs) for _, xs in fy["strip_dots"])
    ng = len(fy["partial"])
    r = float(params("fill")["size"]) / 2 / chipcfg.active().um_per_px()
    inst.append(
        {
            "id": "fill",
            "name": "Dummy-fill squares",
            "short": "fill",
            "category": "fill",
            "block": "field",
            "conf": "L",
            "count": len(sq) + nd + ng,
            "bbox_px": [
                round(min(x for x, _ in sq) - r, 2),
                round(min(y for _, y in sq) - r, 2),
                round(max(x for x, _ in sq) + r, 2),
                round(max(y for _, y in sq) + r, 2),
            ],
            "source": f"[measured: Fig. 1(e), {len(sq)} pale squares with a bright patch on a 105 x 125 um grid and "
            f"{nd} patches in the strips between guides, {ng} partly hidden patches]",
        }
    )
    x0, y0, x1, y1 = p.misc["window"]
    he = float(params("edge")["width"]) / 2
    ex = p.misc["edge_lines"]
    inst.append(
        {
            "id": "edge",
            "name": "Lines along the two sawn die edges",
            "short": "edge",
            "category": "fill",
            "block": "field",
            "conf": "I",
            "count": len(ex),
            "bbox_px": bb_px((min(ex) - he, y0, max(ex) + he, y1)),
            "source": "[measured: Fig. 1(e), three bright lines at each edge]" + BOX,
        }
    )

    w("\ninstances:")
    ids = [i["id"] for i in inst]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate instance ids: " + ", ".join(k for k, v in Counter(ids).items() if v > 1))
    for i in inst:
        i.setdefault("symbol", "box")
        w(f"  - {fmt(i)}")
    w("\nconnections:")
    for c in conn:
        w(f"  - {fmt(c)}")
    w("\nstated_counts:")
    for k, n, sel, src in (
        (
            "unit_cells",
            58,
            "ids: '^u[0-9][0-9]_com$'",
            "[paper: p.4, 58 programmable unit cells] one centre electrode in each",
        ),
        ("phase_shifters", 116, "category: ps", "[paper: p.4, 116 BTO phase shifters]"),
        ("couplers", 116, "category: mmi", "[paper: p.3, two 50:50 couplers in each unit cell] x 58 cells"),
        ("optical_ports", 34, "category: gc", "[paper: p.4, 34 optical input / output ports]"),
    ):
        w(f"  {k}: {{count: {n}, {sel}, source: {q(src)}}}")
    w("\nnets:")
    nets: dict[str, str] = {}
    for c in conn:
        if c.get("net"):
            nets.setdefault(c["net"], "")
    for n in nets:
        src = (
            "[measured: Fig. 1(c) and 1(e), gold strips joined to one node]"
            if n.startswith("metal/")
            else "[measured: Fig. 1(e), test line]"
            if n.startswith("tests/")
            else "[paper: p.4, 116 phase shifters, each driven on its own] [measured: Fig. 1(e), its own lead]"
        )
        w(f"  - {fmt({'name': n, 'source': src})}")
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true}")
    out = CHIP / "netlist.yaml"
    out.write_text("\n".join(L) + "\n")
    held_n = sum(1 for i in inst if i.get("withheld"))
    kinds = defaultdict(int)
    for c in conn:
        kinds[c.get("kind", "optical")] += 1
    print(
        f"wrote {out.name}: {len(inst)} instances ({held_n} withheld), {len(conn)} connections "
        f"({kinds['optical']} optical, {kinds['electrical']} electrical), {len(nets)} nets; {note}"
    )


if __name__ == "__main__":
    main()
