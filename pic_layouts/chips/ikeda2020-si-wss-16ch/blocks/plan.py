"""Placement plan of the Ikeda et al. 2 x 2 16-ch WSS: every device, waveguide piece, metal strip, withheld part and
fill square in GDS um (shared by build.py and netlist_gen.py, so the netlist and the layout come from one geometry).

Topology [paper: p.2 Sec. 2, Fig. 1 and Fig. 2]: sixteen unit cells, each two C-DCs (one on each bus) and one 2 x 2 MZ
switch, cascaded along the two buses. Light on a bus drops at the cell's Bragg wavelength into the drop guide of
that bus's C-DC (contra-directional: it leaves the drop guide at the end it entered the coupler), runs through a
U-turn into the MZ switch, and returns through the other U-turn either into the same C-DC (bar: back onto its own
bus) or into the other C-DC (cross: onto the other bus); other wavelengths pass on the bus. The cells sit in three
rows of 6, 6 and 4 [measured: Fig. 2]; the buses run as a serpentine: I1 enters the upper bus of row 1, turns at the
right end onto the lower bus of row 2 (outer turn), at the left end onto the upper bus of row 3, and leaves past the
bottom to O1; I2 takes the inner turns (row 1 lower, row 2 upper, row 3 lower) to O2 [measured: Fig. 2, the nested
vertical pairs at both row ends and the two bottom lines]. Each port has a polarizer near the left picture edge; the
fifth polarizer (top) is on the reference waveguide [paper: p.4 reference waveguide with only polarizers on the same
chip] [estimate: which picture guide is the reference].

Cell frame [measured: Fig. 1 p.2]: x from the west end of the C-DC gratings, y = 0 on the switch centre line; buses
at +-bus_dy, drop guides beside them on the inner side, U-turns at both grating ends down to the inner guides at
+-inner_dy, the MZ switch between x mz_port_west_x and mz_port_east_x, heaters on both arms. A cell's centre on Fig. 2
(config/placement.yaml cells) is the middle of its C-DC length.

Electrical [measured: Fig. 1 and Fig. 2]: each heater has two contact pads. One wide M2 strip per switch column runs
from the photograph bottom edge over one pad pair of every switch in that column (the east pads in columns 1-4, the
west pads in columns 5-6) to the top edge (columns 1, 3, 4) or to the row-1 pads (columns 2, 5, 6): those heater ends
share the strip [estimate: the strip and the pads are one metal]. The other end of each heater has its own lead to the
top pad row: drawn as Fig. 2 shows it (a vertical run from the top edge, along the inner guide to the pad; or the red
segment on the inner guide and its rest, followed up a band of leads beside a strip; channels 5 and 11 up an L-shaped
band), withheld (same net) only where the picture does not show it (channel 2's lower arm beyond its segment); the bond
pads lie off the picture. Strips 2 and 1 carry extra metal joined at the top edge (a wide line, a block).
"""

from __future__ import annotations

import functools
from dataclasses import dataclass, field

import numpy as np

from pic_layouts.harness import chipcfg

from ..cells import euler
from ..cells.common import params


@dataclass
class Dev:
    id: str
    kind: str  # cdc | mz | heater | pol | strip
    block: str
    sub: str | None
    xy: tuple[float, float]
    mirror: bool
    variant: tuple
    name: str
    src: str


@dataclass
class Wire:
    id: str
    block: str
    sub: str | None
    pts: np.ndarray  # absolute um, centre line from a to b
    h0: float
    h1: float
    rmin: float
    a: tuple[str, str]
    b: tuple[str, str]
    fwd: bool  # light runs a -> b
    name: str
    src: str
    cell: str


@dataclass
class Held:
    id: str
    name: str
    short: str
    category: str
    block: str
    sub: str | None
    ports: list | dict
    reason: str
    src: str
    desc: str


@dataclass
class Plan:
    devs: dict[str, Dev] = field(default_factory=dict)
    wires: list[Wire] = field(default_factory=list)
    held: list[Held] = field(default_factory=list)
    econn: list[dict] = field(default_factory=list)
    labels: list[tuple[str, str, tuple[float, float]]] = field(default_factory=list)  # (block, name, xy)
    fill: dict[str, list[tuple[float, float]]] = field(default_factory=dict)
    order: list[int] = field(default_factory=list)  # channels in light order along I1's bus
    misc: dict = field(default_factory=dict)

    def add(self, d: Dev) -> None:
        if d.id in self.devs:
            raise ValueError(f"duplicate id {d.id}")
        self.devs[d.id] = d


@functools.lru_cache(maxsize=1)
def raw() -> dict:
    return chipcfg.active().load("placement.yaml")


def g(v: float) -> float:
    """Snap to the 1 nm grid."""
    return round(float(v), 3)


def X(px: float) -> float:
    return g(float(px) * chipcfg.active().um_per_px())


def Y(py: float) -> float:
    return g((chipcfg.active().image_size()[1] - float(py)) * chipcfg.active().um_per_px())


def geom_px(x_um: float) -> float:
    """GDS x (um) -> image px."""
    return float(x_um) / chipcfg.active().um_per_px()


def ch(n: int) -> str:
    return f"ch{n:02d}"


def cell_frame() -> dict:
    ce = params("cell")
    return {k: float(v) for k, v in ce.items()}


def route_pts(corners: list[tuple[float, float]], radii: list[float]) -> tuple[np.ndarray, float, float]:
    """Centre line through the corner polyline (first and last point = ends) with Euler corners; (pts, h0, h1)."""
    C = np.array(corners, float)
    P = euler.smooth(C, radii)
    P[0], P[-1] = C[0], C[-1]
    d0, d1 = C[1] - C[0], C[-1] - C[-2]
    return P, float(np.degrees(np.arctan2(d0[1], d0[0]))), float(np.degrees(np.arctan2(d1[1], d1[0])))


def plan() -> Plan:
    p = Plan()
    pl = raw()
    cf = cell_frame()
    x = params("xsection")
    cd = params("cdc")
    R, Rr = float(x["bend_rmin"]), float(x["route_rmin"])
    L = cf["cdc_length"]
    by, iy = cf["bus_dy"], cf["inner_dy"]
    w1, w2, gap = float(cd["w_bus"]), float(cd["w_drop"]), float(cd["gap"])
    dy = g(by - (w1 / 2 + gap + w2 / 2))  # drop-guide centre offset from the switch centre line
    xo = float(cd["bus_ext"]) + float(cd["taper"])  # bus port beyond the grating end
    f90 = float(euler.points(R, 90.0)[-1][0])  # footprint of a 90 deg Euler corner of the cell
    periods = [int(v) for v in cd["periods_nm"]]
    cols = [float(v) for v in pl["cells"]["col_x"]]
    rows_y = [float(v) for v in pl["cells"]["row_y"]]
    rows = [list(r) for r in pl["cells"]["rows"]]
    cells: dict[int, dict] = {}
    for ri, rr in enumerate(rows):
        for ci, n in enumerate(rr):
            ox, oy = g(X(cols[ci]) - L / 2), Y(rows_y[ri])
            cells[n] = {"row": ri + 1, "col": ci + 1, "ox": ox, "oy": oy, "bu": g(oy + by), "bl": g(oy - by)}
    p.misc.update(f90=f90, dy=dy, cells=cells, rows=rows)

    # ---- unit cells ----------------------------------------------------------------------------------------------
    for n, c in cells.items():
        blk, sub, ox, oy = f"row{c['row']}", ch(n), c["ox"], c["oy"]
        per = periods[n - 1]
        src_cdc = (f"[paper: p.2 Sec. 2, p.3 Table 1, W1 / W2 350 / 450 nm, G 250 nm, Gaussian apodization] "
                   f"[measured: Fig. 5 p.5, period {per} nm for channel {n}] [measured: Fig. 1 length]")
        p.add(Dev(f"{sub}_cdc_u", "cdc", blk, sub, (ox, c["bu"]), False, (per,),
                  f"Upper C-DC, channel {n} (period {per} nm)", src_cdc))
        p.add(Dev(f"{sub}_cdc_l", "cdc", blk, sub, (ox, c["bl"]), True, (per,),
                  f"Lower C-DC, channel {n} (period {per} nm)", src_cdc))
        p.add(Dev(f"{sub}_mz", "mz", blk, sub, (ox, oy), False, (), f"MZ switch, channel {n}",
                  "[paper: p.2 Sec. 2, 2 x 2 MZ switch of DCs designed at the Bragg wavelength] [measured: Fig. 1 p.2]"))
        for k, sy, nm in (("hu", 1, "upper"), ("hl", -1, "lower")):
            p.add(Dev(f"{sub}_{k}", "heater", blk, sub, (ox, g(oy + sy * iy)), False, (),
                      f"Heater, {nm} arm, channel {n}",
                      "[paper: p.3 micro-heaters on all MZ switches; p.6 one of two micro-heaters] [measured: Fig. 1 "
                      "p.2 contact pads at both ends of each arm]"))
        # U-turns: drop-guide end -> inner guide -> MZ port (geometry west to east on the west side)
        mz = (ox + cf["mz_port_west_x"], ox + cf["mz_port_east_x"])
        for side, s in (("u", 1.0), ("l", -1.0)):
            yd, yi = g(oy + s * dy), g(oy + s * iy)
            wpts = [(ox, yd), (ox - f90, yd), (ox - f90, yi), (mz[0], yi)]
            P, h0, h1 = route_pts(wpts, [R, R])
            mzp_w, mzp_e = ("o2", "o3") if s > 0 else ("o1", "o4")
            p.wires.append(Wire(f"{sub}_r_{side}w", blk, sub, P, h0, h1, R, (f"{sub}_cdc_{side}", "o1"),
                                (f"{sub}_mz", mzp_w), True, f"West U-turn, {'upper' if s > 0 else 'lower'} half, "
                                f"channel {n}", "[measured: Fig. 1 p.2 U-turn at the grating's west end]",
                                f"rt_uturn_{side}w"))
            epts = [(mz[1], yi), (ox + L + f90, yi), (ox + L + f90, yd), (ox + L, yd)]
            P, h0, h1 = route_pts(epts, [R, R])
            p.wires.append(Wire(f"{sub}_r_{side}e", blk, sub, P, h0, h1, R, (f"{sub}_mz", mzp_e),
                                (f"{sub}_cdc_{side}", "o4"), True, f"East U-turn, {'upper' if s > 0 else 'lower'} "
                                f"half, channel {n}", "[measured: Fig. 1 p.2 U-turn at the grating's east end]",
                                f"rt_uturn_{side}e"))
    # light runs west on row 2: the in-cell routes carry light the other way there
    for wi in p.wires:
        if wi.block == "row2":
            wi.fwd = False

    # ---- bus links inside a row -----------------------------------------------------------------------------------
    for ri, rr in enumerate(rows):
        for a, b in zip(rr[:-1], rr[1:], strict=True):
            ca, cb = cells[a], cells[b]
            for side, key in (("u", "bu"), ("l", "bl")):
                y = ca[key]
                xa, xb = g(ca["ox"] + L + xo), g(cb["ox"] - xo)
                P = np.array([(xa, y), (xb, y)])
                p.wires.append(Wire(f"{ch(a)}_{ch(b)}_b{side}", f"row{ri + 1}", None, P, 0.0, 0.0, np.inf,
                                    (f"{ch(a)}_cdc_{side}", "o3"), (f"{ch(b)}_cdc_{side}", "o2"), ri != 1,
                                    f"{'Upper' if side == 'u' else 'Lower'} bus, channel {a} to {b}",
                                    "[measured: Fig. 2 bus between two cells of a row]", f"rt_link_{xb - xa:.3f}"))

    # ---- input / output -------------------------------------------------------------------------------------------
    io = pl["io"]
    pp = pl["polarizer"]
    px0 = X(float(pp["west_x"]))
    pxe = g(px0 + X(float(pp["port_x"])) - X(float(pp["west_x"])))
    S_POL = "[paper: p.2 Sec. 2, DC-based polarizer at each input and output port] [measured: Fig. 2 left edge]"
    pol_names = {"ref": "Polarizer, reference waveguide", "i1": "Input polarizer, I1", "i2": "Input polarizer, I2",
                 "o1": "Output polarizer, O1", "o2": "Output polarizer, O2"}
    for k, nm in pol_names.items():
        src = S_POL if k != "ref" else ("[paper: p.4 reference silicon waveguide with only polarizers on the same "
                                        "chip] [estimate: the top polarizer of Fig. 2 is on it]")
        p.add(Dev(f"pol_{k}", "pol", "io", None, (px0, Y(io["pol_y"][k])), False, (), nm, src))
    vx = {k: X(v) for k, v in io["vert_x"].items()}
    first, last = cells[rows[0][0]], cells[rows[2][-1]]
    y_top = Y(float(io["photo_y0"]))

    def io_wire(wid, a, b, corners, fwd, name, src, cell):
        P, h0, h1 = route_pts(corners, [Rr] * (len(corners) - 2))
        p.wires.append(Wire(wid, "io", None, P, h0, h1, Rr, a, b, fwd, name, src, cell))

    yr = Y(io["pol_y"]["ref"])
    P, h0, h1 = route_pts([(pxe, yr), (vx["ref"], yr), (vx["ref"], y_top)], [Rr])
    p.wires.append(Wire("wg_ref", "io", None, P, h0, h1, Rr, ("pol_ref", "o2"), ("ref_rest", "o1"), True,
                        "Reference waveguide, polarizer to the picture top",
                        "[measured: Fig. 2 left vertical bundle, the guide that leaves the picture top]", "rt_wg_ref"))
    for k, key, side in (("i1", "bu", "u"), ("i2", "bl", "l")):
        yp = Y(io["pol_y"][k])
        io_wire(f"wg_{k}", (f"pol_{k}", "o2"), (f"{ch(rows[0][0])}_cdc_{side}", "o2"),
                [(pxe, yp), (vx[k], yp), (vx[k], first[key]), (g(first["ox"] - xo), first[key])], True,
                f"Input route {k.upper()}, polarizer to the row-1 {'upper' if side == 'u' else 'lower'} bus",
                "[measured: Fig. 2 left vertical bundle and row-1 bus]", f"rt_wg_{k}")
    bvx, by_ = {k: X(v) for k, v in io["bottom_vert_x"].items()}, {k: Y(v) for k, v in io["bottom_y"].items()}
    for k, key, side in (("o1", "bu", "u"), ("o2", "bl", "l")):
        yp = Y(io["pol_y"][k])
        io_wire(f"wg_{k}", (f"{ch(rows[2][-1])}_cdc_{side}", "o3"), (f"pol_{k}", "o2"),
                [(g(last["ox"] + L + xo), last[key]), (bvx[k], last[key]), (bvx[k], by_[k]), (vx[k], by_[k]),
                 (vx[k], yp), (pxe, yp)], True,
                f"Output route {k.upper()}, row-3 {'upper' if side == 'u' else 'lower'} bus to the polarizer",
                "[measured: Fig. 2 right end of row 3, bottom line pair and left vertical bundle]", f"rt_wg_{k}")

    # ---- row-to-row turns -----------------------------------------------------------------------------------------
    r1e, r2e = cells[rows[0][-1]], cells[rows[1][-1]]
    r2w, r3w = cells[rows[1][0]], cells[rows[2][0]]
    xr = {k: X(v) for k, v in io["r12_vert_x"].items()}
    xl = {k: X(v) for k, v in io["r23_vert_x"].items()}
    turns = [
        ("t12_o", (r1e, "bu", "u", "o3"), (r2e, "bl", "l", "o3"), xr["outer"], "outer, I1"),
        ("t12_i", (r1e, "bl", "l", "o3"), (r2e, "bu", "u", "o3"), xr["inner"], "inner, I2"),
        ("t23_i", (r2w, "bl", "l", "o2"), (r3w, "bu", "u", "o2"), xl["inner"], "inner, I1"),
        ("t23_o", (r2w, "bu", "u", "o2"), (r3w, "bl", "l", "o2"), xl["outer"], "outer, I2"),
    ]
    for tid, (ca, ka, sa, pa), (cb, kb, sb, pb), xv, nm in turns:
        east = pa == "o3"
        xa = g(ca["ox"] + L + xo) if east else g(ca["ox"] - xo)
        xb = g(cb["ox"] + L + xo) if east else g(cb["ox"] - xo)
        P, h0, h1 = route_pts([(xa, ca[ka]), (xv, ca[ka]), (xv, cb[kb]), (xb, cb[kb])], [Rr, Rr])
        na = [k for k, v in cells.items() if v is ca][0]
        nb = [k for k, v in cells.items() if v is cb][0]
        p.wires.append(Wire(tid, "turns", None, P, h0, h1, Rr, (f"{ch(na)}_cdc_{sa}", pa), (f"{ch(nb)}_cdc_{sb}", pb),
                            True, f"Row {'1 to 2' if east else '2 to 3'} turn, {nm}",
                            f"[measured: Fig. 2 nested vertical pair at the {'right' if east else 'left'} row ends]",
                            f"rt_{tid}"))

    # ---- light order along I1's bus (through path) ----------------------------------------------------------------
    p.order = list(rows[0]) + list(reversed(rows[1])) + list(rows[2])

    # ---- metal: column strips, heater leads, withheld lines and pads ---------------------------------------------
    st, ld = pl["strips"], pl["leads"]
    hp, lc = params("heater"), params("lead")
    pad_x, pad_w, pad_h = [float(v) for v in hp["pad_x"]], float(hp["pad_w"]), float(hp["pad_h"])
    W, Wg, wx, gap = (float(lc[k]) for k in ("width", "on_guide_width", "west_end_x", "through_gap"))
    y0, y1 = Y(float(io["photo_y1"])), y_top  # photograph bottom and top edge
    r1 = cells[rows[0][0]]
    r1_pad_top = g(r1["oy"] + iy + pad_h / 2)  # north edge of the row-1 upper contact pads
    S_PAD = ("[paper: p.3 wire-bonded to a chip carrier, heaters driven by a multi-channel current source] [measured: "
             "Fig. 3 p.3 two rows of bond pads along the top and bottom die edges]")
    PAD_WHY = ("the bond pads are in the two pad rows along the top and bottom die edges (packaged chip, Fig. 3 p.3), "
               "about 800 um outside the Fig. 2 window")
    for k, ((a, b), side, top) in enumerate(zip(st["x"], st["side"], st["top"], strict=True), start=1):
        ys = y1 if top == "photo" else r1_pad_top
        ext = "its top edge" if top == "photo" else "the north edge of the row-1 pads (absent above row 1)"
        p.add(Dev(f"strip_c{k}", "strip", "metal", None, (0.0, 0.0), False, (X(a), y0, X(b), ys),
                  f"Metal strip, switch column {k}",
                  f"[measured: Fig. 2 wide strip over the {side} contact pads of column {k}, edges {a}-{b} px, from "
                  f"the photograph bottom edge to {ext}] [estimate: metal, one with the pads it covers]"))
        p.labels.append(("metal", f"strip_c{k}", (g((X(a) + X(b)) / 2), g((y0 + ys) / 2))))
        net = f"metal/strip_c{k}"
        both = top == "photo"
        p.held.append(Held(f"line_c{k}", f"Line from the column-{k} strip to its pad (not drawn)", f"L{k}", "trace",
                           "metal", None, ["e1", "e2"],
                           "the strip leaves Fig. 2 at its bottom edge toward the bottom pad row of the die (Fig. 3 "
                           "p.3), about 800 um beyond the picture" + ("; it also runs on past the top edge" if both else
                                                                      "") + "; its path there is not on Fig. 2",
                           "[measured: Fig. 2 strip at the photograph bottom edge" + (" and top edge" if both else "")
                           + "]", f"from the column-{k} strip to its pad"))
        p.held.append(Held(f"pad_c{k}", f"Pad of the column-{k} strip (not drawn)", f"P{k}", "pad", "metal", None,
                           {"electrical": ["e1"]}, PAD_WHY, S_PAD, f"bond pad of the column-{k} strip"))
        p.econn.append({"from": f"strip_c{k}.e1", "to": f"line_c{k}.e1", "net": net,
                        "source": "[measured: Fig. 2 strip leaves the photograph at its bottom edge]"})
        p.econn.append({"from": f"line_c{k}.e2", "to": f"pad_c{k}.e1", "net": net,
                        "source": "[paper: p.3 wire bonding to the chip carrier]"})
    # the line above strip 2: from the top edge onto the upper east contact pad of the row-1 column-2 cell
    c2 = cells[rows[0][1]]
    xs, ya = X(float(ld["strip_c2_top"])), g(c2["oy"] + iy)
    p.add(Dev("lead_c2_top", "lead", "metal", None, (0.0, 0.0), False,
              (((g(xs - W / 2), g(ya - W / 2), g(xs + W / 2), y1),), ((xs, ya, W, 270), (xs, y1, W, 90))),
              "Line above the column-2 strip",
              "[measured: Fig. 2 line at x 487.5 px from the photograph top edge to the upper east contact pad of "
              f"channel {rows[0][1]}, which strip 2 covers below row 1; FWHM 8 px] [measured: width, Fig. 1 leads 24 "
              "um]"))
    p.held.append(Held("pad_c2_top", "Top pad of the column-2 strip (not drawn)", "P2T", "pad", "metal", None,
                       {"electrical": ["e1"]}, PAD_WHY, S_PAD, "bond pad of the line above the column-2 strip"))
    p.econn.append({"from": "strip_c2.e1", "to": "lead_c2_top.e1", "net": "metal/strip_c2",
                    "source": "[measured: Fig. 2 the line lands on a contact pad that strip 2 covers]"})
    p.econn.append({"from": "lead_c2_top.e2", "to": "pad_c2_top.e1", "net": "metal/strip_c2",
                    "source": "[measured: Fig. 2 the line leaves the photograph top edge] [paper: p.3 wire bonding]"})
    # metal joined to strips 2 and 1 at the photograph top edge (placement.yaml leads.strip_extras)
    se = ld["strip_extras"]
    sx = {k: (X(a), X(b)) for k, (a, b) in enumerate(st["x"], start=1)}
    _, _, a1, ab = (float(v) for v in se["lead_c2_east"])
    xa_, xb_, yb_ = sx[2][1], X(a1), Y(ab)  # west side on strip 2's east edge
    p.add(Dev("lead_c2_east", "lead", "metal", None, (0.0, 0.0), False,
              (((xa_, yb_, xb_, y1),), ((g((xa_ + xb_) / 2), yb_, 2 * int((xb_ - xa_) * 500) / 1000, 270),
                                         (g((xa_ + xb_) / 2), y1, 2 * int((xb_ - xa_) * 500) / 1000, 90))),
              "Wide line beside the top end of the column-2 strip",
              f"[measured: Fig. 2 band x 502.9-{a1:.1f} px (G 82 against 143) from the photograph top edge "
              f"to y {ab:.0f} px over the row-1 upper inner guide (red x 503-520 px there), abutting strip 2 where "
              "the strip ends at the row-1 pads; 84 um wide, the strip width] [estimate: the column-2 strip's line to "
              "the top pad row, one metal with the strip]"))
    p.held.append(Held("pad_c2_east", "Top pad of the wide column-2 line (not drawn)", "P2E", "pad", "metal", None,
                       {"electrical": ["e1"]}, PAD_WHY, S_PAD, "bond pad of the wide line beside the column-2 strip"))
    p.econn.append({"from": "strip_c2.e1", "to": "lead_c2_east.e1", "net": "metal/strip_c2",
                    "source": "[measured: Fig. 2 the band abuts strip 2 at the strip's top end]"})
    p.econn.append({"from": "lead_c2_east.e2", "to": "pad_c2_east.e1", "net": "metal/strip_c2",
                    "source": "[measured: Fig. 2 the band leaves the photograph top edge] [paper: p.3 wire bonding]"})
    b0, _, b1, bb_ = (float(v) for v in se["lead_c1_west"])
    xa_, xb_, yb_ = X(b0), sx[1][0], Y(bb_)  # east side on strip 1's west edge
    p.add(Dev("lead_c1_west", "lead", "metal", None, (0.0, 0.0), False,
              (((xa_, yb_, xb_, y1),), ((g((xa_ + xb_) / 2), yb_, 2 * int((xb_ - xa_) * 500) / 1000, 270),
                                         (g((xa_ + xb_) / 2), y1, 2 * int((xb_ - xa_) * 500) / 1000, 90))),
              "Metal block beside the top end of the column-1 strip",
              f"[measured: Fig. 2 dark block x {b0:.1f}-{b1:.1f} px, from the photograph top edge to y {bb_:.1f} px "
              "(G 75 against 125), joined to strip 1 without a gap; 32 x 19 px, larger than a fill square (24 px) and "
              "off the fill grid] [estimate: part of the column-1 strip's line past the top edge, one metal with the "
              "strip]"))
    p.econn.append({"from": "strip_c1.e1", "to": "lead_c1_west.e1", "net": "metal/strip_c1",
                    "source": "[measured: Fig. 2 the block joins strip 1 at the photograph top edge]"})
    p.econn.append({"from": "lead_c1_west.e2", "to": "line_c1.e1", "net": "metal/strip_c1",
                    "source": "[measured: Fig. 2 block and strip leave the photograph top edge side by side]"})

    # heater leads: traced vertical runs (placement.yaml leads), inner-guide segments and the rests followed beyond
    # them (leads.rests), the leads of channels 5 and 11 (leads.col5), withheld remainders
    traced = {h: X(float(v)) for h, v in ld.items() if h.startswith("ch")}
    east_seg = {h: X(float(v)) for h, v in ld["east_segments"].items()}
    rests: dict[str, tuple[float, float, str]] = {}
    for grp in ld["rests"]:
        for h, (a, b) in grp["leads"].items():
            rests[h] = (X(float(a)), X(float(b)), " ".join(str(grp["src"]).split()))
    c5 = ld["col5"]
    vert = [(h, xv - W / 2, xv + W / 2, p.devs[h].xy[1]) for h, xv in traced.items()]  # (heater, x0, x1, lowest y)
    vert.append(("strip_c2_top", xs - W / 2, xs + W / 2, ya))
    vert += [(h, xa_, xb_, p.devs[h].xy[1]) for h, (xa_, xb_, _) in rests.items()]
    S_LEAD = "[measured: Fig. 2 lead traced on 6-8x G crops, red dots where it crosses a guide; config/placement.yaml leads]"
    S_SEG = ("[measured: Fig. 1 p.2 red on the west inner guides from cell x 3.5 um to the contact pad; Fig. 2 red on "
             "both west inner guides of every column 1-4 cell, R 63-126 against 24-42 on guides without a lead]")
    S_C5 = ("[measured: Fig. 2 L-shaped band: leg x 871.0-893.1 px above row 1 (four leads, R gaps 876.7, 881.0, 886.7 "
            "px) and x 881.8-893.1 px between rows 1 and 2 (two leads), arm y 49.9-61.0 px (two leads) out to x 980.8 "
            "px, the lower lead alone east of x 951 px, single lines up to the top edge at x 950.9 and 977.7 px; red "
            "on the inner guides from the east contact pads to x 893 px] [estimate: lead order inside the leg and the "
            "arm, by non-crossing; channel 5's lower-arm lead passes its upper contact pad 4 um east of it, a 2 px "
            "channel the picture does not resolve]")
    WITHHELD_REST = {
        "ch02_hl": ("the red segment on the row-1 lower inner guide ends at the lead of channel 8 that crosses it (x 439 "
                    "px); west of that lead the column 1/2 gap at the inner-guide level reads light like the gaps no "
                    "lead crosses (G 119 at x 423 px, against 68-86 in the column 3/4 gap that six leads cross), and no "
                    "line runs up from the segment between the leads of channels 8 and 2 (G 135-137 at x 440-453 px "
                    "above row 1); where the lead leaves the segment is not on Fig. 2"),
    }
    for n, c in cells.items():
        k = c["col"]
        shared = st["side"][k - 1]  # the strip covers this end of both heaters
        for hk, nm in (("hu", "upper"), ("hl", "lower")):
            hid = f"{ch(n)}_{hk}"
            d = p.devs[hid]
            own_port, sh_port = ("e1", "e2") if shared == "east" else ("e2", "e1")
            west = own_port == "e1"
            px_ = g(d.xy[0] + (pad_x[0] if west else pad_x[1]))  # own contact pad centre
            yh = d.xy[1]
            lname = f"{hid}_{'w' if west else 'e'}"
            p.labels.append((d.block, lname, (px_, yh)))
            net = f"{d.block}/{lname}"
            p.econn.append({"from": f"{hid}.{sh_port}", "to": f"strip_c{k}.e1", "net": f"metal/strip_c{k}",
                            "source": f"[measured: Fig. 2 the column-{k} strip covers the {shared} contact pads]"})
            p.econn.append({"from": f"{hid}.{own_port}", "to": f"lead_{hid}.e1", "net": net,
                            "source": "[measured: Fig. 1 p.2 contact pad at this end]"})
            xe = g(c["ox"] + wx) if west else g(c["ox"] + L - wx)  # cell end of the inner-guide part

            def seg_end(x_end: float, hid: str = hid, yh: float = yh,
                        px_: float = px_) -> tuple[float, str | None]:
                """Pull a west inner-guide segment's end east of another heater's lead crossing it."""
                hit = None
                for h, vx0, vx1, ylo in vert:
                    if h != hid and ylo <= yh + Wg / 2 and vx0 < px_ and vx1 + gap > x_end:
                        x_end, hit = g(vx1 + gap), h
                return x_end, hit

            rects: list[tuple[float, float, float, float]] = []
            rest = None
            rest_drawn = None
            if hid in traced:
                xv = traced[hid]
                if west and xv < xe:  # L from outside the cell: 24 um to the cell end, then on the guide
                    rects += [(xv - W / 2, yh - W / 2, xe, yh + W / 2), (xe, yh - Wg / 2, px_, yh + Wg / 2)]
                    ybot, e1 = yh - W / 2, (px_, yh, Wg, 0)
                elif abs(xv - px_) <= pad_w / 2:  # straight onto the pad
                    rects.append((min(xv, px_), yh - W / 2, max(xv, px_), yh + W / 2))
                    ybot, e1 = yh - W / 2, (px_, yh, W, 270)
                    if west:  # the red segment on the west inner guide as well, unless crossing leads fill it
                        xw, _ = seg_end(xe)
                        if xw < px_ - pad_w / 2 - 0.5:
                            rects.append((xw, yh - Wg / 2, px_, yh + Wg / 2))
                else:  # down inside the cell, then along the inner guide to the pad
                    rects.append((min(xv, px_), yh - Wg / 2, max(xv, px_), yh + Wg / 2))
                    ybot, e1 = yh - Wg / 2, (px_, yh, Wg, 0 if xv < px_ else 180)
                rects.append((xv - W / 2, ybot, xv + W / 2, y1))
                ports = (e1, (xv, y1, W, 90))
                name, src = f"Lead of the {nm}-arm heater, channel {n}", S_LEAD
            elif west or hid in east_seg:
                if west:
                    xw, hit = seg_end(xe)
                    rects.append((xw, yh - Wg / 2, px_, yh + Wg / 2))
                    ports = ((px_, yh, Wg, 0), (xw, yh, Wg, 180))
                else:
                    xw, hit = east_seg[hid], None
                    rects.append((px_, yh - Wg / 2, xw, yh + Wg / 2))
                    ports = ((px_, yh, Wg, 180), (xw, yh, Wg, 0))
                name, src = f"Lead of the {nm}-arm heater, channel {n}: segment on the inner guide", S_SEG
                if hid in rests:  # vertical run from the top edge, then along the inner guide onto the segment
                    xa_, xb_, rsrc = rests[hid]
                    if west:
                        hx0, hx1, e1r = xa_, max(xb_, xw + 1.0), (g(xw + 0.5), yh, Wg, 0)
                    else:
                        hx0, hx1, e1r = min(xa_, xw - 1.0), xb_, (g(xw - 0.5), yh, Wg, 180)
                    rest_drawn = ((hx0, yh - Wg / 2, hx1, yh + Wg / 2), (xa_, yh - Wg / 2, xb_, y1)), (
                        e1r, (g((xa_ + xb_) / 2), y1, 2 * int((xb_ - xa_) * 500) / 1000, 90)), rsrc
                elif hid in WITHHELD_REST and hit:
                    rest = WITHHELD_REST[hid]
                else:
                    raise ValueError(f"{hid}: inner-guide segment without a followed or withheld rest")
            elif hid in c5["vert"]:  # channels 5 and 11: from the east contact pad up the leg (and along the arm)
                xa_, xb_ = (X(float(v)) for v in c5["vert"][hid])
                if hid not in c5["by_pad"] and hid not in c5["arm_y"]:  # leaves its pad straight up
                    rects.append((xa_, yh - Wg / 2, xb_, y1))
                    e1 = (g((xa_ + xb_) / 2), yh, 2 * int((xb_ - xa_) * 500) / 1000, 270)
                    xtop = (xa_ + xb_) / 2
                    top_w = xb_ - xa_
                else:  # along the inner guide east to the leg
                    rects.append((px_, yh - Wg / 2, xb_, yh + Wg / 2))
                    e1 = (px_, yh, Wg, 180)
                    if hid in c5["by_pad"]:  # past the upper contact pad of its cell, then the leg slot
                        bx0, bx1 = (X(float(v)) for v in c5["by_pad"][hid])
                        yp = g(c["oy"] + iy + pad_h / 2 + gap)  # 4 um above the upper contact pad
                        rects += [(bx0, yh - Wg / 2, bx1, yp), (xa_, yp, xb_, y1)]
                        xtop, top_w = (xa_ + xb_) / 2, xb_ - xa_
                    else:  # up to the arm, along it east, up the exit to the top edge
                        ay0, ay1 = (Y(float(v)) for v in c5["arm_y"][hid])  # px top / bottom -> GDS high / low
                        xt = X(float(c5["exit_x"][hid]))
                        rects += [(xa_, yh - Wg / 2, xb_, ay0), (xa_, ay1, xt + W / 2, ay0),
                                  (xt - W / 2, ay1, xt + W / 2, y1)]
                        xtop, top_w = xt, W
                ports = (e1, (g(xtop), y1, 2 * int(top_w * 500) / 1000, 90))
                name, src = f"Lead of the {nm}-arm heater, channel {n}", S_C5
            else:
                raise ValueError(f"{hid}: no lead defined")
            if rects:
                rr = tuple((g(a), g(b), g(c_), g(d_)) for a, b, c_, d_ in rects)
                pp = tuple((g(x), g(y), round(w, 3), o) for x, y, w, o in ports)
                p.add(Dev(f"lead_{hid}", "lead", d.block, d.sub, (0.0, 0.0), False, (rr, pp), name,
                          src + " [measured: width, Fig. 1 leads 24 um; on a guide, the 11 um guide band]"))
            end = f"lead_{hid}.e2"
            if rest_drawn is not None:
                rrect, rport, rsrc = rest_drawn
                rr = tuple((g(a), g(b), g(c_), g(d_)) for a, b, c_, d_ in rrect)
                pp = tuple((g(x), g(y), round(w, 3), o) for x, y, w, o in rport)
                p.add(Dev(f"lead_{hid}_rest", "lead", d.block, d.sub, (0.0, 0.0), False, (rr, pp),
                          f"Rest of the lead of the {nm}-arm heater, channel {n}",
                          rsrc + " [on a guide, the 11 um guide band]"))
                p.econn.append({"from": end, "to": f"lead_{hid}_rest.e1", "net": net,
                                "source": "[measured: Fig. 2 the lead runs on along the inner guide onto the segment]"})
                end = f"lead_{hid}_rest.e2"
            if rest is not None:
                p.held.append(Held(f"lead_{hid}_rest", f"Rest of the lead of the {nm}-arm heater, channel {n} "
                                   "(not drawn)", "L", "trace", d.block, d.sub, ["e1", "e2"], rest,
                                   "[paper: p.3 each heater driven by the multi-channel current source]",
                                   "from the end of the drawn segment to the bond pad"))
                p.econn.append({"from": end, "to": f"lead_{hid}_rest.e1", "net": net, "source": S_SEG})
                end = f"lead_{hid}_rest.e2"
            p.held.append(Held(f"pad_{hid}", f"Bond pad of the {nm}-arm heater, channel {n} (not drawn)", "P", "pad",
                               d.block, d.sub, {"electrical": ["e1"]}, PAD_WHY, S_PAD, "bond pad of this heater end"))
            p.econn.append({"from": end, "to": f"pad_{hid}.e1", "net": net,
                            "source": ("[measured: Fig. 2 the lead leaves the photograph top edge] "
                                       if (hid in traced or hid in rests or hid in c5["vert"]) else "")
                            + "[paper: p.3 wire bonding to the chip carrier]"})

    # ---- withheld optical parts -------------------------------------------------------------------------------------
    for k in ("ref", "i1", "i2", "o1", "o2"):
        p.held.append(Held(f"ssc_{k}", f"Edge coupler and facet guide, {'reference' if k == 'ref' else k.upper()} "
                           "(not drawn)", "SSC", "ssc", "io", None, ["o1"],
                           "the chip edge and the inverse-taper couplers lie left of the photograph; taper length and "
                           "tip are not stated",
                           "[paper: p.3 inverse-taper SSCs at the chip edge, butt-coupled to a high-NA fiber array]",
                           "inverse-taper spot-size converter at the chip edge and the guide to the picture edge"))
    p.held.append(Held("ref_rest", "Reference waveguide past the picture top (not drawn)", "REF", "wg", "io", None,
                       ["o1"], "the reference guide leaves Fig. 2 at its top edge; its other polarizer and coupler "
                       "are not on the picture",
                       "[paper: p.4 reference waveguide with polarizers on the same chip] [measured: Fig. 2 top edge]",
                       "rest of the reference waveguide with its second polarizer and edge coupler"))

    # ---- dummy fill: one class on a staggered grid (config/fill.yaml, generated by measure.py) ----------------
    fy = chipcfg.active().load("fill.yaml")
    gr = fy["grid"]

    def node(k: int, j: int) -> tuple[float, float]:
        return (X(gr["x0"] + k * gr["pitch_x"]),
                Y((gr["y0_odd"] if k % 2 else gr["y0_even"]) + j * gr["pitch_y"]))

    p.fill = {"whole": [node(k, j) for k, j in fy["squares"]], "edge": [node(k, j) for k, j in fy["edge_squares"]]}
    p.misc["fill_side"] = g(float(fy["side_px"]) * chipcfg.active().um_per_px())
    return p
