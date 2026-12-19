"""Generate netlist.yaml (schema pic-netlist/2) of the Stabile, DasMahapatra and Williams 2016 4 x 4 InP ring switch.

netlist.yaml is generated: edit this file, then rerun. Picture boxes (bbox_px, image px of Fig. 2, config/scale.yaml)
come from the anchors in config/placement.yaml and the sizes in config/cells.yaml through blocks/geo.py and the route
plan, never from the built layout. Run from the repository root:
    uv run python -m pic_layouts.chips.stabile2016-inp-4x4-ring-switch.netlist_gen
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import yaml

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "stabile2016-inp-4x4-ring-switch"
DRAW = "[measured: Fig. 2(a) p.2, mask drawing, 6-14x crops]"
SEC = "[paper: p.2 Sec. II]"
TXT_ELEM = "[paper: p.1-2 Sec. II, third-order switch element: input bus, three racetrack rings of 1305 um, drop to the vertical output bus; 450 um couplers, gaps 1.1 and 1.56 um, 20 um deep-etched whispering-gallery bends; Fig. 1(a)]"
TXT_MAT = f"{SEC} identical elements on four rows and four columns at 850 um x 250 um pitch, a 4 x 4 crosspoint matrix (Fig. 2(a))"
TXT_EL = "[paper: p.2 Sec. II, three control electrodes per element on the four couplers: one over each outer coupler, the third over the two inner ones; Fig. 1(c)]"
TXT_SOA = f"{SEC} 500 um long SOAs after each input-output port"
TXT_MON = f"{SEC} on-chip photonic circuitry for calibration and on-chip monitoring"
TXT_PAD = f"{SEC} metal tracks leave the chip pads and reach the chip edges for wire-bonding (red lines and rectangles in Fig. 2(a))"
PINLBL = "[measured: Fig. 2(a), arrow-tipped guide end with a dark box, labelled PIN next to its pad]"
KN = {1: "electrode 1 (third ring / drop-guide coupler)", 2: "electrode 2 (the two inner couplers)", 3: "electrode 3 (input-bus / first-ring coupler)"}


def _flow(d: dict[str, Any]) -> str:
    return yaml.safe_dump(d, default_flow_style=True, width=100000, sort_keys=False, allow_unicode=False).strip()


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks import geo, plan
    from .cells.common import params

    def bum(pts_um, pad: float = 0.5) -> list[float]:
        a = np.asarray([geom.um_to_px(float(p[0]), float(p[1])) for p in pts_um], float)
        lo, hi = a.min(0) - pad, a.max(0) + pad
        return [round(float(v), 1) for v in (lo[0], lo[1], hi[0], hi[1])]

    def rel(c, x0: float, y0: float, x1: float, y1: float, pad: float = 0.3) -> list[float]:
        c = np.asarray(c, float)
        return bum([c + [x0, y0], c + [x1, y1]], pad)

    out: list[str] = []
    w = out.append
    used: set[str] = set()
    cons: list[str] = []

    def inst(id_: str, **kw: Any) -> None:
        if id_ in used:
            raise ValueError(f"duplicate id {id_}")
        used.add(id_)
        w(f"  - {_flow({'id': id_, **{k: v for k, v in kw.items() if v is not None}})}")

    def con(a: str, b: str, src: str, via: str | None = None, net: str | None = None) -> None:
        d: dict[str, Any] = {"from": a, "to": b}
        if via:
            d["via"] = via
        if net:
            d |= {"kind": "electrical", "net": net}
        d["source"] = src
        cons.append(f"  - {_flow(d)}")

    R = {r.id: r for r in plan.routes()}
    trk = plan.tracks()
    stub = plan.stubs()

    def wire(rid: str, name: str, block: str, src: str) -> None:
        r = R[rid]
        if r.kind == "wgm":
            pts = r.pts
        else:
            pts = plan.centre(r)[0]
        inst(rid, name=f"Guide, {name}", short="Guide", category="wg", block=block, conf="L", schematic=False, bbox_px=bum(pts), source=src)
        con(r.a, r.b, src, via=rid)

    def pad_lead(net: str, block: str, dev_port: str, what: str, src: str) -> None:
        p = geo.pad_of(net)
        inst(f"pad_{net}", name=f"Pad, {what}", short="Pad", category="pad", block=block, symbol="pad", ports=["e1"], conf="L",
             bbox_px=[float(v) for v in p["box"]], source=f"{TXT_PAD} {DRAW} red rectangle, {p['row'].replace('top', 'upper row ').replace('bot', 'lower row ').replace('right', 'east column')}")
        src = (f"{DRAW} the arrow tip lies on the pad [assumed: contact and pad are one metal, drawn as a short track inside the pad]" if net.startswith("pin_row")
               else f"{TXT_PAD} {DRAW} red track followed from the pad; planar order of the tracks")
        pts = list(trk[net])
        if net in stub:
            src += "; with the short metal bar running south under the photodiode arrow [measured: Fig. 2(a) 10-14x, red-map profiles], joined to the contact below the guide"
            pts += [q for poly in stub[net] for q in poly]
        if geo.track(p["name"]) and p["row"] != "right":
            src += "; fan between the pad rows and the lanes [measured: corner heights and fillet radius fitted to the drawn track]"
        inst(f"ld_{net}", name=f"Track, {what}", short="Track", category="trace", block=block, conf="L", schematic=False,
             bbox_px=bum(pts, 2.0), source=src)
        con(f"pad_{net}.e1", dev_port, src, via=f"ld_{net}", net=f"metal/{net}")

    w("""# Netlist of the 4 x 4 InP switch matrix with electro-optically actuated third-order micro-ring resonators of
# R. Stabile, P. DasMahapatra and K. A. Williams, IEEE Photonics Technology Letters 28(24), 2874 (2016) (schema
# pic-netlist/2; reference: pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not this one.
# Source: the text (pp.1-2), the element drawings (Fig. 1) and the mask drawing of the matrix (Fig. 2(a)). Instance id =
# GDS instance name; the parts of a switch element carry the joined id sw<i><j>_<part>. Light path: facet -> input SOA i
# -> input bus i through the crossings of columns 1-4 -> photodiode at the east end (through port). At element (i, j)
# the three rings drop the selected channel into the drop guide, which joins the vertical output bus of column j; the bus
# runs north through the elements above (crossing their input buses) to the output line j -> monitor tap and photodiode
# -> output SOA j -> facet. The south end of each output bus goes to a calibration circuit (one racetrack ring between
# a folded input guide and a drop guide) with two photodiodes. Electrical: 48 electrodes, 8 SOAs and 16 photodiodes, each on its own pad (72 pads).
schema: pic-netlist/2""")
    w(f'chip: {{id: {TOP}, name: "4 x 4 InP switch matrix with electro-optic third-order ring resonators"}}')
    w("""
categories:
  ring: {name: Ring switch element, color: "#4fc3f7", desc: "input bus, three coupled racetrack rings and the drop guide"}
  crossing: {name: Crossing, color: "#90caf9", desc: "the vertical output bus crossing an input bus"}
  phase: {name: Electrode, color: "#ff8a65", desc: "electro-optic phase electrode on the directional couplers"}
  soa: {name: SOA, color: "#ffd740", desc: "500 um semiconductor optical amplifier"}
  pd: {name: Photodiode, color: "#f06292", desc: "PIN photodiode at a guide end"}
  tap: {name: Monitor tap, color: "#26c6da", desc: "directional-coupler tap on an output line"}
  cal: {name: Calibration circuit, color: "#ce93d8", desc: "single racetrack ring at the south end of an output bus, through and drop ports to two photodiodes"}
  io: {name: Facet, color: "#90a4ae", desc: "input and output facets"}
  pad: {name: Pad, color: "#ffab40", desc: "wire-bond pads"}
  trace: {name: Metal track, color: "#ffcc80", desc: "tracks from the pads to the electrodes, SOAs and photodiodes"}
  wg: {name: Waveguide, color: "#4dd0e1", desc: "routing guides"}
  mark: {name: Die text, color: "#b0bec5", desc: "text on the mask"}

blocks:""")
    blocks: list[dict[str, Any]] = [
        {"id": "inputs", "name": "Inputs", "short": "Inputs", "color": "#ffd740", "desc": "four facets, input SOAs, their pads and the guides to the matrix",
         "source": f"{TXT_SOA} {DRAW}", "gds_path": []},
        {"id": "matrix", "name": "Switch matrix", "short": "Matrix", "color": "#4fc3f7", "desc": "16 third-order ring elements on four rows and four columns",
         "source": f"{TXT_MAT} {DRAW}", "gds_path": []},
        {"id": "outputs", "name": "Outputs", "short": "Outputs", "color": "#26c6da", "desc": "output lines, monitor taps and photodiodes, output SOAs, facets",
         "source": f"{TXT_SOA} {TXT_MON} {DRAW}", "gds_path": []},
        {"id": "cal", "name": "Calibration circuits", "short": "Calibration", "color": "#ce93d8", "desc": "four calibration circuits below row 4 and their eight photodiodes",
         "source": f"{TXT_MON} {DRAW}", "gds_path": []},
        {"id": "marks", "name": "Text on the mask", "short": "Text", "color": "#b0bec5", "desc": "the label of the generic cell, not drawn", "source": DRAW},
    ]
    for i in geo.IS:
        blocks.append({"id": f"in{i}", "name": f"Input {i}", "parent": "inputs", "short": f"In {i}", "color": "#ffd740",
                       "desc": f"facet, SOA, guide to row {i}", "source": f"{TXT_SOA} {DRAW}",
                       "gds_path": [f"/guides/f_in{i}", f"/io/soa_in{i}", f"/guides/w_in{i}", f"/metal/pad_soa_in{i}", f"/metal/ld_soa_in{i}"]})
    for i in geo.IS:
        blocks.append({"id": f"row{i}", "name": f"Row {i} (input {i})", "parent": "matrix", "short": f"Row {i}", "color": "#4fc3f7",
                       "desc": f"elements {i}x1 to {i}x4 on input bus {i}, its through-port photodiode", "source": f"{TXT_MAT} {DRAW}",
                       "gds_path": [f"/io/pin_row{i}", f"/metal/pad_pin_row{i}", f"/metal/ld_pin_row{i}"]})
        for j in geo.JS:
            mem = [f"/sw{i}{j}"] + [f"/metal/{p}_sw{i}{j}_e{k}" for k in geo.KS for p in ("pad", "ld")]
            if i < 4:
                mem.append(f"/guides/v{i}{j}")
            mem.append(f"/guides/h{i}{j}" if j < 4 else f"/guides/pr{i}")
            blocks.append({"id": f"sw{i}{j}", "name": f"Switch element {i}x{j} (input {i} to output {j})", "parent": f"row{i}", "short": f"{i}x{j}",
                           "color": "#4fc3f7", "desc": "ring device, crossing, output-bus stub, three electrodes with their tracks and pads, with the input bus to the next element"
                           + (" (the through-port S-bend in column 4)" if j == 4 else "") + (" and the output bus from the element below" if i < 4 else ""),
                           "source": f"{TXT_ELEM} {TXT_EL} {DRAW}", "gds_path": mem})
    for j in geo.JS:
        blocks.append({"id": f"out{j}", "name": f"Output {j}", "parent": "outputs", "short": f"Out {j}", "color": "#26c6da",
                       "desc": f"output line of column {j}, monitor tap and photodiode, SOA, facet", "source": f"{TXT_SOA} {TXT_MON} {DRAW}",
                       "gds_path": [f"/guides/ob{j}", f"/io/tap{j}", f"/guides/tp{j}", f"/io/pin_tap{j}", f"/guides/so{j}", f"/io/soa_out{j}",
                                    f"/guides/f_out{j}", f"/metal/pad_soa_out{j}", f"/metal/ld_soa_out{j}", f"/metal/pad_pin_tap{j}", f"/metal/ld_pin_tap{j}"]})
        blocks.append({"id": f"cal{j}b", "name": f"Calibration, column {j}", "parent": "cal", "short": f"Cal {j}", "color": "#ce93d8",
                       "desc": f"south end of output bus {j}, calibration ring, two photodiodes", "source": f"{TXT_MON} {DRAW}",
                       "gds_path": [f"/guides/cin{j}", f"/cal{j}", *[f"/{p}" for s in "ab" for p in (f"guides/ca{j}{s}", f"io/pin_cal{j}{s}", f"metal/pad_pin_cal{j}{s}", f"metal/ld_pin_cal{j}{s}")]]})
    # a parent block holds the layout paths of its children too
    byid = {b["id"]: b for b in blocks}
    for b in reversed(blocks):
        if b.get("parent"):
            par = byid[b["parent"]]
            par["gds_path"] = par["gds_path"] + [p for p in b.get("gds_path", []) if p not in par["gds_path"]]
    for b in blocks:
        w(f"  - {_flow(b)}")

    w("\ninstances:")
    g, r = geo.ring_geom(), geo.ring()
    S = params("soa")
    L2 = float(S["length_um"]) / 2
    off, H = float(S["guide_above_bottom_um"]), float(S["box_um"])
    xs = geo.soa_centre_x()
    # ---------------------------------------------------------------- inputs
    for i in geo.IS:
        y = geo.bus_y(i)
        inst(f"fin{i}", name=f"Input facet {i}", short=f"In {i}", category="io", block=f"in{i}", symbol="edge", ports=["o1"],
             withheld=f"facet of input guide {i} at the west edge of the cell; its plan view (angle, spot-size converter) is not resolved on the drawing; the guide is drawn to the edge",
             source=f"{TXT_SOA} [paper: p.3 light launched into the inputs] {DRAW}")
        wire(f"f_in{i}", f"facet to input SOA {i}", f"in{i}", f"{DRAW} straight on bus line {i}")
        inst(f"soa_in{i}", name=f"Input SOA {i}", short=f"SOA in{i}", category="soa", block=f"in{i}", symbol="amp",
             ports={"optical": ["o1", "o2"], "electrical": ["e1"]}, conf="L", bbox_px=rel((xs, y), -L2, -off, L2, H - off),
             source=f"{TXT_SOA} {DRAW} metal box labelled SOA in{i}, x 143.5-200.5 px, guide 3.3 px above its bottom edge")
        pad_lead(f"soa_in{i}", f"in{i}", f"soa_in{i}.e1", f"input SOA {i}", "")
        wire(f"w_in{i}", f"input SOA {i} to element {i}x1", f"in{i}", f"{DRAW} straight on bus line {i}")
    # ---------------------------------------------------------------- matrix
    Rb = g["R"]
    for i in geo.IS:
        for j in geo.JS:
            c = (geo.col_x(j), geo.bus_y(i))
            b = f"sw{i}{j}"
            top = i == 1
            y1 = (g["yb"] + Rb) if top else (g["ya"] + Rb)
            inst(f"{b}_ring", name=f"Third-order ring resonator, element {i}x{j}", short=f"Rings {i}x{j}", category="ring", block=b, symbol="ring",
                 ports=["o1", "o2", "o3", "o4"], conf="L", bbox_px=rel(c, r["bus_west_um"], -1.0, r["drop_x_um"] + 1.0, y1),
                 source=f"{TXT_ELEM} {DRAW} element on the measured lattice at the stated pitch; ring bends and drop guide on the drawing",
                 desc="o1 input bus west, o2 input bus east (to the crossing), o3 drop out (north: " + ("the output line" if top else "the output bus") + "), o4 drop in (from the crossing below, south)")
            inst(f"{b}_x", name=f"Crossing, output bus {j} over input bus {i}", short="X", category="crossing", block=b, symbol="crossing",
                 ports=["o1", "o2", "o3", "o4"], conf="I", bbox_px=rel((geo.x_bus(j), c[1]), -10, -10, 10, 10),
                 source=f"{DRAW} the vertical bus passes through input bus {i} at x {geo.x_bus(j) / geo.s():.1f} px; a plain 90 deg intersection of two guides [measured: Fig. 1(a), 1(c)]; arm length [assumed: 10 um]",
                 desc="o1 west, o2 north, o3 east, o4 south")
            inst(f"{b}_vn", name=f"Guide, crossing to the drop guide, element {i}x{j}", short="Guide", category="wg", block=b, conf="L", schematic=False,
                 bbox_px=rel((geo.x_bus(j), c[1]), -1, 10, 1, g["yb"] - Rb), source=f"{TXT_ELEM} {DRAW}")
            con(f"{b}_ring.o2", f"{b}_x.o1", f"{TXT_ELEM} {DRAW}")
            con(f"{b}_x.o2", f"{b}_ring.o4", f"{TXT_ELEM} {DRAW}", via=f"{b}_vn")
            hl = float(params("electrode")["length_um"]) / 2
            for k in geo.KS:
                e0, e1 = geo.electrode(k)
                inst(f"{b}_pm{k}", name=f"Electrode {k}, element {i}x{j}", short=f"E{k}", category="phase", block=b, symbol="phase",
                     ports={"electrical": ["e1"]}, conf="L", bbox_px=rel(c, -hl, e0, hl, e1),
                     source=f"{TXT_EL} [paper: p.2, contact along the 450 um couplers] [measured: Fig. 1(c) extent; Fig. 2(a) pink electrode over the couplers]", desc=KN[k])
                pad_lead(f"{b}_e{k}", b, f"{b}_pm{k}.e1", f"element {i}x{j} {KN[k]}", "")
        for j in (1, 2, 3):
            wire(f"h{i}{j}", f"input bus {i}, element {i}x{j} to {i}x{j + 1}", f"sw{i}{j}", f"{TXT_MAT} {DRAW}")
        tip, _ = geo.pin_place(f"pin_row{i}")
        wire(f"pr{i}", f"input bus {i} to its through-port photodiode", f"sw{i}4", f"{DRAW} S-bend from the column 4 crossing to the arrow")
        inst(f"pin_row{i}", name=f"Photodiode, through port of input {i}", short=f"PD row {i}", category="pd", block=f"row{i}", symbol="pd",
             ports={"optical": ["o1"], "electrical": ["e1"]}, conf="L", bbox_px=rel(tip, -1, -9, 25, 9), source=f"{TXT_MON} {PINLBL}")
        pad_lead(f"pin_row{i}", f"row{i}", f"pin_row{i}.e1", f"photodiode, through port of input {i}", "")
    for i in (1, 2, 3):
        for j in geo.JS:
            wire(f"v{i}{j}", f"output bus {j}, element {i + 1}x{j} to {i}x{j}", f"sw{i}{j}", f"{TXT_ELEM} {DRAW} the return guide of element {i + 1}x{j} turns north into the bus")
    # ---------------------------------------------------------------- outputs
    t = geo.raw()["taps"]
    for j in geo.JS:
        yo = geo.out_y(j)
        wire(f"ob{j}", f"output bus {j} to its output line", f"out{j}", f"{DRAW} column {j} turns west at y {geo.raw()['io']['out_y'][j - 1]} px")
        x0 = geo.X(float(t["main"][0]))
        inst(f"tap{j}", name=f"Monitor tap, output {j}", short=f"Tap {j}", category="tap", block=f"out{j}", symbol="coupler",
             ports=["o1", "o2", "o3", "o4"], conf="L", bbox_px=bum([(x0, yo - 1), (geo.X(float(t["main"][1])), geo.tap_y(j) + 22)]),
             source=f"{TXT_MON} {DRAW} guide parallel to output line {j} at x 213-231 px, west end looping to the photodiode, east end curled; gap [assumed: 1.1 um, the stated bus gap]",
             desc="o1 line east, o2 line west (to the SOA), o3 tap west end (to the photodiode), o4 curled east end (termination)")
        wire(f"tp{j}", f"tap {j} to its photodiode", f"out{j}",
             f"{DRAW} slanted riser from the tap guide north-west to y 81.3 px, then west into the photodiode [measured: 16x ridge rows]" if j == 4
             else f"{DRAW} loop with its west apex at x {t['loop_apex_x'][j - 1]} px [measured: circle fit of the loop ridge]")
        tip, h = geo.pin_place(f"pin_tap{j}")
        inst(f"pin_tap{j}", name=f"Photodiode, monitor of output {j}", short=f"PD out {j}", category="pd", block=f"out{j}", symbol="pd",
             ports={"optical": ["o1"], "electrical": ["e1"]}, conf="L",
             bbox_px=rel(tip, -25, -9, 1, 9) if h == 180.0 else rel(tip, -1, -9, 25, 9), source=f"{TXT_MON} {PINLBL}")
        pad_lead(f"pin_tap{j}", f"out{j}", f"pin_tap{j}.e1", f"photodiode, monitor of output {j}", "")
        wire(f"so{j}", f"tap {j} to output SOA {j}", f"out{j}", DRAW)
        inst(f"soa_out{j}", name=f"Output SOA {j}", short=f"SOA out{j}", category="soa", block=f"out{j}", symbol="amp",
             ports={"optical": ["o1", "o2"], "electrical": ["e1"]}, conf="L", bbox_px=rel((xs, yo), -L2, -off, L2, H - off),
             source=f"{TXT_SOA} {DRAW} metal box labelled SOA out{j}", desc="o2 east (from the matrix), o1 west (to the facet)")
        pad_lead(f"soa_out{j}", f"out{j}", f"soa_out{j}.e1", f"output SOA {j}", "")
        wire(f"f_out{j}", f"output SOA {j} to the facet", f"out{j}", DRAW)
        inst(f"fout{j}", name=f"Output facet {j}", short=f"Out {j}", category="io", block=f"out{j}", symbol="edge", ports=["o1"],
             withheld=f"facet of output guide {j} at the west edge of the cell; its plan view is not resolved on the drawing; the guide is drawn to the edge",
             source=f"{TXT_SOA} {DRAW}")
    # ---------------------------------------------------------------- calibration
    for j in geo.JS:
        wire(f"cin{j}", f"output bus {j}, south end to its calibration circuit", f"cal{j}b", f"{TXT_MON} {DRAW} the vertical bus continues south past row 4 to the calibration ring")
        o = geo.cal_origin(j)
        cc = geo.cal()
        inst(f"cal{j}", name=f"Calibration circuit, column {j}: one racetrack ring", short=f"Cal {j}", category="cal", block=f"cal{j}b", symbol="ring",
             ports=["o1", "o2", "o3", "o4"], conf="L", bbox_px=bum([(o[0] + cc["xw"] - 1, o[1] + cc["yk"] - 1), (o[0] + r["drop_x_um"] + 1, o[1] + 108.0)]),
             source=f"{TXT_MON} [measured: Fig. 2(a) 12x crops of all four columns: three guide lines 5 px apart below row 4; the input guide comes down the output bus, runs west, folds back east "
                    "along the ring and turns south; the drop guide turns south at the west end and hooks back west at the east end; deep-shallow transitions on the ring arms] "
                    "[measured: Fig. 2(a), U-bend apexes +-35.4 to +-36.3 px from the column centre, equal to the element rings within 0.3 px; line pitch 4.98 px] "
                    "[assumed: gaps 1.1 um and 20 um bends of the element design, below the drawing's resolution]",
             desc="o1 input from the output bus (north), o2 drop port (west output), o3 through port (east output), o4 hooked end of the drop guide (termination)")
        for s_ in ("a", "b"):
            nm = f"pin_cal{j}{s_}"
            wire(f"ca{j}{s_}", f"calibration circuit {j}, {'west' if s_ == 'a' else 'east'} output to its photodiode", f"cal{j}b", f"{TXT_MON} {DRAW} guide followed to the arrow")
            tip, _ = geo.pin_place(nm)
            inst(nm, name=f"Photodiode, calibration circuit {j} {'west' if s_ == 'a' else 'east'} output", short=f"PD cal {j} {'W' if s_ == 'a' else 'E'}", category="pd",
                 block=f"cal{j}b", symbol="pd", ports={"optical": ["o1"], "electrical": ["e1"]}, conf="L", bbox_px=rel(tip, -9, -25, 9, 1),
                 source=f"{TXT_MON} {PINLBL}")
            pad_lead(nm, f"cal{j}b", f"{nm}.e1", f"photodiode, calibration circuit {j} {'west' if s_ == 'a' else 'east'} output", "")
    inst("cell_id", name="Text on the mask, Cell-ID", short="Text", category="mark", block="marks", conf="L", schematic=False, bbox_px=[548.0, 167.0, 581.0, 175.0],
         withheld="text 'Cell-ID' between columns 3 and 4 above row 1, the label of the generic cell; on the photograph a bright framed text block at this place, the text illegible; not drawn",
         source=DRAW)

    w("\nconnections:")
    out.extend(cons)
    w("\nnets:")
    for p in geo.pads():
        w(f"  - {_flow({'name': 'metal/' + p['net'], 'source': f'{TXT_PAD} labelled on its pad'})}")
    w("""
stated_counts:
  switch_elements: {count: 16, ids: '^sw\\d\\d_ring$', source: "[paper: p.2 Sec. II, includes 16 switch elements in total]"}
  electrodes: {count: 48, category: phase, source: "[paper: p.2 Sec. II, a total number of 48 control electrodes; three per element]"}
  soas: {count: 8, category: soa, source: "[paper: p.2 Sec. II, 500 um SOAs after each input-output port of the 4 x 4 matrix]"}

schematic: {dx: 110, dy: 56, block_frames: true, title: true, views: true, clear_wires: true}""")
    (CHIP / "netlist.yaml").write_text("\n".join(out) + "\n")
    print(f"wrote netlist.yaml: {len(used)} instances, {len(cons)} connections")


if __name__ == "__main__":
    main()
