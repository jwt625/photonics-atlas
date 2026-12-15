"""Generate netlist.yaml (schema pic-netlist/2) of the Rombouts et al. 8 x 8 InP SOA broadcast-and-select switch.

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances, connections and picture
boxes come from the placement plan (blocks/plan.py: config/placement.yaml measured waypoints + config/cells.yaml
dimensions), the same geometry the build draws; bbox_px are image px of references/fig2.png. Connections follow the
light from the inputs (right) to the outputs (left).

Run from the repository root:
    uv run python -m pic_layouts.chips.rombouts2025-inp-8x8-bs-switch.netlist_gen
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "rombouts2025_inp_8x8_bs_switch"

CATS = {
    "mmi": ("1 x 2 MMI", "#40c4ff", "1 x 2 multimode interference coupler of the splitter and combiner trees"),
    "boost": ("Booster SOA", "#ffab91", "semiconductor optical amplifier at each input"),
    "soa": ("Gate SOA", "#ffd740", "semiconductor optical amplifier that opens or blocks one switch path"),
    "crossing": ("Crossing", "#b388ff", "shallow-etched waveguide crossing"),
    "wg": ("Waveguide", "#4dd0e1", "routed waveguides"),
    "end": ("Facet or open end", "#90a4ae", "guide end at a facet, or a guide that ends on the die"),
    "pad": ("Bond pad", "#ffab40", "bond pad on the top or bottom edge"),
    "trace": ("Metal lead", "#ffcc80", "lead from a bond pad to an SOA contact bar"),
    "mark": ("Text and marks", "#b0bec5", "text, pad numbers and frame line, not connected"),
}
SRC = {
    "split": "[paper: p.2 Sec. II, Fig. 1: booster SOA and three cascaded stages of 1x2 MMIs per input] [measured: the "
    "MMIs and guides present on the picture; branches of the tree that feed no path are left out on the die]",
    "comb": "[paper: p.2 Sec. II, Fig. 1: combiner of three MMI stages per output] [measured: all seven MMIs present]",
    "fabric": "[paper: p.2 Sec. II, Fig. 1: gate SOAs and shuffle with waveguide crossings; p.6, not all ports could be "
    "connected, sparse layout] [measured: 48 of 64 paths followed on the picture]",
    "group": "[assumed] grouping by picture region for the schematic only, not in the paper [measured: the guides in it]",
    "metal": "[measured: pads and leads on the picture]",
    "marks": "[measured: text and marks on the picture; not described in the paper]",
}
WITHHELD_MARKS = (
    (
        "mark_gold_text",
        'Two lines of gold text between "SPANKE" and "By Aref"',
        "[measured: two gold text lines, x 990-1038, y 725-757 px]",
        "two short lines of gold text are seen, but the characters cannot be read at the picture's resolution",
    ),
    (
        "mark_bottom_text",
        "Cut-off lettering at the bottom die edge",
        "[measured: row of short upright strokes, x 432-690, y 997-1008 px]",
        "only the upper part of a line of lettering is on the picture, so the characters cannot be read",
    ),
)
WAY = "[measured: guide followed on stretched crops, waypoints in config/placement.yaml]"

HIDDEN = "[estimate: the guide end is hidden under a lead or the printed frame, position read from its surroundings]"


def hidden_end(link: str) -> bool:
    """Guide ends that the picture does not show: three open inputs of output 1, one of output 3, and the stubs west of
    the unconnected SOAs (params.md)."""
    return bool(re.search(r"i[346]o1_stub|i7o3_stub|_weststub", link))


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=True)


def fmt(d: dict) -> str:
    out = []
    for k, v in d.items():
        if isinstance(v, str):
            out.append(f"{k}: {q(v)}")
        elif isinstance(v, bool):
            out.append(f"{k}: {'true' if v else 'false'}")
        elif isinstance(v, list):
            out.append(f"{k}: [{', '.join(q(x) if isinstance(x, str) else repr(x) for x in v)}]")
        elif isinstance(v, dict):
            out.append(f"{k}: {fmt(v)}")
        else:
            out.append(f"{k}: {v}")
    return "{" + ", ".join(out) + "}"


def bb_px(b) -> list[float]:
    x0, y0, x1, y1 = (float(v) for v in geom.bbox_um_to_px(tuple(b)))
    return [round(min(x0, x1), 1), round(min(y0, y1), 1), round(max(x0, x1), 1), round(max(y0, y1), 1)]


def pts_bb(P, w: float) -> tuple[float, float, float, float]:
    P = np.asarray(P, float)
    return (P[:, 0].min() - w / 2, P[:, 1].min() - w / 2, P[:, 0].max() + w / 2, P[:, 1].max() + w / 2)


STAGE = {"m1": "first", "m2": "second", "m3": "third", "m4": "fourth", "m5": "fifth"}


def link_words(lid: str) -> str:
    """Plain words for a link."""
    if m := re.fullmatch(r"i(\d)o(\d)", lid):
        return f"path from input {m[1]} to output {m[2]}"
    if m := re.fullmatch(r"i(\d)o(\d)_stub", lid):
        return f"open combiner input of output {m[2]} (place of input {m[1]})"
    if m := re.fullmatch(r"b_i(\d)", lid):
        return f"input {m[1]}, booster to the first MMI"
    if m := re.fullmatch(r"in_i(\d)", lid):
        return f"input {m[1]}, facet to the booster"
    if m := re.fullmatch(r"s(\d)_(\w)", lid):
        return f"input {m[1]} splitter tree, branch {ord(m[2]) - 96}"
    if m := re.fullmatch(r"c(\d)_out", lid):
        return f"output {m[1]}, last MMI to the facet"
    if m := re.fullmatch(r"c(\d)_([fg])(\w)", lid):
        return f"output {m[1]} combiner tree, {'second to last' if m[2] == 'f' else 'first to second'} stage, branch {ord(m[3]) - 96}"
    if m := re.fullmatch(r"i(\d)_idle(\d?)_(west)?stub", lid):
        return f"{m[3] or 'east'} stub of the unconnected SOA in the input {m[1]} group" + (
            f" ({m[2]})" if m[2] else ""
        )
    raise ValueError(lid)


def dev_words(d) -> str:
    n = d.id
    if d.role == "split":
        k = n.split("_")[1]
        return f"Input {n[5]} splitter, {STAGE[k[:2]]} stage MMI" + (f" {ord(k[2]) - 96}" if len(k) > 2 else "")
    if d.role == "comb":
        k = n.split("_")[1]
        stage = {"m1": "last stage", "m2": "second stage", "m3": "first stage"}[k[:2]]
        return f"Output {n[4]} combiner, {stage} MMI" + (f" {ord(k[2]) - 96}" if len(k) > 2 else "")
    if d.role == "boost":
        return f"Booster SOA of input {n[5]}"
    if d.role == "gate":
        return f"Gate SOA, input {n[1]} to output {n[3]}"
    if d.role == "idle":
        return f"Unconnected SOA in the input {n[1]} group" + (f" ({n[7]})" if n[7].isdigit() else "")
    if d.role == "pad":
        return pad_words(n)
    a, b = cross_links(n)
    return f"Crossing: {link_words(a)} and {link_words(b)}"


_PADS: dict[str, tuple[str, int]] = {}  # pad id -> (edge, position from the left)


def pad_words(pid: str) -> str:
    return f"Bond pad {_PADS[pid][1]} from the left, {_PADS[pid][0]} edge"


def low(s: str) -> str:
    return s[0].lower() + s[1:]


def link_short(lid: str) -> str:
    """Label of a guide piece drawn as a device: "3 to 5", or the branch of a splitter tree."""
    if m := re.match(r"i(\d)o(\d)(_stub)?", lid):
        return f"open, {m[2]}" if m[3] else f"{m[1]} to {m[2]}"
    return f"branch {ord(lid[-1]) - 96}"


_LINKS: list[str] = []


def cross_links(xid: str) -> tuple[str, str]:
    body = xid[2:]
    for a in _LINKS:
        if body.startswith(a + "_"):
            r = body[len(a) + 1 :]
            for b in (r, re.sub(r"_\d$", "", r)):
                if b in _LINKS:
                    return a, b
    raise ValueError(xid)


def build(p, g: dict) -> dict:
    """The netlist as a dict (same content as netlist.yaml) for the plan p and the schematic groups g."""
    from .blocks.marks import mark_boxes
    from .cells.common import params
    from .schematic_groups import Groups

    gr = Groups(p, g)
    _LINKS[:] = sorted(p.links, key=len, reverse=True)
    _PADS.clear()
    for e, nm in (("t", "top"), ("b", "bottom")):
        for n, d in enumerate(
            sorted((d for d in p.devs.values() if d.id.startswith(f"pad_{e}")), key=lambda d: d.xy[0])
        ):
            _PADS[d.id] = (nm, n + 1)
    w_wg, w_ld = float(params("xsection")["wg_width"]), float(params("lead")["width"])

    blocks: list[dict] = []
    for k in range(1, 9):
        blocks.append(
            {
                "id": f"split{k}",
                "name": f"Input {k}: booster and splitter tree",
                "color": "#40c4ff",
                "source": SRC["split"],
                "gds_path": [f"/split{k}"],
                "short": f"Input {k}",
            }
        )
    blocks.append(
        {
            "id": "fabric",
            "name": "Switch paths: gate SOAs and shuffle",
            "color": "#ffd740",
            "source": SRC["fabric"],
            "gds_path": ["/fabric"],
            "short": "Switch paths",
        }
    )
    for b in gr.blocks():
        kind = "gates" if b["id"].startswith("gates") else "cross" if b["id"].startswith("x_") else "pass"
        b.update(
            color={"gates": "#ffd740", "cross": "#b388ff", "pass": "#4dd0e1"}[kind],
            source=SRC["fabric"] if kind == "gates" else SRC["group"],
        )
        blocks.append(b)
    for k in range(1, 9):
        blocks.append(
            {
                "id": f"comb{k}",
                "name": f"Output {k}: combiner tree",
                "color": "#69f0ae",
                "source": SRC["comb"],
                "gds_path": [f"/comb{k}"],
                "short": f"Output {k}",
            }
        )
    blocks.append(
        {
            "id": "metal",
            "name": "Bond pads without a lead",
            "color": "#ffab40",
            "source": SRC["metal"],
            "short": "Free pads",
        }
    )
    blocks.append(
        {
            "id": "marks",
            "name": "Text and marks on the die",
            "color": "#b0bec5",
            "source": SRC["marks"],
            "gds_path": ["/marks"],
            "short": "Text, marks",
        }
    )

    inst: list[dict] = []
    conn: list[dict] = []
    src = {
        "split": "[paper: p.2 Sec. II 1x2 MMIs] [measured: fork of the guides; body ends not resolved] [estimate: size, config/cells.yaml]",
        "comb": "[paper: p.2 Sec. II combiners of three MMI stages] [measured: fork of the guides; body ends not resolved] [estimate: size]",
        "cross": "[paper: p.2 Sec. II crossing shallow waveguides] [measured: the two guides cross here] [assumed: plain crossing, plan view not resolved]",
        "pad": "[measured: pad ring centre +-1.5 px]",
    }
    for d in p.devs.values():
        cat = {"mmi": "mmi", "crossing": "crossing", "pad": "pad"}.get(d.kind) or (
            "boost" if d.role == "boost" else "soa"
        )
        if d.kind == "soa":
            sh = {"boost": "Booster", "idle": "Idle"}.get(d.role) or f"Out {d.id[3]}"
        else:
            sh = {
                "mmi": "MMI",
                "crossing": "X",
                "pad": "".join((_PADS[d.id][0][0].upper(), str(_PADS[d.id][1]))) if d.kind == "pad" else "",
            }[d.kind]
        e = {
            "id": d.id,
            "name": dev_words(d),
            "short": sh,
            "category": cat,
            "block": gr.of[d.id],
            "symbol": {"mmi": "mmi", "soa": "amp", "crossing": "crossing", "pad": "pad"}[d.kind],
        }
        if d.kind == "soa":
            e["ports"] = {"optical": ["o1", "o2"], "electrical": ["e1"]}
            L_um = f"{d.length:g} um"
            if d.role == "boost":
                s = f"[paper: p.2 Sec. II booster SOAs, 170-300 um] [measured: east bar end] [estimate: length {L_um}, the west end merges with the lead or a brightness step]"
            elif d.length == 500:
                s = "[paper: p.2 Sec. II gate SOAs of 500 um] [measured: bar centre]"
            else:
                s = f"[paper: p.2 Sec. II, some gate SOAs 340-700 um long] [measured: bar length, {L_um}]"
            if d.id in ("i2o3_soa",):
                s += " [estimate: 500-700 um, the east end merges with the lead]"
            e["source"] = s + f" [atlas: cmp_lit_rombouts2025_switch_path_soa-m{8 if d.role == 'boost' else 7}]"
        else:
            e["ports"] = {"mmi": ["o1", "o2", "o3"], "crossing": ["o1", "o2", "o3", "o4"], "pad": ["e1"]}[d.kind]
            e["source"] = src[d.role]
        e["conf"] = "I" if d.kind == "crossing" else "L"
        e["bbox_px"] = bb_px(d.bbox)
        inst.append(e)

    ends: list[tuple[str, str, str, str]] = []  # id, name, block, kind
    for wi in p.wires:
        dev = gr.wire.get(wi.id)
        blk = wi.block
        if blk == "fabric":  # a piece is listed with the device the light comes from, or the one it runs to
            at = [gr.of[e[0]] for e in (wi.a, wi.b) if e and p.devs[e[0]].block == "fabric"]
            blk = dev or at[0]
        k = wi.id.rsplit("_w", 1)[1]
        s = WAY
        if wi.b is None and hidden_end(wi.link):
            s += f" {HIDDEN}"
        e = {
            "id": wi.id,
            "name": f"Waveguide {k}, {link_words(wi.link)}",
            "short": link_short(wi.link) if dev else "w",
            "category": "wg",
            "block": blk,
            "symbol": "box",
        }
        if dev:
            e["ports"] = ["o1", "o2"]
        e.update(conf="L", bbox_px=bb_px(pts_bb(wi.pts, w_wg)), source=s)
        inst.append(e)
        if wi.a is None or wi.b is None:
            lw = link_words(wi.link)
            if wi.link.startswith("in_"):
                ends.append((f"facet_{wi.link}", f"Input {wi.link[-1]} facet", blk, "facet"))
            elif wi.link.startswith("c"):
                ends.append((f"facet_{wi.link}", f"Output {wi.link[1]} facet", blk, "facet"))
            else:
                ends.append((f"end_{wi.link}", f"Guide end, {lw}", gr.ends.get(wi.link, blk), "end"))
        a, b = (f"{v[0]}.{v[1]}" if v else f"{ends[-1][0]}.o1" for v in (wi.a, wi.b))
        pa, pb = "o1", "o2"
        if re.fullmatch(
            r"i\do\d_stub", wi.link
        ):  # placed from the combiner port outwards; light would run towards the combiner
            a, b, pa, pb = b, a, pb, pa
        if dev:
            conn.append({"from": a, "to": f"{wi.id}.{pa}", "source": WAY})
            conn.append({"from": f"{wi.id}.{pb}", "to": b, "source": WAY})
        else:
            conn.append({"from": a, "to": b, "via": wi.id, "source": WAY})
    reason = {
        "facet": "the guide runs to the facet; a lensed fibre couples there (p.2), no edge coupler is described in the paper "
        "or resolved on the picture, so none is drawn",
        "end": "the guide ends on the die; how the end is terminated is not resolved on the picture, so no termination is drawn",
    }
    for eid, nm, b, r in ends:
        inst.append(
            {
                "id": eid,
                "name": nm,
                "short": "Facet" if r == "facet" else "End",
                "category": "end",
                "block": b,
                "symbol": "edge",
                "ports": ["o1"],
                "source": HIDDEN if hidden_end(eid) else "[measured: guide end on the picture]",
                "withheld": reason[r],
            }
        )
    for t in p.leads:
        sv = p.devs[t.soa]
        inst.append(
            {
                "id": t.id,
                "name": f"Metal lead to the {low(dev_words(sv))}",
                "short": "lead",
                "category": "trace",
                "block": gr.of[t.soa],
                "symbol": "box",
                "conf": "L",
                "bbox_px": bb_px(pts_bb(t.pts, w_ld)),
                "source": "[measured: lead followed from the pad to the contact bar on 3-5x crops, waypoints +-2 px]",
            }
        )
        conn.append(
            {
                "from": f"{t.pad}.e1",
                "to": f"{t.soa}.e1",
                "via": t.id,
                "kind": "electrical",
                "net": f"metal/{t.net}",
                "source": "[measured: lead followed on the picture]",
            }
        )
    nm = {
        "mark_tue": 'Etched text "TU/e"',
        "mark_designed": 'Etched text "Designed by AREF"',
        "mark_spanke": 'Etched text "SPANKE"',
        "mark_by": 'Etched text "By Aref"',
        "mark_numbers_top": "Pad numbers 0-15, top row",
        "mark_numbers_bottom": "Pad numbers 0-15, bottom row",
        "mark_frame": "Frame line around the circuit",
    }
    for mid, m in mark_boxes(chipcfg.active().load("marks.yaml")).items():
        text = m["kind"] in ("text", "numbers")
        inst.append(
            {
                "id": mid,
                "name": nm[mid],
                "short": "text" if text else m["kind"],
                "category": "mark",
                "block": "marks",
                "symbol": "box",
                "conf": "L",
                "bbox_px": [round(float(v), 1) for v in m["box"]],
                "source": "[measured: position on 3-4x crops; default font stretched to the glyph box]"
                if text
                else "[measured: position] [estimate: line width]",
            }
        )
    for mid, name, s, why in WITHHELD_MARKS:
        inst.append(
            {
                "id": mid,
                "name": name,
                "short": "text",
                "category": "mark",
                "block": "marks",
                "symbol": "box",
                "source": s,
                "withheld": why,
            }
        )

    # cells that lie in another layout group than their block: pads and leads, and guide pieces drawn with a splitter tree
    layout = {w.id: w.block for w in p.wires if w.block == "fabric"}
    layout |= {d.id: "metal" for d in p.devs.values() if d.kind == "pad"} | {t.id: "metal" for t in p.leads}
    for b in blocks:
        if "gds_path" in b and b["id"] != "marks":
            b["gds_path"] += [
                f"/{layout[e['id']]}/{e['id']}"
                for e in inst
                if e["id"] in layout and b["id"] in gr.chain(e["block"]) and layout[e["id"]] != b["id"]
            ]

    for ids in (g.get("order") or {}).values():  # order of the devices of one view
        slots = sorted(i for i, e in enumerate(inst) if e["id"] in ids)
        by = {e["id"]: e for e in inst if e["id"] in ids}
        for i, k in zip(slots, ids, strict=True):
            inst[i] = by[k]

    counts = {
        "inputs": (8, "^facet_in_i", "[paper: p.1 Abstract, 8x8 switch; p.2 Fig. 2 labels i1-i8]"),
        "outputs": (8, "^facet_c", "[paper: p.1 Abstract, 8x8 switch; p.2 Fig. 2 labels o1-o8]"),
        "booster_soas": (8, "^split\\d_boost$", "[paper: p.2 Sec. II, Fig. 1 one booster SOA per input]"),
        "combiner_mmis": (
            56,
            "^comb\\d_m",
            "[paper: p.2 Sec. II, Nx1 combiners of three MMI stages: 7 MMIs per output, 8 outputs]",
        ),
    }
    return {
        "schema": "pic-netlist/2",
        "chip": {"id": TOP, "name": "8 x 8 InP SOA broadcast-and-select switch (Rombouts et al. 2025)"},
        "categories": {k: {"name": n, "color": c, "desc": dsc} for k, (n, c, dsc) in CATS.items()},
        "blocks": blocks,
        "instances": inst,
        "connections": conn,
        "stated_counts": {k: {"count": n, "ids": rx, "source": s} for k, (n, rx, s) in counts.items()},
        "nets": [
            {
                "name": f"metal/{t.net}",
                "source": f"[measured: one lead per SOA] {dev_words(p.devs[t.soa])}, {low(pad_words(t.pad))}",
            }
            for t in p.leads
        ],
        "schematic": {"dx": 110, "dy": 56, "block_frames": True, "title": True, "views": True},
    }


HEAD = """# Netlist of the Rombouts et al. 8 x 8 InP SOA broadcast-and-select switch (schema pic-netlist/2; reference:
# pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one. Instance id = GDS
# instance name. Locators: Rombouts et al., J. Lightwave Technol. 43(22), 10079 (2025). bbox_px: image px of Fig. 2
# (references/fig2.png), computed from the picture measurements (config/placement.yaml) and the cell dimensions
# (config/cells.yaml) through blocks/plan.py, not read back from the GDS."""
NOTE = """# The full topology (Fig. 1) would have 64 gate SOAs. The paper says that not all ports could be connected (p.6, sparse
# layout) and gives no count; the photograph shows 46 gate bars (42 in a path, 4 unconnected) and 6 paths without an SOA."""


def dump(nl: dict) -> str:
    L = [HEAD, f"schema: {nl['schema']}", f"chip: {fmt(nl['chip'])}"]
    for k in ("categories", "stated_counts"):
        L += [f"\n{k}:", *(f"  {a}: {fmt(b)}" for a, b in nl[k].items())]
    L.append(NOTE)
    for k in ("blocks", "instances", "connections", "nets"):
        L += [f"\n{k}:", *(f"  - {fmt(b)}" for b in nl[k])]
    L.append(f"\nschematic: {fmt(nl['schematic'])}")
    return "\n".join(L) + "\n"


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks.plan import plan

    nl = build(plan(), chipcfg.active().load("schematic.yaml"))
    (CHIP / "netlist.yaml").write_text(dump(nl))
    print(f"wrote netlist.yaml: {len(nl['instances'])} instances, {len(nl['connections'])} connections")


if __name__ == "__main__":
    main()
