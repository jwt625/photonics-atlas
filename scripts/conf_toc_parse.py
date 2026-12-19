"""Build literature-pool records from an official proceedings table of contents (route `api: toc`, DevLog-043).

For conference venue-years whose papers carry no DOI (ECOC 2016 / 2022 / 2024, VLSI Technology 2021, ACP 2019: in IEEE
Xplore without DOIs, absent from Crossref and OpenAlex), the official Curran Associates table of contents
(proceedings.com "webtoc" PDF) is the only complete metadata source. This script reads the venues with `api: toc` from
a lane config and, per venue-year:
  1. checks the cached PDF (`toc_pdf`, under the git-ignored cache/literature/conf_toc/) against `toc_sha256`;
  2. extracts its text layer with `pdftotext -layout` (poppler, must be on PATH);
  3. parses the entries: title lines closed by a dotted leader and the start page, then indented author lines;
     session headers, chair lines and centred page headers are dropped; a leading paper code (e.g. "M2A.1:") goes to
     `paper_code`;
  4. writes litpool-format records (src/photonics_atlas/litpool.py fields plus `paper_code`, `toc_page`) to
     <out-dir>/<lane>_<key>_<year>.jsonl via a .part file. An existing output file is never overwritten.

Config fields per venue (besides key, name, years [y, y]):
  toc_pdf          repo-relative path of the cached PDF       toc_url        where it was fetched (provenance)
  toc_sha256       sha256 of the PDF                          toc_date       conference start date (publication_date)
  toc_uid_prefix   uid = <prefix>:<year>:p<page 4 digits> (n<index> when the ToC prints no page)
  toc_venue        venue string, "{year}" is substituted      toc_author_sep "," (default; " and " also splits) or ";"

What the route cannot give: no DOI, no abstract, no affiliations, no open-access or license data, no citation counts
(cited_by_count 0); titles as printed (capitals in some years; symbol glyphs such as lambda are lost where the PDF font
has no text mapping); start page only. Output is deterministic for a given PDF, poppler version and --harvested-on.

Usage: uv run python scripts/conf_toc_parse.py --config config/literature/venues_conf_d.yaml [--only key,...]
           [--out-dir cache/literature/pool] [--harvested-on YYYY-MM-DD] [--dry-run]
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from photonics_atlas import litpool
from photonics_atlas.paths import ROOT

LEAD = re.compile(r"^(.*?\S)\s*(?:\s\.|(?:\.\s?){2,})\s*(\d{1,4})\s*$")
LEAD_NOPAGE = re.compile(r"^(.*?\S)\s*(?:\.\s?){5,}\s*$")
CODE = re.compile(r"^([A-Z][a-zA-Z]?\d[A-Z]\.\d+)\s*:?\s*")
PRECODE = re.compile(r"^(.{0,60}?)\b([A-Z][a-zA-Z]?\d[A-Z]\.\d+)\s*:\s*")
SKIP = re.compile(r"^(Chair\(s\)|Chair:|Chairs:|Table of Contents|TABLE OF CONTENTS|Author Index|Pages? \d)", re.I)
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f\x85\u2028\u2029]")
TITLE_INDENT_MAX = 12
AUTHOR_INDENT_MIN = 3
HEADER_INDENT_MIN = 25


@dataclass
class Entry:
    title: str
    page: int | None
    authors_raw: str = ""
    closed: bool = False
    code: str = ""
    authors: list[str] = field(default_factory=list)


def pdf_text(pdf: Path) -> str:
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, check=True)
    return out.stdout.decode("utf-8", errors="replace")


def split_authors(raw: str, sep: str) -> list[str]:
    if sep == ";":
        return [x.strip() for x in raw.split(";") if x.strip()]
    return [x.strip() for x in re.sub(r"\s+and\s+", ", ", raw).split(",") if x.strip()]


def parse(text: str, author_sep: str = ",") -> list[Entry]:
    """Entries of a Curran webtoc text layer, in ToC order."""
    lines = CONTROL.sub("", text.replace("\f", "\n")).split("\n")
    start = next((i for i, ln in enumerate(lines) if re.search(r"table of contents", ln, re.I)), 0)
    end = next((i for i, ln in enumerate(lines) if i > start and re.match(r"^\s*Author Index\s*$", ln)), len(lines))
    out: list[Entry] = []
    buf: list[str] = []
    cur: Entry | None = None
    for raw in lines[start + 1 : end]:
        line = raw.rstrip()
        s = line.strip()
        indent = len(line) - len(line.lstrip())
        if not s:
            buf = []
            if cur is not None:
                cur.closed = True
            continue
        if SKIP.match(s):
            buf = []
            continue
        m = LEAD.match(s)
        page: int | None = int(m.group(2)) if m else None
        m = m or LEAD_NOPAGE.match(s)
        if m and indent < TITLE_INDENT_MAX:
            title = re.sub(r"\s+", " ", " ".join([*buf, m.group(1)]).strip())
            cur = Entry(title=title, page=page)
            out.append(cur)
            buf = []
            continue
        if cur is not None and not cur.closed and indent >= AUTHOR_INDENT_MIN:
            cur.authors_raw = (cur.authors_raw + " " + s).strip()
            continue
        if indent >= HEADER_INDENT_MIN:
            continue
        cur = None
        buf.append(s)
    for e in out:
        pm = PRECODE.match(e.title)
        if pm and pm.group(1):
            e.title = e.title[pm.start(2) :]
        cm = CODE.match(e.title)
        if cm:
            e.code = cm.group(1)
            e.title = e.title[cm.end() :].strip()
        e.authors = split_authors(e.authors_raw, author_sep)
    return out


def records(
    entries: list[Entry], venue: dict[str, Any], lane: str, year: int, harvested_on: str
) -> list[dict[str, Any]]:
    key = str(venue["key"])
    recs: list[dict[str, Any]] = []
    seen: set[str] = set()
    for i, e in enumerate(entries, 1):
        loc = f"p{e.page:04d}" if e.page is not None else f"n{i:04d}"
        uid = f"{venue['toc_uid_prefix']}:{year}:{loc}"
        if uid in seen:
            raise ValueError(f"{key} {year}: duplicate uid {uid}")
        seen.add(uid)
        names = e.authors
        recs.append(
            {
                "uid": uid,
                "doi": "",
                "arxiv_id": "",
                "openalex_id": "",
                "title": e.title,
                "year": year,
                "publication_date": str(venue["toc_date"]),
                "type": "conference-paper",
                "venue": str(venue["toc_venue"]).format(year=year),
                "venue_type": "conference",
                "authors": names[:30],
                "n_authors": len(names),
                "last_author": names[-1] if names else "",
                "institutions": [],
                "abstract": "",
                "is_oa": False,
                "oa_status": "",
                "oa_url": "",
                "license": "",
                "cited_by_count": 0,
                "lane": lane,
                "discovered_via": f"toc:{key}:{year}:{venue['toc_url']}",
                "harvested_on": harvested_on,
                "paper_code": e.code,
                "toc_page": e.page,
            }
        )
    return recs


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--only", default="", help="comma-separated venue keys (api: toc venues only)")
    ap.add_argument("--out-dir", type=Path, default=litpool.POOL, help="default: the literature pool")
    ap.add_argument("--harvested-on", default=dt.date.today().isoformat(), help="ISO date written to harvested_on")
    ap.add_argument("--dry-run", action="store_true", help="parse and print counts, write nothing")
    args = ap.parse_args()
    cfg_path = args.config if args.config.is_absolute() else ROOT / args.config
    with cfg_path.open(encoding="utf-8") as f:
        cfg: dict[str, Any] = yaml.safe_load(f)
    lane = str(cfg["lane"])
    only = {k.strip() for k in args.only.split(",") if k.strip()} or None
    venues = [v for v in cfg["venues"] if v.get("api") == "toc" and (not only or v["key"] in only)]
    if only and len(venues) != len(only):
        print(f"unknown or non-toc venue keys: {sorted(only - {v['key'] for v in venues})}", file=sys.stderr)
        return 2
    out_dir = args.out_dir if args.out_dir.is_absolute() else ROOT / args.out_dir
    for v in venues:
        key = str(v["key"])
        year = int(v["years"][0])
        pdf = ROOT / str(v["toc_pdf"])
        digest = sha256(pdf)
        if digest != v["toc_sha256"]:
            print(f"{key}: sha256 mismatch for {v['toc_pdf']}: {digest}", file=sys.stderr)
            return 1
        entries = parse(pdf_text(pdf), str(v.get("toc_author_sep") or ","))
        recs = records(entries, v, lane, year, args.harvested_on)
        pages = [e.page for e in entries if e.page is not None]
        stats = {
            "key": key,
            "year": year,
            "records": len(recs),
            "no_page": sum(1 for e in entries if e.page is None),
            "non_monotonic_pages": sum(1 for a, b in zip(pages, pages[1:], strict=False) if b < a),
            "no_authors": sum(1 for e in entries if not e.authors),
            "with_code": sum(1 for e in entries if e.code),
        }
        out = out_dir / f"{lane}_{key}_{year}.jsonl"
        if not args.dry_run:
            if out.exists():
                print(f"{key}: {out} exists, not overwritten", file=sys.stderr)
                stats["written"] = False
            else:
                part = out.with_name(out.name + ".part")
                part.parent.mkdir(parents=True, exist_ok=True)
                with part.open("w", encoding="utf-8") as f:
                    for r in recs:
                        f.write(json.dumps(r, ensure_ascii=False) + "\n")
                part.rename(out)
                stats["written"] = str(out.relative_to(ROOT)) if out.is_relative_to(ROOT) else str(out)
        print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
