"""Export the gdsjam LVS sidecar manifest (schema gdsjam.lvs/1, contract C4) for a chip's GDS, plus a golden path list
(contract C1) and a report.

Inputs (chip folder, config/lvs.yaml; paths relative to the chip folder, `repo:<path>` relative to the repository):
  gds, top_cell                 the built layout (read only) and its top cell
  registry                      {source: netlist, path: netlist.yaml}  components, blocks, connections (schematic.py)
                                {source: blog_js, path: <...>.js}      a `window.PIC_DATA = {...}` map registry
  schematic                     {source: netlist} | {source: blog_js, data, generator} | {source: none}
  aliases                       optional alias table yaml (ids / blocks + tables / extend / hierarchy)
  design_name, published_gds_name, root {id, name}, provenance {source, generator, credit}
  extra_groups                  [{id, name, members: [subsystem ids]}]: GDS groupings above registry subsystems
  wire_categories               categories a `wire` schematic item may reference (default [wg])
  golden                        {count, paths, aref_probes, extra, fill} (see golden())
  layout_only_kinds             [[kind, regex on the last segment], ...] (default DEFAULT_KIND_RULES)
  geometry                      {iou_accept, iou_union_ok, iou_ambiguous, iou_climb, iou_low_note, max_aref_elements}
  out_dir, manifest_name        outputs (default outputs/lvs, <top_cell>.lvs.json)

Mapping cascade per registry component id (case-insensitive), first hit wins:
  1. exact     an instance name equals the id                         -> match "exact"
  2. joined    the id equals the named instance path joined with "_"   -> match "exact" (note says joined)
  3. alias     alias table (explicit ids, block tables) or netlist `gds_path` -> match "alias"
  4. geometry  picture shapes (image px -> um via scale.yaml) vs occurrence world bboxes, by IoU -> "geometry"
  5. none      (schematic-only, always with a note); a netlist instance with `withheld: <reason>` goes here first, with
               the note "withheld: <reason>" (described by the source, deliberately not drawn)
Every match records the bbox IoU against the picture shapes in its note (when the component has shapes).

Strict mode (default; `--lenient` turns these into warnings, e.g. for the Infinera map registry):
  - a component with match none that is not withheld; a withheld id that names a GDS instance;
  - an exact match with more than one path (a shared leaf name in repeated blocks: use unique or joined ids);
  - an exact match on a located (conf L) component whose picture box IoU is below geometry.iou_low_note;
  - a hierarchy block whose layout paths hold fewer than all its mapped member paths;
  - netlist `nets:` names missing from or extra to the NET_LABEL nets.
The connections themselves are compared with the drawn geometry by the checks classes conn and nets (lvs_conn.py:
port-to-port optical connectivity, vias, device kinds, the `net:` of each electrical connection); the manifest passes
the netlist connections through.
Schematic views (netlist `schematic: {views: true}`, C4 amendment "schematic views"): `schematic.title` and
`schematic.views` [{id, parent, title, viewBox, groups, items}] are passed through, groups per view; `block` items
carry `hier` and `open`, `port` items `label`. Always errors (check_views): a drawn component without exactly one
`device` item across all views, block comps not equal to the block's members, an `open` target that is not a view,
a view id that is not a hierarchy node, view parents that do not form a tree under the root view.
Always errors: C4 shape problems, case-insensitive duplicate component ids, a stated count the instances do not meet
(netlist validation), a GDS BOUNDARY above 8190 vertices (GDSII record limit; only multi-XY records can hold one).
provenance.generatedAt: `--date`, else lvs.yaml provenance.generated_at, else the YYYYMMDD in published_gds_name; never
today (an unchanged chip re-exports byte-identical).

CLI (repository root):
  uv run python -m pic_layouts.harness.lvs_export --chip DIR [--date YYYY-MM-DD] [--lenient]   # export + check + report
  uv run python -m pic_layouts.harness.lvs_export --chip DIR --check [--lenient]  # validate existing outputs; writes nothing
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import yaml

from . import gds_tree
from .chipcfg import ChipConfig, use
from .gds_tree import IDENTITY, Library, Tree, apply, bbox_union, compose, read_gds
from .geom import shape_bbox_px

HERE = Path(__file__).resolve().parent
BLOG_SCHEMATIC_RUNNER = HERE / "js" / "blog_schematic_export.js"

GEOMETRY_DEFAULTS = {
    "iou_accept": 0.25,       # best candidate must reach this
    "iou_union_ok": 0.6,      # a multi-shape component is matched as a whole when its union bbox reaches this
    "iou_ambiguous": 0.05,    # an unrelated candidate within this of the best makes the match ambiguous
    "iou_climb": 0.02,        # an unnamed child is replaced by its parent when the parent is this close
    "iou_low_note": 0.05,     # name/alias matches below this are listed in the report for review
    "max_aref_elements": 64,  # AREF elements are geometry candidates only for arrays up to this size
}
DEFAULT_KIND_RULES = [  # (kind, regex on the last segment), first match wins
    ["label", r"^(label|text)|_label"],
    ["fill", r"^fill"],
    ["frame", r"frame|trench|window|outline|mark|ring|margin"],
    ["routing", r"metal|lead|field|_via$|^via|route|feed|trace|strap|bus|link|wire"],
]
C4_KEYS = {
    "": ["schema", "design", "provenance", "categories", "hierarchy", "components", "connections", "schematic",
         "layoutOnly", "nets"],
    "design": ["name", "gdsFile", "topCell", "units"],
    "provenance": ["source", "generator", "generatedAt", "credit"],
    "category": ["name", "color", "desc"],
    "hierarchy": ["id", "name", "kind", "parent", "category"],
    "component": ["id", "name", "short", "category", "subsystem", "parent", "conf", "desc", "labels", "layout"],
    "layout": ["paths", "match", "note"],
    "connection": ["from", "to", "note"],
    "schematic": ["viewBox", "groups", "items"],
    "schematic_views": ["viewBox", "groups", "items", "title", "views"],  # C4 amendment "schematic views"
    "view": ["id", "parent", "title", "viewBox", "groups", "items"],
    "group": ["id", "bbox"],
    "item": ["comps", "anchor", "draw", "hit", "highlight"],
    "item_block": ["comps", "anchor", "draw", "hit", "highlight", "kind", "hier", "open"],  # open optional
    "item_port": ["comps", "anchor", "draw", "hit", "highlight", "kind", "label"],
    "layoutOnly": ["path", "kind"],
    "net": ["name", "kind", "labels"],
    "label": ["path", "xy"],
}


# --------------------------------------------------------------------------------------------------------------------
# settings
class LvsSettings:
    def __init__(self, cfg: ChipConfig):
        self.chip = cfg
        d = cfg.load("lvs.yaml")
        self.raw = d
        for k in ("gds", "top_cell", "registry", "design_name", "published_gds_name"):
            if k not in d:
                raise KeyError(f"{cfg.config_dir / 'lvs.yaml'}: {k} missing")
        self.gds = cfg.resolve(d["gds"])
        self.top = str(d["top_cell"])
        self.out_dir = cfg.resolve(d.get("out_dir", "outputs/lvs"))
        self.manifest = self.out_dir / d.get("manifest_name", f"{self.top}.lvs.json")
        self.golden_path = self.out_dir / d.get("golden_name", "golden_paths.json")
        self.report = self.out_dir / d.get("report_name", "report.md")
        self.registry = dict(d["registry"])
        self.schematic = dict(d.get("schematic") or {"source": "none"})
        self.aliases = cfg.resolve(d["aliases"]) if d.get("aliases") else None
        self.design_name = str(d["design_name"])
        self.gds_file = str(d["published_gds_name"])
        root = d.get("root") or {}
        self.root_id = str(root.get("id", self.top))
        self.root_name = str(root.get("name", self.design_name))
        self.provenance = dict(d.get("provenance") or {})
        self.extra_groups = list(d.get("extra_groups") or [])
        self.wire_categories = set(d.get("wire_categories", ["wg"]))
        self.golden = dict(d.get("golden") or {})
        self.kind_rules = [(k, re.compile(rx)) for k, rx in (d.get("layout_only_kinds") or DEFAULT_KIND_RULES)]
        self.geo = {**GEOMETRY_DEFAULTS, **(d.get("geometry") or {})}
        self.group_pad = float(d.get("group_pad", 6.0))
        self.strict = True
        self.date: str | None = None  # --date override of provenance.generated_at
        self.sch: dict[str, Any] | None = None  # schematic built from the netlist (load_schematic)

    def generated_at(self) -> str:
        """--date, else provenance.generated_at, else the date in published_gds_name (`..._YYYYMMDD.gds`)."""
        if self.date:
            v = self.date
        elif self.provenance.get("generated_at"):
            v = str(self.provenance["generated_at"])
        else:
            m = re.search(r"_(\d{4})(\d{2})(\d{2})(?:r[1-9]\d*)?\.gds$", self.gds_file)
            if not m:
                raise KeyError("lvs.yaml: no provenance.generated_at and no _YYYYMMDD[rN].gds in published_gds_name; "
                               "pass --date (generatedAt is never today's date)")
            v = "-".join(m.groups())
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
            raise ValueError(f"generated_at {v!r} is not an ISO date")
        return v


def load_blog_registry(path: Path) -> dict[str, Any]:
    """`window.PIC_DATA = {...};` map registry (Infinera blog format)."""
    s = path.read_text(encoding="utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))


def load_registry(st: LvsSettings) -> dict[str, Any]:
    """Registry dict: categories {id: {name, color, desc}}, subsystems {id: {name, color?, desc?, parent?}},
    components [{id, name, short?, cat, sub, parent?, conf?, desc, labels, shapes?, gds_path?}], connections."""
    src = st.registry.get("source")
    path = st.chip.resolve(st.registry["path"])
    if src == "blog_js":
        return load_blog_registry(path)
    if src == "netlist":
        from .schematic import load_netlist, netlist_registry

        return netlist_registry(load_netlist(path))
    raise ValueError(f"lvs.yaml registry.source must be netlist or blog_js, got {src!r}")


def load_netlist_raw(st: LvsSettings) -> dict[str, Any] | None:
    """The netlist dict when the registry source is a netlist (stated counts, nets, withheld), else None."""
    if st.registry.get("source") != "netlist":
        return None
    from .schematic import load_netlist

    return load_netlist(st.chip.resolve(st.registry["path"]))


def load_schematic(st: LvsSettings) -> dict[str, Any] | None:
    """{viewBox, items: [{kind, comps, anchor, bbox, draw, hit, highlight}]} or None."""
    src = st.schematic.get("source", "none")
    if src == "none":
        return None
    if src == "netlist":
        from .schematic import build_schematic, load_netlist

        if st.sch is None:
            st.sch = build_schematic(load_netlist(st.chip.resolve(st.schematic.get("path") or st.registry["path"])))
        return st.sch
    if src == "blog_js":
        out = subprocess.run(["node", str(BLOG_SCHEMATIC_RUNNER), str(st.chip.resolve(st.schematic["data"])),
                              str(st.chip.resolve(st.schematic["generator"]))],
                             check=True, capture_output=True, text=True)
        return json.loads(out.stdout)
    raise ValueError(f"lvs.yaml schematic.source must be netlist, blog_js or none, got {src!r}")


def clear_wires_findings(st: LvsSettings, sch: dict[str, Any] | None) -> list[str] | None:
    """Netlist `schematic: {clear_wires: true}`: wires that mislead in any view (`clear_wires.wire_clashes`), and
    views of the manifest that differ from what the netlist gives. None without the setting."""
    if sch is None or st.schematic.get("source") != "netlist":
        return None
    from .clear_wires import clash_lines
    from .schematic import load_netlist

    nl = load_netlist(st.chip.resolve(st.schematic.get("path") or st.registry["path"]))
    if not (nl.get("schematic") or {}).get("clear_wires"):
        return None
    raw = load_schematic(st)
    assert raw is not None
    got, want = ({v.get("id", "root"): [it["draw"] for it in v["items"]] for v in [s, *s.get("views", [])]}
                 for s in (sch, raw))
    return clash_lines(raw) + [f"schematic view {w}: drawn differently from the netlist (export again)"
                               for w in sorted({*got, *want}) if got.get(w) != want.get(w)]


# --------------------------------------------------------------------------------------------------------------------
# occurrence index
@dataclass
class Occ:
    path: str
    level: int
    cell: str
    named: bool          # last segment carries an instance name
    element: bool        # AREF element path ([c,r] suffix)
    bbox: tuple[float, float, float, float] | None
    name: str | None


def parent_path(p: str) -> str:
    return p.rsplit("/", 1)[0] or "/"


def is_ancestor(a: str, b: str) -> bool:
    """a is a strict ancestor of b (path prefix at a segment boundary; '/' is everyone's ancestor)."""
    if a == b:
        return False
    if a == "/":
        return True
    return b.startswith(a + "/") or b.startswith(a + "[")


class Index:
    def __init__(self, lib: Library, tree: Tree, max_aref_elements: int):
        self.lib, self.tree = lib, tree
        self.occ: dict[str, Occ] = {}
        for path, level, cell, ref, _m, wb in tree.occurrences():
            name = ref.name if ref is not None else None
            self.occ[path] = Occ(path, level, cell, bool(name), False, wb, name)
            if ref is not None and ref.kind == "aref" and ref.cols * ref.rows <= max_aref_elements:
                for r in range(ref.rows):
                    for c in range(ref.cols):
                        ep = f"{path}[{c},{r}]"
                        _, _, eb, _ = tree.resolve(ep)
                        self.occ[ep] = Occ(ep, level, cell, bool(name), True, eb, name)
        self.cands = [o for o in self.occ.values() if o.level >= 1 and o.bbox is not None]
        self.B = np.array([o.bbox for o in self.cands], dtype=float).reshape(-1, 4)
        self.leaf: dict[str, list[str]] = defaultdict(list)
        self.joined: dict[str, list[str]] = defaultdict(list)
        for o in self.occ.values():
            if o.element or o.level == 0:
                continue
            if o.name:
                self.leaf[o.name.lower()].append(o.path)
            segs = o.path.strip("/").split("/")
            if all("@" not in s for s in segs):
                self.joined["_".join(segs).lower()].append(o.path)

    def iou_all(self, b: Any) -> np.ndarray:
        B = self.B
        ix = np.clip(np.minimum(B[:, 2], b[2]) - np.maximum(B[:, 0], b[0]), 0, None)
        iy = np.clip(np.minimum(B[:, 3], b[3]) - np.maximum(B[:, 1], b[1]), 0, None)
        inter = ix * iy
        ua = (B[:, 2] - B[:, 0]) * (B[:, 3] - B[:, 1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
        return inter / np.maximum(ua, 1e-9)

    def bbox_of(self, paths: list[str]) -> Any:
        bb = None
        for p in paths:
            bb = bbox_union(bb, self.tree.resolve(p)[2])
        return bb


def iou(a: Any, b: Any) -> float:
    if a is None or b is None:
        return 0.0
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    ua = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / ua if ua > 0 else 0.0


def px_bbox_to_dbu(cfg: ChipConfig, bb_px: Any, dbu_per_um: float) -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = cfg.frame.bbox_px_to_um(bb_px)
    return x0 * dbu_per_um, y0 * dbu_per_um, x1 * dbu_per_um, y1 * dbu_per_um


# --------------------------------------------------------------------------------------------------------------------
# mapping cascade
class Mapper:
    def __init__(self, st: LvsSettings, idx: Index, reg: dict[str, dict[str, Any]], aliases: dict[str, Any],
                 dbu_per_um: float):
        self.st, self.idx, self.reg, self.dbu_per_um = st, idx, reg, dbu_per_um
        self.g = st.geo
        self.ids = {k.lower(): v for k, v in (aliases.get("ids") or {}).items()}
        for cid, c in reg.items():  # netlist gds_path entries (an alias file entry wins)
            if c.get("gds_path") and cid.lower() not in self.ids:
                self.ids[cid.lower()] = {"paths": list(c["gds_path"]), "note": "netlist gds_path", "_netlist": True}
        self.blocks = sorted(aliases.get("blocks") or [], key=lambda b: -len(b["prefix"]))
        self.tables = {name: {str(k).lower(): v for k, v in t.items()}
                       for name, t in (aliases.get("tables") or {}).items()}
        self.used_alias_keys: set[tuple[str, str]] = set()
        self.extend = {k.lower(): list(v) for k, v in (aliases.get("extend") or {}).items()}

    def has_shapes(self, cid: str) -> bool:
        return bool(self.reg[cid].get("shapes"))

    def reg_bbox(self, cid: str) -> Any:
        sh = self.reg[cid].get("shapes") or []
        if not sh:
            return None
        bbs = [shape_bbox_px(s) for s in sh]
        u = (min(b[0] for b in bbs), min(b[1] for b in bbs), max(b[2] for b in bbs), max(b[3] for b in bbs))
        return px_bbox_to_dbu(self.st.chip, u, self.dbu_per_um)

    def shape_bboxes(self, cid: str) -> list[Any]:
        return [px_bbox_to_dbu(self.st.chip, shape_bbox_px(s), self.dbu_per_um) for s in self.reg[cid]["shapes"]]

    # -- stage 3
    def alias(self, cid: str) -> tuple[list[str], str] | None:
        low = cid.lower()
        if low in self.ids:
            e = self.ids[low]
            if not e.get("_netlist"):
                self.used_alias_keys.add(("ids", low))
            note = "netlist gds_path" if e.get("_netlist") else "alias table entry" + (
                f" ({e['note']})" if e.get("note") else "")
            return list(e.get("paths") or []), note
        for b in self.blocks:
            if not low.startswith(b["prefix"].lower()):
                continue
            local = low[len(b["prefix"]):]
            table = self.tables[b["table"]]
            if local in table:
                self.used_alias_keys.add((b["table"], local))
                v = table[local]
                vals = v if isinstance(v, list) else [v]
                paths = [x if x.startswith("/") else f"{b['path']}/{x}" for x in vals]
                return paths, f"alias block {b['prefix']} -> {b['path']}, {local} -> {', '.join(vals)}"
            if table.get("_identity"):
                p = self._find_child_ci(b["path"], local)
                if p:
                    return [p], f"alias block {b['prefix']} -> {b['path']}, same local name"
            return None  # longest prefix decides; no fall-through to shorter prefixes
        return None

    def _find_child_ci(self, base: str, local: str) -> str | None:
        """Path base/<local> where <local> may span several segments; case-insensitive on instance names."""
        cur = base
        for seg in local.split("/"):
            cell = self.idx.lib.cells[self.idx.tree.resolve(cur)[0]]
            hit = [s for s, r in zip(cell.segments, cell.refs, strict=True) if r.name and r.name.lower() == seg.lower()]
            if len(hit) != 1:
                return None
            cur = f"{cur}/{hit[0]}"
        return cur

    # -- stage 4
    def best_for(self, bb: Any) -> tuple[str, float, tuple[str, float] | None] | None:
        """(path, iou, rival) or None. Deepest best candidate; unnamed children climb to a parent with the same IoU;
        ambiguous when an unrelated candidate is within iou_ambiguous of the best."""
        v = self.idx.iou_all(bb)
        if not len(v) or v.max() < self.g["iou_accept"]:
            return None
        cands = self.idx.cands
        order = sorted(range(len(v)), key=lambda k: (-round(float(v[k]), 9), -cands[k].level, cands[k].path))
        k0 = order[0]
        best = cands[k0]
        best_iou = float(v[k0])
        rival = None
        for k in order[1:]:
            if float(v[k]) < best_iou - self.g["iou_ambiguous"]:
                break
            o = cands[k]
            if not (is_ancestor(o.path, best.path) or is_ancestor(best.path, o.path)):
                rival = (o.path, float(v[k]))
                break
        chosen, chosen_iou = best, best_iou
        while True:
            seg = chosen.path.rsplit("/", 1)[1]
            unnamed = seg.startswith("@") or chosen.element
            if not unnamed:
                break
            pp = chosen.path[: chosen.path.rindex("[")] if chosen.element else parent_path(chosen.path)
            po = self.idx.occ.get(pp)
            if po is None or po.level < 1 or iou(po.bbox, bb) < chosen_iou - self.g["iou_climb"]:
                break
            chosen, chosen_iou = po, iou(po.bbox, bb)
        return chosen.path, chosen_iou, rival

    def geometry(self, cid: str) -> tuple[list[str] | None, str]:
        if not self.has_shapes(cid):
            return None, "no layout counterpart found by name or alias; no picture shape for the geometry fallback"
        union = self.reg_bbox(cid)
        shapes = self.shape_bboxes(cid)
        r = self.best_for(union)
        if r and r[2] is None and (len(shapes) == 1 or r[1] >= self.g["iou_union_ok"]):
            return [r[0]], f"geometry: IoU {r[1]:.2f}"
        if len(shapes) > 1:
            paths: list[str] = []
            ious: list[float] = []
            miss, amb = 0, []
            for sb in shapes:
                s = self.best_for(sb)
                if s is None:
                    miss += 1
                elif s[2] is not None:
                    amb.append(f"{s[0]} ~ {s[2][0]}")
                elif s[0] not in paths:
                    paths.append(s[0])
                    ious.append(s[1])
                else:
                    ious.append(s[1])
            if paths and not amb:
                note = f"geometry per shape: IoU {', '.join(f'{x:.2f}' for x in ious)}"
                if miss:
                    note += f"; {miss} of {len(shapes)} shapes unmatched"
                return paths, note
            if amb:
                return None, "geometry ambiguous per shape: " + "; ".join(amb)
        if r and r[2] is not None:
            return None, f"geometry ambiguous: {r[0]} (IoU {r[1]:.2f}) vs {r[2][0]} (IoU {r[2][1]:.2f})"
        return None, f"no layout instance overlaps the registry shape (best IoU below {self.g['iou_accept']:.2f})"

    def map(self, cid: str) -> dict[str, Any]:
        low = cid.lower()
        reg_bb = self.reg_bbox(cid)

        def done(match: str, paths: list[str], note: str) -> dict[str, Any]:
            if paths and low in self.extend:
                self.used_alias_keys.add(("extend", low))
                ext = [p for p in self.extend[low] if p not in paths]
                for p in ext:
                    self.idx.tree.resolve(p)
                paths = paths + ext
                note = f"{note}; plus {', '.join(ext)} from the alias table (extend)"
            if paths:
                ov = iou(self.idx.bbox_of(paths), reg_bb) if reg_bb is not None else None
                if match != "geometry" and ov is not None:
                    note = f"{note}; IoU {ov:.2f}"
                return {"paths": paths, "match": match, "note": note, "_iou": ov}
            return {"paths": [], "match": "none", "note": note, "_iou": None}

        if self.reg[cid].get("withheld"):
            return done("none", [], f"withheld: {self.reg[cid]['withheld']}")
        if low in self.idx.leaf:
            return done("exact", sorted(self.idx.leaf[low]), "instance name")
        if low in self.idx.joined:
            return done("exact", sorted(self.idx.joined[low]), "joined instance path")
        a = self.alias(cid)
        if a is not None:
            paths, note = a
            for p in paths:
                self.idx.tree.resolve(p)  # raises KeyError on a bad alias entry (config error, not a silent miss)
            if not paths:
                return done("none", [], note)
            return done("alias", paths, note)
        gp, note = self.geometry(cid)
        if gp:
            return done("geometry", gp, note)
        return done("none", [], note)


# --------------------------------------------------------------------------------------------------------------------
# hierarchy and schematic groups
def build_hierarchy(st: LvsSettings, raw: dict[str, Any]) -> list[dict[str, Any]]:
    """Root (kind die) > extra groups > registry subsystems (nested by their `parent`) > components / parts."""
    subs = raw["subsystems"]
    groups = st.extra_groups
    clash = set(subs) | {c["id"] for c in raw["components"]}
    if st.root_id in clash or {g["id"] for g in groups} & clash:
        raise ValueError("lvs.yaml root / extra_groups ids clash with registry subsystem or component ids")
    h: list[dict[str, Any]] = [{"id": st.root_id, "name": st.root_name, "kind": "die", "parent": None,
                                "category": None}]
    unit_of = {s: g["id"] for g in groups for s in g["members"]}
    for g in groups:
        h.append({"id": g["id"], "name": g["name"], "kind": "subsystem", "parent": g.get("parent", st.root_id),
                  "category": None})
    for sid, s in subs.items():
        parent = s.get("parent") or unit_of.get(sid, st.root_id)
        node: dict[str, Any] = {"id": sid, "name": s["name"], "kind": "subsystem", "parent": parent,
                                "category": None}
        if s.get("color"):  # optional C4 amendment 2026-12-05: color and desc only where the registry has them
            node["color"] = s["color"]
        if s.get("desc"):
            node["desc"] = s["desc"]
        h.append(node)
    for c in raw["components"]:
        par = c.get("parent")
        h.append({"id": c["id"], "name": c["name"], "kind": "part" if par else "component",
                  "parent": par or c["sub"] or st.root_id, "category": c["cat"]})
    return h


def block_membership(hierarchy: list[dict[str, Any]], comps: list[dict[str, Any]],
                     blocks_of: dict[str, list[str]]) -> dict[str, tuple[int, int]]:
    """{node id: (mapped member paths inside its layout blocks, mapped member paths)} for the nodes in blocks_of."""
    kids: dict[str, list[str]] = defaultdict(list)
    for h in hierarchy:
        if h["parent"] is not None:
            kids[h["parent"]].append(h["id"])
    paths_of = {c["id"]: c["layout"]["paths"] for c in comps}

    def members(nid: str) -> list[str]:
        out = list(paths_of.get(nid, []))
        for k in kids.get(nid, []):
            out += members(k)
        return out

    res = {}
    for nid, blocks in blocks_of.items():
        mp = members(nid)
        res[nid] = (sum(1 for p in mp if any(b == "/" or p == b or is_ancestor(b, p) for b in blocks)), len(mp))
    return res


def add_hierarchy_layout(hierarchy: list[dict[str, Any]], comps: list[dict[str, Any]], table: dict[str, Any],
                         tree: Tree, from_netlist: frozenset[str] = frozenset()) -> None:
    """Optional C4 extension: `layout` {paths, match, note} on hierarchy nodes listed in `table` (alias file
    `hierarchy:` section or netlist block `gds_path`). Note = how many mapped member paths lie inside the block."""
    ids = {h["id"] for h in hierarchy}
    for nid in table:
        if nid not in ids:
            raise KeyError(f"hierarchy layout block: unknown node {nid}")
    for h in hierarchy:
        if h["id"] not in table:
            continue
        blocks = list(table[h["id"]])
        for b in blocks:
            tree.resolve(b)
        inside, n_mp = block_membership(hierarchy, comps, {h["id"]: blocks})[h["id"]]
        h["layout"] = {"paths": blocks, "match": "alias",
                       "note": f"layout block from the {'netlist gds_path' if h['id'] in from_netlist else 'alias table'}; "
                               f"{inside} of {n_mp} mapped member paths inside"}


def schematic_section(sch: dict[str, Any], reg: dict[str, dict[str, Any]], hierarchy: list[dict[str, Any]],
                      pad: float) -> dict[str, Any]:
    """C4 schematic: items as SVG fragments (no-comp items get no hit/highlight), anchor = the generator's anchor or
    the drawn bbox centre; groups = per-subsystem bbox of the items whose components all belong to that subsystem,
    padded; a subsystem node with child groups also unites them (padded again)."""
    sub_of = {k: c["sub"] for k, c in reg.items()}
    per_sub: dict[str, Any] = defaultdict(lambda: None)
    items = []
    for it in sch["items"]:
        comps = [c for c in it["comps"] if c in reg]
        bb = it.get("bbox")
        anchor = it.get("anchor") or ([(bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2] if bb else [0, 0])
        items.append({"comps": comps, "anchor": anchor, "draw": it["draw"],
                      "hit": it["hit"] if comps else "", "highlight": it["highlight"] if comps else "",
                      "kind": it["kind"]})  # optional C4 amendment 2026-12-05: device | wire | label | frame
        subs = {sub_of[c] for c in comps}
        if len(subs) == 1 and bb:
            s = subs.pop()
            per_sub[s] = bbox_union(per_sub[s], tuple(bb))
    group_bb: dict[str, Any] = {}
    for s, bb in per_sub.items():
        group_bb[s] = (bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)
    parent = {h["id"]: h["parent"] for h in hierarchy}
    depth: dict[str, int] = {}

    def dep(n: str) -> int:
        if n not in depth:
            p = parent.get(n)
            depth[n] = 0 if p is None else dep(p) + 1
        return depth[n]

    subsystems = [h for h in hierarchy if h["kind"] == "subsystem"]
    for h in sorted(subsystems, key=lambda h: -dep(h["id"])):
        kids = [group_bb[k] for k, p in parent.items() if p == h["id"] and k in group_bb and k != h["id"]]
        if not kids:
            continue
        bb = group_bb.get(h["id"])
        for k in kids:
            bb = bbox_union(bb, k)
        group_bb[h["id"]] = (bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)
    groups = [{"id": h["id"], "bbox": [round(v, 3) for v in group_bb[h["id"]]]}
              for h in hierarchy if h["id"] in group_bb]
    if "views" not in sch:
        return {"viewBox": sch["viewBox"], "groups": groups, "items": items}
    return views_section(sch, reg, hierarchy, pad)


def _view_items(sch_items: list[dict[str, Any]], reg: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    items = []
    for it in sch_items:
        comps = [c for c in it["comps"] if c in reg]
        bb = it.get("bbox")
        anchor = it.get("anchor") or ([(bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2] if bb else [0, 0])
        x = {"comps": comps, "anchor": anchor, "draw": it["draw"], "hit": it["hit"] if comps else "",
             "highlight": it["highlight"] if comps else "", "kind": it["kind"]}
        if it["kind"] == "block":
            x["hier"] = it["hier"]
            if it.get("open"):
                x["open"] = it["open"]
        elif it["kind"] == "port":
            x["hit"] = x["highlight"] = ""  # a port is not selectable on its own
            x["label"] = it.get("label", "")
        items.append(x)
    return items


def view_groups(sch_items: list[dict[str, Any]], reg: dict[str, dict[str, Any]], hierarchy: list[dict[str, Any]],
                pad: float, view: str | None) -> list[dict[str, Any]]:
    """Groups of one view: a block item is the group of its hierarchy node, device items group by subsystem; a
    subsystem inside the view (the view's own node or below it; every subsystem in the root view) also unites its
    child groups (padded again)."""
    parent = {h["id"]: h["parent"] for h in hierarchy}
    kind = {h["id"]: h["kind"] for h in hierarchy}
    bb: dict[str, Any] = {}
    for it in sch_items:
        b = it.get("bbox")
        if not b:
            continue
        if it["kind"] == "block":
            bb[it["hier"]] = bbox_union(bb.get(it["hier"]), tuple(b))
        elif it["kind"] == "device" and it["comps"] and it["comps"][0] in reg:
            s = reg[it["comps"][0]]["sub"]
            bb[s] = bbox_union(bb.get(s), tuple(b))
    group_bb = {k: (v[0] - pad, v[1] - pad, v[2] + pad, v[3] + pad) for k, v in bb.items()}

    def above_view(n: str) -> bool:  # n is a strict ancestor of the view's node
        if view is None:
            return False
        cur = parent.get(view)
        while cur is not None:
            if cur == n:
                return True
            cur = parent.get(cur)
        return False

    depth: dict[str, int] = {}

    def dep(n: str) -> int:
        if n not in depth:
            p = parent.get(n)
            depth[n] = 0 if p is None else dep(p) + 1
        return depth[n]

    for h in sorted((h for h in hierarchy if h["kind"] == "subsystem"), key=lambda h: -dep(h["id"])):
        if above_view(h["id"]):
            continue
        kids = [group_bb[k] for k, p in parent.items() if p == h["id"] and k in group_bb and k != h["id"]
                and kind.get(k) == "subsystem"]
        if not kids:
            continue
        u = group_bb.get(h["id"])
        for k in kids:
            u = bbox_union(u, k)
        group_bb[h["id"]] = (u[0] - pad, u[1] - pad, u[2] + pad, u[3] + pad)
    return [{"id": h["id"], "bbox": [round(v, 3) for v in group_bb[h["id"]]]}
            for h in hierarchy if h["id"] in group_bb]


def views_section(sch: dict[str, Any], reg: dict[str, dict[str, Any]], hierarchy: list[dict[str, Any]],
                  pad: float) -> dict[str, Any]:
    """C4 schematic with the "schematic views" amendment: root view + title + views, groups per view."""
    out: dict[str, Any] = {"viewBox": sch["viewBox"], "groups": view_groups(sch["items"], reg, hierarchy, pad, None),
                           "items": _view_items(sch["items"], reg), "title": sch["title"], "views": []}
    for v in sch["views"]:
        out["views"].append({"id": v["id"], "parent": v["parent"], "title": v["title"], "viewBox": v["viewBox"],
                             "groups": view_groups(v["items"], reg, hierarchy, pad, v["id"]),
                             "items": _view_items(v["items"], reg)})
    return out


# --------------------------------------------------------------------------------------------------------------------
# layout-only paths and nets
def classify(path: str, rules: list[tuple[str, re.Pattern[str]]]) -> str:
    seg = path.rsplit("/", 1)[1].lower()
    for kind, rx in rules:
        if rx.search(seg):
            return kind
    return "other"


def layout_only(idx: Index, mapped: set[str], rules: list[tuple[str, re.Pattern[str]]]) -> list[dict[str, str]]:
    """Unmapped children of every occurrence that is an ancestor of a mapped path (recursively), starting at the top.
    Mapped occurrences and their subtrees are not listed; containers' own polygons are not addressable by path."""
    anc: set[str] = set()
    for p in mapped:
        q = p.split("[")[0] if p.endswith("]") else p
        while q != "/":
            q = parent_path(q)
            anc.add(q)
    out: list[dict[str, str]] = []

    def walk(path: str) -> None:
        cell = idx.lib.cells[idx.tree.resolve(path)[0]]
        base = "" if path == "/" else path
        for seg, ref in zip(cell.segments, cell.refs, strict=True):
            cp = f"{base}/{seg}"
            if cp in mapped:
                continue
            if cp in anc and ref.kind == "sref":
                walk(cp)
            elif cp in anc:  # AREF holding mapped elements: list unmapped elements
                for r in range(ref.rows):
                    for c in range(ref.cols):
                        ep = f"{cp}[{c},{r}]"
                        if ep not in mapped:
                            out.append({"path": ep, "kind": classify(cp, rules)})
            else:
                out.append({"path": cp, "kind": classify(cp, rules)})

    if mapped:
        walk("/")
    return out


def nets(lib: Library, top: str, net_label: tuple[int, int], um_per_dbu: float) -> tuple[list[dict[str, Any]], int]:
    """Nets from NET_LABEL texts: name = holding-cell C1 path (no leading slash) + '/' + text (`@<layer>` suffix
    stripped); top-level labels keep the bare text. Label xy in um, 4 decimals."""
    lay, dt_ = net_label
    has: dict[str, bool] = {}

    def has_text(name: str) -> bool:
        if name not in has:
            c = lib.cells[name]
            has[name] = (any(t.layer == lay and t.texttype == dt_ for t in c.texts)
                         or any(has_text(r.child) for r in c.refs))
        return has[name]

    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    n = 0
    stack = [("/", top, IDENTITY)]
    while stack:
        path, name, m = stack.pop()
        cell = lib.cells[name]
        for t in cell.texts:
            if t.layer != lay or t.texttype != dt_:
                continue
            x, y = apply(m, *t.xy)
            base = t.string.split("@", 1)[0]
            qual = base if path == "/" else f"{path.strip('/')}/{base}"
            groups[qual].append({"path": path, "xy": [round(x * um_per_dbu, 4), round(y * um_per_dbu, 4)]})
            n += 1
        base = "" if path == "/" else path
        for seg, ref in reversed(list(zip(cell.segments, cell.refs, strict=True))):
            if not has_text(ref.child):
                continue
            if ref.kind == "sref":
                stack.append((f"{base}/{seg}", ref.child, compose(m, ref.affine())))
            else:
                for r in range(ref.rows):
                    for c in range(ref.cols):
                        stack.append((f"{base}/{seg}[{c},{r}]", ref.child, compose(m, ref.element_affine(c, r))))
    out = [{"name": k, "kind": "electrical", "labels": v} for k, v in sorted(groups.items())]
    return out, n


# --------------------------------------------------------------------------------------------------------------------
# golden paths
GOLDEN_SEMANTICS = {
    "path": "C1: segment = instance name (SREF/AREF PROPATTR 0) if unique among siblings, else @<ordinal> or "
            "<name>@<ordinal>; ordinal = 0-based index among the SREF/AREF records of the parent structure in "
            "file record order; AREF element suffix [col,row], 0-based",
    "level": "number of segments; '/' = top cell = level 0",
    "bbox": "world [xmin, ymin, xmax, ymax] in DBU (1 DBU = 1 nm), float, rounded to 0.001; = axis-aligned bbox "
            "of the 4 corners of the cell's hierarchical bbox under the composed top-to-occurrence transform; "
            "hierarchical bbox = own BOUNDARY/BOX/PATH vertices (TEXT excluded) united with each reference's "
            "transformed child-bbox corners (AREF: 4 corner elements); a whole AREF path gives the bbox of all "
            "its elements"}


def golden(st: LvsSettings, idx: Index, tree: Tree, lib: Library) -> list[dict[str, Any]]:
    """Diverse C1 paths for the gdsjam reader test. Order: '/', `golden.paths` (curated), `aref_probes` ({base,
    largest}: the first / largest AREF under base, whole and its last element), `extra`, `fill` rules in order
    ({level, contains, new_parent}: occurrences in file order), then automatic picks (mirrored, rotated,
    @ordinal, AREF whole and element, one per level) until `count` (default 60, or all occurrences if fewer)."""
    g = st.golden
    occ = idx.occ
    count = int(g.get("count", 60))
    picks: list[str] = []

    def add(p: str) -> None:
        tree.resolve(p)  # must exist
        if p not in picks:
            picks.append(p)

    def first_aref(base: str, largest: bool = False) -> tuple[int, str, Any]:
        cell = lib.cells[tree.resolve(base)[0]]
        ar = [(r.cols * r.rows, s, r) for s, r in zip(cell.segments, cell.refs, strict=True) if r.kind == "aref"]
        if not ar:
            raise KeyError(f"golden aref_probes: no AREF under {base}")
        return max(ar, key=lambda t: t[0]) if largest else ar[0]

    add("/")
    for p in g.get("paths") or []:
        add(p)
    for pr in g.get("aref_probes") or []:
        _n, seg, r = first_aref(pr["base"], bool(pr.get("largest")))
        add(f"{pr['base'].rstrip('/')}/{seg}")
        add(f"{pr['base'].rstrip('/')}/{seg}[{r.cols - 1},{r.rows - 1}]")
    for p in g.get("extra") or []:
        add(p)
    for rule in g.get("fill") or []:
        for p, o in occ.items():
            if len(picks) >= count:
                break
            if o.element or p in picks:
                continue
            if "level" in rule and o.level != rule["level"]:
                continue
            if rule.get("contains") and rule["contains"] not in p:
                continue
            if rule.get("new_parent") and any(q.startswith(parent_path(p)) for q in picks):
                continue
            add(p)
    # automatic diversity picks
    refs: dict[str, Any] = {}
    for path, _level, _cell, ref, _m, _wb in tree.occurrences():
        refs[path] = ref
    wants = [
        lambda p, o, r: r is not None and r.reflect,
        lambda p, o, r: r is not None and (r.angle % 90) != 0,
        lambda p, o, r: p.rsplit("/", 1)[-1].startswith("@"),
        lambda p, o, r: r is not None and r.kind == "aref",
        lambda p, o, r: o.element,
    ]
    for w in wants:
        for p, o in occ.items():
            if len(picks) >= count:
                break
            if p not in picks and w(p, o, refs.get(p.split("[")[0] if o.element else p)):
                add(p)
                break
    levels = sorted({o.level for o in occ.values()})
    while len(picks) < count:
        before = len(picks)
        for lv in levels:
            nxt = next((p for p, o in occ.items() if o.level == lv and p not in picks), None)
            if nxt is not None and len(picks) < count:
                add(nxt)
        if len(picks) == before:
            break
    out = []
    for p in picks[:count]:
        cell, _m, bb, level = tree.resolve(p)
        out.append({"path": p, "cell": cell, "level": level, "bbox": [round(v, 3) for v in bb] if bb else None})
    return out


# --------------------------------------------------------------------------------------------------------------------
def export(st: LvsSettings) -> dict[str, Any]:
    lib = read_gds(st.gds)
    tree = Tree(lib, st.top)
    idx = Index(lib, tree, int(st.geo["max_aref_elements"]))
    raw = load_registry(st)
    reg = {c["id"]: c for c in raw["components"]}
    aliases = yaml.safe_load(st.aliases.read_text()) if st.aliases else {}
    aliases = aliases or {}
    dbu_per_um = 1.0 / lib.um_per_dbu
    mapper = Mapper(st, idx, reg, aliases, dbu_per_um)

    comps, ious = [], {}
    for c in raw["components"]:
        lay = mapper.map(c["id"])
        ious[c["id"]] = lay.pop("_iou")
        comps.append({"id": c["id"], "name": c["name"], "short": c.get("short", c["name"]), "category": c["cat"],
                      "subsystem": c["sub"], "parent": c.get("parent"), "conf": c.get("conf"),
                      "desc": c.get("desc", ""), "labels": c.get("labels", []), "layout": lay})
    unused = sorted(f"{t}:{k}" for t, tbl in mapper.tables.items() for k in tbl
                    if not k.startswith("_") and (t, k) not in mapper.used_alias_keys)
    unused += sorted(f"ids:{k}" for k, e in mapper.ids.items()
                     if not e.get("_netlist") and ("ids", k) not in mapper.used_alias_keys)
    unused += sorted(f"extend:{k}" for k in mapper.extend if ("extend", k) not in mapper.used_alias_keys)

    hierarchy = build_hierarchy(st, raw)
    hl = dict(aliases.get("hierarchy") or {})
    from_nl = frozenset(sid for sid, s in raw["subsystems"].items() if s.get("gds_path") and sid not in hl)
    for sid in from_nl:
        hl[sid] = list(raw["subsystems"][sid]["gds_path"])
    add_hierarchy_layout(hierarchy, comps, hl, tree, from_nl)
    sch_raw = load_schematic(st)
    sch = schematic_section(sch_raw, reg, hierarchy, st.group_pad) if sch_raw else None
    mapped = {p for c in comps for p in c["layout"]["paths"]}
    lonly = layout_only(idx, mapped, st.kind_rules)
    net_list, n_labels = nets(lib, st.top, st.chip.layer("NET_LABEL"), lib.um_per_dbu)

    prov = st.provenance
    manifest = {
        "schema": "gdsjam.lvs/1",
        "design": {"name": st.design_name, "gdsFile": st.gds_file, "topCell": st.top, "units": "um"},
        "provenance": {"source": prov.get("source", ""),
                       "generator": prov.get("generator", "pic_layouts.harness.lvs_export (photonics-atlas)"),
                       "generatedAt": st.generated_at(),
                       "credit": prov.get("credit", "")},
        "categories": raw["categories"],
        "hierarchy": hierarchy,
        "components": comps,
        "connections": [{"from": x["from"], "to": x["to"], "note": x.get("note", "")} for x in raw["connections"]],
        "schematic": sch,
        "layoutOnly": lonly,
        "nets": net_list,
    }
    st.out_dir.mkdir(parents=True, exist_ok=True)
    st.manifest.write_text(json.dumps(manifest, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    gold = golden(st, idx, tree, lib)
    st.golden_path.write_text(json.dumps({
        "schema": "gdsjam.golden-paths/1", "gdsFile": st.gds_file, "topCell": st.top, "dbuPerUm": dbu_per_um,
        "semantics": GOLDEN_SEMANTICS, "paths": gold}, indent=1) + "\n")
    return {"manifest": manifest, "unused_aliases": unused, "n_net_labels": n_labels, "golden": gold}


# --------------------------------------------------------------------------------------------------------------------
# validation
def nl_drawn(st: LvsSettings) -> set[str] | None:
    """Component ids the netlist draws as schematic devices (schematic not false, not a via waveguide); None when the
    registry is not a netlist."""
    nl = load_netlist_raw(st)
    if nl is None:
        return None
    from .schematic import normalize_connections

    vias = {c["via"] for c in normalize_connections(nl) if c["via"]}
    return {x["id"] for x in nl.get("instances") or [] if x.get("schematic", True) and x["id"] not in vias}


def nl_vias(st: LvsSettings) -> set[str] | None:
    """Component ids the netlist draws only as wires (via waveguides of connections); None when the registry is not a
    netlist."""
    nl = load_netlist_raw(st)
    if nl is None:
        return None
    from .schematic import normalize_connections

    return {c["via"] for c in normalize_connections(nl) if c["via"]}


def check_views(s: dict[str, Any], hierarchy: list[dict[str, Any]], comps: list[dict[str, Any]],
                drawn: set[str] | None, vias: set[str] | None = None) -> list[str]:
    """Strict checks of the "schematic views" amendment: view ids are unique hierarchy node ids, parents exist and
    form a tree rooted at the root view, each view is opened by a block in its parent view, `open` targets exist,
    each block's comps equal its members (the components whose subsystem is the block or below it), every drawn
    component has exactly one device item and every wire-only component (via) exactly one comps-bearing non-block
    item across all views."""
    err: list[str] = []
    hid = {h["id"] for h in hierarchy}
    hpar = {h["id"]: h["parent"] for h in hierarchy}

    def under(sub: Any, n: str) -> bool:  # subsystem `sub` is n or below it in the hierarchy
        seen: set[Any] = set()
        while sub is not None and sub not in seen:
            if sub == n:
                return True
            seen.add(sub)
            sub = hpar.get(sub)
        return False

    def members(n: str) -> set[str]:
        return {c["id"] for c in comps if under(c.get("subsystem"), n)}

    views = s["views"]
    vid = [v["id"] for v in views]
    if len(vid) != len(set(vid)):
        err.append(f"schematic.views: duplicate ids {sorted({x for x in vid if vid.count(x) > 1})}")
    vset = set(vid)
    for v in views:
        if v["id"] not in hid:
            err.append(f"schematic.views.{v['id']}: id is not a hierarchy node")
        if v["parent"] is not None and v["parent"] not in vset:
            err.append(f"schematic.views.{v['id']}: parent {v['parent']!r} is not a view")
    par = {v["id"]: v["parent"] for v in views}
    for v in views:  # parents reach the root (null) without a cycle
        seen, cur = [], v["id"]
        while cur is not None and cur in par and cur not in seen:
            seen.append(cur)
            cur = par[cur]
        if cur is not None and cur in seen:
            err.append(f"schematic.views.{v['id']}: parent cycle")
    by_view = {None: s, **{v["id"]: v for v in views}}
    opened: dict[str, list[Any]] = defaultdict(list)
    device: Counter[str] = Counter()
    carried: Counter[str] = Counter()  # comps-bearing non-block items per component
    for where, v in by_view.items():
        name = "schematic" if where is None else f"schematic.views.{where}"
        for i, it in enumerate(v["items"]):
            k = it.get("kind")
            if k == "device":
                device.update(it["comps"])
            if k != "block":
                carried.update(set(it.get("comps") or []))
            if k != "block":
                continue
            if it["hier"] not in hid:
                err.append(f"{name}.items[{i}]: block hier {it['hier']!r} not in hierarchy")
                continue
            want = members(it["hier"])
            if set(it["comps"]) != want or len(it["comps"]) != len(want):
                miss, extra = sorted(want - set(it["comps"])), sorted(set(it["comps"]) - want)
                err.append(f"{name}.items[{i}]: block {it['hier']} comps differ from its members (missing "
                           f"{miss[:5]}, extra {extra[:5]})")
            if "open" in it:
                if it["open"] not in vset:
                    err.append(f"{name}.items[{i}]: block {it['hier']} opens {it['open']!r}, not a view")
                else:
                    opened[it["open"]].append(where)
    for v in views:
        if opened.get(v["id"]) != [v["parent"]]:
            err.append(f"schematic.views.{v['id']}: opened from {opened.get(v['id'], [])}, expected one block in "
                       f"its parent view {v['parent']!r}")
    for c, n in sorted(device.items()):
        if n > 1:
            err.append(f"schematic views: component {c} has {n} device items (one home view each)")
    if drawn is not None:
        miss = sorted(drawn - set(device))
        extra = sorted(set(device) - drawn)
        if miss:
            err.append(f"schematic views: drawn components without a device item: {miss[:10]}")
        if extra:
            err.append(f"schematic views: device items for components the netlist does not draw: {extra[:10]}")
    if vias is not None:
        bad = sorted(f"{c} ({carried[c]})" for c in vias if carried[c] != 1)
        if bad:
            err.append(f"schematic views: wire-only components not in exactly one comps-bearing item: {bad[:10]}")
    return err


def check(st: LvsSettings, extra: dict[str, Any] | None = None, write: bool = True) -> bool:
    """Validate the manifest and golden list against the GDS (C4 shape, paths, strict rules); write the report when
    `write` (the export), print only otherwise (`--check` writes no file). True when there are no errors."""
    from .schematic import net_names, stated_count_table, svg_issues, wire_ends_off

    errors: list[str] = []
    strict: list[str] = []  # strict-mode findings: errors by default, warnings with --lenient
    m = json.loads(st.manifest.read_text(encoding="utf-8"))
    size = st.manifest.stat().st_size
    lib = read_gds(st.gds)
    tree = Tree(lib, st.top)

    def keys(obj: Any, kind: str, where: str) -> None:
        exp = C4_KEYS[kind]
        if not isinstance(obj, dict):
            errors.append(f"{where}: not an object")
            return
        if list(obj.keys()) != exp:
            errors.append(f"{where}: keys {list(obj.keys())} != C4 {exp}")

    keys(m, "", "manifest")
    if m.get("schema") != "gdsjam.lvs/1":
        errors.append("schema != gdsjam.lvs/1")
    keys(m["design"], "design", "design")
    if m["design"]["topCell"] != st.top:
        errors.append("design.topCell != lvs.yaml top_cell")
    keys(m["provenance"], "provenance", "provenance")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", m["provenance"]["generatedAt"]):
        errors.append("generatedAt not ISO date")
    for k, v in m["categories"].items():
        keys(v, "category", f"categories.{k}")
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", v["color"]):
            errors.append(f"categories.{k}.color")
    hid = [h["id"] for h in m["hierarchy"]]
    for h in m["hierarchy"]:
        opt = [k for k in h if k in ("color", "desc", "layout")]
        hk = {k: v for k, v in h.items() if k not in opt}
        keys(hk, "hierarchy", f"hierarchy.{h.get('id')}")
        if list(h.keys()) != C4_KEYS["hierarchy"] + opt or opt != [k for k in ("color", "desc", "layout") if k in h]:
            errors.append(f"hierarchy.{h['id']}: optional key order {list(h.keys())}")
        if "color" in h and not re.fullmatch(r"#[0-9a-fA-F]{6}", h["color"]):
            errors.append(f"hierarchy.{h['id']}.color")
        if "desc" in h and not isinstance(h["desc"], str):
            errors.append(f"hierarchy.{h['id']}.desc")
        if "layout" in h:
            keys(h["layout"], "layout", f"hierarchy.{h['id']}.layout")
            if list(h.keys())[-1] != "layout" or h["layout"]["match"] not in ("exact", "alias", "geometry"):
                errors.append(f"hierarchy.{h['id']}.layout")
            for p in h["layout"]["paths"]:
                try:
                    tree.resolve(p)
                except KeyError as e:
                    errors.append(f"hierarchy.{h['id']}: {e}")
        if h["kind"] not in ("die", "subsystem", "component", "part"):
            errors.append(f"hierarchy.{h['id']}.kind {h['kind']}")
        if h["parent"] is not None and h["parent"] not in hid:
            errors.append(f"hierarchy.{h['id']}.parent {h['parent']} missing")
    if len(hid) != len(set(hid)):
        errors.append("duplicate hierarchy ids")
    cid = [c["id"] for c in m["components"]]
    if len(cid) != len(set(cid)):
        errors.append("duplicate component ids")
    low_ids = Counter(c.lower() for c in cid)
    for k, n in sorted(low_ids.items()):
        if n > 1 and len({c for c in cid if c.lower() == k}) > 1:
            errors.append(f"component ids differ only in case: {sorted(c for c in cid if c.lower() == k)} (LVS "
                          "matching ignores case)")
    cset, cats = set(cid), set(m["categories"])
    counts: Counter[str] = Counter()
    resolved = 0
    for c in m["components"]:
        keys(c, "component", f"components.{c.get('id')}")
        keys(c["layout"], "layout", f"components.{c['id']}.layout")
        if c["category"] not in cats:
            errors.append(f"components.{c['id']}.category")
        if c["parent"] is not None and c["parent"] not in cset:
            errors.append(f"components.{c['id']}.parent")
        if c["conf"] not in ("L", "I", None):
            errors.append(f"components.{c['id']}.conf")
        mt = c["layout"]["match"]
        counts[mt] += 1
        if mt not in ("exact", "alias", "geometry", "none"):
            errors.append(f"components.{c['id']}.match {mt}")
        if (mt == "none") != (not c["layout"]["paths"]):
            errors.append(f"components.{c['id']}: match/paths inconsistent")
        if mt == "none" and not c["layout"]["note"]:
            errors.append(f"components.{c['id']}: none without a note")
        for p in c["layout"]["paths"]:
            try:
                tree.resolve(p)
                resolved += 1
            except KeyError as e:
                errors.append(f"components.{c['id']}: {e}")
    for i, x in enumerate(m["connections"]):
        keys(x, "connection", f"connections[{i}]")
        for end in ("from", "to"):
            if x[end] not in cset:
                errors.append(f"connections[{i}].{end} {x[end]} not a component")
    s = m["schematic"]
    n_items = n_sch_comps = 0
    m_by_id = {c["id"]: c for c in m["components"]}

    def check_view(v: dict[str, Any], where: str, with_views: bool) -> None:
        vb = v["viewBox"]
        if not (isinstance(vb, list) and len(vb) == 4 and vb[2] > 0 and vb[3] > 0):
            errors.append(f"{where}.viewBox must be [x, y, w, h] with w, h > 0")
            return
        for g in v["groups"]:
            keys(g, "group", f"{where}.groups.{g.get('id')}")
            if g["id"] not in hid:
                errors.append(f"{where}.groups.{g['id']} not in hierarchy")
            b = g["bbox"]
            tol = 1e-6  # float noise of the sums only: coordinates are rounded to 0.001
            if not (b[0] < b[2] and b[1] < b[3] and vb[0] - tol <= b[0] and b[2] <= vb[0] + vb[2] + tol
                    and vb[1] - tol <= b[1] and b[3] <= vb[1] + vb[3] + tol):
                errors.append(f"{where}.groups.{g['id']}: bbox not [x0, y0, x1, y1] inside the viewBox")
        kinds = ("device", "wire", "label", "frame") + (("block", "port") if with_views else ())
        for i, it in enumerate(v["items"]):
            k = it.get("kind", "device")
            if with_views and k == "block":
                exp = [x for x in C4_KEYS["item_block"] if x != "open" or "open" in it]
                if list(it.keys()) != exp:
                    errors.append(f"{where}.items[{i}]: keys {list(it.keys())} != {exp}")
            elif with_views and k == "port":
                if list(it.keys()) != C4_KEYS["item_port"]:
                    errors.append(f"{where}.items[{i}]: keys {list(it.keys())} != {C4_KEYS['item_port']}")
                if it["hit"] or it["highlight"]:
                    errors.append(f"{where}.items[{i}]: port with hit / highlight (ports are not selectable)")
            else:
                keys({kk: vv for kk, vv in it.items() if kk != "kind"}, "item", f"{where}.items[{i}]")
            if k not in kinds:
                errors.append(f"{where}.items[{i}].kind")
            if k == "wire" and it["comps"] and not all(
                    m_by_id[c]["category"] in st.wire_categories for c in it["comps"] if c in m_by_id):
                errors.append(f"{where}.items[{i}]: wire item with non-waveguide components")
            for c in it["comps"]:
                if c not in cset:
                    errors.append(f"{where}.items[{i}].comps {c}")
            for f in ("draw", "hit", "highlight"):
                for why in svg_issues(it[f]):
                    errors.append(f"{where}.items[{i}].{f}: {why}")

    if s is not None:
        with_views = "views" in s
        keys(s, "schematic_views" if with_views else "schematic", "schematic")
        check_view(s, "schematic", with_views)
        n_items = len(s["items"])
        n_sch_comps = len({c for it in s["items"] for c in it["comps"]})
        if with_views:
            errors += check_views(s, m["hierarchy"], m["components"], nl_drawn(st), nl_vias(st))
            for v in s["views"]:
                keys(v, "view", f"schematic.views.{v.get('id')}")
                check_view(v, f"schematic.views.{v['id']}", True)
            n_items += sum(len(v["items"]) for v in s["views"])
            n_sch_comps = len({c for v in [s, *s["views"]] for it in v["items"] for c in it["comps"]})
    lo_res = 0
    for i, x in enumerate(m["layoutOnly"]):
        keys(x, "layoutOnly", f"layoutOnly[{i}]")
        if x["kind"] not in ("routing", "fill", "label", "frame", "other"):
            errors.append(f"layoutOnly[{i}].kind")
        try:
            tree.resolve(x["path"])
            lo_res += 1
        except KeyError as e:
            errors.append(f"layoutOnly[{i}]: {e}")
    n_lab = 0
    for x in m["nets"]:
        keys(x, "net", f"nets.{x.get('name')}")
        for lab in x["labels"]:
            keys(lab, "label", f"nets.{x['name']}.label")
            n_lab += 1
            try:
                tree.resolve(lab["path"])
            except KeyError as e:
                errors.append(f"nets.{x['name']}: {e}")
    g = json.loads(st.golden_path.read_text())
    for e in g["paths"]:
        cell, _m, bb, level = tree.resolve(e["path"])
        if cell != e["cell"] or level != e["level"] or ([round(v, 3) for v in bb] if bb else None) != e["bbox"]:
            errors.append(f"golden {e['path']} mismatch")
    n_golden = len(g["paths"])
    want = int(st.golden.get("count", 60))
    if n_golden != want and n_golden < len(list(tree.occurrences())):
        errors.append(f"golden path count {n_golden} != {want}")
    reg = {c["id"]: c for c in load_registry(st)["components"]}
    dbu_per_um = 1.0 / lib.um_per_dbu
    ious = {}
    for c in m["components"]:
        r = reg.get(c["id"])
        if c["layout"]["paths"] and r is not None and r.get("shapes"):
            bb = None
            for p in c["layout"]["paths"]:
                bb = bbox_union(bb, tree.resolve(p)[2])
            bbs = [shape_bbox_px(sh) for sh in r["shapes"]]
            u = (min(b[0] for b in bbs), min(b[1] for b in bbs), max(b[2] for b in bbs), max(b[3] for b in bbs))
            ious[c["id"]] = iou(bb, px_bbox_to_dbu(st.chip, u, dbu_per_um))
    # strict rules
    nl = load_netlist_raw(st)
    low_note = float(st.geo["iou_low_note"])
    gds_names = {r.name.lower() for cell in lib.cells.values() for r in cell.refs if r.name}
    withheld = {k: v["withheld"] for k, v in reg.items() if v.get("withheld")}
    for c in m["components"]:
        lay = c["layout"]
        if lay["match"] == "none" and c["id"] not in withheld:
            strict.append(f"{c['id']}: no layout (match none) and not withheld ({lay['note']}); draw it, map it, or "
                          "mark it `withheld: <reason>` in the netlist")
        if c["id"] in withheld and c["id"].lower() in gds_names:
            strict.append(f"{c['id']}: withheld, but a GDS instance carries this name")
        if lay["match"] == "exact" and len(lay["paths"]) > 1:
            strict.append(f"{c['id']}: exact match with {len(lay['paths'])} paths {lay['paths'][:4]} (a leaf name "
                          "shared by repeated blocks; use unique or joined ids)")
        if lay["match"] == "exact" and c["conf"] == "L" and c["id"] in ious and ious[c["id"]] < low_note:
            strict.append(f"{c['id']}: located (conf L) exact match with picture-box IoU {ious[c['id']]:.3f} < "
                          f"{low_note} (box or placement wrong)")
    blk = {h["id"]: h["layout"]["paths"] for h in m["hierarchy"] if "layout" in h}
    for nid, (inside, n_mp) in block_membership(m["hierarchy"], m["components"], blk).items():
        if inside < n_mp:
            strict.append(f"hierarchy {nid}: {inside} of {n_mp} mapped member paths inside its layout block "
                          f"{blk[nid]}")
    clear = clear_wires_findings(st, m["schematic"])
    strict += clear or []
    want_nets = net_names(nl) if nl is not None else None
    got_nets = {x["name"] for x in m["nets"]}
    if want_nets is not None:
        for n in sorted(set(want_nets) - got_nets):
            strict.append(f"net {n!r} listed in the netlist has no NET_LABEL")
        for n in sorted(got_nets - set(want_nets)):
            strict.append(f"net {n!r} labelled in the GDS is not listed in the netlist nets")
    counts_tbl = stated_count_table(nl) if nl is not None else []
    for row in counts_tbl:
        if not row["ok"]:
            errors.append(f"stated count {row['kind']}: paper {row['stated']}, netlist {row['found']}")
    for name, cell in lib.cells.items():
        for nv in cell.oversize:
            errors.append(f"GDS cell {name}: polygon with {nv} vertices > {gds_tree.MAX_VERTICES} (GDSII XY record "
                          "limit; split it, e.g. a long spiral into segments)")
    if st.strict:
        errors += [f"strict: {x}" for x in strict]
    unit = gds_tree.selftest()
    errors += [f"unit check {u}" for u in unit if "FAIL" in u]
    n_with = sum(1 for c in m["components"] if c["id"] in withheld)
    if write:
        write_report(st, m, size, counts, errors, extra, {
            "unit": unit, "resolved_component_paths": resolved, "layout_only_resolved": lo_res, "net_labels": n_lab,
            "golden": n_golden, "schematic_items": n_items, "schematic_comps": n_sch_comps,
            "ious": ious, "strict": strict, "counts_tbl": counts_tbl, "withheld": withheld,
            "want_nets": want_nets})
    print(f"manifest {st.manifest}: {size} bytes; match {dict(counts)} ({n_with} withheld); "
          f"mode {'strict' if st.strict else 'lenient'}; strict findings {len(strict)}; errors {len(errors)}")
    for row in counts_tbl:
        print(f"  stated count {row['kind']}: paper {row['stated']}, netlist {row['found']} "
              f"{'ok' if row['ok'] else 'MISMATCH'}")
    if want_nets is not None:
        print(f"  nets: {len(want_nets)} expected, {len(got_nets)} labelled, "
              f"{'match' if set(want_nets) == got_nets else 'MISMATCH'}")
    if clear is not None:
        print(f"  schematic clear_wires: {len(clear)} findings in {1 + len(m['schematic'].get('views', []))} views")
    for e in errors[:50]:
        print("  ERROR", e)
    if m["schematic"]:
        off = {w: len(wire_ends_off(v["items"])) for w, v in
               [("root", m["schematic"]), *((v["id"], v) for v in m["schematic"].get("views", []))]}
        if n_off := sum(off.values()):
            print(f"  WARNING schematic: {n_off} wire ends off their box in {sum(1 for k in off.values() if k)} views ("
                  + ", ".join(f"{w} {k}" for w, k in list(off.items()) if k)[:200]
                  + "); netlist `schematic: {fit_ports: true}` widens the boxes")
    if not st.strict:
        for x in strict[:50]:
            print("  WARNING (lenient)", x)
    return not errors


def write_report(st: LvsSettings, m: dict[str, Any], size: int, counts: Counter[str], errors: list[str],
                 extra: dict[str, Any] | None, stt: dict[str, Any]) -> None:
    comps = m["components"]
    low_note = st.geo["iou_low_note"]
    sch = m["schematic"] or {"items": [], "groups": []}

    def ok(cond: bool) -> str:
        return "pass" if cond else "FAIL"

    lines = [f"# LVS manifest report: {st.top}", "",
             f"Generated {m['provenance']['generatedAt']} by `pic_layouts.harness.lvs_export`. Schema "
             f"`{m['schema']}` (gdsjam contract C4); paths per contract C1.", "",
             "## Validation", "", "| Check | Result |", "|---|---|",
             f"| Manifest file size | {size} bytes ({size / 1024:.1f} KiB) |",
             f"| Schema shape (C4 keys, enums, ISO date, colors) | "
             f"{ok(not any('keys' in e or 'kind' in e or 'match' in e for e in errors))} |",
             f"| Component paths resolve in the GDS | {stt['resolved_component_paths']} resolved |",
             f"| Component ids unique | {ok(not any('duplicate component' in e for e in errors))} ({len(comps)} ids) |",
             f"| Hierarchy nodes with optional `layout` block (paths resolve) | "
             f"{sum(1 for h in m['hierarchy'] if 'layout' in h)} |",
             f"| Hierarchy ids unique, parents exist | "
             f"{ok(not any(e.startswith('hierarchy') or 'duplicate hierarchy' in e for e in errors))} "
             f"({len(m['hierarchy'])} nodes) |",
             f"| Connection endpoints exist | {ok(not any(e.startswith('connections') for e in errors))} "
             f"({len(m['connections'])} connections) |",
             f"| Schematic items (comps exist, SVG allowlist) | {stt['schematic_items']} items, "
             f"{stt['schematic_comps']} components drawn |",
             f"| Schematic item kinds (optional) | "
             f"{', '.join(f'{k} {v}' for k, v in sorted(Counter(it.get('kind') for it in sch['items']).items()))} |",
             *([f"| Schematic views (root + nested; items, components counted over all views) | "
                f"{1 + len(m['schematic']['views'])} views |"] if m["schematic"] and "views" in m["schematic"]
               else []),
             f"| Subsystem nodes with color / desc (optional) | {sum(1 for h in m['hierarchy'] if 'color' in h)} / "
             f"{sum(1 for h in m['hierarchy'] if 'desc' in h)} |",
             f"| layoutOnly paths resolve | {stt['layout_only_resolved']} of {len(m['layoutOnly'])} |",
             f"| Net labels (NET_LABEL text occurrences) | {stt['net_labels']} labels in {len(m['nets'])} nets |",
             f"| Golden paths re-resolved (cell, level, bbox) | {stt['golden']} |",
             f"| C1 formatter/parser unit checks | {'; '.join(stt['unit'])} |",
             f"| Strict rules ({'errors' if st.strict else 'warnings, lenient mode'}) | {len(stt['strict'])} "
             "findings |",
             f"| Withheld components (described, not drawn) | {len(stt['withheld'])} |",
             "| Expected nets (netlist `nets`) | "
             + ("not listed" if stt["want_nets"] is None else
                f"{len(stt['want_nets'])} listed, {ok(set(stt['want_nets']) == {x['name'] for x in m['nets']})}")
             + " |",
             f"| Errors | {len(errors)} |", ""]
    if errors:
        lines += ["Errors:", ""] + [f"- {e}" for e in errors] + [""]
    if stt["strict"] and not st.strict:
        lines += ["Strict findings (lenient mode, not errors):", ""] + [f"- {e}" for e in stt["strict"]] + [""]
    if stt["counts_tbl"]:
        lines += ["## Stated counts", "", "| Kind | Paper | Netlist | Source | Selector | Result |",
                  "|---|---|---|---|---|---|"]
        for row in stt["counts_tbl"]:
            sel = ", ".join(f"{k} {v}" for k, v in row["selector"].items())
            lines.append(f"| {row['kind']} | {row['stated']} | {row['found']} | {row['source']} | {sel} | "
                         f"{ok(row['ok'])} |")
        lines.append("")
    lines += ["## Match statistics", "", "| Match | Components |", "|---|---|"]
    for k in ("exact", "alias", "geometry", "none"):
        lines.append(f"| {k} | {counts.get(k, 0)} |")
    lines += [f"| total | {sum(counts.values())} |", ""]
    by_sub: dict[str, Counter[str]] = defaultdict(Counter)
    for c in comps:
        by_sub[c["subsystem"]][c["layout"]["match"]] += 1
    lines += ["| Subsystem | exact | alias | geometry | none |", "|---|---|---|---|---|"]
    for s, cn in by_sub.items():
        lines.append(f"| {s} | {cn['exact']} | {cn['alias']} | {cn['geometry']} | {cn['none']} |")
    lines.append("")
    by_cat: dict[str, Counter[str]] = defaultdict(Counter)
    for c in comps:
        by_cat[c["category"]][c["layout"]["match"]] += 1
    lines += ["| Category | exact | alias | geometry | none |", "|---|---|---|---|---|"]
    for s, cn in sorted(by_cat.items()):
        lines.append(f"| {s} | {cn['exact']} | {cn['alias']} | {cn['geometry']} | {cn['none']} |")
    lines += ["", "## Unmatched components (schematic-only)", "", "| Id | Category | Withheld | Reason |",
              "|---|---|---|---|"]
    for c in comps:
        if c["layout"]["match"] == "none":
            lines.append(f"| {c['id']} | {c['category']} | {'yes' if c['id'] in stt['withheld'] else 'no'} | "
                         f"{c['layout']['note']} |")
    lines += ["", "## Geometry matches", "", "| Id | Paths | Note |", "|---|---|---|"]
    for c in comps:
        if c["layout"]["match"] == "geometry":
            lines.append(f"| {c['id']} | {'<br>'.join(c['layout']['paths'])} | {c['layout']['note']} |")
    ious = stt["ious"]
    low = [c for c in comps if c["layout"]["match"] in ("exact", "alias") and c["id"] in ious
           and ious[c["id"]] < low_note]
    lines += ["", f"## Name/alias matches with bbox IoU below {low_note} (review list)", "",
              "| Id | conf | Paths | IoU |", "|---|---|---|---|"]
    for c in low:
        lines.append(f"| {c['id']} | {c['conf']} | {'<br>'.join(c['layout']['paths'])} | {ious[c['id']]:.3f} |")
    lines += ["", "## Alias table entries not used", ""]
    if extra:
        lines += [f"- {u}" for u in extra["unused_aliases"]] or ["- none"]
    else:
        lines += ["- not computed in --check mode (run the export to list them)"]
    lines += ["", "## Hierarchy layout blocks (optional C4 extension)", "", "| Node | Kind | Paths | Note |",
              "|---|---|---|---|"]
    for h in m["hierarchy"]:
        if "layout" in h:
            lines.append(f"| {h['id']} | {h['kind']} | {'<br>'.join(h['layout']['paths'])} | {h['layout']['note']} |")
    lo = Counter(x["kind"] for x in m["layoutOnly"])
    lines += ["", "## Layout-only paths", "",
              f"{len(m['layoutOnly'])} paths (unmapped children of every ancestor of a mapped path): "
              + ", ".join(f"{k} {v}" for k, v in sorted(lo.items())) + ".", "",
              "## Schematic", "", f"{stt['schematic_items']} items (source: {st.schematic.get('source')}). Groups: "
              + (", ".join(g["id"] for g in sch["groups"]) or "none") + ".", ""]
    st.report.write_text("\n".join(lines) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--chip", required=True, help="chip folder with config/lvs.yaml")
    ap.add_argument("--check", action="store_true",
                    help="validate the existing manifest and golden list only; writes no file")
    ap.add_argument("--lenient", action="store_true",
                    help="strict-mode findings (none, multi-path exact, low IoU on located, block membership, nets) "
                         "become warnings")
    ap.add_argument("--date", help="provenance.generatedAt (ISO date); default lvs.yaml provenance.generated_at, "
                                   "else the date in published_gds_name")
    a = ap.parse_args()
    st = LvsSettings(use(a.chip))
    st.strict = not a.lenient
    st.date = a.date
    extra = None
    if not a.check:
        r = export(st)
        extra = {"unused_aliases": r["unused_aliases"]}
        print(f"exported {st.manifest}; NET_LABEL text occurrences {r['n_net_labels']}; golden {len(r['golden'])}")
    return 0 if check(st, extra, write=not a.check) else 1


if __name__ == "__main__":
    sys.exit(main())

