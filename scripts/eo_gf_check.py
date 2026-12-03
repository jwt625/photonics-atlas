"""Fast check of EO re-ingestion patches (DevLog-021): apply one or more patch.yaml files to a scratch copy of the
eo_mod staging batch and run the component cell, key, foreign-key and rule checks on the batch rows only (seconds,
instead of the full-repo validation of merge_component_staging.py). Prints errors and the change counts; writes nothing
in the repo.

Usage:
  uv run --offline python scripts/eo_gf_check.py data/_staging/components/eo_mod/gf/eo_gf_01/patch.yaml [more.yaml ...]
  uv run --offline python scripts/eo_gf_check.py --papers aihara2026,chen2022 <patches>   # errors of these papers only
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from photonics_atlas.csvio import read_csv, split_list
from photonics_atlas.paths import ROOT, STAGING
from photonics_atlas.schema import load_schema
from photonics_atlas.validate import Report, _attribute_rules, _cell_error, _component_rules, _country_codes

BATCH = STAGING / "components" / "eo_mod"
TABLES = ("components", "component_metrics", "component_attributes")


def check(batch: Path) -> Report:
    schema = load_schema()
    countries = _country_codes()
    rep = Report()
    rows = {t: read_csv(batch / f"{t}.csv") for t in TABLES}
    merged = {r["component_id"]: r for r in read_csv(ROOT / "data" / "components" / "components.csv")}
    for c in rows["components"]:
        if c["component_id"] in merged and not c["source_id"].startswith("eo:"):
            rep.err(f"components {c['component_id']}: id already used in data/components")
    orgs = {r["org_id"] for r in read_csv(ROOT / "data" / "registry" / "organizations.csv")}
    sources = read_csv(ROOT / "data" / "registry" / "sources.csv")
    sids = {s["source_id"] for s in sources}
    cids = {c["component_id"] for c in rows["components"]}
    for t in TABLES:
        spec = schema["tables"][t]
        keys = Counter(tuple(r[k] for k in spec["key"]) for r in rows[t])
        for k, n in keys.items():
            if n > 1:
                rep.err(f"{t}: duplicate key {k}")
        for r in rows[t]:
            for col in spec["columns"]:
                cell = r.get(col["name"], "")
                if cell == "":
                    if col.get("required"):
                        rep.err(f"{t} {r.get('metric_id') or r['component_id']}: {col['name']} required")
                    continue
                e = _cell_error(col, cell, schema, countries)
                if e:
                    rep.err(f"{t} {r.get('metric_id') or r['component_id']}: {col['name']}: {e}")
            if t != "components" and r["component_id"] not in cids:
                rep.err(f"{t} {r.get('metric_id') or r['component_id']}: component not in the batch")
    for c in rows["components"]:
        if c["source_id"] not in sids:
            rep.err(f"components {c['component_id']}: source {c['source_id']} not in sources.csv")
        for o in split_list(c["fab_org_ids"]) + split_list(c["facility_org_ids"]):
            if o not in orgs:
                rep.err(f"components {c['component_id']}: org {o!r} not in organizations.csv")
    full = {**rows, "sources": sources, "component_showcase": []}
    _component_rules(full, full, rep)
    _attribute_rules(full, full, rep)
    return rep


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("patches", nargs="*", type=Path)
    ap.add_argument("--papers", default="", help="comma list of paper ids: report only their errors")
    args = ap.parse_args()
    papers = [p for p in args.papers.split(",") if p]
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "eo_mod"
        tmp.mkdir()
        for t in TABLES:
            shutil.copy(BATCH / f"{t}.csv", tmp / f"{t}.csv")
        for p in args.patches:
            p = p if p.is_absolute() else ROOT / p
            for run in (1, 2):
                r = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / "patch_component_staging.py"), str(tmp), str(p)],
                    capture_output=True,
                    text=True,
                )
                if r.returncode != 0:
                    print(f"PATCH ERROR {p.name}: {(r.stderr or r.stdout).strip()[-800:]}")
                    return 1
                line = [x for x in r.stdout.splitlines() + r.stderr.splitlines() if "changes" in x]
                print(f"{p.parent.name}/{p.name} run {run}: {line[-1].split(' ', 1)[-1] if line else '?'}")
        rep = check(tmp)
    errs = [
        e for e in rep.errors if not papers or any(f"_{x.replace('-', '_')}_" in e or f"cmp_{x}" in e for x in papers)
    ]
    for e in errs[:300]:
        print("ERROR", e)
    print(f"errors {len(errs)} (all papers: {len(rep.errors)})")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
