"""Write the coordinator patch of DevLog-021 D1021 (as revised by D1024): a `symbol_rate_gbd` row with basis `derived`
(an OOK / NRZ line rate restated as a baud; rule 4 allows the arithmetic) becomes basis measured with the printed page
as locator when the paper prints that symbol rate ("112 GBaud", "100 GBd"); otherwise it stays derived. Nothing is
deleted. Rows a batch patch already set are left alone.
Reads the patched eo_mod batch and references/eo/<paper_id>/text.md; writes a patch YAML.

Usage: uv run --offline python scripts/eo_sweep_symbol_rate.py [batch_dir] [out.yaml]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

from photonics_atlas.csvio import read_csv
from photonics_atlas.paths import STAGING, eo_references


def touched(gf: Path) -> set[str]:
    ids: set[str] = set()
    for p in sorted(gf.glob("eo_gf_*/*patch.yaml")):
        d = yaml.safe_load(p.read_text()) or {}
        ids |= set((d.get("metrics") or {}).keys())
        ids |= {r["id"] for r in d.get("delete_metrics") or []}
        ids |= {r["metric_id"] for r in d.get("add_metrics") or []}
    return ids


def printed_page(pid: str, value: str) -> str | None:
    f = eo_references() / pid / "text.md"
    if not f.exists():
        return None
    v = re.escape(value.rstrip("0").rstrip(".") if "." in value else value)
    rx = re.compile(rf"(?<![\d.]){v}(?:\.0+)?\s*-?\s*(?:GBaud|GBd|Gbaud|GBaud/s|Gbd)\b")
    page = "1"
    for line in f.read_text(errors="replace").splitlines():
        m = re.match(r"<!--\s*page\s+(\d+)\s*-->", line.strip())
        if m:
            page = m.group(1)
        elif rx.search(line):
            return page
    return None


def main() -> int:
    batch = Path(sys.argv[1]) if len(sys.argv) > 1 else STAGING / "components" / "eo_mod"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else batch / "gf" / "coordinator_symbol_rate.yaml"
    skip = touched(STAGING / "components" / "eo_mod" / "gf")
    comps = {c["component_id"]: c for c in read_csv(batch / "components.csv")}
    ms = read_csv(batch / "component_metrics.csv")
    keep: dict[str, dict[str, str]] = {}
    kept_derived = 0
    for m in ms:
        if m["parameter"] != "symbol_rate_gbd" or m["basis"] != "derived" or m["metric_id"] in skip:
            continue
        pid = comps[m["component_id"]]["source_id"].split(":", 1)[1]
        page = printed_page(pid, m["value"])
        if page:
            keep[m["metric_id"]] = {
                "basis": "measured",
                "locator": f"p.{page}",
                "why": f"D1021: the paper prints {m['value']} GBd (p.{page})",
            }
        else:
            kept_derived += 1
    doc: dict[str, object] = {}
    if keep:
        doc["metrics"] = keep
    out.write_text(yaml.safe_dump(doc, sort_keys=True, allow_unicode=True, width=200))
    print(
        f"{len(keep)} printed -> measured, {kept_derived} stay derived; {len(skip)} metric ids set by batch patches skipped"
    )
    for k, v in keep.items():
        print("  keep", k, v["locator"])
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
