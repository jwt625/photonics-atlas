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
         gds_path: [/boost]}         # gds_path: optional hierarchy layout block(s)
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
    stated_counts:                   # counts the paper states, checked against the instances (sum of `count`)
      arms: {count: 127, category: delay, source: "[paper: p.3]"}       # selector: category and / or ids (regex)
    nets:                            # optional expected electrical net names (NET_LABEL, instance-path qualified)
      - {name: mod1/ch1_electrode_upper, source: "[paper: p.5]"}
    schematic: {dx: 110, dy: 56, block_frames: true, title: true}

Repeated structures (127 arms, 4 channels): write netlist.yaml from a committed generator script in the chip folder
(`netlist_gen.py`, header "generated, do not edit"); there is no repeat construct in the schema.

Layout of the schematic: flow left to right; column = longest optical path from the sources (back edges ignored),
blocks stacked as horizontal bands in netlist order, rows inside a band ordered by the predecessors' rows; a tall
symbol (many ports) spans as many rows as its height needs, so band heights follow the symbols; `at` overrides. Fragments use only gdsjam's sanitize allowlist (g, path, rect, circle, ellipse, line, polyline, polygon,
text; no style, href, url, on*), devices and wires drawn with currentColor (the viewer sets the category color).

CLI (repository root):
    uv run python -m pic_layouts.harness.schematic NETLIST [--svg OUT.svg] [--json OUT.json] [--png OUT.png]
    (validates first; --png rasterizes the preview SVG with PyMuPDF, see write_png)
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
                    "kind": c.get("kind", "optical"), "note": c.get("note", ""), "source": c.get("source")})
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
    instance parent cycles, an optical port in two connections, a connection kind that does not match its port type,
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
    edges = [(c["from"], c["to"]) for c in conns if c["kind"] == "optical" and c["from"] in by and c["to"] in by]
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
    """{viewBox [x, y, w, h], items: [{kind, comps, anchor, bbox, draw, hit, highlight}]} (lvs_export input)."""
    sc = nl.get("schematic") or {}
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
            (bottom if c["kind"] == "electrical" else left)[c["to"]].append(c["i"])
    # wires first (drawn below devices)
    for c in conns:
        a, b = c["from"], c["to"]
        if a not in boxes or b not in boxes:
            continue
        ba, bb = boxes[a], boxes[b]
        x1 = ba[0] + ba[2]
        y1 = _ports_y(ba, len(right[a]), right[a].index(c["i"]))
        if c["kind"] == "electrical":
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


def standalone_svg(nl: dict[str, Any], sch: dict[str, Any] | None = None, literal_colors: bool = False) -> str:
    """Preview SVG of the schematic with category colours (dark background), for review outside gdsjam.
    literal_colors: write each item's colour in place of currentColor (rasterizers without CSS colour inheritance,
    e.g. MuPDF, draw currentColor black)."""
    sch = sch or build_schematic(nl)
    by = {x["id"]: x for x in nl.get("instances") or []}
    cats = nl.get("categories") or {}
    vb = sch["viewBox"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(_f(v) for v in vb)}" '
           f'width="{_f(vb[2] * 1.5)}" height="{_f(vb[3] * 1.5)}" font-family="sans-serif">',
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


def write_png(nl: dict[str, Any], sch: dict[str, Any], out: str | Path, zoom: float = 2.0) -> Path:
    """Raster preview of the schematic. Method: the standalone SVG with literal colours, rasterized by PyMuPDF (MuPDF's
    SVG renderer; no browser, no ImageMagick fonts, works the same on every OS). Fallback on macOS without PyMuPDF:
    Quick Look (`qlmanage -t`)."""
    svg = standalone_svg(nl, sch, literal_colors=True)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        import pymupdf
    except ImportError:
        pymupdf = None
    if pymupdf is not None:
        doc = pymupdf.open(stream=svg.encode("utf-8"), filetype="svg")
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
    bad = [(i, f, w) for i, it in enumerate(sch["items"]) for f in ("draw", "hit", "highlight")
           for w in svg_issues(it[f])]
    for i, f, w in bad:
        print(f"ERROR items[{i}].{f}: {w}")
    print(f"netlist ok: {len(nl.get('instances') or [])} instances, {len(nl.get('blocks') or [])} blocks, "
          f"{len(normalize_connections(nl))} connections; schematic {len(sch['items'])} items, viewBox {sch['viewBox']}")
    if a.svg:
        Path(a.svg).write_text(standalone_svg(nl, sch), encoding="utf-8")
    if a.json:
        Path(a.json).write_text(json.dumps(sch, indent=1) + "\n", encoding="utf-8")
    if a.png:
        print("png", write_png(nl, sch, a.png))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
