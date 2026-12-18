"""Placement plan of the 16 x 16 ring switch: the lattice of unit cells, the bus guides between them and to the picture
edges, the row ground strips, the ground bus and the dark marks, all in GDS um. Read by blocks/assemble.py and by
netlist_gen.py (picture boxes), so the netlist and the build use one geometry.

Lattice: the pad centres measured on the picture (config/placement.yaml, raw px) go through the chip Frame (scale and
the 0.09 deg rotation); the unit-cell origin (crossing centre) is the pad centre minus the pad offset measured on the
close-up (cells.yaml pad.centre). The lattice is axis-aligned with the measured column and row pitches, snapped to
1 nm. Row i = 0..15 (cross output C(i+1)), column j = 0..15 (input I(j+1)).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache

from pic_layouts.harness import chipcfg

from ..cells.common import params

N = 16


def g(v: float) -> float:
    return round(float(v), 3)


@dataclass
class Guide:
    id: str
    xy: tuple[float, float]        # o2 end for vertical guides (south end), o1 end for horizontal ones (west end)
    length: float
    vertical: bool
    a: str | None                  # netlist end at o1 ("inst.port") or None (picture edge)
    b: str | None                  # netlist end at o2


@dataclass
class Plan:
    origin: tuple[float, float]    # crossing centre of row 0, column 0
    px: float                      # column pitch, um
    py: float                      # row pitch, um
    guides: list[Guide] = field(default_factory=list)
    strips: list[dict] = field(default_factory=list)
    bus: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    marks: list[tuple[float, float, float, float]] = field(default_factory=list)
    die: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)

    def cell(self, i: int, j: int) -> tuple[float, float]:
        return g(self.origin[0] + j * self.px), g(self.origin[1] - i * self.py)


def uid(i: int, j: int) -> str:
    return f"u{i + 1:02d}_{j + 1:02d}"


def _edge_y(fr, x_um: float, y_px: float) -> float:
    """y um of the point at x_um that lies on the raw picture row y_px (the frame is rotated slightly)."""
    y = fr.px_to_um(fr.um_to_px(x_um, 0.0)[0], y_px)[1]
    for _ in range(3):
        y -= (fr.um_to_px(x_um, y)[1] - y_px) * -fr.s
    return g(y)


def _edge_x(fr, y_um: float, x_px: float) -> float:
    x = fr.px_to_um(x_px, fr.um_to_px(0.0, y_um)[1])[0]
    for _ in range(3):
        x -= (fr.um_to_px(x, y_um)[0] - x_px) * fr.s
    return g(x)


@cache
def plan() -> Plan:
    cfg = chipcfg.active()
    fr = cfg.frame
    pl = cfg.load("placement.yaml")
    lat, ed, gr, mk = pl["lattice"], pl["edges"], pl["ground"], pl["marks"]
    s = fr.s
    pcx, pcy = fr.px_to_um(float(lat["x0"]), float(lat["y0"]))
    pad_c = [float(v) for v in params("pad")["centre"]]
    p = Plan(origin=(g(pcx - pad_c[0]), g(pcy - pad_c[1])), px=g(float(lat["dx_col"]) * s), py=g(float(lat["dy_row"]) * s))
    a = float(params("crossing")["arm"])
    bp = float(params("ring")["bus_port"])

    # column guides: from the crossing above (or the top edge) to the ring of this cell
    for j in range(N):
        for i in range(N):
            x, y = p.cell(i, j)
            y_lo = g(y + bp)
            if i == 0:
                y_hi = _edge_y(fr, x, float(ed["top_y"]))
                top = f"in{j + 1:02d}.o1"
            else:
                y_hi = g(p.cell(i - 1, j)[1] - a)
                top = f"{uid(i - 1, j)}_xing.o4"
            p.guides.append(Guide(f"wv_{i + 1:02d}_{j + 1:02d}", (x, y_lo), g(y_hi - y_lo), True, top, f"{uid(i, j)}_ring.o1"))
        x, y = p.cell(N - 1, j)
        y_bot = _edge_y(fr, x, float(ed["bottom_y"]))
        p.guides.append(Guide(f"wb_{j + 1:02d}", (x, y_bot), g(y - a - y_bot), True, f"{uid(N - 1, j)}_xing.o4", f"bar{j + 1:02d}.o1"))
    # row guides: from the ring of this cell to the crossing east of it (or the right edge); west stubs
    for i in range(N):
        x, y = p.cell(i, 0)
        x_left = _edge_x(fr, y, float(ed["left_x"]))
        p.guides.append(Guide(f"wr_{i + 1:02d}", (x_left, y), g(x - a - x_left), False, None, f"{uid(i, 0)}_xing.o1"))
        for j in range(N):
            x, y = p.cell(i, j)
            x_lo = g(x + bp)
            if j == N - 1:
                x_hi = _edge_x(fr, y, float(ed["right_x"]))
                east = f"cr{i + 1:02d}.o1"
            else:
                x_hi = g(p.cell(i, j + 1)[0] - a)
                east = f"{uid(i, j + 1)}_xing.o1"
            p.guides.append(Guide(f"wh_{i + 1:02d}_{j + 1:02d}", (x_lo, y), g(x_hi - x_lo), False, f"{uid(i, j)}_ring.o4", east))

    # row ground strips, the ground bus and its joints, the marks
    sy0, sy1 = (float(v) for v in params("strip")["y"])
    tap_x = sum(float(v) for v in params("ground_tap")["x"]) / 2
    top_um = _edge_y(fr, p.cell(0, N // 2)[0], float(ed["top_y"]))
    bx0 = _edge_x(fr, p.cell(N // 2, 0)[1], float(gr["bus_x"][0]))
    bx1 = _edge_x(fr, p.cell(N // 2, 0)[1], float(gr["bus_x"][1]))
    bot_um = _edge_y(fr, (bx0 + bx1) / 2, float(ed["bottom_y"]))
    p.bus = (bx0, bot_um, bx1, _edge_y(fr, (bx0 + bx1) / 2, float(ed["top_y"])))
    for i in range(N):
        y0 = g(p.cell(i, 0)[1] + sy0)
        y1 = g(min(p.cell(i, 0)[1] + sy1, top_um))
        xw = _edge_x(fr, (y0 + y1) / 2, float(gr["strip_west_x"]))
        xe = _edge_x(fr, (y0 + y1) / 2, float(gr["strip_east_x"]))
        jx = [_edge_x(fr, (y0 + y1) / 2, float(v)) for v in gr["joint_x"]]
        taps = [g(p.cell(i, j)[0] + tap_x) for j in range(N)]
        p.strips.append({"id": f"strip_{i + 1:02d}", "box": (xw, y0, xe, y1), "joint": (jx[0], g(y0 + 3.0), jx[1], g(y1 - 3.0)),
                         "taps": taps, "cut": y1 < p.cell(i, 0)[1] + sy1})
        cx, cy = fr.px_to_um(float(lat["x0"]) + float(lat["dx_col"]) * N + float(lat["dx_row"]) * i,
                             float(lat["y0"]) + float(lat["dy_col"]) * N + float(lat["dy_row"]) * i + float(mk["dy"]))
        mx0 = _edge_x(fr, cy, float(mk["x"][0]))
        mx1 = _edge_x(fr, cy, float(mk["x"][1]))
        h = float(mk["height"]) * s / 2
        p.marks.append((mx0, g(cy - h), mx1, g(cy + h)))
    x0, y0, x1, y1 = fr.bbox_px_to_um(cfg.die_bbox_px())
    p.die = (g(x0), g(y0), g(x1), g(y1))
    return p
