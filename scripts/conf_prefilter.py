"""Conference-paper prefilter and scoring batches for the conference scoping (DevLog-043). No network.

prefilter (default)
  Input:  cache/literature/pool/conferences_<key>_<year>.jsonl for one year (conference = first token of <key>),
          config/literature/buckets_conferences.yaml (rules), data/registry/sources.csv, data/components/components.csv,
          data/_staging/literature/conferences/ofc2026_pool_map.csv.
  Steps:  dedupe (uid, then normalized title within a conference) -> non_paper (front matter, overviews, tutorials,
          forums, panels) -> off_topic (conferences with `filter: topic`: ISSCC, IEDM, VLSI, ECTC) -> in_atlas (DOI or
          normalized title of a lit / eo / pk source row, DOI of any other non-OFC-2026 source row; OFC 2026 papers whose
          presentation has component rows) -> candidates.
  Output: cache/literature/conf_scoring/<year>/batch_NN.jsonl (git-ignored, about --size records each, conferences
          interleaved so every batch is mixed), candidates.jsonl, rejects.jsonl, manifest.json;
          data/_staging/literature/conferences/prefilter_<year>.md (committed: counts, ids, titles; no abstracts).
          Output is deterministic for a given pool and registry. Batch files are not rewritten once any
          out_batch_NN.jsonl exists for the year (scores would no longer match), unless --force.
check
  Validates cache/literature/conf_scoring/<year>/out_<name>.jsonl against <name>.jsonl (batch_NN, pilot_NN) under the
  conference rubric config/literature/scoring_prompt_conferences.md (the lit_check_scores.py format with `conf`,
  `conf_topic` and the `adjacent` penalty added).

Usage: uv run --offline python scripts/conf_prefilter.py [prefilter] --year 2026 [--size 150] [--dry-run] [--force]
       uv run --offline python scripts/conf_prefilter.py check --year 2026 [--verbose]
       uv run --offline python scripts/conf_prefilter.py select --year 2026 [--top 500] [--dry-run] [--force]
select
  Top-N papers of one year from the scored batches (rule in cmd_select; DevLog-043 D1765). Output:
  cache/literature/conf_scoring/<year>/selection.jsonl (git-ignored) and data/_staging/literature/conferences/
  selection_<year>.md (committed: per-conference and per-topic counts, ids, titles; no abstracts).

"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from photonics_atlas.csvio import read_csv
from photonics_atlas.litpool import POOL, norm_doi, norm_title
from photonics_atlas.paths import CACHE, REGISTRY, ROOT, STAGING
from photonics_atlas.runlog import RunLog

RULES_YAML = ROOT / "config" / "literature" / "buckets_conferences.yaml"
OUT_ROOT = CACHE / "literature" / "conf_scoring"
STATS_DIR = STAGING / "literature" / "conferences"
OFC_MAP = STATS_DIR / "ofc2026_pool_map.csv"
COMPONENTS = ROOT / "data" / "components" / "components.csv"
POOL_RE = re.compile(r"^conferences_(.+)_(\d{4})\.jsonl$")
ABSTRACT_MAX = 2500
TITLE_KEY_MIN = 25
TITLE_CORPORA = {"lit", "eo", "pk"}  # title matches count only against these corpora
BATCH_FIELDS = [
    "uid", "conf", "conf_name", "year", "venue", "session", "paper_code", "title", "authors", "institutions",
    "abstract", "topic_hits",
]  # fmt: skip

# Scoring output format (config/literature/scoring_prompt_conferences.md).
PLATFORMS = {
    "soi", "sin", "tfln", "lt", "inp", "gaas_algaas", "aln", "ta2o5", "sic", "diamond", "polymer", "al2o3",
    "silica_plc", "ge_sige", "bto", "chalcogenide", "hybrid", "other", "unstated",
}  # fmt: skip
BANDS = {"O", "C", "L", "multi", "visible", "uv", "mid_ir", "nir_other", "unstated"}
CONF_TOPICS = {
    "laser_source", "modulator", "photodetector", "passive", "switch_ocs", "transceiver_link", "eic_for_optics",
    "packaging", "platform", "other",
}  # fmt: skip
POINTS = {"measured": 3, "dedicated": 2, "numbers": 2, "conditions": 1, "industrial": 1, "record": 1}
PENALTIES = {"sim_only": -3, "review": -4, "system_level": -2, "adjacent": -2, "out_of_scope": -10}
OUT_NAME_RE = re.compile(r"^((?:batch|pilot)_\d{2})\.jsonl$")


# ---------------------------------------------------------------- rules


def _rx(p: str | list[str]) -> re.Pattern[str]:
    parts = [p] if isinstance(p, str) else p
    return re.compile("|".join(f"(?:{x})" for x in parts), re.I)


@dataclass
class Rules:
    conferences: dict[str, dict[str, str]]
    non_paper_title: re.Pattern[str]
    non_paper_session: re.Pattern[str]
    no_author_no_abstract: bool
    abstract_min: int
    neutralize: re.Pattern[str]
    terms: dict[str, re.Pattern[str]]
    session: re.Pattern[str]
    session_exclude: re.Pattern[str]
    aliases: dict[str, str]
    prefer_units: list[re.Pattern[str]]
    supersede: list[dict[str, Any]]


def load_rules(path: Path = RULES_YAML) -> Rules:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    np_, tp = cfg["non_paper"], cfg["topic"]
    return Rules(
        conferences=cfg["conferences"],
        non_paper_title=_rx(np_["title"]),
        non_paper_session=_rx(np_["session"]),
        no_author_no_abstract=bool(np_.get("no_author_no_abstract", True)),
        abstract_min=int(np_.get("abstract_min", 100)),
        neutralize=_rx(tp["neutralize"]),
        terms={k: _rx(v) for k, v in tp["terms"].items()},
        session=_rx(tp["session"]),
        session_exclude=_rx(tp["session_exclude"]),
        aliases=dict(cfg.get("aliases") or {}),
        prefer_units=[re.compile(x, re.I) for x in (cfg.get("dedupe") or {}).get("prefer_units") or []],
        supersede=list((cfg.get("dedupe") or {}).get("supersede") or []),
    )


# ---------------------------------------------------------------- pool


def as_list(v: Any) -> list[str]:
    if isinstance(v, list):
        return [str(x) for x in v if x]
    if isinstance(v, str) and v.startswith("["):  # defensive: stringified lists
        try:
            return [str(x) for x in json.loads(v.replace("'", '"')) if x]
        except json.JSONDecodeError:
            return [v]
    return [str(v)] if v else []


def pool_files(year: int) -> list[tuple[str, str, Path]]:
    """-> [(conference, key, path)] for pool files of this year, sorted by path."""
    out = []
    for p in sorted(POOL.glob(f"conferences_*_{year}.jsonl")):
        m = POOL_RE.match(p.name)
        if m and int(m.group(2)) == year:
            out.append((m.group(1).split("_", 1)[0], m.group(1), p))
    return out


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # torn last line of an in-progress harvest
    return rows


ISSCC_NO = re.compile(r"^(\d{1,2})\.(\d{1,2})\s+")
ISSCC_OVERVIEW = re.compile(r"^session (\d{1,2}) overview:\s*(.+)$", re.I)


def session_text(r: dict[str, Any]) -> str:
    s = str(r.get("session") or "")
    notes = str(r.get("notes") or "")
    if notes.startswith("session "):  # ECTC imports: "session N: <title>; committee: <c>; Xplore article N"
        s = re.sub(r";\s*Xplore article.*$", "", notes)
    return s


def rank(r: dict[str, Any], prefer: list[re.Pattern[str]]) -> tuple[int, int, int, int, str]:
    """Lower is better: Optica DOI, any DOI, preferred unit (config `dedupe.prefer_units`), longer abstract, uid."""
    doi = norm_doi(r.get("doi"))
    unit = next((i for i, rx in enumerate(prefer) if rx.search(r["key"])), len(prefer))
    return (0 if doi.startswith("10.1364/") else 1, 0 if doi else 1, unit, -len(str(r.get("abstract") or "")), r["uid"])


_TEX = re.compile(r"\\?(?:mathrm|mathbf|mathit|boldsymbol|text|mu)\b|[^a-z0-9]+")


def dedupe_key(title: str) -> str:
    """Title key for duplicate detection: lowercase alphanumerics only, TeX words dropped ("MoSe 2" = "MoSe2")."""
    return _TEX.sub("", title.lower())


FILL = ("abstract", "session", "paper_code", "institutions", "doi", "openalex_id")


def merge_into(win: dict[str, Any], lose: dict[str, Any]) -> None:
    """Fill the kept record's empty fields from the dropped duplicate; remember the dropped unit."""
    for k in FILL:
        if not win.get(k) and lose.get(k):
            win[k] = lose[k]
    win.setdefault("merged_units", []).append(lose["key"])


def load_year(year: int, rules: Rules, st: dict[str, collections.Counter[str]]) -> list[dict[str, Any]]:
    """Read and dedupe one year's pool; returns records with `conf`, `key`, `session`, `paper_code` set.

    Duplicates: same uid, then same normalized title within a conference (Optica copy kept over an IEEE copy, a DOI
    record over a DOI-less one, then `dedupe.prefer_units`); the kept record takes missing fields from the dropped one.
    Then `dedupe.supersede` drops leftover records of a unit that a better unit replaces (counted as duplicates).
    """
    by_uid: dict[str, dict[str, Any]] = {}
    keys_present: set[str] = set()
    for conf0, key, path in pool_files(year):
        conf = rules.aliases.get(conf0, conf0)
        if conf not in rules.conferences:
            st.setdefault(conf, collections.Counter())["unknown_conference"] += 1
            continue
        keys_present.add(key)
        rows = read_jsonl(path)
        overviews = {}
        if conf == "isscc":
            for r in rows:
                m = ISSCC_OVERVIEW.match(str(r.get("title") or "").strip())
                if m:
                    overviews[int(m.group(1))] = m.group(2).strip()
        for r in rows:
            c = st.setdefault(conf, collections.Counter())
            c["pool"] += 1
            r = dict(r)
            r["conf"], r["key"] = conf, key
            r["title"] = re.sub(r"\s+", " ", str(r.get("title") or "")).strip()
            r["session"] = session_text(r)
            r["paper_code"] = str(r.get("paper_number") or r.get("paper_code") or "")
            if conf == "isscc":
                m = ISSCC_NO.match(r["title"])
                if m:
                    r["paper_code"] = f"{m.group(1)}.{m.group(2)}"
                    sn = int(m.group(1))
                    if sn in overviews:
                        r["session"] = f"Session {sn}: {overviews[sn]}"
            doi = norm_doi(r.get("doi"))
            if doi.startswith("10.1364/") and not r["paper_code"]:  # Optica: 10.1364/ofc.2026.m1a.4 -> M1A.4
                parts = doi.split(".")
                r["paper_code"] = f"{parts[-2].upper()}.{parts[-1]}" if len(parts) >= 4 else ""
            uid = str(r.get("uid") or doi or f"{key}:{norm_title(r['title'])}")
            r["uid"] = uid
            old = by_uid.get(uid)
            if old is None:
                by_uid[uid] = r
                continue
            c["duplicate"] += 1
            win, lose = (r, old) if rank(r, rules.prefer_units) < rank(old, rules.prefer_units) else (old, r)
            merge_into(win, lose)
            by_uid[uid] = win
    # same paper under two ids inside one conference (OpenAlex + Crossref-only record, IEEE copy of an Optica paper,
    # table-of-contents record + an older partial harvest, joint sessions of two symposia)
    groups: dict[tuple[str, str], list[dict[str, Any]]] = collections.defaultdict(list)
    out: list[dict[str, Any]] = []
    for uid in sorted(by_uid):
        r = by_uid[uid]
        tk = dedupe_key(r["title"])
        if len(tk) >= TITLE_KEY_MIN:
            groups[(r["conf"], tk)].append(r)
        else:
            out.append(r)
    for g in groups.values():
        g.sort(key=lambda r: rank(r, rules.prefer_units))
        for lose in g[1:]:
            merge_into(g[0], lose)
            st[lose["conf"]]["duplicate"] += 1
        out.append(g[0])
    kept = []
    for r in out:
        sup = next(
            (x for x in rules.supersede
             if x["year"] == year and x["unit"] == r["key"] and x["by"] in keys_present
             and not (x.get("without_doi") and norm_doi(r.get("doi")))),
            None,
        )  # fmt: skip
        if sup is not None and not r.get("merged_units"):
            st[r["conf"]]["duplicate"] += 1
            continue
        kept.append(r)
    return sorted(kept, key=lambda r: r["uid"])


# ---------------------------------------------------------------- rules applied


def topic_hits(r: dict[str, Any], rules: Rules) -> list[str]:
    text = rules.neutralize.sub(" ", " ".join([r["title"], str(r.get("abstract") or "")]))
    return [k for k, rx in rules.terms.items() if rx.search(text)]


def non_paper(r: dict[str, Any], rules: Rules) -> str:
    if rules.non_paper_title.search(r["title"]):
        return "title"
    if r["session"] and rules.non_paper_session.search(r["session"]):
        return "session"
    no_abs = len(str(r.get("abstract") or "")) < rules.abstract_min
    if rules.no_author_no_abstract and not as_list(r.get("authors")) and no_abs:
        return "no_author_no_abstract"
    return ""


def session_pass(r: dict[str, Any], rules: Rules) -> bool:
    s = r["session"]
    return bool(s) and not rules.session_exclude.search(s) and bool(rules.session.search(s))


@dataclass
class AtlasIndex:
    doi: dict[str, str]
    title: dict[str, str]
    ofc_code: dict[str, str]  # pool DOI -> ofc2026 source id
    with_components: set[str]

    def match(self, r: dict[str, Any]) -> str:
        d = norm_doi(r.get("doi"))
        if d and d in self.doi:
            return f"doi:{self.doi[d]}"
        tk = norm_title(r["title"])
        if len(tk) >= TITLE_KEY_MIN and tk in self.title:
            return f"title:{self.title[tk]}"
        sid = self.ofc_code.get(d, "")
        if sid and sid in self.with_components:
            return f"components:{sid}"
        return ""


def build_index() -> AtlasIndex:
    doi: dict[str, str] = {}
    title: dict[str, str] = {}
    for row in read_csv(REGISTRY / "sources.csv"):
        corpus, sid = row.get("corpus") or "", row.get("source_id") or ""
        if corpus == "ofc2026":  # the corpus holds every OFC 2026 presentation; in_atlas = has component rows
            continue
        d = norm_doi(row.get("doi"))
        if d:
            doi.setdefault(d, sid)
        tk = norm_title(row.get("title"))
        if corpus in TITLE_CORPORA and len(tk) >= TITLE_KEY_MIN:
            title.setdefault(tk, sid)
    ofc = {norm_doi(r["doi"]): r["ofc2026_source_id"] for r in read_csv(OFC_MAP) if r.get("doi")}
    comps = {r["source_id"] for r in read_csv(COMPONENTS) if r.get("source_id", "").startswith("ofc2026:")}
    return AtlasIndex(doi, title, ofc, comps)


def classify(recs: list[dict[str, Any]], rules: Rules, idx: AtlasIndex) -> None:
    for r in recs:
        r["topic_hits"] = topic_hits(r, rules)
        np_ = non_paper(r, rules)
        if np_:
            r["status"], r["why"] = "non_paper", np_
            continue
        if rules.conferences[r["conf"]]["filter"] == "topic" and not r["topic_hits"] and not session_pass(r, rules):
            r["status"], r["why"] = "off_topic", ""
            continue
        m = idx.match(r)
        if m:
            r["status"], r["why"] = "in_atlas", m
            continue
        r["status"], r["why"] = "candidate", "session" if not r["topic_hits"] else ""


# ---------------------------------------------------------------- outputs


def short_authors(r: dict[str, Any]) -> list[str]:
    a = as_list(r.get("authors"))
    last = str(r.get("last_author") or (a[-1] if a else ""))
    head = a[:3]
    return head + [last] if last and last not in head else head


def truncate(text: str, n: int = ABSTRACT_MAX) -> str:
    if len(text) <= n:
        return text
    cut = text[:n]
    sp = cut.rfind(" ")
    return (cut[:sp] if sp > n * 0.8 else cut).rstrip() + " ..."


def batch_record(r: dict[str, Any], rules: Rules) -> dict[str, Any]:
    out = {
        "uid": r["uid"],
        "conf": r["conf"],
        "conf_name": rules.conferences[r["conf"]]["name"],
        "year": int(r.get("year") or 0) or None,
        "venue": str(r.get("venue") or ""),
        "session": r["session"],
        "paper_code": r["paper_code"],
        "title": r["title"],
        "authors": short_authors(r),
        "institutions": as_list(r.get("institutions")),
        "abstract": truncate(re.sub(r"\s+", " ", str(r.get("abstract") or "")).strip()),
        "topic_hits": r["topic_hits"],
    }
    return {k: out[k] for k in BATCH_FIELDS}


def plan_batches(cands: list[dict[str, Any]], size: int) -> list[list[dict[str, Any]]]:
    """Interleave: sort by (conference, stable hash of uid), deal round-robin into ceil(n / size) batches."""
    if not cands:
        return []
    nb = math.ceil(len(cands) / size)
    order = sorted(cands, key=lambda r: (r["conf"], hashlib.sha1(r["uid"].encode()).hexdigest()))
    batches: list[list[dict[str, Any]]] = [[] for _ in range(nb)]
    for i, r in enumerate(order):
        batches[i % nb].append(r)
    return [sorted(b, key=lambda r: (r["conf"], r["uid"])) for b in batches]


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    tmp = path.with_name(path.name + ".part")
    with tmp.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    tmp.replace(path)


def md_cell(s: str) -> str:
    return s.replace("|", "/").replace("\n", " ")


def write_stats(
    path: Path, year: int, recs: list[dict[str, Any]], st: dict[str, collections.Counter[str]], rules: Rules,
    n_batches: int, size: int,
) -> None:  # fmt: skip
    by: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for r in recs:
        by[r["conf"]][r["status"]] += 1
    confs = [c for c in rules.conferences if c in st] + sorted(c for c in st if c not in rules.conferences)
    L = [
        f"# Conference prefilter {year} (DevLog-043)",
        "",
        f"Written by `scripts/conf_prefilter.py --year {year}` from the git-ignored pool `cache/literature/pool/"
        f"conferences_<key>_{year}.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this "
        "file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the "
        "conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes "
        "without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records "
        "without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics "
        "session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component "
        "rows); candidates go to LLM scoring.",
        "",
        "| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    tot: collections.Counter[str] = collections.Counter()
    for c in confs:
        name = rules.conferences.get(c, {}).get("name", c)
        filt = rules.conferences.get(c, {}).get("filter", "unknown")
        s, b = st[c], by[c]
        no_abs = sum(
            1 for r in recs
            if r["conf"] == c and r["status"] == "candidate" and len(str(r.get("abstract") or "")) < rules.abstract_min
        )  # fmt: skip
        row = [s["pool"], s["duplicate"], b["non_paper"], b["off_topic"], b["in_atlas"], b["candidate"], no_abs]
        tot.update(dict(zip(["pool", "dup", "np", "ot", "ia", "c", "na"], row, strict=True)))
        L.append(f"| {name} | {filt} | " + " | ".join(str(x) for x in row) + " |")
    L.append(
        f"| Total | | {tot['pool']} | {tot['dup']} | {tot['np']} | {tot['ot']} | {tot['ia']} | {tot['c']} | {tot['na']} |"
    )
    L += ["", f"Scoring batches: {n_batches} (target size {size}, conferences interleaved), "
          f"`cache/literature/conf_scoring/{year}/batch_NN.jsonl`.", ""]  # fmt: skip
    files = sorted({r["key"] for r in recs})
    L += [f"Pool units read: {', '.join(f'`{k}`' for k in files)}.", ""]

    ia = [r for r in recs if r["status"] == "in_atlas"]
    L += [f"## In atlas ({len(ia)}; not scored)", "", "| Conference | Id | Title | Match |", "|---|---|---|---|"]
    for r in sorted(ia, key=lambda r: (r["conf"], r["uid"])):
        L.append(f"| {rules.conferences[r['conf']]['name']} | {r['uid']} | {md_cell(r['title'])} | {r['why']} |")

    topic_confs = [c for c in confs if rules.conferences.get(c, {}).get("filter") == "topic"]
    L += ["", "## Topic-filtered conferences: candidates", "",
          "Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.", "",
          "| Conference | Id | Title | Hits |", "|---|---|---|---|"]  # fmt: skip
    for r in sorted(recs, key=lambda r: (r["conf"], r["uid"])):
        if r["conf"] in topic_confs and r["status"] == "candidate":
            hits = ", ".join(r["topic_hits"]) or "session"
            L.append(f"| {rules.conferences[r['conf']]['name']} | {r['uid']} | {md_cell(r['title'])} | {hits} |")
    npc = collections.Counter(r["why"] for r in recs if r["status"] == "non_paper")
    L += ["", "## Non-paper rule counts", "", "| Rule | Records |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(npc.items())]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


def cmd_prefilter(args: argparse.Namespace) -> int:
    year, size = args.year, args.size
    out_dir = OUT_ROOT / str(year)
    with RunLog(f"conf_prefilter_{year}", dry_run=args.dry_run) as log:
        rules = load_rules()
        st: dict[str, collections.Counter[str]] = {}
        recs = load_year(year, rules, st)
        if not recs:
            log.info(f"no pool records for {year}")
            return 1
        classify(recs, rules, build_index())
        cands = [r for r in recs if r["status"] == "candidate"]
        batches = plan_batches(cands, size)
        sc = collections.Counter(r["status"] for r in recs)
        log.info(f"{year}: {len(recs)} records after dedupe; " + ", ".join(f"{k} {v}" for k, v in sorted(sc.items())))
        for c in rules.conferences:
            if c in st:
                cc = collections.Counter(r["status"] for r in recs if r["conf"] == c)
                log.info(f"  {c}: pool {st[c]['pool']}, " + ", ".join(f"{k} {v}" for k, v in sorted(cc.items())))
        log.info(f"batches {len(batches)}: " + ", ".join(str(len(b)) for b in batches))
        if args.dry_run:
            return 0
        scored = sorted(out_dir.glob("out_batch_*.jsonl")) if out_dir.exists() else []
        if scored and not args.force:
            log.info(f"refusing to rewrite batches: {len(scored)} scored outputs exist in {out_dir} (use --force)")
            return 1
        out_dir.mkdir(parents=True, exist_ok=True)
        for old in sorted(out_dir.glob("batch_*.jsonl")):
            if not OUT_NAME_RE.match(old.name):
                continue
            if int(old.stem.split("_")[1]) > len(batches):
                old.unlink()  # this script's own stale batch from a larger earlier run
        man = []
        for i, b in enumerate(batches, 1):
            name = f"batch_{i:02d}.jsonl"
            write_jsonl(out_dir / name, [batch_record(r, rules) for r in b])
            man.append({"file": name, "n": len(b), "uids": [r["uid"] for r in b]})
            log.event("batch", file=name, n=len(b))
        write_jsonl(out_dir / "candidates.jsonl", [batch_record(r, rules) for r in cands])
        write_jsonl(
            out_dir / "rejects.jsonl",
            [
                {"uid": r["uid"], "conf": r["conf"], "status": r["status"], "why": r["why"], "title": r["title"]}
                for r in recs
                if r["status"] != "candidate"
            ],
        )
        (out_dir / "manifest.json").write_text(
            json.dumps({"year": year, "size": size, "batches": man}, indent=1) + "\n"
        )
        stats = STATS_DIR / f"prefilter_{year}.md"
        write_stats(stats, year, recs, st, rules, len(batches), size)
        log.info(f"wrote {len(batches)} batches to {out_dir.relative_to(ROOT)}, stats {stats.relative_to(ROOT)}")
    return 0


# ---------------------------------------------------------------- check


def load_classes() -> dict[str, set[str]]:
    reg = yaml.safe_load((ROOT / "data" / "schema" / "component_parameters.yaml").read_text(encoding="utf-8"))
    return {c: set((v.get("subtypes") or {}).keys()) for c, v in reg["classes"].items()}


def check_row(r: dict[str, Any], classes: dict[str, set[str]], rules_confs: set[str]) -> list[str]:
    e: list[str] = []
    if r.get("conf") not in rules_confs:
        e.append(f"conf {r.get('conf')!r}")
    cls = r.get("classes")
    if not isinstance(cls, list) or any(c not in classes for c in cls):
        e.append(f"classes {cls!r}")
    for stp in r.get("subtypes") or []:
        c, _, s = str(stp).partition(".")
        if c not in classes or (s and s not in classes[c]):
            e.append(f"subtype {stp!r}")
    if r.get("conf_topic") not in CONF_TOPICS:
        e.append(f"conf_topic {r.get('conf_topic')!r}")
    if r.get("platform") not in PLATFORMS:
        e.append(f"platform {r.get('platform')!r}")
    if r.get("band") not in BANDS:
        e.append(f"band {r.get('band')!r}")
    score, comp = r.get("score"), r.get("c")
    if not isinstance(score, int) or not 0 <= score <= 10:
        e.append(f"score {score!r}")
    if not isinstance(comp, dict) or set(comp) != set(POINTS) | set(PENALTIES):
        e.append("c keys")
    elif isinstance(score, int):
        total = sum(POINTS[k] * bool(comp[k]) for k in POINTS) + sum(PENALTIES[k] * bool(comp[k]) for k in PENALTIES)
        cap = r.get("cap", 10)  # optional tier cap, e.g. 7 for fiber items (scoring prompt, fiber ruling)
        if not isinstance(cap, int) or not 0 <= cap <= 10:
            e.append(f"cap {cap!r}")
        elif max(0, min(cap, total)) != score:
            e.append(f"score {score} != clamp(sum {total}, cap {cap})")
    if len(str(r.get("rationale", "")).split()) > 20:
        e.append("rationale > 20 words")
    for k in ("is_review", "eo_modulator_main", "industrial"):
        if not isinstance(r.get(k), bool):
            e.append(f"{k} not bool")
    if r.get("record_claim") is not None and not isinstance(r.get("record_claim"), str):
        e.append("record_claim not str / null")
    return e


def cmd_check(args: argparse.Namespace) -> int:
    d = OUT_ROOT / str(args.year)
    classes, confs = load_classes(), set(load_rules().conferences)
    ok = bad = 0
    missing = []
    for bp in sorted(d.glob("*.jsonl")):
        m = OUT_NAME_RE.match(bp.name)
        if not m:
            continue
        op = d / f"out_{m.group(1)}.jsonl"
        if not op.exists():
            missing.append(m.group(1))
            continue
        batch, out = read_jsonl(bp), read_jsonl(op)
        errs: list[str] = []
        want, got = [b["uid"] for b in batch], [str(o.get("uid")) for o in out]
        if sorted(want) != sorted(got):
            errs.append(f"uid mismatch: missing {len(set(want) - set(got))}, extra {len(set(got) - set(want))}, "
                        f"rows {len(got)} vs {len(want)}")  # fmt: skip
        conf_of = {b["uid"]: b["conf"] for b in batch}
        for o in out:
            errs += [f"{o.get('uid')}: {x}" for x in check_row(o, classes, confs)]
            if o.get("uid") in conf_of and o.get("conf") != conf_of[o["uid"]]:
                errs.append(f"{o.get('uid')}: conf {o.get('conf')!r} != batch {conf_of[o['uid']]!r}")
        if errs:
            bad += 1
            print(f"{m.group(1)}: {len(errs)} errors")
            for x in errs[: (len(errs) if args.verbose else 5)]:
                print(f"  {x}")
        else:
            ok += 1
            print(f"{m.group(1)}: ok ({len(out)})")
    print(f"ok {ok}, with errors {bad}, missing outputs {len(missing)}{': ' + ','.join(missing) if missing else ''}")
    return 1 if bad else 0


SEL_TOPIC_CAP = 0.30  # share of the selection one conf_topic may take
SEL_FLOORS = {"packaging": 45, "eic_for_optics": 25}  # reserved first, up to the eligible supply
SEL_PER_SENIOR = 4  # per last author and conf_topic, applied below score SEL_AUTHOR_FREE
SEL_AUTHOR_FREE = 9
SEL_MIN, SEL_MIN_TITLE_ONLY = 7, 8
SEL_MIN_FIT3 = 6  # a fit-3 record with an abstract is eligible from this score (fit_prompt_conferences.md)
TOPIC_NAMES = {
    "laser_source": "Lasers and sources", "modulator": "Modulators", "photodetector": "Photodetectors",
    "passive": "Passive components", "switch_ocs": "Switches", "transceiver_link": "Transceivers and links",
    "eic_for_optics": "Circuits for optical links", "packaging": "Packaging", "platform": "Platforms and materials",
    "other": "Other",
}  # fmt: skip


def _rank_key(o: dict[str, Any]) -> tuple[Any, ...]:
    c = o["c"]
    tie = hashlib.sha256(o["uid"].encode()).hexdigest()
    # industrial is left out: Optica venues carry no affiliations, so it cannot fire there (audit 2026-12-19)
    # priority = score + fit: a core interconnect or packaging paper at 7 ranks with a component paper at 8 (D1769)
    prio = o["score"] + o.get("fit", 0)
    return (-prio, -o["score"], -bool(c["record"]), -bool(c["conditions"]), -bool(c["numbers"]), tie)


def cmd_select(args: argparse.Namespace) -> int:
    """Top-N selection from the scored batches of one year (DevLog-043 D1765, D1768)."""
    d = OUT_ROOT / str(args.year)
    recs: dict[str, dict[str, Any]] = {}
    outs: list[dict[str, Any]] = []
    missing = []
    for bp in sorted(d.glob("batch_*.jsonl")):
        op = d / f"out_{bp.name}"
        if not op.exists():
            missing.append(bp.stem)
            continue
        recs.update({b["uid"]: b for b in read_jsonl(bp)})
        outs += read_jsonl(op)
    if missing and not args.force:
        print(f"unscored batches: {','.join(missing)} (use --force to select anyway)")
        return 1
    n = args.top
    nofit = [o["uid"] for o in outs if o["score"] >= SEL_MIN_FIT3 and "fit" not in o]
    if nofit and not args.force:
        print(f"{len(nofit)} rows at score {SEL_MIN_FIT3}+ have no fit (run the fit pass; --force to select anyway)")
        return 1

    def eligible(o: dict[str, Any]) -> bool:
        if not recs[o["uid"]].get("abstract"):
            return bool(o["score"] >= SEL_MIN_TITLE_ONLY)
        return bool(o["score"] >= SEL_MIN or (o["score"] >= SEL_MIN_FIT3 and o.get("fit") == 3))

    elig = [o for o in outs if eligible(o)]
    elig.sort(key=_rank_key)
    cap = math.floor(SEL_TOPIC_CAP * n)
    chosen: list[dict[str, Any]] = []
    taken: set[str] = set()
    per_topic: collections.Counter[str] = collections.Counter()
    per_senior: collections.Counter[tuple[str, str]] = collections.Counter()

    def senior(o: dict[str, Any]) -> str:
        au = recs[o["uid"]].get("authors") or []
        return norm_title(au[-1]) if au else ""

    def take(o: dict[str, Any]) -> bool:
        t, s = o["conf_topic"], senior(o)
        limited = bool(s) and o["score"] < SEL_AUTHOR_FREE
        if o["uid"] in taken or per_topic[t] >= cap or (limited and per_senior[(s, t)] >= SEL_PER_SENIOR):
            return False
        chosen.append(o)
        taken.add(o["uid"])
        per_topic[t] += 1
        if s:
            per_senior[(s, t)] += 1
        return True

    for t, k in SEL_FLOORS.items():
        for o in elig:
            if per_topic[t] >= k:
                break
            # link circuits enter the floor only when measured with optics (dedicated); audit 2026-12-19
            if o["conf_topic"] == t and (t != "eic_for_optics" or o["c"]["dedicated"]):
                take(o)
    for o in elig:
        if len(chosen) >= n:
            break
        take(o)
    chosen.sort(key=_rank_key)
    sel_path = d / "selection.jsonl"
    if not args.dry_run:
        with sel_path.open("w") as f:
            for i, o in enumerate(chosen, 1):
                r = recs[o["uid"]]
                f.write(json.dumps({"rank": i, "uid": o["uid"], "conf": o["conf"], "conf_name": r["conf_name"],
                                    "score": o["score"], "conf_topic": o["conf_topic"], "title": r["title"],
                                    "authors": r.get("authors") or [], "institutions": r.get("institutions") or [],
                                    "paper_code": r.get("paper_code", ""), "industrial": o["industrial"],
                                    "record_claim": o.get("record_claim")}, ensure_ascii=False) + "\n")  # fmt: skip
    # report
    rej = read_jsonl(d / "rejects.jsonl") if (d / "rejects.jsonl").exists() else []
    in_atlas = collections.Counter(r["conf"] for r in rej if r.get("status") == "in_atlas")
    names = {o["conf"]: recs[o["uid"]]["conf_name"] for o in outs}
    scored = collections.Counter(o["conf"] for o in outs)
    ge8 = collections.Counter(o["conf"] for o in outs if o["score"] >= 8)
    ge7 = collections.Counter(o["conf"] for o in elig)
    sel = collections.Counter(o["conf"] for o in chosen)
    cut = chosen[-1]["score"] if chosen else None
    lines = [
        f"# Conference selection {args.year} (DevLog-043)", "",
        f"Written by `scripts/conf_prefilter.py select --year {args.year} --top {n}` from the scored batches "
        f"(git-ignored `cache/literature/conf_scoring/{args.year}/`). Rule: score {SEL_MIN}+ eligible "
        f"({SEL_MIN_TITLE_ONLY}+ for records without an abstract, {SEL_MIN_FIT3}+ for core interconnect and packaging "
        f"records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated "
        f"conditions, stated numbers; floors of {SEL_FLOORS['packaging']} packaging and "
        f"{SEL_FLOORS['eic_for_optics']} link-circuit papers measured with optics, up to the eligible supply; at most "
        f"{int(SEL_TOPIC_CAP * 100)} % per topic; {SEL_PER_SENIOR} per last author per topic below score "
        f"{SEL_AUTHOR_FREE}. Papers already in the atlas are not candidates (counted below). "
        f"Rerunning overwrites this file.", "",
        f"Selected {len(chosen)} of {len(outs)} scored records; lowest selected score {cut}.", "",
        "| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |", "|---|---|---|---|---|---|",
    ]  # fmt: skip
    for c in sorted(scored, key=lambda c: (-sel[c], c)):
        lines.append(f"| {names[c]} | {scored[c]} | {ge8[c]} | {ge7[c]} | {sel[c]} | {in_atlas.get(c, 0)} |")
    lines.append(
        f"| Total | {len(outs)} | {sum(ge8.values())} | {len(elig)} | {len(chosen)} | {sum(in_atlas.values())} |"
    )
    lines += ["", "| Topic | Eligible | Selected |", "|---|---|---|"]
    et = collections.Counter(o["conf_topic"] for o in elig)
    for t in sorted(et, key=lambda t: (-per_topic[t], t)):
        lines.append(f"| {TOPIC_NAMES.get(t, t)} | {et[t]} | {per_topic[t]} |")
    lines += [
        "",
        "## Selected papers",
        "",
        "| # | Conference | Score | Topic | Title | Id |",
        "|---|---|---|---|---|---|",
    ]
    for i, o in enumerate(chosen, 1):
        r = recs[o["uid"]]
        title = " ".join(str(r["title"]).split()).replace("|", "/")
        lines.append(f"| {i} | {r['conf_name']} | {o['score']} | {TOPIC_NAMES.get(o['conf_topic'], o['conf_topic'])} "
                     f"| {title} | {o['uid']} |")  # fmt: skip
    talks = sorted(
        (o for o in outs if o.get("talk_route") and o["uid"] not in taken), key=lambda o: (o["conf"], o["uid"])
    )
    if talks:
        lines += [
            "",
            "## Industry and invited talks for the talk-ingest route (not in the selection)",
            "",
            "| Conference | Score | Title | Id |",
            "|---|---|---|---|",
        ]
        for o in talks:
            r = recs[o["uid"]]
            title = " ".join(str(r["title"]).split()).replace("|", "/")
            lines.append(f"| {r['conf_name']} | {o['score']} | {title} | {o['uid']} |")
    md = STATS_DIR / f"selection_{args.year}.md"
    if args.dry_run:
        print("\n".join(lines[:30]))
    else:
        md.write_text("\n".join(lines) + "\n")
        print(
            f"selected {len(chosen)}, lowest score {cut}; wrote {md.relative_to(ROOT)} and {sel_path.relative_to(ROOT)}"
        )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", nargs="?", default="prefilter", choices=["prefilter", "check", "select"])
    ap.add_argument("--top", type=int, default=500, help="select: papers per year")
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--size", type=int, default=150, help="target records per batch")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="rewrite batches even when scored outputs exist")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    return {"check": cmd_check, "select": cmd_select}.get(args.cmd, cmd_prefilter)(args)


if __name__ == "__main__":
    sys.exit(main())
