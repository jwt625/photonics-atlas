"""Generate netlist.yaml (schema pic-netlist/2) of the Ding et al. 2018 4 x 4 dilated Benes hybrid MZI-SOA switch.

netlist.yaml is generated: edit this file, then rerun. Picture boxes (bbox_px, image px of the working picture,
config/scale.yaml) come from the anchors in config/placement.yaml and the sizes in config/cells.yaml through
blocks/geo.py and blocks/routes.py, never from the built layout. Run from the repository root:
    uv run python -m pic_layouts.chips.ding2017-inp-4x4-mzi-soa-switch.netlist_gen
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import yaml

from pic_layouts.harness import chipcfg, geom

CHIP = Path(__file__).resolve().parent
TOP = "ding2017-inp-4x4-mzi-soa-switch"
PHOTO = "[measured: Fig. 3(b) p.3, photograph, 3-8x enhanced crops]"
DRAW = "[measured: Fig. 3(a) p.3, layout drawing]"
TEXT_MZI = "[paper: p.3 Fig. 1, MZI of two 2 x 2 MMI couplers with both arms biased; both outputs linked to short SOAs]"
TEXT_PM = "[paper: p.3 Sec. III, 1000 um (or 900 um where necessary to fit the sector) long QCSE phase modulators]"
TEXT_SOA = "[paper: p.3 Sec. III, 230 um long SOAs after each MZI, 250 um for the SOAs connected to the shuffle network]"
TEXT_BLK = "[paper: p.3 Fig. 2 caption, four 2 x 2 dilated building blocks, each with four MZIs and eight SOAs]"
TEXT_FOLD = ("[paper: p.3 Sec. III, folded to fit a 4 mm x 6 mm sector: four input and four output ports at the same edge, "
             "the folded shuffle network at the opposing end]")
TEXT_SHUF = "[paper: p.3 Sec. III, shuffle network of deep etched passive guides] [paper: p.4 Fig. 5, S-bends and circular bends]"
TEXT_IO = "[paper: p.3 Sec. III, ports at the west edge] [paper: p.4 Sec. IV, lensed fibres couple light in and out]"
BNAME = {"in12": "Input block, inputs 1 and 2", "in34": "Input block, inputs 3 and 4",
         "out12": "Output block, outputs 1 and 2", "out34": "Output block, outputs 3 and 4"}
BSHORT = {"in12": "In 1-2", "in34": "In 3-4", "out12": "Out 1-2", "out34": "Out 3-4"}
ROLE = {"a": "first switch, upper lane", "b": "first switch, lower lane", "c": "second switch, upper lane",
        "d": "second switch, lower lane"}
TEXT_PORTS = ("[paper: p.3 Sec. III, the 2 x 2 dilated block has four inputs and four outputs, only one of each pair on at a time, "
              "so the outer ports work as 1 x 2 and 2 x 1 elements]")
TEXT_TL = "[paper: p.3 Sec. III, transmission-line electrodes whose matched terminations are omitted]"


# guides of the block cell shown with a stage (the stage at one end of each guide, so that the schematic shows it once)
ROUTES_HELD = {("in", True): "holds the guides from its facets and from its SOAs to the next switch or the crossing",
               ("in", False): "holds the guide from the crossing into its coupler",
               ("out", True): "holds the guides from its SOAs to the next switch or the crossing",
               ("out", False): "holds the guide from the crossing into its coupler and the guides from its SOAs to the facets"}


def stage_name(sid: str) -> str:
    b, k = sid.split("_")
    return f"{ROLE[k]}, {BNAME[b].lower()}"


def end_name(dev: str) -> str:
    """Plain name of a route end (a device id)."""
    if dev.startswith(("fin", "fout")):
        io = "input" if dev.startswith("fin") else "output"
        return f"{io} {dev[-2]} facet, {'upper' if dev[-1] == 'u' else 'lower'} guide"
    if dev.startswith("sh_x"):
        return f"shuffle crossing {dev[4:]}"
    if dev.endswith("_x"):
        return f"crossing of the {BNAME[dev[:-2]].lower()}"
    sid, leaf = dev.rsplit("_", 1)
    if leaf.startswith("soa"):
        return f"{'upper' if leaf[-1] == '1' else 'lower'} SOA of the {stage_name(sid)}"
    if leaf == "mmi1":
        return f"input coupler of the {stage_name(sid)}"
    raise ValueError(f"no plain name for {dev}")


def _flow(d: dict[str, Any]) -> str:
    return yaml.safe_dump(d, default_flow_style=True, width=100000, sort_keys=False, allow_unicode=False).strip()


def main() -> None:
    chipcfg.use(CHIP)
    from .blocks import geo, routes
    from .cells import devices as dv

    def bum(pts_um, pad: float = 0.5) -> list[float]:
        a = np.asarray([geom.um_to_px(float(p[0]), float(p[1])) for p in pts_um], float)
        lo, hi = a.min(0) - pad, a.max(0) + pad
        return [round(float(v), 1) for v in (lo[0], lo[1], hi[0], hi[1])]

    out: list[str] = []
    w = out.append
    used: set[str] = set()
    cons: list[str] = []

    def inst(id_: str, **kw: Any) -> None:
        if id_.lower() in used:
            raise ValueError(f"duplicate id {id_}")
        used.add(id_.lower())
        w(f"  - {_flow({'id': id_, **{k: v for k, v in kw.items() if v is not None}})}")

    def con(a: str, b: str, src: str, via: str | None = None, net: str | None = None) -> None:
        d: dict[str, Any] = {"from": a, "to": b}
        if via:
            d["via"] = via
        if net:
            d |= {"kind": "electrical", "net": net}
        d["source"] = src
        cons.append(f"  - {_flow(d)}")

    def wire(id_: str, name: str, block: str, pts, src: str) -> None:
        inst(id_, name=f"Guide, {name}", short="Guide", category="wg", block=block, conf="L", schematic=False, bbox_px=bum(pts), source=src)

    w("""# Netlist of the 4 x 4 dilated Benes hybrid MZI-SOA switch of Ding, Wonfor, Cheng, Penty and White, IEEE JSTQE 2018
# (schema pic-netlist/2; reference: pic_layouts/harness/schematic.py). Generated by netlist_gen.py: edit that file, not
# this one.
# Source: the paper text (pp.3-4), the schematics (Figs. 1-2), the layout drawing (Fig. 3(a)) and the photograph
# (Fig. 3(b)). Instance id = GDS instance name; the parts of a stage carry the joined id <stage>_<part>. A stage is one
# Mach-Zehnder switch with its two SOAs: 2 x 2 MMI, two phase-modulator arms, 2 x 2 MMI, one SOA on each output. Light
# path: west facet -> first switch of an input block -> second switch -> (input blocks) east through the shuffle network
# and back west -> first and second switch of an output block -> west facet. Electrical: two round pads per modulator
# arm (one at each end of its electrode, through a lead: a line whose matched termination is omitted, p.3 Sec. III) and one
# L-shaped gold pad per SOA, whose foot is the SOA contact.
# The common (substrate) contact of the modulators and SOAs is not stated and not drawn.
schema: pic-netlist/2""")
    w(f'chip: {{id: {TOP}, name: "InGaAsP/InP 4 x 4 dilated Benes hybrid MZI-SOA switch"}}')
    w("""
categories:
  io: {name: Facet, color: "#90a4ae", desc: "guide ends at the cleaved west facet, coupled with lensed fibres"}
  coupler: {name: 2 x 2 MMI, color: "#4fc3f7", desc: "MMI couplers at both ends of each Mach-Zehnder switch"}
  pm: {name: Phase modulator, color: "#69f0ae", desc: "QCSE phase modulator on each arm, 1000 or 900 um long"}
  soa: {name: SOA, color: "#ffd740", desc: "SOA on each switch output, 230 or 250 um long"}
  crossing: {name: Crossing, color: "#ce93d8", desc: "90 deg guide crossings"}
  pad: {name: Pad, color: "#ffab40", desc: "round modulator pads and L-shaped SOA pads"}
  trace: {name: Lead, color: "#ffcc80", desc: "leads from the round pads to the modulator electrodes"}
  wg: {name: Waveguide, color: "#4dd0e1", desc: "routing guides"}
  mark: {name: Die mark, color: "#b0bec5", desc: "marks on the die"}

blocks:""")
    rs, ds = routes.plan()

    def stage_of(dp: str) -> str | None:
        d = dp.split(".")[0]
        return next((sid for sid in geo.STAGES if d.startswith(sid + "_")), None)

    # a route of a block cell belongs to the stage at one of its ends (the schematic shows it once: inside that stage's
    # view, and as the link between the stages one level up); its layout path joins that stage's gds_path
    route_block = {r.id: ((stage_of(r.a) or stage_of(r.b)) if r.cell.endswith("_wg") else r.cell) for r in rs}
    blocks: list[dict[str, Any]] = []
    for b in geo.BLOCKS:
        dirn = "west to east" if b.startswith("in") else "east to west"
        blocks.append({"id": b, "name": BNAME[b], "short": BSHORT[b], "color": "#4fc3f7",
                       "desc": f"2 x 2 dilated building block: four Mach-Zehnder switches with eight SOAs, light {dirn}; the 45 deg crossing between its two switch columns"
                               + ("; the facets of its inputs" if b.startswith("in") else "; the facets of its outputs"),
                       "source": f"{TEXT_BLK} {TEXT_FOLD} {PHOTO}", "gds_path": [f"/{b}_wg", *[f"/{b}_{k}" for k in geo.LETTERS]]})
        for k in geo.LETTERS:
            sid = f"{b}_{k}"
            st = geo.stage(sid)
            blocks.append({"id": sid, "name": f"{BNAME[b]}, {ROLE[k]}", "parent": b, "short": f"{BSHORT[b]} {k}", "color": "#4fc3f7",
                           "desc": f"2 x 2 MMI, two {int(st.lpm)} um phase-modulator arms, 2 x 2 MMI, two {int(st.soa_len)} um SOAs; four round pads, two L pads"
                                   + "; " + ROUTES_HELD[(b[:2] if b.startswith("in") else b[:3], k in "ab")],
                           "source": f"{TEXT_MZI} {TEXT_PM} {TEXT_SOA} {PHOTO}",
                           "gds_path": [f"/{sid}", *[f"/{r.cell}/{r.id}" for r in rs if route_block[r.id] == sid]]})
    blocks.append({"id": "shuffle", "name": "Shuffle network", "short": "Shuffle", "color": "#ce93d8",
                   "desc": "eight guides from the second switches of the input blocks east, down and back west to the first switches of the output blocks, with eight crossings",
                   "source": f"{TEXT_SHUF} {TEXT_FOLD} {DRAW} topology {PHOTO} positions", "gds_path": ["/shuffle"]})
    blocks.append({"id": "marks", "name": "Die marks", "short": "Marks", "color": "#b0bec5", "desc": "two marks between the blocks, not drawn",
                   "source": PHOTO})
    for bl in blocks:
        w(f"  - {_flow(bl)}")

    w("\ninstances:")
    c = geo.cells()
    m, pm, sp, lp = c["mmi"], c["pm"], c["soa"], c["lpad"]
    hw = float(m["width_um"]) / 2
    we = float(pm["electrode_width_um"]) / 2
    cw = float(sp["contact_width_um"]) / 2
    rpad = float(pm["pad_diameter_um"]) / 2
    bw, bh = float(lp["bar_width_um"]), float(lp["bar_height_um"])
    land = float(pm["lead_land_um"])
    for b in geo.BLOCKS:
        for k in geo.LETTERS:
            sid = f"{b}_{k}"
            st = geo.stage(sid)
            f = st.f
            w(f"  # {sid}")
            port = {"mmi1": {1: (st.m1_out, st.port_y(1)), 2: (st.m1_out, st.port_y(2))},
                    "mmi2": {1: (st.m2_in, st.port_y(1)), 2: (st.m2_in, st.port_y(2)), 3: (st.m2_out, st.port_y(1)), 4: (st.m2_out, st.port_y(2))}}
            inst(f"{sid}_mmi1", name=f"2 x 2 MMI, input of the {ROLE[k]}, {BNAME[b].lower()}", short="MMI 1", category="coupler", block=sid, symbol="mmi",
                 ports=["o1", "o2", "o3", "o4"], conf="I", bbox_px=bum([(st.m1_in, st.yc - hw), (st.m1_out, st.yc + hw)]),
                 source=f"{TEXT_MZI} {PHOTO} on the lane west of the modulator band (blurred into one line); length and width [assumed: not resolved]",
                 desc="o1 / o2 inputs (upper / lower), o3 / o4 outputs to the upper / lower arm")
            for arm, nm in ((1, "upper"), (2, "lower")):
                y = st.arm_y(arm)
                inst(f"{sid}_pm{arm}", name=f"QCSE phase modulator, {nm} arm, {int(st.lpm)} um", short=f"PM {arm}", category="pm", block=sid, symbol="phase",
                     ports={"optical": ["o1", "o2"], "electrical": ["e1", "e2"]}, conf="L", bbox_px=bum([(st.x_in, y - we), (st.x_out, y + we)]),
                     source=f"{TEXT_PM} [paper: p.3 Fig. 1, both arms biased] {PHOTO} modulator band between the two pad columns, {int(st.lpm)} um class from the pad column spacing; arm pitch [estimate: 25-35 um]",
                     desc="o1 input end, o2 output end; e1 / e2 electrode near the input / output end, each led to a round pad")
            inst(f"{sid}_mmi2", name=f"2 x 2 MMI, output of the {ROLE[k]}, {BNAME[b].lower()}", short="MMI 2", category="coupler", block=sid, symbol="mmi",
                 ports=["o1", "o2", "o3", "o4"], conf="I", bbox_px=bum([(st.m2_in, st.yc - hw), (st.m2_out, st.yc + hw)]),
                 source=f"{TEXT_MZI} {PHOTO} on the lane east of the modulator band; length and width [assumed: not resolved]",
                 desc="o1 / o2 from the upper / lower arm, o3 / o4 to the upper / lower SOA")
            for j, nm in ((1, "upper"), (2, "lower")):
                y = st.soa_y[j - 1]
                inst(f"{sid}_soa{j}", name=f"SOA, {nm} output, {int(st.soa_len)} um", short=f"SOA {j}", category="soa", block=sid, symbol="amp",
                     ports={"optical": ["o1", "o2"], "electrical": ["e1"]}, conf="L", bbox_px=bum([(st.soa_in, y - cw), (st.soa_out, y + cw)]),
                     source=f"{TEXT_SOA} [paper: p.3 Sec. III, strong-to-weak transitions on both sides] {PHOTO} gold contact on the guide, dark red transitions on both sides",
                     desc="o1 from the 2 x 2 MMI, o2 onward; e1 contact (the foot of its L pad)")
            fans = (("f1", port["mmi1"][1], (st.x_in, st.arm_y(1)), f"{sid}_mmi1.o3", f"{sid}_pm1.o1", "2 x 2 MMI to the upper arm"),
                    ("f2", port["mmi1"][2], (st.x_in, st.arm_y(2)), f"{sid}_mmi1.o4", f"{sid}_pm2.o1", "2 x 2 MMI to the lower arm"),
                    ("f3", (st.x_out, st.arm_y(1)), port["mmi2"][1], f"{sid}_pm1.o2", f"{sid}_mmi2.o1", "upper arm to the 2 x 2 MMI"),
                    ("f4", (st.x_out, st.arm_y(2)), port["mmi2"][2], f"{sid}_pm2.o2", f"{sid}_mmi2.o2", "lower arm to the 2 x 2 MMI"),
                    ("f5", port["mmi2"][3], (st.soa_in, st.soa_y[0]), f"{sid}_mmi2.o3", f"{sid}_soa1.o1", "2 x 2 MMI to the upper SOA"),
                    ("f6", port["mmi2"][4], (st.soa_in, st.soa_y[1]), f"{sid}_mmi2.o4", f"{sid}_soa2.o1", "2 x 2 MMI to the lower SOA"))
            for fid, p, q, a, z, what in fans:
                src = f"{TEXT_MZI} {PHOTO} one Euler S-bend over the run" + (" between the coupler and the SOA rows" if fid in ("f5", "f6") else "; run [assumed: 100 um]")
                wire(f"{sid}_{fid}", f"{what}, {stage_name(sid)}", sid, [p, q], src)
                con(a, z, src, via=f"{sid}_{fid}")
            west_in = f > 0
            order = {"pp1": 0 if west_in else 2, "pp2": 1 if west_in else 3, "pp3": 2 if west_in else 0, "pp4": 3 if west_in else 1}
            for n, (pn, i) in enumerate(order.items(), start=1):
                x, y = st.pads[i]
                arm = 1 if pn in ("pp1", "pp3") else 2
                end = "e1" if pn in ("pp1", "pp2") else "e2"
                at = "input" if end == "e1" else "output"
                inst(f"{sid}_{pn}", name=f"Round pad, {'upper' if arm == 1 else 'lower'} arm, {at} end", short=f"Pad {n}", category="pad", block=sid, symbol="pad",
                     ports=["e1"], conf="L", bbox_px=bum([(x - rpad, y - rpad), (x + rpad, y + rpad)], 0.0),
                     source=f"{PHOTO} round gold pad, centroid of the half-height mask; diameter {2 * rpad:.0f} um [measured]; one pad at each end of the electrode {TEXT_TL}")
                ex = (st.x_in + f * land) if end == "e1" else (st.x_out - f * land)
                ey = st.arm_y(arm)
                inst(f"{sid}_l{n}", name=f"Lead, round pad {n} to the {'upper' if arm == 1 else 'lower'} electrode", short="Lead", category="trace", block=sid,
                     conf="L", schematic=False, bbox_px=bum([(x, y), (ex, ey)], 1.0),
                     source=f"{PHOTO} brown diagonal lead from the pad to the end of the modulator band; landing 45 um inside the electrode end [measured: 40-55 um, lead centroids extrapolated to the arm]; contact window under the pad [assumed: not resolved under the gold]; a lead at each end of the electrode {TEXT_TL}")
                con(f"{sid}_{pn}.e1", f"{sid}_pm{arm}.{end}", f"{PHOTO} lead from the pad to the electrode end", via=f"{sid}_l{n}", net=f"{sid}/pm{arm}")
            for j, kind in ((1, "up"), (2, "lo")):
                y = st.soa_y[j - 1]
                fl = dv.foot(st.soa_len)
                x0, x1 = st.soa_x - fl / 2, st.soa_x + fl / 2
                bar = [(x0, y + cw), (x0 + bw, y + cw + bh)] if kind == "up" else [(x1 - bw, y - cw - bh), (x1, y - cw)]
                inst(f"{sid}_sp{j}", name=f"L pad of the {'upper' if j == 1 else 'lower'} SOA", short=f"L pad {j}", category="pad", block=sid, symbol="pad",
                     ports=["e1"], conf="L", bbox_px=bum([(x0, y - cw), (x1, y + cw), *bar], 0.0),
                     source=f"{PHOTO} L-shaped gold pad: the foot covers the SOA, the bar {'rises north at the west end' if kind == 'up' else 'falls south at the east end'}; foot {fl:.0f} um long [measured: half-height length of the gold foot, {'203-214' if int(st.soa_len) == 230 else '237-245'} um], centred on the {int(st.soa_len)} um SOA {TEXT_SOA}")
                con(f"{sid}_sp{j}.e1", f"{sid}_soa{j}.e1", f"{PHOTO} the foot of the L pad is the SOA contact; contact strip and window [assumed: not resolved under the gold]", net=f"{sid}/soa{j}")

    w("  # facets, routes and crossings")
    by_dev = {d.id: d for d in ds}
    a_ = float(c["crossing"]["arm_um"])
    stub = float(c["facet"]["stub_um"])
    for fid, b, _sid, k, y in routes.facets():
        n = fid[-2]
        io = "Input" if b.startswith("in") else "Output"
        nm = "upper" if k == 1 else "lower"
        x0 = by_dev[fid].at[0]
        inst(fid, name=f"{io} {n} facet, {nm} guide", short=f"{'In' if io == 'Input' else 'Out'} {n}{fid[-1]}", category="io", block=b, symbol="edge",
             ports=["o1", "o2"], conf="L", bbox_px=bum([(x0, y - 1), (x0 + stub, y + 1)], 1.0),
             source=f"{TEXT_IO} {PHOTO} two guides per {io.lower()} lane reach the west edge ({'12 px apart' if io == 'Input' else 'at the SOA pitch'}); the pair is one of the four counted {io.lower()} ports, both guides used by the dilated block {TEXT_PORTS} {DRAW}; spot-size converters not stated, none drawn",
             desc="o1 at the facet, o2 inward")
    for d in ds:
        if d.kind == "facet":
            continue
        blk = d.cell[:-3] if d.cell.endswith("_wg") else d.cell
        x, y = d.at
        inst(d.id, name=("45 deg crossing between the two switch columns, " + BNAME[blk].lower()) if d.kind == "xdiag" else f"Shuffle crossing {d.id[4:]}",
             short="X", category="crossing", block=blk, symbol="crossing", ports=["o1", "o2", "o3", "o4"], conf="L",
             bbox_px=bum([(x - a_, y - a_), (x + a_, y + a_)], 0.5),
             source=(f"{TEXT_BLK} {PHOTO} two 45 deg diagonals crossing between the columns {DRAW}" if d.kind == "xdiag"
                     else f"{DRAW} crossing of the shuffle topology {PHOTO} crossing dot at the vertical and the horizontal; arm length [assumed: not resolved]"),
             desc="o1 / o3 one guide, o2 / o4 the other")
    for r in rs:
        blk = route_block[r.id]
        src = {"facet": f"{TEXT_IO} {PHOTO} one Euler S-bend from the facet row to the coupler port",
               "sbend": f"{TEXT_BLK} {PHOTO} lane from the SOA of the first switch to the second switch, one Euler S-bend",
               "diag": f"{TEXT_BLK} {PHOTO} lane into or out of the 45 deg crossing, circular corners: from the SOA row 145 um [measured: circular fits of 8 corners, 124-215 um], into the coupler 100 um [assumed: not measurable, next to the other coupler input] {DRAW}",
               "shuffle": f"{TEXT_SHUF} {PHOTO} vertical and level measured, circular corners [measured: about 110 um]; S-bend into the coupler port; topology {DRAW}"}[r.kind]
        a, z = r.a.split(".")[0], r.b.split(".")[0]
        wire(r.id, f"{end_name(a)} to {end_name(z)}", blk, r.C, src)
        con(r.a, r.b, src, via=r.id)

    w("  # die marks")
    for mk, what in (("logo", "reddish square of fine lattice lines between the input and output blocks"),
                     ("glyph", "pale glyph east of the square")):
        x0, y0, x1, y1 = geo.mark_box(mk)
        inst(f"mark_{mk}", name=f"Die mark ({what.split(' ')[0]} {what.split(' ')[1]})", short="Mark", category="mark", block="marks", conf="L", schematic=False,
             bbox_px=[float(x0), float(y0), float(x1), float(y1)], source=PHOTO,
             withheld=f"{what}; the pattern is not legible at 3.4 um/px and the layout drawing does not show it; not drawn")

    w("\nconnections:")
    out.extend(cons)
    w("\nnets:")
    for sid in geo.STAGES:
        for arm in (1, 2):
            w(f"  - {_flow({'name': f'{sid}/pm{arm}', 'source': f'{TEXT_PM} labelled on the input-end round pad; both pads of the arm on the one electrode {PHOTO}'})}")
        for j in (1, 2):
            w(f"  - {_flow({'name': f'{sid}/soa{j}', 'source': f'{TEXT_SOA} labelled on the bar of the L pad'})}")
    w(f"""
stated_counts:
  mzis: {{count: 16, ids: '_mmi1$', source: "{TEXT_BLK} four blocks x four MZIs"}}
  soas: {{count: 32, category: soa, source: "{TEXT_BLK} four blocks x eight SOAs"}}

schematic: {{dx: 110, dy: 56, block_frames: true, title: true, views: true, clear_wires: true}}""")
    (CHIP / "netlist.yaml").write_text("\n".join(out) + "\n")
    print(f"wrote netlist.yaml: {len(used)} instances, {len(cons)} connections")


if __name__ == "__main__":
    main()
