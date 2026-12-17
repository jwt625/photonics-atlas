"""Schematic views with clear wires (netlist `schematic: {views: true, clear_wires: true}`): placement, an orthogonal
router with obstacles, and the check `wire_clashes` that works on the views of every chip.

`layout_view` replaces the placement and routing of `schematic._render_view` for one view. Everything sits on one grid
of pitch p (the smallest distance of two parallel wires): box centres, wire slots and wire corners.
- Columns: longest path, optical nodes by their optical links, purely electrical nodes (pads, common leads) right of
  what feeds them; a wire that passes a column gets a place of its own in it. Rows: few crossings, then straight wires.
- Sides: a wire leaves on the right and enters on the left. An electrical wire between neighbours of one column runs
  straight down between them; one that goes back to an earlier column uses the top or bottom sides.
- Router: shortest path with a price on bends and crossings. Boxes, symbols, names and xN labels are blocked; two wires
  may share a grid point only where one runs straight across the other. All wires are routed again with a rising price
  on shared points until none is left (negotiated congestion); if some stay, the columns move apart and it runs again.
- No buses: every wire is its own line. A bank of many parallel lanes (more than about 40 wires in one view) is better
  split into child blocks, or drawn without the setting.
"""

from __future__ import annotations

import heapq
import math
import re
from collections import defaultdict
from typing import Any

from .schematic import (
    _TEXT_RE,
    SECONDARY,
    STROKE_F,
    _columns,
    _dedupe,
    _polylines,
    _pt_seg,
    _shape_attrs,
    _text_w,
    _wire_item,
    symbol_svg,
    text_box,
)

Pt = tuple[float, float]
Box = tuple[float, float, float, float]
PITCH = 5.0  # grid pitch at small fonts; PITCH_F x the main font above that (constant in the fitted pane)
PITCH_F = 0.45
BEND, CROSS = 2.0, 4.0  # router prices in grid steps
FACE = 15.0  # price of a corner one step from another wire on the same line (reads as one dashed line)
ROUNDS = 40  # negotiation rounds
SWAP_MAX = 60  # views with more wires keep the slot order of the placement (time)
DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))  # right, down, left, up
OUT_DIR = {"R": 0, "B": 1, "L": 2, "T": 3}  # direction of a wire that leaves on this side


# ------------------------------------------------------------------------------------------------------------------
# symbols: drawn shapes, and where a wire meets them
_TAG_RE = re.compile(r"<(rect|circle|ellipse|polygon|polyline|line)\b([^>]*)/>")
_ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')


def _shapes(draw: str) -> tuple[list[tuple[Pt, Pt]], list[tuple[float, float, float]]]:
    """(line segments, circles (cx, cy, r)) of the shapes a node item draws (texts left out)."""
    segs: list[tuple[Pt, Pt]] = []
    circles: list[tuple[float, float, float]] = []
    for tag, body in _TAG_RE.findall(draw):
        a = dict(_ATTR_RE.findall(body))
        if tag == "circle":
            circles.append((float(a["cx"]), float(a["cy"]), float(a["r"])))
            continue
        if tag == "rect":
            x, y, w, h = (float(a[k]) for k in ("x", "y", "width", "height"))
            pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
        elif tag == "line":
            pts = [(float(a["x1"]), float(a["y1"])), (float(a["x2"]), float(a["y2"]))]
        elif tag in ("polygon", "polyline"):
            v = [float(t) for t in a["points"].replace(",", " ").split()]
            pts = list(zip(v[::2], v[1::2], strict=True))
            if tag == "polygon":
                pts.append(pts[0])
        else:
            continue
        segs += list(zip(pts, pts[1:], strict=False))
    return segs, circles


def _extent(draw: str) -> Box | None:
    segs, circles = _shapes(draw)
    xs = [p[0] for s in segs for p in s] + [c[0] + q * c[2] for c in circles for q in (-1, 1)]
    ys = [p[1] for s in segs for p in s] + [c[1] + q * c[2] for c in circles for q in (-1, 1)]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None


def clear_symbol(sym: str, x: float, y: float, w: float, h: float, frame: bool = False) -> str:
    """The device symbol filling the box (x, y, w, h), so that a wire that ends on the box ends on the symbol: the
    heater strip and the pad take the whole box, the bar of the edge coupler stays inside it, a ring and a crossing
    get a frame (as the coupler has), any other symbol only with `frame`."""
    rect = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" {_shape_attrs()}/>'
    if sym == "phase":
        return symbol_svg(sym, x, y - h / 2, w, 2 * h)
    if sym == "pad":
        return symbol_svg("box", x, y, w, h)
    if sym == "edge":
        return symbol_svg(sym, x, y + 3, w, h - 6) + (rect if frame else "")
    if sym == "ring":
        return rect + symbol_svg(sym, x + w / 2 - 13, y + h / 2 - 11, 26, 22)
    if sym == "crossing":
        return rect + symbol_svg(sym, x, y, w, h)
    return symbol_svg(sym, x, y, w, h) + (rect if frame else "")


def _reach(
    shapes: tuple[list[tuple[Pt, Pt]], list[tuple[float, float, float]]], p: Pt, d: int, depth: float
) -> Pt | None:
    """First point where a ray from p (on the box side) in direction d meets a drawn shape, at most `depth` away."""
    ux, uy = DIRS[d]
    best = math.inf
    for (ax, ay), (bx, by) in shapes[0]:
        # t along the ray, s across it
        ta, sa = (ax - p[0]) * ux + (ay - p[1]) * uy, (ay - p[1]) * ux - (ax - p[0]) * uy
        tb, sb = (bx - p[0]) * ux + (by - p[1]) * uy, (by - p[1]) * ux - (bx - p[0]) * uy
        if min(sa, sb) > 0.05 or max(sa, sb) < -0.05:
            continue
        t = min(ta, tb) if abs(sa - sb) < 0.1 else ta + (tb - ta) * min(1.0, max(0.0, sa / (sa - sb)))
        if t > -0.2:
            best = min(best, max(0.0, t))
    for cx, cy, r in shapes[1]:
        t0, s0 = (cx - p[0]) * ux + (cy - p[1]) * uy, (cy - p[1]) * ux - (cx - p[0]) * uy
        if abs(s0) < r:
            t = t0 - math.sqrt(r * r - s0 * s0)
            if t > -0.2:
                best = min(best, max(0.0, t))
    return (p[0] + ux * best, p[1] + uy * best) if best <= depth else None


# ------------------------------------------------------------------------------------------------------------------
# placement
def view_columns(nodes: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]]) -> dict[str, int]:
    """Column of every linked node (see the module comment); in-ports first, out-ports last."""
    links = [(w["src"], w["dst"], w["flow"]) for w in wires if w["src"] != w["dst"]]
    linked = [n for n in order if any(n in e[:2] for e in links)]
    opt = {n for a, b, fl in links if fl for n in (a, b) if nodes[n]["kind"] != "port"}
    edges = [(a, b) for a, b, fl in links if fl or a not in opt or b not in opt]
    col = _columns(linked, edges)
    ports = {sd: [n for n in linked if nodes[n]["kind"] == "port" and nodes[n]["side"] == sd] for sd in ("in", "out")}
    inner = [n for n in linked if nodes[n]["kind"] != "port"]
    base = 1 if ports["in"] else 0
    if inner:
        d = base - min(col[n] for n in inner)
        if d > 0:
            for n in inner:
                col[n] += d
    succ, pred = defaultdict(list), defaultdict(list)
    for a, b in edges:
        succ[a].append(b)
        pred[b].append(a)
    for n in inner:  # a source stands right before what it feeds
        tg = [col[b] for b in succ[n] if nodes[b]["kind"] != "port"]
        if not pred[n] and tg and min(tg) - 1 > col[n]:
            col[n] = min(tg) - 1
    last = max([col[n] for n in inner] + [base - 1])
    col.update({n: 0 for n in ports["in"]})
    col.update({n: last + 1 for n in ports["out"]})
    return col


def column_sizes(nodes: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]]) -> dict[int, int]:
    """Nodes per inner column (the columns that may wrap)."""
    out: dict[int, int] = defaultdict(int)
    for n, c in view_columns(nodes, order, wires).items():
        if nodes[n]["kind"] != "port":
            out[c] += 1
    return dict(out)


def _wrap(col: dict[str, int], nodes: dict[str, dict[str, Any]], order: list[str], m: int) -> dict[str, int]:
    """The largest inner column dealt out to m columns (first node to the first, second to the second, ...)."""
    if m < 2:
        return col
    size: dict[int, int] = defaultdict(int)
    for n, c in col.items():
        size[c] += nodes[n]["kind"] != "port"
    big = max(size, key=lambda c: (size[c], -c))
    k = 0
    out = {}
    for n in [n for n in order if n in col]:
        c = col[n]
        if c == big:
            out[n] = c + k % m
            k += 1
        else:
            out[n] = c + (m - 1 if c > big else 0)
    return out


def _offsets(units: list[int]) -> list[int]:
    """Grid offsets about the centre of slots with the given distances to the slot before (the first is ignored):
    symmetric ends; an odd span gets one more step in the middle."""
    pos = [0]
    for u in units[1:]:
        pos.append(pos[-1] + u)
    if pos[-1] % 2:
        h = len(pos) // 2
        pos = [q + (1 if k >= h else 0) for k, q in enumerate(pos)]
    return [q - pos[-1] // 2 for q in pos]


def _pack(want: list[float], weight: list[float], sep: list[int]) -> list[int]:
    """Grid positions nearest to `want` (weighted least squares) with at least sep[k] between k - 1 and k."""
    cum, c = [], 0
    for k in range(len(want)):
        c += sep[k] if k else 0
        cum.append(c)
    blocks: list[tuple[float, float, int]] = []  # position of the first, weight, nodes
    for k, (v, g) in enumerate(zip(want, weight, strict=True)):
        blocks.append((v - cum[k], g, 1))
        while len(blocks) > 1 and blocks[-2][0] >= blocks[-1][0]:
            b, a = blocks.pop(), blocks.pop()
            blocks.append(((a[0] * a[1] + b[0] * b[1]) / (a[1] + b[1]), a[1] + b[1], a[2] + b[2]))
    base = [math.floor(b[0] + 0.5) for b in blocks for _ in range(b[2])]
    return [b + cum[k] for k, b in enumerate(base)]


def _density(spans: list[tuple[float, float]]) -> int:
    """Largest number of spans over one point (tracks a column gap needs)."""
    ev = sorted([(min(s), -1) for s in spans if s[0] != s[1]] + [(max(s), 1) for s in spans if s[0] != s[1]])
    cur = top = 0
    for _, q in ev:
        cur -= q
        top = max(top, cur)
    return top


class _View:
    """Placement of one view on the grid."""

    def __init__(
        self,
        nodes: dict[str, dict[str, Any]],
        order: list[str],
        wires: list[dict[str, Any]],
        sym: dict[str, str],
        F: float,
        m: int,
    ):
        self.nodes, self.wires, self.sym, self.F, self.f = nodes, wires, sym, F, SECONDARY * F
        self.p = max(PITCH, PITCH_F * F)
        self.col = _wrap(view_columns(nodes, order, wires), nodes, order, m)
        self.iso = [n for n in order if n not in self.col]
        self.idx = {n: k for k, n in enumerate(order)}
        self.ncol = max(self.col.values(), default=-1) + 1
        self.lu = math.ceil((0.95 * self.f + 4) / self.p)  # rows an xN label above a wire takes
        self.chain: dict[int, list[Any]] = {}  # wire -> its nodes and the places it takes in the columns it passes
        self.layers: list[list[Any]] = [[] for _ in range(self.ncol)]
        for n in order:
            if n in self.col:
                self.layers[self.col[n]].append(n)
        for k, w in enumerate(wires):
            a, b = self.col[w["src"]], self.col[w["dst"]]
            if b > a:
                mid = [(k, c) for c in range(a + 1, b)]
                for d in mid:
                    self.layers[d[1]].append(d)
                self.chain[k] = [w["src"], *mid, w["dst"]]
        self._order()
        self._sides()
        self._sizes()
        self._rows()

    # order of the nodes in each column: sweeps by the mean position of the neighbours; few crossings, linked nodes of
    # one column next to each other, netlist order where it costs nothing
    def _order(self) -> None:
        adj: list[list[tuple[Any, Any]]] = [[] for _ in range(self.ncol)]  # links from column c to c + 1
        for ch in self.chain.values():
            for a, b in zip(ch, ch[1:], strict=False):
                adj[self._c(a)].append((a, b))

        def crossings(ls: list[list[Any]]) -> int:
            q = 0
            for c in range(self.ncol - 1):
                pa, pb = ({n: k for k, n in enumerate(x)} for x in (ls[c], ls[c + 1]))
                e = [(pa[a], pb[b]) for a, b in adj[c]]
                q += sum((x[0] - y[0]) * (x[1] - y[1]) < 0 for i, x in enumerate(e) for y in e[i + 1 :])
            return q

        def rel(ls: list[Any]) -> dict[Any, float]:
            return {n: (k + 0.5) / len(ls) for k, n in enumerate(ls)}

        beside = [
            (w["src"], w["dst"]) for w in self.wires if not w["flow"] and self.col[w["src"]] == self.col[w["dst"]]
        ]

        def cost(ls: list[list[Any]]) -> float:
            at = {n: k for x in ls for k, n in enumerate(x)}
            real = [[self.idx[n] for n in x if not isinstance(n, tuple)] for x in ls]
            swapped = sum(a > b for x in real for i, a in enumerate(x) for b in x[i + 1 :])
            return crossings(ls) + 2.0 * sum(abs(at[a] - at[b]) > 1 for a, b in beside) + 0.5 * swapped

        best = (math.inf, self.layers)
        for keep in (True, False):  # nodes in netlist order (only passing wires find their place), then free
            cur = [list(x) for x in self.layers]
            for it in range(12):
                for c in range(1, self.ncol) if it % 2 == 0 else range(self.ncol - 2, -1, -1):
                    nb: dict[Any, list[float]] = defaultdict(list)
                    if it % 2 == 0:
                        r = rel(cur[c - 1])
                        for a, b in adj[c - 1]:
                            nb[b].append(r[a])
                    else:
                        r = rel(cur[c + 1])
                        for a, b in adj[c]:
                            nb[a].append(r[b])
                    own = rel(cur[c])
                    key = {n: (round(sum(nb[n]) / len(nb[n]) if nb[n] else own[n], 6), own[n]) for n in cur[c]}
                    cur[c].sort(key=lambda n, key=key: key[n])  # type: ignore[misc]
                    if keep:
                        real = iter(sorted((n for n in cur[c] if not isinstance(n, tuple)), key=lambda n: self.idx[n]))
                        cur[c] = [n if isinstance(n, tuple) else next(real) for n in cur[c]]
                q = cost(cur)
                if q < best[0]:
                    best = (q, [list(x) for x in cur])
        self.layers = best[1]

    def _c(self, n: Any) -> int:
        return n[1] if isinstance(n, tuple) else self.col[n]

    def _sides(self) -> None:
        """Side of the box each wire leaves and enters, and the end that carries its xN label."""
        low = {n: nd["below"] > 0 for n, nd in self.nodes.items()}
        self.side: dict[int, tuple[str, str]] = {}
        for k, w in enumerate(self.wires):
            s, t = w["src"], w["dst"]
            if k in self.chain or w["flow"]:
                self.side[k] = ("R", "L")
            elif self.col[s] == self.col[t]:
                lay = [n for n in self.layers[self.col[s]]]
                i, j = lay.index(s), lay.index(t)
                if abs(i - j) == 1 and not low[s if i < j else t]:
                    self.side[k] = ("B", "T") if i < j else ("T", "B")
                else:
                    self.side[k] = ("R", "R")
            else:
                self.side[k] = ("T" if low[s] else "B", "T" if low[t] else "B")
        self.ends: dict[tuple[str, str], list[int]] = defaultdict(list)
        for k, w in enumerate(self.wires):
            self.ends[(w["src"], self.side[k][0])].append(k)
            self.ends[(w["dst"], self.side[k][1])].append(k)
        self.lab: dict[int, int] = {}  # wire -> 0 (label at its source) or 1 (at its target)
        for k, w in enumerate(self.wires):
            if w["n"] > 1:
                key = [
                    (self.side[k][e] in "TB", len(self.ends[(w[v], self.side[k][e])]))
                    for e, v in ((0, "src"), (1, "dst"))
                ]
                self.lab[k] = 1 if key[1] <= key[0] else 0

    def _lab_w(self, k: int) -> float:
        return _text_w(f"x{self.wires[k]['n']}", self.f)

    def _units(self, n: str, sd: str, ks: list[int]) -> list[int]:
        """Grid distance of each slot of a side from the one before it (room for the xN labels: above the wire, or
        right of it on the top and bottom sides)."""
        out = []
        for i, k in enumerate(ks):
            if sd in "RL":
                out.append(self.lu if self._at(k, n) else 1)
            else:
                q = ks[i - 1]
                out.append(math.ceil((self._lab_w(q) + 5) / self.p) if i and self._at(q, n) else 1)
        return out

    def _at(self, k: int, n: str) -> bool:
        return k in self.lab and self.wires[k]["src" if self.lab[k] == 0 else "dst"] == n

    def _sizes(self) -> None:
        p = self.p
        for n, nd in self.nodes.items():
            span = {sd: 0 for sd in "RLTB"}
            for sd in "RLTB":
                ks = self.ends.get((n, sd), [])
                if ks:  # widest order: every labelled slot with its full distance
                    u = self._units(n, sd, ks)
                    o = _offsets(
                        [
                            1,
                            *([max(u)] * min(len(ks) - 1, sum(x > 1 for x in u))),
                            *([1] * max(0, len(ks) - 1 - sum(x > 1 for x in u))),
                        ]
                    )
                    span[sd] = o[-1] - o[0]
            h, w = nd["h"], nd["w"]
            s = self.sym.get(n, "")
            if s == "phase":
                h = 14.0
            elif s == "edge":
                h += 6
            elif s == "ring":
                w = h = max(w, h)
            h = max(h, (max(span["R"], span["L"]) + 1.6) * p)
            w = max(w, (max(span["T"], span["B"]) + 1.6) * p)
            if s == "pad":
                w = h = max(w, h)
            nd["w"], nd["h"] = float(w), float(h)
            tw = _text_w(nd["text"], self.F)
            up = dn = h / 2
            le = ri = w / 2
            if nd["kind"] == "port":
                up, dn = max(up, self.F), max(dn, 0.5 * self.F)
                le, ri = (le + 4 + tw, ri) if nd["side"] == "in" else (le, ri + 4 + tw)
            elif nd["below"]:
                dn += nd["below"]
                le = ri = max(le, tw / 2 + 1)
            for sd in "TB":  # an xN label beside a wire on the top or bottom side
                if any(self._at(k, n) for k in self.ends.get((n, sd), [])):
                    if sd == "T":
                        up += self.f + 4
                    else:
                        dn += self.f + 4
            nd["ext"] = (le, up, ri, dn)

    def _slots(self) -> None:
        """Offset of every wire end on its side of the box, ordered by where the wire goes."""
        self.slot: dict[tuple[int, int], int] = {}

        def goes(k: int, n: str, sd: str) -> tuple[float, int]:
            w = self.wires[k]
            o = w["dst"] if w["src"] == n else w["src"]
            if sd in "TB":
                return (float(self.col[o]), k)
            if k in self.chain:
                ch = self.chain[k]
                x = ch[1] if w["src"] == n else ch[-2]
                y = float(self.y[x])
                if not isinstance(x, tuple) and (k, 0 if x == w["src"] else 1) in self.prev:
                    y += self.prev[(k, 0 if x == w["src"] else 1)]
                return (y, k)
            return (-1e6 if self.y[o] < self.y[n] or w["flow"] else 1e6, k)

        for (n, sd), ks in self.ends.items():
            ks.sort(key=lambda k, n=n, sd=sd: goes(k, n, sd))  # type: ignore[misc]
            for k, o in zip(ks, _offsets(self._units(n, sd, ks)), strict=True):
                self.slot[(k, 0 if self.wires[k]["src"] == n else 1)] = o
        self.prev = dict(self.slot)

    def _rows(self) -> None:
        p = self.p
        self.prev: dict[tuple[int, int], int] = {}

        def ext(n: Any, q: int) -> float:
            if not isinstance(n, tuple):
                return float(self.nodes[n]["ext"][q])
            return 0.5 * p

        facing = {
            q
            for k, w in enumerate(self.wires)
            if self.side[k] in (("B", "T"), ("T", "B"))
            for q in ((w["src"], w["dst"]), (w["dst"], w["src"]))
        }
        seps = []
        for lay in self.layers:
            s = [0]
            for a, b in zip(lay, lay[1:], strict=False):
                real = not isinstance(a, tuple) and not isinstance(b, tuple)
                free = isinstance(a, tuple) and isinstance(b, tuple)
                gap = (3.5 if (a, b) in facing else 1.5) * p if real else 0.2 * p
                s.append(1 if free else math.ceil((ext(a, 3) + ext(b, 1) + gap) / p))
            seps.append(s)
        self.y: dict[Any, int] = {}
        for lay, s in zip(self.layers, seps, strict=True):
            tot, c = sum(s), 0
            for n, q in zip(lay, s, strict=True):
                c += q
                self.y[n] = c - tot // 2
        links: dict[Any, list[tuple[Any, int, int]]] = defaultdict(list)  # node -> (other, wire, side it lies on)
        for k, ch in self.chain.items():
            for a, b in zip(ch, ch[1:], strict=False):
                links[a].append((b, k, 1))
                links[b].append((a, k, -1))

        def off(n: Any, k: int) -> int:
            if isinstance(n, tuple):
                return 0
            return self.slot[(k, 0 if self.wires[k]["src"] == n else 1)]

        def alone(n: Any, k: int) -> float:  # 1 / wires on the side of n that wire k uses
            if isinstance(n, tuple):
                return 1.0
            return 1.0 / len(self.ends[(n, self.side[k][0 if self.wires[k]["src"] == n else 1])])

        self._slots()
        for it in range(16):
            both = it >= 8
            seq = range(self.ncol) if it % 2 == 0 else range(self.ncol - 1, -1, -1)
            for c in seq:
                want, pull = [], []
                for n in self.layers[c]:
                    lk = [x for x in links[n] if both or (x[2] < 0) == (it % 2 == 0)] or links[n]
                    g = [alone(o, k) ** 2 for o, k, _sd in lk]  # a full side cannot have all its wires straight
                    v = [self.y[o] + off(o, k) - off(n, k) for o, k, _sd in lk]
                    only = [q for q, (o, k, _sd) in zip(v, lk, strict=True) if alone(o, k) * alone(n, k) == 1]
                    if it >= 12 and only:  # last sweeps: a wire alone on both its sides runs straight
                        want.append(float(min(only, key=lambda q, n=n: (abs(q - self.y[n]), q))))
                        pull.append(10.0)
                    else:
                        want.append(sum(a * b for a, b in zip(v, g, strict=True)) / sum(g) if g else float(self.y[n]))
                        pull.append(sum(g) or 0.01)
                    if isinstance(n, tuple):  # a passing wire bends more easily than a box moves
                        pull[-1] *= 0.1
                for n, q in zip(self.layers[c], _pack(want, pull, seps[c]), strict=True):
                    self.y[n] = q
            self._slots()

    def place(self, slack: int) -> None:
        """Boxes: column x from the widths, the tracks and the labels in each gap (plus `slack` tracks)."""
        p = self.p
        le = [max([self.nodes[n]["ext"][0] for n in lay if not isinstance(n, tuple)] or [0.0]) for lay in self.layers]
        ri = [max([self.nodes[n]["ext"][2] for n in lay if not isinstance(n, tuple)] or [0.0]) for lay in self.layers]
        x = [0] * self.ncol

        def at(n: Any, k: int, e: int) -> float:
            return float(self.y[n] + (0 if isinstance(n, tuple) else self.slot[(k, e)]))

        for c in range(self.ncol):
            if c == 0:
                x[c] = math.ceil(le[0] / p)
                continue
            spans = []
            for k, ch in self.chain.items():
                for a, b in zip(ch, ch[1:], strict=False):
                    if self._c(a) == c - 1:
                        spans.append((at(a, k, 0), at(b, k, 1)))
            tr = _density(spans)
            for k, w in enumerate(self.wires):  # loops: right of the source column, left of the target column
                if k not in self.chain and self.side[k][0] in "RL":
                    tr += (self.col[w["src"]] == c - 1) + (self.side[k][1] == "L" and self.col[w["dst"]] == c)
            lab = [
                max(
                    [
                        self._lab_w(k) + 4
                        for k, e in self.lab.items()
                        if self.side[k][e] == sd and self.col[self.wires[k][("src", "dst")[e]]] == cc
                    ]
                    or [0.0]
                )
                for sd, cc in (("R", c - 1), ("L", c))
            ]
            gap = (max(tr, 1) + (tr > 2) + 1.4 + slack) * p + sum(lab)
            x[c] = x[c - 1] + math.ceil((ri[c - 1] + max(gap, 4 * p) + le[c]) / p)
        self.box: dict[str, Box] = {}
        for c, lay in enumerate(self.layers):
            for n in lay:
                if not isinstance(n, tuple):
                    nd = self.nodes[n]
                    self.box[n] = (x[c] * p - nd["w"] / 2, self.y[n] * p - nd["h"] / 2, nd["w"], nd["h"])
        self.x = x

    def place_isolated(self, bottom: float | None, width: float) -> None:
        """Nodes without wires: rows below everything (an approximate 2:1 block when there is nothing else)."""
        if not self.iso:
            return
        p = self.p
        cw = max(self.nodes[n]["ext"][0] + self.nodes[n]["ext"][2] for n in self.iso) + 2 * p
        ch = max(self.nodes[n]["ext"][1] + self.nodes[n]["ext"][3] for n in self.iso) + 1.5 * p
        q = len(self.iso)
        per = math.ceil(math.sqrt(2 * q * ch / cw)) if bottom is None else int((width + 2 * p) // cw)
        per = max(1, min(per, q))
        for k, n in enumerate(self.iso):
            nd = self.nodes[n]
            cx = (k % per + 0.5) * cw
            cy = (bottom or 0.0) + (2 * p if bottom is not None else 0.0) + (k // per) * ch + nd["ext"][1]
            self.box[n] = (cx - nd["w"] / 2, cy - nd["h"] / 2, nd["w"], nd["h"])


# ------------------------------------------------------------------------------------------------------------------
# router
class _Router:
    """Orthogonal router on the grid i0..i1 x j0..j1 (see the module comment)."""

    def __init__(self, i0: int, j0: int, i1: int, j1: int):
        self.i0, self.j0, self.W, self.H = i0, j0, i1 - i0 + 1, j1 - j0 + 1
        n = self.W * self.H
        self.blocked = bytearray(n)
        self.use = [[0] * n, [0] * n]  # wires running along x, along y through a grid point
        self.hist = [[0.0] * n, [0.0] * n]
        self.pf = 1.0

    def at(self, i: int, j: int) -> int:
        return (j - self.j0) * self.W + i - self.i0

    def block(self, x0: float, y0: float, x1: float, y1: float, p: float) -> None:
        """Block the grid points strictly inside a box (view units)."""
        for j in range(max(self.j0, math.floor(y0 / p + 1e-6) + 1), min(self.j0 + self.H, math.ceil(y1 / p - 1e-6))):
            for i in range(
                max(self.i0, math.floor(x0 / p + 1e-6) + 1), min(self.i0 + self.W, math.ceil(x1 / p - 1e-6))
            ):
                self.blocked[self.at(i, j)] = 1

    def path(self, start: tuple[int, int, int], goal: tuple[int, int, int]) -> tuple[list[tuple[int, int]], float]:
        """(grid points, price) from start (i, j, direction the wire comes in) to goal (i, j, direction it goes out)."""
        W, use, hist, pf, blocked = self.W, self.use, self.hist, self.pf, self.blocked
        step = (1, W, -1, -W)
        sv, gv = self.at(*start[:2]), self.at(*goal[:2])
        gx, gy = gv % W, gv // W

        def price(v: int, d: int, e: int) -> float:
            a, b = d & 1, e & 1
            c = pf * use[a][v] + hist[a][v]
            if a != b:
                for u in (v + step[d], v - step[e]):
                    if 0 <= u < len(blocked) and use[a if u == v + step[d] else b][u]:
                        c += FACE
                return BEND + c + pf * use[b][v] + hist[b][v]
            return c + (CROSS if use[1 - a][v] else 0.0)

        s0 = sv * 4 + start[2]
        dist = {s0: 0.0}
        prev: dict[int, int] = {}
        heap = [(float(abs(sv % W - gx) + abs(sv // W - gy)), s0)]
        done = set()
        while heap:
            _, s = heapq.heappop(heap)
            if s in done:
                continue
            done.add(s)
            if s == -1:
                break
            v, d = s >> 2, s & 3
            g = dist[s]
            if v == gv and (d ^ 2) != goal[2]:
                c = g + price(v, d, goal[2])
                if c < dist.get(-1, math.inf):
                    dist[-1], prev[-1] = c, s
                    heapq.heappush(heap, (c, -1))
            x = v % W
            for e in range(4):
                if e == (d ^ 2) or (e == 0 and x == W - 1) or (e == 2 and x == 0):
                    continue
                u = v + step[e]
                if u < 0 or u >= W * self.H or blocked[u]:
                    continue
                t = u * 4 + e
                c = g + 1 + price(v, d, e)
                if c < dist.get(t, math.inf) - 1e-12:
                    dist[t], prev[t] = c, s
                    heapq.heappush(heap, (c + abs(u % W - gx) + abs(u // W - gy), t))
        if -1 not in prev:
            return [], math.inf
        out = []
        s = prev[-1]
        while True:
            v = s >> 2
            out.append((v % W + self.i0, v // W + self.j0))
            if s not in prev:
                break
            s = prev[s]
        return out[::-1], dist[-1]

    def mark(self, pts: list[tuple[int, int]], start: int, goal: int, q: int) -> None:
        """Add (q = 1) or take away (q = -1) a routed wire."""
        ds = [start] + [0 if a[1] == b[1] else 1 for a, b in zip(pts, pts[1:], strict=False)] + [goal]
        for k, (i, j) in enumerate(pts):
            v = self.at(i, j)
            for a in {ds[k] & 1, ds[k + 1] & 1}:
                self.use[a][v] += q

    def shared(self) -> list[tuple[int, int]]:
        """(axis, point) used by two wires along the same axis. A bend uses both axes, so a wire that bends on another
        wire counts."""
        return [(a, v) for a in (0, 1) for v, c in enumerate(self.use[a]) if c > 1]

    def run(self, ends: dict[int, list[tuple[int, int, int]]], swaps: list[list[tuple[int, int]]]) -> int:
        """Route every wire (`paths`); number of shared grid points left. swaps: the wire ends (wire, 0 source or 1
        target) of one box side in slot order that may change places: neighbours do when both wires together get
        cheaper (`ends` and `swaps` are updated)."""
        ks = sorted(
            ends, key=lambda k: (sum(abs(a - b) for a, b in zip(ends[k][0][:2], ends[k][1][:2], strict=True)), k)
        )
        self.paths: dict[int, list[tuple[int, int]]] = {}

        def lift(k: int) -> None:
            if self.paths.get(k):
                self.mark(self.paths[k], ends[k][0][2], ends[k][1][2], -1)
            self.paths[k] = []

        def again(k: int) -> float:
            lift(k)
            self.paths[k], c = self.path(*ends[k])
            if self.paths[k]:
                self.mark(self.paths[k], ends[k][0][2], ends[k][1][2], 1)
            return c

        bad: list[tuple[int, int]] = []
        for r in range(ROUNDS):
            for k in ks:
                again(k)
            bad = self.shared()
            if not bad and r >= 1:
                break
            for a, v in bad:
                self.hist[a][v] += 1.0 + 0.5 * r
            self.pf = min(self.pf * 1.5, 60.0)
        if not bad:  # clean: wires settle against each other, sharing stays out of reach
            self.hist = [[0.0] * len(h) for h in self.hist]
            self.pf = 1e6

            def both(k: int, q: int) -> float:  # the cheaper of the two routing orders
                cost = []
                for a, b in ((k, q), (q, k)):
                    lift(k)
                    lift(q)
                    cost.append(again(a) + again(b))
                if cost[0] <= cost[1]:
                    lift(k)
                    lift(q)
                    again(k)
                    again(q)
                return min(cost)

            def crossed(k: int) -> bool:  # runs across another wire
                pts = [self.at(i, j) for i, j in self.paths[k]]
                return any(
                    self.use[0][v] and self.use[1][v] and abs(v - u) == abs(w - v)
                    for u, v, w in zip(pts, pts[1:], pts[2:], strict=False)
                )

            for turn in range(3):
                for k in ks:
                    again(k)
                moved = False
                for lst in swaps if turn < 2 else []:
                    for i in range(len(lst) - 1):
                        (k, e), (q, g) = lst[i], lst[i + 1]
                        if not (crossed(k) or crossed(q)):
                            continue
                        old = both(k, q)
                        ends[k][e], ends[q][g] = ends[q][g], ends[k][e]
                        if both(k, q) < old - 0.5:
                            lst[i], lst[i + 1] = lst[i + 1], lst[i]
                            moved = True
                        else:
                            ends[k][e], ends[q][g] = ends[q][g], ends[k][e]
                            both(k, q)
                if not moved and turn:
                    break
            bad = self.shared()
        return len(bad) + sum(not q for q in self.paths.values())


# ------------------------------------------------------------------------------------------------------------------
# one view
def layout_view(
    nodes: dict[str, dict[str, Any]],
    order: list[str],
    wires: list[dict[str, Any]],
    sym: dict[str, str],
    F: float,
    m: int,
    route: bool,
) -> dict[str, Any]:
    """Boxes and wire items of one view at main font F with the largest column dealt out to m columns; sets `w`, `h`
    and `frame` of the nodes. route False: boxes only (the font search). `cost`: (grid points still shared and pairs of
    wires that read as one, crossings, bends)."""
    vw = _View(nodes, order, wires, sym, F, m)
    out: dict[str, Any] = {}
    for slack in (0, 1, 2, 4, 7) if route else (0,):
        vw.place(slack)
        items, cost, frames = _route(vw) if route else ([], (0, 0, 0), set())
        if not out or cost < out["cost"]:
            out = {"box": dict(vw.box), "items": items, "cost": cost, "frames": frames}
        if not cost[0]:
            break
    vw.box = out["box"]
    ext = [
        (
            b[0] + b[2] / 2 - nodes[n]["ext"][0],
            b[0] + b[2] / 2 + nodes[n]["ext"][2],
            b[1] + b[3] / 2 + nodes[n]["ext"][3],
        )
        for n, b in vw.box.items()
    ]
    x0 = min([e[0] for e in ext] or [0.0])
    bottom = max([e[2] for e in ext] + [it["bbox"][3] for it in out["items"]]) if ext else None
    n0 = len(vw.box)
    vw.place_isolated(bottom, max([e[1] for e in ext] or [0.0]) - x0)
    if n0:
        for n in vw.iso:
            b = vw.box[n]
            vw.box[n] = (b[0] + x0, *b[1:])
    for n, nd in nodes.items():
        nd["frame"] = n in out["frames"]
    return {"box": vw.box, "items": out["items"], "cost": out["cost"], "wrap": (0, m) if m > 1 else None}


def _route(vw: _View) -> tuple[list[dict[str, Any]], tuple[int, int, int], set[str]]:
    p, f, F, nodes, wires = vw.p, vw.f, vw.F, vw.nodes, vw.wires
    if not wires:
        return [], (0, 0, 0), set()
    loops = sum(k not in vw.chain for k in range(len(wires)))
    x0 = min(b[0] + b[2] / 2 - nodes[n]["ext"][0] for n, b in vw.box.items())
    x1 = max(b[0] + b[2] / 2 + nodes[n]["ext"][2] for n, b in vw.box.items())
    y0 = min(b[1] + b[3] / 2 - nodes[n]["ext"][1] for n, b in vw.box.items())
    y1 = max(b[1] + b[3] / 2 + nodes[n]["ext"][3] for n, b in vw.box.items())
    pad = 3 + loops
    rt = _Router(math.floor(x0 / p) - pad, math.floor(y0 / p) - pad, math.ceil(x1 / p) + pad, math.ceil(y1 / p) + pad)
    for n, (x, y, w, h) in vw.box.items():
        g = 0.55 * p
        rt.block(x - g, y - g, x + w + g, y + h + g, p)
        nd = nodes[n]
        if nd["kind"] == "port":
            t = (
                text_box(nd["text"], x - 4, y + h / 2 + 0.35 * F, F, "end")
                if nd["side"] == "in"
                else text_box(nd["text"], x + w + 4, y + h / 2 + 0.35 * F, F, "start")
            )
        elif nd["below"]:
            t = text_box(nd["text"], x + w / 2, y + h + F, F, "middle")
        else:
            continue
        rt.block(t[0] - 2, t[1] - 2, t[2] + 2, t[3] + 2, p)
    shapes = {n: _shapes(clear_symbol(vw.sym[n], *vw.box[n])) for n in vw.box if n in vw.sym}

    def end(k: int, e: int) -> tuple[tuple[int, int, int], Pt]:
        """(grid point in front of the slot with the wire's direction, the slot on the box side) of one wire end."""
        sd, o = vw.side[k][e], vw.slot[(k, e)]
        x, y, bw, bh = vw.box[wires[k][("src", "dst")[e]]]
        ci, cj = round((x + bw / 2) / p), round((y + bh / 2) / p)
        d = OUT_DIR[sd] if e == 0 else OUT_DIR[sd] ^ 2
        if sd in "RL":
            q = math.ceil((x + bw) / p + 0.55 - 1e-6) if sd == "R" else math.floor(x / p - 0.55 + 1e-6)
            return (q, cj + o, d), (x + bw if sd == "R" else x, (cj + o) * p)
        q = math.ceil((y + bh) / p + 0.55 - 1e-6) if sd == "B" else math.floor(y / p - 0.55 + 1e-6)
        return (ci + o, q, d), ((ci + o) * p, y + bh if sd == "B" else y)

    def label(k: int) -> tuple[float, float, str]:
        (x, y), sd, up = end(k, vw.lab[k])[1], vw.side[k][vw.lab[k]], 0.2 * f + 1.5
        if sd in "RL":
            return (x + (3 if sd == "R" else -3), y - up, "start" if sd == "R" else "end")
        return (x + 2.5, y + 3 + 0.75 * f if sd == "B" else y - 3 - 0.2 * f, "start")

    for k in vw.lab:
        t = text_box(f"x{wires[k]['n']}", *label(k)[:2], f, label(k)[2])
        low = 0.5 if vw.side[k][vw.lab[k]] in "RL" else 2.0
        rt.block(t[0] - (2.5 - low), t[1] - 2, t[2] + 2, t[3] + low, p)
    swaps = [
        [(k, 0 if wires[k]["src"] == n else 1) for k in ks if not vw._at(k, n)] for (n, _sd), ks in vw.ends.items()
    ]
    ends = {k: [end(k, 0)[0], end(k, 1)[0]] for k in range(len(wires))}
    left = rt.run(ends, [x for x in swaps if len(x) > 1] if len(wires) <= SWAP_MAX else [])
    for k, g in ends.items():  # the slots as the router left them
        for e in (0, 1):
            x, y, bw, bh = vw.box[wires[k][("src", "dst")[e]]]
            vw.slot[(k, e)] = (
                g[e][1] - round((y + bh / 2) / p) if vw.side[k][e] in "RL" else g[e][0] - round((x + bw / 2) / p)
            )
    tips: dict[tuple[int, int], Pt] = {}
    frames: set[str] = set()
    for k, w in enumerate(wires):
        for e, n in ((0, w["src"]), (1, w["dst"])):
            at, sd = end(k, e)[1], vw.side[k][e]
            hit = _reach(shapes[n], at, OUT_DIR[sd] ^ 2, 0.5 * vw.box[n][2 if sd in "RL" else 3]) if n in shapes else at
            if hit is None:
                frames.add(n)
            tips[(k, e)] = hit or at
    for k, w in enumerate(wires):  # in a framed symbol every wire ends on the frame
        for e, n in ((0, w["src"]), (1, w["dst"])):
            if n in frames:
                tips[(k, e)] = end(k, e)[1]
    items = []
    bends = 0
    for k, w in enumerate(wires):
        pts = _dedupe([tips[(k, 0)], *((i * p, j * p) for i, j in rt.paths[k]), tips[(k, 1)]])
        bends += len(pts) - 2
        it = _wire_item(
            pts,
            list(w["comps"]),
            f,
            f"x{w['n']}" if k in vw.lab else "",
            label(k) if k in vw.lab else None,
            dashed=w["kind"] == "electrical",
        )
        it.pop("_lab", None)
        it["ends"] = [w["src"], w["dst"]]
        items.append(it)
    sw = 1.3 * max(1.0, F / STROKE_F)
    left += len(_wire_pairs([(k, _polylines(it)[0][0], sw) for k, it in enumerate(items)], set()))
    cross = sum(1 for a, b in zip(rt.use[0], rt.use[1], strict=True) if a and b) - bends
    return items, (left, max(0, cross), bends), frames


# ------------------------------------------------------------------------------------------------------------------
# check
def _seg_box(a: Pt, b: Pt, g: float = 0.0) -> Box:
    return (min(a[0], b[0]) - g, min(a[1], b[1]) - g, max(a[0], b[0]) + g, max(a[1], b[1]) + g)


def _over(a: Box, b: Box, tol: float = 0.0) -> bool:
    return a[0] < b[2] - tol and b[0] < a[2] - tol and a[1] < b[3] - tol and b[1] < a[3] - tol


def _wire_pairs(lines: list[tuple[int, list[Pt], float]], bus: set[int]) -> list[tuple[str, int, int]]:
    """(line | touch, wire, wire) of the wires (key, points, stroke width) that a reader takes for one: side by side
    closer than 2.2 stroke widths, on one line with a gap below 4.5 stroke widths (a dash gap), or a corner or end of
    one on the other."""
    thin = min((sw for _k, _p, sw in lines), default=1.3)
    segs = {k: list(zip(pts, pts[1:], strict=False)) for k, pts, _ in lines}
    out = []
    for i, (k, pk, sk) in enumerate(lines):
        for q, pq, sq in lines[i + 1 :]:
            if k in bus and q in bus:
                continue
            if (k in bus or q in bus) and any(
                _pt_seg(p, a, b) < 0.3 for u, v in ((pk, q), (pq, k)) for p in (u[0], u[-1]) for a, b in segs[v]
            ):
                continue  # a tap on its bus
            g = 2.2 * max(min(sk, sq), thin)
            kind = ""
            for a, b in segs[k]:
                ka = 0 if abs(a[1] - b[1]) < 1e-6 else 1  # axis the piece runs along
                for c, d in segs[q]:
                    if (0 if abs(c[1] - d[1]) < 1e-6 else 1) == ka:
                        gap = max(min(a[ka], b[ka]), min(c[ka], d[ka])) - min(max(a[ka], b[ka]), max(c[ka], d[ka]))
                        off = abs(a[1 - ka] - c[1 - ka])
                        if (off < g - 1e-6 and gap < g - 1e-6) or (off < 0.05 and gap < 2.05 * g):
                            kind = "line"
                    elif not kind and _over(_seg_box(a, b, g / 2), _seg_box(c, d, g / 2), 1e-6):
                        h, v = ((a, b), (c, d)) if ka == 0 else ((c, d), (a, b))  # fine when both run on past it
                        if not (
                            min(h[0][0], h[1][0]) + g / 2 < v[0][0] < max(h[0][0], h[1][0]) - g / 2
                            and min(v[0][1], v[1][1]) + g / 2 < h[0][1] < max(v[0][1], v[1][1]) - g / 2
                        ):
                            kind = "touch"
            if kind:
                out.append((kind, k, q))
    return out


CLASH_TEXT = {
    "box": "passes through or along",
    "line": "runs on the line of",
    "touch": "touches",
    "end": "does not end on",
    "name": "strikes the name of",
    "over": "lies on the name of",
}


def wire_clashes(items: list[dict[str, Any]], end_tol: float = 1.5) -> list[tuple[str, str, str]]:
    """What misleads a reader in one view (or in the flat schematic), as (kind, name, other name):
    - box: a wire through, or within its own stroke width of the edge of, a box or symbol that is not one of its ends
      (or back through one that is);
    - line: two wires side by side closer than 2.2 stroke widths, or on one line with no more than a dash gap between;
    - touch: a corner or an end of one wire on another wire, which reads as a junction (right-angle crossings are fine);
    - end: a wire end more than end_tol from the outline drawn for its own box or symbol;
    - name: a wire through the name of a node or the xN label of a wire; over: a symbol on the name of a node.
    Wires carry their ends (`ends`, node ids) with clear_wires; without, an end belongs to the box it lies on, so a
    wire that ends on the wrong box is only seen with the setting. The thick lines of a bus and the taps on it count as
    one wire."""
    nodes: list[tuple[str, Any, Box, Any, list[Box]]] = []  # name, id, drawn extent, shapes, name texts outside it
    for it in items:
        if it["kind"] not in ("device", "block", "port"):
            continue
        ext = _extent(it["draw"])
        if ext is None:
            continue
        name = it["hier"] if it["kind"] == "block" else it["label"] if it["kind"] == "port" else it["comps"][0]
        texts = [text_box(m[5], float(m[1]), float(m[2]), float(m[3]), m[4]) for m in _TEXT_RE.finditer(it["draw"])]
        inside = it["kind"] == "block"
        names = [
            t
            for t in texts
            if not (inside or (ext[0] <= (t[0] + t[2]) / 2 <= ext[2] and ext[1] <= (t[1] + t[3]) / 2 <= ext[3]))
        ]
        nodes.append((name, it.get("node", name), ext, _shapes(it["draw"]), names))
    lines = [(k, *_polylines(it)[0]) for k, it in enumerate(items) if it["kind"] == "wire"]
    thin = min((sw for _k, _p, sw in lines), default=1.3)
    bus = {k for k, _p, sw in lines if sw > 1.5 * thin}
    segs = {k: list(zip(pts, pts[1:], strict=False)) for k, pts, _ in lines}

    def off(p: Pt, shp: Any) -> float:
        return min(
            [_pt_seg(p, a, b) for a, b in shp[0]] + [abs(math.dist(p, c[:2]) - c[2]) for c in shp[1]] or [math.inf]
        )

    out: list[tuple[str, str, str]] = []
    wname: dict[int, str] = {}
    for k, pts, sw in lines:
        own: list[Any] = []
        for e, pt in ((0, pts[0]), (1, pts[-1])):
            if items[k].get("ends"):
                n = next((x for x in nodes if x[1] == items[k]["ends"][e]), None)
            else:
                g = 8.0  # a wire that stops a little short is still named with the box it was meant for
                near = [x for x in nodes if _over(_seg_box(pt, pt, g), x[2])]
                n = min(near, key=lambda x, pt=pt: off(pt, x[3])) if near else None  # type: ignore[misc]
            own.append(n)
        nm = " -> ".join(str(n[0]) if n else "?" for n in own)
        if k in bus:
            nm = "bus line"
        elif nm in ("? -> ?", "?"):
            nm = "wire"
        wname[k] = nm
        for e, pt in ((0, pts[0]), (1, pts[-1])):
            on_bus = k in bus or any(_pt_seg(pt, a, b) < 0.3 for q in bus for a, b in segs[q])
            if not on_bus and (own[e] is None or off(pt, own[e][3]) > end_tol):
                out.append(("end", nm, str(own[e][0]) if own[e] else "any box"))
        own_ids = [n[1] for n in own if n]
        for x in nodes:
            if x[1] in own_ids:  # only its first or last piece may lie on its own box
                first, last = segs[k][:1] if own[0] is x else [], segs[k][-1:] if own[1] is x else []
                rest = [s for s in segs[k] if s not in first and s not in last]
                if any(_over(_seg_box(a, b, 0.01), x[2], 0.5) for a, b in rest):
                    out.append(("box", nm, str(x[0])))
            elif any(_over(_seg_box(a, b, sw), x[2]) for a, b in segs[k]):
                out.append(("box", nm, str(x[0])))
            if any(_over(_seg_box(a, b, 0.01), t, 0.3) for a, b in segs[k] for t in x[4]):
                out.append(("name", nm, str(x[0])))
    out += [(kind, wname[k], wname[q]) for kind, k, q in _wire_pairs(lines, bus)]
    for k, it in enumerate(items):  # xN labels
        if it["kind"] != "wire":
            continue
        for m in _TEXT_RE.finditer(it["draw"]):
            t = text_box(m[5], float(m[1]), float(m[2]), float(m[3]), m[4])
            out += [
                ("name", wname[q], f"{m[5]} on {wname[k]}")
                for q in segs
                if any(_over(_seg_box(a, b, 0.01), t, 0.3) for a, b in segs[q])
            ]
            out += [
                ("over", str(x[0]), f"{m[5]} on {wname[k]}")
                for x in nodes
                if _over(t, x[2], 0.3) or any(_over(t, u, 0.3) for u in x[4])
            ]
    for x in nodes:
        out += [
            ("over", str(z[0]), str(x[0]))
            for z in nodes
            for t in x[4]
            if _over(z[2], t, 0.05) or (z is not x and any(_over(u, t, 0.05) for u in z[4]))
        ]
    return out


def view_clashes(sch: dict[str, Any]) -> dict[str, list[tuple[str, str, str]]]:
    """`wire_clashes` per view of a built schematic ("root" first); every chip, with or without the setting."""
    return {w: wire_clashes(v["items"]) for w, v in [("root", sch), *((v["id"], v) for v in sch.get("views", []))]}


def clash_lines(sch: dict[str, Any]) -> list[str]:
    """One line per clash, with the view and the two names."""
    return [
        f'schematic view {w}: "{a}" {CLASH_TEXT[kind]} "{b}"'
        for w, lst in view_clashes(sch).items()
        for kind, a, b in lst
    ]
