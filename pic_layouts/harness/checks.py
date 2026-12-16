"""Layout checks over a GDS (written by gdsfactory with metadata, so ports and cell info survive).

  (a) wg    waveguide overlap / crossing: inside every container cell (top cell + subsystem cells), the WG
            polygons of each direct child instance (flattened) and of the container's own shapes are ANDed
            pairwise. Device cells are atomic, so intended junctions inside a device are never reported;
            abutting route segments (shared port faces) give zero-area overlaps and slivers thinner than
            2 x tol are dropped. Cut cores (core_cuts): pieces of the merged optical core (conn.layers, default WG)
            that face each other across a gap of up to 10 nm without touching within 2 um of it fail, with the
            position (px and um) and the gap; every chip, no configuration.
  (b) metal shorts / splits / opens: conductors (config/layers.yaml connectivity) are flattened and extracted with
            klayout LayoutToNetlist into islands (one island = one connected conductor).
            Explicit names: GDS texts on NET_LABEL (90/0) placed on metal (net_label()). Each name is qualified by
            the instance path of the cell holding the label, relative to the checked top (`tx1/mod_te/te_rf_s1`;
            instance name where set, else `<cell>#<k>` = k-th unnamed instance of that cell in its parent, `[j]` per
            array element; labels in top keep their bare name; --flat-names: bare names). A label binds to the
            topmost conductor under it, or to the conductor named by a `@<layer>` text suffix (`sig@M2`, written by
            net_label(..., layer_name="M2")) so an M2 trace under an M3 field can be named.
            Auto names: every electrical port (port_type electrical / pad on a conductor layer) of every instance at
            any depth is a terminal named `<instance path>.<port>`. A port re-exported unchanged by a parent (same
            position, parent path a prefix) is an alias of the deepest one; the terminal's OWNER is the shallowest
            alias (the level that promised the connection). Two terminals of unrelated instances at one position
            with opposite orientations are MATED: an implied join.
            Groups: union of declared joins (every top-level `net_joins:` list in config/*.yaml, [name_a, name_b,
            reason]; explicit or auto names; --no-joins: off) and implied mated joins.
              SHORT  one island carries names of 2+ groups that each hold an explicit label;
              SHORT (unlabelled nets)  labels and terminals are net seeds; two seeds on one island are one net if
                     they share a group, belong to one device instance, or are connected inside a cell (checked top
                     included) that holds them in different children, one of them a device / wiring cell or the
                     cell's own metal (lowest common ancestor: drawn by that cell's owner; a subsystem checked alone
                     gives the same result as inside the chip). A label belongs to the deepest cell whose metal is
                     under it; an `attached` terminal is joined to the metal landing on its port window. Seeds still
                     apart are connected only above their common parent (a strap in the top across two pads of one
                     subsystem) or between subsystems without a join / mate / label / port landing: SHORT.
                     Limit: a short drawn inside one cell between two of its own unlabelled children counts as drawn
                     by that cell's owner (seen only through labels or device ports);
              split  one group (explicit, joined or mated) lies on 2+ islands (a declared but undrawn join, or
                     mated ports whose metal does not connect, e.g. M2 trace end on an M3 pad without VIA2);
                     islands that are the drawn ends of electrical connections through one withheld netlist part
                     with one `net:` value are one node here (lvs_conn.withheld_bridges: a route the source does
                     not show, kept connected in the netlist); every other split still fails; a terminal that is such a
                     drawn end is not OPEN either;
              OPEN   a terminal whose island holds only metal of its owner and no bond opening (PADOPEN over the
                     island's M3), e.g. a device M2 tab ending under a pad's M3 with no via (open terminal);
              FLOATING  a terminal island (merged through device_joins) that reaches no bond opening, no export, no
                     label whose net continues (another name in its group, or another island), and terminals of fewer
                     than 2 devices (cells with 2+ separate conductors among their ports; pads, via stacks and leads
                     are wiring), e.g. a lead whose pad via is missing; OPEN and electrical_open_allow terminals are
                     not reported again;
              SPACING  two different islands (merged through device_joins) on one conductor layer closer than
                     metal.min_spacing_um (config/checks.yaml);
              HEATER contact  a HEATER polygon overlapping M2 must carry VIA1 to M2 at 2+ places (both ends): HEATER is
                     not a conductor, so a missing heater contact splits nothing;
              device joins: config/checks.yaml metal.device_joins merges the islands of listed ports of one device
                     instance (one node through the device, e.g. SOA n-contact strips on both sides of the mesa) for
                     short / split detection;
              SHORT across device: two ports of one cell instance that are separate conductors inside the cell
                     alone are one island at the checked level and not joined by declaration (allowlist of same-net
                     port sets: config/checks.yaml metal.device_same_net);
              unplaced  label not on any conductor (or not on its named conductor);
              FLOATING piece  an island with no terminal and no label (forgotten or decorative metal, an unported
                     pad); the largest 5 are listed, then a count. Allowed: metal.floating_metal_allow [{bbox_px:
                     [x0, y0, x1, y1], reason}] (islands whose bbox lies inside the image px box; use counts), or
                     metal.floating_metal: info + metal.floating_metal_reason (whole chip: info line only, for chips
                     whose decorative metal is intentionally unported);
              NET missing / NET extra  expected net names: when the netlist (config/lvs.yaml registry {source:
                     netlist, path}) has a top-level `nets:` list (entries a name or {name, source}), the NET_LABEL
                     names found (instance-path qualified as above, `@<layer>` stripped; --flat-names: bare names)
                     must equal it. No `nets:` key, another registry source, or a checked top other than lvs.yaml
                     top_cell: not checked (info line says why).
            HEATER is a resistor and not in the conductor list.
            Optional layers: HEATER, M1, M2, M3, VIA1, VIA2 and PADOPEN may be absent from layers.yaml; the sub-checks
            that need them are skipped with an info note (no PADOPEN: no bond openings, so no terminal is wirebond;
            no HEATER / VIA1 / M2: no HEATER contact check). Connectivity may list any conductors (one is enough).
  (c) ports optical: unmated optical / edge_coupler ports of the child instances of every container (matched by
            position within tol and opposite orientation, or exported as a container port); allowlist in
            config/checks.yaml ports.optical_open_allow. Widths: two mated optical ports, or a child port and the
            container port exporting it, must have the same width within ports.width_tol_um (default 0.001 um):
            WIDTH mismatch (not allowlistable). Electrical: geometric attachment test per terminal, classes
              attached      conductor metal of another instance (or a parent) touches the port at its position;
              island        not touched at the port, but its island carries metal outside the owner (another port of
                            the same pad / via stack is used);
              wirebond      island has a bond opening (PADOPEN on its M3) and nothing else on chip attaches;
              exported      exported by the checked top (continues outside this GDS);
              open          none of the above (also reported by (b) as OPEN);
              no_metal      no conductor of the port's layer at the port position (issue);
            electrical ports on non-conductor layers (stock rectangles on WG, DEEP_ETCH...) are counted, not checked.
  (e) optical continuity: every optical port of a container child must have WG just inside its face (mated
            ports are probed from both sides, one per instance); a passive two-port child (no electrical ports:
            straight, bend, route) must carry both ports on one connected WG polygon. Port groups for 3+ port cells
            and devices: ports.port_groups [{cell: regex on the cell name, groups: [[o1, o2], [o3, o4, o5]],
            separate: false, reason}]: each group's ports must lie on one connected WG polygon (port group broken);
            with separate: true, ports of different groups must not share one (port groups joined).
  (d) bends every cell with bend info (radius / min_bend_radius) and every other cell with own WG polygons (minimum
            curvature radius estimated from the polygon edges) against the project minimum from config/checks.yaml
            (bends.min_radius_from -> cells_passives.yaml xsection.radius_px); exceptions per cell / instance path
            with a reason and a floor radius in config/checks.yaml bends.exceptions.
            Optional bends.smooth {cells: regex, max_turn_deg, window_um, radius_tolerance} (smooth_report): the
            centre line of each matching cell, rebuilt from its outline, must have no tangent break (a vertex turning
            more than sqrt(8 dbu / R_min) or max_turn_deg, plus the grid-noise bound of its segments) and no local
            radius (circle over window_um of arc length) below the minimum; chips without it are not checked.
            A bends.exceptions entry with a `cell` regex and no `path` sets the floor radius of the matching cells
            here too (their turn limit and default window follow that floor).
  (f) conn  optical connections against the netlist (lvs_conn.py): wire pieces (optical core outside the netlist
            device cells) and port mates extracted from the geometry must join exactly the ports of each netlist
            connection (a withheld end at one parent port: `parent_port`, else the nearest), each drawn `via` must lie
            on its connection's piece, every id of an optical connection must be drawn (MISSING), the GDS top must be
            lvs.yaml top_cell (TOP), and device kinds must join their optical ports as their rule says (conn.kinds,
            built-in crossing rule) or, without a rule, alike (checks.yaml conn: {layers, kinds, kind_allow}).
  (g) nets  electrical connections against the netlist (lvs_conn.py): a connection's `net:` must be a NET_LABEL on the
            metal island of each drawn end (a consistent net-name swap fails); an end without a terminal whose
            instance metal touches 2+ labelled islands is AMBIGUOUS; `net:` required when the netlist lists `nets:` and
            the ends' metal is labelled; without `net:` the drawn ends must share one island.
  (h) etch  layers over the optical core (conn.layers, default WG): gdsjam paints layers in (layer, datatype) order, so
            a layer over the core hides it. Etch layers (layers.yaml `role: etch`, or no role and a name ending in
            ETCH) must not overlap the core except inside cells of etch.overlap_allow [{cells: regex, reason, layers,
            max_area_um2}] (grating teeth); any other layer over the core needs an `over_core:` reason in layers.yaml
            (COVER otherwise; such a layer is then not measured). Pieces thinner than etch.sliver_um (default 0.01 um,
            at most 0.05; grid rounding at diagonal edges) are counted as info. Polygons with holes or keyhole cut lines
            fail on the core layers (KEYHOLE) and are WARNING lines on the others (gdsjam fills some keyholes solid).
  (i) active  contact / heater metal of active devices over their waveguide core (conn.layers, default WG):
            checks.yaml active.devices [{cells: regex on cell names, layers: [contact / heater layers], min_overlap_um
            | max_gap_um, pieces: each | any, core: cell | chip, reason}]. For every placement of a matching cell the
            shapes on `layers` (cell subtree, merged into connected pieces) are measured against the core drawn inside
            that cell (core: chip = any core of the checked top under the placement, for heater cells drawn over a
            separate route): with min_overlap_um each piece must overlap the core by a strip at least that wide
            (OFF-CORE with the gap in um, THIN with the overlap width); with max_gap_um each piece must lie within that
            distance (FAR; electrodes beside the guide, thin-film LN); pieces: any = at least one piece passes (ground
            contacts beside the guide). A matched cell without metal on `layers` (NO METAL) or, with core: cell, without
            core (NO CORE) fails. Findings name the instance path and cell. Without an `active` section: info line,
            not checked; `--only` naming active (not the full run) without active.devices raises; devices: [] = none.
Every exception / allowlist entry reports how often it was used (info); entries used 0 times give a WARNING.
Containers: the checked top cell plus cells whose name matches config/checks.yaml `containers` (a regex, required:
no default) or --containers (overrides the config).
Chip-specific settings (container regex, bend minimum, exceptions, allowlists, device joins, port groups, floating
metal) live in the chip's config/checks.yaml; declared net joins in any config/*.yaml `net_joins:` list. Message
positions are image px of the chip picture (config/scale.yaml) when the chip has a scale.yaml, um only when it has
none (a scale.yaml without um_per_px / image_px raises).
Validation at startup (run(), well under 1 s; ValueError naming the file and the entry):
  layers.yaml  `layers` maps names to [L, D] ints, no two names on one (L, D), WG and NET_LABEL present, `role`
               etch | other where given;
               `connectivity` conductors a non-empty list of layer names, vias a list ([] for none) of
               [lower, via, upper] layer names with lower / upper conductors;
  checks.yaml  `containers` present (unless --containers); every entry of ports.optical_open_allow,
               ports.electrical_open_allow, ports.port_groups, metal.device_joins, metal.device_same_net,
               metal.floating_metal_allow, bends.exceptions, conn.kind_allow, etch.overlap_allow and active.devices
               has a non-empty `reason` and its required keys (regexes compile, bends exceptions name a path or a cell;
               active.devices: layers from layers.yaml and not the core, exactly one of min_overlap_um / max_gap_um,
               pieces each | any, core cell | chip, no unknown keys);
               metal.floating_metal is issue | info (info needs floating_metal_reason); etch.sliver_um > 0; --only
               names known check classes.
Info only (counted or listed, never a failure): electrical ports on non-conductor layers; port mating inside
composite device cells (non-container cells with ported children); WG continuity between the ports of devices and
3+ port cells not named in ports.port_groups (probed per port only); floating pieces under metal.floating_metal:
info; labels without a layer suffix over 2+ conductors (bound to the topmost); expected nets when the netlist lists
no `nets:`; sub-checks skipped for absent optional layers; the bend table.

CLI (repository root):
      uv run python -m pic_layouts.harness.checks --chip DIR GDS [--cell NAME]
             [--only wg,optical,metal,ports,bends,conn,nets,etch,active]
             [--containers REGEX] [--min-radius UM] [--tol 0.005] [--flat-names] [--no-joins]
      uv run python -m pic_layouts.harness.checks --selftest   (known-bad and known-good cases, own temp config)
--containers overrides config/checks.yaml `containers`; --flat-names compares bare label names (also against the
netlist `nets:`); --no-joins ignores declared net_joins. A full run on a large chip can take minutes (the 441-instance
AWG chip takes about 130-150 s), so negative tests (a copy of the GDS or config broken on purpose)
should run only the class they target: --only wg | optical | metal | ports | bends | conn | nets | etch | active.
Exit code 1 if any issue: WG overlap, cut core, optical port without WG / broken route WG / broken or joined port group, metal
short (labelled, unlabelled, across device) / split / open / floating terminal / floating piece / spacing / heater
contact / unplaced label / net missing or extra versus the netlist, unmated optical port not allowlisted, optical port
width mismatch, electrical port without metal, bend below the project minimum without an exception, tangent break or
centre-line radius below the minimum (bends.smooth), a drawn connection, via or device kind unlike the netlist
(conn), an electrical connection whose `net:` is not on its metal or is missing (nets), etch over the optical core
outside the allowlist (etch), contact / heater metal of an active device off its core (active). Warnings (polygons with holes or keyholes; join
names that match nothing, expected when checking a subsystem alone; allowlist entries used 0 times) do not fail.
"""

from __future__ import annotations

import argparse
import math
import re
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import klayout.db as kdb
import numpy as np
import yaml
from kfactory.conf import PROPID

from . import chipcfg
from .chipcfg import REPO_ROOT, active, connectivity, layer, layer_map

LABEL_LAYER_SEP = "@"  # NET_LABEL text `name@M2` binds to M2 (default: topmost conductor under the label)
ELECTRICAL_TYPES = ("electrical", "pad")
OPTICAL_TYPES = ("optical", "edge_coupler")
EPS_UM = 0.01  # inward probe offset and port-window depth


def _gf():
    import gdsfactory as gf
    from gdsfactory.generic_tech import get_generic_pdk

    get_generic_pdk().activate()
    return gf


def load(gds: str | Path, cell: str | None = None):
    """Import a GDS as a gdsfactory Component (ports and info from the GDS metadata)."""
    gf = _gf()
    return gf.import_gds(Path(gds), cellname=cell) if cell else gf.import_gds(Path(gds))


def net_label(component, name: str, xy_um: tuple[float, float], layer_name: str | None = None) -> None:
    """Name the metal net under xy_um (a GDS text on NET_LABEL) for the metal checks. layer_name (e.g. "M2") binds
    the label to that conductor instead of the topmost one under the point (label an M2 trace under an M3 field)."""
    text = name
    if layer_name is not None:
        if layer_name not in connectivity()["conductors"]:
            raise ValueError(f"net_label layer {layer_name!r} is not a conductor {connectivity()['conductors']}")
        text = f"{name}{LABEL_LAYER_SEP}{layer_name}"
    component.add_label(text, position=xy_um, layer=layer("NET_LABEL"))


def containers_regex(cfg: dict | None = None, where: str = "checks.yaml") -> str:
    """Container regex: config/checks.yaml `containers` (required, no default; the CLI --containers overrides)."""
    cfg = cfg if cfg is not None else check_config()
    v = cfg.get("containers")
    if not isinstance(v, str) or not v:
        raise ValueError(f"{where}: `containers` missing (regex on the block cell names whose children are checked "
                         f"as siblings; no default) - set it, or pass --containers")
    try:
        re.compile(v)
    except re.error as e:
        raise ValueError(f"{where}: containers {v!r} is not a valid regex ({e})") from None
    return v


def check_config(config_dir: Path | None = None) -> dict:
    p = Path(config_dir or active().config_dir) / "checks.yaml"
    if not p.exists():
        raise FileNotFoundError(f"{p} missing (bend minimum, exceptions and allowlists live there)")
    d = yaml.safe_load(p.read_text()) or {}
    if not isinstance(d, dict):
        raise ValueError(f"{p} is not a mapping")
    return d


# allowlist / exception lists in checks.yaml: every entry is a mapping with a non-empty `reason`
REASON_LISTS = (("ports", "optical_open_allow"), ("ports", "electrical_open_allow"), ("ports", "port_groups"),
                ("metal", "device_joins"), ("metal", "device_same_net"), ("metal", "floating_metal_allow"),
                ("bends", "exceptions"), ("conn", "kind_allow"), ("etch", "overlap_allow"), ("active", "devices"))
# keys allowed in the new sections and their entries (older sections keep their open schema)
SECTION_KEYS = {"conn": {"layers", "kind_allow", "kinds"}, "etch": {"sliver_um", "overlap_allow"},
                "active": {"devices"}}
ENTRY_KEYS = {"kind_allow": {"ids", "reason"}, "overlap_allow": {"cells", "reason", "layers", "max_area_um2"},
              "devices": {"cells", "layers", "min_overlap_um", "max_gap_um", "pieces", "core", "reason"}}
ACTIVE_PIECES = ("each", "any")  # active.devices pieces: every metal piece over the core, or at least one
ACTIVE_CORE = ("cell", "chip")   # active.devices core: the core drawn inside the matched cell, or any core under it
ACTIVE_SEARCH_UM = 500.0         # gaps are measured up to this distance; farther: reported as beyond it
SLIVER_MAX_UM = 0.05  # etch.sliver_um upper bound: a grid sliver, never a real overlap


def _is_num(v: object) -> bool:
    return isinstance(v, int | float) and not isinstance(v, bool)


def validate_check_config(cfg: dict, where: str = "checks.yaml", need_containers: bool = True) -> None:
    """Startup validation of the checks config (ValueError naming the file and the entry): every allowlist /
    exception entry (REASON_LISTS) carries a non-empty `reason` and its required keys; `containers` present (unless
    the caller passes its own regex); floating_metal mode and width tolerance well formed."""
    if not isinstance(cfg, dict):
        raise ValueError(f"{where}: not a mapping")
    for sec in ("ports", "metal", "bends", "conn", "etch", "active"):
        if cfg.get(sec) is not None and not isinstance(cfg[sec], dict):
            raise ValueError(f"{where}: `{sec}` is not a mapping")
    for sec, key in REASON_LISTS:
        lst = (cfg.get(sec) or {}).get(key)
        if lst is None:
            continue
        if not isinstance(lst, list):
            raise ValueError(f"{where}: {sec}.{key} is not a list")
        for k, e in enumerate(lst):
            tag = f"{where}: {sec}.{key}[{k}]"
            if not isinstance(e, dict):
                raise ValueError(f"{tag} is not a mapping: {e!r}")
            r = e.get("reason")
            if not isinstance(r, str) or not r.strip():
                raise ValueError(f"{tag} has no reason (every allowlist / exception entry needs one): {e!r}")
            need = {"optical_open_allow": ("pattern",), "electrical_open_allow": ("pattern",),
                    "device_joins": ("ports",), "device_same_net": ("ports",), "port_groups": ("cell", "groups"),
                    "floating_metal_allow": ("bbox_px",), "kind_allow": ("ids",),
                    "overlap_allow": ("cells",), "devices": ("cells", "layers")}.get(key, ())
            for f in need:
                if e.get(f) in (None, "", []):
                    raise ValueError(f"{tag} has no `{f}`: {e!r}")
            for f in ("pattern", "cell", "path", "ids", "cells"):
                if f in e and not isinstance(e[f], str):
                    raise ValueError(f"{tag}: {f} must be a regex string, got {e[f]!r}")
            if key == "device_same_net" and not isinstance(e.get("ports"), str):
                raise ValueError(f"{tag}: ports must be a regex string, got {e.get('ports')!r}")
            if key in ENTRY_KEYS and set(e) - ENTRY_KEYS[key]:
                raise ValueError(f"{tag}: unknown keys {sorted(set(e) - ENTRY_KEYS[key])} (allowed "
                                 f"{sorted(ENTRY_KEYS[key])})")
            for f in ("pattern", "cell", "path", "ports", "ids", "cells"):  # regexes (device_joins ports: a list of names)
                if isinstance(e.get(f), str):
                    try:
                        re.compile(e[f])
                    except re.error as err:
                        raise ValueError(f"{tag}: {f} {e[f]!r} is not a valid regex ({err})") from None
            if key == "exceptions" and not (e.get("path") or e.get("cell")):
                raise ValueError(f"{tag} has neither `path` nor `cell` (it would match nothing): {e!r}")
            if key == "device_joins" and not (isinstance(e["ports"], list) and len(e["ports"]) >= 2):
                raise ValueError(f"{tag}: ports must be a list of 2+ port names: {e!r}")
            if key == "floating_metal_allow" and not (isinstance(e["bbox_px"], list) and len(e["bbox_px"]) == 4
                                                      and all(_is_num(v) for v in e["bbox_px"])):
                raise ValueError(f"{tag}: bbox_px must be [x0, y0, x1, y1] image px: {e!r}")
            if key == "port_groups":
                g = e["groups"]
                if not (isinstance(g, list) and g and all(isinstance(s, list) and s and all(isinstance(n, str)
                                                                                         for n in s) for s in g)):
                    raise ValueError(f"{tag}: groups must be a list of non-empty port-name lists: {e!r}")
                if not isinstance(e.get("separate", False), bool):
                    raise ValueError(f"{tag}: separate must be true or false: {e!r}")
    mc = cfg.get("metal") or {}
    mode = mc.get("floating_metal", "issue")
    if mode not in ("issue", "info"):
        raise ValueError(f"{where}: metal.floating_metal must be `issue` or `info`, got {mode!r}")
    if mode == "info":
        r = mc.get("floating_metal_reason")
        if not isinstance(r, str) or not r.strip():
            raise ValueError(f"{where}: metal.floating_metal: info needs a metal.floating_metal_reason")
    sm = (cfg.get("bends") or {}).get("smooth")
    if sm is not None:
        if not isinstance(sm, dict) or not isinstance(sm.get("cells"), str) or not sm["cells"]:
            raise ValueError(f"{where}: bends.smooth needs a `cells` regex (cell names of the routed waveguides)")
        try:
            re.compile(sm["cells"])
        except re.error as err:
            raise ValueError(f"{where}: bends.smooth.cells {sm['cells']!r} is not a valid regex ({err})") from None
        for f in ("max_turn_deg", "window_um", "radius_tolerance"):
            v = sm.get(f)
            if v is not None and not (_is_num(v) and v >= 0 and (f == "radius_tolerance" or v > 0)):
                raise ValueError(f"{where}: bends.smooth.{f} must be a positive number, got {v!r}")
    cl = (cfg.get("conn") or {}).get("layers")
    if cl is not None and not (isinstance(cl, list) and cl and all(isinstance(n, str) for n in cl)):
        raise ValueError(f"{where}: conn.layers must be a non-empty list of layer names (optical core), got {cl!r}")
    for n in cl or []:
        if n not in layer_map():
            raise ValueError(f"{where}: conn.layers names {n!r}, not a layers.yaml layer")
    for sec, keys in SECTION_KEYS.items():
        extra = set(cfg.get(sec) or {}) - keys
        if extra:
            raise ValueError(f"{where}: {sec}: unknown keys {sorted(extra)} (allowed {sorted(keys)})")
    sv = (cfg.get("etch") or {}).get("sliver_um")
    if sv is not None and not (_is_num(sv) and 0 < sv <= SLIVER_MAX_UM):
        raise ValueError(f"{where}: etch.sliver_um must be a number in (0, {SLIVER_MAX_UM}] um (grid slivers only), "
                         f"got {sv!r}")
    for k, e in enumerate((cfg.get("etch") or {}).get("overlap_allow") or []):
        lv = e.get("layers")
        if lv is not None and not (isinstance(lv, list) and lv and all(isinstance(n, str) and n in layer_map()
                                                                        for n in lv)):
            raise ValueError(f"{where}: etch.overlap_allow[{k}].layers must be a non-empty list of layers.yaml "
                             f"names, got {lv!r}")
        ma = e.get("max_area_um2")
        if ma is not None and not (_is_num(ma) and ma > 0):
            raise ValueError(f"{where}: etch.overlap_allow[{k}].max_area_um2 must be a positive number, got {ma!r}")
    validate_active_config(cfg, where, cl or ["WG"])
    for k, r in enumerate((cfg.get("conn") or {}).get("kinds") or []):
        tag = f"{where}: conn.kinds[{k}]"
        if not isinstance(r, dict):
            raise ValueError(f"{tag} is not a mapping: {r!r}")
        if set(r) - {"symbol", "category", "groups", "free_pieces", "reason"}:
            raise ValueError(f"{tag}: unknown keys {sorted(set(r) - {'symbol', 'category', 'groups', 'free_pieces', 'reason'})}")
        if not (isinstance(r.get("reason"), str) and r["reason"].strip()):
            raise ValueError(f"{tag} has no reason: {r!r}")
        if not any(isinstance(r.get(f), str) and r[f] for f in ("symbol", "category")):
            raise ValueError(f"{tag} names neither a symbol nor a category: {r!r}")
        g = r.get("groups")
        if not (isinstance(g, list) and g and all(isinstance(x, list) and x and all(isinstance(n, str) for n in x)
                                                  for x in g)):
            raise ValueError(f"{tag}: groups must be a list of non-empty port-name lists: {r!r}")
        fp = r.get("free_pieces")
        if fp is not None and not (isinstance(fp, int) and not isinstance(fp, bool) and fp >= 0):
            raise ValueError(f"{tag}: free_pieces must be an integer >= 0: {r!r}")
    bad_core = set(cl or ["WG"]) & set(etch_layers())
    if bad_core:
        raise ValueError(f"{where}: {sorted(bad_core)} is both the optical core (conn.layers) and an etch layer "
                         "(layers.yaml role etch or a name ending in ETCH); set role: other")
    wt = (cfg.get("ports") or {}).get("width_tol_um")
    if wt is not None and not (_is_num(wt) and wt >= 0):
        raise ValueError(f"{where}: ports.width_tol_um must be a number >= 0, got {wt!r}")
    if need_containers:
        containers_regex(cfg, where)


def validate_active_config(cfg: dict[str, Any], where: str, core: Sequence[str]) -> None:
    """active.devices entries (the generic reason / regex / key checks ran in validate_check_config): `layers` a
    non-empty list of layers.yaml names other than the core, exactly one of min_overlap_um (> 0) or max_gap_um (>= 0),
    pieces each | any, core cell | chip."""
    ac = cfg.get("active")
    if ac is None:
        return
    devs = ac.get("devices")
    if not isinstance(devs, list):
        raise ValueError(f"{where}: active.devices must be a list ([] for a chip without active devices), got {devs!r}")
    for k, e in enumerate(devs):
        tag = f"{where}: active.devices[{k}]"
        lv = e.get("layers")
        if not (isinstance(lv, list) and lv and all(isinstance(n, str) and n in layer_map() for n in lv)):
            raise ValueError(f"{tag}: layers must be a non-empty list of layers.yaml names (contact / heater metal), "
                             f"got {lv!r}")
        if set(lv) & set(core):
            raise ValueError(f"{tag}: layers {sorted(set(lv) & set(core))} is the optical core (conn.layers)")
        has_ov, has_gap = "min_overlap_um" in e, "max_gap_um" in e
        if has_ov == has_gap:
            raise ValueError(f"{tag}: give exactly one of min_overlap_um (metal over the core) or max_gap_um (metal "
                             f"beside the core): {e!r}")
        v = e["min_overlap_um"] if has_ov else e["max_gap_um"]
        if not (_is_num(v) and (v > 0 if has_ov else v >= 0)):
            raise ValueError(f"{tag}: {'min_overlap_um must be > 0' if has_ov else 'max_gap_um must be >= 0'} um, "
                             f"got {v!r}")
        if e.get("pieces", "each") not in ACTIVE_PIECES:
            raise ValueError(f"{tag}: pieces must be one of {list(ACTIVE_PIECES)}, got {e.get('pieces')!r}")
        if e.get("core", "cell") not in ACTIVE_CORE:
            raise ValueError(f"{tag}: core must be one of {list(ACTIVE_CORE)}, got {e.get('core')!r}")


def validate_layers(cc: chipcfg.ChipConfig | None = None) -> None:
    """Startup validation of config/layers.yaml (ValueError naming the file and the entry): `layers` maps names to
    {layer: [L, D]} (non-negative ints), no two names on one (L, D), WG and NET_LABEL present; `connectivity` has a
    non-empty `conductors` list of layer names and a `vias` list ([] for none) of [lower, via, upper] layer names
    with lower and upper conductors."""
    cc = cc or active()
    f = cc.config_dir / "layers.yaml"
    d = cc.load("layers.yaml")
    lay = d.get("layers")
    if not isinstance(lay, dict) or not lay:
        raise ValueError(f"{f}: `layers` must be a mapping NAME: {{layer: [L, D]}}")
    seen: dict[tuple[int, int], str] = {}
    for name, v in lay.items():
        ld = v.get("layer") if isinstance(v, dict) else None
        if not (isinstance(ld, list | tuple) and len(ld) == 2
                and all(isinstance(i, int) and not isinstance(i, bool) and i >= 0 for i in ld)):
            raise ValueError(f"{f}: layers.{name}: layer must be [L, D] (two non-negative integers), got {ld!r}")
        role = v.get("role")
        if role is not None and role not in LAYER_ROLES:
            raise ValueError(f"{f}: layers.{name}: role must be one of {list(LAYER_ROLES)}, got {role!r}")
        oc = v.get("over_core")
        if oc is not None and not (isinstance(oc, str) and oc.strip()):
            raise ValueError(f"{f}: layers.{name}: over_core must be a reason (text), got {oc!r}")
        if oc is not None and role == "etch":
            raise ValueError(f"{f}: layers.{name}: an etch layer over the core is allowlisted in checks.yaml "
                             "etch.overlap_allow, not by over_core")
        key = (ld[0], ld[1])
        if key in seen:
            raise ValueError(f"{f}: layers.{seen[key]} and layers.{name} share {list(key)} (one name per GDS layer)")
        seen[key] = name
    for req in ("WG", "NET_LABEL"):
        if req not in lay:
            raise ValueError(f"{f}: layers.{req} missing (required by checks.py)")
    conn = d.get("connectivity")
    if not isinstance(conn, dict):
        raise ValueError(f"{f}: `connectivity` {{conductors, vias}} missing")
    cond = conn.get("conductors")
    if not isinstance(cond, list) or not cond:
        raise ValueError(f"{f}: connectivity.conductors must be a non-empty list of layer names (top metal first)")
    for k, c in enumerate(cond):
        if c not in lay:
            raise ValueError(f"{f}: connectivity.conductors[{k}] {c!r} is not a layer in `layers`")
    if len(set(cond)) != len(cond):
        raise ValueError(f"{f}: connectivity.conductors lists a layer twice: {cond}")
    vias = conn.get("vias")
    if not isinstance(vias, list):
        raise ValueError(f"{f}: connectivity.vias must be a list ([] for none) of [lower, via, upper]")
    for k, v in enumerate(vias):
        if not (isinstance(v, list | tuple) and len(v) == 3 and all(isinstance(s, str) for s in v)):
            raise ValueError(f"{f}: connectivity.vias[{k}] must be [lower, via, upper] layer names, got {v!r}")
        for s in v:
            if s not in lay:
                raise ValueError(f"{f}: connectivity.vias[{k}] {list(v)}: {s!r} is not a layer in `layers`")
        for s in (v[0], v[2]):
            if s not in cond:
                raise ValueError(f"{f}: connectivity.vias[{k}] {list(v)}: {s!r} is not a conductor")


def has_layer(name: str) -> bool:
    """True if config/layers.yaml names this layer (HEATER, M1-M3, VIA1, VIA2, PADOPEN are optional)."""
    return name in active().layers


def project_min_radius_um(cfg: dict | None = None, config_dir: Path | None = None) -> float:
    """Project minimum bend radius (um): checks.yaml bends.min_radius_um, or the config entry named in
    bends.min_radius_from {file, key: [path], unit: um | px} (px converted with scale.yaml um_per_px)."""
    config_dir = Path(config_dir or active().config_dir)
    bc = (cfg or check_config(config_dir))["bends"]
    if "min_radius_um" in bc:
        v0 = bc["min_radius_um"]
        if isinstance(v0, bool) or not isinstance(v0, int | float) or v0 <= 0:
            raise ValueError(f"bends.min_radius_um: not a positive number ({v0!r})")
        return float(v0)
    src = bc["min_radius_from"]
    v: object = yaml.safe_load((config_dir / src["file"]).read_text())
    for k in src["key"]:
        v = v[k]  # type: ignore[index]
    if not isinstance(v, int | float) or v <= 0:
        raise ValueError(f"bend minimum {src}: not a positive number ({v!r})")
    return float(active().frame.len_px_to_um(v)) if src.get("unit", "um") == "px" else float(v)


def _px(x: float, y: float) -> str:
    """Position for messages: image px when the chip has a scale (config/scale.yaml), um only when there is no
    scale.yaml at all; a scale.yaml without um_per_px / image_px raises (no silent fallback)."""
    cc = active()
    if not (cc.config_dir / "scale.yaml").exists():
        return f"um({x:.1f},{y:.1f})"
    a, b = cc.frame.um_to_px(x, y)
    return f"px({a:.0f},{b:.0f})"


def _dtrans(t: kdb.ICplxTrans, dbu: float) -> kdb.DCplxTrans:
    return kdb.DCplxTrans(t.mag, t.angle, t.is_mirror(), t.disp.x * dbu, t.disp.y * dbu)


def _walk(top, want) -> list[tuple[kdb.Cell, kdb.ICplxTrans, tuple[str, ...]]]:
    """Every placement (cell, trans in the top frame, instance path) of the cells whose subtree satisfies want(ci).
    Path element = instance name where set, else `<cell>#<k>` (k-th unnamed instance of that cell in its parent, in
    klayout instance order), `[j]` appended per array element."""
    ly = top.kcl.layout
    has: dict[int, bool] = {}

    def holds(ci: int) -> bool:
        if ci not in has:
            has[ci] = bool(want(ci)) or any(holds(k) for k in ly.cell(ci).each_child_cell())
        return has[ci]

    out: list[tuple[kdb.Cell, kdb.ICplxTrans, tuple[str, ...]]] = []

    def walk(c: kdb.Cell, t: kdb.ICplxTrans, path: tuple[str, ...]) -> None:
        out.append((c, t, path))
        seen: dict[int, int] = {}
        for inst in c.each_inst():
            ci = inst.cell_index
            nm = inst.property(PROPID.NAME)
            if nm is None:
                k = seen[ci] = seen.get(ci, -1) + 1
            if not holds(ci):
                continue
            base = str(nm) if nm is not None else f"{inst.cell.name}#{k}"
            ts = list(inst.cell_inst.each_cplx_trans())
            for j, tt in enumerate(ts):
                walk(inst.cell, t * tt, (*path, base + (f"[{j}]" if len(ts) > 1 else "")))

    if holds(top.kdb_cell.cell_index()):
        walk(top.kdb_cell, kdb.ICplxTrans(), ())
    return out


def _containers(top, regex: str | None) -> list[tuple[object, list[kdb.DCplxTrans]]]:
    """Container cells (top first) with their placements in the top frame."""
    rx = re.compile(regex or containers_regex())
    found: dict[str, tuple[object, list[kdb.DCplxTrans]]] = {top.name: (top, [kdb.DCplxTrans()])}

    def walk(c, t: kdb.DCplxTrans, depth: int) -> None:
        if depth > 8:
            return
        for inst in c.insts:
            ch = inst.cell
            if not ch.insts and not rx.search(ch.name):
                continue
            tt = t * inst.dcplx_trans
            if rx.search(ch.name):
                found.setdefault(ch.name, (ch, []))[1].append(tt)
            walk(ch, tt, depth + 1)

    walk(top, kdb.DCplxTrans(), 0)
    return list(found.values())


# --- (a) waveguide overlaps ---------------------------------------------------------------------------------
def wg_overlaps(top, containers: str | None = None, layers=("WG",), tol_um: float = 0.005) -> list[str]:
    ly = top.kcl.layout
    lis = [li for li in (ly.find_layer(*layer(n)) for n in layers) if li is not None]
    tol = max(1, round(tol_um / ly.dbu))
    cell_reg: dict[int, kdb.Region] = {}

    def creg(ci: int) -> kdb.Region:
        if ci not in cell_reg:
            r = kdb.Region()
            for li in lis:
                r += kdb.Region(ly.cell(ci).begin_shapes_rec(li))
            cell_reg[ci] = r.merged()
        return cell_reg[ci]

    issues: list[str] = []
    for cont, placements in _containers(top, containers):
        groups: list[tuple[str, kdb.Region]] = []
        own = kdb.Region()
        for li in lis:
            own += kdb.Region(cont.kdb_cell.shapes(li))
        if not own.is_empty():
            groups.append(("<own shapes>", own.merged()))
        for inst in cont.insts:
            base = creg(inst.cell.cell_index())
            if base.is_empty():
                continue
            ts = list(inst.cell_inst.each_cplx_trans())
            for k, t in enumerate(ts):
                groups.append((inst.name + (f"[{k}]" if len(ts) > 1 else ""), base.transformed(t)))
        if len(groups) < 2:
            continue
        bb = np.array([[g.bbox().left, g.bbox().bottom, g.bbox().right, g.bbox().top] for _, g in groups])
        cand = ((bb[:, None, 0] < bb[None, :, 2]) & (bb[None, :, 0] < bb[:, None, 2])
                & (bb[:, None, 1] < bb[None, :, 3]) & (bb[None, :, 1] < bb[:, None, 3]))
        for i, j in zip(*np.nonzero(np.triu(cand, 1)), strict=True):
            ov = groups[i][1] & groups[j][1]
            if ov.is_empty() or ov.sized(-tol).is_empty():
                continue
            for poly in ov.merged().each():
                if kdb.Region(poly).sized(-tol).is_empty():
                    continue
                c = poly.bbox().to_dtype(ly.dbu).center()
                where = ", ".join(_px((t * c).x, (t * c).y) for t in placements[:3])
                issues.append(f"WG overlap in {cont.name}: {groups[i][0]} x {groups[j][0]} "
                              f"area {poly.area() * ly.dbu ** 2:.3f} um2 at {where}")
    return issues


CORE_CUT_UM = 0.010        # core pieces this close that do not touch are a cut guide; design gaps are far wider
CORE_CUT_WINDOW_UM = 2.0   # ... unless they are joined within this distance of the gap (a rounding notch at a seam)


def core_cuts(top: Any, core: Sequence[str] = ("WG",)) -> list[str]:
    """Cut guides: pieces of the merged optical core (all `core` layers, the whole checked top) that face each other
    across a gap of at most CORE_CUT_UM. Pieces are judged within CORE_CUT_WINDOW_UM of the gap, so a cut arm of a loop
    (one merged piece through the other arm) is found too, and a notch between two faces that touch is not. Merging
    only those windows also keeps large chips fast: the drawn polygons are searched unmerged for candidates first."""
    ly = top.kcl.layout
    reg = kdb.Region()
    for li in (ly.find_layer(*layer(n)) for n in core):
        if li is not None:
            reg += kdb.Region(top.kdb_cell.begin_shapes_rec(li))
    reg.merged_semantics = False
    lim = CORE_CUT_UM / ly.dbu
    d = math.floor(lim + 1e-6) + 1  # KLayout reports distances below d
    r = kdb.Region
    cand = reg.isolated_check(d, False, kdb.Metrics.Euclidian, None, None, None, False, r.NoOppositeFilter,
                              r.NoRectFilter, False, r.IgnoreProperties, r.NeverIncludeZeroDistance)
    if cand.is_empty():
        return []
    near = (reg & cand.extents(round(CORE_CUT_WINDOW_UM / ly.dbu)).merged()).merged()
    hits = [(g, e.bbox()) for e in near.isolated_check(d, False, kdb.Metrics.Euclidian, None, None, None, False).each()
            if (g := _edge_gap(e.first, e.second)) <= lim + 1e-6]
    issues = []
    m = 10 * d  # edge pairs of one gap (curved or stepped faces) make one finding
    for spot in kdb.Region([b.enlarged(m, m) for _, b in hits]).merged().each():
        box = spot.bbox()
        c = box.to_dtype(ly.dbu).center()
        gap = min(g for g, b in hits if b.inside(box)) * ly.dbu
        issues.append(f"WG core cut: two pieces face each other across a gap {gap * 1e3:.1f} nm at {_px(c.x, c.y)} "
                      f"(um {c.x:.3f}, {c.y:.3f}); join them (gaps up to {CORE_CUT_UM * 1e3:g} nm are no design gap)")
    return issues


# --- (h) etch over the optical core; polygons with holes -----------------------------------------------------
ETCH_NAME = re.compile(r"(^|_)ETCH$")  # ETCH, SHALLOW_ETCH, FULL_ETCH... are etch layers unless `role` says otherwise
LAYER_ROLES = ("etch", "other")


def etch_layers(cc: chipcfg.ChipConfig | None = None) -> list[str]:
    """Etch layers of config/layers.yaml: `role: etch`, or no `role` and a name ending in ETCH."""
    lay = (cc or active()).load("layers.yaml")["layers"]
    return [n for n, v in lay.items() if v.get("role", "etch" if ETCH_NAME.search(n) else "other") == "etch"]


def etch_report(top, cfg: dict | None = None) -> tuple[list[str], list[str]]:
    """Layers drawn over the optical core (conn.layers, default WG); a renderer that paints layers in (layer, datatype)
    order hides the core under them. Etch layers (etch_layers()): every overlap fails unless drawn inside a cell of
    etch.overlap_allow [{cells, reason, layers, max_area_um2}] (grating teeth; layers: only those etch layers;
    max_area_um2: the overlap of one placement may not exceed it); overlaps between such a cell and its surroundings
    fail. Other layers (metal, marks, markers): an overlap fails unless the layer carries an `over_core:` reason in
    layers.yaml. Pieces thinner than etch.sliver_um (grid rounding at diagonal edges) are counted, not reported."""
    cfg = cfg if cfg is not None else check_config()
    ly = top.kcl.layout
    ec = cfg.get("etch") or {}
    core_names = list((cfg.get("conn") or {}).get("layers") or ["WG"])
    sl = max(1, round(float(ec.get("sliver_um", 0.01)) / ly.dbu / 2))
    lay_cfg = active().load("layers.yaml")["layers"]

    def lis(names) -> list[int]:
        return [li for li in (ly.find_layer(*layer(n)) for n in names) if li is not None]

    flat_cache: dict[tuple[int, tuple[int, ...]], kdb.Region] = {}

    def flat(ci: int, lv: list[int]) -> kdb.Region:
        k = (ci, tuple(lv))
        if k not in flat_cache:
            r = kdb.Region()
            for li in lv:
                r += kdb.Region(ly.cell(ci).begin_shapes_rec(li))
            flat_cache[k] = r.merged()
        return flat_cache[k]

    allow = [(re.compile(e["cells"]), e) for e in ec.get("overlap_allow") or []]
    used = [0] * len(allow)
    area_ok = [0.0] * len(allow)
    etch = etch_layers()
    issues: list[str] = []
    info = [f"etch layers {etch or 'none'} against core {core_names}"]
    dss = kdb.DeepShapeStore()  # chip-level booleans in hierarchical mode (seconds on a 2000-cell array, not tens)

    def deep(lv: list[int]) -> kdb.Region:
        r = kdb.Region()
        for li in lv:
            r += kdb.Region(top.kdb_cell.begin_shapes_rec(li), dss)
        return r

    core_li = lis(core_names)
    core = deep(core_li) if core_li else kdb.Region()
    core_flat: list[kdb.Region] = []
    um2 = ly.dbu ** 2
    for name, v in lay_cfg.items():
        if name in core_names or core.is_empty():
            continue
        eli = lis([name])
        if not eli:
            continue
        reason = v.get("over_core")
        if name not in etch and isinstance(reason, str) and reason.strip():
            info.append(f"{name} (role {v.get('role', 'unset')}) over the core by design, not measured: "
                        f"{reason.strip()[:100]}")
            continue
        lay_d = deep(eli)
        if lay_d.is_empty():
            continue
        cb, lb = core.bbox(), lay_d.bbox()
        nh = lay_d.hier_count()
        if nh > 2000 or nh <= 20 and lb.overlaps(cb) and (lb & cb).area() > 0.25 * cb.area():
            # many distinct small shapes (fill) or a die-sized shape: flat, raw semantics (no merge of a large core)
            if not core_flat:
                cf = kdb.Region()
                for li in core_li:
                    cf += kdb.Region(top.kdb_cell.begin_shapes_rec(li))
                cf.merged_semantics = False
                core_flat.append(cf)
            lay_flat = kdb.Region()
            for li in eli:
                lay_flat += kdb.Region(top.kdb_cell.begin_shapes_rec(li))
            lay_flat.merged_semantics = False
            ov = (lay_flat & core_flat[0]).merged()
        else:  # hierarchical: fast for reused or local shapes on a large core
            dov = lay_d & core
            dov.flatten()
            ov = kdb.Region()
            for poly in dov.each():
                ov.insert(poly)
            ov = ov.merged()
        if ov.is_empty():
            continue
        ok = kdb.Region()
        if name in etch:
            for k, (rx, e) in enumerate(allow):
                if e.get("layers") and name not in e["layers"]:
                    continue
                for c, t, _p in _walk(top, lambda ci, rx=rx: bool(rx.search(ly.cell(ci).name))):
                    if rx.search(c.name):
                        loc = flat(c.cell_index(), eli) & flat(c.cell_index(), core_li)
                        if loc.is_empty():
                            continue
                        a = loc.area() * um2
                        if e.get("max_area_um2") is not None and a > float(e["max_area_um2"]):
                            cen = loc.transformed(t).bbox().to_dtype(ly.dbu).center()
                            issues.append(f"etch OVERLAP {name} on {'+'.join(core_names)} inside {c.name}: {a:.3f} um2, "
                                          f"above etch.overlap_allow[{k}] max_area_um2 {e['max_area_um2']}, at "
                                          f"{_px(cen.x, cen.y)}")
                            ok += loc.transformed(t)  # reported once, here
                            used[k] += 1
                            continue
                        ok += loc.transformed(t)
                        used[k] += 1
                        area_ok[k] += a
        rest = (ov - ok.sized(sl)).merged() if not ok.is_empty() else ov  # sized: rounding seams at the allowed cells
        thick = rest.sized(-sl)
        real, sliv = rest.interacting(thick), rest.not_interacting(thick)
        if not sliv.is_empty():
            info.append(f"{name} on core: {sliv.count()} grid slivers thinner than {2 * sl * ly.dbu:.3f} um "
                        f"({sliv.area() * um2:.3f} um2) ignored")
        if real.is_empty():
            continue
        pieces = sorted(real.each(), key=lambda p: -p.area())
        role = v.get("role", "etch" if name in etch else "unset")
        if name not in etch:
            if True:
                c0 = pieces[0].bbox().to_dtype(ly.dbu).center()
                issues.append(f"etch COVER: layer {name} (role {role}) is drawn over the optical core: "
                              f"{real.area() * um2:.3f} um2 in {len(pieces)} pieces, largest at {_px(c0.x, c0.y)}; "
                              "give it role etch (and an etch.overlap_allow entry) or an `over_core:` reason in "
                              "layers.yaml")
            continue
        for p in pieces[:8]:
            c = p.bbox().to_dtype(ly.dbu).center()
            issues.append(f"etch OVERLAP {name} on {'+'.join(core_names)}: {p.area() * um2:.3f} um2 at "
                          f"{_px(c.x, c.y)}")
        if len(pieces) > 8:
            issues.append(f"etch OVERLAP {name}: {len(pieces) - 8} more pieces ({len(pieces)} in all, "
                          f"{real.area() * um2:.3f} um2)")
    for k, (_rx, e) in enumerate(allow):
        info.append(f"exception etch.overlap_allow {e['cells']!r}: used {used[k]}x, {area_ok[k]:.3f} um2 exempt")
        if not used[k]:
            info.append(f"WARNING exception etch.overlap_allow {e['cells']!r} matched nothing (stale entry?)")
    return issues, info


def polygon_holes(top, core: Sequence[str] = ("WG",)) -> tuple[list[str], list[str]]:
    """Polygons with holes or keyhole cut lines (a hull visiting one point twice), per cell definition: issues on the
    optical core layers, WARNING lines on the others. gdsjam's triangulator fills some keyholes solid (a ring drawn as
    one keyholed polygon becomes a disc); draw such a shape as two or more polygons without holes."""
    ly = top.kcl.layout
    found: dict[tuple[str, int], list[str]] = {}
    for ci in (top.kdb_cell.cell_index(), *top.kdb_cell.called_cells()):
        c = ly.cell(ci)
        for li in ly.layer_indexes():
            for s in c.shapes(li).each(kdb.Shapes.SPolygons):
                p = s.polygon
                if p.holes():
                    kind = "holes"
                else:
                    pts = [(q.x, q.y) for q in p.each_point_hull()]
                    if len(set(pts)) == len(pts):
                        continue
                    kind = "keyhole cut lines"
                found.setdefault((kind, li), []).append(c.name)
    core_ld = {tuple(layer(n)) for n in core}
    issues, warns = [], []
    for (kind, li), cells in sorted(found.items(), key=lambda t: (t[0][0], ly.get_info(t[0][1]).to_s())):
        inf = ly.get_info(li)
        nm = chipcfg.active().layer_name((inf.layer, inf.datatype)) or "unnamed"
        names = sorted(set(cells))
        txt = (f"{len(cells)} polygon(s) with {kind} on {nm} {inf.layer}/{inf.datatype} in "
               f"{', '.join(names[:3])}{' ...' if len(names) > 3 else ''} (gdsjam may fill a keyhole solid)")
        if (inf.layer, inf.datatype) in core_ld:
            issues.append(f"etch KEYHOLE on the optical core: {txt}; draw it as polygons without holes")
        else:
            warns.append(f"WARNING {txt}")
    return issues, warns



# --- (i) active devices: contact / heater metal over the waveguide core ----------------------------------------
def _pt_seg(px: int, py: int, a: kdb.Edge) -> float:
    """Distance (dbu) from a point to a segment; a degenerate (point) segment is a point."""
    vx, vy = a.p2.x - a.p1.x, a.p2.y - a.p1.y
    ll = vx * vx + vy * vy
    t = 0.0 if ll == 0 else min(1.0, max(0.0, ((px - a.p1.x) * vx + (py - a.p1.y) * vy) / ll))
    return math.hypot(a.p1.x + t * vx - px, a.p1.y + t * vy - py)


def _edge_gap(a: kdb.Edge, b: kdb.Edge) -> float:
    """Distance (dbu) between two segments that do not cross (pieces checked here do not overlap the core).
    Computed here: separation_check returns degenerate (point) edges on curved polygons, and KLayout 0.30.5 reads 0
    for EdgePair.distance() and Edge.euclidian_distance() of a point edge."""
    return min(_pt_seg(a.p1.x, a.p1.y, b), _pt_seg(a.p2.x, a.p2.y, b), _pt_seg(b.p1.x, b.p1.y, a),
               _pt_seg(b.p2.x, b.p2.y, a))


def _gap_um(piece: kdb.Region, core: kdb.Region, dbu: float, search_um: float = ACTIVE_SEARCH_UM) -> float | None:
    """Euclidean distance (um) from a metal piece to the nearest core shape; 0 when they overlap or touch; None when
    no core lies within search_um."""
    if not (piece & core).is_empty():
        return 0.0
    um = 0.5
    while True:  # growing search radius: one separation check over a large radius costs seconds on curved cores
        um = min(um, search_um)
        d = max(1, round(um / dbu))
        near = core & kdb.Region(piece.bbox().enlarged(d, d))
        if not near.is_empty():
            ep = piece.separation_check(near, d, False, kdb.Metrics.Euclidian, None, None, None, False)
            ds = [_edge_gap(e.first, e.second) for e in ep.each()]
            if ds:
                return min(ds) * dbu
        if um >= search_um:
            return None
        um *= 4


def _overlap_width_um(ov: kdb.Region, dbu: float, hi_um: float) -> float:
    """Widest strip (um, to 1 dbu) that fits inside the overlap region: the largest erosion h that leaves something,
    width 2 (h + 1) dbu."""
    lo, hi = -1, max(1, round(hi_um / dbu / 2))  # ov.sized(-lo) non-empty (lo -1: nothing tested), sized(-hi) empty
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ov.sized(-max(0, mid)).is_empty():
            hi = mid
        else:
            lo = mid
    return 2 * (lo + 1) * dbu


def active_report(top: Any, cfg: dict[str, Any] | None = None, max_lines: int = 40) -> tuple[list[str], list[str]]:
    """Contact / heater metal of active devices over their waveguide core (checks.yaml active.devices [{cells,
    layers, min_overlap_um | max_gap_um, pieces, core, reason}]). For every placement of a cell whose name matches
    `cells`, the shapes on `layers` (cell subtree, merged into connected pieces) are measured against the core
    (conn.layers, default WG): with min_overlap_um each piece must overlap the core by a strip at least that wide
    (OFF-CORE: no overlap, the gap in um; THIN: overlap narrower); with max_gap_um each piece must lie within that
    distance of the core (beside-the-guide electrodes, e.g. thin-film lithium niobate); pieces: any = at least one
    piece passes (contacts beside the guide, e.g. ground lines). core: cell = the core drawn inside the matched cell
    (default), chip = any core of the checked top under the placement (heater cells drawn over a separate route).
    A matched cell without metal on `layers` (NO METAL) or, with core: cell, without core (NO CORE) fails."""
    cfg = cfg if cfg is not None else check_config()
    ly = top.kcl.layout
    dbu = ly.dbu
    core_names = list((cfg.get("conn") or {}).get("layers") or ["WG"])
    devs = (cfg.get("active") or {}).get("devices")
    if devs is None:
        return [], ["active: no active.devices in checks.yaml, not checked"]
    if not devs:
        return [], ["active: active.devices is empty (no active devices declared), nothing checked"]

    def lis(names: Sequence[str]) -> list[int]:
        return [li for li in (ly.find_layer(*layer(n)) for n in names) if li is not None]

    core_li = lis(core_names)
    flat_cache: dict[tuple[int, tuple[int, ...]], kdb.Region] = {}

    def flat(ci: int, lv: list[int]) -> kdb.Region:
        k = (ci, tuple(lv))
        if k not in flat_cache:
            r = kdb.Region()
            for li in lv:
                r += kdb.Region(ly.cell(ci).begin_shapes_rec(li))
            flat_cache[k] = r.merged()
        return flat_cache[k]

    def chip_core(box: kdb.Box) -> kdb.Region:
        r = kdb.Region()
        for li in core_li:
            r += kdb.Region(top.kdb_cell.begin_shapes_rec_touching(li, box))
        return r.merged()

    def judge(piece: kdb.Region, core: kdb.Region, e: dict[str, Any]) -> tuple[bool, str, float]:
        """(ok, finding text, gap um for ranking) of one metal piece against the core, both in one frame."""
        g = _gap_um(piece, core, dbu)
        gtxt = f"more than {ACTIVE_SEARCH_UM:g} um" if g is None else f"{g:.2f} um"
        rank = math.inf if g is None else g
        if "max_gap_um" in e:
            ok = g is not None and g <= float(e["max_gap_um"]) + dbu
            return ok, f"FAR: gap {gtxt} to the core (rule: within max_gap_um {e['max_gap_um']})", rank
        mo = float(e["min_overlap_um"])
        if g is None or g > 0:
            return False, f"OFF-CORE: gap {gtxt} to the core (rule: overlap at least {mo:g} um wide)", rank
        ov = piece & core
        if not ov.sized(-max(0, round(mo / dbu / 2) - 1)).is_empty():
            return True, "", 0.0
        w = _overlap_width_um(ov, dbu, mo)
        return False, (f"THIN: overlaps the core by a strip at most {w:.3f} um wide, {ov.area() * dbu * dbu:.2f} um2 "
                       f"(rule: at least {mo:g} um)"), 0.0

    issues: list[str] = []
    info = [f"active: {len(devs)} device entries against core {core_names}"]
    for k, e in enumerate(devs):
        rx = re.compile(e["cells"])
        lv = lis(e["layers"])
        mode_core, mode_pieces = e.get("core", "cell"), e.get("pieces", "each")
        where = f"active.devices[{k}] {e['cells']!r}"
        placements = [(c, t, p) for c, t, p in _walk(top, lambda ci, rx=rx: bool(rx.search(ly.cell(ci).name)))
                      if rx.search(c.name)]
        cells_hit = sorted({c.name for c, _t, _p in placements})
        mine: list[str] = []
        n_pieces = 0
        local: dict[int, list[tuple[bool, str, float, kdb.Box]] | str] = {}
        for c, t, path in placements:
            ci = c.cell_index()
            pstr = "/".join(path) or top.name
            metal = flat(ci, lv) if lv else kdb.Region()
            if metal.is_empty():
                mine.append(f"active NO METAL {pstr} (cell {c.name}): no shapes on {e['layers']} ({where})")
                continue
            if mode_core == "cell":
                if ci not in local:
                    core = flat(ci, core_li) if core_li else kdb.Region()
                    if core.is_empty():
                        local[ci] = f"no core {core_names} drawn inside the cell (core: chip measures the chip's core)"
                    else:
                        local[ci] = [(*judge(kdb.Region(poly), core, e), poly.bbox()) for poly in metal.each()]
                res = local[ci]
                if isinstance(res, str):
                    mine.append(f"active NO CORE {pstr} (cell {c.name}): {res} ({where})")
                    continue
                res = [(ok, txt, g, b.transformed(t)) for ok, txt, g, b in res]
            else:
                mt = metal.transformed(t)
                d = round(ACTIVE_SEARCH_UM / dbu)
                core = chip_core(mt.bbox().enlarged(d, d))
                res = [(*judge(kdb.Region(poly), core, e), poly.bbox()) for poly in mt.each()]
            n_pieces += len(res)
            bad = [r for r in res if not r[0]]
            if mode_pieces == "any" and len(bad) < len(res):
                continue
            if mode_pieces == "any":
                bad = sorted(bad, key=lambda r: r[2])[:1]
                lead = f"none of {len(res)} {'+'.join(e['layers'])} pieces passes; closest"
            else:
                lead = f"{'+'.join(e['layers'])} piece"
            for _ok, txt, _g, b in bad[:4]:
                cen = b.to_dtype(dbu).center()
                mine.append(f"active {txt.split(':')[0]} {pstr} (cell {c.name}): {lead} at {_px(cen.x, cen.y)} "
                            f"{txt.split(': ', 1)[1]} ({where})")
            if len(bad) > 4:
                mine.append(f"active {pstr} (cell {c.name}): {len(bad) - 4} more failing pieces ({where})")
        if len(mine) > max_lines:
            mine = [*mine[:max_lines], f"active: {len(mine) - max_lines} more findings for {where}"]
        issues += mine
        info.append(f"entry {where}: used {len(placements)}x ({len(placements)} instances of {len(cells_hit)} cells"
                    f"{': ' + ', '.join(cells_hit[:4]) + (' ...' if len(cells_hit) > 4 else '') if cells_hit else ''})"
                    f", {n_pieces} metal pieces checked, {len(mine)} findings")
        if not placements:
            info.append(f"WARNING entry {where} matched no cell (stale entry?)")
    return issues, info


# --- shared extraction: labels, terminals, conductor islands --------------------------------------------------
def _labels_at(top, flat_names: bool = False):
    """NET_LABEL texts as (qualified name, position um in the top frame, bound conductor or None = topmost, instance
    path of the cell holding the label) and the placements {path: (cell, trans)} of the label-holding cells and their
    ancestors."""
    ly = top.kcl.layout
    lli = ly.find_layer(*layer("NET_LABEL"))
    if lli is None:
        return [], {}
    conductors = connectivity()["conductors"]
    out: list[tuple[str, kdb.DPoint, str | None, tuple[str, ...]]] = []
    placements: dict[tuple[str, ...], tuple[kdb.Cell, kdb.ICplxTrans]] = {}
    for c, t, path in _walk(top, lambda ci: not ly.cell(ci).shapes(lli).is_empty()):
        placements[path] = (c, t)
        for sh in c.shapes(lli).each():
            if not sh.is_text():
                continue
            s, lay = sh.text.string, None
            head, sep, tail = s.rpartition(LABEL_LAYER_SEP)
            if sep and tail in conductors:
                s, lay = head, tail
            p = t * sh.text.trans.disp.to_p()
            out.append((s if flat_names else "/".join((*path, s)), kdb.DPoint(p.x * ly.dbu, p.y * ly.dbu), lay, path))
    return out, placements


def _labels(top, flat_names: bool = False) -> list[tuple[str, kdb.DPoint, str | None]]:
    """NET_LABEL texts as (qualified name, position um in the top frame, bound conductor or None = topmost)."""
    return [(n, p, lay) for n, p, lay, _ in _labels_at(top, flat_names)[0]]


def _net_labels(top, flat_names: bool = False) -> list[tuple[str, kdb.DPoint]]:
    """NET_LABEL texts as (qualified name, position um) (layer suffix stripped); see _labels."""
    return [(n, p) for n, p, _ in _labels(top, flat_names)]


def net_joins(config_dir: Path | None = None) -> tuple[list[tuple[str, str, str]], list[str]]:
    """Declared net joins from every top-level `net_joins:` list in config/*.yaml: ([(a, b, source)], warnings)."""
    joins: list[tuple[str, str, str]] = []
    warns: list[str] = []
    for f in sorted(Path(config_dir or active().config_dir).glob("*.yaml")):
        try:
            d = yaml.safe_load(f.read_text())
        except yaml.YAMLError as e:
            warns.append(f"net_joins: {f.name} not readable ({type(e).__name__}), skipped")
            continue
        if not isinstance(d, dict) or d.get("net_joins") is None:
            continue
        lst = d["net_joins"]
        for k, e in enumerate(lst if isinstance(lst, list) else [lst]):
            if isinstance(e, list | tuple) and len(e) in (2, 3) and all(isinstance(x, str) for x in e[:2]):
                joins.append((e[0], e[1], f"{f.name}[{k}]"))
            else:
                warns.append(f"net_joins: malformed entry {f.name}[{k}]: {e!r}")
    return joins, warns


def expected_nets(flat_names: bool = False, top_name: str | None = None) -> tuple[set[str] | None, str]:
    """Net names the chip's netlist promises: (names or None = not checked, note). Source: config/lvs.yaml
    `registry: {source: netlist, path}` -> the netlist's top-level `nets:` list (entries a string or {name, source}).
    Not checked (None) without lvs.yaml, with another registry source, without a `nets:` key, or when lvs.yaml
    `top_cell` names a different cell than the checked top. flat_names: the bare last path element of each name."""
    cc = active()
    f = cc.config_dir / "lvs.yaml"
    lv = cc.load("lvs.yaml", required=False)
    if not lv:
        return None, "expected nets: no config/lvs.yaml, not checked"
    reg = lv.get("registry") or {}
    if not isinstance(reg, dict) or reg.get("source") != "netlist":
        src = reg.get("source") if isinstance(reg, dict) else reg
        return None, f"expected nets: lvs.yaml registry source {src!r} is not a netlist, not checked"
    if not reg.get("path"):
        raise ValueError(f"{f}: registry.path missing (source netlist)")
    p = cc.resolve(reg["path"])
    d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    if not isinstance(d, dict):
        raise ValueError(f"{p} is not a mapping")
    if "nets" not in d:
        return None, f"expected nets: {p.name} has no `nets:` list, not checked"
    tc = lv.get("top_cell")
    if tc and top_name and top_name != tc:
        return None, f"expected nets: checked top {top_name!r} is not lvs.yaml top_cell {tc!r}, not checked"
    lst = d["nets"] or []
    if not isinstance(lst, list):
        raise ValueError(f"{p}: `nets` is not a list")
    out: set[str] = set()
    for k, e in enumerate(lst):
        n = e if isinstance(e, str) else (e.get("name") if isinstance(e, dict) else None)
        if not isinstance(n, str) or not n:
            raise ValueError(f"{p}: nets[{k}] is neither a name nor a mapping with `name`: {e!r}")
        head, sep, tail = n.rpartition(LABEL_LAYER_SEP)
        if sep and tail in connectivity()["conductors"]:
            n = head
        out.add(n.rsplit("/", 1)[-1] if flat_names else n)
    return out, ""


@dataclass
class Terminal:
    """One electrical terminal: the deepest port at a position; aliases = the same port re-exported by parents."""
    name: str
    path: tuple[str, ...]
    port: str
    ptype: str
    lay: str
    xy: kdb.DPoint
    ori: float
    width: float
    aliases: list[str] = field(default_factory=list)
    alias_at: list[tuple[tuple[str, ...], str]] = field(default_factory=list)  # (path, port) of every alias level
    owner: tuple[str, ...] = ()
    exported: bool = False
    cid: int | None = None
    cls: str = ""
    note: str = ""
    at: kdb.DPoint | None = None  # point where the island probe hit (port position or EPS_UM inside)


def _pname(top_name: str, path: tuple[str, ...], port: str) -> str:
    return f"{'/'.join(path) if path else top_name}.{port}"


def _extract_cell(cell: kdb.Cell, ly: kdb.Layout) -> tuple[kdb.Layout, kdb.LayoutToNetlist, dict]:
    """Conductor islands of one cell (flattened, its own frame): (flat layout, l2n, {layer name: l2n layer})."""
    conn = connectivity()
    names = list(dict.fromkeys(list(conn["conductors"]) + [v[1] for v in conn["vias"]]))
    flat = kdb.Layout()
    flat.dbu = ly.dbu
    fc = flat.create_cell("flat")
    for n in names:
        li = ly.find_layer(*layer(n))
        if li is not None:
            fc.shapes(flat.layer(*layer(n))).insert(kdb.Region(cell.begin_shapes_rec(li)))
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(flat, fc, []))
    reg = {n: l2n.make_layer(flat.layer(*layer(n)), n) for n in names}
    for n in conn["conductors"]:
        l2n.connect(reg[n])
    for lo, via, up in conn["vias"]:
        l2n.connect(reg[via])
        l2n.connect(reg[lo], reg[via])
        l2n.connect(reg[via], reg[up])
    l2n.extract_netlist()
    return flat, l2n, reg


class Extract:
    """Conductor islands (LayoutToNetlist over the flattened conductors + vias), terminals and caches for one top."""

    def __init__(self, top, flat_names: bool = False):
        self.top = top
        ly = self.ly = top.kcl.layout
        self.dbu = ly.dbu
        self.conn = connectivity()
        self.conductors: list[str] = list(self.conn["conductors"])
        self.flat, self.l2n, self.reg = _extract_cell(top.kdb_cell, ly)
        self.circ = self.l2n.netlist().circuit_by_name("flat")
        self._dev: dict[int, dict[str, int | None]] = {}
        self.notes: list[str] = []  # skipped sub-checks (optional layers absent from layers.yaml)
        pli = ly.find_layer(*layer("PADOPEN")) if has_layer("PADOPEN") else None
        if not has_layer("PADOPEN"):
            self.notes.append("skipped: no PADOPEN layer in layers.yaml (no bond openings: no terminal is `wirebond`, "
                              "no island reaches a bond site)")
        self.padopen = kdb.Region(top.kdb_cell.begin_shapes_rec(pli)) if pli is not None else kdb.Region()
        lab, lab_place = _labels_at(top, flat_names)
        self.labels = [(n, p, lay) for n, p, lay, _ in lab]
        self.label_paths = [path for *_, path in lab]
        self._isl: dict[tuple[int, str], kdb.Region] = {}
        self._own: dict[tuple[str, ...], dict[str, kdb.Region]] = {}
        self._cx: dict[int, tuple[kdb.Layout, kdb.LayoutToNetlist, dict]] = {}
        self.ignored_by: dict[str, dict[str, int]] = {}
        self.terminals, self.n_ignored, self.placements = self._terminals()
        for k, v in lab_place.items():
            self.placements.setdefault(k, v)
        self._classify()

    # islands
    def n_nets(self) -> int:
        return sum(1 for _ in self.circ.each_net()) if self.circ else 0

    def probe(self, p: kdb.DPoint, lay: str | None = None) -> tuple[int | None, str | None]:
        for n in [lay] if lay else self.conductors:
            net = self.l2n.probe_net(self.reg[n], p)
            if net is not None:
                return net.cluster_id, n
        return None, None

    def island(self, cid: int, lay: str) -> kdb.Region:
        if (cid, lay) not in self._isl:
            net = self.circ.net_by_cluster_id(cid)
            self._isl[cid, lay] = self.l2n.shapes_of_net(net, self.reg[lay], True).merged()
        return self._isl[cid, lay]

    def island_area_um2(self, cid: int) -> float:
        return sum(self.island(cid, n).area() for n in self.conductors) * self.dbu ** 2

    def island_bbox(self, cid: int) -> tuple[kdb.DBox, list[str]]:
        """Bounding box (um) of an island over its conductor and via shapes, and the layers it holds."""
        net = self.circ.net_by_cluster_id(cid)
        b = kdb.Box()
        lays = []
        for n, r in self.reg.items():
            bb = self.l2n.shapes_of_net(net, r, True).bbox()
            if not bb.empty():
                b += bb
                lays.append(n)
        return b.to_dtype(self.dbu), lays

    def device_islands(self, ci: int) -> dict[str, int | None]:
        """Electrical port name -> island id inside cell ci extracted alone (None: no metal at the port)."""
        if ci not in self._dev:
            kc = self.top.kcl[ci]
            eps = [p for p in kc.ports if p.port_type in ELECTRICAL_TYPES]
            out: dict[str, int | None] = {}
            if len(eps) > 1:
                _, l2n, reg = self.cell_x(ci)
                inv = {v: k for k, v in layer_map().items()}
                for p in eps:
                    lay = inv.get((int(p.layer_info.layer), int(p.layer_info.datatype)))
                    if lay not in self.conductors:
                        continue
                    t = p.dcplx_trans
                    d = kdb.DVector(math.cos(math.radians(t.angle)), math.sin(math.radians(t.angle)))
                    net = None
                    for q in (t.disp.to_p() - d * EPS_UM, t.disp.to_p()):
                        net = l2n.probe_net(reg[lay], q)
                        if net is not None:
                            break
                    out[p.name] = None if net is None else net.cluster_id
            self._dev[ci] = out
        return self._dev[ci]

    def cell_x(self, ci: int) -> tuple[kdb.Layout, kdb.LayoutToNetlist, dict]:
        """Conductor islands of cell ci extracted alone (cached; the flat layout is kept alive with its l2n)."""
        if ci not in self._cx:
            self._cx[ci] = _extract_cell(self.ly.cell(ci), self.ly)
        return self._cx[ci]

    def local_cid(self, path: tuple[str, ...], p: kdb.DPoint, lay: str) -> int | None:
        """Island id of point p (um, top frame) on conductor lay inside the cell at instance path `path` extracted
        alone (its own metal and its subtree only; () = the checked top)."""
        if not path:
            return self.probe(p, lay)[0]
        cell, t = self.placements[path]
        _, l2n, reg = self.cell_x(cell.cell_index())
        net = l2n.probe_net(reg[lay], _dtrans(t, self.dbu).inverted() * p)
        return None if net is None else net.cluster_id

    def kids(self, path: tuple[str, ...]) -> list[tuple[str, ...]]:
        """Placed child paths of `path` (cells holding ports or labels in their subtree)."""
        if not hasattr(self, "_kids"):
            self._kids: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
            for q in self.placements:
                if q:
                    self._kids.setdefault(q[:-1], []).append(q)
        return self._kids.get(path, [])

    def deepest_at(self, path: tuple[str, ...], p: kdb.DPoint, lays: list[str],
                   avoid: tuple[str, ...] | None = None) -> tuple[str, ...]:
        """Deepest placed cell at or below `path` whose own subtree has metal (on one of lays) at p; children that are
        `avoid` or below it are skipped, children not containing `avoid` are tried first."""
        cur = path
        while True:
            kids = [k for k in self.kids(cur)
                    if avoid is None or not (len(k) >= len(avoid) and k[:len(avoid)] == avoid)]
            if avoid is not None:
                kids.sort(key=lambda k: avoid[:len(k)] == k)
            nxt = None
            for k in kids:
                cell, t = self.placements[k]
                if not (_dtrans(t, self.dbu) * cell.dbbox()).enlarged(EPS_UM, EPS_UM).contains(p):
                    continue
                if any(self.local_cid(k, p, n) is not None for n in lays):
                    nxt = k
                    break
            if nxt is None:
                return cur
            cur = nxt

    def device_owner(self, path: tuple[str, ...], crx: re.Pattern) -> tuple[str, ...] | None:
        """Shallowest instance on `path` whose cell is not a container (the atomic device holding the port or label);
        None if every level is a container."""
        for k in range(1, len(path) + 1):
            pl = self.placements.get(path[:k])
            if pl is not None and not crx.search(pl[0].name):
                return path[:k]
        return None

    def is_device(self, path: tuple[str, ...]) -> bool:
        """True if the cell at `path` has 2+ electrical ports on separate conductors inside the cell (a device with
        distinct terminals: heater ends, PD anode / cathode, ...); pads, via stacks and leads are wiring."""
        ci = self.placements[path][0].cell_index()
        return len({v for v in self.device_islands(ci).values() if v is not None}) >= 2

    def owner_region(self, path: tuple[str, ...]) -> dict[str, kdb.Region]:
        if path not in self._own:
            cell, t = self.placements[path]
            d = {}
            for n in self.conductors:
                li = self.ly.find_layer(*layer(n))
                d[n] = (kdb.Region(cell.begin_shapes_rec(li)).transformed(t).merged() if li is not None
                        else kdb.Region())
            self._own[path] = d
        return self._own[path]

    # terminals
    def _terminals(self):
        ly, top = self.ly, self.top
        kcl = top.kcl
        inv = {v: k for k, v in layer_map().items()}
        cond = set(self.conductors)
        ignored = 0

        def eports(ci: int) -> bool:
            return any(p.port_type in ELECTRICAL_TYPES for p in kcl[ci].ports)

        recs: dict[tuple[int, int], list[Terminal]] = {}
        placements: dict[tuple[str, ...], tuple[kdb.Cell, kdb.ICplxTrans]] = {}
        for c, t, path in _walk(top, eports):
            placements[path] = (c, t)
            dt = _dtrans(t, ly.dbu)
            for p in kcl[c.cell_index()].ports:
                if p.port_type not in ELECTRICAL_TYPES:
                    continue
                li = p.layer_info
                lay = inv.get((int(li.layer), int(li.datatype)))
                if lay not in cond:
                    ignored += 1
                    d = self.ignored_by.setdefault(lay or f"{li.layer}/{li.datatype}", {})
                    fam = re.sub(r"(_gdsfactoryp.*|_[0-9a-f]{8}|_[A-Z].*)$", "", c.name)[:32]
                    d[fam] = d.get(fam, 0) + 1
                    continue
                tt = dt * p.dcplx_trans
                xy = tt.disp.to_p()
                rec = Terminal(_pname(top.name, path, p.name), path, p.name, str(p.port_type), lay, xy,
                               tt.angle % 360, float(p.dwidth) * t.mag)
                key = (round(xy.x / ly.dbu), round(xy.y / ly.dbu))
                recs.setdefault(key, []).append(rec)
        # merge positions within 1 dbu (rounding of transformed ports)
        merged: dict[tuple[int, int], list[Terminal]] = {}
        for key in sorted(recs):
            tgt = next(((key[0] + a, key[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)
                        if (key[0] + a, key[1] + b) in merged), key)
            merged.setdefault(tgt, []).extend(recs[key])

        def prefix(a: tuple[str, ...], b: tuple[str, ...]) -> bool:
            return len(a) < len(b) and b[:len(a)] == a

        terms: list[Terminal] = []
        self.mated: list[tuple[str, str]] = []
        for rs in merged.values():
            deep = [r for r in rs if not any(prefix(r.path, q.path) for q in rs)]
            for r in deep:
                al = sorted((q for q in rs if q is r or prefix(q.path, r.path)), key=lambda q: len(q.path))
                r.aliases = [q.name for q in al if q is not r]
                r.alias_at = [(q.path, q.port) for q in al]
                r.owner = al[0].path
                r.exported = len(al[0].path) == 0
                terms.append(r)
            for i, a in enumerate(deep):
                for b in deep[i + 1:]:
                    if abs((a.ori - b.ori) % 360 - 180) < 1:
                        self.mated.append((a.name, b.name))
        return terms, ignored, placements

    def _classify(self) -> None:
        dbu = self.dbu
        for tm in self.terminals:
            d = kdb.DVector(math.cos(math.radians(tm.ori)), math.sin(math.radians(tm.ori)))
            cid = None
            for q in (tm.xy - d * EPS_UM, tm.xy):
                cid, _ = self.probe(q, tm.lay)
                if cid is not None:
                    tm.at = q
                    break
            if cid is None:
                other = [n for n in self.conductors if n != tm.lay and self.probe(tm.xy - d * EPS_UM, n)[0] is not None]
                tm.cls, tm.note = "no_metal", (f"metal only on {other} here" if other else "no conductor here")
                continue
            tm.cid = cid
            if tm.exported:
                tm.cls = "exported"
                continue
            own = self.owner_region(tm.owner)
            h = (tm.width / 2 + EPS_UM) / dbu
            e = EPS_UM / dbu
            c = kdb.DPoint(tm.xy.x / dbu, tm.xy.y / dbu)
            n_ = kdb.DVector(-d.y, d.x)
            corners = [c + d * e + n_ * h, c + d * e - n_ * h, c - d * e - n_ * h, c - d * e + n_ * h]
            win = kdb.Region(kdb.Polygon([kdb.Point(round(p.x), round(p.y)) for p in corners]))
            if any(not ((self.island(cid, n) & win) - own[n]).is_empty() for n in self.conductors):
                tm.cls = "attached"
                continue
            outside = False
            for n in self.conductors:
                isl = self.island(cid, n)
                if isl.is_empty():
                    continue
                ob = own[n].bbox()
                if not ob.contains(isl.bbox().p1) or not ob.contains(isl.bbox().p2):
                    outside = True
                    break
                if not (isl - (own[n] & kdb.Region(isl.bbox().enlarged(2, 2)))).is_empty():
                    outside = True
                    break
            top_metal = self.conductors[0]  # probe order: top metal first (bond pads are top metal)
            if outside:
                tm.cls = "island"
            elif not self.island(cid, top_metal).interacting(self.padopen).is_empty():
                tm.cls = "wirebond"
            else:
                tm.cls = "open"


_CTX: dict[int, Extract] = {}


def _ctx(top, flat_names: bool = False) -> Extract:
    key = id(top) * 2 + int(flat_names)
    if key not in _CTX:
        _CTX.clear()
        _CTX[key] = Extract(top, flat_names)
    return _CTX[key]


# --- (b) metal shorts / splits / opens ------------------------------------------------------------------------
def _uf():
    """Union-find over hashable keys: (find, union)."""
    parent: dict = {}

    def find(n):
        parent.setdefault(n, n)
        while parent[n] != n:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n

    def union(a, b) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    return find, union


def metal_shorts(top, flat_names: bool = False, joins: list[tuple[str, ...]] | None = None,
                 cfg: dict | None = None, containers: str | None = None) -> tuple[list[str], list[str]]:
    """Return (issues, info). See module doc (b). joins: pairs (a, b[, ...]); None = read net_joins from config/*.yaml;
    [] = no declared joins (mated-port joins always apply)."""
    x = _ctx(top, flat_names)
    cfg = cfg if cfg is not None else check_config()
    mcfg = cfg.get("metal") or {}
    crx = re.compile(containers or containers_regex(cfg))
    allow_open = [(re.compile(e["pattern"]), e) for e in ((cfg.get("ports") or {}).get("electrical_open_allow") or [])]
    same_net = [(re.compile(e.get("cell") or ""), re.compile(e.get("path") or ""), re.compile(e["ports"]), e)
                for e in (mcfg.get("device_same_net") or [])]
    djoins = [(re.compile(e.get("cell") or ""), re.compile(e.get("path") or ""), list(e["ports"]), e)
              for e in (mcfg.get("device_joins") or [])]
    fallow = []  # floating_metal_allow: (xmin, ymin, xmax, ymax) image px, entry
    for e in mcfg.get("floating_metal_allow") or []:
        x0, y0, x1, y1 = (float(v) for v in e["bbox_px"])
        fallow.append(((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), e))
    used: dict[int, int] = {id(e): 0 for *_, e in allow_open + same_net + djoins + fallow}
    warns: list[str] = []
    if joins is None:
        joins, warns = net_joins()
    alias = {a: tm.name for tm in x.terminals for a in tm.aliases}
    term = {tm.name: tm for tm in x.terminals}
    explicit = {n for n, _, _ in x.labels}
    find_, union_ = _uf()

    def canon(n: str) -> str:
        return alias.get(n, n)

    def find(n: str) -> str:
        return find_(canon(n))

    for j in joins:
        union_(canon(j[0]), canon(j[1]))
    for a, b in x.mated:
        union_(canon(a), canon(b))
    # device-internal joins (config/checks.yaml metal.device_joins): ports of one device that are one node through the
    # device itself (e.g. an n-contact on both sides of a mesa), not through drawn metal: their islands are merged
    ccid, cunion = _uf()  # island (cid) union through devices
    if djoins:
        by_path: dict[tuple[str, ...], dict[str, Terminal]] = {}
        for tm in x.terminals:
            by_path.setdefault(tm.path, {})[tm.port] = tm
        for path, ports in by_path.items():
            if not path or path not in x.placements:
                continue
            cname = x.placements[path][0].name
            for rc, rpath, pnames, e in djoins:
                if rc.search(cname) and rpath.search("/".join(path)) and all(pn in ports for pn in pnames):
                    used[id(e)] += 1
                    c0 = ports[pnames[0]].cid
                    for pn in pnames[1:]:
                        c1 = ports[pn].cid
                        if c0 is not None and c1 is not None:
                            cunion(c1, c0)
    known = explicit | set(term) | set(alias)
    unknown = sorted({n for j in joins for n in j[:2]} - known)
    if unknown:
        warns.append(f"net_joins: {len(unknown)} names match no label or port: {unknown[:10]}"
                     + (" ..." if len(unknown) > 10 else ""))
    # members: (name, merged cid, where, raw cid, holding path, bound layer)
    issues: list[str] = []
    members: list[tuple[str, int, kdb.DPoint, int, tuple[str, ...], str]] = []
    amb = 0
    for (name, p, lay), lpath in zip(x.labels, x.label_paths, strict=True):
        cid, hit = x.probe(p, lay)
        if cid is None:
            issues.append(f"net label {name!r} at {_px(p.x, p.y)} is not on "
                          + (f"{lay}" if lay else "any conductor"))
            continue
        if lay is None and len({x.probe(p, n)[0] for n in x.conductors} - {None}) > 1:
            amb += 1
        members.append((name, ccid(cid), p, cid, lpath, hit))
    for tm in x.terminals:
        if tm.cid is not None:
            members.append((tm.name, ccid(tm.cid), tm.xy, tm.cid, tm.path, tm.lay))
    groups_with_label = {find(n) for n in explicit}
    by_cid: dict[int, dict[str, list[str]]] = {}
    where: dict[str, dict[int, tuple[str, kdb.DPoint]]] = {}
    for name, cid, p, *_ in members:
        g = find(name)
        if g in groups_with_label:
            by_cid.setdefault(cid, {}).setdefault(g, []).append(name)
        where.setdefault(g, {}).setdefault(cid, (name, p))
    reported: set[int] = set()  # merged islands already reported as a short
    for cid, gs in by_cid.items():
        if len(gs) > 1:
            shown = sorted("=".join(sorted(set(v))) for v in gs.values())
            issues.append(f"metal SHORT: nets {shown} are one connected conductor (cluster {cid})")
            reported.add(cid)
    # islands bridged by a withheld netlist part (lvs_conn.withheld_bridges): one node for the split rule only (shorts,
    # floating, open and the nets class are unchanged); every other split still fails
    from .lvs_conn import withheld_bridges

    bridges, n_bparts, bridged_ends = withheld_bridges(top, x)
    bfind, bunion = _uf()
    for s in bridges:
        s0, *rest = sorted(s)
        for c1 in rest:
            bunion(ccid(c1), ccid(s0))
    n_bridged = 0
    for g, cids in where.items():
        if len(cids) < 2:
            continue
        if bridges and len({bfind(c) for c in cids}) == 1:
            n_bridged += 1
            continue
        mem = sorted({n for n, _ in cids.values()})
        kind = "net" if g in groups_with_label else "mated/joined ports"
        what, verb = (f"{kind} {mem[0]!r}", "lies") if len(mem) == 1 else (f"{kind} {mem}", "lie")
        at = ", ".join(f"{n} {_px(p.x, p.y)}" if len(mem) > 1 else _px(p.x, p.y) for n, p in list(cids.values())[:4])
        issues.append(f"metal split: {what} {verb} on {len(cids)} unconnected conductors (at {at})")
    # device shorts: two ports of one device instance (any level of the alias chain; containers excluded: their
    # ports are seams joined by routing) that are separate islands inside the cell alone but one island at this
    # level, and not joined by declaration (e.g. PD anode / cathode, heater ends, RF signal / ground)
    by_path_t: dict[tuple[str, ...], list[tuple[str, Terminal]]] = {}
    for tm in x.terminals:
        if tm.cid is not None:
            for apath, aport in tm.alias_at:
                by_path_t.setdefault(apath, []).append((aport, tm))
    for path, tms in by_path_t.items():
        if len(tms) < 2 or not path or crx.search(x.placements[path][0].name):
            continue
        dev = x.device_islands(x.placements[path][0].cell_index())
        per_cid: dict[int, dict[int, list[tuple[str, Terminal]]]] = {}
        for aport, tm in tms:
            loc = dev.get(aport)
            if loc is not None:
                per_cid.setdefault(tm.cid, {}).setdefault(loc, []).append((aport, tm))
        for cid, locs in per_cid.items():
            if len(locs) < 2:
                continue
            if len({find(t.name) for ts in locs.values() for _, t in ts}) == 1:
                continue  # declared joins say these device islands are one net
            cname = x.placements[path][0].name
            ports_here = [a for ts in locs.values() for a, _ in ts]
            hit = next((e for rc, rpath, rp, e in same_net if rc.search(cname) and rpath.search("/".join(path))
                        and all(rp.search(pn) for pn in ports_here)), None)
            if hit is not None:
                used[id(hit)] += 1
                continue  # config/checks.yaml metal.device_same_net: one net by design
            sides = sorted("=".join(sorted(a for a, _ in ts)) for ts in locs.values())
            t0 = next(iter(locs.values()))[0][1]
            issues.append(f"metal SHORT across device {'/'.join(path)} ({x.placements[path][0].name[:40]}): ports "
                          f"{sides} are separate conductors inside the cell but one conductor here (cluster {cid}, "
                          f"near {_px(t0.xy.x, t0.xy.y)})")
            reported.add(ccid(cid))
    # unlabelled shorts: every label and terminal is a net seed. Two seeds on one island are one net if they are in
    # one group (declared join, mate), belong to one device instance (device ports: the device-short rule above and
    # device_joins / device_same_net cover them), or are connected inside a cell (the checked top included) that holds
    # them in different children, at least one of which is a device / wiring cell or the cell's own metal (the
    # connection is drawn by that cell's owner: lowest common ancestor rule; same result for a subsystem checked alone
    # and inside the chip). A label belongs to the deepest cell whose metal is under it; a terminal of class
    # `attached` is joined to the metal that lands on its port window (a trace ending on a port is a deliberate
    # landing). Connections between subsystems (container children only), or made above the common parent of two
    # seeds, need a declared join, a mate, a label or a port landing; seeds still apart are one conductor by
    # accident: SHORT.
    n_unl = 0
    seeds: dict[int, list[tuple[str, tuple[str, ...], kdb.DPoint, str]]] = {}
    for name, cid, p, _, path, lay in members:
        tm = term.get(name)
        if tm is None:
            path = x.deepest_at(path, p, [lay])
        seeds.setdefault(cid, []).append((name, path, tm.at if tm is not None and tm.at is not None else p, lay))
    for cid, ss in seeds.items():
        if len(ss) < 2:
            continue
        sf, su = _uf()
        first: dict[tuple, int] = {}

        def key_union(i: int, keys, first=first, su=su) -> None:
            for key in keys:
                if key[1] is None:
                    continue
                if key in first:
                    su(i, first[key])
                else:
                    first[key] = i

        for i, (n, path, _, _) in enumerate(ss):  # labelled groups pre-joined: conflicts among them are labelled SHORTs
            key_union(i, (("g", find(n)), ("o", x.device_owner(path, crx)),
                          ("L", True if find(n) in groups_with_label else None)))
        if len({sf(i) for i in range(len(ss))}) < 2:
            continue
        for i in range(len(ss)):  # port landings: a virtual seed on the metal just outside each attached port
            tm = term.get(ss[i][0])
            if tm is None or tm.cls != "attached":
                continue
            d = kdb.DVector(math.cos(math.radians(tm.ori)), math.sin(math.radians(tm.ori)))
            q = tm.xy + d * EPS_UM
            lay = next((n for n in [tm.lay, *x.conductors] if x.probe(q, n)[0] == tm.cid), None)
            if lay is None:
                continue
            ss.append((f"{tm.name}@landing", x.deepest_at((), q, [lay], avoid=x.device_owner(tm.path, crx)), q, lay))
            key_union(len(ss) - 1, (("t", tm.name),))
            key_union(i, (("t", tm.name),))
        under: dict[tuple[str, ...], list[int]] = {}
        for i, (_, path, _, _) in enumerate(ss):
            for k in range(len(path) + 1):
                under.setdefault(path[:k], []).append(i)
        for anc, idx in sorted(under.items(), key=lambda kv: -len(kv[0])):
            if len(idx) < 2 or len({sf(i) for i in idx}) < 2 or (anc and anc not in x.placements):
                continue
            loc: dict[int, dict[object, int]] = {}
            land: dict[int, list[int]] = {}
            for i in idx:
                nm, path, pt, lay = ss[i]
                lc = x.local_cid(anc, pt, lay)
                if lc is None:
                    continue
                if path == anc and nm.endswith("@landing"):
                    land.setdefault(lc, []).append(i)  # a landing on anc's own metal: joins anc's own seeds only
                    continue
                # one representative per child of anc (seeds of anc itself: each its own)
                loc.setdefault(lc, {}).setdefault(path[len(anc)] if len(path) > len(anc) else ("own", i), i)
            for lc, reps in loc.items():
                own = [i for k, i in reps.items() if isinstance(k, tuple)]
                for i in land.get(lc, []) if own else []:
                    su(i, own[0])
                # drawn by anc's owner if a device / wiring child (or anc's own metal) is on the connection; children
                # that are all subsystems (containers) need a join, mate, label or port landing instead
                if not any(isinstance(k, tuple) or not crx.search(x.placements[(*anc, k)][0].name) for k in reps):
                    continue
                r = list(reps.values())
                for i in r[1:]:
                    su(i, r[0])
        comps: dict[int, list[int]] = {}
        for i in range(len(ss)):
            if not ss[i][0].endswith("@landing"):
                comps.setdefault(sf(i), []).append(i)
        if len(comps) < 2:
            continue
        n_unl += 1

        def show(ix: list[int], ss=ss) -> str:
            names = sorted((ss[i][0] for i in ix), key=lambda m: (m not in explicit, len(m), m))
            return "=".join(names[:2]) + (f" (+{len(names) - 2})" if len(names) > 2 else "")

        parts = sorted((show(ix) for ix in comps.values()), key=len)
        p0 = ss[0][2]
        issues.append(f"metal SHORT (unlabelled nets): {len(comps)} separately drawn nets {parts[:4]}"
                      f"{' ...' if len(parts) > 4 else ''} are one conductor, connected only above their common parent "
                      f"cell without a declared join, mate, label or port landing (cluster {cid}, near "
                      f"{_px(p0.x, p0.y)})")
        reported.add(cid)
    opens: dict[tuple[tuple[str, ...], int], list[Terminal]] = {}
    n_open_bridged = 0
    for tm in x.terminals:
        if tm.cls != "open":
            continue
        if id(tm) in bridged_ends:
            n_open_bridged += 1  # its metal continues through a withheld netlist part (not drawn): not an open end
            continue
        hit = next((e for r, e in allow_open if r.search(tm.name)), None)
        if hit is not None:
            used[id(hit)] += 1
            continue
        opens.setdefault((tm.owner, tm.cid), []).append(tm)
    for (owner, cid), tms in sorted(opens.items(), key=lambda kv: kv[1][0].name):
        names = sorted(t.name for t in tms)
        t0 = tms[0]
        issues.append(f"metal OPEN terminal: {names[:4]}{' ...' if len(names) > 4 else ''} at {_px(t0.xy.x, t0.xy.y)} "
                      f"on {t0.lay}: its island ({x.island_area_um2(cid):.0f} um2) holds only metal of "
                      f"{'/'.join(owner) or '<top>'} and no bond opening")
    # floating nets: a terminal island (merged through device_joins) must reach a bond opening (PADOPEN on its top
    # metal), an export, a label whose net continues (its group holds another name, or lies on another island: then a
    # split is reported), or the terminals of 2+ devices (2+ separate conductors inside the cell; pads, via stacks and
    # leads are wiring)
    gsize: dict[str, int] = {}
    for n in explicit | set(term):
        gsize[find(n)] = gsize.get(find(n), 0) + 1
    top_metal = x.conductors[0]
    raw_of: dict[int, set[int]] = {}
    labs_of: dict[int, list[str]] = {}
    tms_of: dict[int, list[Terminal]] = {}
    for name, cid, _, raw, _, _ in members:
        raw_of.setdefault(cid, set()).add(raw)
        if name in term:
            tms_of.setdefault(cid, []).append(term[name])
        else:
            labs_of.setdefault(cid, []).append(name)
    n_float = 0
    for cid, tms in sorted(tms_of.items(), key=lambda kv: kv[1][0].name):
        if any(t.exported for t in tms):
            continue
        if any(not x.island(r, top_metal).interacting(x.padopen).is_empty() for r in raw_of[cid]):
            continue
        if any(gsize.get(find(n), 0) > 1 or len(where.get(find(n), {})) > 1 for n in labs_of.get(cid, [])):
            continue  # the label's net continues: another name in its group, or another island (then a split)
        devs = {o for t in tms if (o := x.device_owner(t.path, crx)) is not None and x.is_device(o)}
        if len(devs) >= 2:
            continue
        hits = [next((e for r, e in allow_open if r.search(t.name)), None) for t in tms]
        if all(t.cls == "open" or h is not None for t, h in zip(tms, hits, strict=True)):
            continue  # reported as OPEN terminal above, or allowed open by config
        n_float += 1
        names = sorted({t.name for t in tms}, key=len)
        t0 = tms[0]
        area = sum(x.island_area_um2(r) for r in raw_of[cid])
        what = f"label {sorted(labs_of[cid])[:2]}" if labs_of.get(cid) else "no label"
        issues.append(f"metal FLOATING: island ({area:.0f} um2, {what}) with terminals {names[:3]}"
                      f"{' ...' if len(names) > 3 else ''} near {_px(t0.xy.x, t0.xy.y)} reaches no bond opening, "
                      f"export, joined label or second device")
    # spacing: different islands (merged through device_joins) on one conductor layer closer than the minimum
    spc = mcfg.get("min_spacing_um")
    n_spc = 0
    if spc:
        lim = round(float(spc) / x.dbu)
        cname: dict[int, str] = {}
        for name, cid, *_ in members:  # display name: a label first, then the shortest, then alphabetical
            if cid not in cname or (name not in explicit, len(name), name) < (cname[cid] not in explicit,
                                                                               len(cname[cid]), cname[cid]):
                cname[cid] = name
        raws = [n.cluster_id for n in x.circ.each_net()] if x.circ else []
        for lay in x.conductors:
            isl = [(c, x.island(c, lay)) for c in raws]
            isl = [(c, r) for c, r in isl if not r.is_empty()]
            if len(isl) < 2:
                continue
            bb = np.array([[r.bbox().left, r.bbox().bottom, r.bbox().right, r.bbox().top] for _, r in isl], float)
            cand = ((bb[:, None, 0] - lim < bb[None, :, 2]) & (bb[None, :, 0] - lim < bb[:, None, 2])
                    & (bb[:, None, 1] - lim < bb[None, :, 3]) & (bb[None, :, 1] - lim < bb[:, None, 3]))
            for i, j in zip(*np.nonzero(np.triu(cand, 1)), strict=True):
                (ca, ra), (cb, rb) = isl[i], isl[j]
                if ccid(ca) == ccid(cb):
                    continue
                ep = ra.separation_check(rb, lim)
                if ep.is_empty():
                    continue
                e = min(ep.each(), key=lambda q: q.distance())
                q = (e.first.p1 + kdb.Vector(e.second.p1)) * 0.5
                q = kdb.DPoint(q.x * x.dbu, q.y * x.dbu)
                n_spc += 1
                na, nb = (cname.get(ccid(c), "<unnamed island>") for c in (ca, cb))
                issues.append(f"metal SPACING {lay}: {e.distance() * x.dbu:.3f} um < {float(spc):g} um between "
                              f"{na!r} and {nb!r} at {_px(q.x, q.y)}")
    # heater contacts: HEATER is a resistor, not a conductor, so a missing heater-to-M2 contact via splits nothing;
    # every HEATER polygon that overlaps M2 (a heater with contact pads; marks drawn on HEATER do not) must carry
    # VIA1 inside the HEATER and M2 overlap at 2+ separate places (both ends)
    n_htr = 0
    hcl = mcfg.get("heater_contact_cluster_um")
    notes = list(x.notes)
    missing_h = [n for n in ("HEATER", "VIA1", "M2") if not has_layer(n)]
    if hcl and missing_h:
        notes.append(f"skipped: {', '.join(f'no {n} layer' for n in missing_h)} in layers.yaml (HEATER contact check)")
    elif hcl:
        ly = top.kcl.layout
        lis = {n: ly.find_layer(*layer(n)) for n in ("HEATER", "VIA1", "M2")}
        if all(li is not None for li in lis.values()):
            reg = {n: kdb.Region(top.kdb_cell.begin_shapes_rec(li)).merged() for n, li in lis.items()}
            g = round(float(hcl) / 2 / x.dbu)
            for poly in reg["HEATER"].each():
                pr = kdb.Region(poly)
                ov = pr & reg["M2"]
                if ov.is_empty():
                    continue
                n_htr += 1
                k = sum(1 for _ in (reg["VIA1"] & ov).merged().sized(g).merged().each())
                if k < 2:
                    c = poly.bbox().to_dtype(x.dbu).center()
                    issues.append(f"metal HEATER contact: heater ({poly.area() * x.dbu ** 2:.0f} um2) at "
                                  f"{_px(c.x, c.y)} has VIA1 to M2 at {k} place(s), needs 2 (both ends)")
    # expected net names: the netlist's `nets:` list (config/lvs.yaml registry source netlist) must equal the
    # NET_LABEL names found (instance-path qualified, or bare with flat_names)
    exp_nets, exp_note = expected_nets(flat_names, top.name)
    if exp_nets is not None:
        first_at = {}
        for n, p, _ in x.labels:
            first_at.setdefault(n, p)
        for n in sorted(exp_nets - explicit):
            issues.append(f"metal NET missing: netlist net {n!r} has no NET_LABEL in the layout")
        for n in sorted(explicit - exp_nets):
            p = first_at[n]
            issues.append(f"metal NET extra: NET_LABEL {n!r} at {_px(p.x, p.y)} is not a netlist net")
        exp_note = (f"expected nets: {len(exp_nets)} netlist nets vs {len(explicit)} label names: missing "
                    f"{len(exp_nets - explicit)}, extra {len(explicit - exp_nets)}")
    # floating pieces: islands with no terminal and no label (decorative or forgotten metal, an unported pad)
    named = {raw for *_, raw, _, _ in members}
    anon = [n.cluster_id for n in x.circ.each_net() if n.cluster_id not in named] if x.circ else []
    fl_mode = mcfg.get("floating_metal", "issue")
    pieces = []  # (area um2, cid, bbox um, layers)
    for cid in anon:
        bb_, lays = x.island_bbox(cid)
        pieces.append((x.island_area_um2(cid), cid, bb_, lays))
    pieces.sort(key=lambda t: (-t[0], t[1]))
    n_fl_allowed = 0
    fl_info: list[str] = []
    if pieces and fl_mode == "info":
        where_s = [f"{a:.0f} um2 at {_px(b.center().x, b.center().y)}" for a, _, b, _ in pieces[:5]]
        fl_info.append(f"metal: {len(pieces)} islands carry no label and no terminal (floating metal or unported "
                       f"pads; metal.floating_metal: info, not checked: {mcfg.get('floating_metal_reason')}); "
                       f"largest: {where_s}")
    elif pieces:
        left = []
        for a, _cid, b, lays in pieces:
            hit = None
            if fallow:
                bx = active().frame.bbox_um_to_px((b.left, b.bottom, b.right, b.top))
                hit = next((e for box, e in fallow if box[0] <= bx[0] and box[1] <= bx[1] and bx[2] <= box[2]
                            and bx[3] <= box[3]), None)
            if hit is not None:
                used[id(hit)] += 1
                n_fl_allowed += 1
            else:
                left.append((a, b, lays))
        for a, b, lays in left[:5]:
            issues.append(f"metal FLOATING piece: island {a:.1f} um2 at {_px(b.center().x, b.center().y)} "
                          f"({'+'.join(lays)}) carries no terminal and no label")
        if len(left) > 5:
            issues.append(f"metal FLOATING pieces: {len(left)} islands with no terminal and no label in total, "
                          f"{len(left) - 5} smaller ones not listed (largest 5 above)")
        fl_info.append(f"metal: {len(pieces)} islands carry no label and no terminal: {len(left)} reported as "
                       f"FLOATING piece, {n_fl_allowed} inside metal.floating_metal_allow boxes")
    n_isl_lab = len({raw for n, _, _, raw, _, _ in members if n in explicit})
    n_isl_term = len({tm.cid for tm in x.terminals if tm.cid is not None})
    mode = "flat names" if flat_names else "instance-path names"
    info = [f"metal: {x.n_nets()} extracted conductor nets, {len(x.labels)} net labels, {len(explicit)} names "
            f"({mode}), {len(joins)} declared joins, {len(x.mated)} mated port pairs, {len(x.terminals)} terminals; "
            f"islands with a label {n_isl_lab}, with a terminal {n_isl_term}; conductors {x.conductors}; "
            f"unlabelled shorts {n_unl}, floating {n_float}, spacing < {spc} um {n_spc}, heaters with M2 contacts "
            f"checked {n_htr}"]
    info += fl_info + [f"metal: {s}" for s in notes] + [f"metal: {exp_note}"]
    if bridges:
        info.append(f"metal: {n_bridged} nets on 2+ islands bridged by {n_bparts} withheld netlist parts (their drawn "
                    f"ends on one net through the part; not a split); {n_open_bridged} terminals ending at a withheld "
                    f"part not counted as OPEN")
    if amb:
        info.append(f"metal: {amb} labels without a layer suffix sit over 2+ conductors on different nets "
                    f"(bound to the topmost; use net_label(..., layer_name=...) to name a buried trace)")
    for kind, lst in (("device_joins", djoins), ("device_same_net", same_net), ("electrical_open_allow", allow_open),
                      ("floating_metal_allow", fallow)):
        for *_, e in lst:
            tag = e.get("cell") or e.get("pattern") or e.get("bbox_px") or ""
            path = f" path {e['path']!r}" if e.get("path") else ""
            info.append(f"exception {kind} {tag!r}{path}: used {used[id(e)]}x")
            if not used[id(e)]:
                warns.append(f"exception {kind} {tag!r}{path} matched nothing (stale entry?)")
    info += [f"WARNING {w}" for w in warns]
    return issues, info


# --- (c) ports -------------------------------------------------------------------------------------------------
def unconnected_ports(top, containers: str | None = None, tol_um: float = 0.002,
                      cfg: dict | None = None) -> tuple[list[str], list[str]]:
    """Return (issues, info): unmated optical ports (not allowlisted) and electrical ports without metal; info =
    electrical terminal classes (see module doc (c))."""
    cfg = cfg if cfg is not None else check_config()
    containers = containers or containers_regex(cfg)
    pc = cfg.get("ports") or {}
    allow = [(re.compile(e["pattern"]), e) for e in (pc.get("optical_open_allow") or [])]
    wtol = float(pc.get("width_tol_um", 0.001))
    used = [0] * len(allow)
    out: list[str] = []
    allowed: list[str] = []
    n_wchk = 0
    for cont, placements in _containers(top, containers):
        ports = []
        for inst in cont.insts:
            for p in inst.ports:
                if p.port_type in OPTICAL_TYPES:
                    ports.append((inst.name, p.name, np.array(p.center, float), float(p.orientation) % 360,
                                  float(p.width)))
        exported = [(np.array(p.center, float), float(p.orientation) % 360, float(p.width), p.name)
                    for p in cont.ports if p.port_type in OPTICAL_TYPES]
        for k, (iname, pname, xy, ori, w) in enumerate(ports):
            exp_hits = [(ew, en) for e, eo, ew, en in exported
                        if np.hypot(*(xy - e)) < tol_um and abs((ori - eo + 180) % 360 - 180) < 1]
            mates = [j for j, (_, _, xy2, o2, _) in enumerate(ports)
                     if j != k and np.hypot(*(xy - xy2)) < tol_um and abs((ori - o2) % 360 - 180) < 1]
            for ew, en in exp_hits:
                n_wchk += 1
                if abs(ew - w) > wtol:
                    q = placements[0] * kdb.DPoint(*xy)
                    out.append(f"optical port WIDTH mismatch in {cont.name}: export {en} ({ew:.3f} um) of "
                               f"{iname}.{pname} ({w:.3f} um) at {_px(q.x, q.y)}")
            for j in mates:
                if j < k:
                    continue  # each mated pair once
                n_wchk += 1
                jn, jp, _, _, w2 = ports[j]
                if abs(w2 - w) > wtol:
                    q = placements[0] * kdb.DPoint(*xy)
                    out.append(f"optical port WIDTH mismatch in {cont.name}: {iname}.{pname} ({w:.3f} um) mated to "
                               f"{jn}.{jp} ({w2:.3f} um) at {_px(q.x, q.y)}")
            if exp_hits or mates:
                continue
            q = placements[0] * kdb.DPoint(*xy)
            name = f"{cont.name}/{iname}.{pname}"
            line = f"unconnected optical {name} at {_px(q.x, q.y)} orient {ori:.0f}"
            k = next((k for k, (r, _) in enumerate(allow) if r.search(name)), None)
            if k is not None:
                used[k] += 1
            (allowed if k is not None else out).append(line)
    x = _ctx(top)
    counts: dict[str, int] = {}
    for tm in x.terminals:
        counts[tm.cls] = counts.get(tm.cls, 0) + 1
        if tm.cls == "no_metal":
            out.append(f"electrical port without metal: {tm.name} ({tm.lay}) at {_px(tm.xy.x, tm.xy.y)}: {tm.note}")
    order = ("attached", "island", "wirebond", "exported", "open", "no_metal")
    info = [f"optical port widths: {n_wchk} mated pairs / exports compared (tolerance {wtol:g} um)",
            "electrical terminals by class: " + ", ".join(f"{k} {counts.get(k, 0)}" for k in order)
            + f"; {x.n_ignored} electrical ports on non-conductor layers not checked; open = metal OPEN issues"]
    info += [f"ports: {s}" for s in x.notes]
    for lay, fams in sorted(x.ignored_by.items()):
        top5 = sorted(fams.items(), key=lambda kv: -kv[1])[:6]
        info.append(f"not checked: {sum(fams.values())} electrical ports on {lay} (cell families {top5})")
    crx = re.compile(containers)
    comp = sorted({x.placements[pth][0].name for pth in x.placements if pth and not crx.search(
        x.placements[pth][0].name) and any(len(q) > len(pth) and q[:len(pth)] == pth for q in x.placements)})
    if comp:
        fam = sorted({re.sub(r"(_gdsfactoryp.*|_[0-9a-f]{8}|_[A-Z].*)$", "", n)[:32] for n in comp})
        info.append(f"not checked: port mating inside {len(comp)} composite device cells (non-container cells with "
                    f"ported children; their internal metal counts as one device): {fam[:12]}"
                    + (" ..." if len(fam) > 12 else ""))
    info += [f"allowlisted: {s}" for s in allowed]
    for k, (_, e) in enumerate(allow):
        info.append(f"exception optical_open_allow {e['pattern']!r}: used {used[k]}x")
    return out, info


# --- (d) bend radius -----------------------------------------------------------------------------------------
def _circumradius(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    cr = abs((b - a)[0] * (c - a)[1] - (b - a)[1] * (c - a)[0])
    return math.inf if cr < 1e-12 else float(np.hypot(*(b - a)) * np.hypot(*(c - b)) * np.hypot(*(a - c)) / (2 * cr))


def min_curvature_radius(P: np.ndarray, window_um: float = 3.0, corner_deg: float = 10.0,
                         kink: float = 0.5) -> tuple[float, np.ndarray | None]:
    """Minimum curvature radius along a closed polygon outline (um, (N, 2)): runs between corners (turn >=
    corner_deg), 3-point circle over each window of arc length >= window_um; windows whose turning is dominated by a
    single vertex (> kink x total: taper / MMI kinks) are skipped. Returns (radius, location)."""
    n = len(P)
    if n < 4:
        return math.inf, None
    E = np.roll(P, -1, 0) - P
    L = np.hypot(*E.T)
    ang = np.arctan2(E[:, 1], E[:, 0])
    th = (ang - np.roll(ang, 1) + np.pi) % (2 * np.pi) - np.pi
    br = np.nonzero(np.abs(th) >= math.radians(corner_deg))[0]
    if len(br) == 0:
        br = np.array([0])
    best, where = math.inf, None
    for k in range(len(br)):
        s, e = int(br[k]), int(br[(k + 1) % len(br)])
        idx = [(s + j) % n for j in range(((e - s) % n or n) + 1)]
        cum = np.concatenate([[0.0], np.cumsum(L[idx[:-1]])])
        b = 0
        for a in range(len(idx)):
            while b < len(idx) and cum[b] - cum[a] < window_um:
                b += 1
            if b >= len(idx):
                break
            inner = np.abs(th[idx[a + 1:b]])
            tot = abs(float(th[idx[a + 1:b]].sum()))
            if len(inner) < 2 or tot <= 0 or inner.max() > kink * tot:
                continue
            m = min(max(int(np.searchsorted(cum, (cum[a] + cum[b]) / 2)), a + 1), b - 1)
            r = _circumradius(P[idx[a]], P[idx[m]], P[idx[b]])
            if r < best:
                best, where = r, P[idx[m]]
    return best, where


def bend_report(top, min_radius_um: float | None = None, cfg: dict | None = None) -> tuple[list[str], list[str]]:
    """Return (issues, table). Radius from cell info (radius / min_bend_radius) where present, else from the cell's
    own WG polygons (min_curvature_radius). Exceptions from config/checks.yaml bends.exceptions."""
    cfg = cfg if cfg is not None else check_config()
    bc = cfg.get("bends") or {}
    thr = float(min_radius_um) if min_radius_um is not None else project_min_radius_um(cfg)
    tol = float(bc.get("geometry_tolerance", 0.0))
    win = float(bc.get("geometry_window_um", 3.0))
    corner = float(bc.get("geometry_corner_deg", 10.0))
    info_tol = float(bc.get("info_tolerance", 0.0))
    exc = [(re.compile(e.get("path") or ""), re.compile(e.get("cell") or ""), float(e.get("min_radius_um", 0.0)),
            e.get("reason", ""), k) for k, e in enumerate(bc.get("exceptions") or []) if e.get("path") or e.get("cell")]
    exc_used = [0] * len(bc.get("exceptions") or [])
    ly = top.kcl.layout
    dbu = ly.dbu
    wli = ly.find_layer(*layer("WG"))

    def bendy(ci: int) -> bool:
        info = top.kcl[ci].info
        return ("radius" in info or "min_bend_radius" in info
                or (wli is not None and not ly.cell(ci).shapes(wli).is_empty()))

    def has_info(ci: int) -> bool:
        info = top.kcl[ci].info
        return "radius" in info or "min_bend_radius" in info

    paths: dict[int, list[tuple[tuple[str, ...], kdb.ICplxTrans]]] = {}
    cell_at: dict[tuple[str, ...], int] = {}
    for c, t, path in _walk(top, bendy):
        cell_at[path] = c.cell_index()
        if bendy(c.cell_index()):
            paths.setdefault(c.cell_index(), []).append((path, t))
    issues, rows = [], []
    for ci, pl in paths.items():
        kc = top.kcl[ci]
        info = dict(kc.info)
        loc = None
        if has_info(ci):
            r = info.get("min_bend_radius", info.get("radius"))
            r = float(r) if r is not None else math.inf
            src, lim = "info", thr * (1 - info_tol)
        elif all(p and has_info(cell_at[p[:-1]]) for p, _ in pl):
            continue  # geometry of a cell whose parent carries the radius info (route segments): covered by the parent
        else:
            reg = kdb.Region(kc.kdb_cell.shapes(wli)).merged()
            r = math.inf
            for poly in reg.each():
                P = np.array([(q.x * dbu, q.y * dbu) for q in poly.each_point_hull()], float)
                rr, w = min_curvature_radius(P, win, corner)
                if rr < r:
                    r, loc = rr, w
            src, lim = "geometry", thr * (1 - tol)
        if math.isinf(r):
            continue
        names = ["/".join(p) or "<top>" for p, _ in pl]
        low = r < lim
        why = ""
        if low:
            hits = [next((e for e in exc if e[0].search(nm) and e[1].search(kc.name) and r >= e[2]), None)
                    for nm in names]
            if all(hits):
                why = hits[0][3]
                exc_used[hits[0][4]] += 1
        p0, t0 = pl[0]
        q = _dtrans(t0, dbu) * (kdb.DPoint(*loc) if loc is not None else kc.dbbox().center())
        flag = "LOW " if low and not why else ("EXC " if low else "    ")
        rows.append(f"{flag}{r:9.2f} um ({src:8s}) {_px(q.x, q.y)} {kc.name[:60]} @ {names[0]}"
                    + (f" (+{len(names) - 1})" if len(names) > 1 else ""))
        if low and not why:
            issues.append(f"bend below {thr:.1f} um: {r:.2f} um ({src}) at {_px(q.x, q.y)} in {kc.name} "
                          f"@ {names[:3]}{' ...' if len(names) > 3 else ''}")
    rows.sort(key=lambda s: float(s[4:13]))
    # breadth: how many bend-carrying placements (cells with radius info or own WG) each entry's regexes match
    allp = [("/".join(p), top.kcl[ci].name) for ci, pl in paths.items() for p, _ in pl]
    for rp, rc, floor, _, k in exc:
        m = [(p, c) for p, c in allp if rp.search(p) and rc.search(c)]
        fam = sorted({re.sub(r"(_gdsfactoryp.*|_[0-9a-f]{4,8}|_[A-Z].*)$", "", c)[:28] for _, c in m})
        e = bc["exceptions"][k]
        rows.append(f"exception bends[{k}] path {e.get('path')!r} cell {e.get('cell')!r} floor {floor:g} um: exempts "
                    f"{exc_used[k]} cells; matches {len(m)} placements of {fam}")
        if not exc_used[k]:
            rows.append(f"WARNING exception bends[{k}] exempts nothing (stale entry?)")
    return issues, rows


def _outline_centre_line(P: np.ndarray, caps: list[int]) -> np.ndarray:
    """Centre line of an open waveguide outline (closed polygon P, cap edges caps = [i, j]: edge k joins P[k] and
    P[k + 1]): the vertices of the longer side chain, each paired with its nearest point on the other side chain,
    midpoints from the first cap to the second."""
    from scipy.spatial import cKDTree

    i, j = sorted(caps)
    A = P[i + 1:j + 1]
    B = np.vstack([P[j + 1:], P[:i + 1]])[::-1]
    if len(B) > len(A):
        A, B = B[::-1], A[::-1]
    if len(B) < 2:
        return A
    k = cKDTree(B).query(A)[1]
    best = np.full(len(A), np.inf)
    Q = np.empty_like(A)
    for s in (k - 1, k):
        s = np.clip(s, 0, len(B) - 2)
        a, b = B[s], B[s + 1]
        d = b - a
        L2 = np.maximum((d * d).sum(1), 1e-30)
        t = np.clip(((A - a) * d).sum(1) / L2, 0, 1)
        q = a + t[:, None] * d
        dist = np.hypot(*(A - q).T)
        m = dist < best
        best[m], Q[m] = dist[m], q[m]
    C = 0.5 * (A + Q)
    keep = np.r_[True, np.hypot(*np.diff(C, axis=0).T) > 1e-6]
    return C[keep]


def _outline_caps(P: np.ndarray, ports: list[tuple[np.ndarray, float]]) -> list[int]:
    """Indices of the two end-cap edges of an open waveguide outline: the edges centred on an optical port (within
    10 nm, length = port width within 10 %); without two such edges, edges 0.05-2 um long turning about 90 deg the
    same way at both ends (a U-turn; a 1 nm grid step turns +90 then -90)."""
    E = np.roll(P, -1, 0) - P
    L = np.hypot(*E.T)
    mid = P + E / 2
    caps = [k for k in range(len(P)) if any(np.hypot(*(mid[k] - c)) < 0.01 and abs(L[k] - w) <= 0.1 * w
                                            for c, w in ports)]
    if len(caps) == 2:
        return caps
    ang = np.arctan2(E[:, 1], E[:, 0])
    th = np.degrees((ang - np.roll(ang, 1) + np.pi) % (2 * np.pi) - np.pi)
    return [k for k in range(len(P)) if 0.05 <= L[k] <= 2.0 and abs(abs(th[k]) - 90) < 15
            and abs(abs(th[(k + 1) % len(P)]) - 90) < 15 and th[k] * th[(k + 1) % len(P)] > 0]


def smooth_turn_limit_deg(min_radius_um: float, dbu: float) -> float:
    """Default tangent-break limit: sqrt(8 g / R_min) rad. A bend of radius R_min turning theta departs from its
    corner by about R_min theta^2 / 8, so below this turn it is under the drawing grid g and is one vertex anyway;
    curves sampled at chord sagitta <= g turn at most this much per vertex (6 um, 1 nm grid: 2.09 deg)."""
    return math.degrees(math.sqrt(8 * dbu / min_radius_um))


def smooth_report(top, min_radius_um: float | None = None, cfg: dict | None = None) -> tuple[list[str], list[str]]:
    """Return (issues, table): centre-line smoothness of the routed waveguides named by checks.yaml bends.smooth
    (`cells` regex on the cell name; optional max_turn_deg, window_um (default R_min / 3: inside the minimum-radius
    arc of a 90 deg Euler bend, p 0.5, and a chord sagitta of R_min / 72, far above the grid), radius_tolerance).
    Per cell with WG polygons:
    the centre line is rebuilt from each merged outline (split at its two port caps, side vertices paired with the
    nearest point on the other side); then
      tangent break  a vertex turning more than max_turn_deg (default smooth_turn_limit_deg) plus the grid-noise
                     bound of its two segments (asin(2 d / a) + asin(2 d / b), d = dbu / sqrt 2: outline vertices are
                     rounded to the grid)
      radius         circle through the centre-line points at -w/2, 0, +w/2 arc length (w = window_um) around each
                     vertex below the project minimum x (1 - radius_tolerance).
    Cell floors: a bends.exceptions entry with a `cell` regex and no `path` replaces the project minimum for the
    matching cells (lowest floor when several match); their tangent-break limit and default window follow that floor,
    so a measured tight S-bend is still checked for kinks and for a radius below its own floor.
    Not configured: nothing checked (other chips are unaffected)."""
    cfg = cfg if cfg is not None else check_config()
    sc = (cfg.get("bends") or {}).get("smooth")
    if not sc:
        return [], []
    thr = float(min_radius_um) if min_radius_um is not None else project_min_radius_um(cfg)
    ly = top.kcl.layout
    dbu = ly.dbu
    wli = ly.find_layer(*layer("WG"))
    rx = re.compile(sc["cells"])
    floors = [(re.compile(e["cell"]), float(e["min_radius_um"])) for e in (cfg.get("bends") or {}).get("exceptions") or []
              if e.get("cell") and not e.get("path") and e.get("min_radius_um") is not None]

    def cell_limits(name: str) -> tuple[float, float, float]:
        fl = [r for c_rx, r in floors if c_rx.search(name)]
        t = min(fl) if fl else thr
        lm = float(sc["max_turn_deg"]) if sc.get("max_turn_deg") is not None else smooth_turn_limit_deg(t, dbu)
        return t, lm, float(sc.get("window_um", t / 3))

    lim = float(sc["max_turn_deg"]) if sc.get("max_turn_deg") is not None else smooth_turn_limit_deg(thr, dbu)
    win = float(sc.get("window_um", thr / 3))
    n_floor = 0
    rtol = float(sc.get("radius_tolerance", 0.0))
    delta = dbu / math.sqrt(2)
    issues: list[str] = []
    n_cells = n_vert = 0
    worst_turn, worst_rad = (0.0, "", None), (math.inf, "", None)
    if wli is None:
        return [], ["smooth: no WG layer"]
    placed: dict[int, tuple[kdb.ICplxTrans, str]] = {}
    for c, t, path in _walk(top, lambda ci: rx.search(ly.cell(ci).name) is not None):
        ci = c.cell_index()
        if rx.search(c.name) and ci not in placed:
            placed[ci] = (t, "/".join(path) or "<top>")
    for ci, (t, pname) in placed.items():
        cell = ly.cell(ci)
        if cell.shapes(wli).is_empty():
            continue
        kc = top.kcl[ci]
        ports = [(np.array([p.dcenter[0], p.dcenter[1]], float), float(p.dwidth)) for p in kc.ports
                 if p.port_type in OPTICAL_TYPES]
        dt = _dtrans(t, dbu)
        n_cells += 1
        c_thr, c_lim, c_win = cell_limits(cell.name)
        n_floor += c_thr != thr
        for poly in kdb.Region(cell.shapes(wli)).merged().each():
            P = np.array([(q.x * dbu, q.y * dbu) for q in poly.each_point_hull()], float)
            caps = _outline_caps(P, ports)
            if len(caps) != 2:
                q = dt * kdb.DPoint(*P[0])
                issues.append(f"smooth: outline of {cell.name} @ {pname} is not one open waveguide ({len(caps)} end "
                              f"caps found) at {_px(q.x, q.y)}: centre line not traced")
                continue
            C = _outline_centre_line(P, caps)
            if len(C) < 3:
                continue
            d = np.diff(C, axis=0)
            seg = np.hypot(*d.T)
            ang = np.arctan2(d[:, 1], d[:, 0])
            turn = np.degrees(np.abs((np.diff(ang) + np.pi) % (2 * np.pi) - np.pi))
            noise = np.degrees(np.arcsin(np.minimum(1, 2 * delta / seg[:-1])) +
                               np.arcsin(np.minimum(1, 2 * delta / seg[1:])))
            n_vert += len(turn)
            bad = np.nonzero(turn > c_lim + noise)[0]
            k = int(np.argmax(turn - noise))
            if turn[k] - noise[k] > worst_turn[0]:
                worst_turn = (float(turn[k] - noise[k]), cell.name, C[k + 1])
            if len(bad):
                b = bad[np.argmax(turn[bad])]
                q = dt * kdb.DPoint(*C[b + 1])
                issues.append(f"tangent break: {len(bad)} vertices turn above {c_lim:.2f} deg (+ grid noise), max "
                              f"{turn[b]:.2f} deg at {_px(q.x, q.y)} in {cell.name} @ {pname}")
            s = np.r_[0.0, np.cumsum(seg)]
            inner = (s - c_win / 2 >= 0) & (s + c_win / 2 <= s[-1])
            if inner.any():
                si = s[inner]
                Pm = np.column_stack([np.interp(si - c_win / 2, s, C[:, 0]), np.interp(si - c_win / 2, s, C[:, 1])])
                Pp = np.column_stack([np.interp(si + c_win / 2, s, C[:, 0]), np.interp(si + c_win / 2, s, C[:, 1])])
                P0 = C[inner]
                cr = np.abs((P0 - Pm)[:, 0] * (Pp - Pm)[:, 1] - (P0 - Pm)[:, 1] * (Pp - Pm)[:, 0])
                R = np.where(cr > 1e-15, np.hypot(*(P0 - Pm).T) * np.hypot(*(Pp - P0).T) * np.hypot(*(Pm - Pp).T)
                             / (2 * np.maximum(cr, 1e-15)), np.inf)
                k = int(np.argmin(R))
                if R[k] < worst_rad[0]:
                    worst_rad = (float(R[k]), cell.name, P0[k])
                low = np.nonzero(R < c_thr * (1 - rtol))[0]
                if len(low):
                    q = dt * kdb.DPoint(*P0[low[np.argmin(R[low])]])
                    issues.append(f"centre-line radius below {c_thr:.2f} um: {R[low].min():.3f} um over {c_win:g} um "
                                  f"({len(low)} vertices) at {_px(q.x, q.y)} in {cell.name} @ {pname}")
    table = [f"smooth: {n_cells} cells matching {sc['cells']!r}, {n_vert} centre-line vertices; tangent-break limit "
             f"{lim:.2f} deg per vertex (+ grid noise, dbu {dbu:g} um); radius window {win:g} um, minimum "
             f"{thr:g} um x (1 - {rtol:g}); {n_floor} cells at an exception floor",
             f"smooth: largest vertex turn above grid noise {worst_turn[0]:.3f} deg ({worst_turn[1]}); smallest "
             f"centre-line radius {worst_rad[0]:.3f} um ({worst_rad[1]})"]
    return issues, table


# --- (e) optical continuity -----------------------------------------------------------------------------------
def optical_continuity(top, containers: str | None = None, eps_um: float = EPS_UM,
                       cfg: dict | None = None) -> tuple[list[str], list[str]]:
    """Return (issues, info). For every child cell of a container with optical ports: each optical port must have WG
    under it just inside the cell (probe EPS_UM inward from the port face; mated ports are probed from both sides,
    one per instance), and a passive cell (no electrical ports) with exactly two optical ports (straight, bend, route)
    must carry both ports on one connected WG polygon (a missing or broken WG polygon between kept ports is caught).
    Devices with electrical ports (a balanced PD pair has two separate input guides) are probed per port only, as
    are 3+ port cells unless config/checks.yaml ports.port_groups names them: {cell: regex, groups: [[o1, o2], [o3]],
    separate: false, reason}: the ports of each group must lie on one connected WG polygon; with separate: true,
    ports of different groups must not share one."""
    cfg = cfg if cfg is not None else check_config()
    containers = containers or containers_regex(cfg)
    pgs = [(re.compile(e["cell"]), [list(g) for g in e["groups"]], bool(e.get("separate", False)), e)
           for e in ((cfg.get("ports") or {}).get("port_groups") or [])]
    pg_used = [0] * len(pgs)
    ly = top.kcl.layout
    dbu = ly.dbu
    wli = ly.find_layer(*layer("WG"))
    issues: list[str] = []
    seen: dict[int, list[str]] = {}
    first: dict[int, kdb.DCplxTrans] = {}
    for cont, placements in _containers(top, containers):
        for inst in cont.insts:
            ci = inst.cell.cell_index()
            if not any(p.port_type in OPTICAL_TYPES for p in top.kcl[ci].ports):
                continue
            seen.setdefault(ci, []).append(f"{cont.name[:30]}/{inst.name}")
            first.setdefault(ci, placements[0] * inst.dcplx_trans)
    n_ports = n_two = 0
    for ci, names in seen.items():
        kc = top.kcl[ci]
        reg = kdb.Region(ly.cell(ci).begin_shapes_rec(wli)).merged() if wli is not None else kdb.Region()
        polys = list(reg.each())
        hit: dict[str, int | None] = {}
        for p in kc.ports:
            if p.port_type not in OPTICAL_TYPES:
                continue
            n_ports += 1
            t = p.dcplx_trans
            d = kdb.DVector(math.cos(math.radians(t.angle)), math.sin(math.radians(t.angle)))
            q = t.disp.to_p() - d * eps_um
            qi = kdb.Point(round(q.x / dbu), round(q.y / dbu))
            hit[p.name] = next((k for k, poly in enumerate(polys) if poly.bbox().contains(qi) and poly.inside(qi)),
                               None)
            if hit[p.name] is None:
                w = first[ci] * t.disp.to_p()
                issues.append(f"optical port without WG: {names[0]}.{p.name} at {_px(w.x, w.y)} "
                              f"({kc.name[:50]}{f', +{len(names) - 1} instances' if len(names) > 1 else ''})")
        passive = not any(p.port_type in ELECTRICAL_TYPES for p in kc.ports)
        if len(hit) == 2 and None not in hit.values() and passive:
            n_two += 1
            if len(set(hit.values())) > 1:
                w = first[ci] * kc.dbbox().center()
                issues.append(f"optical WG broken: {names[0]} ports {sorted(hit)} lie on {len(set(hit.values()))} "
                              f"unconnected WG pieces ({len(polys)} pieces in the cell) near {_px(w.x, w.y)} "
                              f"({kc.name[:50]}{f', +{len(names) - 1} instances' if len(names) > 1 else ''})")
        for k, (rc, groups, sep, e) in enumerate(pgs):
            if not rc.search(kc.name):
                continue
            pg_used[k] += 1
            w = first[ci] * kc.dbbox().center()
            more = f", +{len(names) - 1} instances" if len(names) > 1 else ""
            gpolys: list[set[int]] = []
            for g in groups:
                miss = [pn for pn in g if pn not in hit]
                if miss:
                    issues.append(f"optical port group: {names[0]} ({kc.name[:50]}) has no optical port {miss} of "
                                  f"group {g} (ports.port_groups[{k}] cell {e['cell']!r})")
                hs = {hit[pn] for pn in g if hit.get(pn) is not None}
                gpolys.append(hs)
                if len(hs) > 1:
                    issues.append(f"optical port group broken: {names[0]} group {g} lies on {len(hs)} unconnected "
                                  f"WG pieces ({len(polys)} pieces in the cell) near {_px(w.x, w.y)} "
                                  f"({kc.name[:50]}{more})")
            if sep:
                for i in range(len(groups)):
                    for j in range(i + 1, len(groups)):
                        if gpolys[i] & gpolys[j]:
                            issues.append(f"optical port groups joined: {names[0]} groups {groups[i]} and "
                                          f"{groups[j]} share one WG piece (separate: true) near {_px(w.x, w.y)} "
                                          f"({kc.name[:50]}{more})")
    info = [f"optical continuity: {len(seen)} child cells with optical ports, {n_ports} ports probed for WG "
            f"{eps_um:g} um inside the face, {n_two} passive two-port cells checked for one connected WG piece, "
            f"{sum(pg_used)} cells checked against ports.port_groups; other devices and 3+ port cells are probed per "
            f"port only"]
    for k, (_, _, _, e) in enumerate(pgs):
        info.append(f"exception port_groups[{k}] cell {e['cell']!r}: used {pg_used[k]}x")
        if not pg_used[k]:
            info.append(f"WARNING exception port_groups[{k}] cell {e['cell']!r} matched nothing (stale entry?)")
    return issues, info


# --- runner ------------------------------------------------------------------------------------------------------
FAIL_KEYS = ("wg", "optical", "metal", "ports", "bends", "conn", "nets", "etch", "active")


def run(top, only=FAIL_KEYS, containers=None, min_radius=None,
        tol=0.005, verbose=True, flat_names=False, joins=None, cfg=None) -> dict[str, list[str]]:
    """Run the checks; res[k] for k in FAIL_KEYS are issues (any = fail), *_info / bend_table are info. Validates
    config/layers.yaml and the checks config first (ValueError naming the file and the entry)."""
    validate_layers()
    where = "checks config (passed in)" if cfg is not None else str(active().config_dir / "checks.yaml")
    cfg = cfg if cfg is not None else check_config()
    validate_check_config(cfg, where, need_containers=not containers)
    containers = containers or containers_regex(cfg, where)
    unknown = [k for k in only if k not in FAIL_KEYS]
    if unknown:
        raise ValueError(f"--only: unknown check class {unknown} (classes {list(FAIL_KEYS)})")
    if "active" in only and set(only) != set(FAIL_KEYS) and (cfg.get("active") or {}).get("devices") is None:
        raise ValueError(f"{where}: --only active needs an active.devices list (cell patterns with their contact / "
                         "heater layers; [] for a chip without active devices)")
    res: dict[str, list[str]] = {}
    try:
        if "wg" in only:
            res["wg"] = wg_overlaps(top, containers, tol_um=tol)
            res["wg"] += core_cuts(top, (cfg.get("conn") or {}).get("layers") or ["WG"])
        if "optical" in only:
            res["optical"], res["optical_info"] = optical_continuity(top, containers, cfg=cfg)
        if "metal" in only:
            _ctx(top, flat_names)
            res["metal"], res["metal_info"] = metal_shorts(top, flat_names, joins, cfg, containers)
        if "ports" in only:
            res["ports"], res["ports_info"] = unconnected_ports(top, containers, cfg=cfg)
        if "bends" in only:
            res["bends"], res["bend_table"] = bend_report(top, min_radius, cfg)
            si, st = smooth_report(top, min_radius, cfg)
            res["bends"] += si
            res["bend_table"] += st
        if "conn" in only:
            from .lvs_conn import optical_report

            res["conn"], res["conn_info"] = optical_report(top, cfg)
        if "nets" in only:
            from .lvs_conn import net_report

            res["nets"], res["nets_info"] = net_report(top, cfg, flat_names)
        if "etch" in only:
            res["etch"], res["etch_info"] = etch_report(top, cfg)
            hi, hw = polygon_holes(top, (cfg.get("conn") or {}).get("layers") or ["WG"])
            res["etch"] += hi
            res["etch_info"] += hw
        if "active" in only:
            res["active"], res["active_info"] = active_report(top, cfg)
    finally:
        _CTX.clear()
    if verbose:
        for k, v in res.items():
            print(f"[{k}] {len(v)}")
            for line in v:
                print("   ", line)
    return res


def failed(res: dict[str, list[str]]) -> bool:
    return any(res.get(k) for k in FAIL_KEYS)


# --- self test -----------------------------------------------------------------------------------------------
# Self-test chip config: gdsfactory generic layer numbers for the layers the cases draw, the custom NET_LABEL text
# layer, generic conductor stack (M3 > M2 > M1, VIA1 / VIA2; HEATER a resistor) and a 50 um bend minimum.
SELFTEST_LAYERS = {
    "WG": [1, 0], "HEATER": [47, 0], "M1": [41, 0], "VIA1": [44, 0], "M2": [45, 0], "VIA2": [43, 0], "M3": [49, 0],
    "PADOPEN": [46, 0], "TEXT": [66, 0], "NET_LABEL": [90, 0]}
SELFTEST_MIN_RADIUS_UM = 50.0


def write_selftest_config(chip_dir: Path, layers: dict | None = None, connectivity: dict | None = None,
                          nets: list | None = None) -> Path:
    """A throw-away chip folder for the self-test: config/{layers,checks,scale}.yaml (layer map and connectivity
    default to SELFTEST_LAYERS and the generic stack); nets: also config/lvs.yaml (registry source netlist) and a
    netlist.yaml whose `nets:` is this list."""
    cfg = chip_dir / "config"
    cfg.mkdir(parents=True, exist_ok=True)
    (cfg / "layers.yaml").write_text(yaml.safe_dump({
        "layers": {k: {"layer": list(v)} for k, v in (layers or SELFTEST_LAYERS).items()},
        "connectivity": connectivity or {"conductors": ["M3", "M2", "M1"],
                                         "vias": [["M1", "VIA1", "M2"], ["M2", "VIA2", "M3"]]}}))
    (cfg / "checks.yaml").write_text(yaml.safe_dump({
        "containers": "^ss_", "bends": {"min_radius_um": SELFTEST_MIN_RADIUS_UM}}))
    (cfg / "scale.yaml").write_text(yaml.safe_dump({"um_per_px": 1.0, "image_px": {"width": 2000, "height": 2000}}))
    if nets is not None:
        (cfg / "lvs.yaml").write_text(yaml.safe_dump({"registry": {"source": "netlist", "path": "netlist.yaml"}}))
        (chip_dir / "netlist.yaml").write_text(yaml.safe_dump({"schema": "pic-netlist/1", "nets": nets}))
    return chip_dir


def selftest() -> bool:
    """Known-bad and known-good layouts for every rule; GDS files and the self-test config go to a temporary
    directory (removed afterwards). The previously active chip config is restored."""
    import tempfile

    prev = chipcfg._ACTIVE
    try:
        with tempfile.TemporaryDirectory(prefix="checks_selftest_") as tmp:
            chipcfg.use(write_selftest_config(Path(tmp) / "chip"))
            return _selftest(Path(tmp))
    finally:
        chipcfg._ACTIVE = prev


def _selftest(root: Path) -> bool:
    import copy

    gf = _gf()
    xs = "strip"
    cfg0 = {"containers": "^ss_",
            "bends": {"min_radius_um": SELFTEST_MIN_RADIUS_UM, "geometry_tolerance": 0.07, "exceptions": []},
            "ports": {},
            "metal": {"min_spacing_um": 1.0, "heater_contact_cluster_um": 2.0}}
    built = [0]

    def cfg_with(**sections) -> dict:
        c = copy.deepcopy(cfg0)
        for sec, d in sections.items():
            c.setdefault(sec, {}).update(d)
        return c

    def two_routes(cross: bool):
        """Route A runs west -> east at y = 50; route B runs south -> north at x = 100 (crossing A) or at
        x = 260 (clear of A)."""
        c = gf.Component(f"ss_selftest_wg_{'bad' if cross else 'good'}")
        st = gf.components.straight(length=5)
        bx = 100 if cross else 260
        a1, b1, a2, b2 = (c << st for _ in range(4))
        a1.dmove((0, 50))
        b1.drotate(180)
        b1.dmove((205, 50))
        a2.drotate(90)
        a2.dmove((bx, -60))
        b2.drotate(-90)
        b2.dmove((bx, 165))
        gf.routing.route_single(c, a1.ports["o2"], b1.ports["o2"], cross_section=xs)
        gf.routing.route_single(c, a2.ports["o2"], b2.ports["o2"], cross_section=xs)
        for n, i in (("in1", a1), ("in2", a2), ("out1", b1), ("out2", b2)):
            c.add_port(n, port=i.ports["o1"])
        return c

    def metal(short: bool):
        c = gf.Component(f"ss_selftest_metal_{'bad' if short else 'good'}")
        c.add_polygon([(0, -5), (200, -5), (200, 5), (0, 5)], layer=layer("M3"))
        lv = layer("M3") if short else layer("M2")
        c.add_polygon([(95, -100), (105, -100), (105, 100), (95, 100)], layer=lv)
        net_label(c, "netA", (2, 0))
        net_label(c, "netB", (100, -98))
        return c

    def copies(touch: bool):
        """One labeled cell (nets sig, gnd on separate M3 bars) instanced twice (u1 named, second unnamed ->
        `<cell>#0`), plus a bare label `top_net` on the container's own metal. touch: the second copy is mirrored
        and shifted so its sig bar overlaps u1's sig bar (same bare name: invisible with flat names)."""
        u = gf.Component(f"selftest_metal_unit_{'bad' if touch else 'good'}")
        u.add_polygon([(0, 0), (100, 0), (100, 10), (0, 10)], layer=layer("M3"))
        u.add_polygon([(0, 30), (100, 30), (100, 40), (0, 40)], layer=layer("M3"))
        net_label(u, "sig", (2, 5))
        net_label(u, "gnd", (2, 35))
        c = gf.Component(f"ss_selftest_copies_{'bad' if touch else 'good'}")
        c.add_ref(u, name="u1")
        r2 = c << u
        if touch:
            r2.dmirror_y()
            r2.dmove((95, 10))  # sig bar x 95..195, y 0..10 overlaps u1 sig at x 95..100; gnd bar y -30..-20 clear
        else:
            r2.dmove((0, 100))
        c.add_polygon([(0, -40), (20, -40), (20, -30), (0, -30)], layer=layer("M3"))
        net_label(c, "top_net", (2, -35))
        return c

    def run_gds(c, tag: str, **kw):
        p = root / f"selftest_{tag}.gds"
        c.write_gds(p, with_metadata=True)
        built[0] += 1
        c.name = f"{c.name}__built{built[0]}"  # the in-memory cell steps aside: the imported copy keeps its name
        kw.setdefault("joins", [])  # selftest never reads config net_joins
        kw.setdefault("cfg", cfg0)
        return run(load(p), verbose=False, **kw)

    def joined(trace: bool, tag: str):
        """Two copies (pa, pb) of a pad cell labelled `e`, at x 0 and 300; trace: an M2 strap between them."""
        u = gf.Component(f"selftest_join_pad_{tag}")
        u.add_polygon([(0, 0), (50, 0), (50, 50), (0, 50)], layer=layer("M3"))
        net_label(u, "e", (25, 25))
        c = gf.Component(f"ss_selftest_join_{tag}")
        c.add_ref(u, name="pa")
        c.add_ref(u, name="pb").dmove((300, 0))
        if trace:
            c.add_polygon([(40, 20), (310, 20), (310, 30), (40, 30)], layer=layer("M3"))
        return c

    def stacked(suffix: bool):
        """M3 field (label `fld`) over an M2 trace (no via) that runs out to an M2 end labelled `sig`; the trace is
        labelled again under the field: `sig@M2` binds to the M2 (clean); bare `sig` binds to the M3 field (short
        fld/sig and split of sig)."""
        c = gf.Component(f"ss_selftest_stacked_{'sfx' if suffix else 'bare'}")
        c.add_polygon([(0, 0), (100, 0), (100, 100), (0, 100)], layer=layer("M3"))
        c.add_polygon([(40, 45), (200, 45), (200, 55), (40, 55)], layer=layer("M2"))
        net_label(c, "fld", (10, 10))
        net_label(c, "sig", (50, 50), layer_name="M2" if suffix else None)
        net_label(c, "sig", (195, 50))
        return c

    def tab_pad(via: bool, sfx: str = ""):
        """H1 class: a device whose M2 tab (port e1) ends under a bond pad's M3 (with PADOPEN) in a sibling cell;
        nothing labelled. via: a VIA2 at the overlap closes the joint."""
        tag = ("via" if via else "novia") + sfx
        dev = gf.Component(f"selftest_tab_dev_{tag}")
        dev.add_polygon([(0, 0), (60, 0), (60, 6), (0, 6)], layer=layer("M2"))
        dev.add_port("e1", center=(60, 3), width=6, orientation=0, layer=layer("M2"), port_type="electrical")
        pad = gf.Component(f"selftest_tab_pad_{tag}")
        pad.add_polygon([(0, 0), (50, 0), (50, 50), (0, 50)], layer=layer("M3"))
        pad.add_polygon([(5, 5), (45, 5), (45, 45), (5, 45)], layer=layer("PADOPEN"))
        pad.add_port("e1", center=(0, 25), width=50, orientation=180, layer=layer("M3"), port_type="electrical")
        c = gf.Component(f"ss_selftest_tab_{tag}")
        c.add_ref(dev, name="tuner").dmove((-40, 22))  # tab x -40..20 ends 20 um under the pad (x 0..50)
        c.add_ref(pad, name="pad")
        if via:
            c.add_polygon([(5, 23), (15, 23), (15, 27), (5, 27)], layer=layer("VIA2"))
        return c

    def bond(c, x0: float, y0: float) -> None:
        """A bond site drawn in c: M3 square with PADOPEN and a VIA2 down to the M2 trace at (x0..x0+10, y0..y0+4)."""
        c.add_polygon([(x0, y0 - 3), (x0 + 10, y0 - 3), (x0 + 10, y0 + 7), (x0, y0 + 7)], layer=layer("M3"))
        c.add_polygon([(x0 + 2, y0 - 1), (x0 + 8, y0 - 1), (x0 + 8, y0 + 5), (x0 + 2, y0 + 5)], layer=layer("PADOPEN"))
        c.add_polygon([(x0 + 3, y0 + 1), (x0 + 7, y0 + 1), (x0 + 7, y0 + 3), (x0 + 3, y0 + 3)], layer=layer("VIA2"))

    def dev_pair(strap: bool, name: str = "dev2"):
        """A device with two separate M2 tabs (ports e1, e2: e.g. heater ends); the parent continues each tab with an
        M2 trace to a bond site. strap: an M2 strap joins the two traces (device short, no labels anywhere)."""
        tag = "strap" if strap else "clean"
        dev = gf.Component(f"selftest_{name}_{tag}")
        for k, y in ((1, 0), (2, 20)):
            dev.add_polygon([(0, y), (10, y), (10, y + 4), (0, y + 4)], layer=layer("M2"))
            dev.add_port(f"e{k}", center=(10, y + 2), width=4, orientation=0, layer=layer("M2"),
                         port_type="electrical")
        c = gf.Component(f"ss_selftest_{name}_{tag}")
        c.add_ref(dev, name="htr")
        for y in (0, 20):
            c.add_polygon([(10, y), (60, y), (60, y + 4), (10, y + 4)], layer=layer("M2"))
            bond(c, 60, y)
            c.add_polygon([(60, y), (70, y), (70, y + 4), (60, y + 4)], layer=layer("M2"))
        if strap:
            c.add_polygon([(50, 0), (54, 0), (54, 24), (50, 24)], layer=layer("M2"))
        return c

    def djoin_layout(sfx: str):
        """A device with two separate M2 strips (ports g1, g2: e.g. n-contacts on both sides of a mesa); g1 continues
        to a bond site, g2 to an unlabelled M2 field without a bond opening (one node only through the device)."""
        dev = gf.Component(f"selftest_dj_dev_{sfx}")
        for k, y in ((1, 0), (2, 30)):
            dev.add_polygon([(0, y), (10, y), (10, y + 4), (0, y + 4)], layer=layer("M2"))
            dev.add_port(f"g{k}", center=(10, y + 2), width=4, orientation=0, layer=layer("M2"),
                         port_type="electrical")
        c = gf.Component(f"ss_selftest_dj_{sfx}")
        c.add_ref(dev, name="soa")
        c.add_polygon([(10, 0), (60, 0), (60, 4), (10, 4)], layer=layer("M2"))
        bond(c, 60, 0)
        c.add_polygon([(60, 0), (70, 0), (70, 4), (60, 4)], layer=layer("M2"))
        c.add_polygon([(10, 28), (80, 28), (80, 60), (10, 60)], layer=layer("M2"))
        return c

    def floating(good: bool):
        """A device (two separate M2 tabs e1, e2) whose tabs continue through lead cells (wiring: one strip, ports at
        both ends); lead 1 ends on a bond site; lead 2 ends on a bond site (good) or on nothing (bad)."""
        tag = "good" if good else "bad"
        dev = gf.Component(f"selftest_fl_dev_{tag}")
        for k, y in ((1, 0), (2, 20)):
            dev.add_polygon([(0, y), (10, y), (10, y + 4), (0, y + 4)], layer=layer("M2"))
            dev.add_port(f"e{k}", center=(10, y + 2), width=4, orientation=0, layer=layer("M2"),
                         port_type="electrical")
        lead = gf.Component(f"selftest_fl_lead_{tag}")
        lead.add_polygon([(0, 0), (50, 0), (50, 4), (0, 4)], layer=layer("M2"))
        lead.add_port("e1", center=(0, 2), width=4, orientation=180, layer=layer("M2"), port_type="electrical")
        lead.add_port("e2", center=(50, 2), width=4, orientation=0, layer=layer("M2"), port_type="electrical")
        c = gf.Component(f"ss_selftest_fl_{tag}")
        c.add_ref(dev, name="htr")
        c.add_ref(lead, name="lead1").dmove((10, 0))
        c.add_ref(lead, name="lead2").dmove((10, 20))
        bond(c, 55, 0)
        if good:
            bond(c, 55, 20)
        return c

    def ushort(mode: str):
        """Two unlabelled bond pads (port e1 each). mode 'top' / 'frame' / 'joined': both pads inside one
        sub-container `frame`, bridged by M3 in the top / inside `frame` / in the top with a declared join; 'cross':
        each pad in its own sub-container (fa, fb), bridged by M3 in the top."""
        pad = gf.Component(f"selftest_us_pad_{mode}")
        pad.add_polygon([(0, 0), (50, 0), (50, 50), (0, 50)], layer=layer("M3"))
        pad.add_polygon([(5, 5), (45, 5), (45, 45), (5, 45)], layer=layer("PADOPEN"))
        pad.add_port("e1", center=(0, 25), width=50, orientation=180, layer=layer("M3"), port_type="electrical")
        c = gf.Component(f"ss_selftest_us_{mode}")
        bridge = [(40, 20), (110, 20), (110, 30), (40, 30)]
        if mode == "cross":
            for nm, dx in (("fa", 0), ("fb", 100)):
                f = gf.Component(f"ss_selftest_us_{mode}_{nm}")
                f.add_ref(pad, name="p")
                c.add_ref(f, name=nm).dmove((dx, 0))
        else:
            f = gf.Component(f"ss_selftest_us_{mode}_frame")
            f.add_ref(pad, name="pa")
            f.add_ref(pad, name="pb").dmove((100, 0))
            if mode == "frame":
                f.add_polygon(bridge, layer=layer("M3"))
            c.add_ref(f, name="frame")
        if mode != "frame":
            c.add_polygon(bridge, layer=layer("M3"))
        return c

    def wg_route(mode: str):
        """A passive two-port route cell (WG core 0.5 um, x 0..100) in a container, ports exported: 'good' one piece,
        'gap' a gap at x 40..60 (ports kept), 'short' the WG starts at x 5 (no WG at port o1)."""
        r = gf.Component(f"selftest_wgroute_{mode}")
        pieces = {"good": [(0, 100)], "gap": [(0, 40), (60, 100)], "short": [(5, 100)]}[mode]
        for a, b in pieces:
            r.add_polygon([(a, -0.25), (b, -0.25), (b, 0.25), (a, 0.25)], layer=layer("WG"))
        r.add_port("o1", center=(0, 0), width=0.5, orientation=180, layer=layer("WG"))
        r.add_port("o2", center=(100, 0), width=0.5, orientation=0, layer=layer("WG"))
        c = gf.Component(f"ss_selftest_wgc_{mode}")
        i = c.add_ref(r, name="route")
        c.add_port("in", port=i.ports["o1"])
        c.add_port("out", port=i.ports["o2"])
        return c

    def spacing(gap: float):
        c = gf.Component(f"ss_selftest_spacing_{gap:g}".replace(".", "p"))
        c.add_polygon([(0, 0), (50, 0), (50, 10), (0, 10)], layer=layer("M3"))
        c.add_polygon([(50 + gap, 0), (100, 0), (100, 10), (50 + gap, 10)], layer=layer("M3"))
        return c

    def heater(both: bool):
        """HEATER strip x 0..100 with M2 contact pads over both ends; VIA1 at both ends or only at the west end."""
        c = gf.Component(f"ss_selftest_heater_{'ok' if both else 'one'}")
        c.add_polygon([(0, 0), (100, 0), (100, 5), (0, 5)], layer=layer("HEATER"))
        for x0 in (0, 90):
            c.add_polygon([(x0, 0), (x0 + 10, 0), (x0 + 10, 5), (x0, 5)], layer=layer("M2"))
        for x0 in ((0, 90) if both else (0,)):
            c.add_polygon([(x0 + 3, 1), (x0 + 7, 1), (x0 + 7, 4), (x0 + 3, 4)], layer=layer("VIA1"))
        return c

    arcs: dict[float, object] = {}

    def tight_arc(radius: float):
        """A WG arc copied as bare polygons into a cell with no info (radius unknown to the checker)."""
        if radius in arcs:
            return arcs[radius]
        arc = gf.path.extrude(gf.path.arc(radius=radius, angle=90, npoints=91), cross_section=xs)
        cc = gf.Component(f"selftest_noinfo_arc_R{radius:g}")
        li = cc.kcl.layout.layer(*layer("WG"))
        cc.kdb_cell.shapes(li).insert(kdb.Region(arc.kdb_cell.begin_shapes_rec(li)))
        c = arcs[radius] = gf.Component(f"ss_selftest_noinfo_bend_R{radius:g}")
        c.add_ref(cc, name="arc")
        return c

    ok = True
    n_cases = [0]

    def verdict(tag: str, good: bool, detail: str, lines=()) -> None:
        nonlocal ok
        ok &= good
        n_cases[0] += 1
        print(f"selftest {tag}: {detail} {'PASS' if good else 'FAIL'}")
        for line in lines:
            print("   ", line)

    def n_of(r: dict, key: str, word: str) -> int:
        return sum(word in s for s in r.get(key, []))

    for tag, comp, expect in (("wg_bad", two_routes(True), True), ("wg_good", two_routes(False), False)):
        r = run_gds(comp, tag, min_radius=5)
        got = bool(r["wg"])
        verdict(tag, got == expect, f"wg overlaps {len(r['wg'])} (expect {'>0' if expect else '0'})", r["wg"][:4])
    # cut cores: two guides whose end faces lie `cut` um apart fail up to 10 nm; design gaps, butted cells and a
    # rounding notch between two abutting faces pass; one cut arm of a loop fails too (its ends still hang together)
    def core_cut(tag: str, mode: str, cut: float):
        c = gf.Component(f"ss_selftest_core_{tag}")
        a, b = (gf.Component(f"selftest_core_{tag}_{k}") for k in "ab")
        h = 0.177  # half width of a 0.5 um guide at 45 deg, on grid
        pa = [(0, -0.25), (10, -0.25), (10, 0.25), (0, 0.25)]
        pb = [(10 + cut, -0.25), (20, -0.25), (20, 0.25), (10 + cut, 0.25)]
        if mode == "deg45":  # faces along (-1, 1); the second guide starts 1 grid step east: gap cut / sqrt(2)
            pa = [(h, -h), (10 + h, 10 - h), (10 - h, 10 + h), (-h, h)]
            pb = [(x + 10 + cut, y + 10) for x, y in pa]
        elif mode == "coupler":  # two parallel guides, gap `cut`
            pb = [(x, y + 0.5 + cut) for x, y in pa]
        elif mode == "notch":  # the faces touch at the lower corner side and open to `cut` at the upper one
            pb = [(10, -0.25), (20, -0.25), (20, 0.25), (10 + cut, 0.25), (10, 0)]
        a.add_polygon(pa, layer=layer("WG"))
        b.add_polygon(pb, layer=layer("WG"))
        if mode == "loop":  # a second arm joins both guides: one merged piece in spite of the cut
            for x0, y0, x1, y1 in ((0, 0.25, 0.5, 10), (19.5, 0.25, 20, 10), (0, 10, 20, 10.5)):
                b.add_polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer=layer("WG"))
        c.add_ref(a, name="a")
        c.add_ref(b, name="b")
        return c

    for tag, mode, cut, gap in (("cut_1nm", "straight", 0.001, "1.0 nm"), ("cut_45deg_1nm", "deg45", 0.001, "0.7 nm"),
                                ("cut_9nm", "straight", 0.009, "9.0 nm"), ("cut_10nm", "straight", 0.01, "10.0 nm"),
                                ("cut_loop_1nm", "loop", 0.001, "1.0 nm"), ("coupler_100nm", "coupler", 0.1, ""),
                                ("butted", "straight", 0.0, ""), ("notch_2nm", "notch", 0.002, "")):
        r = run_gds(core_cut(tag, mode, cut), f"core_{tag}", only=("wg",))
        exp = int(bool(gap))
        where = "px(10,1990)" if mode == "deg45" else "px(10,2000)"
        good = len(r["wg"]) == exp and all(f"gap {gap}" in s and where in s for s in r["wg"])
        verdict(f"wg_core_{tag}", good, f"core cuts {len(r['wg'])} (expect {exp}{', gap ' + gap if gap else ''})", r["wg"])
    for tag, comp, expect in (("metal_bad", metal(True), True), ("metal_good", metal(False), False)):
        r = run_gds(comp, tag)
        got = any("SHORT" in x for x in r["metal"])
        verdict(tag, got == expect, f"{r['metal'] or 'no short'} {r['metal_info'][0]}")
    for tag, comp, exp_short, exp_split in (("copies_good", copies(False), 0, 0), ("copies_bad", copies(True), 1, 0)):
        r = run_gds(comp, tag)
        n_short = n_of(r, "metal", "SHORT")
        n_split = n_of(r, "metal", "split")
        good = n_short == exp_short and n_split == exp_split and len(r["metal"]) == exp_short + exp_split
        if exp_short:
            good &= "'u1/sig'" in r["metal"][0] and "#0/sig'" in r["metal"][0]
        verdict(f"metal_{tag}", good, f"shorts {n_short} (expect {exp_short}), splits {n_split} (expect {exp_split})",
                r["metal"])
    jn = [("pa/e", "pb/e", "selftest strap")]
    for tag, trace, joins, exp_short, exp_split in (("join_drawn", True, jn, 0, 0), ("join_missing", False, jn, 0, 1),
                                                     ("join_undeclared", True, [], 1, 0)):
        r = run_gds(joined(trace, tag), tag, only=("metal",), joins=joins)
        n_short = n_of(r, "metal", "SHORT")
        n_split = n_of(r, "metal", "split")
        good = n_short == exp_short and n_split == exp_split and len(r["metal"]) == exp_short + exp_split
        verdict(f"metal_{tag}", good, f"shorts {n_short} (expect {exp_short}), splits {n_split} (expect {exp_split})",
                r["metal"])
    # stacked labels: `sig@M2` under an M3 field binds to the M2 trace; a bare label binds to the field (short)
    for tag, sfx, exp_short, exp_split in (("stacked_suffix", True, 0, 0), ("stacked_bare", False, 1, 1)):
        r = run_gds(stacked(sfx), tag, only=("metal",))
        n_short = n_of(r, "metal", "SHORT")
        n_split = n_of(r, "metal", "split")
        good = n_short == exp_short and n_split == exp_split and len(r["metal"]) == exp_short + exp_split
        verdict(f"metal_{tag}", good, f"shorts {n_short} (expect {exp_short}), splits {n_split} (expect {exp_split})",
                r["metal"])
    # unlabelled open (H1 class): M2 tab under an M3 pad, no via -> OPEN terminal; with VIA2 -> clean
    for tag, via, exp_open in (("tab_novia", False, 1), ("tab_via", True, 0)):
        r = run_gds(tab_pad(via), tag, only=("metal", "ports"))
        n_open = n_of(r, "metal", "OPEN")
        good = n_open == exp_open and len(r["metal"]) == exp_open and not r["ports"]
        if exp_open:
            good &= "tuner.e1" in r["metal"][0]
        verdict(f"metal_{tag}", good, f"open terminals {n_open} (expect {exp_open}); {r['ports_info'][0]}",
                r["metal"] + r["ports"])
    # electrical_open_allow: the same open terminal allowed by config -> clean (no OPEN, no FLOATING)
    r = run_gds(tab_pad(False, "_allowed"), "tab_novia_allowed", only=("metal", "ports"), cfg=cfg_with(
        ports={"electrical_open_allow": [{"pattern": r"^tuner\.e1$", "reason": "selftest"}]}))
    verdict("metal_open_allowlisted", not r["metal"] and not r["ports"], f"{len(r['metal'])} issues (expect 0)",
            r["metal"])
    # device short without labels: two device ports, separate inside the device, joined by the parent's metal
    for tag, strap, exp in (("dev_short", True, 1), ("dev_clean", False, 0)):
        r = run_gds(dev_pair(strap), tag, only=("metal",))
        n = n_of(r, "metal", "across device")
        verdict(f"metal_{tag}", n == exp and len(r["metal"]) == exp, f"device shorts {n} (expect {exp})", r["metal"])
    # device_same_net: the same strapped device declared one net by design -> clean
    r = run_gds(dev_pair(True, "dsn"), "dev_same_net", only=("metal",), cfg=cfg_with(metal={"device_same_net": [
        {"cell": "^selftest_dsn_", "path": "^htr$", "ports": "^e[12]$", "reason": "selftest"}]}))
    verdict("metal_device_same_net", not r["metal"], f"{len(r['metal'])} issues (expect 0)", r["metal"])
    # device_joins: g2 reaches a bond site only through the device (g1); without the join its island floats
    dj = {"device_joins": [{"cell": "^selftest_dj_dev", "path": "^soa$", "ports": ["g1", "g2"], "reason": "selftest"}]}
    for tag, cfg, exp in (("djoin_missing", cfg0, 1), ("djoin_declared", cfg_with(metal=dj), 0)):
        r = run_gds(djoin_layout(tag), tag, only=("metal",), cfg=cfg)
        n = n_of(r, "metal", "FLOATING")
        verdict(f"metal_{tag}", n == exp and len(r["metal"]) == exp, f"floating {n} (expect {exp})", r["metal"])
    # floating net: a device end reaches only a lead (wiring), no bond site / label / second device
    for tag, good_, exp in (("floating_bad", False, 1), ("floating_good", True, 0)):
        r = run_gds(floating(good_), tag, only=("metal",))
        n = n_of(r, "metal", "FLOATING")
        good = n == exp and len(r["metal"]) == exp and (not exp or "htr.e2" in r["metal"][0])
        verdict(f"metal_{tag}", good, f"floating {n} (expect {exp})", r["metal"])
    # unlabelled shorts between pads of different instances
    us_built = {}
    for mode, joins, exp in (("top", [], 1), ("frame", [], 0), ("joined", [("frame/pa.e1", "frame/pb.e1", "st")], 0),
                             ("cross", [], 1)):
        us_built[mode] = ushort(mode)
        r = run_gds(us_built[mode], f"ushort_{mode}", only=("metal",), joins=joins)
        n = n_of(r, "metal", "SHORT (unlabelled")
        verdict(f"metal_unlabelled_short_{mode}", n == exp and len(r["metal"]) == exp,
                f"unlabelled shorts {n} (expect {exp})", r["metal"])
    # the same strap checked with the sub-container alone as top: drawn by its owner, as inside the parent
    p = root / "selftest_ushort_frame.gds"
    for inst in us_built["frame"].insts:  # the in-memory sub-container steps aside for the import
        inst.cell.name = f"{inst.cell.name}__built"
    r = run(load(p, "ss_selftest_us_frame_frame"), only=("metal",), verbose=False, joins=[], cfg=cfg0)
    n = n_of(r, "metal", "SHORT (unlabelled")
    verdict("metal_unlabelled_short_frame_alone", n == 0 and not r["metal"],
            f"unlabelled shorts {n} (expect 0: same as inside the parent)", r["metal"])
    # spacing between two islands on one layer (bare shapes without ports or labels: floating pieces info-only here)
    bare = cfg_with(metal={"floating_metal": "info", "floating_metal_reason": "selftest: bare shapes"})
    for gap, exp in ((0.5, 1), (2.0, 0)):
        r = run_gds(spacing(gap), f"spacing_{gap:g}", only=("metal",), cfg=bare)
        n = n_of(r, "metal", "SPACING")
        verdict(f"metal_spacing_{gap:g}um", n == exp and len(r["metal"]) == exp, f"spacing issues {n} (expect {exp})",
                r["metal"])
    # heater contacts: VIA1 to M2 at both ends
    for tag, both, exp in (("heater_one_end", False, 1), ("heater_both_ends", True, 0)):
        r = run_gds(heater(both), tag, only=("metal",), cfg=bare)
        n = n_of(r, "metal", "HEATER contact")
        verdict(f"metal_{tag}", n == exp and len(r["metal"]) == exp, f"heater contact issues {n} (expect {exp})",
                r["metal"])
    # optical continuity: a WG gap between kept ports, a port without WG, a good route
    for mode, word, exp in (("good", "optical", 0), ("gap", "broken", 1), ("short", "without WG", 1)):
        r = run_gds(wg_route(mode), f"wgc_{mode}", only=("optical", "ports"))
        n = n_of(r, "optical", word)
        verdict(f"optical_continuity_{mode}", n == exp and len(r["optical"]) == exp and not r["ports"],
                f"{word} {n} (expect {exp})", r["optical"] + r["ports"])
    # bends without info: tight polygon arc (R 20) flagged by geometry; exception with a floor clears it
    r = run_gds(tight_arc(20.0), "noinfo_bend", only=("bends",))
    good = len(r["bends"]) == 1 and "geometry" in r["bends"][0]
    rr = float(r["bends"][0].split(": ")[1].split(" um")[0]) if r["bends"] else math.nan
    good &= 18.5 < rr < 20.5
    verdict("bends_noinfo_R20", good, f"{len(r['bends'])} violation(s) at {rr:.2f} um (expect 1 at ~20 um)",
            r["bends"])
    exc_cfg = cfg_with(bends={"exceptions": [
        {"path": "^arc$", "cell": "noinfo_arc", "min_radius_um": 15, "reason": "selftest exception"}]})
    r = run_gds(tight_arc(20.0), "noinfo_bend_exc", only=("bends",), cfg=exc_cfg)
    good = not r["bends"] and any(s.startswith("EXC") for s in r["bend_table"])
    verdict("bends_noinfo_R20_exception", good, f"{len(r['bends'])} violations (expect 0, row marked EXC)")
    exc_cfg["bends"]["exceptions"][0]["min_radius_um"] = 25
    r = run_gds(tight_arc(20.0), "noinfo_bend_floor", only=("bends",), cfg=exc_cfg)
    verdict("bends_noinfo_R20_below_floor", len(r["bends"]) == 1, f"{len(r['bends'])} violation (expect 1: floor 25)")
    exc_cfg["bends"]["exceptions"][0].update(min_radius_um=15, cell="^other_cell$")
    r = run_gds(tight_arc(20.0), "noinfo_bend_cellfilter", only=("bends",), cfg=exc_cfg)
    verdict("bends_noinfo_R20_cell_filter", len(r["bends"]) == 1,
            f"{len(r['bends'])} violation (expect 1: path matches, cell filter does not)")
    r = run_gds(tight_arc(200.0), "noinfo_bend_R200", only=("bends",))
    verdict("bends_noinfo_R200", not r["bends"], f"{len(r['bends'])} violations (expect 0)", r["bend_table"][:2])
    # centre-line smoothness (bends.smooth): an Euler-cornered route passes; a 10 deg corner is a tangent break; a
    # smooth Euler route at half the minimum radius is under-radius only; not configured -> not checked
    def smooth_route(mode: str, sfx: str = ""):
        if mode == "corner":
            pth = gf.Path(np.array([(0.0, 0.0), (200.0, 0.0), (400.0, 200 * math.tan(math.radians(10)))]))
        else:
            rr = SELFTEST_MIN_RADIUS_UM * (0.5 if mode == "tight" else 1.0)
            pth = gf.path.smooth(np.array([(0.0, 0.0), (300.0, 0.0), (300.0, 300.0), (600.0, 300.0)]), radius=rr,
                                 bend=gf.path.euler, p=0.5)
        r_c = gf.path.extrude(pth, width=0.5, layer=layer("WG"))
        r_c.name = f"selftest_smooth_route_{mode}{sfx}"
        c = gf.Component(f"ss_selftest_smooth_{mode}{sfx}")
        i = c.add_ref(r_c, name="r")
        c.add_port("a", port=i.ports["o1"])
        c.add_port("b", port=i.ports["o2"])
        return c

    sm_cfg = cfg_with(bends={"smooth": {"cells": "^selftest_smooth_route_", "radius_tolerance": 0.02}})
    for tag, exp_t, exp_r in (("euler", 0, 0), ("corner", 1, 1), ("tight", 0, 1)):
        r = run_gds(smooth_route(tag), f"smooth_{tag}", only=("bends",), cfg=sm_cfg)
        n_t, n_r = n_of(r, "bends", "tangent break"), n_of(r, "bends", "centre-line radius")
        traced = any("smooth: 1 cells" in s for s in r["bend_table"])
        verdict(f"bends_smooth_{tag}", n_t == exp_t and n_r == exp_r and traced,
                f"tangent breaks {n_t} (expect {exp_t}), under-radius {n_r} (expect {exp_r}), traced {traced}",
                [s for s in r["bends"] + r["bend_table"] if "smooth" in s or "tangent" in s or "centre-line" in s])
    fl_cfg = cfg_with(bends={"smooth": {"cells": "^selftest_smooth_route_", "radius_tolerance": 0.02}, "exceptions": [
        {"cell": "^selftest_smooth_route_(tight|corner)_fl", "min_radius_um": SELFTEST_MIN_RADIUS_UM * 0.4,
         "reason": "selftest floor"}]})
    for tag, exp_t, exp_r in (("tight", 0, 0), ("corner", 1, 1)):
        r = run_gds(smooth_route(tag, "_fl"), f"smooth_{tag}_floor", only=("bends", ), cfg=fl_cfg)
        n_t, n_r = n_of(r, "bends", "tangent break"), n_of(r, "bends", "centre-line radius")
        verdict(f"bends_smooth_{tag}_cell_floor", n_t == exp_t and n_r == exp_r,
                f"tangent breaks {n_t} (expect {exp_t}), under-radius {n_r} (expect {exp_r}) at a cell floor of 0.4 R_min",
                [s for s in r["bends"] + r["bend_table"] if "smooth" in s or "tangent" in s or "centre-line" in s])
    r = run_gds(smooth_route("corner", "_off"), "smooth_off", only=("bends",))
    verdict("bends_smooth_not_configured", not any("tangent" in s for s in r["bends"]) and not any(
        s.startswith("smooth") for s in r["bend_table"]), "no smooth findings or rows without bends.smooth")
    # ports + bends: a dangling MMI output and a tight route (gdsfactory info radius 5)
    def ports_bends(tag: str):
        c = gf.Component(f"ss_selftest_ports_bends_{tag}")
        m = c << gf.components.mmi1x2()
        s = c << gf.components.straight(length=10)
        s.dmove((60, 40))
        gf.routing.route_single(c, m.ports["o2"], s.ports["o1"], cross_section=xs, radius=5)
        c.add_port("in", port=m.ports["o1"])
        c.add_port("out", port=s.ports["o2"])
        return c

    r = run_gds(ports_bends("a"), "ports_bends")
    got_p = any(".o3" in x for x in r["ports"]) and len(r["ports"]) == 1
    verdict("ports", got_p, str(r["ports"]))
    verdict("bends (radius 5 route, info)", any("(info)" in b for b in r["bends"]), str(r["bends"][:1]))
    # optical allowlist: the dangling MMI output allowed by config
    r = run_gds(ports_bends("b"), "ports_allowlisted", only=("ports",), cfg=cfg_with(
        ports={"optical_open_allow": [{"pattern": r"/mmi1x2[^/]*\.o3$", "reason": "selftest"}]}))
    verdict("ports_optical_allowlisted", not r["ports"] and any("allowlisted" in s for s in r["ports_info"]),
            f"{len(r['ports'])} unmated (expect 0, listed as allowlisted)", r["ports"])
    # port widths: a 0.5 um straight mated to a 0.8 um straight; a container export wider than its child port
    def width_mate(mode: str):
        c = gf.Component(f"ss_selftest_wmate_{mode}")
        a = c.add_ref(gf.components.straight(length=10), name="a")
        b = c.add_ref(gf.components.straight(length=10, width=0.8 if mode == "mismatch" else 0.5), name="b")
        b.dmove((10, 0))
        c.add_port("in", port=a.ports["o1"])
        if mode == "export":
            c.add_port("out", center=(20, 0), width=0.8, orientation=0, layer=layer("WG"))
        else:
            c.add_port("out", port=b.ports["o2"])
        return c

    for mode, exp in (("mismatch", 1), ("matched", 0), ("export", 1)):
        r = run_gds(width_mate(mode), f"wmate_{mode}", only=("ports",))
        n = n_of(r, "ports", "WIDTH")
        good = n == exp and len(r["ports"]) == exp
        if mode == "mismatch":
            good &= bool(r["ports"]) and all(w in r["ports"][0] for w in ("a.o2", "b.o1", "0.500", "0.800"))
        verdict(f"ports_width_{mode}", good, f"width mismatches {n} (expect {exp})", r["ports"])

    def tiny(tag: str):
        """A unique two-port WG straight in a container, written and imported (one import per GDS file)."""
        c = gf.Component(f"ss_selftest_tiny_{tag}")
        s = c.add_ref(gf.components.straight(length=20), name="wg")
        c.add_port("in", port=s.ports["o1"])
        c.add_port("out", port=s.ports["o2"])
        p = root / f"selftest_tiny_{tag}.gds"
        c.write_gds(p, with_metadata=True)
        c.name = f"{c.name}__built"
        return load(p)

    def with_chip(chip_dir: Path, fn):
        prev_c = chipcfg._ACTIVE
        chipcfg.use(chip_dir)
        try:
            return fn()
        finally:
            chipcfg._ACTIVE = prev_c

    def raises(fn, words) -> tuple[bool, str]:
        try:
            fn()
        except ValueError as e:
            return all(w in str(e) for w in words), f"ValueError: {e}"
        except Exception as e:  # noqa: BLE001 - any other error type is a FAIL of the case
            return False, f"{type(e).__name__}: {e}"
        return False, "no error"

    # optional layers: a chip with only WG, M2 and NET_LABEL (conductors [M2], no vias) runs every check
    def min_layers_layout():
        dev = gf.Component("selftest_ml_tab")
        dev.add_polygon([(0, 0), (60, 0), (60, 6), (0, 6)], layer=layer("M2"))
        dev.add_port("e1", center=(0, 3), width=6, orientation=180, layer=layer("M2"), port_type="electrical")
        c = gf.Component("ss_selftest_minlayers")
        i = c.add_ref(dev, name="tab")
        c.add_port("e_out", port=i.ports["e1"])
        c.add_polygon([(0, 20), (40, 20), (40, 30), (0, 30)], layer=layer("M2"))
        net_label(c, "bias", (5, 25))
        s = c.add_ref(gf.components.straight(length=20), name="wg")
        s.dmove((0, 50))
        c.add_port("in", port=s.ports["o1"])
        c.add_port("out", port=s.ports["o2"])
        p = root / "selftest_minlayers.gds"
        c.write_gds(p, with_metadata=True)
        c.name = f"{c.name}__built"
        return p

    p_min = min_layers_layout()
    min_dir = write_selftest_config(root / "chip_min", layers={k: SELFTEST_LAYERS[k] for k in ("WG", "M2", "NET_LABEL")},
                                    connectivity={"conductors": ["M2"], "vias": []})
    try:
        r = with_chip(min_dir, lambda: run(load(p_min), verbose=False, joins=[], cfg=cfg0))
        notes = " ".join(r.get("metal_info", []))
        good = not failed(r) and "no HEATER layer" in notes and "no PADOPEN layer" in notes
        detail = f"issues {sum(len(r[k]) for k in FAIL_KEYS)} (expect 0), skip notes {good}"
        lines = [s for s in r.get("metal_info", []) if "skipped" in s] + [s for k in FAIL_KEYS for s in r[k]]
    except Exception as e:  # noqa: BLE001
        good, detail, lines = False, f"{type(e).__name__}: {e}", []
    verdict("optional_layers_min_config", good, detail, lines)
    # layers.yaml validation: two names on one (L, D); a via naming an unknown layer
    for tag, lmap, conn, words in (
            ("dup_ld", {**SELFTEST_LAYERS, "M2": [49, 0]}, None, ["layers.yaml", "M2", "M3", "[49, 0]"]),
            ("via_unknown", SELFTEST_LAYERS, {"conductors": ["M3", "M2", "M1"], "vias": [["M1", "VIA9", "M2"]]},
             ["layers.yaml", "vias[0]", "VIA9"])):
        d = write_selftest_config(root / f"chip_{tag}", layers=lmap, connectivity=conn)
        top_t = tiny(tag)
        good, detail = raises(lambda d=d, top_t=top_t: with_chip(d, lambda: run(top_t, verbose=False, joins=[],
                                                                                 cfg=cfg0)), words)
        verdict(f"layers_validation_{tag}", good, detail)
    # checks config validation: an allowlist entry without a reason; no `containers` regex
    no_reason = cfg_with(ports={"optical_open_allow": [{"pattern": "x"}]})
    good, detail = raises(lambda: run(tiny("noreason"), verbose=False, joins=[], cfg=no_reason),
                          ["optical_open_allow[0]", "reason"])
    verdict("config_validation_missing_reason", good, detail)
    no_cont = copy.deepcopy(cfg0)
    del no_cont["containers"]
    good, detail = raises(lambda: run(tiny("nocont"), verbose=False, joins=[], cfg=no_cont), ["containers"])
    verdict("config_validation_missing_containers", good, detail)
    # expected nets: netlist `nets:` vs NET_LABEL names (u1/sig, u1/gnd, top_net in the layout)
    def nets_layout(tag: str):
        u = gf.Component(f"selftest_nets_unit_{tag}")
        u.add_polygon([(0, 0), (100, 0), (100, 10), (0, 10)], layer=layer("M3"))
        u.add_polygon([(0, 30), (100, 30), (100, 40), (0, 40)], layer=layer("M3"))
        net_label(u, "sig", (2, 5))
        net_label(u, "gnd", (2, 35))
        c = gf.Component(f"ss_selftest_nets_{tag}")
        c.add_ref(u, name="u1")
        c.add_polygon([(0, -40), (20, -40), (20, -30), (0, -30)], layer=layer("M3"))
        net_label(c, "top_net", (2, -35))
        p = root / f"selftest_nets_{tag}.gds"
        c.write_gds(p, with_metadata=True)
        c.name = f"{c.name}__built"
        return p

    for tag, nets, flat, exp_miss, exp_extra in (
            ("mismatch", ["u1/sig", {"name": "u1/gnd", "source": "selftest"}, "vdd"], False, 1, 1),
            ("match", ["u1/sig", "u1/gnd", {"name": "top_net"}], False, 0, 0),
            ("flat", ["sig", "gnd", "top_net"], True, 0, 0)):
        d = write_selftest_config(root / f"chip_nets_{tag}", nets=nets)
        p = nets_layout(tag)
        try:
            r = with_chip(d, lambda p=p, flat=flat: run(load(p), only=("metal",), verbose=False, joins=[], cfg=cfg0,
                                                         flat_names=flat))
            n_miss, n_extra = n_of(r, "metal", "NET missing"), n_of(r, "metal", "NET extra")
            good = n_miss == exp_miss and n_extra == exp_extra and len(r["metal"]) == exp_miss + exp_extra
            if exp_miss:
                good &= any("'vdd'" in s for s in r["metal"]) and any("'top_net'" in s for s in r["metal"])
            detail = f"missing {n_miss} (expect {exp_miss}), extra {n_extra} (expect {exp_extra})"
            lines = r["metal"]
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"metal_expected_nets_{tag}", good, detail, lines)
    # floating metal pieces: a lone M3 rectangle (no terminal, no label); allowed by a px box; info-only mode
    def lone(tag: str):
        c = gf.Component(f"ss_selftest_lone_{tag}")
        c.add_polygon([(0, 0), (20, 0), (20, 10), (0, 10)], layer=layer("M3"))  # px x 0..20, y 1990..2000
        return c

    fl_allow = {"floating_metal_allow": [{"bbox_px": [-5, 1980, 30, 2005], "reason": "selftest"}]}
    fl_info = {"floating_metal": "info", "floating_metal_reason": "selftest: decorative metal"}
    for tag, cfg, exp in (("bad", cfg0, 1), ("allowed", cfg_with(metal=fl_allow), 0), ("info", cfg_with(metal=fl_info), 0)):
        r = run_gds(lone(tag), f"lone_{tag}", only=("metal",), cfg=cfg)
        n = n_of(r, "metal", "FLOATING piece")
        good = n == exp and len(r["metal"]) == exp
        if tag == "allowed":
            good &= any("floating_metal_allow" in s and "used 1x" in s for s in r["metal_info"])
        if tag == "info":
            good &= any("decorative metal" in s for s in r["metal_info"])
        verdict(f"metal_floating_piece_{tag}", good, f"floating pieces {n} (expect {exp})",
                r["metal"] + [s for s in r["metal_info"] if "floating" in s.lower()])
    # port groups: a 3-port cell, o1 / o2 on one WG piece, o3 on a second piece
    def pg_layout(tag: str):
        d = gf.Component(f"selftest_pg_dev_{tag}")
        d.add_polygon([(0, -0.25), (40, -0.25), (40, 0.25), (0, 0.25)], layer=layer("WG"))
        d.add_polygon([(0, 9.75), (40, 9.75), (40, 10.25), (0, 10.25)], layer=layer("WG"))
        d.add_port("o1", center=(0, 0), width=0.5, orientation=180, layer=layer("WG"))
        d.add_port("o2", center=(40, 0), width=0.5, orientation=0, layer=layer("WG"))
        d.add_port("o3", center=(40, 10), width=0.5, orientation=0, layer=layer("WG"))
        c = gf.Component(f"ss_selftest_pg_{tag}")
        i = c.add_ref(d, name="dev")
        for pn in ("o1", "o2", "o3"):
            c.add_port(pn, port=i.ports[pn])
        return c

    for tag, groups, sep, word, exp in (("one_group", [["o1", "o2", "o3"]], False, "port group", 1),
                                        ("correct", [["o1", "o2"], ["o3"]], False, "port group", 0),
                                        ("separate", [["o1"], ["o2"], ["o3"]], True, "port groups joined", 1)):
        pge: dict = {"cell": "^selftest_pg_dev_", "groups": groups, "reason": "selftest"}
        if sep:
            pge["separate"] = True
        r = run_gds(pg_layout(tag), f"pg_{tag}", only=("optical", "ports"), cfg=cfg_with(ports={"port_groups": [pge]}))
        n = n_of(r, "optical", word)
        good = n == exp and len(r["optical"]) == exp and not r["ports"]
        good &= any("port_groups" in s and "used 1x" in s for s in r["optical_info"])
        verdict(f"optical_port_groups_{tag}", good, f"{word} issues {n} (expect {exp})", r["optical"] + r["ports"])
    # connectivity LVS (lvs_conn): a chip folder whose netlist lists the instances, connections and nets
    def conn_chip(tag: str, insts: list[dict], conns: list[dict], nets: list[str] | None = None) -> Path:
        d = write_selftest_config(root / f"chip_conn_{tag}")
        (d / "config" / "lvs.yaml").write_text(yaml.safe_dump({"registry": {"source": "netlist",
                                                                            "path": "netlist.yaml"}}))
        nl: dict = {"schema": "pic-netlist/2", "instances": insts, "connections": conns}
        if nets is not None:
            nl["nets"] = nets
        (d / "netlist.yaml").write_text(yaml.safe_dump(nl, sort_keys=False))
        return d

    def bez(c, p0, d0, p3, d3, w: float = 0.5) -> None:
        """A WG guide from port face p0 (outward d0) to p3 (outward d3), cubic Bezier."""
        k = 0.5 * math.dist(p0, p3)
        p1 = (p0[0] - d0[0] * k, p0[1] - d0[1] * k)
        p2 = (p3[0] - d3[0] * k, p3[1] - d3[1] * k)
        pts = []
        for i in range(41):
            u = i / 40
            a, b, cc, dd = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
            pts.append(kdb.DPoint(a * p0[0] + b * p1[0] + cc * p2[0] + dd * p3[0],
                                  a * p0[1] + b * p1[1] + cc * p2[1] + dd * p3[1]))
        c.add_polygon([(q.x, q.y) for q in kdb.DPath(pts, w).polygon().each_point_hull()], layer=layer("WG"))

    def lanes(mode: str):
        """Devices a, c (straights at x 0-10) and b, d (x 30-40) on lanes y 0 and y 40; vias w1 (a -> b) and
        w2 (c -> d). mode swap: the names w1 / w2 exchanged; cross: w1 runs a -> d and w2 c -> b."""
        c = gf.Component(f"ss_selftest_lanes_{mode}")
        dev = gf.components.straight(length=10)
        pos = {"a": (0, 0), "b": (30, 0), "c": (0, 40), "d": (30, 40)}
        for n, (x, y) in pos.items():
            c.add_ref(dev, name=n).dmove((x, y))
        ends = {"w1": ((10, 0), (30, 40 if mode == "cross" else 0)), "w2": ((10, 40), (30, 0 if mode == "cross" else 40))}
        for n, (p0, p3) in ends.items():
            r = gf.Component(f"selftest_lanes_{mode}_{n}")
            bez(r, p0, (-1, 0), p3, (1, 0))
            r.add_port("o1", center=p0, width=0.5, orientation=180, layer=layer("WG"))
            r.add_port("o2", center=p3, width=0.5, orientation=0, layer=layer("WG"))
            nm = {"w1": "w2", "w2": "w1"}[n] if mode == "swap" else n
            c.add_ref(r, name=nm)
        return c

    lane_nl = ([{"id": n, "category": "dev"} for n in "abcd"] + [{"id": n, "category": "wg"} for n in ("w1", "w2")],
               [{"from": "a.o2", "to": "b.o1", "via": "w1"}, {"from": "c.o2", "to": "d.o1", "via": "w2"}])
    for mode, word, exp in (("good", "", 0), ("swap", "conn VIA", 2), ("cross", "conn ", 1)):
        d = conn_chip(f"lanes_{mode}", *lane_nl)
        comp = lanes(mode)
        try:
            r = with_chip(d, lambda comp=comp, mode=mode: run_gds(comp, f"lanes_{mode}", only=("conn",)))
            n = n_of(r, "conn", word) if word else len(r["conn"])
            good = (n >= exp if mode == "cross" else n == exp and len(r["conn"]) == exp)
            detail, lines = f"conn findings {len(r['conn'])} ({word or 'any'} {n}, expect {exp}{'+' if mode == 'cross' else ''})", r["conn"]
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"conn_lanes_{mode}", good, detail, lines)
    # device kinds: three crossings of one netlist kind; one replaced by a bar (o1-o4, o2-o3) with the same ports
    def crossings(bar: bool, tag: str):
        c = gf.Component(f"ss_selftest_xkind_{tag}")
        x = gf.components.crossing()
        b = gf.Component(f"selftest_xkind_bar_{tag}")
        P = {p.name: (tuple(float(v) for v in p.center), float(p.orientation)) for p in x.ports}
        for pa, pb in (("o1", "o4"), ("o2", "o3")):
            (p0, a0), (p3, a3) = P[pa], P[pb]
            bez(b, p0, (math.cos(math.radians(a0)), math.sin(math.radians(a0))), p3,
                (math.cos(math.radians(a3)), math.sin(math.radians(a3))))
        for p in x.ports:
            b.add_port(p.name, port=p)
        for k in range(3):
            c.add_ref(b if bar and k == 2 else x, name=f"x{k}").dmove((60 * k, 0))
        return c

    for bar, exp in ((False, 0), (True, 1)):
        tag = "bar" if bar else "good"
        d = conn_chip(f"xkind_{tag}", [{"id": f"x{k}", "category": "crossing", "symbol": "crossing"} for k in range(3)],
                      [])
        comp = crossings(bar, tag)
        try:
            r = with_chip(d, lambda comp=comp, tag=tag: run_gds(comp, f"xkind_{tag}", only=("conn",)))
            n = n_of(r, "conn", "conn KIND")
            good = n == exp and len(r["conn"]) == exp and (not exp or "x2 " in r["conn"][0])
            detail, lines = f"kind findings {n} (expect {exp})", r["conn"]
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"conn_kind_{tag}", good, detail, lines)
    # kind_allow exempts the bar (use count reported); conn.layers naming an unknown layer raises at startup
    ka = cfg_with(conn={"kind_allow": [{"ids": "^x2$", "reason": "selftest"}]})
    d = root / "chip_conn_xkind_bar"
    comp = crossings(True, "allowed")
    try:
        r = with_chip(d, lambda: run_gds(comp, "xkind_allowed", only=("conn",), cfg=ka))
        good = not r["conn"] and any("kind_allow" in s and "used 1x" in s for s in r["conn_info"])
        detail, lines = f"kind findings {len(r['conn'])} (expect 0, allow used 1x)", r["conn"]
    except Exception as e:  # noqa: BLE001
        good, detail, lines = False, f"{type(e).__name__}: {e}", []
    verdict("conn_kind_allowed", good, detail, lines)
    good, detail = raises(lambda: run(tiny("connlayers"), verbose=False, joins=[], cfg=cfg_with(
        conn={"layers": ["WG", "CORE9"]})), ["conn.layers", "CORE9"])
    verdict("config_validation_conn_layers", good, detail)
    # electrical connection nets: pads pa / pb, tabs ha / hb, a trace each, labelled na / nb on the traces
    def two_nets(tag: str, swap: bool):
        c = gf.Component(f"ss_selftest_enets_{tag}")
        pad = gf.Component(f"selftest_enets_pad_{tag}")
        pad.add_polygon([(0, 0), (40, 0), (40, 40), (0, 40)], layer=layer("M3"))
        pad.add_polygon([(2, 2), (38, 2), (38, 38), (2, 38)], layer=layer("PADOPEN"))
        pad.add_port("e1", center=(40, 20), width=10, orientation=0, layer=layer("M3"), port_type="electrical")
        tab = gf.Component(f"selftest_enets_tab_{tag}")
        tab.add_polygon([(0, 0), (10, 0), (10, 10), (0, 10)], layer=layer("M3"))
        tab.add_port("e1", center=(0, 5), width=10, orientation=180, layer=layer("M3"), port_type="electrical")
        for k, y in (("a", 0), ("b", 100)):
            c.add_ref(pad, name=f"p{k}").dmove((0, y))
            c.add_ref(tab, name=f"h{k}").dmove((140, y + 15))
            c.add_polygon([(40, y + 15), (140, y + 15), (140, y + 25), (40, y + 25)], layer=layer("M3"))
        net_label(c, "nb" if swap else "na", (90, 20))
        net_label(c, "na" if swap else "nb", (90, 120))
        return c

    def enl(net: dict) -> tuple:
        return ([{"id": n, "category": "dev"} for n in ("pa", "pb", "ha", "hb")],
                [{"from": "pa.e1", "to": "ha.e1", "kind": "electrical", **({"net": net["a"]} if net.get("a") else {})},
                 {"from": "pb.e1", "to": "hb.e1", "kind": "electrical", **({"net": net["b"]} if net.get("b") else {})}],
                ["na", "nb"])

    for tag, swap, net, word, exp in (("good", False, {"a": "na", "b": "nb"}, "", 0),
                                      ("swap", True, {"a": "na", "b": "nb"}, "nets WRONG", 2),
                                      ("missing", False, {"a": "na"}, "nets MISSING", 1),
                                      ("name", False, {"a": "na", "b": "nx"}, "nets NAME", 1)):
        d = conn_chip(f"enets_{tag}", *enl(net))
        comp = two_nets(tag, swap)
        try:
            r = with_chip(d, lambda comp=comp, tag=tag: run_gds(comp, f"enets_{tag}", only=("nets",)))
            n = n_of(r, "nets", word) if word else len(r["nets"])
            good = n == exp and (tag == "name" or len(r["nets"]) == exp)
            detail, lines = f"nets findings {len(r['nets'])} ({word or 'any'} {n}, expect {exp})", r["nets"]
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"nets_{tag}", good, detail, lines)
    # etch over the optical core: SHALLOW_ETCH (etch by name), TRENCHX (role: etch), DEEP_ETCH (role: other)
    d = write_selftest_config(root / "chip_etch", layers={**SELFTEST_LAYERS, "SHALLOW_ETCH": [2, 6],
                                                          "TRENCHX": [83, 0], "DEEP_ETCH": [3, 0]})
    ly_cfg = yaml.safe_load((d / "config" / "layers.yaml").read_text())
    ly_cfg["layers"]["TRENCHX"]["role"] = "etch"
    ly_cfg["layers"]["DEEP_ETCH"]["role"] = "other"
    ly_cfg["layers"]["DEEP_ETCH"]["over_core"] = "selftest: a non-etch layer over the core by design"
    (d / "config" / "layers.yaml").write_text(yaml.safe_dump(ly_cfg))

    def etched(mode: str):
        """WG straight x 0-20, y -0.25..0.25 with SHALLOW_ETCH trenches beside it. over: the upper trench reaches
        0.2 um into the core; sliver: 0.002 um; allowed: a 0.2 um overlap drawn inside cell selftest_etch_teeth;
        roles: TRENCHX over the core (fails) and DEEP_ETCH over it (role other: ignored); hole: an M3 ring (one
        polygon with a hole)."""
        c = gf.Component(f"ss_selftest_etch_{mode}")
        c.add_polygon([(0, -0.25), (20, -0.25), (20, 0.25), (0, 0.25)], layer=layer("WG"))
        lo = {"over": 0.05, "sliver": 0.248}.get(mode, 0.25)
        c.add_polygon([(0, lo), (20, lo), (20, 3), (0, 3)], layer=layer("SHALLOW_ETCH"))
        c.add_polygon([(0, -3), (20, -3), (20, -0.25), (0, -0.25)], layer=layer("SHALLOW_ETCH"))
        if mode == "allowed":
            t = gf.Component("selftest_etch_teeth")
            t.add_polygon([(30, -0.25), (40, -0.25), (40, 0.25), (30, 0.25)], layer=layer("WG"))
            t.add_polygon([(32, -0.5), (33, -0.5), (33, 0.5), (32, 0.5)], layer=layer("SHALLOW_ETCH"))
            c.add_ref(t, name="teeth")
        if mode == "roles":
            c.add_polygon([(5, -0.1), (6, -0.1), (6, 0.1), (5, 0.1)], layer=layer("TRENCHX"))
            c.add_polygon([(10, -0.1), (11, -0.1), (11, 0.1), (10, 0.1)], layer=layer("DEEP_ETCH"))
        if mode in ("hole", "corekey"):
            ring = kdb.DPolygon(kdb.DBox(0, 10, 20, 30))
            ring.insert_hole(kdb.DBox(5, 15, 15, 25))
            c.add_polygon(ring, layer=layer("M3" if mode == "hole" else "WG"))
        if mode == "cover":
            c.add_polygon([(2, -1), (4, -1), (4, 1), (2, 1)], layer=layer("M3"))
        if mode == "maxarea":
            t = gf.Component("selftest_etch_teeth_big")
            t.add_polygon([(30, -0.25), (40, -0.25), (40, 0.25), (30, 0.25)], layer=layer("WG"))
            t.add_polygon([(32, -0.5), (33, -0.5), (33, 0.5), (32, 0.5)], layer=layer("SHALLOW_ETCH"))
            c.add_ref(t, name="teeth")
        return c

    ecfg = cfg_with(etch={"overlap_allow": [{"cells": "^selftest_etch_teeth", "reason": "selftest"}]})
    mcfg = cfg_with(etch={"overlap_allow": [{"cells": "^selftest_etch_teeth_big", "reason": "selftest",
                                             "layers": ["SHALLOW_ETCH"], "max_area_um2": 0.1}]})
    for mode, exp, want in (("good", 0, ""), ("over", 1, "SHALLOW_ETCH"), ("sliver", 0, "grid slivers"),
                            ("allowed", 0, "used 1x"), ("roles", 1, "TRENCHX"), ("hole", 0, "WARNING 1 polygon"),
                            ("corekey", 1, "KEYHOLE"), ("cover", 1, "COVER"), ("maxarea", 1, "max_area_um2")):
        try:
            comp = with_chip(d, lambda mode=mode: etched(mode))  # the chip's layer map draws the etch layers
            r = with_chip(d, lambda comp=comp, mode=mode: run_gds(comp, f"etch_{mode}", only=("etch",),
                                                                  cfg=mcfg if mode == "maxarea" else ecfg))
            good = len(r["etch"]) == exp and (not want or any(want in s for s in r["etch"] + r["etch_info"]))
            detail, lines = f"etch findings {len(r['etch'])} (expect {exp}{', ' + want if want else ''})", \
                r["etch"] + r["etch_info"]
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"etch_{mode}", good, detail, lines)
    ly_cfg["layers"]["TRENCHX"]["role"] = "trench"
    (d / "config" / "layers.yaml").write_text(yaml.safe_dump(ly_cfg))
    good, detail = raises(lambda: with_chip(d, validate_layers), ["TRENCHX", "role"])
    verdict("config_validation_layer_role", good, detail)
    good, detail = raises(lambda: run(tiny("etchallow"), verbose=False, joins=[], cfg=cfg_with(
        etch={"overlap_allow": [{"reason": "no cells"}]})), ["etch.overlap_allow", "cells"])
    verdict("config_validation_etch_allow", good, detail)
    for tag, bad_cfg, words in (
            ("kind_allow_type", {"conn": {"kind_allow": [{"ids": ["x1"], "reason": "r"}]}}, ["ids", "regex string"]),
            ("conn_unknown_key", {"conn": {"layer": ["WG"]}}, ["conn", "unknown keys"]),
            ("sliver_bound", {"etch": {"sliver_um": 1.0}}, ["sliver_um"]),
            ("core_is_etch", {"conn": {"layers": ["WG", "SHALLOW_ETCH"]}}, ["SHALLOW_ETCH", "etch layer"])):
        good, detail = raises(lambda bad_cfg=bad_cfg: with_chip(d, lambda: validate_check_config(
            cfg_with(**bad_cfg), "selftest")), words)
        verdict(f"config_validation_{tag}", good, detail)

    # conn: absolute kind rules (shared cell changed, conn.kinds), core pieces off every port, withheld parent
    # port, missing ids, top cell, fullmatch of kind_allow
    def xshared(tag: str, nbar: int, extra_piece: int = 0):
        """Three crossing devices x0..x2 of one shared cell; the last nbar of them use a bar cell instead (nbar 3: the
        shared cell itself is a bar). extra_piece: the last device also carries a portless WG square."""
        c = gf.Component(f"ss_selftest_xs_{tag}")
        x = gf.components.crossing()
        b = gf.Component(f"selftest_xs_bar_{tag}")
        P = {q.name: (tuple(float(v) for v in q.center), float(q.orientation)) for q in x.ports}
        for pa, pb in (("o1", "o4"), ("o2", "o3")):
            (p0, a0), (p3, a3) = P[pa], P[pb]
            bez(b, p0, (math.cos(math.radians(a0)), math.sin(math.radians(a0))), p3,
                (math.cos(math.radians(a3)), math.sin(math.radians(a3))))
        for q in x.ports:
            b.add_port(q.name, port=q)
        e = gf.Component(f"selftest_xs_extra_{tag}")
        e.add_ref(x)
        e.add_polygon([(8, 8), (9, 8), (9, 9), (8, 9)], layer=layer("WG"))
        for q in x.ports:
            e.add_port(q.name, port=q)
        for k in range(3):
            cell = b if k >= 3 - nbar else (e if extra_piece and k == 2 else x)
            c.add_ref(cell, name=f"x{k}").dmove((60 * k, 0))
        return c

    def conn_case(tag: str, comp, insts, conns, exp: int, word: str, cfg=None, lvs_top=None, info_word=""):
        d = conn_chip(tag, insts, conns)
        if lvs_top:
            (d / "config" / "lvs.yaml").write_text(yaml.safe_dump({"top_cell": lvs_top, "registry": {
                "source": "netlist", "path": "netlist.yaml"}}))
        try:
            r = with_chip(d, lambda: run_gds(comp, tag, only=("conn",), cfg=cfg or cfg0))
            n = n_of(r, "conn", word)
            good = n == exp and len(r["conn"]) == exp and (not info_word or any(info_word in s for s in r["conn_info"]))
            detail, lines = f"conn findings {len(r['conn'])} ({word} {n}, expect {exp})", r["conn"] + (
                r["conn_info"] if not good else [])
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"conn_{tag}", good, detail, lines)

    xi = [{"id": f"x{k}", "category": "crossing", "symbol": "crossing"} for k in range(3)]
    conn_case("shared_bar", xshared("sb", 3), xi, [], 3, "conn KIND")
    conn_case("single_bar", xshared("one", 1), xi[:1] + [{"id": "x1", "category": "junk"}, {"id": "x2", "category": "junk2"}],
              [], 0, "conn KIND")  # x2 is a bar but its own kind of one without a rule: not compared
    xo = [{"id": f"x{k}", "category": "xo", "symbol": "box"} for k in range(3)]
    kcfg = cfg_with(conn={"kinds": [{"category": "xo", "groups": [["o1", "o2", "o3", "o4"]], "free_pieces": 0,
                                     "reason": "selftest"}]})
    conn_case("kinds_rule", xshared("kr", 3), xo, [], 3, "conn KIND", cfg=kcfg, info_word="used 3x")
    conn_case("free_piece", xshared("fp", 0, extra_piece=1), xo, [], 1, "conn KIND")
    conn_case("kind_allow_full", xshared("ka", 1), xi, [], 1, "conn KIND",
              cfg=cfg_with(conn={"kind_allow": [{"ids": "x", "reason": "selftest: matches no id in full"}]}))

    def die_lane(tag: str):
        """Parent device `die` (two WG stubs, ports o1 y 0 and o2 y 20 facing east at x 10), device b (straight at x
        30-40, y 0) and route w1 from die.o1 to b.o1."""
        c = gf.Component(f"ss_selftest_die_{tag}")
        dcell = gf.Component(f"selftest_die_{tag}")
        for y, n in ((0, "o1"), (20, "o2")):
            dcell.add_polygon([(0, y - 0.25), (10, y - 0.25), (10, y + 0.25), (0, y + 0.25)], layer=layer("WG"))
            dcell.add_port(n, center=(10, y), width=0.5, orientation=0, layer=layer("WG"))
        c.add_ref(dcell, name="die")
        c.add_ref(gf.components.straight(length=10), name="b").dmove((30, 0))
        r = gf.Component(f"selftest_die_w1_{tag}")
        bez(r, (10, 0), (-1, 0), (30, 0), (1, 0))
        r.add_port("o1", center=(10, 0), width=0.5, orientation=180, layer=layer("WG"))
        r.add_port("o2", center=(30, 0), width=0.5, orientation=0, layer=layer("WG"))
        c.add_ref(r, name="w1")
        return c

    def die_nl(pp: str | None, via: str = "w1"):
        pd = {"id": "pd", "category": "pd", "parent": "die", "withheld": "selftest: on the die face"}
        if pp:
            pd["parent_port"] = pp
        return ([{"id": "die", "category": "die"}, pd, {"id": "b", "category": "dev"}, {"id": via, "category": "wg"}],
                [{"from": "pd.o1", "to": "b.o1", "via": via}])

    conn_case("parent_port_good", die_lane("ppg"), *die_nl("o1"), 0, "conn OPEN", info_word="1 by parent_port")
    conn_case("parent_port_wrong", die_lane("ppw"), *die_nl("o2"), 2, "conn ")  # OPEN at die.o2, JOIN at die.o1
    conn_case("parent_port_unknown", die_lane("ppu"), *die_nl(None), 0, "conn ",
              info_word="1 with a withheld end whose parent port is unknown")
    conn_case("missing_via", die_lane("mv"), *die_nl("o1", via="w9"), 1, "conn MISSING")
    conn_case("top_mismatch", die_lane("tm"), *die_nl("o1"), 1, "conn TOP", lvs_top="some_other_top")

    # nets: an end without a terminal whose instance metal touches two labelled islands is AMBIGUOUS
    def two_strip(tag: str):
        c = gf.Component(f"ss_selftest_amb_{tag}")
        g = gf.Component(f"selftest_amb_pair_{tag}")
        for y in (0, 20):
            g.add_polygon([(0, y), (100, y), (100, y + 10), (0, y + 10)], layer=layer("M3"))
        c.add_ref(g, name="pair")
        pad = gf.Component(f"selftest_amb_pad_{tag}")
        pad.add_polygon([(0, 0), (20, 0), (20, 10), (0, 10)], layer=layer("M3"))
        pad.add_port("e1", center=(20, 5), width=10, orientation=0, layer=layer("M3"), port_type="electrical")
        c.add_ref(pad, name="pa").dmove((-20, 0))
        net_label(c, "na", (50, 5))
        net_label(c, "nb", (50, 25))
        return c

    d = conn_chip("amb", [{"id": "pa", "category": "pad"}, {"id": "pair", "category": "line"}],
                  [{"from": "pa.e1", "to": "pair.e1", "kind": "electrical", "net": "na"}], ["na", "nb"])
    try:
        comp = two_strip("x")
        r = with_chip(d, lambda: run_gds(comp, "amb", only=("nets",)))
        good = n_of(r, "nets", "nets AMBIGUOUS") == 1 and len(r["nets"]) == 1
        detail, lines = f"nets findings {len(r['nets'])} (AMBIGUOUS expect 1)", r["nets"] + r["nets_info"]
    except Exception as e:  # noqa: BLE001
        good, detail, lines = False, f"{type(e).__name__}: {e}", []
    verdict("nets_ambiguous", good, detail, lines)

    # metal split / OPEN across a withheld netlist part: two pads labelled `e` on separate islands, no bond opening (each
    # pad terminal alone on its island is OPEN); a withheld line between them on one net bridges the split and its two
    # drawn ends are not OPEN; no withheld part keeps both; a withheld part joining two nets keeps the split
    def two_pads(tag: str):
        c = gf.Component(f"ss_selftest_bridge_{tag}")
        for k, nm in enumerate(("pa", "pb")):
            pc = gf.Component(f"selftest_bridge_pad_{tag}_{nm}")
            pc.add_polygon([(0, 0), (50, 0), (50, 50), (0, 50)], layer=layer("M3"))
            pc.add_port("e1", center=(50, 25), width=10, orientation=0, layer=layer("M3"), port_type="electrical")
            c.add_ref(pc, name=nm).dmove((300 * k, 0))
            net_label(c, "e", (300 * k + 25, 25))
        return c

    pads = [{"id": "pa", "category": "pad"}, {"id": "pb", "category": "pad"}]
    wl = {"id": "w", "category": "line", "withheld": "selftest: path not shown"}
    for tag, insts, conns, exp, exp_open in (
            ("bridge_withheld", [*pads, wl], [{"from": "pa.e1", "to": "w.e1", "kind": "electrical", "net": "e"},
                                              {"from": "w.e2", "to": "pb.e1", "kind": "electrical", "net": "e"}], 0, 0),
            ("bridge_none", pads, [{"from": "pa.e1", "to": "pb.e1", "kind": "electrical", "net": "e"}], 1, 2),
            ("bridge_no_net", [*pads, wl], [{"from": "pa.e1", "to": "w.e1", "kind": "electrical"},
                                            {"from": "w.e2", "to": "pb.e1", "kind": "electrical"}], 1, 2),
            ("bridge_two_nets", [*pads, wl], [{"from": "pa.e1", "to": "w.e1", "kind": "electrical", "net": "e"},
                                              {"from": "w.e2", "to": "pb.e1", "kind": "electrical", "net": "f"}], 1, 0)):
        d = conn_chip(tag, insts, conns)
        try:
            comp = two_pads(tag)
            r = with_chip(d, lambda comp=comp, tag=tag: run_gds(comp, f"metal_{tag}", only=("metal",)))
            n = n_of(r, "metal", "metal split")
            n_open = n_of(r, "metal", "metal OPEN")
            good = n == exp and n_open == exp_open
            detail, lines = (f"metal splits {n} (expect {exp}), OPEN {n_open} (expect {exp_open})",
                             r["metal"] + (r["metal_info"] if not good else []))
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"metal_{tag}", good, detail, lines)
    # active devices (fandino2016 laser electrodes 36-40 um beside the guide passed every class): contact / heater
    # metal over the core of its own cell (or the chip's core under it), per piece or any piece, or within a gap
    def act_cell(name: str, wg: tuple[float, ...], metal: list[tuple[str, tuple[float, ...]]]) -> Any:
        d = gf.Component(name)
        if wg:
            d.add_polygon([(wg[0], wg[1]), (wg[2], wg[1]), (wg[2], wg[3]), (wg[0], wg[3])], layer=layer("WG"))
        for lname, (x0, y0, x1, y1) in metal:
            d.add_polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer=layer(lname))
        return d

    def act_layout(tag: str, wg: tuple[float, ...], metal: list[tuple[str, tuple[float, ...]]], n: int = 1,
                   route: tuple[float, ...] | None = None) -> Any:
        """Container ss_selftest_act_<tag>: n instances dev1.. of one device cell (200 um apart in y); route: a WG
        route cell (own instance `rt`) drawn under the first device."""
        c = gf.Component(f"ss_selftest_act_{tag}")
        d = act_cell(f"selftest_act_dev_{tag}", wg, metal)
        for k in range(n):
            c.add_ref(d, name=f"dev{k + 1}").dmove((0, 200 * k))
        if route is not None:
            c.add_ref(act_cell(f"selftest_act_route_{tag}", route, []), name="rt")
        return c

    def act_cfg(**entry: Any) -> dict[str, Any]:
        e = {"cells": "^selftest_act_dev_", "layers": ["M3"], "min_overlap_um": 1.0, "reason": "selftest"}
        e.update(entry)
        return cfg_with(active={"devices": [{k: v for k, v in e.items() if v is not None}]})

    laser_wg = (0.0, -1.0, 300.0, 1.0)

    def sections(y0: float, y1: float) -> list[tuple[str, tuple[float, ...]]]:
        return [("M3", (10, y0, 140, y1)), ("M3", (150, y0, 190, y1)), ("M3", (200, y0, 290, y1))]

    htr_wg = (0.0, -0.25, 200.0, 0.25)
    gsg = [("M3", (0, -5, 200, 5)), ("M3", (0, 20, 200, 50)), ("M3", (0, -50, 200, -20))]
    gsg_off = [("M3", (0, 8, 200, 15)), ("M3", (0, 20, 200, 50)), ("M3", (0, -50, 200, -20))]
    tfln = [("M3", (0, 3, 200, 20)), ("M3", (0, -20, 200, -3))]
    tfln_wg = (0.0, -0.5, 200.0, 0.5)
    for tag, args, cfg, exp, words in (
            ("laser_beside", (laser_wg, sections(37, 67), 2), act_cfg(), 6, ["OFF-CORE", "gap 36.00 um", "dev2 "]),
            ("laser_over", (laser_wg, sections(-10, 20), 2), act_cfg(), 0, ["used 2x"]),
            ("heater_over", (htr_wg, [("HEATER", (0, -1, 200, 1))]), act_cfg(layers=["HEATER"], min_overlap_um=0.4),
             0, []),
            ("heater_shifted", (htr_wg, [("HEATER", (0, 2, 200, 4))]), act_cfg(layers=["HEATER"], min_overlap_um=0.4),
             1, ["OFF-CORE", "gap 1.75 um"]),
            ("heater_thin", (htr_wg, [("HEATER", (0, 0.15, 200, 2.15))]),
             act_cfg(layers=["HEATER"], min_overlap_um=0.4), 1, ["THIN", "0.100 um"]),
            ("gsg_each", (laser_wg, gsg), act_cfg(), 2, ["OFF-CORE", "gap 19.00 um"]),
            ("gsg_any", (laser_wg, gsg), act_cfg(pieces="any"), 0, []),
            ("gsg_any_none", (laser_wg, gsg_off), act_cfg(pieces="any"), 1, ["none of 3", "gap 7.00 um"]),
            ("tfln_gap_ok", (tfln_wg, tfln), act_cfg(min_overlap_um=None, max_gap_um=5.0), 0, []),
            ("tfln_gap_far", (tfln_wg, tfln), act_cfg(min_overlap_um=None, max_gap_um=2.0), 2, ["FAR", "gap 2.50 um"]),
            ("no_metal", (laser_wg, []), act_cfg(), 1, ["NO METAL"]),
            ("unused_entry", (laser_wg, sections(37, 67)), act_cfg(cells="^no_such_cell$"), 0, ["WARNING", "matched no"]),
            ("chip_core_ok", ((), [("HEATER", (0, -1, 200, 1))], 1, htr_wg),
             act_cfg(layers=["HEATER"], min_overlap_um=0.4, core="chip"), 0, []),
            ("chip_core_cell", ((), [("HEATER", (0, -1, 200, 1))], 1, htr_wg),
             act_cfg(layers=["HEATER"], min_overlap_um=0.4), 1, ["NO CORE"]),
            ("chip_core_off", ((), [("HEATER", (0, 10, 200, 12))], 1, htr_wg),
             act_cfg(layers=["HEATER"], min_overlap_um=0.4, core="chip"), 1, ["OFF-CORE", "gap 9.75 um"])):
        try:
            r = run_gds(act_layout(tag, *args), f"active_{tag}", only=("active",), cfg=cfg)
            lines = r["active"] + r["active_info"]
            good = len(r["active"]) == exp and all(any(w in s for s in lines) for w in words)
            detail = f"active findings {len(r['active'])} (expect {exp}{'; ' + ', '.join(words) if words else ''})"
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"active_{tag}", good, detail, lines if not good else lines[:2])
    # curved pieces (rizzo2023 ring heater moved 20 um west read gap 0): separation_check returns degenerate (point)
    # edges whose EdgePair.distance() is 0; a 64-vertex disc 6.32 um beside a 256-vertex ring must read its true gap
    def circle_pts(cx: float, cy: float, r: float, n: int) -> list[tuple[float, float]]:
        return [(round(cx + r * math.cos(2 * math.pi * k / n), 3), round(cy + r * math.sin(2 * math.pi * k / n), 3))
                for k in range(n)]

    def curved(tag: str) -> Any:
        c = gf.Component(f"ss_selftest_act_{tag}")
        d = gf.Component(f"selftest_act_dev_{tag}")
        ring = kdb.DPolygon([kdb.DPoint(x, y) for x, y in circle_pts(0, 0, 3.18, 256)])
        ring.insert_hole([kdb.DPoint(x, y) for x, y in circle_pts(0, 0, 2.54, 256)])
        d.add_polygon(ring, layer=layer("WG"))
        d.add_polygon(circle_pts(-12.0, 0, 2.5, 64), layer=layer("HEATER"))
        c.add_ref(d, name="dev1")
        return c

    for tag, cfg, words in (
            ("curved_far_gap", act_cfg(layers=["HEATER"], min_overlap_um=None, max_gap_um=0.1), ["FAR", "gap 6.3"]),
            ("curved_far_overlap", act_cfg(layers=["HEATER"], min_overlap_um=0.3), ["OFF-CORE", "gap 6.3"])):
        try:
            r = run_gds(curved(tag), f"active_{tag}", only=("active",), cfg=cfg)
            lines = r["active"] + r["active_info"]
            good = len(r["active"]) == 1 and all(any(w in x for x in r["active"]) for w in words)
            detail = f"active findings {len(r['active'])} (expect 1; {', '.join(words)})"
        except Exception as e:  # noqa: BLE001
            good, detail, lines = False, f"{type(e).__name__}: {e}", []
        verdict(f"active_{tag}", good, detail, lines if not good else lines[:1])
    base = {"cells": "^selftest_act_dev_", "layers": ["M3"], "min_overlap_um": 1.0, "reason": "selftest"}
    for tag, bad_entry, words in (
            ("no_layers", {k: v for k, v in base.items() if k != "layers"}, ["active.devices[0]", "layers"]),
            ("no_reason", {k: v for k, v in base.items() if k != "reason"}, ["active.devices[0]", "reason"]),
            ("both_rules", {**base, "max_gap_um": 3.0}, ["exactly one", "min_overlap_um"]),
            ("no_rule", {k: v for k, v in base.items() if k != "min_overlap_um"}, ["exactly one"]),
            ("core_layer", {**base, "layers": ["M3", "WG"]}, ["optical core"]),
            ("bad_pieces", {**base, "pieces": "most"}, ["pieces"]),
            ("unknown_key", {**base, "min_overlap": 1.0}, ["unknown keys"])):
        good, detail = raises(lambda bad_entry=bad_entry: validate_check_config(
            cfg_with(active={"devices": [bad_entry]}), "selftest"), words)
        verdict(f"config_validation_active_{tag}", good, detail)
    good, detail = raises(lambda: run(tiny("activemissing"), only=("active",), verbose=False, joins=[], cfg=cfg0),
                          ["--only active", "active.devices"])
    verdict("config_validation_active_missing", good, detail)
    try:
        r = run(tiny("activeempty"), only=("active",), verbose=False, joins=[], cfg=cfg_with(active={"devices": []}))
        good, detail = not r["active"] and "empty" in r["active_info"][0], f"{r['active_info'][0]} (expect empty, 0)"
    except Exception as e:  # noqa: BLE001
        good, detail = False, f"{type(e).__name__}: {e}"
    verdict("active_devices_empty", good, detail)
    # message positions: no scale.yaml -> um; a scale.yaml without image_px raises (no silent um fallback)
    d = write_selftest_config(root / "chip_noscale")
    (d / "config" / "scale.yaml").unlink()
    got = with_chip(d, lambda: _px(10.0, 20.0))
    verdict("px_no_scale_um", got == "um(10.0,20.0)", f"{got} (expect um(10.0,20.0))")
    d = write_selftest_config(root / "chip_badscale")
    (d / "config" / "scale.yaml").write_text(yaml.safe_dump({"um_per_px": 1.0}))
    try:
        got = with_chip(d, lambda: _px(10.0, 20.0))
        good, detail = False, f"{got} (expect an error: image_px missing)"
    except KeyError as e:
        good, detail = "image_px" in str(e), f"KeyError: {e}"
    verdict("px_bad_scale_raises", good, detail)
    # exit code of the CLI: a clean layout -> 0; the H1-class open -> 1
    for tag, src, exp in (("exit_good", "tab_via", 0), ("exit_bad", "tab_novia", 1)):
        p = root / f"selftest_{src}.gds"  # written by the tab cases above
        pr = subprocess.run([sys.executable, "-m", "pic_layouts.harness.checks", "--chip", str(root / "chip"), str(p),
                             "--no-joins"], capture_output=True, text=True, check=False, cwd=REPO_ROOT)
        verdict(f"cli_{tag}", pr.returncode == exp, f"exit code {pr.returncode} (expect {exp})",
                [x for x in pr.stdout.splitlines() if x.startswith("[") or "OPEN" in x][:8])
    print("SELFTEST", "PASS" if ok else "FAIL", f"({n_cases[0]} cases)")
    return ok


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("gds", nargs="?")
    ap.add_argument("--chip", help="chip folder (config/layers.yaml, checks.yaml, scale.yaml)")
    ap.add_argument("--cell")
    ap.add_argument("--only", default=",".join(FAIL_KEYS),
                    help="comma list of check classes; negative tests on large chips: only the class they target")
    ap.add_argument("--containers", default=None, help="regex; overrides config/checks.yaml containers (required there otherwise)")
    ap.add_argument("--min-radius", type=float, default=None,
                    help="um; default: project minimum from config/checks.yaml (bends.min_radius_um / min_radius_from)")
    ap.add_argument("--tol", type=float, default=0.005, help="um; WG overlap slivers thinner than 2*tol ignored")
    ap.add_argument("--flat-names", action="store_true",
                    help="metal: use bare NET_LABEL texts (old behaviour) instead of instance-path qualified names")
    ap.add_argument("--no-joins", action="store_true", help="metal: ignore net_joins declared in config/*.yaml")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(0 if selftest() else 1)
    if not a.gds or not a.chip:
        ap.error("gds and --chip required")
    chipcfg.use(a.chip)
    res = run(load(a.gds, a.cell), a.only.split(","), a.containers, a.min_radius, a.tol,
              flat_names=a.flat_names, joins=[] if a.no_joins else None)
    bad = failed(res)
    print("CHECKS", "FAIL" if bad else "PASS", {k: len(res[k]) for k in FAIL_KEYS if k in res})
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
