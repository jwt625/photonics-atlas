"""Generate netlist.yaml (schema pic-netlist/2) of the Rombouts et al. 4 x 4 InP SOA broadcast-and-select switch.

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances, connections and picture
boxes come from the placement plan (blocks/plan.py: config/placement.yaml measured anchors + config/cells.yaml
dimensions), the same geometry the build draws; bbox_px are image px of references/fig2a.png. Withheld: the edge
couplers at every facet port (stated p.3, plan view not described) and the middle MMI of the 1 x 8 test path.

Run from the repository root:
    uv run python -m pic_layouts.chips.rombouts2024-inp-bs-switch.netlist_gen
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import yaml

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "rombouts2024_inp_bs_switch"

CATS = {
    "mmi": ("2 x 2 MMI", "#40c4ff", "2 x 2 multimode interference coupler (splitters, combiners, test circuits)"),
    "soa": ("SOA", "#ffd740", "semiconductor optical amplifier, butt-joint active section with its top electrode"),
    "crossing": ("Crossing", "#b388ff", "shallow-etched waveguide crossing"),
    "wg": ("Waveguide", "#4dd0e1", "routed waveguides: fans, rows, lanes, loops"),
    "ec": ("Edge coupler", "#90a4ae", "facet port on the east edge (plan view not described)"),
    "pad": ("Bond pad", "#ffab40", "wire-bonded pad on the north or south edge"),
    "trace": ("Metal trace", "#ffcc80", "pad-to-SOA metal trace"),
    "mark": ("Text and marks", "#b0bec5", "text, frame line, ticks and round marks seen on the die, not connected"),
}
BLOCKS = [
    ("split1", "Input 1 splitter", None, "#40c4ff"),
    ("split2", "Input 2 splitter", None, "#40c4ff"),
    ("split3", "Input 3 splitter", None, "#40c4ff"),
    ("split4", "Input 4 splitter", None, "#40c4ff"),
    ("fabric", "Switch fabric: gate SOAs and shuffle", None, "#ffd740"),
    ("fab_i1", "Paths from input 1", "fabric", "#ffd740"),
    ("fab_i2", "Paths from input 2", "fabric", "#ffd740"),
    ("fab_i3", "Paths from input 3", "fabric", "#ffd740"),
    ("fab_i4", "Paths from input 4", "fabric", "#ffd740"),
    ("fab_x", "Shuffle crossings", "fabric", "#b388ff"),
    ("comb1", "Output 1 combiner", None, "#69f0ae"),
    ("comb2", "Output 2 combiner", None, "#69f0ae"),
    ("comb3", "Output 3 combiner", None, "#69f0ae"),
    ("comb4", "Output 4 combiner", None, "#69f0ae"),
    ("metal", "Bond pads and SOA traces", None, "#ffab40"),
    ("t_mmi", "MMI test loop", None, "#90a4ae"),
    ("t_mmi2", "Second MMI test loop", None, "#90a4ae"),
    ("t_wg", "Waveguide test loop (wg c0)", None, "#90a4ae"),
    ("t_wg2", "Second waveguide test loop", None, "#90a4ae"),
    ("t_wgc5", "Waveguide test loop with 5 crossings (wg c5)", None, "#90a4ae"),
    ("t_1x8", "1 x 8 test structure", None, "#90a4ae"),
    ("marks", "Text and marks on the die", None, "#b0bec5"),
]
BLOCK_SRC = {
    "split": "[paper: p.3 Sec. II, Fig. 2: two cascaded 2 x 2 MMIs split each input to four paths]",
    "comb": "[paper: p.3 Sec. II, Fig. 2: a second set of two cascaded 2 x 2 MMIs combines each output]",
    "fabric": "[paper: p.3 Sec. II: one SOA per path, shuffle; p.4 i4o1 and i4o3 have no SOA] [measured: routing]",
    "fab": "[paper: p.3 Sec. II] [measured: rows, lanes and combiner rows on the picture]",
    "metal": "[paper: p.3 Sec. II, pads on the north and south side] [measured: pads and traces on the picture]",
    "t_mmi": "[paper: p.3 MMI test loop, ports MMI p1 / p2; p.4 Fig. 3] [measured]",
    "t_mmi2": "[measured: a second MMI loop on the picture, not described in the paper]",
    "t_wg": "[paper: p.3 simple local waveguide loop wg c0; p.4 Fig. 3] [measured]",
    "t_wg2": "[measured: a second simple loop on the picture, not described in the paper (p.3 names wg c0 and wg c5)]",
    "t_wgc5": "[paper: p.3 loop with 5 crossings wg c5; p.4 0.13 dB per crossing] [measured]",
    "t_1x8": "[paper: p.3 Sec. II 1 x 8 structure: 500 um SOA, three cascaded MMIs, 450 and 200 um SOAs] [measured]",
    "marks": "[measured: text, frame line, ticks and rings on the picture; not described in the paper]",
}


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


def soa_words(sid: str) -> str:
    """plain-word SOA name: i1o1_soa -> 'path i1o1 SOA', t_1x8_soa200 -> '1 x 8 test, 200 um SOA'."""
    if sid.startswith("t_1x8_soa"):
        return f"1 x 8 test, {sid.removeprefix('t_1x8_soa')} um SOA"
    return f"path {sid.removesuffix('_soa')} SOA"


def bb_px(b: tuple[float, float, float, float]) -> list[float]:
    x0, y0, x1, y1 = geom.bbox_um_to_px(b)
    return [
        round(float(min(x0, x1)), 1),
        round(float(min(y0, y1)), 1),
        round(float(max(x0, x1)), 1),
        round(float(max(y0, y1)), 1),
    ]


def pts_bb(P, w: float) -> tuple[float, float, float, float]:
    P = np.asarray(P, float)
    return (
        float(P[:, 0].min() - w / 2),
        float(P[:, 1].min() - w / 2),
        float(P[:, 0].max() + w / 2),
        float(P[:, 1].max() + w / 2),
    )


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks.plan import EC_REASON, plan
    from .cells.common import params

    p = plan()
    boxes = yaml.safe_load((CHIP / "config" / "boxes.yaml").read_text())
    w_wg = float(params("xsection")["wg_width"])
    w_tr = float(params("trace")["width"])
    L: list[str] = []
    w = L.append
    w("# Netlist of the Rombouts et al. 4 x 4 InP SOA broadcast-and-select switch and its test circuits (schema")
    w("# pic-netlist/2; reference: pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not")
    w(
        "# this one. Instance id = GDS instance name. Locators: Rombouts et al., J. Lightwave Technol. 43(7), 3141 (2025)."
    )
    w("# bbox_px: image px of Fig. 2(a) (references/fig2a.png), computed from the picture measurements")
    w(
        "# (config/placement.yaml) and the cell dimensions (config/cells.yaml) through blocks/plan.py, not read back from"
    )
    w(
        "# the GDS. Optical connections follow the light from the inputs to the outputs; route pieces end at device ports."
    )
    w("schema: pic-netlist/2")
    w(f"chip: {fmt({'id': TOP, 'name': '4 x 4 InP SOA broadcast-and-select switch (Rombouts et al. 2025)'})}")
    w("\ncategories:")
    for k, (n, c, dsc) in CATS.items():
        w(f"  {k}: {fmt({'name': n, 'color': c, 'desc': dsc})}")
    w("\nblocks:")
    for bid, name, parent, col in BLOCKS:
        key = bid if bid in BLOCK_SRC else ("fab" if bid.startswith("fab_") else bid.rstrip("1234"))
        d = {"id": bid, "name": name, "color": col, "source": BLOCK_SRC[key]}
        if parent:
            d["parent"] = parent
        else:
            d["gds_path"] = [f"/{bid}"]
        short = {
            "marks": "Text, marks",
            "fabric": "Switch fabric",
            "t_wgc5": "wg c5 loop",
            "t_1x8": "1 x 8 test",
            "metal": "Pads, traces",
            "t_wg": "wg c0 loop",
            "t_wg2": "Second wg loop",
            "t_mmi2": "Second MMI loop",
            "fab_x": "Crossings",
        }.get(bid)
        if short:
            d["short"] = short
        w(f"  - {fmt(d)}")

    def nb(dev_block: str, did: str) -> str:
        """netlist block of a fabric member (sub-blocks by input; crossings apart)."""
        if dev_block != "fabric":
            return dev_block
        if did.startswith("x_"):
            return "fab_x"
        return f"fab_{did[:2]}"

    def wblock(wi) -> str:
        """a wire between two crossings belongs to the crossing block (its only view)."""
        if wi.a and wi.b and wi.a[0].startswith("x_") and wi.b[0].startswith("x_"):
            return "fab_x"
        return nb(wi.block, wi.id)

    w("\ninstances:")
    used: set[str] = set()
    sym = {"mmi": "mmi", "soa": "amp", "crossing": "crossing", "pad": "pad", "comb": "box"}
    ports = {"mmi": ["o1", "o2", "o3", "o4"], "crossing": ["o1", "o2", "o3", "o4"], "pad": ["e1"]}
    for d in p.devs.values():
        cat = {"comb": "wg"}.get(d.kind, d.kind)
        e = {
            "id": d.id,
            "name": d.name,
            "short": {"mmi": "MMI", "soa": "SOA", "crossing": "X", "pad": d.id[4:].upper(), "comb": "lines"}[d.kind],
            "category": cat,
            "block": nb(d.block, d.id),
            "symbol": sym[d.kind],
        }
        if d.kind == "soa":
            e["ports"] = {"optical": ["o1", "o2"], "electrical": ["e1"]}
        elif d.kind == "comb":
            e["ports"] = sorted(d.ports)
        else:
            e["ports"] = ports[d.kind]
        e["conf"] = "I" if d.kind == "crossing" else "L"
        e["bbox_px"] = bb_px(d.bbox)
        e["source"] = d.src
        if d.kind in ("mmi", "soa"):
            mb = boxes.get(d.kind, {}).get(d.id)
            if mb is not None:  # x from the band / bar ends read on the picture, y from the measured centre
                yc = 0.5 * (e["bbox_px"][1] + e["bbox_px"][3])
                h = float(boxes["half_height_px"][d.kind])
                e["bbox_px"] = [float(mb[0]), round(yc - h, 1), float(mb[1]), round(yc + h, 1)]
                e["source"] += f" [measured: picture box from the band ends x {mb[0]}-{mb[1]} px]"
            elif d.kind == "mmi":
                e["conf"] = "I"
                e["source"] += (
                    " [estimate: box = measured row and column anchor + cell length; the band ends are"
                    " not resolved on the picture]"
                )
        w(f"  - {fmt(e)}")
        used.add(d.id)
    for wi in p.wires:
        e = {
            "id": wi.id,
            "name": wi.name,
            "short": "w",
            "category": "wg",
            "block": wblock(wi),
            "symbol": "box",
            "conf": "L",
            "bbox_px": bb_px(pts_bb(wi.pts, w_wg)),
            "source": wi.src,
        }
        w(f"  - {fmt(e)}")
        used.add(wi.id)
    for t in p.traces:
        e = {
            "id": t.id,
            "name": f"Metal trace, pad {t.pad[4:].upper()} to {soa_words(t.soa)}",
            "short": "t",
            "category": "trace",
            "block": "metal",
            "symbol": "box",
            "conf": "L",
            "bbox_px": bb_px(pts_bb(t.pts, w_tr)),
            "source": "[measured: trace followed on 2x / 3x crops of the picture, waypoints +-2 px]",
        }
        w(f"  - {fmt(e)}")
        used.add(t.id)
    # withheld edge couplers: one per facet end
    ec_of: dict[tuple[str, str], str] = {}
    n_ec: dict[str, int] = {}
    for wi in p.wires:
        for end in ("a", "b"):
            if getattr(wi, end) is None:
                blk = wi.block
                if blk.startswith(("split", "comb")):
                    eid = f"{blk}_ec"
                else:
                    n_ec[blk] = n_ec.get(blk, 0) + 1
                    eid = f"{blk}_ec{n_ec[blk]}"
                ec_of[(wi.id, end)] = eid
    for dv in p.devs.values():
        if dv.kind == "soa" and dv.id == "t_1x8_soa500":
            ec_of[(dv.id, "o2")] = "t_1x8_ec_in"
    names = {
        **{f"split{k}_ec": f"Input {k} edge coupler" for k in range(1, 5)},
        **{f"comb{k}_ec": f"Output {k} edge coupler" for k in range(1, 5)},
    }
    for _key, eid in sorted(ec_of.items(), key=lambda kv: kv[1]):
        bname = {b[0]: b[1] for b in BLOCKS}
        blk_of = eid.rsplit("_ec", 1)[0]
        nm = names.get(eid) or (
            f"{bname[blk_of]}: input facet port"
            if eid.endswith("_in")
            else f"{bname[blk_of]}: facet port {eid.rsplit('_ec', 1)[1]}"
        )
        e = {
            "id": eid,
            "name": nm,
            "short": "EC",
            "category": "ec",
            "block": eid.rsplit("_ec", 1)[0],
            "symbol": "edge",
            "ports": ["o1"],
            "source": "[paper: p.3 Sec. II, edge couplers on the east side]",
            "withheld": EC_REASON,
        }
        w(f"  - {fmt(e)}")
        used.add(eid)
    for h in p.withheld:
        if h["id"].endswith("_ec"):
            continue
        e = {
            "id": h["id"],
            "name": h["name"],
            "short": "MMI",
            "category": "mmi",
            "block": h["block"],
            "symbol": "mmi",
            "ports": ["o1", "o2", "o3", "o4"],
            "source": "[paper: p.3 Sec. II, three cascaded 2 x 2 MMIs]",
            "withheld": h["reason"],
        }
        w(f"  - {fmt(e)}")
        used.add(h["id"])
    mk = yaml.safe_load((CHIP / "config" / "marks.yaml").read_text())
    names = {
        "mark_text_spanke": ('Etched text "SPANKE 4X4"', "text"),
        "mark_text_designed": ('Etched text "Designed by:"', "text"),
        "mark_text_smp_1": ('Metal text "SMP01"', "text"),
        "mark_text_smp_2": ('Metal text "23C19"', "text"),
        "mark_ticks": ("Tick marks along the south edge (13)", "ticks"),
        "mark_frame": ("Inner frame line", "frame"),
        "mark_ring_1": ("Round mark near (175, 347) px", "ring"),
        "mark_ring_2": ("Round mark near (705, 601) px", "ring"),
    }
    for sec in ("text", "ticks", "frame", "rings"):
        for mid, t in mk[sec].items():
            if sec == "text":
                bb = [float(v) for v in t["box"]]
                src = "[measured: glyph box on a grid crop; gdsfactory font stretched to the box, the chip's font is not reproduced]"
            elif sec == "ticks":
                x0 = float(t["x0"]) - t["width"] / 2
                bb = [
                    x0,
                    float(t["y"][0]),
                    round(x0 + (t["n"] - 1) * float(t["pitch"]) + t["width"], 1),
                    float(t["y"][1]),
                ]
                src = (
                    "[measured: luminance minima at a 13.4 px pitch, x 7-168 px, y 1425-1439 px] [estimate: tick width]"
                )
            elif sec == "frame":
                w2 = t["width"] / 2
                bb = [t["x"][0] - w2, t["y"][0] - w2, t["x"][1] + w2, t["y"][1] + w2]
                src = "[measured: luminance dips at x 22, y 32; bottom and east dips weak] [estimate: line width]"
            else:
                r = t["diameter"] / 2
                bb = [t["centre"][0] - r, t["centre"][1] - r, t["centre"][0] + r, t["centre"][1] + r]
                src = "[measured: ring centre and diameter on an 8x grid crop] [estimate: ring width]"
            nm, short = names[mid]
            e = {
                "id": mid,
                "name": nm,
                "short": short,
                "category": "mark",
                "block": "marks",
                "symbol": "box",
                "conf": "L",
                "bbox_px": [round(float(v), 1) for v in bb],
                "source": src,
            }
            w(f"  - {fmt(e)}")
            used.add(mid)

    w("\nconnections:")
    for wi in p.wires:
        a = f"{wi.a[0]}.{wi.a[1]}" if wi.a else f"{ec_of[(wi.id, 'a')]}.o1"
        b = f"{wi.b[0]}.{wi.b[1]}" if wi.b else f"{ec_of[(wi.id, 'b')]}.o1"
        w(f"  - {fmt({'from': a, 'to': b, 'via': wi.id, 'source': wi.src})}")
    w(
        f"  - {fmt({'from': 't_1x8_ec_in.o1', 'to': 't_1x8_soa500.o2', 'source': '[measured: the 500 um SOA ends at the facet]'})}"
    )
    cm = p.devs["t_wgc5_comb"]
    for j in range(1, len(cm.ports) + 1):
        w(
            f"  - {fmt({'from': f't_wgc5_comb.o{j}', 'to': f't_wgc5_x{j}.o1', 'source': '[measured: test line into crossing]'})}"
        )
    for t in p.traces:
        w(
            f"  - {fmt({'from': f'{t.pad}.e1', 'to': f'{t.soa}.e1', 'via': t.id, 'kind': 'electrical', 'net': f'metal/{t.net}', 'source': '[measured: trace followed on the picture]'})}"
        )

    w("\nstated_counts:")
    sc = [
        ("inputs", 4, "^split[1-4]_ec$", "[paper: p.3 Sec. II, Fig. 2, 4 x 4 switch, inputs i1-i4]"),
        ("outputs", 4, "^comb[1-4]_ec$", "[paper: p.3 Sec. II, Fig. 2, outputs o1-o4]"),
        (
            "switch_mmis",
            24,
            "^(split|comb)[1-4]_mmi",
            "[paper: p.3 Sec. II, two cascaded 2 x 2 MMIs per input and per "
            "output (1 + 2 each); p.4, an SOA-less path contains four MMIs]",
        ),
        (
            "gate_soas",
            14,
            "^i[1-4]o[1-4]_soa$",
            "[paper: p.3 one SOA per path; p.4 i4o1 and i4o3 are SOA-less; p.6 Fig. 11 lists 14 SOA paths]",
        ),
        ("test_1x8_soas", 3, "^t_1x8_soa", "[paper: p.3 Sec. II, 500, 450 and 200 um SOAs]"),
        ("test_1x8_mmis", 3, "^t_1x8_mmi", "[paper: p.3 Sec. II and p.9 Sec. IV, three cascaded 2 x 2 MMIs]"),
        ("wgc5_crossings", 5, "^t_wgc5_x\\d$", "[paper: p.3 Sec. II wg c5; p.4 five shallow crossings]"),
    ]
    for k, n, rx, src in sc:
        w(f"  {k}: {{count: {n}, ids: '{rx}', source: {q(src)}}}")
    w("\nnets:")
    for t in p.traces:
        w(
            f"  - {fmt({'name': f'metal/{t.net}', 'source': f'[measured: one trace per SOA] {soa_words(t.soa)}, pad {t.pad[4:].upper()}'})}"
        )
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true}")
    out = CHIP / "netlist.yaml"
    out.write_text("\n".join(L) + "\n")
    print(f"wrote {out.name}: {len(used)} instances, {len(p.wires) + len(p.traces)} wires")


if __name__ == "__main__":
    main()
