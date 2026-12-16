"""Placement plan: every instance with its cell, transformation and block, from config/placement.yaml (image px) and
config/cells.yaml (um). Read by blocks/assemble.py (GDS) and netlist_gen.py (netlist), so both use the same geometry.

The chip is mirror symmetric about y = axis_y of the picture. Everything is planned in the upper half; a mirrored twin is
the same cell placed with the mirror `flip()`. Suffix _u = upper half, _l = lower half (as on the picture).

Block copies (one cell, two instances): mzdi -> mzdi_u, mzdi_l (delay interferometer with its 2 x 4 hybrid); pdbank -> pd_u,
pd_l (photodiodes, their guides, pads, bias leads and capacitor plates). Netlist id of a leaf in them: <instance>_<leaf>.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import gdsfactory as gf
import klayout.db as kdb
import numpy as np

from pic_layouts.harness import chipcfg, geom

from ..cells import devices, wg
from ..cells.common import params

Pt = tuple[float, float]
BLOCK_COPIES = {"mzdi": ("mzdi_u", "mzdi_l"), "pdbank": ("pd_u", "pd_l")}
DBU = 0.001


@dataclass
class Item:
    id: str                       # leaf instance name
    block: str                    # block cell
    cell: gf.Component
    trans: kdb.Trans = field(default_factory=kdb.Trans)
    kind: str = "dev"             # dev | wire | lead
    req: list[float] = field(default_factory=list)
    used: list[float] = field(default_factory=list)
    rmin: float = math.inf
    length: float = 0.0

    def port(self, name: str) -> tuple[Pt, float]:
        p = self.cell.ports[name]
        return t_pt(self.trans, p.center), t_ori(self.trans, p.orientation)

    @property
    def bbox(self) -> tuple[float, float, float, float]:
        b = self.cell.dbbox()
        a, c = t_pt(self.trans, (b.left, b.bottom)), t_pt(self.trans, (b.right, b.top))
        return min(a[0], c[0]), min(a[1], c[1]), max(a[0], c[0]), max(a[1], c[1])


def t_pt(t: kdb.Trans, xy) -> Pt:
    q = t.to_dtype(DBU) * kdb.DPoint(float(xy[0]), float(xy[1]))
    return q.x, q.y


def t_ori(t: kdb.Trans, ori: float) -> float:
    return ((-ori if t.is_mirror() else ori) + 90.0 * t.angle) % 360


def snap(v: float) -> float:
    return round(v, 3)


def U(x: float, y: float) -> Pt:
    """Anchor of config/placement.yaml (pixel index) -> um, on the 1 nm grid."""
    o = float(chipcfg.active().load("placement.yaml")["pixel_offset"])
    q = geom.px_to_um(x + o, y + o)
    return snap(q[0]), snap(q[1])


def at(xy: Pt, rot: int = 0, mirror: bool = False) -> kdb.Trans:
    return kdb.Trans(rot, mirror, round(xy[0] / DBU), round(xy[1] / DBU))


class Plan:
    def __init__(self) -> None:
        self.cfg = chipcfg.active().load("placement.yaml")
        self.items: dict[str, dict[str, Item]] = {}
        self.labels: dict[str, list[tuple[str, Pt, str]]] = {}
        self.s = geom.len_px_to_um(1.0)
        self.y0 = U(0, float(self.cfg["axis_y"]))[1]
        self.frontend()
        self.controller()
        self.delay()
        self.diodes()
        self.thermo()

    # -- helpers ---------------------------------------------------------------------------------------------------
    def flip(self, t: kdb.Trans | None = None) -> kdb.Trans:
        """Mirror about the layout axis after t."""
        m = kdb.Trans(0, True, 0, round(2 * self.y0 / DBU))
        return m * t if t is not None else m

    def add(self, it: Item) -> Item:
        b = self.items.setdefault(it.block, {})
        if it.id in b:
            raise ValueError(f"duplicate {it.block}/{it.id}")
        b[it.id] = it
        return it

    def dev(self, block: str, iid: str, cell: gf.Component, trans: kdb.Trans) -> Item:
        return self.add(Item(iid, block, cell, trans))

    def pair(self, block: str, iid: str, cell: gf.Component, trans: kdb.Trans) -> Item:
        self.dev(block, iid + "_l", cell, self.flip(trans))
        return self.dev(block, iid + "_u", cell, trans)

    def wire(self, block: str, iid: str, name: str, pieces, a, b, trans: kdb.Trans | None = None) -> Item:
        """pieces: list of (points, rmin, requested radii, used radii); a / b: (port centre, port orientation) at both
        ends."""
        P = wg.join([q[0] for q in pieces])
        rmin = min([q[1] for q in pieces] + [math.inf])
        c = wg.route(f"wg_{name}", P, rmin, h0=(a[1] + 180) % 360, h1=(b[1] + 180) % 360)
        it = Item(iid, block, c, trans or kdb.Trans(), "wire", [r for q in pieces for r in q[2]],
                  [r for q in pieces for r in q[3]], rmin)
        it.length = float(np.hypot(*np.diff(P, axis=0).T).sum())
        return self.add(it)

    @staticmethod
    def corner_piece(pts, radii):
        P, req, used = wg.corners(pts, [1.0, *radii, 1.0], p=0.0)
        keep = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 0.01]  # the two arcs of a U-turn meet within 0.2 nm
        keep[-1] = True
        P = P[keep]
        return P, (min(used) if used else math.inf), req, used

    @staticmethod
    def s_piece(a, b):
        P, r = wg.sbend(a, b)
        return P, r, [], []

    @staticmethod
    def line_piece(a, b):
        return np.array([a, b], float), math.inf, [], []

    # -- front end -------------------------------------------------------------------------------------------------
    def frontend(self) -> None:
        B, a = "frontend", self.cfg["arms"]
        g = U(*self.cfg["grating"])
        R = a["radius_px"] * self.s
        gc = self.dev(B, "gc", devices.grating(), at(g))
        tp = devices.arm_taper(angle=45.0)
        tapers = {k: self.dev(B, f"taper_{k}", tp, at(tuple(snap(v) for v in gc.port(o)[0]), r))
                  for k, o, r in (("nw", "o1", 1), ("ne", "o2", 0), ("se", "o3", 3), ("sw", "o4", 2))}
        comb = self.pair(B, "comb", devices.mmi1x2(angle=225.0), at(U(*a["combiner_end"])))
        self.pair(B, "filter", devices.cleanup(angle=45.0), at(U(*a["combiner_end"])))
        x = self.dev(B, "cross", devices.crossing45(), at(U(a["cross_x"], self.cfg["axis_y"])))
        # north-west arm -> combiner (upper); its mirror is the south-west arm
        s0, s1 = tapers["nw"].port("o2"), comb.port("o3")
        c1, c2 = U(*a["nw_corner"]), U(*a["nw_top"])
        c1 = self.on_diag(s0[0], -1, c1[0])
        c2 = (c2[0], snap(c1[1] + (c2[0] - c1[0])))
        c3 = self.meet(c2, -1, s1[0], 1)
        p = self.corner_piece([s0[0], c1, c2, c3, s1[0]], [R, R, R])
        w = self.wire(B, "arm_nw", "arm_w", [p], s0, s1)
        self.add(Item("arm_sw", B, w.cell, self.flip(), "wire", w.req, w.used, w.rmin, w.length))
        self.line_a = (c2, c3)
        # north-east arm -> crossing; its mirror is the south-east arm
        s0, s1 = tapers["ne"].port("o2"), x.port("o2")
        c1 = self.meet(s0[0], 1, s1[0], -1)
        w = self.wire(B, "arm_ne", "arm_e", [self.corner_piece([s0[0], c1, s1[0]], [R])], s0, s1)
        self.add(Item("arm_se", B, w.cell, self.flip(), "wire", w.req, w.used, w.rmin, w.length))
        # crossing -> upper combiner (south-east arm); mirror: north-east arm -> lower combiner
        s0, s1 = x.port("o3"), comb.port("o2")
        tx = a["ne_turn_x"]
        c1 = self.on_diag(s0[0], 1, U(tx, 0)[0])
        c2 = self.meet(c1, -1, s1[0], 1)
        w = self.wire(B, "arm_se2", "arm_e2", [self.corner_piece([s0[0], c1, c2, s1[0]], [R, R])], s0, s1)
        self.add(Item("arm_ne2", B, w.cell, self.flip(), "wire", w.req, w.used, w.rmin, w.length))
        self.line_b = (c1, c2)
        h = devices.heater(length=params("heater")["length_short"], angle=315.0)
        for iid, line, key in (("heat_w", self.line_a, "heater_a_tabs"), ("heat_e", self.line_b, "heater_b_tabs")):
            self.pair(B, iid, h, at(self.project(self.cfg[key], line[0], -1)))

    @staticmethod
    def on_diag(p: Pt, slope: int, x: float) -> Pt:
        return snap(x), snap(p[1] + slope * (x - p[0]))

    @staticmethod
    def meet(p: Pt, sp: int, q: Pt, sq: int) -> Pt:
        """Intersection of the lines of slope sp through p and sq through q (slopes +1 / -1)."""
        x = (q[1] - p[1] + sp * p[0] - sq * q[0]) / (sp - sq)
        return snap(x), snap(p[1] + sp * (x - p[0]))

    def project(self, tabs, p: Pt, slope: int) -> Pt:
        """Midpoint of two tab centres (px) projected on the diagonal of the given slope through p (um)."""
        m = U((tabs[0][0] + tabs[1][0]) / 2, (tabs[0][1] + tabs[1][1]) / 2)
        return self.meet(p, slope, m, -slope)

    # -- polarization controller -----------------------------------------------------------------------------------
    def controller(self) -> None:
        B, c = "polctl", self.cfg["controller"]
        a = self.cfg["arms"]
        mm = devices.mmi2x2()
        L = params("mmi2x2")["length"]
        mmis = []
        for k, x in enumerate(c["mmi_x"]):
            xc = U(x, 0)[0]
            mmis.append(self.dev(B, f"mmi{k + 1}", mm, at((snap(xc - L / 2), self.y0))))
        filt = self.items["frontend"]["filter_u"]
        # sharp corner after the filter: a cell of its own (its radius is an exception of the bend check)
        s0, s1 = filt.port("o2"), mmis[0].port("o1")
        ck = U(*a["filter_corner"])
        c1 = self.on_diag(s0[0], 1, ck[0])
        e = snap(2 * a["filter_radius_px"] * self.s)
        ce = ((snap(c1[0] + e), snap(c1[1] - e)), 135.0)
        p = self.corner_piece([s0[0], c1, ce[0]], [a["filter_radius_px"] * self.s])
        w = self.wire("frontend", "corner_u", "corner", [p], s0, ce)
        self.add(Item("corner_l", "frontend", w.cell, self.flip(), "wire", w.req, w.used, w.rmin, w.length))
        s0 = w.port("o2")
        c2 = (snap(c1[0] + (c1[1] - s1[0][1])), s1[0][1])
        p = self.corner_piece([s0[0], c2, s1[0]], [a["radius_px"] * self.s])
        w = self.wire(B, "ps1_u", "ps1", [p], s0, s1)
        self.add(Item("ps1_l", B, w.cell, self.flip(), "wire", w.req, w.used, w.rmin, w.length))
        h = devices.heater(length=params("heater")["length_short"], angle=315.0)
        self.pair(B, "heat1", h, at(self.project(self.cfg["ps1_tabs"], c1, -1)))
        # the three lenses: one arm cell, repeated at the coupler pitch and mirrored
        s0, s1 = mmis[0].port("o3"), mmis[1].port("o1")
        ya = snap(self.y0 + c["arm_dy"] * self.s)
        lo, sb = c["lead_out"] * self.s, c["sbend"] * self.s
        x0, x1 = s0[0][0], s1[0][0]
        q = [(x0, s0[0][1]), (x0 + lo, s0[0][1]), (x0 + lo + sb, ya), (x1 - lo - sb, ya), (x1 - lo, s1[0][1]),
             (x1, s1[0][1])]
        q = [(snap(u), snap(v)) for u, v in q]
        pcs = [self.line_piece(q[0], q[1]), self.s_piece(q[1], q[2]), self.line_piece(q[2], q[3]),
               self.s_piece(q[3], q[4]), self.line_piece(q[4], q[5])]
        h = devices.heater(length=params("heater")["length_short"], angle=0.0)
        cell = None
        for k in range(3):
            d = snap(mmis[k].port("o3")[0][0] - x0)
            if abs(mmis[k + 1].port("o1")[0][0] - x1 - d) > 1e-6:
                raise ValueError("controller couplers are not on one pitch")
            t = at((d, 0.0))
            if cell is None:
                w = cell = self.wire(B, f"ps{k + 2}_u", "ps_arm", pcs, s0, s1, t)
            else:
                self.add(Item(f"ps{k + 2}_u", B, cell.cell, t, "wire", [], [], cell.rmin, cell.length))
            self.add(Item(f"ps{k + 2}_l", B, cell.cell, self.flip(t), "wire", [], [], cell.rmin, cell.length))
            self.pair(B, f"heat{k + 2}", h, at((U(c["heater_x"][k], 0)[0], ya)))
        self.mmi4 = mmis[3]

    # -- delay interferometer (upper half) -------------------------------------------------------------------------
    def delay(self) -> None:
        B, d = "mzdi", self.cfg["delay"]
        R, Rb = d["radius_px"] * self.s, d["bus_radius_px"] * self.s
        sp = self.dev(B, "split", devices.mmi1x2(angle=90.0), at(U(d["bus_x"], d["splitter_y"][0])))
        pm = params("mmi2x4")
        x1, yh = U(d["hybrid_x"][1], d["hybrid_y"])
        hy = self.dev(B, "hybrid", devices.mmi2x4(), at((snap(x1 + pm["taper_length"]), yh)))
        self.hybrid = hy
        s0, s1 = self.mmi4.port("o3"), sp.port("o1")
        self.wire(B, "bus", "mzdi_bus", [self.corner_piece([s0[0], (s1[0][0], s0[0][1]), s1[0]], [Rb])], s0, s1)
        s0, s1 = sp.port("o3"), hy.port("o3")
        sh = self.wire(B, "short", "mzdi_short",
                       [self.corner_piece([s0[0], (s0[0][0], s1[0][1]), s1[0]], [Rb])], s0, s1)
        s0, s1 = sp.port("o2"), hy.port("o4")
        y = {k: U(0, d[k])[1] for k in ("row1", "row2", "row3", "row4")}
        X = {k: U(d[k], 0)[0] for k in ("uturn_w_x", "uturn_e_x", "west_x", "uturn_n_x")}
        r12, r23 = abs(y["row1"] - y["row2"]) / 2, abs(y["row2"] - y["row3"]) / 2
        r4 = abs(s1[0][1] - y["row4"]) / 2
        e = 1e-4  # um: keeps the two quarter arcs of a U-turn just short of meeting
        pts = [s0[0], (s0[0][0], y["row1"]), (X["uturn_w_x"] - r12, y["row1"]), (X["uturn_w_x"] - r12, y["row2"]),
               (X["uturn_e_x"] + r23, y["row2"]), (X["uturn_e_x"] + r23, y["row3"]), (X["west_x"], y["row3"]),
               (X["west_x"], y["row4"]), (X["uturn_n_x"] + r4, y["row4"]), (X["uturn_n_x"] + r4, s1[0][1]), s1[0]]
        rad = [R, r12 - e, r12 - e, r23 - e, r23 - e, R, R, r4 - e, r4 - e]
        lg = self.wire(B, "long", "mzdi_long", [self.corner_piece(pts, rad)], s0, s1)
        self.delta = lg.length - sh.length
        self.dev(B, "heat", devices.heater(length=params("heater")["length_delay"], angle=180.0),
                 at((U(d["heater_mid_x"], 0)[0], y["row1"])))

    # -- photodiode bank (upper half) ------------------------------------------------------------------------------
    def diodes(self) -> None:
        B, d = "pdbank", self.cfg["diodes"]
        kinds = {"pd1": "strip", "pd2": "edge", "pd3": "strip", "pd4": "edge"}
        for k, port in (("pd1", "o5"), ("pd3", "o6"), ("pd4", "o7"), ("pd2", "o8")):
            pd = self.dev(B, k, devices.photodiode(kind=kinds[k]), at(U(*d[k])))
            s0, s1 = self.hybrid.port(port), pd.port("o1")
            xa, xb = (U(v, 0)[0] for v in d["fan_x"])
            ya, yb = s0[0][1], s1[0][1]
            pcs = [self.line_piece(s0[0], (xa, ya)), self.s_piece((xa, ya), (xb, yb)), self.line_piece((xb, yb), s1[0])]
            self.wire(B, f"g_{k}", f"g_{k}", pcs, s0, s1)
        c = self.cfg["bias_pads"]
        for k, x in enumerate(c["x"]):
            self.dev(B, f"pad{k + 1}", devices.pad(kind="m2m1" if k in (0, 7) else "m2"), at(U(x, c["y"])))
        q = self.cfg["capacitor"]
        yb = U(0, c["y"])[1] + params("pad")["height"] / 2
        # upper plate (second metal): one piece with a tab to each of the pads 2, 4, 5, 7
        x0, y0, x1, y1 = q["upper"]
        polys, ports = [self.box(x0, y0, x1, y1)], []
        for k, (tx0, tx1) in enumerate(q["upper_tabs"]):
            (a0, a1), (b0, _) = U(tx0, y1), U(tx1, y1)
            polys.append([(a0, yb), (b0, yb), (b0, a1), (a0, a1)])
            ports.append((f"e{k + 1}", (snap((a0 + b0) / 2), snap(yb)), 270, b0 - a0, "M2"))
        self.dev(B, "cap_top", devices.boxes("cap_top", {"M2": polys}, ports), kdb.Trans())
        # two lower plates (first metal): e1 at the neck of pad 1 / 8, e2 and e3 where the bias leads leave the tabs
        ytop = snap(yb + params("pad")["m1_grow"])
        tabs, yt = q["lower_tabs"], q["lower_tabs_y"]
        for side, neck, tt in (("west", q["necks"][0], tabs[:2]), ("east", q["necks"][1], tabs[2:])):
            x0, y0, x1, y1 = q[f"lower_{side}"]
            (n0, n1), (m0, _) = U(neck[0], y1 - 1), U(neck[1], 0)
            polys = [self.box(x0, y0, x1, y1), [(n0, ytop), (m0, ytop), (m0, n1), (n0, n1)]]
            ports = [("e1", (snap((n0 + m0) / 2), ytop), 270, m0 - n0, "M1")]
            for k, (a, b) in enumerate(tt):
                polys.append(self.box(a, y1 - 1, b, yt))
                (a0, a1), (b0, _) = U(a, yt), U(b, yt)
                ports.append((f"e{k + 2}", (snap((a0 + b0) / 2), a1), 270, b0 - a0, "M1"))
            self.dev(B, f"cap_{side}", devices.boxes(f"cap_{side}", {"M1": polys}, ports), kdb.Trans())
        # lowest plate, on the heater-metal mask of the published layout plot; no contact visible
        x0, y0, x1, y1 = q["heater_metal"]
        low = [self.box(x0, y0, x1, y1)] + [self.box(a, y1 - 1, b, yt) for a, b in q["heater_metal_tabs"]]
        self.dev(B, "cap_plate", devices.boxes("cap_plate", {"CAP_BOT": low}, []), kdb.Trans())
        ends = {"bias_pd1": ("cap_west.e2", "pd1.e1"), "sig_a": ("pad3.e1", "pd1.e2"), "bias_pd3": ("cap_west.e3", "pd3.e1"),
                "bias_pd2": ("cap_east.e2", "pd2.e1"), "sig_b": ("pad6.e1", "pd3.e2"), "bias_pd4": ("cap_east.e3", "pd4.e1")}
        for iid, s in self.cfg["diode_leads"].items():
            shapes = {lay: [self.box(*b) for b in s[k]] for k, lay in (("m2", "M2"), ("m1", "M1"), ("via", "VIA1"))
                      if k in s}
            it = self.dev(B, iid, devices.boxes(f"lead_{iid}", shapes, []), kdb.Trans())
            it.kind = "lead"
        self.diode_ends = ends
        lab = self.labels.setdefault(B, [])
        for net, iid in (("bias_west", "pad1"), ("ground", "pad2"), ("signal_outer", "pad3"), ("signal_inner", "pad6"),
                         ("bias_east", "pad8")):
            lab.append((net, self.items[B][iid].port("e1")[0], "M2"))

    @staticmethod
    def box(x0: float, y0: float, x1: float, y1: float) -> list[Pt]:
        (a, b), (c, d) = U(x0, y1), U(x1, y0)
        return [(a, b), (c, b), (c, d), (a, d)]

    # -- thermo-optic pads, leads and the common net (both halves) --------------------------------------------------
    HEAT = {"h_a": ("frontend", "heat_w", "e1", "e2"), "h_b": ("frontend", "heat_e", "e2", "e1"),
            "ps1": ("polctl", "heat1", "e1", "e2"), "dly": ("mzdi", "heat", "e2", "e1"),
            "ps2": ("polctl", "heat2", "e2", "e1"), "ps3": ("polctl", "heat3", "e2", "e1"),
            "ps4": ("polctl", "heat4", "e2", "e1")}  # lead -> heater block, leaf, lead-side port, common-side port

    # net names (NET_LABEL and netlist), completed by _upper / _lower
    HEAT_NET = {"h_a": "west_arm_heater", "h_b": "crossing_arm_heater", "ps1": "controller_heater_1", "dly": "delay_heater",
                "ps2": "controller_heater_2", "ps3": "controller_heater_3", "ps4": "controller_heater_4"}
    COMMON_NET = "heater_return"

    def heater_item(self, key: str, half: str) -> tuple[Item, str]:
        """Heater of a lead in one half (upper item geometry) and its netlist id."""
        blk, leaf, _, _ = self.HEAT[key]
        if blk == "mzdi":
            return self.items[blk][leaf], f"mzdi_{half}_{leaf}"
        return self.items[blk][f"{leaf}_u"], f"{leaf}_{half}"

    def thermo(self) -> None:
        B, t = "thermo", self.cfg["thermo_pads"]
        w = self.cfg["thermo_leads"]["width"] * self.s
        for k, x in enumerate(t["x"]):
            self.pair(B, f"tpad{k + 1}", devices.pad(kind="m2m1"), at(U(x, t["y"])))
        for key, pts in self.cfg["thermo_leads"].items():
            if key == "width":
                continue
            h, _ = self.heater_item(key, "u")
            end = h.port(self.HEAT[key][2])[0]
            line = [U(*p) for p in pts]
            d = math.hypot(end[0] - line[-1][0], end[1] - line[-1][1])  # the line runs on 5 um past the tab centre
            line.append(tuple(snap(e + 5.0 * (e - v) / d) for e, v in zip(end, line[-1], strict=True)))
            c = devices.boxes(f"lead_{key}", {"M2": [devices.line(line, w)]}, [])
            u = self.pair(B, f"lead_{key}", c, kdb.Trans())
            u.kind = self.items[B][f"lead_{key}_l"].kind = "lead"
            a, b = line[0], line[1]
            m = (snap(a[0] + 0.6 * (b[0] - a[0])), snap(a[1] + 0.6 * (b[1] - a[1])))
            lab = self.labels.setdefault(B, [])
            lab.append((f"{self.HEAT_NET[key]}_upper", m, "M2"))
            lab.append((f"{self.HEAT_NET[key]}_lower", (m[0], snap(2 * self.y0 - m[1])), "M2"))
        c = self.cfg["common"]
        wc = c["width"] * self.s
        m2, m1, via, ports = [], [], [], []

        def com(key: str) -> Pt:
            return self.heater_item(key, "u")[0].port(self.HEAT[key][3])[0]

        m2.append(self.box(*c["m2_strip"]))
        m2 += [self.box(*b) for b in c["m2_patches"]]
        m1.append(self.box(*c["m1_strip"]))
        via += [self.box(*b) for b in c["strip_vias"]]
        xw, yr = U(c["west_x"], c["row_y"])
        xv, yv = U(c["vert_x"], c["m2_strip"][3] - 2)
        pa, pb, p1, p2 = com("h_a"), com("h_b"), com("ps1"), com("ps2")
        m2.append(devices.line([pa, pb], wc))
        yd = pa[1] + (xw - pa[0]) / (pb[0] - pa[0]) * (pb[1] - pa[1])
        m2.append(devices.line([(xw, yd), (xw, yr), (p1[0], yr), (xv, p2[1]), (xv, yv)], wc))
        for x, key in zip(c["drops_x"], ("ps3", "ps4"), strict=True):
            xd, yt = U(x, c["drop_y0"])
            m2.append(devices.line([(xd, yt), (xd, com(key)[1])], wc))
            via.append([(xd - 5, yt - 27), (xd + 5, yt - 27), (xd + 5, yt - 5), (xd - 5, yt - 5)])

        def mir(polys):
            return [[(x, 2 * self.y0 - y) for x, y in q] for q in polys]

        (b0, yp), (b1, _) = U(c["bar_x"][0], t["y"]), U(c["bar_x"][1], 0)
        bar = [(b0, 2 * self.y0 - yp), (b1, 2 * self.y0 - yp), (b1, yp), (b0, yp)]
        n = 0
        self.common_ports: list[tuple[str, str]] = []  # (common port, netlist endpoint)
        for half in ("u", "l"):
            for key in ("h_a", "h_b", "ps1", "ps2", "ps3", "ps4", "dly"):
                n += 1
                x, y = com(key)
                ports.append((f"e{n}", (x, y if half == "u" else snap(2 * self.y0 - y)), 0, params("heater")["tab"], "M2"))
                self.common_ports.append((f"e{n}", f"{self.heater_item(key, half)[1]}.{self.HEAT[key][3]}"))
            n += 1
            px, py = self.items[B][f"tpad8_{half}"].port("e1")[0]
            ports.append((f"e{n}", (px, py), 0, 50.0, "M2"))
            self.common_ports.append((f"e{n}", f"tpad8_{half}.e1"))
        it = self.dev(B, "common", devices.boxes("common_lead", {"M2": m2 + mir(m2) + [bar], "M1": m1 + mir(m1),
                                                                 "VIA1": via + mir(via)}, ports), kdb.Trans())
        it.kind = "lead"
        self.labels[B].append((self.COMMON_NET, (snap((b0 + b1) / 2), self.y0), "M2"))


_PLAN: Plan | None = None


def plan() -> Plan:
    global _PLAN
    if _PLAN is None:
        wg.clear_cache()
        _PLAN = Plan()
    return _PLAN
