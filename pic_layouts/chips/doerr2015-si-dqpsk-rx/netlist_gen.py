"""Generate netlist.yaml (schema pic-netlist/2) of the Bell Labs silicon dual-polarization DQPSK receiver chip, and
netlist_schematic.yaml, the same netlist with drawing hints for the schematic views (display() below; config/lvs.yaml
schematic.path). Registry, connections and checks read netlist.yaml only.

netlist.yaml is generated: edit this file (or the config it reads), then rerun. Instances, connections and picture boxes
come from the placement plan (blocks/plan.py), the same geometry the build draws; bbox_px are image px of
references/fig18_die.png. The chip is symmetric: half "u" is the upper half of the picture, "l" the lower half; leaves of
the two delay interferometers and the two photodiode banks carry the joined id <block>_<leaf>.

Run from the repository root:
    uv run python -m pic_layouts.chips.doerr2015-si-dqpsk-rx.netlist_gen
"""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "doerr2015-si-dqpsk-rx"
HALF = {"u": "upper", "l": "lower"}
E10 = "ECOC 2010"

CATS = {
    "io": ("Grating coupler", "#69f0ae", "two-dimensional grating coupler for the incoming fiber"),
    "mmi": ("Coupler", "#40c4ff", "2 x 1, 1 x 2, 2 x 2 and 2 x 4 couplers; the paper calls only the 2 x 4 multimode, the others are drawn as boxes as in its layout plot"),
    "filter": ("Clean-up filter", "#82b1ff", "directional coupler that removes stray light of the wrong polarization"),
    "crossing": ("Crossing", "#b388ff", "waveguide crossing"),
    "heater": ("Heater", "#ffd740", "thermo-optic phase shifter"),
    "pd": ("Photodiode", "#ea80fc", "germanium waveguide photodiode"),
    "cap": ("Capacitor", "#a1887f", "plates of the on-chip bias capacitors"),
    "wg": ("Waveguide", "#4dd0e1", "routed waveguides and tapers"),
    "pad": ("Pad", "#ffab40", "bond or probe pad"),
    "trace": ("Metal lead", "#ffcc80", "pad-to-device lead or common return"),
    "mark": ("Text and marks", "#b0bec5", "text on the die, not connected"),
}
BLOCKS = [
    ("frontend", "Grating coupler and polarization collection", "Coupler", "#69f0ae",
     f"[paper: {E10} p.1 Fig. 1; p.2 light is collected from all four sides of the grating, opposite sides are combined in 2 x 1 couplers, then directional couplers remove stray light]"),
    ("polctl", "Polarization controller", "Pol. control", "#ffd740",
     f"[paper: {E10} p.2 four pairs of waveguides with phase shifters connected by four 2 x 2 couplers; Fig. 2 and Fig. 3]"),
    ("mzdi_u", "Delay interferometer and 90 deg hybrid, upper half", "Delay, upper", "#40c4ff",
     f"[paper: {E10} p.2 two delay interferometers, the second coupler of each is a 2 x 4 coupler acting as 90 deg hybrid; Fig. 2]"),
    ("mzdi_l", "Delay interferometer and 90 deg hybrid, lower half", "Delay, lower", "#40c4ff",
     f"[paper: {E10} p.2; Fig. 2]"),
    ("pd_u", "Photodiodes, pads and capacitors, upper half", "Photodiodes, upper", "#ea80fc",
     f"[paper: {E10} p.2 each hybrid feeds two pairs of photodiodes in series with bias controls and on-chip capacitors; Fig. 4]"),
    ("pd_l", "Photodiodes, pads and capacitors, lower half", "Photodiodes, lower", "#ea80fc",
     f"[paper: {E10} p.2; Fig. 4]"),
    ("thermo", "Thermo-optic pads and leads", "Heater pads", "#ffab40",
     f"[paper: {E10} p.2 Fig. 4 thermooptic pad] [measured: 16 pads, 14 leads and one common return on the picture]"),
    ("marks", "Text on the die", "Text", "#b0bec5", "[measured: text on the picture]"),
]
NET_OF_LEAD = {"bias_pd1": "bias_west", "bias_pd3": "bias_west", "bias_pd2": "bias_east", "bias_pd4": "bias_east",
               "sig_a": "signal_outer", "sig_b": "signal_inner"}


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


def cells_text() -> dict[str, tuple[str, str, str, str, str, str]]:
    """leaf (without the half suffix) -> (name, short, category, symbol, source, desc)."""
    a = {
        "gc": ("Two-dimensional grating coupler", "GC", "io", "gc",
               f"[paper: {E10} pp.1-2 light couples vertically through a 2-D grating coupler and is collected in all four directions] [measured: crossing point of the four arms]",
               "Lattice period and hole size are assumed (gdsfactory default); the paper reports only about 80 percent of the holes resolved"),
        "cross": ("Crossing of the two eastern grating arms", "X", "crossing", "crossing",
                  f"[paper: {E10} p.2 Fig. 2 the two arms cross once] [measured: on the symmetry axis]", "Plain crossing; a crossing design is not visible"),
        "comb": ("2 x 1 combiner of two opposite grating arms", "2x1", "mmi", "combiner",
                 f"[paper: {E10} p.2 opposite directions are combined in 2 x 1 couplers] [measured: body 33 px, box shape in Fig. 2]", ""),
        "filter": ("Polarization clean-up filter", "Clean-up", "filter", "coupler",
                   f"[paper: {E10} p.2 directional couplers that eliminate stray transverse-magnetic light; Fig. 2 label] [measured: stub]",
                   "Coupling gap and length are not resolved (assumed); the dropped port ends as a short stub"),
        "heat_w": ("Heater on the western grating arm", "Arm W", "heater", "phase",
                   f"[paper: {E10} p.2 Fig. 2 heater on the arm] [measured: contact tabs on the picture]", ""),
        "heat_e": ("Heater on the crossing grating arm", "Arm X", "heater", "phase",
                   f"[paper: {E10} p.2 Fig. 2 heater on the arm] [measured: contact tabs on the picture]", ""),
    }
    for k in range(1, 5):
        a[f"heat{k}"] = (f"Polarization controller heater, pair {k}", f"PS{k}", "heater", "phase",
                         f"[paper: {E10} p.2 phase shifters on all waveguide sections connecting the couplers; Fig. 2] [measured: contact tabs]", "")
        a[f"mmi{k}"] = (f"2 x 2 coupler {k} of the polarization controller", f"2x2 {k}", "mmi", "coupler",
                        f"[paper: {E10} p.2 four 2 x 2 couplers; Fig. 2] [measured: body 121 px long, box shape in Fig. 2]", "")
    a |= {
        "split": ("1 x 2 splitter of the delay interferometer", "1x2", "mmi", "splitter",
                  f"[paper: {E10} p.2 Fig. 2] [measured: body y 489-522 px]", ""),
        "hybrid": ("2 x 4 coupler, 90 deg hybrid", "2x4", "mmi", "mmi",
                   f"[paper: {E10} p.2 the second couplers are 2 x 4 multimode interference couplers acting as 90 deg hybrids] [measured: body x 1770-2381 px]",
                   "Two of the four input tapers are used"),
        "heat": ("Heater on the long arm of the delay interferometer", "Heater", "heater", "phase",
                 f"[paper: {E10} p.2 phase shifter on the longer arm of each interferometer; Fig. 2] [measured: contact tabs 857 px apart]", ""),
        "cap_top": ("Upper capacitor plate, on the probe grounds", "Ground plate", "cap", "box",
                    f"[paper: {E10} p.2 on-chip capacitors; Fig. 4 label] [measured: one bright plate with tabs to pads 2, 4, 5 and 7, continuous across the two dark lines at x 1245 and 1261 px]",
                    "The one-piece plate is measured; its role as ground is inferred from the ground-signal-ground pad order"),
        "cap_west": ("Lower capacitor plate, west bias", "Bias plate W", "cap", "box",
                     f"[paper: {E10} p.2 on-chip capacitors; Fig. 4 the bias pad label points at pad 1] [measured: dark outline, neck to pad 1, tabs under pads 2 and 4, slot edge at x 1245 px]",
                     "Runs under the ground pads and comes out as the bias leads of photodiodes 1 and 3; role inferred, shape measured"),
        "cap_east": ("Lower capacitor plate, east bias", "Bias plate E", "cap", "box",
                     f"[paper: {E10} p.2 on-chip capacitors; Fig. 4] [measured: dark outline, neck to pad 8, tabs under pads 5 and 7, slot edge at x 1261 px]",
                     "Runs under the ground pads and comes out as the bias leads of photodiodes 2 and 4; role inferred, shape measured"),
        "cap_plate": ("Lowest capacitor plate, on the heater-metal level", "Lowest plate", "cap", "box",
                      f"[paper: {E10} p.2 Fig. 2, plate with four tabs on the heater-metal mask]",
                      "One piece without a slot; its tabs lie under the ground pads 2, 4, 5 and 7, which suggests it belongs to them, but no contact is visible, so it is not connected here"),
    }
    for k in range(1, 5):
        pair = "outer" if k < 3 else "inner"
        a[f"pd{k}"] = (f"Germanium photodiode {k}, {pair} pair", f"PD{k}", "pd", "pd",
                       f"[paper: {E10} p.2 germanium p-i-n photodiodes 8 x 35 um, two pairs in series per hybrid] [measured: dark block at the end of the guide, layout plot box]",
                       "Contact plan inside the diode is assumed; " + ("bias on the germanium, signal on the silicon" if k in (1, 3) else
                       "signal on the germanium, bias on the silicon") + ", so the two diodes of a pair are in series with one polarity")
    return a


PAD_ROLE = {1: "bias, west", 2: "probe ground", 3: "signal of photodiodes 1 and 2", 4: "probe ground", 5: "probe ground",
            6: "signal of photodiodes 3 and 4", 7: "probe ground", 8: "bias, east"}
PAD_SRC = {"bias": f"[paper: {E10} p.2 Fig. 4, the bias pad label points at pad 1 of the lower row] [measured: dark neck from the pad to the lower plate]",
           "probe": f"[paper: {E10} p.2 coplanar 50 ohm probes] [estimate: role from the ground-signal-ground-ground-signal-ground order of pads 2-7 and the one upper plate that joins pads 2, 4, 5 and 7]",
           "signal": f"[paper: {E10} p.2 coplanar 50 ohm probes] [measured: lead to both diodes of a pair]"}
TO_ROLE = {"h_a": "western arm heater", "h_b": "crossing arm heater", "ps1": "controller heater 1", "dly": "delay arm heater",
           "ps2": "controller heater 2", "ps3": "controller heater 3", "ps4": "controller heater 4"}
TPAD = {"h_a": 1, "h_b": 2, "ps1": 3, "dly": 4, "ps2": 5, "ps3": 6, "ps4": 7}


def display(nl: dict) -> dict:
    """netlist.yaml with the drawing hints of config/schematic_hints.yaml applied: same instances, same connected pairs."""
    H = yaml.safe_load((CHIP / "config/schematic_hints.yaml").read_text())
    blk = {x["id"]: x["block"] for x in nl["instances"]}

    def side(a: str, b: str, c: dict) -> tuple[str, bool]:
        """(hint, the wiring end is `from`)"""
        if blk[a].startswith("pd_"):
            net = c["net"].split("/")[1]
            return H["photodiodes"]["ground" if net == "ground" else "signal" if net.startswith("signal") else
                                    "lead" if c.get("via") else "neck"], True
        if blk[a] == blk[b]:
            return H["common_return"], True
        wiring_first = blk[a] == "thermo"
        return H["heaters"][blk[b if wiring_first else a]][0 if c.get("via") else 1], wiring_first

    heat = {w: i for i, w in enumerate(H["wires"]["order"])}
    conns, wires = [], {}
    for c in nl["connections"]:
        a, b = c["from"], c["to"]
        key = f"{a} {b}"
        if c.get("kind") == "electrical":
            hint, forward = side(a.split(".")[0], b.split(".")[0], c)
            if hint.startswith("to_") != forward:
                a, b = b, a
            c = {"from": a, "to": b, "kind": "electrical", **({"route": "flow"} if hint.endswith("_left") else {}),
                 **{k: c[k] for k in ("via", "source") if k in c}}
        if key in heat:
            wires[heat[key]] = c
        else:
            conns.append(c)
    if len(wires) != len(heat):
        raise ValueError("config/schematic_hints.yaml wires.order does not match the heater wires of netlist.yaml")
    inst: list[dict] = []
    for b in nl["blocks"]:
        order = {x: i for i, x in enumerate(H["instances"].get(b["id"], []))}
        box = ("pad",) if b["id"] == "frontend" else ("pad", "phase")  # drawn as a box with the name inside
        mine = [x | {"symbol": "box"} if x["symbol"] in box else x for x in nl["instances"] if x["block"] == b["id"]]
        inst += sorted(mine, key=lambda x: order.get(x["id"], len(order)))
    return {"schema": nl["schema"], "chip": nl["chip"], "categories": nl["categories"],
            "blocks": sorted(nl["blocks"], key=lambda b: H["blocks"].index(b["id"])),
            "instances": inst, "connections": conns + [wires[i] for i in sorted(wires)], "schematic": nl["schematic"]}


def display_text() -> str:
    """Text of netlist_schematic.yaml for the netlist.yaml and the drawing hints on disk (build.py compares it with the file)."""
    d = display(yaml.safe_load((CHIP / "netlist.yaml").read_text()))
    L = ["# Drawing variant of netlist.yaml for the schematic views. Generated by netlist_gen.py (display()), do not edit. Only order,",
         "# direction, symbol and the route hint of electrical wires (route: flow = drawn left to right) differ."]
    for k, v in d.items():
        if isinstance(v, list):
            L += [f"{k}:"] + [f"  - {fmt(x)}" for x in v]
        elif k == "categories":
            L += [f"{k}:"] + [f"  {a}: {fmt(b)}" for a, b in v.items()]
        else:
            L.append(f"{k}: {fmt(v)}")
    return "\n".join(L) + "\n"


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks.assemble import block_instances
    from .blocks.plan import plan, t_pt

    p = plan()
    txt = cells_text()
    marks = chipcfg.active().load("marks.yaml")
    L: list[str] = []
    w = L.append
    w("# Netlist of the Bell Labs silicon dual-polarization DQPSK receiver chip (schema pic-netlist/2; reference:")
    w("# pic_layouts/harness/schematic.py). Generated by netlist_gen.py, do not edit. Instance id = GDS instance name (leaves of")
    w("# the mirrored blocks: <block>_<leaf>). ECOC 2010 = C. R. Doerr and L. Chen, Monolithic PDM-DQPSK receiver in silicon,")
    w("# ECOC 2010, doi:10.1109/ECOC.2010.5621418. bbox_px: image px of the chip photograph (Front. Phys. 3:37 (2015), Fig. 18,")
    w("# p.9, references/fig18_die.png), from the picture measurements (config/placement.yaml) and cell dimensions, not read back")
    w("# from the GDS. Optical connections follow the light.")
    w("schema: pic-netlist/2")
    w(f"chip: {fmt({'id': TOP, 'name': 'Silicon dual-polarization DQPSK receiver (Doerr and Chen 2010)'})}")
    w("\ncategories:")
    for k, (n, c, d) in CATS.items():
        w(f"  {k}: {fmt({'name': n, 'color': c, 'desc': d})}")
    w("\nblocks:")
    for bid, n, sh, c, src in BLOCKS:
        w(f"  - {fmt({'id': bid, 'name': n, 'short': sh, 'color': c, 'source': src, 'gds_path': ['/' + bid]})}")

    insts: list[dict] = []
    wires: dict[str, dict] = {}
    for inst, blk, t in block_instances(p):
        half = inst[-2:] if inst[-2:] in ("_u", "_l") else ""
        joined = inst != blk
        for it in p.items[blk].values():
            iid = f"{inst}_{it.id}" if joined else it.id
            leaf, h = (it.id, half[1:]) if joined else ((it.id[:-2], it.id[-1]) if it.id[-2:] in ("_u", "_l") else (it.id, ""))
            hn = f", {HALF[h]} half" if h else ""
            x0, y0, x1, y1 = it.bbox
            a, b = t_pt(t, (x0, y0)), t_pt(t, (x1, y1))
            bx = geom.bbox_um_to_px((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))
            bb = [round(float(v), 1) for v in (min(bx[0], bx[2]), min(bx[1], bx[3]), max(bx[0], bx[2]), max(bx[1], bx[3]))]
            o = sorted(pt.name for pt in it.cell.ports if pt.port_type == "optical")
            e = sorted((pt.name for pt in it.cell.ports if pt.port_type == "electrical"), key=lambda s: int(s[1:]))
            d: dict = {"id": iid}
            if leaf == "corner":
                d |= {"name": f"Sharp corner after the clean-up filter{hn}", "short": f"Bend {h.upper()}", "category": "wg", "block": inst,
                      "symbol": "box", "ports": {"optical": o}, "conf": "L", "bbox_px": bb,
                      "source": f"[paper: {E10} p.2 Fig. 2] [measured: 90 deg corner, circle fit 5-7 px]"}
            elif it.kind == "wire":
                d |= {"name": "", "short": "w", "category": "wg", "block": inst, "symbol": "box", "conf": "L", "bbox_px": bb,
                      "source": f"[paper: {E10} p.2 Fig. 2] [measured: guide followed on the picture]"}
                wires[iid] = d
            elif it.id.startswith("taper_"):
                side = {"nw": "north-west", "ne": "north-east", "se": "south-east", "sw": "south-west"}[it.id[6:]]
                d |= {"name": f"Taper of the {side} grating arm", "short": "T", "category": "wg", "block": inst, "symbol": "box",
                      "ports": {"optical": o}, "conf": "L", "bbox_px": bb,
                      "source": f"[paper: {E10} p.2 Fig. 2] [measured: 579 um long, 12.5 um wide at the grating in the layout plot]"}
            elif it.id.startswith("tpad") or leaf.startswith("pad"):
                k = int(leaf[-1])
                if it.id.startswith("tpad"):
                    role = next((f"{TO_ROLE[key]}" for key, v in TPAD.items() if v == k), "common return of all heaters")
                    d |= {"name": f"Thermo-optic pad {k}{hn} ({role})", "short": f"{h.upper()}{k}"}
                    src = f"[paper: {E10} p.2 Fig. 4 thermooptic pad] [measured: pad edges on the picture]"
                else:
                    d |= {"name": f"Pad {k}{hn} ({PAD_ROLE[k]})", "short": f"P{k}"}
                    src = PAD_SRC[PAD_ROLE[k].replace(",", "").split()[0]]
                d |= {"category": "pad", "block": inst, "symbol": "pad", "ports": {"electrical": e}, "conf": "L", "bbox_px": bb,
                      "source": src}
            elif it.kind == "lead":
                if it.id == "common":
                    d |= {"name": "Common return of all heaters", "short": "COM", "category": "trace", "block": inst,
                          "symbol": "box", "ports": {"electrical": e}, "conf": "L", "bbox_px": bb,
                          "source": "[measured: vertical bar between the two pads 8, lower-metal strip, drops and west branch followed on the picture]"}
                else:
                    key = leaf.removeprefix("lead_")
                    n = (f"Lead from thermo-optic pad {TPAD[key]} to the {TO_ROLE[key]}{hn}" if leaf.startswith("lead_") else
                         {"sig_a": "Lead from pad 3 to photodiodes 1 and 2", "sig_b": "Lead from pad 6 to photodiodes 3 and 4"}.get(
                             leaf, f"Bias lead of photodiode {leaf[-1]}, from the lower plate") + hn)
                    d |= {"name": n, "short": "t", "category": "trace", "block": inst, "symbol": "box", "conf": "L", "bbox_px": bb,
                          "source": "[measured: lead edges or centre line on enhanced crops, +-0.7 px]"}
            else:
                n, sh, cat, sym, src, desc = txt[leaf]
                if h and not joined:
                    sh += " " + h.upper()
                d |= {"name": n + hn, "short": sh, "category": cat, "block": inst, "symbol": sym}
                pp = ({"optical": o} if o else {}) | ({"electrical": e} if e else {})
                d |= {"ports": pp, "conf": "L", "bbox_px": bb, "source": src}
                if desc:
                    d["desc"] = desc
            insts.append(d)

    conns: list[dict] = []

    def opt(a: str, b: str, via: str, name: str) -> None:
        conns.append({"from": a, "to": b, "via": via, "source": f"[paper: {E10} p.2 Fig. 2] [measured: guide followed on the picture]"})
        wires[via]["name"] = name

    def seam(a: str, b: str) -> None:
        conns.append({"from": a, "to": b, "source": f"[paper: {E10} p.2 Fig. 2] adjoining parts on one guide"})

    for pt, side in (("o1", "nw"), ("o2", "ne"), ("o3", "se"), ("o4", "sw")):
        seam(f"gc.{pt}", f"taper_{side}.o1")
    opt("taper_nw.o2", "comb_u.o3", "arm_nw", "North-west grating arm to the upper combiner")
    opt("taper_sw.o2", "comb_l.o3", "arm_sw", "South-west grating arm to the lower combiner")
    opt("taper_ne.o2", "cross.o2", "arm_ne", "North-east grating arm to the crossing")
    opt("taper_se.o2", "cross.o1", "arm_se", "South-east grating arm to the crossing")
    opt("cross.o3", "comb_u.o2", "arm_se2", "South-east grating arm from the crossing to the upper combiner")
    opt("cross.o4", "comb_l.o2", "arm_ne2", "North-east grating arm from the crossing to the lower combiner")
    for h in "ul":
        hn = HALF[h]
        seam(f"comb_{h}.o1", f"filter_{h}.o1")
        seam(f"filter_{h}.o2", f"corner_{h}.o1")
        # port numbers of the couplers run north to south: the lower guides use the south ports
        i, o = ("o1", "o3") if h == "u" else ("o2", "o4")
        opt(f"corner_{h}.o2", f"mmi1.{i}", f"ps1_{h}", f"Controller guide, pair 1, {hn}")
        for k in (2, 3, 4):
            opt(f"mmi{k - 1}.{o}", f"mmi{k}.{i}", f"ps{k}_{h}", f"Controller guide, pair {k}, {hn}")
        z = f"mzdi_{h}"
        opt(f"mmi4.{o}", f"{z}_split.o1", f"{z}_bus", f"Guide from the polarization controller to the {hn} delay interferometer")
        opt(f"{z}_split.o3", f"{z}_hybrid.o3", f"{z}_short", f"Short arm of the {hn} delay interferometer")
        opt(f"{z}_split.o2", f"{z}_hybrid.o4", f"{z}_long", f"Long arm of the {hn} delay interferometer")
        for k, pt in ((1, "o5"), (3, "o6"), (4, "o7"), (2, "o8")):
            opt(f"{z}_hybrid.{pt}", f"pd_{h}_pd{k}.o1", f"pd_{h}_g_pd{k}", f"Guide to photodiode {k}, {hn} half")

    nets: list[tuple[str, str]] = []

    def el(a: str, b: str, net: str, via: str | None = None, src: str = "[measured: lead followed on the picture]") -> None:
        c = {"from": a, "to": b, "kind": "electrical", "net": net, "source": src}
        if via:
            c["via"] = via
        conns.append(c)

    for h in "ul":
        z = f"pd_{h}"
        for lead, (src, dst) in p.diode_ends.items():
            el(f"{z}_{src}", f"{z}_{dst}", f"{z}/{NET_OF_LEAD[lead]}", f"{z}_{lead}")
        s = "[measured: the signal strip runs on over the first photodiode to the edge of the second]"
        el(f"{z}_pad3.e1", f"{z}_pd2.e2", f"{z}/signal_outer", None, s)
        el(f"{z}_pad6.e1", f"{z}_pd4.e2", f"{z}/signal_inner", None, s)
        for k, pd in enumerate((2, 4, 5, 7)):
            el(f"{z}_pad{pd}.e1", f"{z}_cap_top.e{k + 1}", f"{z}/ground", None, "[measured: plate tab as wide as the pad]")
        s = "[measured: dark neck from the pad frame up to the lower plate]"
        el(f"{z}_pad1.e1", f"{z}_cap_west.e1", f"{z}/bias_west", None, s)
        el(f"{z}_pad8.e1", f"{z}_cap_east.e1", f"{z}/bias_east", None, s)
        role = f"[measured: shapes of one net on the picture] [estimate: role from the pad order and the bias pad label, {E10} p.2 Fig. 4]"
        nets += [(f"{z}/{n}", role) for n in ("bias_west", "ground", "signal_outer", "signal_inner", "bias_east")]
        for key, k in TPAD.items():
            _, hid = p.heater_item(key, h)
            net = f"thermo/{p.HEAT_NET[key]}_{HALF[h]}"
            el(f"tpad{k}_{h}.e1", f"{hid}.{p.HEAT[key][2]}", net, f"lead_{key}_{h}")
            nets.append((net, "[measured: one lead per heater]"))
    for pn, dst in p.common_ports:
        a, b = (dst, f"common.{pn}") if dst.startswith("tpad") else (f"common.{pn}", dst)
        el(a, b, f"thermo/{p.COMMON_NET}", None, "[measured: common return followed on the picture]")
    nets.append((f"thermo/{p.COMMON_NET}", "[measured: one connected metal figure on the picture]"))

    w("\ninstances:")
    for d in insts:
        if not d.get("name"):
            raise ValueError(f"{d['id']}: no connection names this guide")
        w(f"  - {fmt(d)}")
    for mid, m in marks["text"].items():
        src = "[measured: glyph box on a 6x crop]"
        if m.get("doubt"):
            src = f"[estimate: {m['doubt']}] [measured: glyph box on an 8x crop]"
        w(f"  - {fmt({'id': mid, 'name': 'Text ' + m['text'], 'short': m['text'], 'category': 'mark', 'block': 'marks', 'symbol': 'box', 'conf': 'I' if m.get('doubt') else 'L', 'bbox_px': [float(v) for v in m['box']], 'source': src})}")
    extra = [
        {"id": "neighbour_die", "name": "Waveguide of the neighbouring die (not drawn)", "short": "Edge", "category": "mark",
         "block": "marks", "symbol": "box", "withheld": "short arc at the top picture edge, x about 350 px, y under 15 px: the waveguide corner of the next die of the wafer, one die height above the same corner of this die; not part of this chip",
         "source": "[measured: arc at the top edge of the picture]"},
    ]
    for d in extra:
        w(f"  - {fmt(d)}")
    w("\nconnections:")
    for c in conns:
        w(f"  - {fmt(c)}")
    w("\nstated_counts:")
    for k, n, cat, rx, src in [
        ("grating_couplers", 1, "io", None, f"[paper: {E10} p.1 a 2-D grating coupler]"),
        ("combiners_2x1", 2, None, "^comb_[ul]$", f"[paper: {E10} p.2 opposite directions combined in 2 x 1 couplers; Fig. 2]"),
        ("couplers_2x2", 4, None, "^mmi[1-4]$", f"[paper: {E10} p.2 four 2 x 2 couplers]"),
        ("controller_phase_shifters", 8, None, "^heat[1-4]_[ul]$", f"[paper: {E10} p.2 four pairs of waveguides with phase shifters]"),
        ("delay_arm_phase_shifters", 2, None, "^mzdi_[ul]_heat$", f"[paper: {E10} p.2 phase shifter on the long arm of each interferometer]"),
        ("delay_interferometers", 2, None, "^mzdi_[ul]_split$", f"[paper: {E10} p.2 two delay interferometers]"),
        ("hybrids_2x4", 2, None, "^mzdi_[ul]_hybrid$", f"[paper: {E10} p.2 2 x 4 couplers as 90 deg hybrids]"),
        ("photodiodes", 8, "pd", None, f"[paper: {E10} p.2 four balanced pairs of germanium photodiodes]"),
    ]:
        e: dict = {"count": n}
        if cat:
            e["category"] = cat
        if rx:
            e["ids"] = rx
        w(f"  {k}: {fmt(e | {'source': src})}")
    w("\nnets:")
    for n, s in nets:
        w(f"  - {fmt({'name': n, 'source': s})}")
    w("\nschematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true, fit_ports: true}")
    out = CHIP / "netlist.yaml"
    out.write_text("\n".join(L) + "\n")
    (CHIP / "netlist_schematic.yaml").write_text(display_text())
    print(f"wrote netlist.yaml: {len(insts) + len(marks['text']) + len(extra)} instances, {len(conns)} connections, {len(nets)} nets")


if __name__ == "__main__":
    main()
