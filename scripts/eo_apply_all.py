"""Apply the EO re-ingestion (DevLog-021) to an eo_mod staging directory, in order:
  1. per batch eo_gf_01..24: patch.yaml, then audit_patch.yaml (when present), then coordinator_fix.yaml (when present);
  2. coordinator sweeps written from the patched rows: geometry (D1013 / D1022), symbol rate (D1021 / D1024),
     attribute basis (D1017), each applied as a patch;
  3. notes scrub (D1016);
  4. the post-merge fix files in gf/ (notes_contract_refs, post_merge_fixes, final_audit_fixes).
Then runs the batch check (eo_gf_check.check) on the result. Every patch is applied twice; the second run must make no
change (idempotence).

Usage:
  uv run --offline python scripts/eo_apply_all.py <target_dir>   # e.g. a scratch copy of data/_staging/components/eo_mod
  uv run --offline python scripts/eo_apply_all.py --in-place     # the real eo_mod batch (before the merge)
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from photonics_atlas.paths import ROOT, STAGING

GF = STAGING / "components" / "eo_mod" / "gf"


def run(cmd: list[str]) -> str:
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        raise SystemExit(f"FAILED {' '.join(cmd[-2:])}\n{out[-1500:]}")
    return out


def apply(target: Path, patch: Path) -> None:
    for i in (1, 2):
        out = run([sys.executable, str(ROOT / "scripts" / "patch_component_staging.py"), str(target), str(patch)])
        m = re.findall(r": (\d+) changes", out)
        n = int(m[-1]) if m else -1
        if i == 1:
            print(f"  {patch.parent.name}/{patch.name}: {n} changes")
        elif n != 0:
            raise SystemExit(f"{patch}: second run made {n} changes (not idempotent)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", type=Path)
    ap.add_argument("--in-place", action="store_true")
    ap.add_argument("--allow-missing", action="store_true", help="skip batches without a patch.yaml (trial runs)")
    args = ap.parse_args()
    target = STAGING / "components" / "eo_mod" if args.in_place else args.target
    if target is None:
        ap.error("give a target dir or --in-place")
    batches = sorted(p for p in GF.iterdir() if p.is_dir() and p.name.startswith("eo_gf_"))
    for b in batches:
        if not (b / "patch.yaml").exists():
            if args.allow_missing:
                print(f"  {b.name}: no patch.yaml (skipped)")
                continue
            raise SystemExit(f"{b.name}: no patch.yaml")
        for name in ("patch.yaml", "audit_patch.yaml", "coordinator_fix.yaml"):
            if (b / name).exists():
                apply(target, b / name)
    sweeps = target / "_sweeps"
    sweeps.mkdir(exist_ok=True)
    for script, out in (
        ("eo_sweep_geometry.py", "geometry.yaml"),
        ("eo_sweep_symbol_rate.py", "symbol_rate.yaml"),
        ("eo_sweep_attr_basis.py", "attr_basis.yaml"),
    ):
        print(run([sys.executable, str(ROOT / "scripts" / script), str(target), str(sweeps / out)]).splitlines()[-2])
        apply(target, sweeps / out)
    print(run([sys.executable, str(ROOT / "scripts" / "eo_scrub_notes.py"), "--write", str(target)]).splitlines()[-3:])
    # 4. post-merge fixes kept in gf/ (also applied to data/components): notes, basis, final audit (D1037-D1039).
    for name in ("notes_contract_refs.yaml", "post_merge_fixes.yaml", "final_audit_fixes.yaml"):
        if (GF / name).exists():
            apply(target, GF / name)
    sys.path.insert(0, str(ROOT / "scripts"))
    from eo_gf_check import check

    rep = check(target)
    for e in rep.errors[:100]:
        print("ERROR", e)
    print(f"errors {len(rep.errors)}")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
