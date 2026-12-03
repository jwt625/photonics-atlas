"""Write the coordinator patch of DevLog-021 D1017: converted attribute rows that record a stated fabrication choice
(crystal cut, electrode metal, substrate, waveguide orientation, electrode type) with basis `measured` move to
`design_target`, unless their note names a measurement (SEM, TEM, XRD, AFM, profilometer, resistivity, ...) or a batch
patch already set that row. Reads the unpatched eo_mod batch and every gf/*/(audit_)patch.yaml; writes a patch YAML.

Usage: uv run --offline python scripts/eo_sweep_attr_basis.py [batch_dir] [out.yaml]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

from photonics_atlas.csvio import read_csv
from photonics_atlas.paths import STAGING

ATTRS = {"crystal_cut", "electrode_metal", "substrate", "waveguide_orientation", "electrode_type"}
MEAS = re.compile(
    r"\b(SEM|TEM|STEM|XRD|AFM|EDX|EDS|XPS|Raman|ellipsomet\w*|profilomet\w*|resistivit\w*|measured|micrograph|"
    r"cross[- ]section image)\b",
    re.I,
)


def touched(gf: Path) -> set[str]:
    keys: set[str] = set()
    for p in sorted(gf.glob("*/*patch.yaml")):
        d = yaml.safe_load(p.read_text()) or {}
        keys |= set((d.get("attributes") or {}).keys())
        for r in (d.get("delete_attributes") or []) + (d.get("add_attributes") or []):
            keys.add(f"{r['component_id']}|{r['attribute']}|{r['value']}")
        for r in d.get("delete_components") or []:
            keys.add(f"{r['id']}|*")
    return keys


def main() -> int:
    batch = Path(sys.argv[1]) if len(sys.argv) > 1 else STAGING / "components" / "eo_mod"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else batch / "gf" / "coordinator_attr_basis.yaml"
    skip = touched(STAGING / "components" / "eo_mod" / "gf")
    ops: dict[str, dict[str, str]] = {}
    kept = 0
    for a in read_csv(batch / "component_attributes.csv"):
        if a["attribute"] not in ATTRS or a["basis"] != "measured":
            continue
        k = f"{a['component_id']}|{a['attribute']}|{a['value']}"
        if k in skip or f"{a['component_id']}|*" in skip:
            continue
        if MEAS.search(a["notes"]):
            kept += 1
            continue
        ops[k] = {"basis": "design_target", "why": "D1017: a stated fabrication choice, not a measurement (D402)"}
    out.write_text(yaml.safe_dump({"attributes": ops}, sort_keys=True, allow_unicode=True, width=200))
    print(
        f"{len(ops)} attribute rows -> design_target; {kept} kept measured (note names a measurement); "
        f"{len(skip)} keys set by batch patches skipped"
    )
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
