"""Per-chip netlist (`netlist.yaml`, schema pic-netlist/2; /1 files are read with the same rules) -> LVS registry and
gdsjam schematic block.

The netlist is the schematic source of truth for a reconstructed chip: blocks (subsystems), instances (components,
id = GDS instance name), ports, connections, optional placement hints and picture boxes. It replaces the hand-traced
blog map registry and its JavaScript schematic generator used for the Infinera chip, so no node run is needed.

netlist.yaml (every block / instance / connection carries `source`, a provenance tag, see CONVENTIONS.md; `[paper ...]`
needs a page locator `p.N`, `[assumed]` needs its reason):

    schema: pic-netlist/2
    chip: {id: <root hierarchy id, normally the GDS top cell>, name: <display name>}
    categories:                      # C4 categories; `wg` (or any listed in lvs.yaml wire_categories) for waveguides
      soa: {name: SOA, color: "#ffd740", desc: "..."}
    blocks:                          # subsystems, in display order (top to bottom in the schematic)
      - {id: boost, name: Booster SOAs, parent: null, color: "#...", desc: "...", source: "[paper: p.2 Fig. 1]",
         gds_path: [/boost]}         # gds_path: optional hierarchy layout block(s); short: optional label for
                                     # boxes and ports of hierarchical views (default: name)
    instances:
      - id: boost_soa1               # GDS instance name (leaf), or the instance path joined with "_" (joined id:
                                     # `<block instance>_<leaf>` for a leaf shared by repeated block copies);
                                     # letters, digits, _ and - (no dots); unique also ignoring case
        name: Booster SOA 1
        short: SOA1                  # label drawn in the schematic (default: id)
        category: soa
        block: boost
        symbol: amp                  # box amp splitter combiner mmi coupler mzi ring pd laser phase pad gc edge
                                     # terminator crossing awg (default box)
        ports: [o1, o2]              # optional; when given, connection ports are checked against it. Or groups:
                                     # {optical: [o1], electrical: [e1]} / {input: [...], array: [...]}. Port type:
                                     # optical / electrical keys, else the name (o.. optical, e.. electrical); an
                                     # electrical connection on an optical port (or the reverse) is an error
        parent: null                 # optional component parent (part of another instance)
        conf: L                      # optional: L = located on the picture, I = inferred
        source: "[paper: p.3 Fig. 2(a)]"
        desc: "..."
        labels: []
        at: [col, row]               # optional grid placement hint (overrides the automatic column / row)
        bbox_px: [x0, y0, x1, y1]    # optional picture box (image px) for the LVS geometry fallback
        gds_path: [/boost/soa1]      # optional explicit layout path(s) (alias stage)
        schematic: true              # false: listed in the manifest but not drawn
        count: 1                     # optional: physical components this entry stands for (aggregate entries)
        withheld: "<reason>"         # optional: described by the source but not drawn (plan view not fixed, not on
                                     # this wafer); LVS reports match none with the reason; no gds_path
    connections:                     # one optical port appears in at most one connection
      - {from: boost_soa1.o2, to: tree1.o1, via: wg_b1, kind: optical, note: "...", source: "[measured: ...]"}
      - [a.o2, b.o1]                 # short form
      - {from: pad1.e1, to: heat1.e1, kind: electrical, route: flow, source: "..."}
                                     # route: flow (electrical only, default absent): drawn left to right like an
                                     # optical connection (right side of `from` to left side of `to`, counts for the
                                     # columns and buses) instead of into the bottom of `to`; a drawing hint, the wire
                                     # stays electrical: dashed, never merged with an optical wire of the same pair
    stated_counts:                   # counts the paper states, checked against the instances (sum of `count`)
      arms: {count: 127, category: delay, source: "[paper: p.3]"}       # selector: category and / or ids (regex)
    nets:                            # optional expected electrical net names (NET_LABEL, instance-path qualified)
      - {name: mod1/ch1_electrode_upper, source: "[paper: p.5]"}
    schematic: {dx: 110, dy: 56, block_frames: true, title: true, views: false, pane: [540, 250], min_px: [9, 7]}
                                     # views: true = hierarchical schematic (gdsjam C4 amendment "schematic views"):
                                     # a root view of the top-level blocks and one view per block, opened from its
                                     # block item (build_views); use it above about 60 drawn instances or when the
                                     # flat view is beyond 1:3. Without it the flat output is unchanged. pane / min_px
                                     # (views only): fit target, text sizes chosen so main / secondary text reach
                                     # min_px css px with the view fitted into the pane
                                     # fit_ports: true (views only, default false): a port, block or label box is as
                                     # wide as the electrical wires entering its bottom side need (4 units each), and
                                     # the wires into other symbols are spaced to fit, so every wire ends on its box;
                                     # without it wires beyond the third into one port end beside it. Use it for new
                                     # chips; `wire_ends_off` counts such ends and the LVS export warns about them
                                     # clear_wires: true (views only, default false; replaces fit_ports): every view
                                     # is placed and routed by `clear_wires.py`: no wire through or along a foreign
                                     # box, symbol or name, no two wires on one line, every wire ends on the outline
                                     # of its own symbol; the LVS export reports what is left as strict findings. Use
                                     # it for new chips; about 40 wires per view at most (split larger blocks)

Repeated structures (127 arms, 4 channels): write netlist.yaml from a committed generator script in the chip folder
(`netlist_gen.py`, header "generated, do not edit"); there is no repeat construct in the schema.

Layout of the schematic: flow left to right; column = longest optical path from the sources (back edges ignored),
blocks stacked as horizontal bands in netlist order, rows inside a band ordered by the predecessors' rows; a tall
symbol (many ports) spans as many rows as its height needs, so band heights follow the symbols; `at` overrides. Fragments use only gdsjam's sanitize allowlist (g, path, rect, circle, ellipse, line, polyline, polygon,
text; no style, href, url, on*), devices and wires drawn with currentColor (the viewer sets the category color).

CLI (repository root):
    uv run python -m pic_layouts.harness.schematic NETLIST [--svg OUT.svg] [--json OUT.json] [--png OUT.png]
    (validates first; --png rasterizes the preview SVG with PyMuPDF, see write_png; with views, the root view goes to
    OUT and view <id> to OUT's stem + .<id>, e.g. out.row05.png; --clashes lists the misleading wires per view, see
    clear_wires.wire_clashes, for a netlist with or without `clear_wires`)
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

NETLIST_SCHEMA = "pic-netlist/2"
NETLIST_SCHEMAS = ("pic-netlist/1", "pic-netlist/2")  # /1 is read with the same rules (no new fields needed)
TAG_RE = re.compile(r"\[(paper|atlas|measured|estimate|assumed)\b")
PAPER_LOCATOR_RE = re.compile(r"\bp{1,2}\.\s?\d")  # p.3, pp.3-5, p. 3
ID_RE = re.compile(r"[A-Za-z0-9_\-]+")
SYMBOLS = ("box", "amp", "splitter", "combiner", "mmi", "coupler", "mzi", "ring", "pd", "laser", "phase", "pad",
           "gc", "edge", "terminator", "crossing", "awg")
SW = "1.3"            # stroke width of device outlines
LABEL_FILL = "#c8ccd4"  # fixed colour of block names and the title (no component, so no category colour)
FRAME_STROKE = "#5a6270"


# ------------------------------------------------------------------------------------------------------------------
# netlist loading and validation
def _endpoint(s: Any) -> tuple[str, str | None]:
    if not isinstance(s, str) or not s:
        raise ValueError(f"connection endpoint must be 'instance' or 'instance.port', got {s!r}")
    inst, _, port = s.partition(".")
    return inst, (port or None)


def normalize_connections(nl: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for i, c in enumerate(nl.get("connections") or []):
        if isinstance(c, list | tuple):
            if len(c) not in (2, 3):
                raise ValueError(f"connections[{i}]: short form is [from, to] or [from, to, note]")
            c = {"from": c[0], "to": c[1], **({"note": c[2]} if len(c) == 3 else {})}
        fi, fp = _endpoint(c.get("from"))
        ti, tp = _endpoint(c.get("to"))
        out.append({"i": i, "from": fi, "from_port": fp, "to": ti, "to_port": tp, "via": c.get("via"),
                    "kind": c.get("kind", "optical"), "note": c.get("note", ""), "source": c.get("source"),
                    "route": c.get("route"), "flow": c.get("kind", "optical") != "electrical" or c.get("route") == "flow"})
    return out


def _tag_issues(src: str) -> list[str]:
    """Provenance tag problems in one `source` string: no tag at all is a warning (returned with prefix 'warn:');
    `[paper ...]` without a page locator (`p.N`) and `[assumed]` without a reason are errors."""
    out: list[str] = []
    if not TAG_RE.search(src):
        return ["warn:source has no provenance tag ([paper|atlas|measured|estimate|assumed])"]
    for m in re.finditer(r"\[paper\b([^\]]*)\]", src):
        if not PAPER_LOCATOR_RE.search(m.group(1)):
            out.append(f"{m.group(0)!r} has no page locator ([paper: p.N Fig/Table ...])")
    for m in re.finditer(r"\[assumed\b([^\]]*)\]", src):
        inner = m.group(1).lstrip(":").strip()
        after = src[m.end():].split("[", 1)[0].strip(" ;,.")
        if not inner and not after:
            out.append("[assumed] without a reason (write `[assumed] <why>` or `[assumed: <why>]`)")
    return out


def _cycles(parent: dict[str, Any]) -> list[str]:
    """Ids that lie on a parent cycle (a -> b -> ... -> a)."""
    bad: set[str] = set()
    for start in parent:
        seen: list[str] = []
        cur: Any = start
        while cur is not None and cur in parent and cur not in seen:
            seen.append(cur)
            cur = parent[cur]
        if cur is not None and cur in seen:
            bad.update(seen[seen.index(cur):])
    return sorted(bad)


def port_type(inst: dict[str, Any], port: str) -> str | None:
    """'optical' | 'electrical' | None: from `ports: {optical: [...], electrical: [...]}` when given, else from the
    name (CONVENTIONS.md: optical o1, o_in, ...; electrical e1, e_rf1, ...)."""
    p = inst.get("ports")
    if isinstance(p, dict):
        for kind in ("optical", "electrical"):
            if port in (p.get(kind) or []):
                return kind
    if re.match(r"^o(\d|_|$)", port):
        return "optical"
    if re.match(r"^e(\d|_|$)", port):
        return "electrical"
    return None


def select_instances(nl: dict[str, Any], sel: dict[str, Any]) -> list[dict[str, Any]]:
    """Instances picked by a stated-count selector: `category` and / or `ids` (regex on the id, search)."""
    rx = re.compile(str(sel["ids"])) if sel.get("ids") else None
    return [x for x in nl.get("instances") or []
            if (sel.get("category") is None or x.get("category") == sel["category"])
            and (rx is None or rx.search(str(x.get("id"))))]


def stated_count_table(nl: dict[str, Any]) -> list[dict[str, Any]]:
    """[{kind, stated, found, source, ok}] for the netlist's `stated_counts` (found = sum of instance `count`)."""
    out = []
    for kind, sel in (nl.get("stated_counts") or {}).items():
        found = sum(int(x.get("count", 1)) for x in select_instances(nl, sel))
        out.append({"kind": kind, "stated": int(sel["count"]), "found": found, "source": str(sel.get("source", "")),
                    "selector": {k: sel[k] for k in ("category", "ids") if k in sel},
                    "ok": found == int(sel["count"])})
    return out


def net_names(nl: dict[str, Any]) -> list[str] | None:
    """Expected electrical net names (`nets:`), None when the netlist does not list them."""
    if "nets" not in nl:
        return None
    return [str(n["name"] if isinstance(n, dict) else n) for n in nl.get("nets") or []]


def validate_netlist(nl: dict[str, Any]) -> tuple[list[str], list[str]]:
    """(errors, warnings). Errors: schema, missing / duplicate / case-colliding / dotted ids, unknown references, block or
    instance parent cycles, an optical port in two connections, a connection kind that does not match its port type, a bad `route`,
    `[paper]` without a page locator, `[assumed]` without a reason, bad `withheld` / `count`, stated counts that the
    instances do not meet, malformed or duplicate `nets`. Warnings: a `source` without any provenance tag."""
    err: list[str] = []
    warn: list[str] = []
    if nl.get("schema") not in NETLIST_SCHEMAS:
        err.append(f"schema must be one of {NETLIST_SCHEMAS} (current {NETLIST_SCHEMA!r})")
    chip = nl.get("chip") or {}
    if not chip.get("id") or not chip.get("name"):
        err.append("chip.id and chip.name required")
    cats = nl.get("categories") or {}
    for k, v in cats.items():
        if not isinstance(v, dict) or not v.get("name") or not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v.get("color"))):
            err.append(f"categories.{k}: name and color #rrggbb required")
    blocks = nl.get("blocks") or []
    insts = nl.get("instances") or []
    ids: dict[str, str] = {str(chip.get("id")): "chip"}
    lower: dict[str, str] = {str(chip.get("id")).lower(): str(chip.get("id"))}

    def check_source(where: str, src: Any) -> None:
        for msg in _tag_issues(str(src or "")):
            if msg.startswith("warn:"):
                warn.append(f"{where}: {msg[5:]}")
            else:
                err.append(f"{where}: source {msg}")

    for kind, lst in (("blocks", blocks), ("instances", insts)):
        for j, x in enumerate(lst):
            xid = x.get("id")
            if not isinstance(xid, str) or not ID_RE.fullmatch(xid):
                err.append(f"{kind}[{j}].id {xid!r}: required, letters, digits, _ and - only (no dots)")
                continue
            if xid in ids:
                err.append(f"{kind}[{j}].id {xid!r} duplicates a {ids[xid]} id")
            elif xid.lower() in lower:
                err.append(f"{kind}[{j}].id {xid!r} differs only in case from {lower[xid.lower()]!r} (LVS matching "
                           "ignores case)")
            ids[xid] = kind
            lower.setdefault(xid.lower(), xid)
            if not x.get("name"):
                err.append(f"{kind}.{xid}: name required")
            check_source(f"{kind}.{xid}", x.get("source"))
    bids = {b["id"] for b in blocks if isinstance(b.get("id"), str)}
    for b in blocks:
        if "short" in b and (not isinstance(b["short"], str) or not b["short"].strip()):
            err.append(f"blocks.{b.get('id')}: short must be a non-empty label")
    for b in blocks:
        if b.get("parent") not in (None, *bids) or b.get("parent") == b.get("id"):
            err.append(f"blocks.{b.get('id')}: parent {b.get('parent')!r} is not another block")
    for c in _cycles({b["id"]: b.get("parent") for b in blocks if isinstance(b.get("id"), str)}):
        err.append(f"blocks.{c}: parent cycle")
    iid = {x["id"]: x for x in insts if isinstance(x.get("id"), str)}
    for c in _cycles({k: x.get("parent") for k, x in iid.items()}):
        err.append(f"instances.{c}: parent cycle")
    for x in insts:
        xid = x.get("id")
        if x.get("category") not in cats:
            err.append(f"instances.{xid}: category {x.get('category')!r} not in categories")
        if x.get("block") not in bids:
            err.append(f"instances.{xid}: block {x.get('block')!r} not in blocks")
        if x.get("parent") is not None and x.get("parent") not in iid:
            err.append(f"instances.{xid}: parent {x.get('parent')!r} not an instance")
        if x.get("symbol", "box") not in SYMBOLS:
            err.append(f"instances.{xid}: symbol {x.get('symbol')!r} not one of {', '.join(SYMBOLS)}")
        if x.get("conf") not in (None, "L", "I"):
            err.append(f"instances.{xid}: conf must be L or I")
        bb = x.get("bbox_px")
        if bb is not None and not (isinstance(bb, list) and len(bb) == 4 and bb[0] < bb[2] and bb[1] < bb[3]):
            err.append(f"instances.{xid}: bbox_px must be [x0, y0, x1, y1] with x0 < x1, y0 < y1")
        at = x.get("at")
        if at is not None and not (isinstance(at, list) and len(at) == 2):
            err.append(f"instances.{xid}: at must be [col, row]")
        if "withheld" in x:
            if not isinstance(x["withheld"], str) or not x["withheld"].strip():
                err.append(f"instances.{xid}: withheld must be a non-empty reason")
            if x.get("gds_path"):
                err.append(f"instances.{xid}: withheld instance with a gds_path (withheld means no layout)")
        if "count" in x and (isinstance(x["count"], bool) or not isinstance(x["count"], int) or x["count"] < 1):
            err.append(f"instances.{xid}: count must be an integer >= 1")
    try:
        conns = normalize_connections(nl)
    except ValueError as e:
        return err + [str(e)], warn
    used: dict[str, int] = defaultdict(int)
    for c in conns:
        for end, port in ((c["from"], c["from_port"]), (c["to"], c["to_port"])):
            if end not in iid:
                err.append(f"connections[{c['i']}]: {end!r} is not an instance")
                continue
            if port and iid[end].get("ports") and port not in _port_list(iid[end]):
                err.append(f"connections[{c['i']}]: {end}.{port} not in its ports {_port_list(iid[end])}")
            if port:
                pt = port_type(iid[end], port)
                if c["kind"] == "electrical" and pt == "optical":
                    err.append(f"connections[{c['i']}]: electrical connection on optical port {end}.{port}")
                elif c["kind"] == "optical" and pt == "electrical":
                    err.append(f"connections[{c['i']}]: optical connection on electrical port {end}.{port}")
                if pt != "electrical" and c["kind"] == "optical":
                    used[f"{end}.{port}"] += 1
        if c["via"] is not None and c["via"] not in iid:
            err.append(f"connections[{c['i']}]: via {c['via']!r} is not an instance")
        if c["kind"] not in ("optical", "electrical"):
            err.append(f"connections[{c['i']}]: kind must be optical or electrical")
        if c["route"] is not None and c["route"] != "flow":
            err.append(f"connections[{c['i']}]: route must be flow or absent, got {c['route']!r}")
        elif c["route"] is not None and c["kind"] != "electrical":
            err.append(f"connections[{c['i']}]: route: flow is for electrical connections only")
        check_source(f"connections[{c['i']}] {c['from']} -> {c['to']}", c.get("source"))
    for ep, n in sorted(used.items()):
        if n > 1:
            err.append(f"optical port {ep} used in {n} connections (one optical port mates once)")
    sc = nl.get("stated_counts")
    if sc is not None:
        if not isinstance(sc, dict):
            err.append("stated_counts must be a mapping kind -> {count, category and / or ids, source}")
        else:
            for kind, sel in sc.items():
                if not isinstance(sel, dict) or isinstance(sel.get("count"), bool) or not isinstance(
                        sel.get("count"), int) or not (sel.get("category") or sel.get("ids")):
                    err.append(f"stated_counts.{kind}: needs count (int) and a selector (category and / or ids)")
                    continue
                if sel.get("category") is not None and sel["category"] not in cats:
                    err.append(f"stated_counts.{kind}: category {sel['category']!r} not in categories")
                try:
                    re.compile(str(sel.get("ids") or ""))
                except re.error as e:
                    err.append(f"stated_counts.{kind}: ids regex: {e}")
                    continue
                check_source(f"stated_counts.{kind}", sel.get("source"))
            for row in stated_count_table({**nl, "stated_counts": {k: v for k, v in sc.items() if isinstance(
                    v, dict) and isinstance(v.get("count"), int) and (v.get("category") or v.get("ids"))}}):
                if not row["ok"]:
                    err.append(f"stated count {row['kind']}: paper {row['stated']} ({row['source']}), netlist "
                               f"{row['found']} (selector {row['selector']})")
    if "nets" in nl:
        lst = nl.get("nets")
        if not isinstance(lst, list) or not all(isinstance(n, str) or (isinstance(n, dict) and isinstance(
                n.get("name"), str) and n["name"]) for n in lst):
            err.append("nets must be a list of names or {name, source}")
        else:
            names = net_names(nl) or []
            dup = sorted({n for n in names if names.count(n) > 1})
            if dup:
                err.append(f"nets: duplicate names {dup}")
            for n in lst:
                if isinstance(n, dict) and "source" in n:
                    check_source(f"nets.{n['name']}", n["source"])
    scv = (nl.get("schematic") or {}).get("views") if isinstance(nl.get("schematic"), dict) else None
    if scv is not None and not isinstance(scv, bool):
        err.append("schematic.views must be true or false")
    if isinstance(nl.get("schematic"), dict) and not isinstance(nl["schematic"].get("fit_ports", False), bool):
        err.append("schematic.fit_ports must be true or false")
    if isinstance(nl.get("schematic"), dict) and "clear_wires" in nl["schematic"]:
        if not isinstance(nl["schematic"]["clear_wires"], bool):
            err.append("schematic.clear_wires must be true or false")
        elif nl["schematic"]["clear_wires"] and nl["schematic"].get("views") is not True:
            err.append("schematic.clear_wires needs views: true")
    if isinstance(nl.get("schematic"), dict):
        for key in ("pane", "min_px"):
            val = nl["schematic"].get(key)
            if val is not None and not (isinstance(val, list) and len(val) == 2
                                        and all(isinstance(q, (int, float)) and q > 0 for q in val)):
                err.append(f"schematic.{key} must be two positive numbers")
    return err, warn


def _port_list(x: dict[str, Any]) -> list[str]:
    p = x.get("ports") or []
    if isinstance(p, dict):
        return [q for v in p.values() for q in v]
    return list(p)


def load_netlist(path: str | Path, strict: bool = True) -> dict[str, Any]:
    nl = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    err, _warn = validate_netlist(nl)
    if err and strict:
        raise ValueError(f"{path}: " + "; ".join(err[:20]))
    return dict(nl)


def netlist_registry(nl: dict[str, Any]) -> dict[str, Any]:
    """Registry dict for lvs_export (the shape of the Infinera map registry)."""
    cats = {k: {"name": v["name"], "color": v["color"], "desc": v.get("desc", "")}
            for k, v in (nl.get("categories") or {}).items()}
    subs: dict[str, dict[str, Any]] = {}
    for b in nl.get("blocks") or []:
        s: dict[str, Any] = {"name": b["name"]}
        for k in ("color", "desc", "parent", "gds_path"):
            if b.get(k):
                s[k] = b[k]
        subs[b["id"]] = s
    comps = []
    for x in nl.get("instances") or []:
        c: dict[str, Any] = {"id": x["id"], "name": x["name"], "short": x.get("short", x["name"]),
                             "cat": x["category"], "sub": x["block"], "parent": x.get("parent"),
                             "conf": x.get("conf"), "desc": x.get("desc", ""), "labels": list(x.get("labels") or [])}
        if x.get("bbox_px"):
            c["shapes"] = [{"t": "r", "d": list(x["bbox_px"])}]
        if x.get("gds_path"):
            c["gds_path"] = list(x["gds_path"])
        if x.get("withheld"):
            c["withheld"] = str(x["withheld"])
        comps.append(c)
    conns = []
    for c in normalize_connections(nl):
        a = c["from"] + (f".{c['from_port']}" if c["from_port"] else "")
        b = c["to"] + (f".{c['to_port']}" if c["to_port"] else "")
        note = c["note"] or f"{a} -> {b}"
        if c["via"]:
            conns.append({"from": c["from"], "to": c["via"], "note": note})
            conns.append({"from": c["via"], "to": c["to"], "note": note})
        else:
            conns.append({"from": c["from"], "to": c["to"], "note": note})
    return {"categories": cats, "subsystems": subs, "components": comps, "connections": conns}


# ------------------------------------------------------------------------------------------------------------------
# SVG fragments
def _f(v: float) -> str:
    r = round(float(v), 1)
    return str(int(r)) if r == int(r) else f"{r:g}"


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def _pts(pts: list[tuple[float, float]]) -> str:
    return " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)


def _shape_attrs(fill: bool = True) -> str:
    return (f'stroke="currentColor" stroke-width="{SW}" fill="currentColor" fill-opacity="0.13"' if fill
            else f'stroke="currentColor" stroke-width="{SW}" fill="none"')


def symbol_svg(sym: str, x: float, y: float, w: float, h: float) -> str:
    """Device symbol in the box (x, y, w, h), flow left to right."""
    cx, cy = x + w / 2, y + h / 2
    a = _shape_attrs()
    line = 'stroke="currentColor" stroke-width="1" fill="none" opacity="0.8"'
    if sym == "amp":
        return f'<polygon points="{_pts([(x, y), (x + w, cy), (x, y + h)])}" {a}/>'
    if sym == "splitter":
        return f'<polygon points="{_pts([(x, cy - h * 0.2), (x + w, y), (x + w, y + h), (x, cy + h * 0.2)])}" {a}/>'
    if sym == "combiner":
        return f'<polygon points="{_pts([(x, y), (x + w, cy - h * 0.2), (x + w, cy + h * 0.2), (x, y + h)])}" {a}/>'
    if sym == "awg":
        return (f'<polygon points="{_pts([(x, cy - h * 0.2), (x + w * 0.35, y), (x + w * 0.35, y + h), (x, cy + h * 0.2)])}" {a}/>'
                f'<polygon points="{_pts([(x + w * 0.65, y), (x + w, cy - h * 0.2), (x + w, cy + h * 0.2), (x + w * 0.65, y + h)])}" {a}/>'
                f'<line x1="{_f(x + w * 0.35)}" y1="{_f(cy)}" x2="{_f(x + w * 0.65)}" y2="{_f(cy)}" {line}/>')
    if sym == "coupler":
        return (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" {a}/>'
                f'<line x1="{_f(x)}" y1="{_f(y + h * 0.25)}" x2="{_f(x + w)}" y2="{_f(y + h * 0.75)}" {line}/>'
                f'<line x1="{_f(x)}" y1="{_f(y + h * 0.75)}" x2="{_f(x + w)}" y2="{_f(y + h * 0.25)}" {line}/>')
    if sym == "crossing":
        return (f'<line x1="{_f(x)}" y1="{_f(y)}" x2="{_f(x + w)}" y2="{_f(y + h)}" stroke="currentColor" '
                f'stroke-width="{SW}"/><line x1="{_f(x)}" y1="{_f(y + h)}" x2="{_f(x + w)}" y2="{_f(y)}" '
                f'stroke="currentColor" stroke-width="{SW}"/>')
    if sym == "mzi":
        return (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" {a}/>'
                f'<polyline points="{_pts([(x, cy), (x + w * 0.2, y + h * 0.25), (x + w * 0.8, y + h * 0.25), (x + w, cy)])}" {line}/>'
                f'<polyline points="{_pts([(x, cy), (x + w * 0.2, y + h * 0.75), (x + w * 0.8, y + h * 0.75), (x + w, cy)])}" {line}/>')
    if sym == "ring":
        r = min(w, h) * 0.32
        return (f'<line x1="{_f(x)}" y1="{_f(y + h - 2)}" x2="{_f(x + w)}" y2="{_f(y + h - 2)}" stroke="currentColor" '
                f'stroke-width="{SW}"/><circle cx="{_f(cx)}" cy="{_f(y + h - 4 - r)}" r="{_f(r)}" {a}/>')
    if sym == "pd":
        return (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" {a}/>'
                f'<polygon points="{_pts([(cx - 5, cy - 5), (cx + 4, cy), (cx - 5, cy + 5)])}" {line}/>'
                f'<line x1="{_f(cx + 4)}" y1="{_f(cy - 5)}" x2="{_f(cx + 4)}" y2="{_f(cy + 5)}" {line}/>')
    if sym == "laser":
        return (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" {a}/>'
                + "".join(f'<line x1="{_f(x + w * k / 6)}" y1="{_f(y + 3)}" x2="{_f(x + w * k / 6)}" '
                          f'y2="{_f(y + h - 3)}" {line}/>' for k in range(1, 6)))
    if sym == "phase":
        return (f'<rect x="{_f(x)}" y="{_f(y + h * 0.25)}" width="{_f(w)}" height="{_f(h * 0.5)}" {a}/>'
                f'<polyline points="{_pts([(x + 3, cy), (x + w * 0.3, y + h * 0.3), (x + w * 0.5, cy), (x + w * 0.7, y + h * 0.7), (x + w - 3, cy)])}" {line}/>')
    if sym == "pad":
        s = min(w, h)
        return f'<rect x="{_f(cx - s / 2)}" y="{_f(cy - s / 2)}" width="{_f(s)}" height="{_f(s)}" {a}/>'
    if sym == "gc":
        return (f'<polygon points="{_pts([(x, cy - 2), (x + w * 0.6, y), (x + w * 0.6, y + h), (x, cy + 2)])}" {a}/>'
                + "".join(f'<line x1="{_f(x + w * (0.65 + 0.1 * k))}" y1="{_f(y + 2)}" x2="{_f(x + w * (0.65 + 0.1 * k))}" '
                          f'y2="{_f(y + h - 2)}" {line}/>' for k in range(4)))
    if sym == "edge":
        return (f'<polygon points="{_pts([(x, y), (x + w, cy - 2), (x + w, cy + 2), (x, y + h)])}" {a}/>'
                f'<line x1="{_f(x)}" y1="{_f(y - 3)}" x2="{_f(x)}" y2="{_f(y + h + 3)}" stroke="currentColor" '
                f'stroke-width="2"/>')
    if sym == "terminator":
        r = min(w, h) * 0.3
        return f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}" {a}/>'
    # box, mmi
    return f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" {a}/>'


SIZES = {"pad": (18, 18), "terminator": (14, 14), "crossing": (18, 18), "edge": (22, 20), "gc": (26, 22),
         "phase": (40, 20), "amp": (34, 26), "ring": (34, 28)}


# ------------------------------------------------------------------------------------------------------------------
# placement
def _columns(nodes: list[str], edges: list[tuple[str, str]]) -> dict[str, int]:
    """Longest-path column per node over the optical edges (DFS order; back edges ignored)."""
    out_e: dict[str, list[str]] = defaultdict(list)
    for a, b in edges:
        out_e[a].append(b)
    state: dict[str, int] = {}
    order: list[str] = []
    back: set[tuple[str, str]] = set()

    def dfs(u: str) -> None:
        state[u] = 1
        for v in out_e[u]:
            if state.get(v) == 1:
                back.add((u, v))
            elif v not in state:
                dfs(v)
        state[u] = 2
        order.append(u)

    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    for n in nodes:
        if n not in state:
            dfs(n)
    col = {n: 0 for n in nodes}
    for u in reversed(order):  # topological order of the DAG without back edges
        for v in out_e[u]:
            if (u, v) not in back:
                col[v] = max(col[v], col[u] + 1)
    return col


def layout_nodes(nl: dict[str, Any]) -> tuple[dict[str, tuple[float, float, float, float]], list[str]]:
    """Box (x, y, w, h) per drawn instance; block order (leaf bands) used."""
    sc = nl.get("schematic") or {}
    dx, dy = float(sc.get("dx", 110)), float(sc.get("dy", 56))
    margin = 30.0
    insts = [x for x in nl.get("instances") or [] if x.get("schematic", True)]
    ids = [x["id"] for x in insts]
    by = {x["id"]: x for x in insts}
    conns = normalize_connections(nl)
    edges = [(c["from"], c["to"]) for c in conns if c["flow"] and c["from"] in by and c["to"] in by]
    # a `via` waveguide instance is drawn as the wire, not as a node
    vias = {c["via"] for c in conns if c["via"]}
    nodes = [i for i in ids if i not in vias]
    col = _columns(nodes, [(a, b) for a, b in edges if a in nodes and b in nodes])
    for i in nodes:
        if by[i].get("at"):
            col[i] = int(by[i]["at"][0])
    blocks = [b["id"] for b in nl.get("blocks") or []]
    preds: dict[str, list[str]] = defaultdict(list)
    for a, b in edges:
        preds[b].append(a)
    # symbol size first: a tall symbol (many ports) spans several rows of its band, so the band grows with it
    size: dict[str, tuple[float, float]] = {}
    span: dict[str, int] = {}
    for i in nodes:
        sym = by[i].get("symbol", "box")
        w, h = SIZES.get(sym, (40, 26))
        n_side = max(len([c for c in conns if c["to"] == i]), len([c for c in conns if c["from"] == i]), 1)
        if sym in ("splitter", "combiner", "mmi", "coupler", "awg", "box"):
            h = max(h, 10.0 * n_side + 6)
        size[i] = (float(w), float(h))
        span[i] = max(1, math.ceil((h + 14) / dy))  # box + label below it
    row: dict[str, float] = {}
    band_top = 0
    for bid in blocks:
        members = [i for i in nodes if by[i]["block"] == bid]
        if not members:
            continue
        per_col: dict[int, list[str]] = defaultdict(list)
        for i in members:
            per_col[col[i]].append(i)
        height = 0
        for c in sorted(per_col):
            lst = per_col[c]
            fixed = {i: float(by[i]["at"][1]) for i in lst if by[i].get("at")}

            def key(i: str, fixed: dict[str, float] = fixed) -> tuple[float, int]:
                if i in fixed:
                    return fixed[i], ids.index(i)
                ps = [row[p] for p in preds[i] if p in row]
                return (sum(ps) / len(ps) if ps else 1e9), ids.index(i)

            lst.sort(key=key)
            used: set[float] = set()
            nxt = 0.0
            for i in lst:
                k = span[i]
                if i in fixed:
                    r = band_top + fixed[i]
                else:
                    ps = [row[p] for p in preds[i] if p in row]
                    want = round(sum(ps) / len(ps)) if ps else band_top + nxt
                    r = max(float(want), band_top + nxt)
                    while any(r + j in used for j in range(k)):
                        r += 1
                used.update(r + j for j in range(k))
                row[i] = r
                nxt = r + k - band_top
            height = max(height, int(max(used) - band_top + 1))
        band_top += height + 1  # one empty row between bands (room for the block name)
    boxes: dict[str, tuple[float, float, float, float]] = {}
    for i in nodes:
        w, h = size[i]
        x = margin + col[i] * dx + dx / 2 - w / 2
        y = margin + 20 + row[i] * dy + (span[i] * dy - h) / 2
        boxes[i] = (x, y, w, h)
    return boxes, blocks


def _ports_y(box: tuple[float, float, float, float], n: int, k: int) -> float:
    x, y, w, h = box
    return y + h * (k + 1) / (n + 1)


def build_schematic(nl: dict[str, Any]) -> dict[str, Any]:
    """{viewBox [x, y, w, h], items: [{kind, comps, anchor, bbox, draw, hit, highlight}]} (lvs_export input).
    With `schematic: {views: true}`: the root view of top-level blocks plus `title` and `views` (build_views)."""
    sc = nl.get("schematic") or {}
    if sc.get("views"):
        return build_views(nl)
    dy = float(sc.get("dy", 56))
    boxes, blocks = layout_nodes(nl)
    by = {x["id"]: x for x in nl.get("instances") or []}
    conns = normalize_connections(nl)
    items: list[dict[str, Any]] = []
    # port slots: incoming on the left, outgoing on the right, in connection order; electrical wires enter the target
    # from below through a lane under it, so they never run along an optical row
    left: dict[str, list[int]] = defaultdict(list)
    right: dict[str, list[int]] = defaultdict(list)
    bottom: dict[str, list[int]] = defaultdict(list)
    for c in conns:
        if c["from"] in boxes and c["to"] in boxes:
            right[c["from"]].append(c["i"])
            (left if c["flow"] else bottom)[c["to"]].append(c["i"])
    # wires first (drawn below devices)
    for c in conns:
        a, b = c["from"], c["to"]
        if a not in boxes or b not in boxes:
            continue
        ba, bb = boxes[a], boxes[b]
        x1 = ba[0] + ba[2]
        y1 = _ports_y(ba, len(right[a]), right[a].index(c["i"]))
        if not c["flow"]:
            k = bottom[b].index(c["i"])
            xe = bb[0] + 4 + 4 * k  # left part of the bottom edge: clear of the centred label
            ye = bb[1] + bb[3]
            cy = bb[1] + bb[3] / 2  # lane under the labels of every box of this row the wire passes
            under = [q[1] + q[3] for q in boxes.values()
                     if abs(q[1] + q[3] / 2 - cy) < dy / 2 and q[0] < xe and q[0] + q[2] > x1]
            lane = max([ye, *under]) + 14 + 3 * k
            pts = [(x1, y1), (x1 + 6, y1), (x1 + 6, lane), (xe, lane), (xe, ye)]
        elif (x2 := bb[0]) > x1 + 8:
            y2 = _ports_y(bb, len(left[b]), left[b].index(c["i"]))
            xm = (x1 + x2) / 2
            pts = [(x1, y1), (xm, y1), (xm, y2), (x2, y2)] if abs(y1 - y2) > 0.05 else [(x1, y1), (x2, y2)]
        else:  # back edge or same column: loop above both boxes
            y2 = _ports_y(bb, len(left[b]), left[b].index(c["i"]))
            top = min(ba[1], bb[1]) - 12
            pts = [(x1, y1), (x1 + 8, y1), (x1 + 8, top), (x2 - 8, top), (x2 - 8, y2), (x2, y2)]
        p = _pts(pts)
        dash = ' stroke-dasharray="4 3"' if c["kind"] == "electrical" else ""
        draw = (f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="1.3" opacity="0.75" '
                f'stroke-linejoin="round"{dash}/>')
        comps = [c["via"]] if c["via"] else []
        hit = f'<polyline points="{p}" fill="none" stroke="transparent" stroke-width="8" pointer-events="stroke"/>'
        hl = (f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="6" opacity="0.3" '
              f'stroke-linejoin="round"/><polyline points="{p}" fill="none" stroke="currentColor" stroke-width="2.2" '
              f'stroke-linejoin="round"/>')
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        mid = pts[len(pts) // 2]
        items.append({"kind": "wire", "comps": comps, "anchor": [round(mid[0], 1), round(mid[1], 1)],
                      "bbox": [min(xs), min(ys), max(xs), max(ys)], "draw": draw,
                      "hit": hit if comps else "", "highlight": hl if comps else ""})
    # devices
    for i, (x, y, w, h) in boxes.items():
        inst = by[i]
        sym = inst.get("symbol", "box")
        lab = _esc(str(inst.get("short") or i))
        draw = (symbol_svg(sym, x, y, w, h)
                + f'<text x="{_f(x + w / 2)}" y="{_f(y + h + 10)}" font-size="8" fill="currentColor" '
                  f'text-anchor="middle">{lab}</text>')
        hit = (f'<rect x="{_f(x - 2)}" y="{_f(y - 2)}" width="{_f(w + 4)}" height="{_f(h + 4)}" fill="transparent" '
               f'pointer-events="all"/>')
        hl = (f'<rect x="{_f(x - 3)}" y="{_f(y - 3)}" width="{_f(w + 6)}" height="{_f(h + 6)}" fill="currentColor" '
              f'fill-opacity="0.18" stroke="currentColor" stroke-width="2.2"/>')
        items.append({"kind": "device", "comps": [i], "anchor": [round(x + w / 2, 1), round(y + h / 2, 1)],
                      "bbox": [x, y, x + w, y + h + 12], "draw": draw, "hit": hit, "highlight": hl})
    # block frames and names
    if sc.get("block_frames", True):
        children: dict[str | None, list[str]] = defaultdict(list)
        for blk in nl.get("blocks") or []:
            children[blk.get("parent")].append(blk["id"])
        names = {blk["id"]: blk["name"] for blk in nl.get("blocks") or []}
        member_bb: dict[str, list[float]] = {}

        def bb_of(bid: str) -> list[float] | None:
            if bid in member_bb:
                return member_bb[bid]
            pts = [boxes[i] for i in boxes if by[i]["block"] == bid]
            bbs = [[x, y, x + w, y + h + 12] for x, y, w, h in pts]
            for k in children.get(bid, []):
                kb = bb_of(k)
                if kb:
                    bbs.append(kb)
            if not bbs:
                return None
            pad = 8.0
            r = [min(b[0] for b in bbs) - pad, min(b[1] for b in bbs) - pad - 10, max(b[2] for b in bbs) + pad,
                 max(b[3] for b in bbs) + pad]
            member_bb[bid] = r
            return r

        for bid in blocks:
            r = bb_of(bid)
            if r is None:
                continue
            draw = (f'<rect x="{_f(r[0])}" y="{_f(r[1])}" width="{_f(r[2] - r[0])}" height="{_f(r[3] - r[1])}" '
                    f'fill="none" stroke="{FRAME_STROKE}" stroke-width="0.8" stroke-dasharray="3 2"/>')
            items.insert(0, {"kind": "frame", "comps": [], "anchor": [round(r[0], 1), round(r[1], 1)],
                             "bbox": r, "draw": draw, "hit": "", "highlight": ""})
            items.append({"kind": "label", "comps": [], "anchor": [round(r[0] + 4, 1), round(r[1] + 9, 1)],
                          "bbox": [r[0] + 4, r[1] + 9, r[0] + 4, r[1] + 9],
                          "draw": f'<text x="{_f(r[0] + 4)}" y="{_f(r[1] + 9)}" font-size="9" fill="{LABEL_FILL}" '
                                  f'text-anchor="start" font-weight="600">{_esc(str(names[bid]))}</text>',
                          "hit": "", "highlight": ""})
    all_bb = [it["bbox"] for it in items]
    if not all_bb:
        return {"viewBox": [0, 0, 100, 100], "items": []}
    x0 = min(b[0] for b in all_bb) - 20
    y0 = min(b[1] for b in all_bb) - 20
    x1 = max(b[2] for b in all_bb) + 20
    y1 = max(b[3] for b in all_bb) + 20
    if sc.get("title", True):
        name = _esc(str((nl.get("chip") or {}).get("name", "")))
        items.append({"kind": "label", "comps": [], "anchor": [round(x0 + 4, 1), round(y0 - 2, 1)],
                      "bbox": [x0 + 4, y0 - 2, x0 + 4, y0 - 2],
                      "draw": f'<text x="{_f(x0 + 4)}" y="{_f(y0 - 2)}" font-size="11" fill="{LABEL_FILL}" '
                              f'text-anchor="start" font-weight="600">{name}</text>', "hit": "", "highlight": ""})
        y0 -= 16
    for it in items:
        it["bbox"] = [round(v, 1) for v in it["bbox"]]
    vb = [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)]
    return {"viewBox": vb, "items": items}


# ------------------------------------------------------------------------------------------------------------------
# hierarchical views (netlist `schematic: {views: true}`; gdsjam C4 amendment "schematic views")
#
# Root view: top-level blocks as `block` items (and instances without a block as `device` items). One view per block
# with anything to draw: its own drawn instances as `device` items, child blocks as `block` items, connections that
# cross the block boundary as `port` items on the left (into the block) and right (out of it) edges, labelled with the
# outside node as seen from the nearest common parent view. A connection is cut into segments between the nodes of a
# view; a `via` waveguide is drawn as the wire of the view of its own block (the wire's comps) and elsewhere only
# counts. Segments without their own waveguide are merged per (from, to, kind, route) into one wire labelled "xN"
# (N > 1). "Optical" in the layout rules below includes electrical connections with `route: flow`, which are placed
# and routed the same way but keep the dashed stroke; "electrical" means the default bottom route.
# Labels: block `short` (else its name) on blocks and ports, the full name in an SVG <title> in the draw (not in the hit); device `short`. No drawn view title.
# Layout: columns by longest optical path (as the flat schematic), left ports in the first and right ports in the last
# column, rows by predecessor centres, sources re-centred on their successors; slots on each side sorted by the other
# end, turns staggered per gap so wires of a fan do not cross; the largest column can wrap into sub-columns (wires
# reach the inner sub-columns through channels between the grid rows, crossing-free).
# Buses (Simulink style): a column of at least BUS_MIN parallel members (no wires among them) fed by one source and/or
# draining into one sink (one wire per member and side) is drawn as a thick trunk from the source, one vertical bus
# per sub-column just left of its members and a short tap into each member, mirrored on the out side; wrapped, the in
# trunk feeds a line above the sub-columns and the out buses join a line below them. Trunks carry the total xN, each
# bus of a wrapped column its own xN, taps the member's xN (in side only when the out side repeats it). Trunks and
# buses carry no comps; a tap carries its member wire's comps (e.g. a via) and highlights the path back to the trunk.
# Isolated nodes go to the bottom left. Above STROKE_F the strokes scale with the font (constant width in the pane).
# Electrical wires run from the source's right side along a stub to their own source riser, down (or up) to their own
# lane below the target and up into the target's bottom; risers are staggered per source column with room for the
# label beside each, lanes of different targets never share a line (`_route_view`, `_lane_base`, `_riser_x`).
# xN labels sit above a horizontal run of their wire, against the labelled end (the end with fewer slots; electrical:
# on the lane beside its source riser); a label that would touch another label, a node or another wire, or would
# have another wire nearer than its own, slides along its own wire (`_place_labels`). `text_overlaps`,
# `label_wire_hits` and `label_wire_nearest` list what still fails (the last: labels placed as a last resort).
# Readability: each view is fitted (contain) into the pane `schematic.pane` [w, h] (default 540 x 250 css px, the gdsjam
# LVS pane in the atlas Chips embed). Main text (block, device and port labels) has font F, secondary text (component
# counts, xN) 0.8 F; for each layout variant (block labels wrapped at 20 or 11 characters, or short labels on one line
# with the count; wrap 1-4 sub-columns) the smallest F
# whose fitted size reaches `schematic.min_px` [main, secondary] (default 9, 7 px) is found, and the variant that
# reaches it with the aspect closest to 2:1 wins (else the one with the largest main text). Geometry that carries no
# text (wire gaps, slot pitch, channels) stays fixed, so larger text costs less than it gains. Aspect clamp 1:3-3:1
# (padding).
TEXT_EM = 0.575       # text width per character, in units of the font size (label extent estimate)
BLOCK_CHARS = {"wide": 20, "narrow": 11, "inline": 11}  # block label wrap width (characters) per label mode
# label mode "fit": wrap at the width of the block's component count line (at least the longest word)
INLINE_CHARS = 14     # label mode "inline": labels up to this length on one line with the count
PORT_W = 12.0
SLOT = 5.0            # wire slot pitch on a node side
TRACK = 3.5           # channel track spacing of a wrapped column
WIRE_STEP = 3.5       # spacing of staggered vertical wire segments in a gap
RISER_STEP = 4.0      # spacing of the staggered source risers of electrical wires in a gap (one per wire)
GAP_MIN = 28.0        # minimum column gap
VGAP = 6.0            # vertical gap between nodes of a column
SUB_GAP = 16.0        # gap between sub-columns of a wrapped column
BUS_MIN = 3           # parallel members drawn with a bus (trunk, one vertical bus per sub-column, taps)
BUS_W = 2.5           # trunk and bus stroke width
BUS_GAP = 10.0        # gap between the out-bus of a sub-column and the in-bus of the next
TAP_MIN = 8.0         # shortest tap (bus to member)
TRUNK_IN = 12.0       # wrapped bus column: trunk turn to the first in-bus (and last out-bus to its trunk turn)
STROKE_F = 9.0        # above this main font, stroke widths scale with F (constant width in the fitted pane)
MARGIN = 12.0
MAX_ASPECT = 3.0
SECONDARY = 0.8       # secondary font / main font
VIEW_PANE = (540.0, 250.0)
VIEW_MIN_PX = (9.0, 7.0)
PORT_FILL = "#9aa0aa"


def _wrap_words(s: str, n: int) -> list[str]:
    lines: list[str] = []
    cur = ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    if len(lines) > 1 and len(lines[-1]) <= 3:  # no orphan number or short word on its own line ("Spiral row 1")
        lines[-2:] = [f"{lines[-2]} {lines[-1]}"]
    return lines or [""]


class _Hier:
    """Block tree, instance membership and connection segments per view."""

    def __init__(self, nl: dict[str, Any]):
        bl = nl.get("blocks") or []
        self.chip = nl.get("chip") or {}
        self.blocks = [b["id"] for b in bl]
        self.bname = {b["id"]: str(b["name"]) for b in bl}
        self.bshort = {b["id"]: str(b.get("short") or b["name"]) for b in bl}
        self.bpar: dict[str, Any] = {b["id"]: b.get("parent") for b in bl}
        self.insts = list(nl.get("instances") or [])
        self.by = {x["id"]: x for x in self.insts}
        self.fit_ports = bool((nl.get("schematic") or {}).get("fit_ports", False))
        self.clear = bool((nl.get("schematic") or {}).get("clear_wires", False))
        self.conns = normalize_connections(nl)
        self.vias = {c["via"] for c in self.conns if c["via"]}
        self.drawn = {x["id"] for x in self.insts if x.get("schematic", True) and x["id"] not in self.vias}
        self.kids: dict[Any, list[str]] = defaultdict(list)
        for b in self.blocks:
            self.kids[self.bpar[b]].append(b)
        self.direct: dict[Any, list[str]] = defaultdict(list)
        for x in self.insts:
            self.direct[x.get("block")].append(x["id"])

    def chain(self, bid: Any) -> list[Any]:
        """[bid, parent, ..., None]."""
        out: list[Any] = []
        cur = bid
        while cur is not None and cur not in out:
            out.append(cur)
            cur = self.bpar.get(cur)
        return [*out, None]

    def subtree(self, bid: str) -> list[str]:
        return [bid] + [s for k in self.kids.get(bid, []) for s in self.subtree(k)]

    def members(self, bid: str) -> list[str]:
        """Every instance id inside the block, recursively, in netlist order."""
        sub = set(self.subtree(bid))
        return [x["id"] for x in self.insts if x.get("block") in sub]

    def has_view(self, bid: str) -> bool:
        return any(i in self.drawn or i in self.vias for i in self.members(bid))

    def loc(self, view: Any, x: str, as_via: bool) -> tuple[str, Any] | None:
        """Where instance x sits in the view of block `view` (None = root): ("node", id) a child block or drawn
        instance, ("wire", id) a via drawn as wire here, ("out", (kind, id)) outside the view, None = not drawn."""
        blk = self.by[x].get("block")
        ch = self.chain(blk)
        if view in ch:
            if blk == view:
                if as_via:
                    return ("wire", x)
                return ("node", x) if x in self.drawn else None
            return ("node", ch[ch.index(view) - 1])
        for a in self.chain(view)[1:]:
            if a in ch:
                return ("out", ("inst", x) if blk == a else ("block", ch[ch.index(a) - 1]))
        return None  # unreachable: None (root) is in every chain

    def segments(self, view: Any, c: dict[str, Any]) -> list[tuple[Any, Any, list[str]]]:
        """[(from anchor, to anchor, via ids drawn as this wire)] of connection c in the view."""
        st = [(c["from"], False)] + ([(c["via"], True)] if c["via"] else []) + [(c["to"], False)]
        locs = [self.loc(view, x, v) for x, v in st]
        if any(lc is None for lc in locs):
            return []
        seq: list[tuple[str, Any]] = []
        i = 0
        while i < len(locs):
            lc = locs[i]
            assert lc is not None
            if lc[0] != "out":
                seq.append(lc)
                i += 1
                continue
            j = i
            while j + 1 < len(locs) and (locs[j + 1] or ("",))[0] == "out":
                j += 1
            run = locs[i:j + 1]
            start, end = i == 0, j == len(locs) - 1
            if start and end:
                return []  # entirely outside this view
            if start:
                seq.append(run[-1])  # type: ignore[arg-type]
            elif end:
                seq.append(run[0])  # type: ignore[arg-type]
            i = j + 1  # a run between two inside stations (out and back in) is dropped
        segs: list[tuple[Any, Any, list[str]]] = []
        prev: tuple[str, Any] | None = None
        wires: list[str] = []
        for e in seq:
            if e[0] == "wire":
                wires.append(e[1])
                continue
            if prev is not None and prev != e:
                segs.append((prev, e, wires))
            prev, wires = e, []
        return segs

    def out_label(self, key: tuple[str, str]) -> str:
        kind, i = key
        return self.bname[i] if kind == "block" else str(self.by[i].get("name") or i)

    def out_short(self, key: tuple[str, str]) -> str:
        kind, i = key
        return self.bshort[i] if kind == "block" else str(self.by[i].get("short") or i)


def _text_w(s: str, size: float) -> float:
    return len(s) * TEXT_EM * size


def build_views(nl: dict[str, Any]) -> dict[str, Any]:
    """Root view plus one view per block: {viewBox, items, title, views: [{id, parent, title, viewBox, items}]}.
    Each view dict also carries `fit` (pane fit metrics; dropped by lvs_export)."""
    hy = _Hier(nl)
    root = _build_view(nl, hy, None, str(hy.chip.get("name", "")))
    views: list[dict[str, Any]] = []

    def walk(parent: Any) -> None:
        for b in hy.kids.get(parent, []):
            if hy.has_view(b):
                v = _build_view(nl, hy, b, hy.bname[b])
                views.append({"id": b, "parent": parent, "title": hy.bname[b], "viewBox": v["viewBox"],
                              "items": v["items"], "fit": v["fit"]})
                walk(b)

    walk(None)
    return {"viewBox": root["viewBox"], "items": root["items"], "title": str(hy.chip.get("name", "")),
            "views": views, "fit": root["fit"]}


def _view_graph(hy: _Hier, view: Any) -> tuple[dict[str, dict[str, Any]], list[str], list[dict[str, Any]]]:
    """Nodes (child blocks, own drawn instances, ports), node order, wires of the view of block `view`."""
    nodes: dict[str, dict[str, Any]] = {}
    for b in hy.kids.get(view, []):
        nodes[b] = {"id": b, "kind": "block", "comps": hy.members(b), "open": b if hy.has_view(b) else None,
                    "text": hy.bshort[b], "full": hy.bname[b]}
    for i in hy.direct.get(view, []):
        if i in hy.drawn:
            nodes[i] = {"id": i, "kind": "device", "text": str(hy.by[i].get("short") or i)}
    wires: list[dict[str, Any]] = []
    merged: dict[tuple[str, str, str, bool], dict[str, Any]] = {}

    def node_id(a: tuple[str, Any], side: str) -> str:
        if a[0] == "node":
            return str(a[1])
        nid = f"{side}:{a[1][0]}:{a[1][1]}"
        if nid not in nodes:
            nodes[nid] = {"id": nid, "kind": "port", "side": side, "label": hy.out_label(a[1]),
                          "text": hy.out_short(a[1]), "comps": [a[1][1]] if a[1][0] == "inst" else []}
        return nid

    for c in hy.conns:
        for a, b, vw in hy.segments(view, c):
            s, t = node_id(a, "in"), node_id(b, "out")
            if vw:
                wires.append({"src": s, "dst": t, "kind": c["kind"], "flow": c["flow"], "comps": list(vw), "n": 1})
                continue
            key = (s, t, c["kind"], c["flow"])
            if key in merged:
                merged[key]["n"] += 1
            else:
                merged[key] = {"src": s, "dst": t, "kind": c["kind"], "flow": c["flow"], "comps": [], "n": 1}
                wires.append(merged[key])
    rank = {b: k for k, b in enumerate(hy.blocks)}
    rank.update({x["id"]: len(hy.blocks) + k for k, x in enumerate(hy.insts)})
    ports = sorted((n for n in nodes if nodes[n]["kind"] == "port"),
                   key=lambda n: (nodes[n]["side"] != "in", rank[n.split(":", 2)[2]]))
    order = [n for n in nodes if nodes[n]["kind"] != "port"] + ports  # ports in netlist order of the outside node
    return nodes, order, wires


def _build_view(nl: dict[str, Any], hy: _Hier, view: Any, title: str) -> dict[str, Any]:
    """Search the layout variants and the main font size for the pane fit target (see the section comment)."""
    sc = nl.get("schematic") or {}
    pane = tuple(float(v) for v in sc.get("pane", VIEW_PANE))
    min_px = tuple(float(v) for v in sc.get("min_px", VIEW_MIN_PX))
    nodes, order, wires = _view_graph(hy, view)
    if not order:
        return {"viewBox": [0, 0, 100, 100], "items": [], "fit": {}}
    has_blocks = any(n["kind"] == "block" for n in nodes.values())
    if hy.clear:
        from .clear_wires import column_sizes

        cols_n = column_sizes(nodes, order, wires)
    else:
        cols_n = _inner_column_sizes(nodes, order, wires)
    big = max(cols_n.values()) if cols_n else 0
    variants = [(mode, m) for mode in (("wide", "narrow", "fit", "inline") if has_blocks else ("wide",))
                for m in range(1, 5) if m == 1 or big >= 2 * m]

    def ok(r: dict[str, Any]) -> bool:
        f = r["fit"]
        return bool(f["main_px"] >= min_px[0] - 1e-9 and (f["secondary_px"] is None
                                                          or f["secondary_px"] >= min_px[1] - 1e-9))

    best: tuple[Any, ...] | None = None
    cands: list[tuple[Any, ...]] = []
    for mode, m in variants:
        def render(F: float, mode: str = mode, m: int = m) -> dict[str, Any]:
            return _render_view(nodes, order, wires, hy, title, F, mode, m, pane, place=False)

        lo, hi = 6.0, 48.0
        r_hi = render(hi)
        if not ok(r_hi):
            r = r_hi
        else:  # smallest F on a 0.5 grid that reaches the target (fitted text size grows with F)
            a, b = int(lo * 2), int(hi * 2)
            while b - a > 1:
                mid = (a + b) // 2
                if ok(render(mid / 2)):
                    b = mid
                else:
                    a = mid
            r = render(b / 2)
        asp = r["viewBox"][2] / r["viewBox"][3]
        key = (not ok(r), not (1.5 <= asp <= 2.5), abs(math.log(asp / 2.0)) if ok(r) else -r["fit"]["main_px"], m,
               mode)
        cands.append(((key[0], m, *key[1:]), r, mode, m))  # clear wires: one column as long as the text stays readable
        if best is None or key < best[0]:
            best = (key, r, mode, m)
    assert best is not None
    if hy.clear:
        return _routed_view(cands, ok, lambda F, mode, m: _render_view(nodes, order, wires, hy, title, F, mode, m, pane))
    # the winner again, with its labels placed (placement moves labels only, near their wires)
    return _render_view(nodes, order, wires, hy, title, best[1]["fit"]["font"], best[2], best[3], pane)


def _routed_view(cands: list[tuple[Any, ...]], ok: Any, render: Any) -> dict[str, Any]:
    """clear_wires: layout variants routed in the order of their key, each at the smallest font (up to 4 above the
    estimate made without wires) that reaches the text target. The first that is clean and readable wins, with the
    other block label modes of the same wrap compared by crossings and bends."""
    best: tuple[Any, ...] | None = None
    cands = sorted(cands, key=lambda c: c[0])
    for rank, (_key, r0, mode, m) in enumerate(cands[:6]):
        if best is not None and best[0][:2] == (0, False) and (m != best[2] or rank > 2):
            break
        F = r0["fit"]["font"]
        r = render(F, mode, m)
        for k in range(1, 9):
            if ok(r) or not ok(r0):
                break
            r = render(F + 0.5 * k, mode, m)
        shared, cross, bends = r["fit"].pop("cost")
        key = (shared, not ok(r), cross + 0.25 * bends + 2 * rank)
        if best is None or key < best[0]:
            best = (key, r, m)
    assert best is not None
    return dict(best[1])


def _inner_column_sizes(nodes: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]]) -> dict[int,
                                                                                                                 int]:
    """Linked nodes per column that may wrap: inner columns, and port columns drawn with a bus."""
    col = _view_columns(nodes, order, wires)
    bus_cols = set(_buses(nodes, order, wires, col))
    out: dict[int, int] = defaultdict(int)
    linked = {w["src"] for w in wires} | {w["dst"] for w in wires}
    for n in order:
        if (nodes[n]["kind"] != "port" or col[n] in bus_cols) and n in linked:
            out[col[n]] += 1
    return dict(out)


def _view_columns(nodes: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]]) -> dict[str, int]:
    """Column per node: longest optical path; left ports first, right ports last, electrical-only sources one column
    before their first target, isolated nodes in the first inner column."""
    opt = [(w["src"], w["dst"]) for w in wires if w["flow"] and w["src"] != w["dst"]]
    col = _columns(order, opt)
    linked = {w["src"] for w in wires} | {w["dst"] for w in wires}
    lp = [n for n in order if nodes[n]["kind"] == "port" and nodes[n]["side"] == "in"]
    rp = [n for n in order if nodes[n]["kind"] == "port" and nodes[n]["side"] == "out"]
    iso = [n for n in order if n not in linked]
    inner = [n for n in order if n not in lp and n not in rp and n not in iso]
    for n in lp:
        col[n] = 0
    if lp and inner and min(col[n] for n in inner) == 0:
        for n in inner:
            col[n] += 1
    if rp:
        last = max([col[n] for n in inner + lp] or [0]) + 1
        for n in rp:
            col[n] = last
    opt_nodes = {a for e in opt for a in e}
    for n in inner:
        tg = [col[w["dst"]] for w in wires if w["src"] == n and not w["flow"]]
        if n not in opt_nodes and tg:
            col[n] = max(min(tg) - 1, 1 if lp else 0)
    for n in iso:
        col[n] = min([col[n] for n in inner] or [0])
    return col


def _buses(nodes: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]],
           col: dict[str, int]) -> dict[int, dict[str, Any]]:
    """Columns drawn with buses: at least BUS_MIN parallel members (no wires among them) whose every input comes from
    one source in the previous column (in-bus) and/or every output goes to one sink in the next column (out-bus), one
    wire per member and side; a side is either such a bus or has no wires."""
    linked = {w["src"] for w in wires} | {w["dst"] for w in wires}
    cols = sorted(set(col.values()))
    out: dict[int, dict[str, Any]] = {}
    for k, c in enumerate(cols):
        mem = [n for n in order if col[n] == c and n in linked]
        if len(mem) < BUS_MIN:
            continue
        ms = set(mem)
        sides: dict[str, Any] = {}
        ok = True
        for side, end, other, nb in (("in", "dst", "src", cols[k - 1] if k else None),
                                     ("out", "src", "dst", cols[k + 1] if k + 1 < len(cols) else None)):
            ks = [i for i, w in enumerate(wires) if w[end] in ms]
            if not ks:
                sides[side] = None
                continue
            ends = {wires[i][other] for i in ks}
            per = defaultdict(int)
            for i in ks:
                per[wires[i][end]] += 1
            if (len(ends) != 1 or next(iter(ends)) in ms or nb is None or col[next(iter(ends))] != nb
                    or any(not wires[i]["flow"] for i in ks)
                    or len({wires[i]["kind"] for i in ks}) != 1 or set(per) != ms
                    or any(v != 1 for v in per.values())):
                ok = False
                break
            sides[side] = {"node": next(iter(ends)), "wires": {wires[i][end]: i for i in ks}}
        if ok and (sides["in"] or sides["out"]):
            out[c] = {"members": mem, "in": sides["in"], "out": sides["out"]}
    return out


def _render_view(nodes0: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]], hy: _Hier,
                 title: str, F: float, mode: str, m: int, pane: tuple[float, ...],
                 place: bool = True) -> dict[str, Any]:
    """One layout of a view at main font F, block label mode (wide, narrow, inline), wrap m sub-columns; place:
    run the xN label placement (`_place_labels`; off in the fit search, the labels then stay at their default
    spots)."""
    f = SECONDARY * F
    kq = max(1.0, F / STROKE_F)  # strokes keep their pane width at large F
    kg = math.sqrt(kq)  # bus gaps and taps grow more slowly (they cost width)
    gq = min(kq, 2.0)  # "opens" glyph: grows a little (its width is reserved in the block)
    glyphs: dict[str, str] = {}
    nodes = {k: dict(v) for k, v in nodes0.items()}
    n_in: dict[str, int] = defaultdict(int)
    n_out: dict[str, int] = defaultdict(int)
    buses = {} if hy.clear else _buses(nodes, order, wires, _view_columns(nodes, order, wires))
    bus_in = {i for b in buses.values() if b["in"] for i in b["in"]["wires"].values()}
    bus_out = {i for b in buses.values() if b["out"] for i in b["out"]["wires"].values()}
    e_in: dict[str, int] = defaultdict(int)
    for k, w in enumerate(wires):  # a trunk takes one slot on its source / sink
        if k not in bus_in:
            n_out[w["src"]] += 1
        if k not in bus_out:
            n_in[w["dst"]] += 1
        if not w["flow"] and k not in bus_in and k not in bus_out:
            e_in[w["dst"]] += 1
    for b in buses.values():
        if b["in"]:
            n_out[b["in"]["node"]] += 1
        if b["out"]:
            n_in[b["out"]["node"]] += 1
    for n in nodes.values():
        k = 1 if hy.clear else max(n_in[n["id"]], n_out[n["id"]], 1)  # (clear wires: `clear_wires.layout_view`)
        slots_h = SLOT * k + 6
        n["below"] = 0.0
        if n["kind"] == "device":
            sym = hy.by[n["id"]].get("symbol", "box")
            tw = _text_w(n["text"], F)
            if sym in ("box", "mmi"):  # label inside the box
                bw, bh = max(30.0, tw + 10), max(F + 8, slots_h)
                n["inside"] = True
            else:
                bw, bh = SIZES.get(sym, (40, 26))
                if sym in ("splitter", "combiner", "coupler", "awg"):
                    bh = max(bh, slots_h)
                n["below"] = F + 4
                n["inside"] = False
            n["cw"] = max(float(bw), tw + 4)
        elif n["kind"] == "block":
            n["count"] = f"{len(n['comps'])} component{'s' if len(n['comps']) != 1 else ''}"
            glyph = 14.0 * gq if n["open"] else 0.0
            n["inline"] = mode == "inline" and len(n["text"]) <= INLINE_CHARS
            if n["inline"]:
                n["lines"] = [n["text"]]
                bw = _text_w(n["text"], F) + 8 + _text_w(n["count"], f) + 14 + glyph
                bh = max(F + 10, slots_h)
            else:
                chars = BLOCK_CHARS.get(mode) or max(math.floor(_text_w(n["count"], f) / (TEXT_EM * F)),
                                                     max(len(t) for t in n["text"].split()))
                n["lines"] = _wrap_words(n["text"], chars)
                bw = max(max(_text_w(x, F) for x in n["lines"]) + glyph, _text_w(n["count"], f)) + 16
                bh = max(8 + 1.2 * F * len(n["lines"]) + 1.2 * f + 4, slots_h)
            n["cw"] = bw
        else:
            bw, bh = PORT_W, max(F + 4, slots_h)
            n["cw"] = bw
        if hy.fit_ports and not hy.clear and e_in[n["id"]]:  # room for every wire into the bottom side
            q = e_in[n["id"]]
            if n["kind"] != "device" or n["inside"]:
                bw = max(bw, 4.0 * q + 4)
                n["cw"] = max(n["cw"], float(bw))
            else:
                n["pitch"] = min(4.0, (bw - 8) / max(q - 1, 1))
                n["foot"] = 0.25 * bh if sym == "phase" else 0.0  # the drawn strip ends above its box
        n["w"], n["h"] = float(bw), float(bh)
        n["S"] = bh + n["below"] + VGAP
        if e_in[n["id"]] > 1:  # room below for the lane band of its electrical inputs (`_lane_base`: lanes from 6
            n["S"] += 3 * e_in[n["id"]]  # below the node, 3 apart, 3 clear of the next node; VGAP holds the 6)
    if hy.fit_ports and not hy.clear:  # the ports of one side keep one width
        for side in ("in", "out"):
            ps = [n for n in nodes.values() if n["kind"] == "port" and n["side"] == side]
            for n in ps:
                n["w"] = n["cw"] = max(q["w"] for q in ps)
    for w in wires:  # where the xN label goes: the end with fewer slots on its side; electrical: the source stub
        w["label_at"] = "s" if not w["flow"] or n_in[w["dst"]] > n_out[w["src"]] else "t"
    draw_symbol = symbol_svg
    if hy.clear:
        from .clear_wires import clear_symbol, layout_view

        syms = {i: str(hy.by[i].get("symbol", "box")) for i, n in nodes.items() if n["kind"] == "device"}
        pos = layout_view(nodes, order, wires, syms, F, m, place)
        items = pos["items"]
        draw_symbol = clear_symbol
    else:
        pos = _place_view(nodes, order, wires, m, F, f, buses, kg)
        if pos is None:  # no column to wrap
            pos = _place_view(nodes, order, wires, 1, F, f, buses, kg)
        assert pos is not None
        items = _route_view(nodes, wires, pos, f)
    sec = any(w["n"] > 1 for w in wires) or any(n["kind"] == "block" for n in nodes.values()) or bool(buses)
    for nid in order:
        n = nodes[nid]
        x, y, w, h = pos["box"][nid]
        if n["kind"] == "device":
            inst = hy.by[nid]
            lab = _esc(n["text"])
            if n["inside"]:
                txt = (f'<text x="{_f(x + w / 2)}" y="{_f(y + h / 2 + 0.35 * F)}" font-size="{_f(F)}" '
                       f'fill="currentColor" text-anchor="middle">{lab}</text>')
                bb = [x, y, x + w, y + h]
            else:
                txt = (f'<text x="{_f(x + w / 2)}" y="{_f(y + h + F)}" font-size="{_f(F)}" fill="currentColor" '
                       f'text-anchor="middle">{lab}</text>')
                tw = _text_w(n["text"], F)
                bb = [min(x, x + w / 2 - tw / 2), y, max(x + w, x + w / 2 + tw / 2), y + h + F + 3]
            draw = draw_symbol(inst.get("symbol", "box"), x, y, w, h, *([True] if n.get("frame") else [])) + txt
            hit = (f'<rect x="{_f(x - 2)}" y="{_f(y - 2)}" width="{_f(w + 4)}" height="{_f(h + 4)}" '
                   f'fill="transparent" pointer-events="all"/>')
            hl = (f'<rect x="{_f(x - 3)}" y="{_f(y - 3)}" width="{_f(w + 6)}" height="{_f(h + 6)}" '
                  f'fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="2.2"/>')
            items.append({"kind": "device", "comps": [nid], "anchor": [round(x + w / 2, 1), round(y + h / 2, 1)],
                          "bbox": bb, "draw": draw, "hit": hit, "highlight": hl})
        elif n["kind"] == "block":
            full = _esc(n["full"])
            draw = f'<title>{full}</title><rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" {_shape_attrs()}/>'
            if n["inline"]:
                ty = y + h / 2 + 0.35 * F
                draw += (f'<text x="{_f(x + 7)}" y="{_f(ty)}" font-size="{_f(F)}" fill="currentColor" '
                         f'text-anchor="start" font-weight="600">{_esc(n["lines"][0])}</text>'
                         f'<text x="{_f(x + 7 + _text_w(n["lines"][0], F) + 8)}" y="{_f(ty)}" font-size="{_f(f)}" '
                         f'fill="currentColor" text-anchor="start" opacity="0.8">{_esc(n["count"])}</text>')
            else:
                cx = x + (w - (14.0 * gq if n["open"] else 0.0)) / 2
                nl_ = len(n["lines"])
                block_h = 1.2 * F * nl_ + 1.2 * f
                ty = y + (h - block_h) / 2 + F
                draw += "".join(f'<text x="{_f(cx)}" y="{_f(ty + 1.2 * F * k)}" font-size="{_f(F)}" '
                                f'fill="currentColor" text-anchor="middle" font-weight="600">{_esc(t)}</text>'
                                for k, t in enumerate(n["lines"]))
                draw += (f'<text x="{_f(cx)}" y="{_f(ty + 1.2 * F * (nl_ - 1) + 1.2 * f)}" font-size="{_f(f)}" '
                         f'fill="currentColor" text-anchor="middle" opacity="0.8">{_esc(n["count"])}</text>')
            if n["open"]:  # subsystem glyph: a small window with an arrow out of its corner ("opens")
                gx, gy, u = x + w - 11 * gq, y + 3 * gq, gq
                glyphs[nid] = (f'<rect x="{_f(gx)}" y="{_f(gy)}" width="{_f(8 * u)}" height="{_f(8 * u)}" fill="none" '
                         f'stroke="currentColor" stroke-width="{_f(0.9 * u)}"/><polyline points="'
                         f'{_pts([(gx + 2.5 * u, gy + 5.5 * u), (gx + 6 * u, gy + 2 * u)])}" '
                         f'fill="none" stroke="currentColor" stroke-width="{_f(0.9 * u)}"/><polyline points="'
                         f'{_pts([(gx + 3.5 * u, gy + 2 * u), (gx + 6 * u, gy + 2 * u), (gx + 6 * u, gy + 4.5 * u)])}" '
                         f'fill="none" stroke="currentColor" stroke-width="{_f(0.9 * u)}"/>')
            hit = (f'<rect x="{_f(x - 2)}" y="{_f(y - 2)}" width="{_f(w + 4)}" height="{_f(h + 4)}" '
                   f'fill="transparent" pointer-events="all"/>')
            hl = (f'<rect x="{_f(x - 3)}" y="{_f(y - 3)}" width="{_f(w + 6)}" height="{_f(h + 6)}" '
                  f'fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="2.2"/>')
            it = {"kind": "block", "comps": list(n["comps"]), "anchor": [round(x + w / 2, 1), round(y + h / 2, 1)],
                  "bbox": [x, y, x + w, y + h], "draw": draw, "hit": hit, "highlight": hl, "hier": nid}
            if n["open"]:
                it["open"] = n["open"]
            items.append(it)
        else:
            cy = y + h / 2
            mx = x + w / 2  # flow chevron inside the port box (Simulink inport / outport)
            chev = [(mx - 2, cy - 3.5), (mx + 2, cy), (mx - 2, cy + 3.5)]
            tw = _text_w(n["text"], F)
            if n["side"] == "in":
                tx, anchor, bb = x - 4, "end", [x - 4 - tw, min(y, cy - F), x + w, max(y + h, cy + F / 2)]
            else:
                tx, anchor, bb = x + w + 4, "start", [x, min(y, cy - F), x + w + 4 + tw, max(y + h, cy + F / 2)]
            draw = (f'<title>{_esc(n["label"])}</title><rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" '
                    f'height="{_f(h)}" stroke="{PORT_FILL}" stroke-width="{SW}" fill="{PORT_FILL}" fill-opacity="0.13"/>'
                    f'<polyline points="{_pts(chev)}" fill="none" stroke="{PORT_FILL}" stroke-width="1"/>'
                    f'<text x="{_f(tx)}" y="{_f(cy + 0.35 * F)}" font-size="{_f(F)}" fill="{LABEL_FILL}" '
                    f'text-anchor="{anchor}">{_esc(n["text"])}</text>')
            items.append({"kind": "port", "comps": list(n["comps"]), "anchor": [round(mx, 1), round(cy, 1)],
                          "bbox": bb, "draw": draw, "hit": "", "highlight": "", "label": n["label"]})
        if hy.clear:  # for `clear_wires.wire_clashes`; lvs_export drops it
            items[-1]["node"] = nid
    if place:
        _place_labels(items)
    for it in items:
        it.pop("_lab", None)
    if kq > 1:
        def scale_sw(mo: re.Match[str]) -> str:
            return f'stroke-width="{_f(float(mo.group(1)) * kq)}"'
        for it in items:
            for key in ("draw", "hit", "highlight"):
                it[key] = re.sub(r'stroke-width="([0-9.]+)"', scale_sw, it[key])
    for it in items:  # the glyph keeps its own thin strokes
        if it["kind"] == "block" and it["hier"] in glyphs:
            it["draw"] += glyphs[it["hier"]]
    all_bb = [it["bbox"] for it in items]
    x0 = min(b[0] for b in all_bb) - MARGIN
    y0 = min(b[1] for b in all_bb) - MARGIN
    x1 = max(b[2] for b in all_bb) + MARGIN
    y1 = max(b[3] for b in all_bb) + MARGIN
    # no drawn title: the viewer's view-path bar shows each view's `title`
    w_, h_ = round(x1 - x0, 1), round(y1 - y0, 1)
    if w_ > MAX_ASPECT * h_:  # pad to 3:1 (below / right of the content)
        h_ = math.ceil(w_ / MAX_ASPECT * 10) / 10
    elif h_ > MAX_ASPECT * w_:
        w_ = math.ceil(h_ / MAX_ASPECT * 10) / 10
    for it in items:
        it["bbox"] = [round(v, 1) for v in it["bbox"]]
    s = min(pane[0] / w_, pane[1] / h_)
    fit = {"font": F, "secondary_font": round(f, 2), "scale": round(s, 4), "main_px": round(F * s, 2),
           "secondary_px": round(f * s, 2) if sec else None, "wrap": pos["wrap"][1] if pos["wrap"] else 1,
           "labels": mode, **({"cost": pos["cost"]} if hy.clear else {})}
    return {"viewBox": [round(x0, 1), round(y0, 1), w_, h_], "items": items, "fit": fit}


def _place_view(nodes: dict[str, dict[str, Any]], order: list[str], wires: list[dict[str, Any]], m: int, F: float,
                f: float, buses: dict[int, dict[str, Any]], kq: float = 1.0) -> dict[str, Any] | None:
    """Columns, rows (px) and boxes; with m > 1 the largest inner column becomes a grid of m sub-columns (None when
    no column has 2 m nodes). A bus column's sub-columns are separate parallel groups (no routing channels); other
    wrapped columns get a routing channel above every grid row."""
    col = dict(_view_columns(nodes, order, wires))
    linked = {w["src"] for w in wires} | {w["dst"] for w in wires}
    iso = [n for n in order if n not in linked]
    preds: dict[str, list[str]] = defaultdict(list)
    succs: dict[str, list[str]] = defaultdict(list)
    for w in wires:
        if w["src"] != w["dst"]:
            preds[w["dst"]].append(w["src"])
            succs[w["src"]].append(w["dst"])
    idx = {n: k for k, n in enumerate(order)}
    wrap: tuple[int, int] | None = None
    if m > 1:
        sizes = _inner_column_sizes(nodes, order, wires)
        c_big = max(sizes, key=lambda c: (sizes[c], -c)) if sizes else None
        if c_big is None or sizes[c_big] < 2 * m:
            return None
        wrap = (c_big, m)
    cols = sorted({col[n] for n in order if n not in iso})
    for n in iso:  # bottom left, out of the signal path (placed after the others)
        col[n] = cols[0] if cols else 0
    cols = sorted(set(col.values()))
    bus_k = {i for b in buses.values() for sd in ("in", "out") if b[sd] for i in b[sd]["wires"].values()}
    top: dict[str, float] = {}
    grid: dict[str, tuple[int, int]] = {}
    sub: dict[str, int] = {}
    geo = {"chan": 0.0, "pitch": 0.0, "smax": 0.0, "g0": 0.0}

    def centre(n: str) -> float:
        return top[n] + nodes[n]["S"] / 2

    def avg(lst: list[str]) -> float | None:
        v = [centre(p) for p in lst if p in top]
        return sum(v) / len(v) if v else None

    for c in cols:
        lst = sorted([n for n in order if col[n] == c and n not in iso],
                     key=lambda n: (avg(preds[n]) if avg(preds[n]) is not None else 1e18, idx[n]))
        if wrap and c == wrap[0]:
            q = math.ceil(len(lst) / m)
            smax = max(nodes[n]["S"] for n in lst)
            if c in buses:  # sub-column j holds members j q .. j q + q - 1, rows at the largest node pitch
                for k, n in enumerate(lst):
                    j, r = divmod(k, q)
                    sub[n] = j
                    top[n] = r * smax + (smax - nodes[n]["S"]) / 2
                continue
            chan = 2 * TRACK * (m - 1) + 6  # grid: sub-column j, row r; a routing channel above every row
            geo.update(chan=chan, smax=smax, pitch=smax + chan)
            for k, n in enumerate(lst):
                j, r = divmod(k, q)
                grid[n] = (j, r)
                top[n] = chan + r * geo["pitch"] + (smax - nodes[n]["S"]) / 2
            continue
        nxt = 0.0
        wants: list[float] = []
        for n in lst:
            a = avg(preds[n])
            want = a - nodes[n]["S"] / 2 if a is not None else nxt
            top[n] = max(want, nxt)
            nxt = top[n] + nodes[n]["S"]
            if a is not None:
                wants.append(want - top[n])
        if wants:  # centre the packed column on what its nodes want (packing only pushes down)
            d = sum(wants) / len(wants)
            for n in lst:
                top[n] += d
    for c in reversed(cols):  # sources re-centred on their successors (columns without predecessors)
        lst = [n for n in order if col[n] == c and n not in iso]
        if not lst or any(preds[n] for n in lst) or (wrap and c == wrap[0]):
            continue
        sc_ = {n: [centre(s) for s in succs[n]] for n in lst}
        nxt = 0.0
        wants = []
        for n in sorted(lst, key=lambda n: ((sum(sc_[n]) / len(sc_[n])) if sc_[n] else 1e18, idx[n])):
            want = sum(sc_[n]) / len(sc_[n]) - nodes[n]["S"] / 2 if sc_[n] else nxt
            top[n] = max(want, nxt)
            nxt = top[n] + nodes[n]["S"]
            if sc_[n]:
                wants.append(want - top[n])
        if wants:
            d = sum(wants) / len(wants)
            for n in lst:
                top[n] += d
    lo = min(top.values()) if top else 0.0
    top = {n: t - lo for n, t in top.items()}
    geo["g0"] = -lo
    # x: column widths, gaps sized by the wires turning in them, the xN labels at their ends and the bus trunks
    content = [n for n in order if n not in iso]
    colw = {c: max([nodes[n]["cw"] for n in content if col[n] == c] or [0.0]) for c in cols}
    def lab_w(n: int) -> float:
        return _text_w(f"x{n}", f) + 6

    sub_w, sub_gap = 0.0, SUB_GAP
    if grid:  # a sub-gap also holds the staggered source risers of the electrical wires out of its sub-column
        sub_w = colw[wrap[0]]  # type: ignore[index]
        for j in range(m - 1):
            ej = [w for w in wires if not w["flow"] and grid.get(w["src"], (-1,))[0] == j]
            if ej:
                sub_gap = max(sub_gap, 12 + _riser_room(ej, f))
        colw[wrap[0]] = m * sub_w + (m - 1) * sub_gap  # type: ignore[index]

    def blab_w(n: int) -> float:  # bus geometry scales with the stroke factor kq
        return _text_w(f"x{n}", f) + 6 * kq

    bus: dict[int, dict[str, Any]] = {}
    for c, b in buses.items():
        mem = b["members"]
        js = {n: sub.get(n, 0) for n in mem}
        mm = max(js.values()) + 1  # sub-columns in use
        g: dict[str, Any] = {"mm": mm, "sub": js, "sub_w": colw[c], "kq": kq}
        if all(nodes[n]["kind"] == "port" for n in mem):  # port labels inside the cell, beside the port box
            g["sub_w"] = max(nodes[n]["w"] + 4 + _text_w(nodes[n]["text"], F) for n in mem)
        # an out tap repeats no count its member's in tap already shows
        g["outlab"] = not (b["in"] and b["out"] and all(
            wires[b["in"]["wires"][n]]["n"] == wires[b["out"]["wires"][n]]["n"] for n in mem))
        for sd in ("in", "out"):
            if not b[sd]:
                g["z" + sd], g["N" + sd], g["Nj" + sd] = 0.0, 0, []
                continue
            ns = {n: wires[k]["n"] for n, k in b[sd]["wires"].items()}
            g["z" + sd] = max([TAP_MIN * kq] + [blab_w(v) for v in ns.values()
                                                if v > 1 and (sd == "in" or g["outlab"])])
            g["N" + sd] = sum(ns.values())
            g["Nj" + sd] = [sum(v for n, v in ns.items() if js[n] == j) for j in range(mm)]
        g["cell"] = g["zin"] + g["sub_w"] + g["zout"]
        colw[c] = mm * g["cell"] + (mm - 1) * BUS_GAP * kq
        bus[c] = g
    gap: dict[int, float] = {}
    for k, c in enumerate(cols[:-1]):
        nxt_c = cols[k + 1]
        into = [w for i, w in enumerate(wires) if col[w["dst"]] == nxt_c and w["flow"] and i not in bus_k]
        zt = max([lab_w(w["n"]) for w in into if w["n"] > 1 and w["label_at"] == "t"] or [0])
        zs = max([lab_w(w["n"]) for i, w in enumerate(wires) if col[w["src"]] == c and w["n"] > 1
                  and w["label_at"] == "s" and i not in bus_k and w["flow"]] or [0])
        ele_w = [w for w in wires if not w["flow"] and col[w["src"]] == c
                 and grid.get(w["src"], (m - 1,))[0] == m - 1]  # (inner sub-columns: in their sub-gap)
        ele = bool(ele_w)  # one riser per wire, with room for its label beside it (`_riser_room`)
        ze = _riser_room(ele_w, f)
        zb = 0.0  # trunk label, plus the first or last bus label of a wrapped bus column
        if nxt_c in bus and buses[nxt_c]["in"]:
            g = bus[nxt_c]
            zb += blab_w(g["Nin"]) + (TRUNK_IN * kq if g["mm"] > 1 else 0)
        if c in bus and buses[c]["out"]:
            g = bus[c]
            zb += blab_w(g["Nout"]) + (TRUNK_IN * kq if g["mm"] > 1 else 0)
        busy = into or zs or ele or zb
        gap[c] = (max(GAP_MIN, 12 + WIRE_STEP * len(into) + zt + zs + (12 + ze if ele else 0) + zb) if busy
                  else GAP_MIN)
    colx: dict[int, float] = {}
    x = 0.0
    for c in cols:
        colx[c] = x
        x += colw[c] + gap.get(c, 0)
    box: dict[str, tuple[float, float, float, float]] = {}
    for n in content:
        c = col[n]
        if c in bus:
            g = bus[c]
            x0 = colx[c] + g["sub"][n] * (g["cell"] + BUS_GAP * kq)
            if nodes[n]["kind"] == "port":  # box at the bus side, label on the far side
                bx = x0 + g["zin"] + (0.0 if nodes[n]["side"] == "out" else g["sub_w"] - nodes[n]["w"])
            else:
                bx = x0 + g["zin"] + (g["sub_w"] - nodes[n]["w"]) / 2
        elif n in grid:
            bx = colx[c] + grid[n][0] * (sub_w + sub_gap) + (sub_w - nodes[n]["w"]) / 2
        else:
            bx = colx[c] + (colw[c] - nodes[n]["w"]) / 2
        box[n] = (bx, top[n] + VGAP / 2, nodes[n]["w"], nodes[n]["h"])
    for c, g in bus.items():
        g["xin"] = [colx[c] + j * (g["cell"] + BUS_GAP * kq) for j in range(g["mm"])]
        g["xout"] = [v + g["cell"] for v in g["xin"]]
        mb = [box[n] for n in buses[c]["members"]]
        g["ytop"] = min(b[1] for b in mb) - 6 * kq
        g["ybot"] = max(b[1] + b[3] for b in mb) + 6 * kq
    # isolated nodes: bottom left, bottom-aligned with the content when that corner is free, else below everything
    bottom = max([box[n][1] + box[n][3] + nodes[n]["below"] for n in content] or [0.0])
    for c, g in bus.items():
        if g["mm"] > 1 and buses[c]["out"]:
            bottom = max(bottom, g["ybot"] + f + 4 * kq)
    x_lim = colx[cols[1]] if len(cols) > 1 else math.inf
    y = bottom
    for n in reversed(iso):
        w_, h_ = nodes[n]["w"], nodes[n]["h"] + nodes[n]["below"]
        cand = (colx[cols[0]], y - h_)
        hits = any(cand[0] < b[0] + b[2] + 6 and b[0] < cand[0] + w_ + 6 and cand[1] < b[1] + b[3] + 6
                   and b[1] < cand[1] + h_ + 6 for k, b in box.items() if k not in iso)
        if hits or cand[0] + w_ > x_lim - 6:
            break
        box[n] = (cand[0], cand[1], nodes[n]["w"], nodes[n]["h"])
        y = cand[1] - 2 * VGAP
    y = bottom + 2 * VGAP
    for n in iso:
        if n not in box:
            box[n] = (colx[cols[0]], y, nodes[n]["w"], nodes[n]["h"])
            y += nodes[n]["h"] + nodes[n]["below"] + VGAP
    return {"col": col, "cols": cols, "box": box, "grid": grid, "wrap": wrap, "geo": geo, "colx": colx,
            "colr": {c: colx[c] + colw[c] for c in cols}, "bus": bus, "buses": buses, "iso": iso}


def _route_view(nodes: dict[str, dict[str, Any]], wires: list[dict[str, Any]], pos: dict[str, Any],
                f: float) -> list[dict[str, Any]]:
    """Wire items (drawn first, below the nodes)."""
    box, col, grid, geo = pos["box"], pos["col"], pos["grid"], pos["geo"]
    m = pos["wrap"][1] if pos["wrap"] else 1

    def cy(n: str) -> float:
        return box[n][1] + box[n][3] / 2

    def band_top(r: int) -> float:
        return geo["g0"] + geo["chan"] + r * geo["pitch"]

    def track_in(n: str) -> float:  # channel track above the node's grid row, wire into sub-column j >= 1
        j, r = grid[n]
        return band_top(r) - 3 - TRACK * (j - 1)

    def track_out(n: str) -> float:  # channel track below the node's grid row, wire out of sub-column j <= m - 2
        j, r = grid[n]
        return band_top(r) + geo["smax"] + 3 + TRACK * (m - 2 - j)

    def wrapped_in(n: str) -> bool:
        return n in grid and grid[n][0] >= 1

    def wrapped_out(n: str) -> bool:
        return n in grid and grid[n][0] <= m - 2

    def eff_dst_y(w: dict[str, Any]) -> float:
        return track_in(w["dst"]) if wrapped_in(w["dst"]) else cy(w["dst"])

    def eff_src_y(w: dict[str, Any]) -> float:
        return track_out(w["src"]) if wrapped_out(w["src"]) else cy(w["src"])

    bus, buses = pos["bus"], pos["buses"]
    bus_k = {i for b in buses.values() for sd in ("in", "out") if b[sd] for i in b[sd]["wires"].values()}

    def bus_y(c: int, sd: str) -> float:  # where a trunk meets its buses
        g = bus[c]
        if g["mm"] > 1:
            return float(g["ytop"] if sd == "in" else g["ybot"])
        ys = [cy(n) for n in buses[c]["members"]]
        return (min(ys) + max(ys)) / 2

    right: dict[str, list[Any]] = defaultdict(list)
    left: dict[str, list[Any]] = defaultdict(list)
    bottom: dict[str, list[Any]] = defaultdict(list)
    for k, w in enumerate(wires):
        if k in bus_k:
            continue
        right[w["src"]].append(k)
        (left if w["flow"] else bottom)[w["dst"]].append(k)
    for c, b in buses.items():  # one slot per trunk
        if b["in"]:
            right[b["in"]["node"]].append(("bus", c))
        if b["out"]:
            left[b["out"]["node"]].append(("bus", c))

    def rkey(k: Any) -> tuple[float, float, int]:
        if isinstance(k, tuple):
            return (bus_y(k[1], "in"), bus[k[1]]["xin"][0], -1)
        return (eff_dst_y(wires[k]), box[wires[k]["dst"]][0], k)

    def lkey(k: Any) -> tuple[float, float, int]:
        if isinstance(k, tuple):
            return (bus_y(k[1], "out"), bus[k[1]]["xout"][-1], -1)
        return (eff_src_y(wires[k]), box[wires[k]["src"]][0], k)

    for n in right:
        right[n].sort(key=rkey)
    for n in left:
        left[n].sort(key=lkey)
    ext = _node_extents(nodes, box, f / SECONDARY)
    routes: list[list[tuple[float, float]]] = []

    def slot_y(n: str, lst: list[Any], k: Any) -> float:
        return _ports_y(box[n], len(lst), lst.index(k))

    def zone(w: dict[str, Any]) -> float:
        return _text_w(f"x{w['n']}", f) + 6 if w["n"] > 1 else 0.0

    def src_r(k: int) -> float:
        b = box[wires[k]["src"]]
        return float(b[0] + b[2])

    # electrical wires, one source riser x per wire. Per target, lane q (q = 0 on top) and target riser q are
    # ordered so the lanes nest without crossing each other's risers: sources right of the target (lanes run left)
    # take the target risers right to left and the upper source the lower lane, sources left of it the reverse
    tdir = {t: 1 if sum(1 if box[t][0] + box[t][2] / 2 >= src_r(k) else -1 for k in ks) >= 0 else -1
            for t, ks in bottom.items()}
    for t, ks in bottom.items():
        sg = tdir[t]
        def tkey(k: int, sg: int = sg) -> tuple[float, float, int]:
            return (-sg * box[wires[k]["src"]][0], sg * slot_y(wires[k]["src"], right[wires[k]["src"]], k), k)

        ks.sort(key=tkey)

    def lane_y(k: int) -> float:
        t = wires[k]["dst"]
        return lane_base[t] + 6 + 3 * bottom[t].index(k)

    def xe_of(k: int) -> float:
        t = wires[k]["dst"]
        q, n = bottom[t].index(k), len(bottom[t])
        return float(box[t][0] + 4 + nodes[t].get("pitch", 4) * (q if tdir[t] > 0 else n - 1 - q))

    # source risers: per source column, staggered left to right: lanes running right deepest first, then lanes
    # running left shallowest first, so a riser crosses no lane of its own column; a labelled lane gets room for its
    # xN beside its riser, on the side the lane runs (right of it for a lane running right), where it is the only
    # line under the label (a staircase); else RISER_STEP apart; each riser outside every node its vertical run
    # crosses (`_riser_x`). Lane bases are allocated
    # target by target, each band below the lanes already placed over its x-span (no two lanes share a line), and
    # settled with the risers (the riser span depends on the lane, the lane span on the risers)
    ele_cols: dict[tuple[int, int], list[int]] = defaultdict(list)  # per column and sub-column of a wrapped one
    for ks in bottom.values():
        for k in ks:
            ele_cols[(col[wires[k]["src"]], grid.get(wires[k]["src"], (0,))[0])].append(k)
    for ks in ele_cols.values():
        ks.sort()
    isos = set(pos["iso"])
    riser: dict[int, float] = {}
    for ks in ele_cols.values():
        x0 = max(src_r(k) for k in ks) + 6
        riser.update({k: x0 + RISER_STEP * i for i, k in enumerate(ks)})

    def room(k: int) -> float:  # an xN label beside a riser, 3 clear on each side
        return _text_w(f"x{wires[k]['n']}", f) + 6 if wires[k]["n"] > 1 else 0.0

    t_order = sorted(bottom, key=lambda t: (box[t][1] + box[t][3], box[t][0], t))
    lane_base: dict[str, float] = {}
    for _ in range(3):
        lane_base = {}
        taken: list[tuple[float, float, float, float]] = []
        for t in t_order:
            lane_base[t] = _lane_base(t, bottom[t], box, ext, isos, riser, taken)
            for q, k in enumerate(bottom[t]):
                xa, xb = sorted((riser[k], xe_of(k)))
                y = lane_base[t] + 6 + 3 * q
                taken.append((xa, y - 1.5, xb, y + 1.5))
        new: dict[int, float] = {}
        for ks in ele_cols.values():
            x0 = max(src_r(k) for k in ks) + 6
            seq = (sorted([k for k in ks if tdir[wires[k]["dst"]] > 0], key=lambda k: (-lane_y(k), k))
                   + sorted([k for k in ks if tdir[wires[k]["dst"]] < 0], key=lambda k: (lane_y(k), k)))
            x, last = -math.inf, None
            for k in seq:
                goes_left = tdir[wires[k]["dst"]] < 0
                lo = x0 + (max(0.0, room(k) - 3) if goes_left else 0.0)
                if last is not None:
                    lo = max(lo, x + max(RISER_STEP, 0.0 if tdir[wires[last]["dst"]] < 0 else room(last),
                                         room(k) if goes_left else 0.0))
                x = _riser_x(lo, slot_y(wires[k]["src"], right[wires[k]["src"]], k), lane_y(k), ext, isos)
                new[k], last = x, k
        riser = new

    # main-gap turn x per wire: grouped by the target column, staggered so a fan does not cross itself
    turn: dict[int, float] = {}
    groups: dict[int, list[tuple[float, float, int]]] = defaultdict(list)
    ends: dict[int, tuple[float, float, float, float]] = {}
    for k, w in enumerate(wires):
        s, t = w["src"], w["dst"]
        if not w["flow"] or col[t] <= col[s] or k in bus_k:
            continue
        x1 = pos["colr"][col[s]] if wrapped_out(s) else box[s][0] + box[s][2]
        y1 = track_out(s) if wrapped_out(s) else slot_y(s, right[s], k)
        x2 = pos["colx"][col[t]] if wrapped_in(t) else box[t][0]
        y2 = track_in(t) if wrapped_in(t) else slot_y(t, left[t], k)
        ends[k] = (x1, y1, x2, y2)
        groups[col[t]].append((y1, y2, k))
    for c, lst in groups.items():
        prev = [cc for cc in pos["cols"] if cc < c]
        xa = (pos["colr"][prev[-1]] if prev else min(ends[k][0] for _, _, k in lst)) + 6
        xb = pos["colx"][c] - 6
        xa += max([zone(wires[k]) for _, _, k in lst if wires[k]["label_at"] == "s"] or [0])
        xb -= max([zone(wires[k]) for _, _, k in lst if wires[k]["label_at"] == "t"] or [0])
        if xb - xa < 2:
            xa = xb = (xa + xb) / 2
        lst.sort()
        down = [k for y1, y2, k in lst if y2 > y1 + 0.05]
        up = [k for y1, y2, k in lst if y2 < y1 - 0.05]
        for q, k in enumerate(down):
            turn[k] = xb - (q + 0.5) * (xb - xa) / len(down)
        for q, k in enumerate(up):
            turn[k] = xa + (q + 0.5) * (xb - xa) / len(up)
    items: list[dict[str, Any]] = []
    for k, w in enumerate(wires):
        if k in bus_k:
            continue
        s, t = w["src"], w["dst"]
        bs, bt = box[s], box[t]
        if not w["flow"]:
            x1 = bs[0] + bs[2]
            y1 = slot_y(s, right[s], k)
            xe = xe_of(k)
            ye = bt[1] + bt[3] - nodes[t].get("foot", 0.0)
            lane = lane_y(k)
            xs = riser[k]
            pts = [(x1, y1), (xs, y1), (xs, lane), (xe, lane), (xe, ye)]
        elif k in ends:
            x1, y1, x2, y2 = ends[k]
            pre: list[tuple[float, float]] = []
            post: list[tuple[float, float]] = []
            if wrapped_out(s):  # out of an inner sub-column: into the sub-gap, down to the channel track
                ys = slot_y(s, right[s], k)
                xg = bs[0] + bs[2] + 4
                pre = [(bs[0] + bs[2], ys), (xg, ys), (xg, y1)]
            if wrapped_in(t):  # along the channel track to the sub-gap before the target, down into it
                yt = slot_y(t, left[t], k)
                xg = bt[0] - 4
                post = [(xg, y2), (xg, yt), (bt[0], yt)]
            xm = turn.get(k, (x1 + x2) / 2)
            main = [(x1, y1), (xm, y1), (xm, y2), (x2, y2)] if abs(y1 - y2) > 0.05 else [(x1, y1), (x2, y2)]
            pts = _dedupe(pre + main + post)
        else:  # back edge or same column: loop above both boxes
            x1 = bs[0] + bs[2]
            y1 = slot_y(s, right[s], k)
            x2 = bt[0]
            y2 = slot_y(t, left[t], k)
            top_ = min(bs[1], bt[1]) - 12
            pts = [(x1, y1), (x1 + 8, y1), (x1 + 8, top_), (x2 - 8, top_), (x2 - 8, y2), (x2, y2)]
        routes.append(pts)
        p = _pts(pts)
        dash = ' stroke-dasharray="4 3"' if w["kind"] == "electrical" else ""
        draw = (f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="1.3" opacity="0.75" '
                f'stroke-linejoin="round"{dash}/>')
        xs_, ys_ = [q[0] for q in pts], [q[1] for q in pts]
        bb = [min(xs_), min(ys_), max(xs_), max(ys_)]
        lab_meta = None
        if w["n"] > 1:
            lab = f"x{w['n']}"
            tw = _text_w(lab, f)
            if not w["flow"]:  # on the lane, beside its source riser (the staircase step)
                xe_, xs_, ln = pts[3][0], pts[1][0], pts[2][1]
                lx, ly, anc = (xs_ + 3, ln - 2.5, "start") if xe_ >= xs_ else (xs_ - 3, ln - 2.5, "end")
            elif w["label_at"] == "s" and k in ends and wrapped_out(s):  # beside the column, clear of the channel
                lx, ly, anc = pos["colr"][col[s]] + 3, ends[k][1] - 2.5, "start"
            elif w["label_at"] == "t" and k in ends and wrapped_in(t):
                lx, ly, anc = pos["colx"][col[t]] - 3, ends[k][3] - 2.5, "end"
            else:
                lx, ly, anc = _label_spot(pts, tw, w["label_at"])
            x_lo = lx if anc == "start" else lx - tw
            line_bb = list(bb)
            bb = [min(bb[0], x_lo), min(bb[1], ly - f), max(bb[2], x_lo + tw), bb[3]]
            draw += _label_svg(lab, lx, ly, anc, f)
            lab_meta = {"s": lab, "x": lx, "y": ly, "anc": anc, "f": f, "at": w["label_at"], "pts": pts,
                        "line_bb": line_bb, "up": 2.5}
        comps = list(w["comps"])
        hit = f'<polyline points="{p}" fill="none" stroke="transparent" stroke-width="8" pointer-events="stroke"/>'
        hl = (f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="6" opacity="0.3" '
              f'stroke-linejoin="round"/><polyline points="{p}" fill="none" stroke="currentColor" stroke-width="2.2" '
              f'stroke-linejoin="round"/>')
        mid = pts[len(pts) // 2]
        items.append({"kind": "wire", "comps": comps, "anchor": [round(mid[0], 1), round(mid[1], 1)], "bbox": bb,
                      "draw": draw, "hit": hit if comps else "", "highlight": hl if comps else ""})
        if lab_meta:
            items[-1]["_lab"] = lab_meta
    for c, b in buses.items():
        items += _bus_items(c, b, bus[c], wires, box, f,
                            slot_y(b["in"]["node"], right[b["in"]["node"]], ("bus", c)) if b["in"] else 0.0,
                            slot_y(b["out"]["node"], left[b["out"]["node"]], ("bus", c)) if b["out"] else 0.0)
    _clear_isolated(pos, nodes, ext, routes)
    return items


def _riser_room(ws: list[dict[str, Any]], f: float) -> float:
    """Width the staggered source risers of the electrical wires ws take in one gap (an estimate from above, for the
    gap size): per wire its xN label (3 clear on each side), or RISER_STEP when it has none."""
    return sum(_text_w(f"x{w['n']}", f) + 6 if w["n"] > 1 else RISER_STEP for w in ws)


def _seg_crosses(a: tuple[float, float], b: tuple[float, float], bx: tuple[float, float, float, float],
                 m: float = 0.5) -> bool:
    """Axis-parallel segment a-b through the interior of box (x, y, w, h) shrunk by m (touching an edge is not)."""
    x0, y0, x1, y1 = bx[0] + m, bx[1] + m, bx[0] + bx[2] - m, bx[1] + bx[3] - m
    if abs(a[1] - b[1]) < 1e-9:
        return y0 < a[1] < y1 and min(a[0], b[0]) < x1 and max(a[0], b[0]) > x0
    if abs(a[0] - b[0]) < 1e-9:
        return x0 < a[0] < x1 and min(a[1], b[1]) < y1 and max(a[1], b[1]) > y0
    return False


def _lane_base(t: str, ks: list[int], box: dict[str, tuple[float, float, float, float]],
               ext: dict[str, tuple[float, float, float, float]], iso: set[str], riser: dict[int, float],
               taken: list[tuple[float, float, float, float]] | None = None) -> float:
    """y above the lanes of the electrical wires ks into the bottom of node t (lane q at base + 6 + 3 q, run from the
    source riser (riser[k]) to its target riser under t). The lanes run below every node their x-span crosses (ext:
    the node with its label): the base steps down below each node the lane band cuts until the band is clear (and
    below the lanes already taken, (x0, y - 1.5, x1, y + 1.5) each), but the last lane never below the top of a node
    under t that the target risers would then cut (blocked: as low as that allows). Isolated nodes are moved out of
    the way afterwards (`_clear_isolated`)."""
    bt = box[t]
    ye = bt[1] + bt[3]
    xr = [bt[0] + 4 + 4 * q for q in range(len(ks))]
    xs = xr + [riser[k] for k in ks]
    lo, hi = min(xs), max(xs)
    band = 6 + 3 * (len(ks) - 1)  # first to last lane below the base
    lim = min([e[1] for o, e in ext.items() if o != t and o not in iso and e[1] >= ye - 1e-6
               and e[0] < xr[-1] and e[2] > xr[0]] or [math.inf])
    base = ye
    while True:
        cut = [e[3] for e in [e for o, e in ext.items() if o not in iso] + (taken or [])
               if e[0] < hi and e[2] > lo and e[1] < base + band + 2 and e[3] > base + 4]
        nb = max([base, *cut])
        if nb <= base + 1e-9:
            return base
        if nb + band > lim + 1e-9:  # as far down as the riser limit allows
            return max(base, lim - band)
        base = nb


def _riser_x(x: float, ya: float, yb: float, ext: dict[str, tuple[float, float, float, float]],
             iso: set[str]) -> float:
    """x of a source riser from ya to yb, starting at x (source right edge + 6): moved right, 6 past each node (with
    its label) whose extent the vertical run would cross, until it crosses none."""
    lo, hi = min(ya, yb), max(ya, yb)
    for _ in range(64):
        hit = [e[2] for o, e in ext.items() if o not in iso and e[0] - 1 < x < e[2] + 1 and e[1] < hi and e[3] > lo]
        if not hit:
            break
        x = max(hit) + 6
    return x


def _node_extents(nodes: dict[str, dict[str, Any]], box: dict[str, tuple[float, float, float, float]],
                  F: float) -> dict[str, tuple[float, float, float, float]]:
    """(x0, y0, x1, y1) of each node with its label, as `_render_view` draws it (device label below the symbol,
    port label beside the port box)."""
    out: dict[str, tuple[float, float, float, float]] = {}
    for n, (x, y, w, h) in box.items():
        nd = nodes[n]
        if nd["kind"] == "device" and not nd.get("inside"):
            tw = _text_w(nd["text"], F)
            out[n] = (min(x, x + w / 2 - tw / 2), y, max(x + w, x + w / 2 + tw / 2), y + h + nd["below"])
        elif nd["kind"] == "port":
            tw, cy = _text_w(nd["text"], F), y + h / 2
            y0, y1 = min(y, cy - F), max(y + h, cy + F / 2)
            out[n] = (x - 4 - tw, y0, x + w, y1) if nd["side"] == "in" else (x, y0, x + w + 4 + tw, y1)
        else:
            out[n] = (x, y, x + w, y + h + nd["below"])
    return out


def _clear_isolated(pos: dict[str, Any], nodes: dict[str, dict[str, Any]],
                    ext: dict[str, tuple[float, float, float, float]], routes: list[list[tuple[float, float]]]) -> None:
    """Isolated nodes (no wires) stack below everything when a routed wire crosses one of them."""
    box, iso = pos["box"], pos["iso"]
    segs = [(a, b) for pts in routes for a, b in zip(pts, pts[1:], strict=False)]
    if not any(_seg_crosses(a, b, (ext[n][0], ext[n][1], ext[n][2] - ext[n][0], ext[n][3] - ext[n][1]))
               for n in iso for a, b in segs):
        return
    y = max([p[1] for pts in routes for p in pts] + [e[3] for o, e in ext.items() if o not in iso]) + 2 * VGAP
    for n in iso:
        box[n] = (box[n][0], y, box[n][2], box[n][3])
        y += box[n][3] + nodes[n]["below"] + VGAP


def _wire_item(pts: list[tuple[float, float]], comps: list[str], f: float, label: str = "",
               lab: tuple[float, float, str] | None = None, width: float = 1.3,
               hl_pts: list[tuple[float, float]] | None = None, dashed: bool = False) -> dict[str, Any]:
    """One wire item: polyline (stroke `width`, dashed for electrical wires), optional xN label at lab = (x, baseline y, anchor); a comps-bearing
    wire highlights hl_pts (default its own points)."""
    p = _pts(pts)
    dash = ' stroke-dasharray="4 3"' if dashed else ""
    draw = (f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="{_f(width)}" opacity="0.75" '
            f'stroke-linejoin="round"{dash}/>')
    xs_, ys_ = [q[0] for q in pts], [q[1] for q in pts]
    bb = [min(xs_), min(ys_), max(xs_), max(ys_)]
    lab_meta = None
    if label and lab:
        lx, ly, anc = lab
        tw = _text_w(label, f)
        x_lo = lx if anc == "start" else lx - tw
        line_bb = list(bb)
        bb = [min(bb[0], x_lo), min(bb[1], ly - f), max(bb[2], x_lo + tw), max(bb[3], ly + 0.25 * f)]
        draw += _label_svg(label, lx, ly, anc, f)
        # bus labels: a start-anchored label belongs to the start of the line, an end-anchored one to its end
        lab_meta = {"s": label, "x": lx, "y": ly, "anc": anc, "f": f, "at": "s" if anc == "start" else "t",
                    "pts": pts, "line_bb": line_bb, "up": (pts[0][1] if anc == "start" else pts[-1][1]) - ly}
    hit = hl = ""
    if comps:
        q = _pts(hl_pts or pts)
        hit = f'<polyline points="{p}" fill="none" stroke="transparent" stroke-width="8" pointer-events="stroke"/>'
        hl = (f'<polyline points="{q}" fill="none" stroke="currentColor" stroke-width="6" opacity="0.3" '
              f'stroke-linejoin="round"/><polyline points="{q}" fill="none" stroke="currentColor" stroke-width="2.2" '
              f'stroke-linejoin="round"/>')
    mid = ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2) if len(pts) == 2 else pts[len(pts) // 2]
    out: dict[str, Any] = {"kind": "wire", "comps": list(comps), "anchor": [round(mid[0], 1), round(mid[1], 1)],
                           "bbox": bb, "draw": draw, "hit": hit, "highlight": hl}
    if lab_meta:
        out["_lab"] = lab_meta
    return out


def _bus_items(c: int, b: dict[str, Any], g: dict[str, Any], wires: list[dict[str, Any]],
               box: dict[str, tuple[float, float, float, float]], f: float, sy: float,
               ty: float) -> list[dict[str, Any]]:
    """Trunk, one vertical bus per sub-column and one tap per member, on the in side and the out side of bus column
    c. Trunks and buses carry no comps; a tap carries its member wire's comps and highlights the whole path back to
    the trunk end. Wrapped: the in trunk feeds a line above the sub-columns, the out buses join a line below them."""
    out: list[dict[str, Any]] = []
    mm = g["mm"]
    by_j: dict[int, list[str]] = defaultdict(list)
    for n in b["members"]:
        by_j[g["sub"][n]].append(n)

    def ycen(n: str) -> float:
        return box[n][1] + box[n][3] / 2

    def x(n: int) -> str:
        return f"x{n}"

    ele = {sd: bool(b[sd]) and any(wires[k]["kind"] == "electrical" for k in b[sd]["wires"].values()) for sd in ("in", "out")}
    kq = g["kq"]
    up, dx = 2.5 * kq, 3 * kq  # label baseline above its line, label offset from its line end
    if b["in"]:
        s = b["in"]["node"]
        sx = box[s][0] + box[s][2]
        if mm == 1:
            xb = g["xin"][0]
            trunk = [(sx, sy), (xb, sy)]
            heads = {0: trunk}
            ys = [ycen(n) for n in b["members"]] + [sy]
            out.append(_wire_item(trunk, [], f, x(g["Nin"]), (sx + dx, sy - up, "start"), BUS_W, dashed=ele["in"]))
            out.append(_wire_item([(xb, min(ys)), (xb, max(ys))], [], f, width=BUS_W, dashed=ele["in"]))
        else:
            xt = g["xin"][0] - TRUNK_IN * kq
            yt = g["ytop"]
            trunk = [(sx, sy), (xt, sy), (xt, yt), (g["xin"][-1], yt)]
            out.append(_wire_item(_dedupe(trunk), [], f, x(g["Nin"]), (sx + dx, sy - up, "start"), BUS_W, dashed=ele["in"]))
            heads = {}
            for j in range(mm):
                xb = g["xin"][j]
                heads[j] = [(sx, sy), (xt, sy), (xt, yt), (xb, yt)]
                yl = max(ycen(n) for n in by_j[j])
                out.append(_wire_item([(xb, yt), (xb, yl)], [], f, x(g["Njin"][j]), (xb + dx, yt - up, "start"),
                                      BUS_W, dashed=ele["in"]))
        for n in b["members"]:
            w = wires[b["in"]["wires"][n]]
            j, yn, bl = g["sub"][n], ycen(n), box[n][0]
            xb = g["xin"][j]
            tap = [(xb, yn), (bl, yn)]
            out.append(_wire_item(tap, w["comps"], f, x(w["n"]) if w["n"] > 1 else "", (bl - dx, yn - up, "end"),
                                  hl_pts=_dedupe(heads[j] + [(xb, yn), (bl, yn)]), dashed=ele["in"]))
    if b["out"]:
        t = b["out"]["node"]
        tx = box[t][0]
        if mm == 1:
            xb = g["xout"][0]
            trunk = [(xb, ty), (tx, ty)]
            tails = {0: trunk}
            ys = [ycen(n) for n in b["members"]] + [ty]
            out.append(_wire_item(trunk, [], f, x(g["Nout"]), (tx - dx, ty - up, "end"), BUS_W, dashed=ele["out"]))
            out.append(_wire_item([(xb, min(ys)), (xb, max(ys))], [], f, width=BUS_W, dashed=ele["out"]))
        else:
            xt = g["xout"][-1] + TRUNK_IN * kq
            yb = g["ybot"]
            trunk = [(g["xout"][0], yb), (xt, yb), (xt, ty), (tx, ty)]
            out.append(_wire_item(_dedupe(trunk), [], f, x(g["Nout"]), (tx - dx, ty - up, "end"), BUS_W, dashed=ele["out"]))
            tails = {}
            for j in range(mm):
                xb = g["xout"][j]
                tails[j] = [(xb, yb), (xt, yb), (xt, ty), (tx, ty)]
                yf = min(ycen(n) for n in by_j[j])
                out.append(_wire_item([(xb, yf), (xb, yb)], [], f, x(g["Njout"][j]),
                                      (xb - dx, yb + 0.72 * f + dx, "end"), BUS_W, dashed=ele["out"]))
        for n in b["members"]:
            w = wires[b["out"]["wires"][n]]
            j, yn, br = g["sub"][n], ycen(n), box[n][0] + box[n][2]
            xb = g["xout"][j]
            tap = [(br, yn), (xb, yn)]
            out.append(_wire_item(tap, w["comps"], f, x(w["n"]) if w["n"] > 1 and g["outlab"] else "",
                                  (br + dx, yn - up, "start"),
                                  hl_pts=_dedupe([(br, yn), (xb, yn)] + tails[j]), dashed=ele["out"]))
    return out


def _label_spot(pts: list[tuple[float, float]], tw: float, at: str) -> tuple[float, float, str]:
    """(x, y, anchor) of an xN label: above the first horizontal segment from the labelled end that is long enough,
    against the segment's end toward the labelled end (a wire running right to left, e.g. an electrical lane into the
    bottom of a node, gets its source label at the right end of the lane); else at the end point."""
    segs = list(zip(pts, pts[1:], strict=False))
    order = list(reversed(segs)) if at == "t" else segs
    for a, b in order:
        if abs(a[1] - b[1]) < 1e-6 and abs(a[0] - b[0]) >= tw + 6:
            e, o = (b, a) if at == "t" else (a, b)
            if e[0] >= o[0]:
                return e[0] - 3, a[1] - 2.5, "end"
            return e[0] + 3, a[1] - 2.5, "start"
    if at == "t":
        return pts[-1][0] - 3, pts[-1][1] - 2.5, "end"
    return pts[0][0] + 3, pts[0][1] - 2.5, "start"


def _label_svg(s: str, x: float, y: float, anc: str, f: float) -> str:
    return (f'<text x="{_f(x)}" y="{_f(y)}" font-size="{_f(f)}" fill="currentColor" '
            f'text-anchor="{anc}">{s}</text>')


def text_box(s: str, x: float, y: float, size: float, anc: str) -> tuple[float, float, float, float]:
    """Extent of a text element (x0, y0, x1, y1): width from TEXT_EM, ascent 0.75 and descent 0.2 of the font size."""
    tw = _text_w(s, size)
    x0 = x if anc == "start" else x - tw if anc == "end" else x - tw / 2
    return (x0, y - 0.75 * size, x0 + tw, y + 0.2 * size)


def _boxes_hit(a: Any, b: Any, pad: float = 0.0) -> bool:
    return bool(a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad)


_TEXT_RE = re.compile(r'<text x="([-0-9.]+)" y="([-0-9.]+)" font-size="([0-9.]+)"[^>]*?text-anchor="(\w+)"[^>]*>'
                      r'([^<]*)</text>')


def text_overlaps(items: list[dict[str, Any]], tol: float = 0.05) -> list[tuple[int, str, int, str]]:
    """Pairs of text elements of different items whose extents (`text_box`) overlap by more than tol:
    [(item i, text, item j, text)]. The schematic views keep this empty (label placement, `_place_labels`)."""
    t = [(i, m[5], text_box(m[5], float(m[1]), float(m[2]), float(m[3]), m[4]))
         for i, it in enumerate(items) for m in _TEXT_RE.finditer(it["draw"])]
    return [(p[0], p[1], q[0], q[1]) for k, p in enumerate(t) for q in t[k + 1:]
            if p[0] != q[0] and _boxes_hit(p[2], q[2], -tol)]


_POLY_RE = re.compile(r'<polyline points="([^"]+)"[^>]*?stroke-width="([0-9.]+)"')


def _polylines(it: dict[str, Any]) -> list[tuple[list[tuple[float, float]], float]]:
    """(points, stroke width) of every polyline a wire item draws."""
    out = []
    for m in _POLY_RE.finditer(it["draw"]):
        v = [float(t) for t in m[1].replace(",", " ").split()]
        out.append((list(zip(v[::2], v[1::2], strict=False)), float(m[2])))
    return out


_NODE_RECT_RE = re.compile(r'<rect x="([-0-9.]+)" y="([-0-9.]+)" width="([0-9.]+)" height="([0-9.]+)"')


def wire_ends_off(items: list[dict[str, Any]], tol: float = 0.3) -> list[tuple[int, tuple[float, float]]]:
    """(wire item index, end point) of the wire ends of one view (or of the flat schematic) that lie on no device,
    block or port box. The trunk, bus and taps of a bus column meet each other: a tap end on a bus line counts as on,
    the thick lines themselves are not listed. Works on the generator's items and on the items of a manifest."""
    boxes = []
    for it in items:
        if it["kind"] in ("device", "block", "port"):
            m = _NODE_RECT_RE.search(it["hit"] or it["draw"])
            if m:
                x, y, w, h = (float(v) for v in m.groups())
                g = 2.0 if it["hit"] else 0.0  # a hit box is 2 larger on every side
                boxes.append((x + g - tol, y + g - tol, x + w - g + tol, y + h - g + tol))
    lines = [(i, pts, sw) for i, it in enumerate(items) if it["kind"] == "wire" for pts, sw in _polylines(it)[:1]]
    thin = min((sw for _i, _p, sw in lines), default=0.0)
    thick = [pts for _i, pts, sw in lines if sw > 1.5 * thin]
    out = []
    for i, pts, sw in lines:
        if sw > 1.5 * thin:
            continue
        for p in (pts[0], pts[-1]):
            if not (any(b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3] for b in boxes)
                    or any(_pt_seg(p, a, b) <= tol for q in thick for a, b in zip(q, q[1:], strict=False))):
                out.append((i, p))
    return out


def _wire_seg_boxes(it: dict[str, Any], grow: float = 1.0, pad: float = 0.0) -> list[tuple[float, float, float, float]]:
    """Segments of a wire item's drawn polylines as boxes: the stroke (half width x grow) plus pad on each side."""
    out = []
    for pts, sw in _polylines(it):
        h = sw / 2 * grow + pad
        out += [(min(a[0], b[0]) - h, min(a[1], b[1]) - h, max(a[0], b[0]) + h, max(a[1], b[1]) + h)
                for a, b in zip(pts, pts[1:], strict=False)]
    return out


class _Grid:
    """Uniform grid of boxes (x0, y0, x1, y1) with a value each; query returns the entries whose box meets a box."""

    def __init__(self, cell: float):
        self.cell = cell
        self.cells: dict[tuple[int, int], list[int]] = defaultdict(list)
        self.entries: list[tuple[tuple[float, float, float, float], Any]] = []

    def _span(self, bx: Any) -> tuple[range, range]:
        c = self.cell
        return (range(math.floor(bx[0] / c), math.floor(bx[2] / c) + 1),
                range(math.floor(bx[1] / c), math.floor(bx[3] / c) + 1))

    def add(self, bx: Any, val: Any) -> None:
        k = len(self.entries)
        self.entries.append(((bx[0], bx[1], bx[2], bx[3]), val))
        xs, ys = self._span(bx)
        for i in xs:
            for j in ys:
                self.cells[(i, j)].append(k)

    def query(self, bx: Any, pad: float = 0.0) -> list[tuple[tuple[float, float, float, float], Any]]:
        q = (bx[0] - pad, bx[1] - pad, bx[2] + pad, bx[3] + pad)
        xs, ys = self._span(q)
        seen: set[int] = set()
        out = []
        for i in xs:
            for j in ys:
                for k in self.cells.get((i, j), ()):
                    if k not in seen:
                        seen.add(k)
                        if _boxes_hit(self.entries[k][0], q):
                            out.append(self.entries[k])
        return out


def _wire_groups(items: list[dict[str, Any]]) -> dict[int, int]:
    """Wire item -> group: wire items joined by an end point on another's line (a bus trunk, its buses and taps)
    form one group, every other wire item is a group of its own."""
    wi = [k for k, it in enumerate(items) if it["kind"] == "wire"]
    par = {k: k for k in wi}

    def root(k: int) -> int:
        while par[k] != k:
            par[k] = par[par[k]]
            k = par[k]
        return k

    grid = _Grid(20.0)
    polys = {k: _polylines(items[k]) for k in wi}
    for k in wi:
        for pts, _ in polys[k]:
            for a, b in zip(pts, pts[1:], strict=False):
                grid.add((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), (k, a, b))
    for k in wi:
        for pts, _ in polys[k]:
            for p in (pts[0], pts[-1]):
                for _, (j, a, b) in grid.query((p[0], p[1], p[0], p[1]), 0.05):
                    if j != k and _pt_seg(p, a, b) < 0.05:
                        par[root(j)] = root(k)
    return {k: root(k) for k in wi}


def _pt_seg(p: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _label_texts(items: list[dict[str, Any]]) -> list[tuple[int, str, tuple[float, float, float, float]]]:
    """(wire item, text, text extent) of every xN label."""
    return [(i, m[5], text_box(m[5], float(m[1]), float(m[2]), float(m[3]), m[4]))
            for i, it in enumerate(items) if it["kind"] == "wire" for m in _TEXT_RE.finditer(it["draw"])]


def label_wire_hits(items: list[dict[str, Any]], tol: float = 0.05) -> list[tuple[int, str, int]]:
    """xN labels drawn across another wire (its stroke): [(label item, text, wire item)]. A wire of the label's own
    group (`_wire_groups`: a bus trunk with its buses and taps) is not another wire. Kept empty by `_place_labels`."""
    grp = _wire_groups(items)
    grid = _Grid(20.0)
    for j in grp:
        for sb in _wire_seg_boxes(items[j]):
            grid.add(sb, j)
    out = []
    for i, s, bx in _label_texts(items):
        hit = sorted({j for o, j in grid.query(bx) if grp[j] != grp[i] and _boxes_hit(bx, o, -tol)})
        out += [(i, s, j) for j in hit]
    return out


def label_wire_nearest(items: list[dict[str, Any]], tol: float = 0.05) -> list[tuple[int, str, int]]:
    """xN labels whose nearest wire (gap from the text extent to a drawn stroke) is not their own (or of their own
    group, `_wire_groups`), or only within tol of another: [(label item, text, nearest other wire item)]. A reader
    takes a label for the nearest wire's count, so the schematic views keep this empty; a non-empty entry is a label
    `_place_labels` could not put next to its own wire (its last resort)."""
    grp = _wire_groups(items)
    grid = _Grid(20.0)
    for j in grp:
        for sb in _wire_seg_boxes(items[j]):
            grid.add(sb, j)
    out = []
    for i, s, bx in _label_texts(items):
        r = 20.0
        while True:
            near = [(_box_gap(bx, o), j) for o, j in grid.query(bx, r)]
            own = min([d for d, j in near if grp[j] == grp[i]] or [math.inf])
            if own <= r or r > 1e5:
                break
            r *= 4
        other = min([(d, j) for d, j in near if grp[j] != grp[i]] or [(math.inf, -1)])
        if other[0] <= own + tol:  # a tie is ambiguous too
            out.append((i, s, other[1]))
    return out


def _box_gap(a: Any, b: Any) -> float:
    """Distance between two boxes (x0, y0, x1, y1); 0 when they touch or overlap."""
    return math.hypot(max(0.0, a[0] - b[2], b[0] - a[2]), max(0.0, a[1] - b[3], b[1] - a[3]))


def _place_labels(items: list[dict[str, Any]]) -> None:
    """xN labels clear of each other, of every node (box, symbol and its text) and of every other wire, each with its
    own wire as the nearest wire (`label_wire_nearest`). Greedy, in item order: a label keeps its spot when that
    holds; else it slides along the horizontal segments of its own wire, from its labelled end away from it, first
    above the line, then below it, then beside its vertical runs; else it takes the nearest spot on a grid around it
    (within about 6 fonts) that holds; only when none does, the nearest free spot (counted by `label_wire_nearest`).
    Moves only the label text; the wire keeps its route. Own wire: the label's wire item with the items joined to it
    (`_wire_groups`, a bus). Clearance: none to nodes (the default spot keeps its fixed 3-unit offset from a node at
    any font), 0.1 of the font to labels already placed, 0.3 beyond the stroke of another wire (strokes as drawn
    after the font scaling of `_render_view`). Obstacles sit in uniform grids (`_Grid`)."""
    labs = [(k, it.pop("_lab")) for k, it in enumerate(items) if "_lab" in it]
    if not labs:
        return
    f0 = labs[0][1]["f"]
    cell = max(8.0, 3 * f0)
    obst = _Grid(cell)
    for it in items:
        if it["kind"] != "wire":
            obst.add(it["bbox"], None)
            for m in _TEXT_RE.finditer(it["draw"]):  # node texts (a label's descent can pass its node's bbox)
                obst.add(text_box(m[5], float(m[1]), float(m[2]), float(m[3]), m[4]), None)
    # strokes are scaled with the font after placement (`_render_view`, kq); one factor per view, from any label
    kq = max(max(1.0, lab["f"] / SECONDARY / STROKE_F) for _, lab in labs)
    grp = _wire_groups(items)
    segs = _Grid(cell)
    for k in grp:
        for sb in _wire_seg_boxes(items[k], kq):
            segs.add(sb, grp[k])
    placed = _Grid(cell)
    for idx, lab in labs:
        it = items[idx]
        s, f, g = lab["s"], lab["f"], grp[idx]
        tw = _text_w(s, f)
        lb = lab["line_bb"]

        def free(c: tuple[float, float, str], s: str = s, f: float = f, g: int = g) -> bool:
            bx = text_box(s, c[0], c[1], f, c[2])
            return (not any(_boxes_hit(bx, o) for o, _ in obst.query(bx))
                    and not placed.query(bx, 0.1 * f)
                    and not any(v != g for _, v in segs.query(bx, 0.3)))

        def own_nearest(c: tuple[float, float, str], s: str = s, f: float = f, g: int = g) -> bool:
            bx = text_box(s, c[0], c[1], f, c[2])
            near = [(_box_gap(bx, o), v) for o, v in segs.query(bx, 6 * f)]
            own = min([d for d, v in near if v == g] or [math.inf])
            return own < math.inf and all(d > own + 0.05 for d, v in near if v != g)

        def ok(c: tuple[float, float, str]) -> bool:
            return free(c) and own_nearest(c)

        cur = (lab["x"], lab["y"], lab["anc"])
        best = cur if ok(cur) else None
        if best is None:
            pts = lab["pts"]
            own_segs = list(zip(pts, pts[1:], strict=False))
            own_segs = list(reversed(own_segs)) if lab["at"] == "t" else own_segs
            up = abs(lab["up"]) or 2.5
            step = max(0.5, 0.25 * f)
            cands: list[tuple[float, float, str]] = []
            for below in (False, True):
                for a, b in own_segs:
                    if abs(a[1] - b[1]) > 1e-6 or abs(a[0] - b[0]) < tw + 6:
                        continue
                    e, o = (b, a) if lab["at"] == "t" else (a, b)  # e: segment end toward the labelled end
                    lo_x, hi_x = min(a[0], b[0]) + 3, max(a[0], b[0]) - 3 - tw
                    n = int((hi_x - lo_x) / step) + 1
                    xs = [hi_x - q * step for q in range(n)] if e[0] >= o[0] else [lo_x + q * step for q in range(n)]
                    y = a[1] + (up + 0.75 * f if below else -up)
                    cands += [(x0, y, "start") for x0 in xs]
            for a, b in own_segs:  # beside the vertical runs of its own wire, from the labelled end
                if abs(a[0] - b[0]) > 1e-6:
                    continue
                e = b if lab["at"] == "t" else a
                y_lo, y_hi = min(a[1], b[1]) + 1 + 0.75 * f, max(a[1], b[1]) - 1 - 0.2 * f
                if y_hi < y_lo:
                    continue
                n = int((y_hi - y_lo) / step) + 1
                ys = [y_lo + q * step for q in range(n)]
                if abs(e[1] - max(a[1], b[1])) < 1e-6:
                    ys.reverse()
                cands += [c for y in ys for c in ((a[0] + up, y, "start"), (a[0] - up, y, "end"))]
            x0 = text_box(s, *cur[:2], f, cur[2])[0]
            near = [(x0 + i * step, cur[1] + j * 0.25 * f, "start") for i in range(-24, 25) for j in range(-16, 17)]
            near.sort(key=lambda c: (math.hypot(c[0] - x0, c[1] - cur[1]), c[1], c[0]))
            best = (next((c for c in cands if ok(c)), None) or next((c for c in near if ok(c)), None)
                    or next((c for c in near if free(c)), cur))
        bx = text_box(s, best[0], best[1], f, best[2])
        placed.add(bx, idx)
        if best != cur:
            it["draw"] = it["draw"].replace(_label_svg(s, cur[0], cur[1], cur[2], f),
                                            _label_svg(s, best[0], best[1], best[2], f), 1)
            it["bbox"] = [min(lb[0], bx[0]), min(lb[1], best[1] - f), max(lb[2], bx[2]), max(lb[3], bx[3])]


def _dedupe(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Drop repeated points and middle points of collinear runs."""
    out: list[tuple[float, float]] = []
    for p in pts:
        if out and abs(p[0] - out[-1][0]) < 1e-6 and abs(p[1] - out[-1][1]) < 1e-6:
            continue
        if len(out) >= 2:
            a, b = out[-2], out[-1]
            if (abs(a[0] - b[0]) < 1e-6 and abs(b[0] - p[0]) < 1e-6) or (
                    abs(a[1] - b[1]) < 1e-6 and abs(b[1] - p[1]) < 1e-6):
                out[-1] = p
                continue
        out.append(p)
    return out


def standalone_svg(nl: dict[str, Any], sch: dict[str, Any] | None = None, literal_colors: bool = False,
                   pane: tuple[float, float] | None = None) -> str:
    """Preview SVG of the schematic with category colours (dark background), for review outside gdsjam.
    literal_colors: write each item's colour in place of currentColor (rasterizers without CSS colour inheritance,
    e.g. MuPDF, draw currentColor black). pane: (w, h) px; the viewBox fitted (contain, centred) into a pane of that
    size, as the gdsjam LVS pane shows it."""
    sch = sch or build_schematic(nl)
    by = {x["id"]: x for x in nl.get("instances") or []}
    cats = nl.get("categories") or {}
    vb = list(sch["viewBox"])
    size = (vb[2] * 1.5, vb[3] * 1.5)
    if pane:
        s = min(pane[0] / vb[2], pane[1] / vb[3])
        w, h = pane[0] / s, pane[1] / s
        vb = [vb[0] - (w - vb[2]) / 2, vb[1] - (h - vb[3]) / 2, w, h]
        size = pane
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(f"{v:.3f}" if pane else _f(v) for v in vb)}" '
           f'width="{_f(size[0])}" height="{_f(size[1])}" font-family="sans-serif">',
           f'<rect x="{_f(vb[0])}" y="{_f(vb[1])}" width="{_f(vb[2])}" height="{_f(vb[3])}" fill="#1a1a1a"/>']
    for it in sch["items"]:
        color = "#9aa0aa"
        if it["comps"]:
            color = cats.get(by[it["comps"][0]]["category"], {}).get("color", color)
        draw = it["draw"].replace("currentColor", color) if literal_colors else it["draw"]
        out.append(f'<g color="{color}">{draw}</g>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------------------------------------------------------
# gdsjam sanitize allowlist (port of src/lib/lvs/sanitize.ts, 2026-12-09): what the viewer would drop
SVG_NS = "http://www.w3.org/2000/svg"
_ELEMENTS = {"g", "path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text", "tspan", "title"}
_TEXT_PARENTS = {"text", "tspan", "title"}
_NUM = re.compile(r"^[-+0-9.eE%\s,a-z]*$")
_PAINT = re.compile(r"^(?:none|currentColor|transparent|inherit|#[0-9a-fA-F]{3,8}|[a-zA-Z]{1,32}|"
                    r"rgba?\([0-9.,%\s]{1,64}\)|hsla?\([0-9.,%\sdeg]{1,64}\))$")
_KEYWORD = re.compile(r"^[a-zA-Z-]{1,32}$")
_PATH_D = re.compile(r"^[MmLlHhVvCcSsQqTtAaZz0-9eE.,+\-\s]*$")
_POINTS = re.compile(r"^[0-9eE.,+\-\s]*$")
_TRANSFORM_CHARS = re.compile(r"^[a-zA-Z0-9eE.,+\-\s()]*$")
_TRANSFORM_FN = re.compile(r"([a-zA-Z]+)\s*\(")
_TRANSFORM_NAMES = {"matrix", "translate", "scale", "rotate", "skewX", "skewY"}
_DASH = re.compile(r"^(?:none|[0-9.,\s%a-z]*)$")
_FONT_FAMILY = re.compile(r"^[a-zA-Z0-9 ,'\"-]{1,128}$")
_FORBIDDEN = re.compile(r"url\s*\(|javascript:|vbscript:|data:|expression\s*\(|[\\<>]", re.I)
_MAX_VALUE, _MAX_GEOM = 256, 200_000


def _num(v: str) -> bool:
    return len(v) <= _MAX_VALUE and bool(_NUM.match(v))


def _paint(v: str) -> bool:
    return len(v) <= _MAX_VALUE and bool(_PAINT.match(v.strip()))


def _kw(v: str) -> bool:
    return bool(_KEYWORD.match(v.strip()))


def _transform(v: str) -> bool:
    return (len(v) <= 4096 and bool(_TRANSFORM_CHARS.match(v))
            and all(m.group(1) in _TRANSFORM_NAMES for m in _TRANSFORM_FN.finditer(v)))


_ATTRS: dict[str, Any] = {
    **{k: _num for k in ("x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "ry", "width", "height", "dx", "dy",
                         "font-size", "stroke-width", "stroke-miterlimit", "stroke-dashoffset", "opacity",
                         "fill-opacity", "stroke-opacity", "letter-spacing", "pathLength")},
    "d": lambda v: len(v) <= _MAX_GEOM and bool(_PATH_D.match(v)),
    "points": lambda v: len(v) <= _MAX_GEOM and bool(_POINTS.match(v)),
    "transform": _transform, "fill": _paint, "stroke": _paint, "color": _paint,
    "stroke-dasharray": lambda v: len(v) <= _MAX_VALUE and bool(_DASH.match(v)),
    **{k: _kw for k in ("stroke-linecap", "stroke-linejoin", "fill-rule", "text-anchor", "dominant-baseline",
                        "alignment-baseline", "font-style", "vector-effect", "pointer-events", "shape-rendering",
                        "display", "visibility")},
    "font-weight": lambda v: bool(re.match(r"^[a-zA-Z0-9]{1,16}$", v.strip())),
    "font-family": lambda v: bool(_FONT_FAMILY.match(v)),
    "paint-order": lambda v: bool(re.match(r"^[a-zA-Z\s]{1,64}$", v)),
}


def svg_issues(fragment: str) -> list[str]:
    """What gdsjam's sanitizer would remove from an SVG fragment (empty list = passes unchanged)."""
    if not fragment.strip():
        return []
    if re.search(r"<!DOCTYPE|<!ENTITY", fragment, re.I):
        return ["document type declaration"]
    try:
        root = ET.fromstring(f'<svg xmlns="{SVG_NS}">{fragment}</svg>')
    except ET.ParseError as e:
        return [f"fragment is not well-formed XML ({e})"]
    out: list[str] = []

    def walk(el: ET.Element, depth: int) -> None:
        ns, _, tag = el.tag[1:].partition("}") if el.tag.startswith("{") else ("", "", el.tag)
        if ns != SVG_NS or tag not in _ELEMENTS:
            out.append(f"element <{tag}>")
            return
        if depth > 32:
            out.append("content nested too deeply")
            return
        for k, v in el.attrib.items():
            if k.startswith("{") or ":" in k:
                out.append(f'attribute "{k}"')
            elif re.match(r"^on", k, re.I):
                out.append(f'event handler attribute "{k}"')
            elif k not in _ATTRS:
                out.append(f'attribute "{k}"')
            elif _FORBIDDEN.search(v) or any((ord(ch) < 0x20 and ch not in "\t\n\r") or ord(ch) == 0x7F for ch in v):
                out.append(f'unsafe value in "{k}"')
            elif not _ATTRS[k](v):
                out.append(f'invalid value in "{k}"')
        if (el.text or "").strip() and tag not in _TEXT_PARENTS:
            out.append(f"text outside <text> in <{tag}>")
        for ch in el:
            walk(ch, depth + 1)
            if (ch.tail or "").strip() and tag not in _TEXT_PARENTS:
                out.append(f"text outside <text> in <{tag}>")

    if (root.text or "").strip():
        out.append("text outside <text>")
    for ch in root:
        walk(ch, 1)
        if (ch.tail or "").strip():
            out.append("text outside <text>")
    return out


def _solid_dashes(svg: str) -> str:
    """The same picture with every dashed polyline or rect written as a path of its dashes, for MuPDF's SVG renderer,
    which ignores stroke-dasharray and would show electrical wires solid. Dashes run on round the corners."""
    def attr(tag: str, name: str) -> float:
        m = re.search(rf' {name}="([-0-9.]+)"', tag)
        return float(m.group(1)) if m else 0.0

    def one(mo: re.Match[str]) -> str:
        tag = mo.group(0)
        pat = [float(v) for v in re.split(r"[ ,]+", re.search(r'stroke-dasharray="([^"]+)"', tag)[1].strip())]  # type: ignore[index]
        pat = pat * (1 + len(pat) % 2)
        if sum(pat) <= 0:
            return tag
        if tag.startswith("<rect"):
            x, y, w, h = (attr(tag, k) for k in ("x", "y", "width", "height"))
            pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
        else:
            nums = [float(v) for v in re.split(r"[ ,]+", re.search(r' points="([^"]+)"', tag)[1].strip())]  # type: ignore[index]
            pts = list(zip(nums[::2], nums[1::2], strict=True))
        d: list[str] = []
        k, left, on = 0, pat[0], False
        for a, b in zip(pts, pts[1:], strict=False):
            length, s = math.dist(a, b), 0.0
            while s < length - 1e-9:
                step = min(left, length - s)
                if k % 2 == 0:
                    if not on:
                        d.append(f"M{a[0] + (b[0] - a[0]) * s / length:.2f},{a[1] + (b[1] - a[1]) * s / length:.2f}")
                    e = s + step
                    d.append(f"L{a[0] + (b[0] - a[0]) * e / length:.2f},{a[1] + (b[1] - a[1]) * e / length:.2f}")
                    on = True
                s, left = s + step, left - step
                if left <= 1e-9:
                    k, on = (k + 1) % len(pat), False
                    left = pat[k]
        keep = "".join(f' {n}="{v}"' for n, v in re.findall(r' ([\w-]+)="([^"]*)"', tag)
                       if n not in ("points", "x", "y", "width", "height", "fill", "stroke-dasharray"))
        return f'<path d="{" ".join(d)}" fill="none"{keep}/>'

    return re.sub(r'<(?:polyline|rect)\b[^>]*stroke-dasharray="[^"]*"[^>]*/>', one, svg)


def write_png(nl: dict[str, Any], sch: dict[str, Any], out: str | Path, zoom: float = 2.0,
              pane: tuple[float, float] | None = None) -> Path:
    """Raster preview of the schematic. Method: the standalone SVG with literal colours, rasterized by PyMuPDF (MuPDF's
    SVG renderer; no browser, no ImageMagick fonts, works the same on every OS), dashed lines as in the manifest
    (`_solid_dashes`). Fallback on macOS without PyMuPDF:
    Quick Look (`qlmanage -t`). pane: render at exactly that pane size (zoom 1), the view fitted as in gdsjam."""
    svg = standalone_svg(nl, sch, literal_colors=True, pane=pane)
    if pane:
        zoom = 1.0
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        import pymupdf
    except ImportError:
        pymupdf = None
    if pymupdf is not None:
        doc = pymupdf.open(stream=_solid_dashes(svg).encode("utf-8"), filetype="svg")
        doc[0].get_pixmap(matrix=pymupdf.Matrix(zoom, zoom)).save(str(out))
        return out
    if sys.platform == "darwin":
        import subprocess
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / f"{out.stem}.svg"
            src.write_text(svg, encoding="utf-8")
            vb = sch["viewBox"]
            subprocess.run(["qlmanage", "-t", "-s", str(int(max(vb[2], vb[3]) * zoom * 1.5)), "-o", tmp, str(src)],
                           check=True, capture_output=True)
            shutil.move(str(Path(tmp) / f"{src.name}.png"), out)
        return out
    raise RuntimeError("--png needs PyMuPDF (uv sync --extra fetch) or macOS Quick Look")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("netlist")
    ap.add_argument("--png", help="write a PNG preview (PyMuPDF; macOS Quick Look fallback)")
    ap.add_argument("--svg", help="write a standalone preview SVG (category colours)")
    ap.add_argument("--json", help="write the schematic block (viewBox, items) as JSON")
    ap.add_argument("--pane", action="store_true",
                    help="with --png: also write <stem>[.<id>].pane.png at the netlist's pane size (views)")
    ap.add_argument("--clashes", action="store_true",
                    help="list wires through boxes, symbols or names, on one line, or off their box (any netlist)")
    a = ap.parse_args()
    nl = yaml.safe_load(Path(a.netlist).read_text(encoding="utf-8")) or {}
    err, warn = validate_netlist(nl)
    for w in warn:
        print("WARNING", w)
    for e in err:
        print("ERROR", e)
    if err:
        return 1
    sch = build_schematic(nl)
    views = [("", sch)] + [(v["id"], v) for v in sch.get("views", [])]
    bad = [(vid, i, f, w) for vid, v in views for i, it in enumerate(v["items"]) for f in ("draw", "hit", "highlight")
           for w in svg_issues(it[f])]
    for vid, i, f, w in bad:
        print(f"ERROR {f'views.{vid}.' if vid else ''}items[{i}].{f}: {w}")
    print(f"netlist ok: {len(nl.get('instances') or [])} instances, {len(nl.get('blocks') or [])} blocks, "
          f"{len(normalize_connections(nl))} connections; schematic {len(sch['items'])} items, viewBox {sch['viewBox']}")
    for vid, v in views:
        if not v.get("fit"):  # a view with no drawable items has an empty fit
            continue
        vb, ft = v["viewBox"], v["fit"]
        print(f"  view {vid or '(root)'}: {len(v['items'])} items, viewBox {vb}, w:h {vb[2] / vb[3]:.2f}, fit scale "
              f"{ft['scale']}, main {ft['font']} -> {ft['main_px']} px, secondary "
              f"{ft['secondary_font'] if ft['secondary_px'] is not None else '-'} -> {ft['secondary_px'] or '-'} px, "
              f"wrap {ft['wrap']}, block labels {ft['labels']}")

    if a.clashes:
        from .clear_wires import clash_lines, view_clashes

        n_cl = {w: len(x) for w, x in view_clashes(sch).items()}
        print(f"clashes: {sum(n_cl.values())} in {sum(1 for x in n_cl.values() if x)} of {len(n_cl)} views")
        for ln in clash_lines(sch):
            print(" ", ln)

    def named(path: str, vid: str) -> Path:  # root view at the given path, view <id> at <stem>.<id><suffix>
        p = Path(path)
        return p if not vid else p.with_name(f"{p.stem}.{vid}{p.suffix}")

    if a.svg:
        for vid, v in views:
            named(a.svg, vid).write_text(standalone_svg(nl, v), encoding="utf-8")
    if a.json:
        Path(a.json).write_text(json.dumps(sch, indent=1) + "\n", encoding="utf-8")
    if a.png:
        pane = tuple(float(x) for x in (nl.get("schematic") or {}).get("pane", VIEW_PANE))
        for vid, v in views:
            print("png", write_png(nl, v, named(a.png, vid)))
            if a.pane:
                p = named(a.png, vid)
                print("png", write_png(nl, v, p.with_name(f"{p.stem}.pane{p.suffix}"), pane=(pane[0], pane[1])))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
