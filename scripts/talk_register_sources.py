"""Register cached conference talks as corpus `talk` rows in data/registry/sources.csv (DevLog-034 D1540).

One row `talk:<talk_id>` per data/talks/talks.csv row whose references/talk/<talk_id>/source.json exists (written by
talk_extract.py). Fields: title (talks.csv), year and published_on (given_on), venue (event), url (the public PDF),
source_type slides, access / redistribution (source.json), text_cached true, accessed_on (retrieval date), notes
(speakers and affiliations as printed). The `slides` column of talks.csv is refreshed from source.json.
Rows of other corpora are written back unchanged and in place; existing talk rows are updated in place, new ones
appended in talk_id order. Idempotent.

Usage: uv run python scripts/talk_register_sources.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import sys

from photonics_atlas.csvio import read_csv, write_csv
from photonics_atlas.paths import REGISTRY, ROOT
from photonics_atlas.runlog import RunLog
from photonics_atlas.schema import columns

SOURCES = REGISTRY / "sources.csv"
TALKS = ROOT / "data" / "talks" / "talks.csv"
REFS = ROOT / "references" / "talk"
VENUE = {"IEEE REPP 2026": "IEEE Symposium on Reliability for Electronics and Photonics Packaging (REPP) 2026"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    with RunLog("talk_register_sources", args.dry_run) as log:
        talks = read_csv(TALKS)
        new: dict[str, dict[str, str]] = {}
        for t in talks:
            sj = REFS / t["talk_id"] / "source.json"
            if not sj.exists():
                log.event("register", "pending_no_cache", talk_id=t["talk_id"])
                continue
            meta = json.loads(sj.read_text())
            t["slides"] = str(meta["slides"])
            who = "; ".join(x for x in (t["speakers"], t["affiliations"]) if x)
            new[t["source_id"]] = {
                "source_id": t["source_id"],
                "corpus": "talk",
                "native_id": meta["file"],
                "title": t["title"],
                "year": t["given_on"][:4],
                "published_on": t["given_on"],
                "venue": VENUE.get(t["event"], t["event"]),
                "doi": "",
                "arxiv_id": "",
                "url": meta["file_url"],
                "source_type": "slides",
                "access": meta["access"],
                "license": "",
                "redistribution": meta["redistribution"],
                "evidence_grade": "",
                "text_cached": "true",
                "same_as": "",
                "accessed_on": meta["retrieved_on"][:10],
                "notes": f"conference talk slides; {who}" if who else "conference talk slides",
            }
        rows = read_csv(SOURCES)
        seen = set()
        changed = 0
        for i, r in enumerate(rows):
            if r["source_id"] in new:
                seen.add(r["source_id"])
                if r != new[r["source_id"]]:
                    rows[i] = new[r["source_id"]]
                    changed += 1
        added = [new[k] for k in sorted(new) if k not in seen]
        rows += added
        log.info(f"talk rows: {len(new)} ({len(added)} new, {changed} updated); sources total {len(rows)}")
        log.event("register", "ok", new=len(added), updated=changed)
        if not args.dry_run:
            write_csv(SOURCES, columns("sources"), rows)
            write_csv(TALKS, columns("talks"), talks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
