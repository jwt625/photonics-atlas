"""Validate and merge a talk extraction batch (DevLog-034) into data/talks/.

A batch directory holds any of:
  findings.csv    talk_findings columns (data/schema/talks.schema.yaml)
  citations.csv   talk_citations columns
  summaries.csv   talk_id,summary (one-line summaries written into talks.csv)
For each file present, the batch replaces every existing row of that table for the talks it covers (a talk is covered
when the batch has at least one finding or citation row of it), so a re-extracted talk never keeps stale rows; a
table whose file is absent is left as it is. The merged tables are
checked with the full validator (cell rules, foreign keys, talk rules) before anything is written; --dry-run only
checks. Errors on other tables are not reported here (run validate_db.py).

Usage: uv run python scripts/talk_merge_staging.py data/_staging/talks/<batch> [--dry-run]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from photonics_atlas.csvio import read_csv, read_header, write_csv
from photonics_atlas.paths import ROOT
from photonics_atlas.runlog import RunLog
from photonics_atlas.schema import columns, load_schema
from photonics_atlas.validate import _country_codes, check_rules, check_table

TALK_TABLES = {"talk_findings": "findings.csv", "talk_citations": "citations.csv"}
TALKS = ROOT / "data" / "talks" / "talks.csv"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("batch", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    schema = load_schema()
    countries = _country_codes()
    with RunLog("talk_merge_staging", args.dry_run) as log:
        staged: dict[str, list[dict[str, str]]] = {}
        present: set[str] = set()
        for table, fname in TALK_TABLES.items():
            p = args.batch / fname
            if not p.exists():
                staged[table] = []
                continue
            present.add(table)
            want = columns(table)
            if read_header(p) != want:
                log.info(f"ERROR {p}: header {read_header(p)} != schema {want}")
                return 1
            staged[table] = read_csv(p)
        covered = {r["source_id"] for rows in staged.values() for r in rows}
        merged: dict[str, list[dict[str, str]]] = {}
        for table in TALK_TABLES:
            cur = read_csv(ROOT / schema["tables"][table]["path"])
            # a table is replaced for the covered talks only when the batch carries that file; a batch without
            # citations.csv keeps the talks' current citations (the FK checks below catch dangling links)
            merged[table] = (
                [r for r in cur if r["source_id"] not in covered] + staged[table] if table in present else cur
            )
        talks = read_csv(TALKS)
        sp = args.batch / "summaries.csv"
        if sp.exists():
            by = {r["talk_id"]: r["summary"].strip() for r in read_csv(sp)}
            unknown = set(by) - {t["talk_id"] for t in talks}
            if unknown:
                log.info(f"ERROR summaries for unknown talks: {sorted(unknown)}")
                return 1
            for t in talks:
                if t["talk_id"] in by:
                    t["summary"] = by[t["talk_id"]]
        checks = {}
        for name in schema["tables"]:
            rows = merged.get(name) if name in merged else (talks if name == "talks" else None)
            checks[name] = check_table(name, schema, countries, ROOT, rows=rows)
        rep = check_rules(schema, checks, ROOT)
        mine = [e for e in rep.errors if e.startswith(("talk", "talks"))]
        for e in mine:
            log.info(f"ERROR {e}")
        for w in rep.warnings:
            if w.startswith(("talk", "talks")):
                log.info(f"WARN {w}")
        log.info(
            f"talks covered {len(covered)}; findings {len(staged['talk_findings'])}, citations "
            f"{len(staged['talk_citations'])}; merged totals findings {len(merged['talk_findings'])}, citations "
            f"{len(merged['talk_citations'])}; errors {len(mine)}"
        )
        log.event("merge", "ok" if not mine else "failed", errors=len(mine), covered=sorted(covered))
        if mine:
            return 1
        if not args.dry_run:
            for table, rows in merged.items():
                write_csv(ROOT / schema["tables"][table]["path"], columns(table), rows)
            write_csv(TALKS, columns("talks"), talks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
