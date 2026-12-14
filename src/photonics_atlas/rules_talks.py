"""Conference talk table rules (DevLog-034 D1540-D1546), called by validate.py as a tranche module.

Checks: talk rows point at their own `talk:<talk_id>` source row of corpus talk and source_type slides; finding and
citation ids carry the talk_id of their source; slide locators stay within the talk's slide count; relayed findings
name the citation as printed; a finding's citation belongs to the same talk; the component_family enum equals the
component atlas classes; findings and citations only on talks routed photonics or mixed; no internal tokens (decision
ids, DevLog references, component / finding / registry ids, batch names) in user-facing text; no e-mail address,
phone number or emoji in it. Slide locators match the deck layout of the committed `source.json` (2-up: slide 2N-1
or 2N on page N; 1-up: slide N). Talk sources are restricted_local_only (validate.py RESTRICTED_CORPORA). Citation
status agrees with the record (in_registry has registry_source_id, resolved has a DOI or URL, unresolved carries
no DOI / title / year) and standard type with standard route. Warnings: relayed finding without a citation link,
finding slide not among its citation's locators, statement over 260 characters, a statement sharing 12 or more
consecutive words with the slide text (`text.md`, local cache only, checked when present).
"""

from __future__ import annotations

import json
import re
from typing import Any, Protocol

import yaml

from .csvio import split_list
from .paths import ROOT

PARAMS = ROOT / "data" / "schema" / "component_parameters.yaml"
TALKS_SCHEMA = ROOT / "data" / "schema" / "talks.schema.yaml"
TALK_CACHE = ROOT / "references" / "talk"
SLIDE = re.compile(r"slide ([0-9]+)$")
PAGE_SLIDE = re.compile(r"^p\.([0-9]+) slide ([0-9]+)$")
INTERNAL = re.compile(
    r"\b(D[0-9]{3,4}|DevLog|(?:cmp|fd|ref|org|std|person)_[a-z0-9_]+|(?:talk|lit|pk|ofc2026):[a-z0-9_.]+|talk_p[0-9]+\w*)\b"
)
CONTACT = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+|\+?\(?[0-9]{3}\)?[-. ][0-9]{3}[-. ][0-9]{4}\b")
EMOJI = re.compile("[\U0001f000-\U0001faff\u2600-\u27bf\ufe0f]")
# served to users by build_views (talks.json); citation notes are not served
TEXT_COLUMNS = {
    "talks": ("summary", "notes"),
    "talk_findings": ("subject", "statement", "parameter", "condition", "notes", "cited", "standard_printed"),
    "talk_citations": ("printed", "title"),
}
STATEMENT_MAX = 260
VERBATIM_WORDS = 12
WORD = re.compile(r"[a-z0-9]+(?:[.'-][a-z0-9]+)*")

Rows = list[dict[str, str]]


class _Report(Protocol):
    def err(self, msg: str) -> None: ...

    def warn(self, msg: str) -> None: ...


def _families_in_sync() -> list[str]:
    with PARAMS.open() as f:
        classes = set((yaml.safe_load(f) or {}).get("classes", {}))
    with TALKS_SCHEMA.open() as f:
        fams = set(yaml.safe_load(f)["enums"]["component_family"])
    out = []
    if fams - classes:
        out.append(f"talks.schema.yaml component_family not in component classes: {sorted(fams - classes)}")
    if classes - fams:
        out.append(f"talks.schema.yaml component_family misses component classes: {sorted(classes - fams)}")
    return out


def _layout(talk_id: str) -> str:
    p = TALK_CACHE / talk_id / "source.json"
    if not p.exists():
        return ""
    return str(json.loads(p.read_text()).get("layout", ""))


def _slide_words(talk_id: str) -> dict[int, list[str]]:
    """Words of each slide block in the local text cache (`<!-- p.N slide M -->` markers); empty when not cached."""
    p = TALK_CACHE / talk_id / "text.md"
    if not p.exists():
        return {}
    out: dict[int, list[str]] = {}
    cur = 0
    for line in p.read_text().splitlines():
        m = re.match(r"<!-- p\.[0-9]+ slide ([0-9]+) -->", line.strip())
        if m:
            cur = int(m.group(1))
            continue
        if cur:
            out.setdefault(cur, []).extend(WORD.findall(line.lower()))
    return out


def _shared_run(a: list[str], b: list[str], n: int) -> str:
    grams = {tuple(b[i : i + n]) for i in range(len(b) - n + 1)}
    for i in range(len(a) - n + 1):
        if tuple(a[i : i + n]) in grams:
            return " ".join(a[i : i + n])
    return ""


def rules(ok: dict[str, Rows], full: dict[str, Rows], rep: _Report) -> None:
    if "talks" not in full:  # talks schema not loaded
        return
    for e in _families_in_sync():
        rep.err(e)
    src: dict[str, dict[str, Any]] = {r["source_id"]: r for r in full.get("sources", [])}
    by_source = {r["source_id"]: r for r in ok.get("talks", [])}

    for t in ok.get("talks", []):
        s = src.get(t["source_id"])
        if t["source_id"] != f"talk:{t['talk_id']}":
            rep.err(f"talks {t['talk_id']}: source_id {t['source_id']!r} is not talk:{t['talk_id']}")
        if s and (s["corpus"] != "talk" or s["source_type"] != "slides"):
            rep.err(f"talks {t['talk_id']}: source row is not corpus talk / source_type slides")
        if t["affiliations"] and t["speakers"]:
            na, ns = len(split_list(t["affiliations"])), len(split_list(t["speakers"]))
            if na not in (1, ns):
                rep.warn(f"talks {t['talk_id']}: {na} affiliations for {ns} speakers")

    layouts = {t["talk_id"]: _layout(t["talk_id"]) for t in ok.get("talks", [])}

    def slide_ok(table: str, rid: str, sid: str, loc: str) -> None:
        tk = by_source.get(sid)
        m = SLIDE.search(loc)
        if tk and m and tk["slides"] and int(m.group(1)) > int(tk["slides"]):
            rep.err(f"{table} {rid}: {loc!r} beyond the talk's {tk['slides']} slides")
        ps = PAGE_SLIDE.match(loc)
        lay = layouts.get(tk["talk_id"], "") if tk else ""
        if ps and lay:
            page, slide = int(ps.group(1)), int(ps.group(2))
            want = (2 * page - 1, 2 * page) if lay == "2up" else (page,)
            if slide not in want:
                rep.err(f"{table} {rid}: {loc!r} does not match the {lay} deck layout (page {page} holds slide {want})")

    cites = {r["citation_id"]: r for r in ok.get("talk_citations", [])}
    for table, idcol, prefix in (("talk_findings", "finding_id", "fd_"), ("talk_citations", "citation_id", "ref_")):
        for r in ok.get(table, []):
            rid = r[idcol]
            tr = by_source.get(r["source_id"])
            if not tr:
                rep.err(f"{table} {rid}: source {r['source_id']!r} has no talks row")
                continue
            if not rid.startswith(f"{prefix}{tr['talk_id']}-"):
                rep.err(f"{table} {rid}: id does not carry talk_id {tr['talk_id']}")
            if tr["route"] == "packaging":
                rep.err(f"{table} {rid}: talk {tr['talk_id']} is routed to the packaging atlas")
            locs = [r["locator"]] if table == "talk_findings" else split_list(r["locators"])
            for loc in locs:
                slide_ok(table, rid, r["source_id"], loc)

    for r in ok.get("talk_findings", []):
        fid = r["finding_id"]
        if r["basis"] == "relayed" and not r["cited"]:
            rep.err(f"talk_findings {fid}: basis relayed needs the printed citation in cited")
        if r["basis"] == "standard" and not r["standard_printed"]:
            rep.err(f"talk_findings {fid}: basis standard needs standard_printed")
        if r["value_max"] and not r["value"]:
            rep.err(f"talk_findings {fid}: value_max without value")
        if r["value"] and not r["unit"] and not r["parameter"]:
            rep.warn(f"talk_findings {fid}: value without unit or parameter")
        if r["basis"] == "relayed" and not r["citation_id"]:
            rep.warn(f"talk_findings {fid}: relayed finding without a citation link")
        if len(r["statement"]) > STATEMENT_MAX:
            rep.warn(f"talk_findings {fid}: statement {len(r['statement'])} characters (guide {STATEMENT_MAX})")
        c = cites.get(r["citation_id"]) if r["citation_id"] else None
        if c and c["source_id"] != r["source_id"]:
            rep.err(f"talk_findings {fid}: citation {r['citation_id']} belongs to another talk")
        if c and r["locator"] not in split_list(c["locators"]):
            rep.warn(f"talk_findings {fid}: slide {r['locator']!r} not among the locators of {r['citation_id']}")

    for c in ok.get("talk_citations", []):
        cid = c["citation_id"]
        if c["status"] == "in_registry" and not c["registry_source_id"]:
            rep.err(f"talk_citations {cid}: status in_registry needs registry_source_id")
        if c["status"] == "resolved" and not (c["doi"] or c["url"]):
            rep.err(f"talk_citations {cid}: status resolved needs a DOI or URL")
        if c["status"] == "unresolved" and (c["doi"] or c["title"] or c["year"]):
            rep.err(
                f"talk_citations {cid}: unresolved citation carries doi / title / year (only from a confirmed record)"
            )
        if (c["citation_type"] == "standard") != (c["route"] == "standard"):
            rep.err(f"talk_citations {cid}: citation_type {c['citation_type']} with route {c['route']}")

    words: dict[str, dict[int, list[str]]] = {}
    for r in ok.get("talk_findings", []):
        tr = by_source.get(r["source_id"])
        m = SLIDE.search(r["locator"])
        if not tr or not m:
            continue
        if tr["talk_id"] not in words:
            words[tr["talk_id"]] = _slide_words(tr["talk_id"])
        slide = words[tr["talk_id"]].get(int(m.group(1)), [])
        run = _shared_run(WORD.findall(r["statement"].lower()), slide, VERBATIM_WORDS) if slide else ""
        if run:
            rep.warn(f"talk_findings {r['finding_id']}: statement copies slide text ({run!r})")

    for table, cols in TEXT_COLUMNS.items():
        for r in ok.get(table, []):
            for col in cols:
                v = r.get(col, "")
                key = r.get("finding_id") or r.get("citation_id") or r.get("talk_id")
                for pat, what in ((INTERNAL, "internal token"), (CONTACT, "contact data"), (EMOJI, "emoji")):
                    m = pat.search(v)
                    if m:
                        rep.err(f"{table} {key}: {what} {m.group(0)!r} in {col}")
