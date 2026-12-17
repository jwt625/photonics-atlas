"""Generate netlist.yaml (schema pic-netlist/2) of the InGaAsP / silicon programmable mesh of Akazawa et al. (2026).

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances, connections and picture boxes
come from the placement plan (blocks/plan.py), the same geometry the build draws; the circuit itself (which guide joins
which coupler, which pad drives which electrode) is written there from the picture. bbox_px are px of
references/fig3a_rect.png. Parts inside a module carry the joined id <module>_<part>.

Run from the repository root:
    uv run python -m pic_layouts.chips.akazawa2026-ingaasp-si-mesh.netlist_gen
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from pic_layouts.harness import chipcfg

CHIP = Path(__file__).resolve().parent
TOP = "akazawa2026-ingaasp-si-mesh"
M3 = "[measured: Fig. 3(a) p.4]"
CATS = {
    "io": ("Edge coupler", "#69f0ae", "tapered guide end at the fibre array"),
    "filter": ("Filter coupler", "#82b1ff", "one of the two couplers of the TE-pass filter on each input, output and free guide"),
    "dc": ("Directional coupler", "#ffd740", "two guides coupled over a short straight section"),
    "ps": ("Phase shifter", "#ff8a65", "n-InGaAsP membrane on a silicon rib, 600 um long, driven through a gate oxide"),
    "com": ("Common electrode", "#ffab91", "electrode on the p++ silicon side, tied to the common line of its column"),
    "stub": ("Blind guide end", "#b0bec5", "unused coupler port that ends in a taper"),
    "bus": ("Common line", "#ffab40", "metal line from a top pad to a bottom pad, joins the common electrodes of a column"),
    "pad": ("Pad", "#ffe0b2", "bond or probe pad"),
    "lead": ("Gate lead", "#ffcc80", "metal line from a pad to one gate electrode"),
    "epi": ("Contact layers", "#bcaaa4", "n-InP and n++-InGaAs between the membrane and the gate metal, not drawn"),
    "mark": ("Text and marks", "#9fa8da", "name of the circuit and marks at the left edge"),
    "fill": ("Dummy fill", "#78909c", "small squares between the guides, not drawn"),
    "wg": ("Waveguide", "#4dd0e1", "guides between the devices"),
}
ROLE = {
    1: "input layer",
    2: "external phase shifters of modes 1-2 and 3-4, first pass",
    3: "internal phase shifters of modes 1-2 and 3-4, first pass",
    4: "external phase shifters of modes 2-3 and one shifter each on modes 1 and 4, first pass",
    5: "internal phase shifters of modes 2-3 and the two outer interferometers, first pass",
    6: "external phase shifters of modes 1-2 and 3-4, second pass",
    7: "internal phase shifters of modes 1-2 and 3-4, second pass",
    8: "external phase shifters of modes 2-3 and one shifter each on modes 1 and 4, second pass",
    9: "internal phase shifters of modes 2-3 and the two outer interferometers, second pass",
}
P5 = "[paper: p.5, Clements mesh of 2 x 2 interferometers with directional couplers, internal and external phase shifters in push-pull pairs; p.6 Fig. 4(c), p.2 Fig. 1(a), the circuit drawn]"
COUNTED = "[paper: p.6 Fig. 4(c), p.2 Fig. 1(a), counted on the drawing]"
IOSHORT = {"loopback": "Loop", "mon1": "Free, col. 5", "mon4": "Free, col. 5", "out1b": "Free, col. 9", "out4b": "Free, col. 9"}

LOOP = " [assumed: a loop without filters at the two outer fibre positions, for alignment; the paper does not name it]"


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=True)


def fmt(d) -> str:
    if isinstance(d, dict):
        return "{" + ", ".join(f"{k}: {fmt(v)}" for k, v in d.items()) + "}"
    if isinstance(d, list):
        return "[" + ", ".join(fmt(v) for v in d) + "]"
    if isinstance(d, bool):
        return "true" if d else "false"
    return q(d) if isinstance(d, str) else repr(d)


def text() -> tuple[str, str]:
    """The netlist file and one line about it."""
    cfg = chipcfg.use(CHIP)
    from .blocks import plan as pm
    from .cells import devices as dv
    from .cells.common import params

    p = pm.plan()
    s, H = cfg.um_per_px(), cfg.image_size()[1]
    d, ph = dv.dc_half(), dv.ps_half()
    arm, lw = {k: v["arm"] for k, v in p.cellargs.items()}, float(params("lead")["width"]) / 2
    half, slot = float(params("ps")["length"]) / 2, float(params("ps")["slot_common"])
    BOX = " [picture box: plan geometry at the measured anchors]"

    def px(x0, y0, x1, y1) -> list[float]:
        return [round(min(x0, x1) / s, 2), round(H - max(y0, y1) / s, 2), round(max(x0, x1) / s, 2), round(H - min(y0, y1) / s, 2)]

    def hull(pts, m) -> list[float]:
        P = np.asarray(pts, float)
        return px(*(float(v) for v in (*(P.min(0) - m), *(P.max(0) + m))))

    inst: list[dict] = []
    conn: list[dict] = []
    blocks: list[dict] = []

    def add(i, name, short, cat, block, ports, box, src, sym="box", desc="", **kw) -> None:
        e = {"id": i, "name": name, "short": short, "category": cat, "block": block, "symbol": sym}
        if ports:
            e["ports"] = ports
        if box:
            e["conf"] = "L" if cat in ("pad", "com", "mark") else "I"
            e["bbox_px"] = box
            src += BOX
        e["source"] = src
        if desc:
            e["desc"] = desc
        inst.append(e | kw)

    def link(a, b, src, kind="optical", **kw) -> None:
        conn.append({"from": a, "to": b, "kind": kind, **kw, "source": src})

    # ---- blocks; a guide between blocks belongs to the module it enters, else to the edge block
    kind = {"l": "loop", "i": "inputs", "o": "outputs", "m": "free5"}
    half_of = {k: kind[p.modes[f"ec_{k:02d}"][0]] for k in p.edges}
    half_of = {k: ("out_up" if k < 8 else "out_lo") if v == "outputs" else v for k, v in half_of.items()}
    wire_block: dict[str, str] = {}
    for w in p.wires:
        mod = next((e[0][:5] for e in (w.b, w.a) if e[0][:5] in p.modules), None)
        wire_block[w.id] = "loop" if w.id == "lp_align" else half_of[int(w.id[3:5])] if w.id[:2] in ("eg", "lp") else str(mod)
    for b, nm, sh in (("inputs", "Inputs 1-4: edge couplers and TE-pass filters", "Inputs"), ("out_up", "Outputs 1 and 2 and a free port of column 9, upper half: TE-pass filters and edge couplers", "Outputs 1, 2"),
                      ("out_lo", "Outputs 3 and 4 and a free port of column 9, lower half: TE-pass filters and edge couplers", "Outputs 3, 4"),
                      ("free5", "Free ports of column 5: TE-pass filters and edge couplers", "Free ports, col. 5"), ("loop", "Alignment loop around the circuit", "Alignment loop")):
        tag = LOOP if b == "loop" else ""
        path = [f"/io/ec_{k:02d}" for k, v in half_of.items() if v == b] + [f"/io/{n}" for n in p.filters if half_of[int(n[4:6])] == b]
        path += [f"/guides/{w}" for w, wb in wire_block.items() if wb == b]
        blocks.append({"id": b, "name": nm, "short": sh, "color": CATS["io"][1], "source": "[paper: p.4 Fig. 3(a), p.5 a fiber array is attached] " + M3 + tag, "gds_path": path})
    lead_paths: dict[str, list[str]] = {}
    for ld in p.leads:
        lead_paths.setdefault(ld.to[0][:5], []).extend([f"/metal/{ld.pad}", f"/metal/{ld.id}"])
    for n, c in ((n, u[4:]) for n, u in p.pad_use.items() if u.startswith("bus")):
        lead_paths[f"c{c}_m2"].extend([f"/metal/{n}"] + [f"/metal/bus_{c}"] * n.startswith("pad_t"))
    for b, nm, sh in (("pass_1", "Mesh, first pass: columns 2 to 5", "Mesh, pass 1"), ("pass_2", "Mesh, second pass: columns 6 to 9", "Mesh, pass 2")):
        blocks.append({"id": b, "name": nm, "short": sh, "color": CATS["ps"][1], "source": P5 + " " + M3 + " the column pattern 2-5 repeats as 6-9"})
    for c in range(1, 10):
        blocks.append({"id": f"col_{c}", "name": f"Column {c}: {ROLE[c]}", "short": "Input layer" if c == 1 else f"Column {c}",
                       "color": CATS["ps"][1], "source": ("[paper: p.5, input vector layer of four interferometers] " if c == 1 else P5 + " ") + M3} | ({} if c == 1 else {"parent": f"pass_{1 if c < 6 else 2}"}))
        for m in (m for m in p.modules.values() if m.col == c):
            n = m.id[-1]
            nm = {"mzi_in": f"Input interferometer {n}", "mzi_pair": f"Column {c}, pair {n}", "mzi_side": f"Column {c}, outer guide, {'lower' if m.flip else 'upper'}"}[m.kind]
            sh = {"mzi_in": f"Input {n}", "mzi_pair": f"Pair {n}", "mzi_side": "Lower" if m.flip else "Upper"}[m.kind]
            blocks.append({"id": m.id, "name": nm, "short": sh, "color": CATS["ps"][1], "source": M3, "parent": f"col_{c}", 
                           "gds_path": [f"/{m.id}"] + [f"/guides/{w}" for w, wb in wire_block.items() if wb == m.id] + lead_paths[m.id]})
    blocks.append({"id": "misc", "name": "Circuit name, edge marks, spare pads and parts that are not drawn", "short": "Marks, spares", "color": CATS["mark"][1], "source": M3})

    # ---- modules
    for m in p.modules.values():
        x, y = m.xy
        sy = -1 if m.flip else 1
        a = arm[m.kind]
        kw = p.cellargs[m.kind]
        u = m.id
        narrow = m.kind == "mzi_in"
        go = float(params("ps")["gate_out_in" if narrow else "gate_out"])
        arms = [("", 0.0, sy)] if m.kind == "mzi_side" else [("_u", a, 1), ("_l", -a, -1)]
        for sfx, dy, up in arms:
            i = f"{u}_ps{sfx}"
            nm = {"": "", "_u": ", upper arm", "_l": ", lower arm"}[sfx]
            add(i, f"Phase shifter, column {m.col}, module {u[-1]}{nm}", {"": "PS", "_u": "PS up", "_l": "PS low"}[sfx], "ps", u,
                {"optical": ["o1", "o2"], "electrical": ["e1", "e2", "e3"]},
                px(x - half, y + dy, x + half, y + dy + up * go),
                "[paper: p.4, 600-um-long phase shifters; p.2 Fig. 1(d), cross-section] [measured: Fig. 2(a) p.3, outlines; Fig. 3(a) p.4, position]", "phase",
                "Gate electrode on the membrane side, common electrode on the silicon side")
            link(f"{i}.e3", f"{u}_com.e1", "[measured: Fig. 3(a), electrode across the slot] [paper: p.2 Fig. 1(d), the p++ silicon side]", "electrical", net=f"metal/common_{m.col}",
                 **({"route": "flow"} if sfx == "" or (sfx == "_u" and u[-1] == "2") else {}))  # drawing hint only
        side = float(params("com")["side"])
        yc = (y - a + slot, y + a - slot) if m.kind != "mzi_side" else (y - sy * slot, y - sy * (slot + side))
        add(f"{u}_com", f"Common electrode, column {m.col}, module {u[-1]}", "Common", "com", u, {"electrical": ["e1", "e2"]},
            px(x - half, yc[0], x + half, yc[1]), M3 + " wide electrode between the slots, joined to the common line on its right")
        link(f"{u}_com.e2", f"bus_{m.col}.e3", M3 + " tab to the common line", "electrical", net=f"metal/common_{m.col}", **({"route": "flow"} if u[-1] == "2" else {}))
        dcs = [("dc_in", kw["x_in"], 0.0, "DC in"), ("dc_out", kw["x_out"], 0.0, "DC out")] if narrow else [("dc", kw["x_dc"], 0.0 if m.kind == "mzi_pair" else sy * a, "DC")]
        for n, dx, dy, sh in dcs:
            add(f"{u}_{n}", f"Directional coupler, column {m.col}, module {u[-1]}" + {"dc_in": ", input side", "dc_out": ", output side", "dc": ""}[n], sh, "dc", u,
                {"optical": ["o1", "o2", "o3", "o4"]}, px(x + dx - d, y + dy - a, x + dx + d, y + dy + a),
                "[paper: p.5, directional couplers; Fig. 3(b) p.4] [measured: Fig. 3(a), bends and position] [assumed: 0.2 um gap, not resolved]", "coupler")
        L = float(params("stub")["length"])
        stubs = {"mzi_in": [("stub_in", kw.get("x_in", 0) - d, -a, -1, "dc_in.o1"), ("stub_out", kw.get("x_out", 0) + d, a, 1, "dc_out.o3")],
                 "mzi_side": [("stub", kw.get("x_dc", 0) - d, sy * 2 * a, -1, "dc.o2")]}.get(m.kind, [])
        for n, dx, dy, to, at in stubs:
            add(f"{u}_{n}", "Blind end of the unused coupler port", "end", "stub", u, {"optical": ["o1"]},
                px(x + dx, y + dy - 7, x + dx + to * L, y + dy + 7), M3 + " guide that ends blind", "terminator")
            link(*((f"{u}_{at}", f"{u}_{n}.o1") if n != "stub" else (f"{u}_{n}.o1", f"{u}_{at}")), M3)
        wires = {"mzi_in": [("w_u1", "dc_in.o3", "ps_u.o1", kw.get("x_in", 0) + d, -ph, a), ("w_l1", "dc_in.o4", "ps_l.o1", kw.get("x_in", 0) + d, -ph, -a),
                            ("w_u2", "ps_u.o2", "dc_out.o2", ph, kw.get("x_out", 0) - d, a), ("w_l2", "ps_l.o2", "dc_out.o1", ph, kw.get("x_out", 0) - d, -a)],
                 "mzi_pair": [("w_u", "ps_u.o2", "dc.o2", ph, kw.get("x_dc", 0) - d, a), ("w_l", "ps_l.o2", "dc.o1", ph, kw.get("x_dc", 0) - d, -a)],
                 "mzi_side": [("w", "ps.o2", "dc.o1", ph, kw.get("x_dc", 0) - d, 0.0)]}[m.kind]
        for n, f, t, x0, x1, dy in wires:
            add(f"{u}_{n}", "Guide between phase shifter and coupler", "w", "wg", u, {"optical": ["o1", "o2"]}, px(x + x0, y + dy - 1, x + x1, y + dy + 1), M3)
            link(f"{u}_{f}", f"{u}_{t}", M3, via=f"{u}_{n}")

    # ---- edge and filters, by row from the top: the schematic follows this order
    for k, (_, y) in sorted(p.edges.items()):
        use = p.modes[f"ec_{k:02d}"]
        nm = pm.ROWNAME[use]
        named = use[:2] in ("in", "ou") and not use.endswith("b")  # the free ports and the loop have no arrow and no name
        sh = IOSHORT.get(use) or {"i": "I", "o": "O"}[use[0]] + use[-1]
        add(f"ec_{k:02d}", f"Edge coupler, {nm}", sh, "io", half_of[k], {"optical": ["o1", "o2"]},
            px(0, y - 12, float(params("edge")["length"]), y + 12), ("[paper: p.4 Fig. 3(a), arrows; Fig. 3(d), port names; p.5 fiber array]" if named else "[paper: p.5 fiber array]") + " [measured: Fig. 3(a), guide followed, width of the line] [estimate: tip width 0.1-0.25 um]" + LOOP * (use == "loopback"), "edge")
        for n, (x, y) in ((n, v) for n, v in p.filters.items() if int(n[4:6]) == k):
            add(n, f"TE-pass filter coupler {n[-1]}, {nm}", f"TE{n[-1]}", "filter", half_of[k], {"optical": ["o1", "o2"]},
                px(x - 50, y - 50, x + 50, y + 2), "[paper: p.4 Fig. 3(a), label TE-pass filter] [measured: Fig. 3(a), outline] [assumed: 0.2 um gap, not resolved]", "coupler",
                "The second guide ends blind on both sides")
    for w in sorted(p.wires, key=lambda w: w.id if w.id[:2] in ("eg", "lp") else ""):
        add(w.id, w.name, "w", "wg", wire_block[w.id], {"optical": ["o1", "o2"]}, hull(w.pts, 0.3), w.src + LOOP * (w.id == "lp_align"))
        a, b = ".".join(w.a), ".".join(w.b)
        out = w.id.startswith("eg") and p.modes[f"ec_{w.id[3:5]}"][0] != "i"  # light runs from the mesh to the edge
        link(*((b, a) if out else (a, b)), w.src, via=w.id)

    # ---- metal
    pw, pp = float(params("pad")["w"]) / 2, float(params("pad")["h"]) / 2
    lead_of = {ld.pad: ld for ld in p.leads}
    for n, (x, y) in p.pads.items():
        side, k = ("top" if n[4] == "t" else "bottom"), int(n[5:])
        ld = lead_of.get(n)
        what = "spare, no lead" if n not in p.pad_use else "common" if ld is None else "gate"
        net = f"metal/spare_{n[4:]}" if n not in p.pad_use else None
        add(n, f"Pad {k}, {side} row ({what})", f"{'T' if n[4] == 't' else 'B'}{k}", "pad", "misc" if net else f"c{p.pad_use[n][4:]}_m2" if ld is None else ld.to[0][:5], {"electrical": ["e1"]},
            px(x - pw, y - pp, x + pw, y + pp), M3, "pad")
    for c, pts in p.buses.items():
        add(f"bus_{c}", f"Common line, column {c}", "Common line", "bus", f"c{c}_m2", {"electrical": ["e1", "e2", "e3"]}, hull(pts, lw), M3 + " line followed from the top pad to the bottom pad")
        a, b = sorted((n for n, u in p.pad_use.items() if u == f"bus_{c}"), reverse=True)
        link(f"{a}.e1", f"bus_{c}.e1", M3, "electrical", net=f"metal/common_{c}")
        link(f"{b}.e1", f"bus_{c}.e2", M3, "electrical", net=f"metal/common_{c}")
    for ld in p.leads:
        add(ld.id, f"Gate lead from pad {ld.pad[4:5].upper()}{int(ld.pad[5:])}", "lead", "lead", ld.to[0][:5], {"electrical": ["e1", "e2"]}, hull(ld.pts, lw), M3 + " line followed from pad to electrode")
        link(".".join(ld.to), f"{ld.pad}.e1", M3, "electrical", route="flow", via=ld.id, net=ld.net)

    # ---- marks, fill
    string, x, y = p.misc["text"]
    mag = float(params("text")["mag"])
    add("text", f"Circuit name {string}", "Name", "mark", "misc", None, px(x, y, x + (0.6 * len(string) - 0.1) * mag, y + 0.7 * mag), M3)
    for n in ("top", "bottom"):
        add(f"mark_{n}", f"Mark at the left edge, {n}", "Mark", "mark", "misc", None, hull([v for b in p.misc["marks"][n] for v in (b[:2], b[2:])], 0), M3 + " cut by the picture edge")
    add("fill", "Dummy-fill squares (not drawn)", "Fill", "fill", "misc", None, None,
        "[measured: Fig. 2(a) p.3, squares about 2.0 um wide on a square lattice of 3.4 um pitch turned by 28.1 deg, kept about 6 um clear of the silicon]",
        withheld="the squares are under two pixels on the picture of the circuit, so where the lattice sits is not fixed outside the one close-up; the band they keep clear is drawn")
    add("contact_layers", "Contact layers of the phase shifters (not drawn)", "Contact layers", "epi", "misc", None, None,
        "[paper: p.2 Fig. 1(d), n++-InGaAs and n-InP between the metal and the n-InGaAsP membrane; p.8, 100 nm and 20 nm thick]",
        withheld="no line of their own on any plan view: the fine lines in the gate electrode are read as the edges of the contact opening and of the membrane")

    L = [
        "# Netlist of the 4 x 4 programmable circuit of Akazawa et al., arXiv:2609.24611 (2026) (schema pic-netlist/2; reference:",
        "# pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one. Instance id = GDS instance",
        "# name, or <module>_<part>. Locators: pages of the 10-page arXiv version. bbox_px: px of references/fig3a_rect.png.",
        "schema: pic-netlist/2",
        f"chip: {{id: {q(TOP)}, name: {q('4 x 4 programmable circuit with InGaAsP phase shifters (Akazawa et al. 2026)')}}}",
        "",
        "categories:",
        *(f"  {k}: {fmt({'name': a, 'color': b, 'desc': c})}" for k, (a, b, c) in CATS.items()),
        "",
        "blocks:",
        *(f"  - {fmt(b)}" for b in blocks),
        "",
        "instances:",
        *(f"  - {fmt(i)}" for i in inst),
        "",
        "connections:",
        *(f"  - {fmt(c)}" for c in conn),
        "",
        "stated_counts:",
    ]
    for k, n, sel, src in (
        ("input_interferometers", 4, "ids: '^c1_m[0-9]_com$'", "[paper: p.5, the input vector layer consists of four MZIs] one common electrode in each"),
        ("named_ports", 8, "ids: '^ec_(01|02|06|07|08|09|13|14)$'", "[paper: p.4 Fig. 3(d), 3(e), inputs I1-I4 and outputs O1-O4; Fig. 3(a), arrows at their rows]"),
        ("phase_shifters", 44, "category: ps", COUNTED),
        ("directional_couplers", 28, "category: dc", COUNTED),
    ):
        L.append(f"  {k}: {{count: {n}, {sel}, source: {q(src)}}}")
    nets = {f"metal/common_{c}": "common electrodes of the column" for c in p.buses}
    nets |= {ld.net: "one gate electrode on its own lead" for ld in p.leads}
    nets |= {f"metal/spare_{n[4:]}": "pad without a lead" for n in p.pads if n not in p.pad_use}
    L += ["", "nets:", *(f"  - {fmt({'name': n, 'source': f'{M3} {t}'})}" for n, t in nets.items())]
    L += ["", "schematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true, clear_wires: true}"]
    el = sum(c["kind"] == "electrical" for c in conn)
    return "\n".join(L) + "\n", f"{len(inst)} instances, {len(conn)} connections ({len(conn) - el} optical, {el} electrical), {len(nets)} nets"


def current(have: str) -> str:
    """Stop unless `have`, the text of netlist.yaml, is what this generator writes (a hand edit, or a stale file)."""
    want, note = text()
    if have != want:
        a, b = have.splitlines(), want.splitlines()
        k = next((i for i, (x, y) in enumerate(zip(a, b, strict=False)) if x != y), min(len(a), len(b)))
        raise SystemExit(f"netlist.yaml differs from its generator at line {k + 1}: run netlist_gen.py (or undo the edit)")
    return f"netlist: equal to its generator, {note}"


def main() -> None:
    body, note = text()
    (CHIP / "netlist.yaml").write_text(body)
    print(f"wrote netlist.yaml: {note}")


if __name__ == "__main__":
    main()
