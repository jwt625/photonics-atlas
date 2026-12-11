"""Stage and verify the published files of a chip: `<base>.gds`, `<base>.lvs.json`, `<base>.lyp` on the Hugging Face
dataset `jwt625/gdsii`, with `<base>` = lvs.yaml `published_gds_name` without `.gds` (`<slug>_layout_<YYYYMMDD>`, or
`<slug>_layout_<YYYYMMDD>r<N>` for revision N of a changed file set published again on a day already used: names
already on Hugging Face and in gdsjam releases are never overwritten).

    stage --date YYYY-MM-DD
            the publish date names the files: lvs.yaml published_gds_name, lyp.yaml hf_name and the manifest's
            design.gdsFile must all end in `_<YYYYMMDD>` or `_<YYYYMMDD>r<N>` of that date (set them and re-export
            when the date moves). Copies
            the GDS (lvs.yaml gds), the LVS manifest and the .lyp (lyp.yaml output; lyp.yaml and hf_name are required)
            to outputs/publish/ under the published names and writes outputs/publish/publish.json (name, bytes, sha256,
            source path, resolve URL). Prints the upload command; uploads nothing.
    verify  first re-hashes the current build outputs against publish.json (a rebuild after stage is a FAIL: stage
            again), then downloads each resolve URL (generic User-Agent) and compares HTTP 200, size and sha256. Network
            errors (404, timeout) are FAIL lines, not tracebacks. Exit 1 on any FAIL.

CLI (repository root):
    uv run python -m pic_layouts.harness.publish --chip DIR stage --date 2026-12-09
    uv run python -m pic_layouts.harness.publish --chip DIR verify      (network: three downloads)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from .chipcfg import ChipConfig, use

DATASET = "jwt625/gdsii"
RESOLVE = f"https://huggingface.co/datasets/{DATASET}/resolve/main/"
USER_AGENT = "pic-layouts-publish-check/1"


def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sources(cfg: ChipConfig) -> tuple[str, dict[str, Path]]:
    """(<base>, {extension: current build output}); raises on a missing lyp.yaml, hf_name or a name mismatch."""
    lvs = cfg.load("lvs.yaml")
    name = str(lvs["published_gds_name"])
    if not name.endswith(".gds"):
        raise ValueError(f"lvs.yaml published_gds_name must end in .gds, got {name!r}")
    base = name[:-4]
    out_dir = cfg.resolve(lvs.get("out_dir", "outputs/lvs"))
    src = {".gds": cfg.resolve(lvs["gds"]),
           ".lvs.json": out_dir / lvs.get("manifest_name", f"{lvs['top_cell']}.lvs.json")}
    lyp = cfg.load("lyp.yaml")  # required: three files are published
    if not lyp.get("hf_name"):
        raise KeyError(f"{cfg.config_dir / 'lyp.yaml'}: hf_name missing (expected {base}.lyp)")
    if lyp["hf_name"] != f"{base}.lyp":
        raise ValueError(f"lyp.yaml hf_name {lyp['hf_name']!r} != {base}.lyp")
    src[".lyp"] = cfg.resolve(lyp["output"])
    for p in src.values():
        if not p.exists():
            raise FileNotFoundError(f"{p} missing: build, export and write the .lyp first")
    return base, src


def stage(cfg: ChipConfig, date: str) -> dict[str, Any]:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"--date {date!r} is not an ISO date")
    base, src = sources(cfg)
    stamp = date.replace("-", "")
    if not re.search(rf"_{stamp}(r[1-9]\d*)?$", base):
        raise ValueError(f"publish date {date}: published_gds_name / hf_name base {base!r} does not end in _{stamp} "
                         f"or _{stamp}r<N>; set lvs.yaml published_gds_name and lyp.yaml hf_name to that date and "
                         "re-export")
    m = json.loads(src[".lvs.json"].read_text(encoding="utf-8"))
    if m["design"]["gdsFile"] != f"{base}.gds":
        raise ValueError(f"manifest design.gdsFile {m['design']['gdsFile']!r} != {base}.gds: re-export the manifest")
    out = cfg.resolve("outputs/publish")
    out.mkdir(parents=True, exist_ok=True)
    files = []
    for ext, p in src.items():
        dst = out / f"{base}{ext}"
        shutil.copyfile(p, dst)
        files.append({"name": dst.name, "bytes": dst.stat().st_size, "sha256": _sha(dst), "url": RESOLVE + dst.name,
                      "source": str(p.relative_to(cfg.chip_dir))})
    rec = {"dataset": DATASET, "date": date, "files": files}
    (out / "publish.json").write_text(json.dumps(rec, indent=1) + "\n")
    for f in files:
        print(f"{f['name']}: {f['bytes']} B, sha256 {f['sha256']}")
    print(f"upload (owner): hf upload {DATASET} {out} . --repo-type dataset --include '{base}.*'")
    return rec


def stale(cfg: ChipConfig) -> list[str]:
    """Build outputs that changed since stage (re-hash against publish.json)."""
    rec = json.loads(cfg.resolve("outputs/publish/publish.json").read_text())
    out = []
    for f in rec["files"]:
        p = cfg.chip_dir / f["source"]
        if not p.exists():
            out.append(f"{f['name']}: source {f['source']} missing")
        elif p.stat().st_size != f["bytes"] or _sha(p) != f["sha256"]:
            out.append(f"{f['name']}: {f['source']} rebuilt since stage (size or sha256 differ): stage again")
    return out


def verify(cfg: ChipConfig) -> bool:
    rec = json.loads(cfg.resolve("outputs/publish/publish.json").read_text())
    ok = True
    for s in stale(cfg):
        ok = False
        print(f"FAIL {s}")
    for f in rec["files"]:
        req = urllib.request.Request(f["url"], headers={"User-Agent": USER_AGENT})
        h = hashlib.sha256()
        n = 0
        try:
            with urllib.request.urlopen(req, timeout=120) as r:  # noqa: S310 (fixed https host)
                status = r.status
                for b in iter(lambda r=r: r.read(1 << 20), b""):
                    h.update(b)
                    n += len(b)
        except urllib.error.HTTPError as e:
            ok = False
            print(f"FAIL {f['url']}: HTTP {e.code} {e.reason}")
            continue
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            ok = False
            print(f"FAIL {f['url']}: {type(e).__name__} {e}")
            continue
        good = status == 200 and n == f["bytes"] and h.hexdigest() == f["sha256"]
        ok &= good
        print(f"{'OK  ' if good else 'FAIL'} {f['url']}: HTTP {status}, {n} B, sha256 {h.hexdigest()}")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--chip", required=True, help="chip folder (config/lvs.yaml, lyp.yaml)")
    ap.add_argument("action", choices=["stage", "verify"])
    ap.add_argument("--date", help="stage: publish date YYYY-MM-DD (the file names must carry it)")
    a = ap.parse_args()
    cfg = use(a.chip)
    if a.action == "stage":
        if not a.date:
            ap.error("stage needs --date YYYY-MM-DD (the publish date in the file names)")
        try:
            stage(cfg, a.date)
        except (ValueError, KeyError, FileNotFoundError) as e:
            print(f"ERROR {e}")
            return 1
        return 0
    return 0 if verify(cfg) else 1


if __name__ == "__main__":
    sys.exit(main())
