"""Connectivity LVS: the connections the GDS draws, extracted from its geometry, against the netlist `connections`.
Two check classes of checks.py (strict: any finding fails `checks`, so `run ... all`); netlist from config/lvs.yaml
`registry: {source: netlist, path}` (no registry: WARNING, not checked). The checked top must be lvs.yaml `top_cell`:
a GDS whose top cell differs fails (TOP); a subcell checked with --cell is not checked (info). Netlist ids are found
in the GDS as in the LVS export: instance name, else the instance path joined with "_" (an id with 2+ occurrences is
skipped here and fails the strict LVS export).

conn   optical connections.
       Devices: the drawn netlist instances that are not the `via` of a connection and hold no other drawn netlist
       instance. Wire: the optical core (checks.yaml `conn.layers`, default [WG]) outside the device cells, split into
       connected pieces. Each optical port of a device is probed EPS_UM outside its face: the wire piece there, or a
       device port mated at the same point (no wire), is its node.
         missing             a non-withheld id of an optical connection (end or via) with no occurrence in the GDS
                             (MISSING); a via named by two connections (VIA)
         netlist connection  its drawn ends (ports; an end without a port: any port of that instance) lie on one
                             node, and that node reaches no device port outside the connection. A withheld end is
                             drawn as its nearest drawn `parent`, at one parent port: the child's `parent_port`, else
                             the parent's optical port nearest the centre of the child's bbox_px; without either the
                             connection is not checked (counted). A withheld end with no drawn parent is not drawn: the
                             other end may then be open only when the connection has no drawn via (to_withheld)
         via                 the drawn via instance lies on that connection's wire piece and on no other (its
                             optical ports probed EPS_UM inside; a portless via by region interaction)
         drawn joins         a node that joins device ports which no single netlist connection joins (a route to
                             the wrong port, a route the netlist does not have)
         device kinds        a device's own core joins its optical ports into groups (ports on one connected core
                             piece) and may hold core pieces off every port (a ring). Absolute rules, on every member:
                             `conn.kinds` [{symbol and / or category, groups, free_pieces, reason}], and the built-in
                             rule for symbol or category `crossing` (all optical ports on one piece, nothing else);
                             a shared cell redrawn as a bar or a pass-through fails on every instance. Kinds without
                             a rule: every device of one (category, symbol, optical ports) must join them alike, a
                             minority grouping is reported. `conn.kind_allow` [{ids: regex, full match, reason}]
                             exempts instances. A device with no optical port in the GDS while others have them fails
                             (PORT); a GDS without any port metadata is not compared.
nets   electrical connections. A connection may carry `net: <name>` (the instance-path qualified NET_LABEL name, as
       in the netlist `nets:` list). Each end with a terminal (an electrical port on a conductor, checks.py terminal
       extraction) lies on a metal island; the island must carry a NET_LABEL of that name (a consistent swap of two
       net names at both ends of their traces fails here, the name-set compare of `nets:` does not). An end without a
       terminal is checked on its instance's metal only when that metal touches exactly one labelled island, else
       AMBIGUOUS (give the cell a port at that end); ends on instances without conductor metal are counted, not
       checked. Without `net:`, two drawn ends must lie on one island. When the netlist lists `nets:`, an electrical
       connection with an end on a labelled island must carry `net:`; `net:` must name a listed net. A drawn electrical
       `via` must lie on the same island. `--flat-names` compares bare names.
Speed (conn + nets): about 3 s on the 6727-instance hu2025a GDS, under 4 s on the 127-spiral murakowski GDS (the
device cells are left out of the wire walk, no chip-level boolean with the device cores); the metal island
extraction is shared with the `metal` class when both run.
"""

from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import klayout.db as kdb
import numpy as np
import yaml
from kfactory.conf import PROPID

from .chipcfg import active, layer

EPS_UM = 0.01  # probe offset outside / inside a port face (um)
OPTICAL_TYPES = ("optical", "edge_coupler")
ELECTRICAL_TYPES = ("electrical", "pad")
MAX_LIST = 12  # findings per kind listed one by one; the rest are counted

_NL: dict[tuple[str, int], dict[str, Any]] = {}


def _yaml_load(p: Path) -> Any:
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    return yaml.load(p.read_text(encoding="utf-8"), Loader=loader)  # noqa: S506 - a safe loader


def netlist_for(top) -> tuple[dict[str, Any] | None, str, bool]:
    """(netlist dict, note, bad) from config/lvs.yaml registry {source: netlist, path}. None with the reason when the
    chip has no netlist registry (a WARNING note) or the checked top is not lvs.yaml top_cell: bad (a finding) when the
    checked top is the GDS top cell, a note when a subcell is checked (--cell). Cached per path and mtime."""
    cc = active()
    lv = cc.load("lvs.yaml", required=False)
    if not lv:
        return None, "WARNING no config/lvs.yaml, not checked", False
    reg = lv.get("registry") or {}
    if not isinstance(reg, dict) or reg.get("source") != "netlist":
        return None, f"WARNING lvs.yaml registry source {reg.get('source') if isinstance(reg, dict) else reg!r} " \
                     "is not a netlist, not checked", False
    if not reg.get("path"):
        raise ValueError(f"{cc.config_dir / 'lvs.yaml'}: registry.path missing (source netlist)")
    tc = lv.get("top_cell")
    if tc and top.name != tc:
        if top.kdb_cell.is_top():
            return None, f"the GDS top cell {top.name!r} is not lvs.yaml top_cell {tc!r}", True
        return None, f"checked subcell {top.name!r} is not lvs.yaml top_cell {tc!r}, not checked", False
    p = cc.resolve(reg["path"])
    key = (str(p), p.stat().st_mtime_ns)
    if key not in _NL:
        d = _yaml_load(p) or {}
        if not isinstance(d, dict):
            raise ValueError(f"{p} is not a mapping")
        _NL.clear()
        _NL[key] = d
    return _NL[key], "", False


def connections(nl: dict[str, Any]) -> list[dict[str, Any]]:
    """Netlist connections in the normalized form of schematic.normalize_connections plus `net` (raw field or None)."""
    from .schematic import normalize_connections

    raw = nl.get("connections") or []
    out = []
    for c in normalize_connections(nl):
        r = raw[c["i"]]
        out.append({**c, "net": r.get("net") if isinstance(r, dict) else None})
    return out


# --- netlist ids in the GDS ---------------------------------------------------------------------------------------
def withheld_bridges(top, x) -> tuple[list[set[int]], int, set[int]]:
    """Island sets bridged by withheld netlist parts, for the metal split rule of checks.py: the drawn ends (terminals
    on a conductor) of the electrical connections that run through one withheld instance with one `net:` value are one
    node, since the part between them is described but not drawn. Withheld-to-withheld connections of the same net
    chain. Connections without `net:` bridge nothing; an end without a terminal is not guessed. Returns (island sets
    with 2+ islands, number of bridging withheld parts, id() of every terminal that is the drawn end of such a
    connection: its metal continues through the withheld part, so it is not an OPEN terminal); ([], 0, set()) without
    a netlist registry."""
    try:
        nl, _, _ = netlist_for(top)
    except ValueError:
        return [], 0, set()
    if nl is None:
        return [], 0, set()
    insts = {i["id"]: i for i in nl.get("instances") or [] if isinstance(i, dict) and "id" in i}
    withheld = {k for k, i in insts.items() if i.get("withheld")}
    if not withheld:
        return [], 0, set()
    conns = [c for c in connections(nl) if c["kind"] == "electrical" and isinstance(c["net"], str) and c["net"]]
    term = {}
    for tm in x.terminals:
        for apath, aport in tm.alias_at:
            term[apath, aport] = tm
    drawn = {c[k] for c in conns for k in ("from", "to") if c[k] not in withheld}
    placed = place_ids(top, {i for i in drawn if i in insts})
    parent: dict[tuple[str, str], tuple[str, str]] = {}

    def find(k: tuple[str, str]) -> tuple[str, str]:
        parent.setdefault(k, k)
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    cids: dict[tuple[str, str], set[int]] = defaultdict(set)
    ends_t: set[int] = set()
    for c in conns:
        ends = ((c["from"], c["from_port"]), (c["to"], c["to_port"]))
        held = [i for i, _ in ends if i in withheld]
        if not held:
            continue
        if len(held) == 2:
            parent[find((held[0], c["net"]))] = find((held[1], c["net"]))
            continue
        inst, port = next(e for e in ends if e[0] not in withheld)
        if not port or len(placed.get(inst, [])) != 1:
            continue
        tm = term.get((placed[inst][0].path, port))
        if tm is not None and tm.cid is not None:
            cids[(held[0], c["net"])].add(tm.cid)
            ends_t.add(id(tm))
    groups: dict[tuple[str, str], set[int]] = defaultdict(set)
    parts: dict[tuple[str, str], set[str]] = defaultdict(set)
    for k, s in cids.items():
        groups[find(k)] |= s
        parts[find(k)].add(k[0])
    out = [s for s in groups.values() if len(s) > 1]
    n_parts = len({p for k, s in groups.items() if len(s) > 1 for p in parts[k]})
    return out, n_parts, ends_t


@dataclass
class Placed:
    id: str
    path: tuple[str, ...]      # instance path, checks.py naming (name, else <cell>#k; [j] per array element)
    trans: kdb.ICplxTrans      # cell -> checked top (dbu)
    ci: int


def place_ids(top, ids: set[str]) -> dict[str, list[Placed]]:
    """Occurrences of the netlist ids: instance name (case-insensitive), else the instance path joined with "_".
    Only subtrees holding a named instance are walked."""
    ly = top.kcl.layout
    low = {i.lower(): i for i in ids}
    named: dict[int, bool] = {}

    def has_named(ci: int) -> bool:
        if ci not in named:
            named[ci] = False
            c = ly.cell(ci)
            named[ci] = any(inst.property(PROPID.NAME) is not None for inst in c.each_inst()) or any(
                has_named(k) for k in c.each_child_cell())
        return named[ci]

    leaf: dict[str, list[Placed]] = defaultdict(list)
    joined: dict[str, list[Placed]] = defaultdict(list)

    def walk(c: kdb.Cell, t: kdb.ICplxTrans, path: tuple[str, ...]) -> None:
        seen: dict[int, int] = {}
        for inst in c.each_inst():
            ci = inst.cell_index
            nm = inst.property(PROPID.NAME)
            if nm is None:
                k = seen[ci] = seen.get(ci, -1) + 1
            sub = has_named(ci)
            if nm is None and not sub:
                continue
            base = str(nm) if nm is not None else f"{inst.cell.name}#{k}"
            ts = list(inst.cell_inst.each_cplx_trans())
            for j, tt in enumerate(ts):
                p = (*path, base + (f"[{j}]" if len(ts) > 1 else ""))
                tr = t * tt
                if nm is not None and str(nm).lower() in low:
                    leaf[low[str(nm).lower()]].append(Placed(low[str(nm).lower()], p, tr, ci))
                jk = "_".join(p).lower()
                if len(p) > 1 and "#" not in jk and jk in low:
                    joined[low[jk]].append(Placed(low[jk], p, tr, ci))
                if sub:
                    walk(inst.cell, tr, p)

    walk(top.kdb_cell, kdb.ICplxTrans(), ())
    return {i: (leaf.get(i) or joined.get(i) or []) for i in ids if leaf.get(i) or joined.get(i)}


def _dpt(p: kdb.DPoint, dbu: float) -> kdb.Point:
    return kdb.Point(round(p.x / dbu), round(p.y / dbu))


def _dir(angle: float) -> kdb.DVector:
    return kdb.DVector(math.cos(math.radians(angle)), math.sin(math.radians(angle)))


class Pieces:
    """Merged polygons of a region with a bbox index for point lookup."""

    def __init__(self, reg: kdb.Region):
        self.polys = list(reg.merged().each())
        self.bb = np.array([[p.bbox().left, p.bbox().bottom, p.bbox().right, p.bbox().top] for p in self.polys],
                           dtype=np.int64).reshape(-1, 4)
        self._reg: kdb.Region | None = None
        self.key = {(p.bbox().left, p.bbox().bottom, p.bbox().right, p.bbox().top, p.area()): k
                    for k, p in enumerate(self.polys)}

    def at(self, q: kdb.Point) -> int | None:
        if not len(self.bb):
            return None
        b = self.bb
        cand = np.nonzero((b[:, 0] <= q.x) & (q.x <= b[:, 2]) & (b[:, 1] <= q.y) & (q.y <= b[:, 3]))[0]
        for k in cand:
            if self.polys[k].inside(q):
                return int(k)
        return None

    def touching(self, reg: kdb.Region) -> set[int]:
        """Pieces that interact with reg."""
        if self._reg is None:
            self._reg = kdb.Region()
            for poly in self.polys:
                self._reg.insert(poly)
        out = set()
        for p in self._reg.interacting(reg).each():
            k = self.key.get((p.bbox().left, p.bbox().bottom, p.bbox().right, p.bbox().top, p.area()))
            if k is not None:
                out.add(k)
        return out


# --- conn: optical connections ------------------------------------------------------------------------------------
@dataclass
class Dev:
    id: str
    pl: Placed
    ports: dict[str, tuple[kdb.DPoint, float]] = field(default_factory=dict)  # optical port -> (world um, angle)


Sig = tuple[tuple[tuple[str, ...], ...], int]  # (port groups on one core piece, core pieces touching no port)


def _fmt(ports: Any) -> str:
    s = sorted(ports)
    return ", ".join(s[:6]) + (f" (+{len(s) - 6})" if len(s) > 6 else "")


def _groups_str(sig: Sig) -> str:
    g, free = sig
    return "[" + ", ".join("[" + ", ".join(x) + "]" for x in g) + "]" + (f" + {free} core pieces off every port"
                                                                           if free else "")


def _occurrences(ly: kdb.Layout, top_ci: int) -> Counter[int]:
    """Number of placements of each cell under the top (array elements counted)."""
    occ: Counter[int] = Counter({top_ci: 1})
    for ci in ly.each_cell_top_down():
        n = occ.get(ci, 0)
        if not n:
            continue
        for inst in ly.cell(ci).each_inst():
            occ[inst.cell_index] += n * inst.cell_inst.size()
    return occ


def _regex(v: str) -> re.Pattern:
    return re.compile(v)


def optical_report(top, cfg: dict) -> tuple[list[str], list[str]]:
    """Return (issues, info). See module doc (conn)."""
    nl, note, bad = netlist_for(top)
    if nl is None:
        return ([f"conn TOP: {note}; set lvs.yaml top_cell or check the right GDS"] if bad else []), [f"conn: {note}"]
    cc = (cfg.get("conn") or {})
    lays = list(cc.get("layers") or ["WG"])
    kind_allow = [(_regex(e["ids"]), e) for e in (cc.get("kind_allow") or [])]
    ka_used = [0] * len(kind_allow)
    kind_rules = list(cc.get("kinds") or [])
    kr_used = [0] * len(kind_rules)
    ly = top.kcl.layout
    dbu = ly.dbu
    kcl = top.kcl
    lis = [li for li in (ly.find_layer(*layer(n)) for n in lays) if li is not None]
    insts = {x["id"]: x for x in nl.get("instances") or [] if isinstance(x, dict) and "id" in x}
    withheld = {k for k, x in insts.items() if x.get("withheld")}
    conns = connections(nl)
    opt = [c for c in conns if c["kind"] == "optical"]
    vias = {c["via"] for c in conns if c["via"]}
    placed = place_ids(top, set(insts) - withheld)
    issues: list[str] = []
    counts: Counter[str] = Counter()
    # a via named by two connections (one drawn route cannot be both)
    for w, n in sorted(Counter(c["via"] for c in opt if c["via"]).items()):
        if n > 1:
            counts["via"] += 1
            issues.append(f"conn VIA: {w} is the via of {n} netlist connections")
    # netlist ids of optical connections that the GDS does not draw
    used_ids = {c[k] for c in opt for k in ("from", "to", "via") if c[k]}
    missing = sorted(i for i in used_ids if i in insts and i not in withheld and i not in placed)
    if placed or not used_ids:
        for i in missing[:MAX_LIST]:
            counts["missing"] += 1
            issues.append(f"conn MISSING: {i} ({insts[i].get('category')} / {insts[i].get('symbol', 'box')}) is in "
                          f"{sum(1 for c in opt if i in (c['from'], c['to'], c['via']))} optical connections and not "
                          "drawn (no instance of that name or joined path in the GDS)")
        if len(missing) > MAX_LIST:
            counts["missing"] += 1
            issues.append(f"conn MISSING: {len(missing) - MAX_LIST} more netlist ids not drawn: {missing[MAX_LIST:][:6]}")
    elif missing:
        return [], [f"conn: none of the {len(used_ids)} netlist ids of the optical connections is named in the GDS "
                    "(no instance names), not checked"]
    single = {k: v[0] for k, v in placed.items() if len(v) == 1}
    multi = sorted(k for k, v in placed.items() if len(v) > 1)
    # containers: a placed id whose occurrence holds another placed id (prefix set of the placed paths)
    pre = {pl.path[:n] for pl in single.values() for n in range(1, len(pl.path))}
    holder = {k for k, pl in single.items() if pl.path in pre}
    devs: dict[str, Dev] = {}
    for k, pl in single.items():
        if k in vias or k in holder:
            continue
        d = Dev(k, pl)
        dt = kdb.DCplxTrans(pl.trans.mag, pl.trans.angle, pl.trans.is_mirror(), pl.trans.disp.x * dbu,
                            pl.trans.disp.y * dbu)
        for p in kcl[pl.ci].ports:
            if p.port_type in OPTICAL_TYPES:
                t = dt * p.dcplx_trans
                d.ports[p.name] = (t.disp.to_p(), t.angle % 360)
        devs[k] = d
    any_ports = any(d.ports for d in devs.values())
    creg: dict[int, kdb.Region] = {}

    def cell_reg(ci: int) -> kdb.Region:
        if ci not in creg:
            r = kdb.Region()
            for li in lis:
                r += kdb.Region(ly.cell(ci).begin_shapes_rec(li))
            creg[ci] = r
        return creg[ci]

    # wire = the core outside the device cells (hierarchical walk with the device cells unselected when every
    # placement of the cell is a device); a device cell also placed as a non-device is subtracted as placed. A route
    # overlapping a device core keeps that overlap (no chip-level boolean with the large device cores: minutes on
    # a spiral array)
    occ = _occurrences(ly, top.kdb_cell.cell_index())
    dev_ci = Counter(d.pl.ci for d in devs.values())
    excl = [ci for ci, n in dev_ci.items() if n == occ.get(ci, 0)]
    it = kdb.RecursiveShapeIterator(ly, top.kdb_cell, lis)
    if excl:
        it.unselect_cells(excl)
    wire_reg = kdb.Region(it)
    excl_set = set(excl)
    rest = kdb.Region()
    for d in devs.values():
        if d.pl.ci not in excl_set:
            rest += cell_reg(d.pl.ci).transformed(d.pl.trans)
    wire = Pieces(wire_reg - rest if not rest.is_empty() else wire_reg)
    # device kinds: the device's own core pieces, ports probed EPS_UM inside
    sig_of: dict[int, Sig] = {}

    def signature(ci: int) -> Sig:
        if ci not in sig_of:
            pc = Pieces(cell_reg(ci))
            grp: dict[Any, list[str]] = defaultdict(list)
            for p in kcl[ci].ports:
                if p.port_type not in OPTICAL_TYPES:
                    continue
                t = p.dcplx_trans
                k = pc.at(_dpt(t.disp.to_p() - _dir(t.angle) * EPS_UM, dbu))
                grp[k if k is not None else ("none", p.name)].append(p.name)
            hit = {k for k in grp if not isinstance(k, tuple)}
            sig_of[ci] = (tuple(sorted(tuple(sorted(g)) for g in grp.values())), len(pc.polys) - len(hit))
        return sig_of[ci]

    # nodes: wire piece outside each device port, else a device port mated at the same point
    node: dict[tuple[str, str], Any] = {}
    at_pos: dict[tuple[int, int], list[tuple[str, str, float]]] = defaultdict(list)
    for d in devs.values():
        for pn, (xy, ang) in d.ports.items():
            at_pos[(round(xy.x / dbu), round(xy.y / dbu))].append((d.id, pn, ang))
    for d in devs.values():
        for pn, (xy, ang) in d.ports.items():
            k = wire.at(_dpt(xy + _dir(ang) * EPS_UM, dbu))
            if k is not None:
                node[d.id, pn] = ("w", k)
                continue
            key = (round(xy.x / dbu), round(xy.y / dbu))
            mates = [(i, q) for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2)
                     for i, q, an in at_pos.get((key[0] + a, key[1] + b), [])
                     if i != d.id and abs((ang - an) % 360 - 180) < 1]
            if mates:
                node[d.id, pn] = ("m", min([(d.id, pn), *mates]))
            else:
                node[d.id, pn] = None
    members: dict[Any, set[tuple[str, str]]] = defaultdict(set)
    for kp, nd in node.items():
        if nd is not None:
            members[nd].add(kp)
    explained: dict[Any, list[int]] = defaultdict(list)  # node -> connections whose ends lie on it
    port_in_conn: set[tuple[str, str]] = set()
    px = _pxf()
    frame = None

    def where(d: str, pn: str) -> str:
        xy = devs[d].ports[pn][0]
        return px(xy.x, xy.y)

    def ends_str(c: dict[str, Any]) -> str:
        a = c["from"] + (f".{c['from_port']}" if c["from_port"] else "")
        b = c["to"] + (f".{c['to_port']}" if c["to_port"] else "")
        return f"{a} -> {b}" + (f" (via {c['via']})" if c["via"] else "")

    def reach(nd: Any) -> str:
        return _fmt(f"{i}.{p}" for i, p in members.get(nd, set()))

    def drawn_parent(i: str) -> str | None:
        """The nearest drawn device among the `parent` chain of a withheld instance (a part drawn as its parent)."""
        seen = set()
        while i in insts and i not in seen:
            seen.add(i)
            i = insts[i].get("parent")
            if i in devs:
                return i
        return None

    def parent_port(child: str, par: str) -> tuple[str | None, str]:
        """The one parent port a withheld child stands for: netlist `parent_port`, else the parent's optical port
        nearest the centre of the child's bbox_px; None without either."""
        nonlocal frame
        x = insts[child]
        if x.get("parent_port"):
            return str(x["parent_port"]), "parent_port"
        bb = x.get("bbox_px")
        if not bb or not devs[par].ports:
            return None, ""
        if frame is None:
            frame = active().frame
        cx, cy = frame.px_to_um((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
        pn = min(devs[par].ports, key=lambda n: (devs[par].ports[n][0].x - cx) ** 2 + (devs[par].ports[n][0].y - cy) ** 2)
        return pn, "nearest"

    for c in opt:
        ends = []
        skip = None
        to_withheld = False
        unmapped = False
        for inst, port in ((c["from"], c["from_port"]), (c["to"], c["to_port"])):
            if inst in withheld:
                par = drawn_parent(inst)
                if par is None:
                    to_withheld = True
                    continue
                pp, how = parent_port(inst, par)
                if pp is None:  # the connection only explains the parent's node (join check), it is not checked
                    unmapped = True
                    inst, port = par, None
                else:
                    inst, port = par, pp
                    counts[f"part_{how}"] += 1
            if inst in multi or inst not in placed:
                skip = f"{inst} not drawn once"
                break
            if inst not in devs:
                skip = f"{inst} is a {'via' if inst in vias else 'container'}, not a device"
                break
            if not devs[inst].ports:
                if any_ports and port is not None:
                    counts["port"] += 1
                    issues.append(f"conn PORT: connection {ends_str(c)}: {inst} has no optical ports in the GDS")
                    skip = "port"
                else:
                    skip = f"{inst} has no optical ports in the GDS"  # a GDS without port metadata
                    counts["noports"] += 1
                break
            if port is not None and port not in devs[inst].ports:
                counts["port"] += 1
                issues.append(f"conn PORT: connection {ends_str(c)}: {inst} has no optical port {port!r} in the GDS "
                              f"(drawn optical ports: {_fmt(devs[inst].ports)})")
                skip = "port"
                break
            ends.append((inst, port))
        if skip is not None:
            if skip != "port":
                counts["skipped"] += 1
            continue
        if not ends:
            counts["undrawn"] += 1
            continue
        for e in ends:
            if e[1] is not None:
                port_in_conn.add(e)
        fixed = [node[e] for e in ends if e[1] is not None]
        loose = [e[0] for e in ends if e[1] is None]
        if fixed:
            cand = set(fixed)
        else:
            cand = {node[loose[0], pn] for pn in devs[loose[0]].ports} - {None}
        for inst in loose:
            cand &= {node[inst, pn] for pn in devs[inst].ports}
            for pn in devs[inst].ports:
                if node[inst, pn] in cand:
                    port_in_conn.add((inst, pn))
        cand.discard(None)
        if unmapped:
            counts["part_unmapped"] += 1
            if len(cand) == 1:
                explained[next(iter(cand))].append(c["i"])
            continue
        drawn_via = c["via"] and c["via"] not in withheld
        if to_withheld and not drawn_via and len(fixed) == 1 and fixed[0] is None and not loose:
            counts["to_withheld"] += 1  # a drawn end abutting a withheld component: nothing drawn between them
            continue
        if len(cand) != 1 or (fixed and None in fixed):
            counts["open"] += 1
            if len(fixed) == 2 and None not in fixed:
                why = f"drawn ends on different waveguides ({ends_str(c).split(' -> ')[0]} reaches {reach(fixed[0])}; " \
                      f"the other end reaches {reach(fixed[1])})"
            elif fixed and None in fixed:
                bad_e = [f"{i}.{p}" for (i, p) in ends if p is not None and node[i, p] is None]
                why = f"nothing drawn outside {', '.join(bad_e)} (no waveguide, no mated port)"
            else:
                why = "the drawn ends share no waveguide"
            e0 = next(((i, p) for i, p in ends if p is not None), None)
            issues.append(f"conn OPEN: connection {ends_str(c)}: {why}"
                          + (f" at {where(*e0)}" if e0 else ""))
            continue
        nd = next(iter(cand))
        explained[nd].append(c["i"])
        # via: the drawn via lies on this wire piece only
        w = c["via"]
        if w and w not in withheld and w in single:
            pl = single[w]
            ks: set[int] = set()
            dt = kdb.DCplxTrans(pl.trans.mag, pl.trans.angle, pl.trans.is_mirror(), pl.trans.disp.x * dbu,
                                pl.trans.disp.y * dbu)
            ops = [p for p in kcl[pl.ci].ports if p.port_type in OPTICAL_TYPES]
            for p in ops:
                t = dt * p.dcplx_trans
                k = wire.at(_dpt(t.disp.to_p() - _dir(t.angle) * EPS_UM, dbu))
                if k is not None:
                    ks.add(k)
            if not ops:
                ks = wire.touching(cell_reg(pl.ci).transformed(pl.trans))
            if not ks:
                counts["via_unchecked"] += 1
            elif nd[0] != "w" or ks != {nd[1]}:
                counts["via"] += 1
                other = [k for k in ks if ("w", k) != nd]
                on = "; ".join(f"the waveguide reaching {reach(('w', k))}" for k in other[:2]) or "no wire piece"
                issues.append(f"conn VIA: {w} is drawn on {on}; the netlist puts it on connection {ends_str(c)}"
                              + (f" (which reaches {reach(nd)})" if nd in members else ""))
    # drawn joins: every node that holds 2+ device ports must be one connection's node and hold only its ports
    for nd, mem in sorted(members.items(), key=lambda kv: sorted(kv[1])):
        if len(mem) < 2:
            continue
        exp = explained.get(nd, [])
        extra = sorted(m for m in mem if m not in port_in_conn or not exp)
        if len(exp) > 1:
            counts["join"] += 1
            i0, p0 = sorted(mem)[0]
            issues.append(f"conn JOIN: one drawn waveguide joins {reach(nd)}, which the netlist splits into "
                          f"{len(exp)} connections, at {where(i0, p0)}")
        elif extra or not exp:
            counts["join"] += 1
            i0, p0 = (extra or sorted(mem))[0]
            issues.append(f"conn JOIN: drawn waveguide joins {reach(nd)}; "
                          + (f"{_fmt(f'{i}.{p}' for i, p in extra)} not in the netlist connection there"
                             if exp else "no netlist connection joins them") + f", at {where(i0, p0)}")
    # device kinds. Absolute: a conn.kinds rule (symbol / category, groups, free_pieces) or the built-in crossing
    # rule (all optical ports on one core piece, nothing else) on every member. Relative, for kinds without a rule:
    # equal grouping per (category, symbol, optical ports), minority reported.
    kinds: dict[tuple, dict[Sig, list[str]]] = defaultdict(lambda: defaultdict(list))
    ruled: dict[tuple, list[str]] = defaultdict(list)
    n_kind = 0

    def rule_for(x: dict[str, Any]) -> tuple[int | None, Sig | None, str]:
        for k, r in enumerate(kind_rules):
            if all(x.get(f, "box" if f == "symbol" else None) == r[f] for f in ("symbol", "category") if f in r):
                g = tuple(sorted(tuple(sorted(str(p) for p in grp)) for grp in r["groups"]))
                return k, (g, int(r["free_pieces"])) if "free_pieces" in r else (g, -1), f"conn.kinds[{k}]"
        if x.get("symbol") == "crossing" or x.get("category") == "crossing":
            return None, None, "built-in crossing rule"
        return None, None, ""

    for d in devs.values():
        if not d.ports:
            continue
        hit = next((k for k, (rx, _) in enumerate(kind_allow) if rx.fullmatch(d.id)), None)
        if hit is not None:
            ka_used[hit] += 1
            continue
        x = insts[d.id]
        sig = signature(d.pl.ci)
        k, want, src = rule_for(x)
        if src:
            if k is not None:
                kr_used[k] += 1
            if want is None:  # crossing: every optical port on one piece, no other piece
                want = ((tuple(sorted(d.ports)),), 0)
            ok = sig[0] == want[0] and (want[1] < 0 or sig[1] == want[1])
            ruled[(src, x.get("category"), x.get("symbol", "box"))].append(d.id)
            if not ok:
                n_kind += 1
                if n_kind <= MAX_LIST:
                    pn0 = sorted(d.ports)[0]
                    exp_s = _groups_str((want[0], max(want[1], 0))) + (" (free pieces not set)" if want[1] < 0 else "")
                    issues.append(f"conn KIND: {d.id} ({x.get('category')} / {x.get('symbol', 'box')}) joins its "
                                  f"optical ports as {_groups_str(sig)} by its drawn core; {src} expects {exp_s}, at "
                                  f"{where(d.id, pn0)}")
            continue
        if len(d.ports) < 2:
            continue
        kinds[(x.get("category"), x.get("symbol", "box"), tuple(sorted(d.ports)))][sig].append(d.id)
    if n_kind > MAX_LIST:
        issues.append(f"conn KIND: {n_kind - MAX_LIST} more devices unlike their kind rule")
    for (cat, sym, _pn), sigs in sorted(kinds.items(), key=lambda kv: str(kv[0])):
        if len(sigs) < 2:
            continue
        ranked = sorted(sigs.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        main_sig, main_ids = ranked[0]
        tie = len(ranked[1][1]) == len(main_ids)
        for sig, ids in ranked[1:]:
            for i in sorted(ids)[:MAX_LIST]:
                n_kind += 1
                pn0 = sorted(devs[i].ports)[0]
                issues.append(f"conn KIND: {i} ({cat} / {sym}) joins its optical ports as {_groups_str(sig)} by its "
                              f"drawn core; {len(main_ids)} of {sum(len(v) for v in sigs.values())} {cat} / {sym} "
                              f"devices join them as {_groups_str(main_sig)}{' (tie)' if tie else ''}, at "
                              f"{where(i, pn0)}")
            if len(ids) > MAX_LIST:
                issues.append(f"conn KIND: {len(ids) - MAX_LIST} more {cat} / {sym} devices join their ports as "
                              f"{_groups_str(sig)}")
    n_nodes = sum(1 for m in members.values() if len(m) >= 2)
    stub = sum(1 for kp, nd in node.items() if (nd is None or len(members[nd]) == 1) and kp not in port_in_conn)
    info = [f"conn: {len(opt)} optical connections; {len(devs)} devices ({sum(len(d.ports) for d in devs.values())} "
            f"optical ports), {len(vias)} via waveguides, {len(wire.polys)} wire pieces on {lays}; {n_nodes} drawn "
            f"nodes with 2+ device ports; findings: missing {counts['missing']}, port {counts['port']}, open "
            f"{counts['open']}, via {counts['via']}, join {counts['join']}, kind {n_kind}; not checked: "
            f"{counts['undrawn']} connections with no drawn end, {counts['skipped']} with an end not drawn once, not a "
            f"device or without GDS ports ({counts['noports']} without ports), {counts['part_unmapped']} with a "
            f"withheld end whose parent port is unknown, {counts['via_unchecked']} vias off the wire, "
            f"{counts['to_withheld']} drawn ends abutting a withheld end; withheld ends checked as one port of their "
            f"drawn parent: {counts['part_parent_port']} by parent_port, {counts['part_nearest']} by the nearest "
            f"port; {stub} device ports outside every connection and on no shared node (open or stub ends)"]
    if multi:
        info.append(f"conn: {len(multi)} ids drawn more than once (not checked here; strict LVS export fails them): "
                    f"{multi[:6]}")
    info.append("conn: device kinds checked by a rule: "
                + (", ".join(f"{k[1]}/{k[2]} {len(v)} ({k[0]})" for k, v in sorted(ruled.items())) or "none")
                + f"; compared among members: {len(kinds)}; "
                + ", ".join(f"{k[0]}/{k[1]} {sum(len(v) for v in s.values())}" for k, s in list(kinds.items())[:10]))
    for k, (_rx, e) in enumerate(kind_allow):
        info.append(f"exception conn.kind_allow {e['ids']!r}: used {ka_used[k]}x")
        if not ka_used[k]:
            info.append(f"WARNING exception conn.kind_allow {e['ids']!r} matched nothing (stale entry?)")
    for k, r in enumerate(kind_rules):
        info.append(f"rule conn.kinds[{k}] {({f: r[f] for f in ('symbol', 'category') if f in r})}: used {kr_used[k]}x")
        if not kr_used[k]:
            info.append(f"WARNING rule conn.kinds[{k}] matched no device (stale entry?)")
    return issues, info


def _pxf():
    from .checks import _px

    return _px


# --- nets: electrical connections ---------------------------------------------------------------------------------
def net_report(top, cfg: dict, flat_names: bool = False) -> tuple[list[str], list[str]]:
    """Return (issues, info). See module doc (nets)."""
    from .checks import LABEL_LAYER_SEP, _ctx, _px

    nl, note, bad = netlist_for(top)
    if nl is None:
        return ([f"nets TOP: {note}; set lvs.yaml top_cell or check the right GDS"] if bad else []), [f"nets: {note}"]
    insts = {x["id"]: x for x in nl.get("instances") or [] if isinstance(x, dict) and "id" in x}
    withheld = {k for k, x in insts.items() if x.get("withheld")}
    conns = [c for c in connections(nl) if c["kind"] == "electrical"]
    listed = None
    if "nets" in nl:
        listed = set()
        for e in nl.get("nets") or []:
            n = e if isinstance(e, str) else (e.get("name") if isinstance(e, dict) else None)
            if isinstance(n, str):
                listed.add(n.split(LABEL_LAYER_SEP, 1)[0])
    if not conns:
        return [], ["nets: no electrical connections in the netlist"]
    x = _ctx(top, flat_names)
    names_on: dict[int, set[str]] = defaultdict(set)
    for n, p, lay in x.labels:
        cid, _ = x.probe(p, lay)
        if cid is not None:
            names_on[cid].add(n)
    term = {}
    for tm in x.terminals:
        for apath, aport in tm.alias_at:
            term[apath, aport] = tm
    ids = {c[k] for c in conns for k in ("from", "to", "via") if c[k]} - withheld
    placed = place_ids(top, {i for i in ids if i in insts})

    def bare(n: str) -> str:
        return n.rsplit("/", 1)[-1] if flat_names else n

    issues: list[str] = []
    cnt: Counter[str] = Counter()

    def ends_str(c: dict[str, Any]) -> str:
        a = c["from"] + (f".{c['from_port']}" if c["from_port"] else "")
        b = c["to"] + (f".{c['to_port']}" if c["to_port"] else "")
        return f"{a} -> {b}" + (f" (via {c['via']})" if c["via"] else "")

    ly = top.kcl.layout
    dbu = ly.dbu
    lab_bb = {cid: x.island_bbox(cid)[0] for cid in names_on}
    inst_metal: dict[str, dict[str, kdb.Region]] = {}

    def touching(inst: str) -> tuple[set[int], kdb.DPoint | None]:
        """Labelled islands that touch the drawn conductors of an instance (an end without a terminal: its port is
        not in the GDS cell or not on a conductor), and a point of the instance."""
        pl = placed[inst][0]
        if inst not in inst_metal:
            d = {}
            for n in x.conductors:
                li = ly.find_layer(*layer(n))
                d[n] = (kdb.Region(ly.cell(pl.ci).begin_shapes_rec(li)).transformed(pl.trans).merged()
                        if li is not None else kdb.Region())
            inst_metal[inst] = d
        d = inst_metal[inst]
        bb = kdb.Box()
        for r in d.values():
            bb += r.bbox()
        if bb.empty():
            return set(), None
        dbb = bb.to_dtype(dbu)
        out = set()
        for cid, ib in lab_bb.items():
            if not ib.overlaps(dbb.enlarged(EPS_UM, EPS_UM)):
                continue
            if any(not d[n].is_empty() and not x.island(cid, n).interacting(d[n]).is_empty() for n in x.conductors):
                out.add(cid)
        return out, dbb.center()

    nometal: list[str] = []
    for c in conns:
        net = c["net"]
        if net is not None and (not isinstance(net, str) or not net):
            cnt["name"] += 1
            issues.append(f"nets NAME: connection {ends_str(c)}: net must be a net name, got {net!r}")
            continue
        if net is not None and listed is not None and net not in listed:
            cnt["name"] += 1
            issues.append(f"nets NAME: connection {ends_str(c)}: net {net!r} is not in the netlist nets list")
        # ends: (label, islands, point, by terminal)
        got: list[tuple[str, set[int], kdb.DPoint, bool]] = []
        ambiguous = []
        for inst, port in ((c["from"], c["from_port"]), (c["to"], c["to_port"])):
            if inst in withheld:
                cnt["end_withheld"] += 1
                continue
            if len(placed.get(inst, [])) != 1:
                cnt["end_undrawn"] += 1
                continue
            tm = term.get((placed[inst][0].path, port)) if port else None
            if tm is not None and tm.cid is not None:
                got.append((f"{inst}.{port}", {tm.cid}, tm.xy, True))
                cnt["end_terminal"] += 1
                continue
            cids, pt = touching(inst)
            end = f"{inst}.{port}" if port else inst
            if pt is None:
                cnt["end_nometal"] += 1
                nometal.append(end)
            elif len(cids) > 1:
                ambiguous.append((end, cids, pt))
            else:
                got.append((f"{inst} (no terminal at {port or 'its port'}: metal of the instance)", cids, pt, False))
                cnt["end_instance"] += 1
        if ambiguous:
            cnt["ambiguous"] += 1
            e, cids, pt = ambiguous[0]
            on = sorted(set().union(*(names_on.get(k, set()) for k in cids)))
            issues.append(f"nets AMBIGUOUS: electrical connection {ends_str(c)}: {e} has no terminal (no electrical "
                          f"port on its metal) and its metal touches {len(cids)} labelled islands {on[:4]}; give the "
                          f"cell a port at that end, at {_px(pt.x, pt.y)}")
            continue
        if c["via"] and c["via"] not in withheld and len(placed.get(c["via"], [])) == 1:
            pv = placed[c["via"]][0].path
            vts = {id(tm): tm for (pth, _), tm in term.items() if pth == pv and tm.cid is not None}
            for tm in vts.values():
                got.append((f"{c['via']}.{tm.port}", {tm.cid}, tm.xy, True))
        if not got:
            cnt["unchecked"] += 1
            continue
        labs = set().union(*(names_on.get(k, set()) for _, cids, _, _ in got for k in cids))
        if net is None:
            tcids = {next(iter(cids)) for _, cids, _, t in got if t}
            if listed is not None and labs:
                cnt["missing"] += 1
                issues.append(f"nets MISSING: electrical connection {ends_str(c)} has no `net:`; its metal carries "
                              f"{sorted(labs)[:4]} (the netlist lists nets: every labelled connection names its net)")
            elif len(tcids) > 1:
                cnt["split"] += 1
                p0 = got[0][2]
                issues.append(f"nets OPEN: electrical connection {ends_str(c)}: its drawn ends lie on {len(tcids)} "
                              f"unconnected metal islands, near {_px(p0.x, p0.y)}")
            else:
                cnt["ok_nonet"] += 1
            continue
        bad = [(e, cids, pt) for e, cids, pt, _ in got
               if not any(bare(net) in names_on.get(k, set()) for k in cids)]
        if bad:
            cnt["wrong"] += 1
            e, cids, pt = bad[0]
            on = sorted(set().union(*(names_on.get(k, set()) for k in cids)))
            issues.append(f"nets WRONG: electrical connection {ends_str(c)}: net {net!r}, but the metal at {e} "
                          f"carries {on[:4] if on else 'no NET_LABEL'}"
                          + (f" (and {len(bad) - 1} more ends)" if len(bad) > 1 else "")
                          + f", at {_px(pt.x, pt.y)}")
        else:
            cnt["ok"] += 1
    info = [f"nets: {len(conns)} electrical connections: {cnt['ok']} with `net:` on the labelled metal of every checked "
            f"end, {cnt['ok_nonet']} without `net:` on one island, {cnt['unchecked']} with no checked end; ends: "
            f"{cnt['end_terminal']} by terminal, {cnt['end_instance']} by the one labelled island of their instance's "
            f"metal (no terminal), not checked: {cnt['end_nometal']} on an instance without conductor metal, "
            f"{cnt['end_withheld']} withheld, {cnt['end_undrawn']} not drawn once; findings: wrong {cnt['wrong']}, "
            f"ambiguous {cnt['ambiguous']}, missing net {cnt['missing']}, open {cnt['split']}, name {cnt['name']}"]
    if nometal:
        info.append(f"nets: ends on instances without conductor metal (not checked): {_fmt(nometal)}")
    return issues, info
