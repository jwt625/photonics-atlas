"""Write the geometry coordinator patch of DevLog-021, read from the patched eo_mod staging batch:
  D1013  on modulators whose active material is a semiconductor device layer (Si plasma dispersion, Ge / GeSi EAM,
         InP MQW, AlGaAs / GaAs) the layer thickness moves from eo_film_thickness_nm to core_thickness_nm;
  D1022  the EO column buffer_oxide_um held both the buried oxide below the film and the buffer between waveguide and
         electrodes: rows that describe the buried / lower oxide move to box_thickness_um (same unit, um); rows about
         the layer under the electrodes stay buffer_oxide_um.
  D1027  electrical rows (RF loss, Z0, RF index, capacitance) that carry the device's optical wavelength only because
         the converter copied it (wavelength_inferred true) lose that wavelength, band and the converter's note.
A moved row is skipped when its component already has the target parameter with the same value (no duplicate).

Usage: uv run --offline python scripts/eo_sweep_geometry.py [batch_dir] [out.yaml] [--list]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

from photonics_atlas.csvio import read_csv
from photonics_atlas.paths import STAGING

ELECTRICAL = {"rf_loss_db_per_cm", "z0_ohm", "n_rf", "capacitance_ff"}
CONV_NOTE = re.compile(r";?\s*wavelength from the device's operating wavelength")
SEMI = {"silicon_plasma_dispersion", "germanium_silicon_eam", "inp_mqw", "algaas_gaas"}
BOXW = re.compile(r"\bBOX\b|buried", re.I)
ELEC = re.compile(r"electrode|CL-?TWE|\bmetal\b|gat(?:e|ing) (?:oxide|dielectric)|top plate", re.I)
NEGATED = re.compile(r"\bnot (?:the )?(?:BOX|buri\w*)[^;,.)]*", re.I)


def is_electrode_buffer(notes: str, value: str) -> bool:
    if ELEC.search(re.split(r"[;.](?:\s|$)", notes, maxsplit=1)[0]):
        return True  # the note's first clause describes the layer under the electrodes
    notes = NEGATED.sub("", notes)
    if BOXW.search(notes):
        return False
    if ELEC.search(notes):
        return True
    try:
        v = float(value)
    except ValueError:
        return False
    return v < 1 and re.search(r"\bbuffer\b", notes, re.I) is not None


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    batch = Path(args[0]) if args else STAGING / "components" / "eo_mod"
    out = Path(args[1]) if len(args) > 1 else batch / "gf" / "coordinator_geometry.yaml"
    listing = "--list" in sys.argv
    mat: dict[str, set[str]] = {}
    for a in read_csv(batch / "component_attributes.csv"):
        if a["attribute"] == "eo_material":
            mat.setdefault(a["component_id"], set()).add(a["value"])
    ms = read_csv(batch / "component_metrics.csv")
    have = {(m["component_id"], m["parameter"], m["value"]) for m in ms}
    ops: dict[str, dict[str, str]] = {}
    n = {"core": 0, "box": 0, "kept_buffer": 0, "dup": 0, "rf_wavelength": 0}
    for m in ms:
        cid, p = m["component_id"], m["parameter"]
        if p in ELECTRICAL and m["wavelength_inferred"] == "true" and m["wavelength_nm"]:
            ops[m["metric_id"]] = {
                "wavelength_nm": "",
                "band": "",
                "wavelength_inferred": "",
                "notes": CONV_NOTE.sub("", m["notes"]).strip(),
                "why": "D1027: an electrical quantity; the optical wavelength was only copied from the device row",
            }
            n["rf_wavelength"] += 1
            continue
        if p == "eo_film_thickness_nm":
            mset = mat.get(cid, set())
            if not mset or not mset <= SEMI:
                continue
            target = "core_thickness_nm"
            why = "D1013: semiconductor device layer (" + ", ".join(sorted(mset)) + ") is the core, not an EO film"
            key = "core"
        elif p == "buffer_oxide_um":
            if is_electrode_buffer(m["notes"], m["value"]):
                n["kept_buffer"] += 1
                if listing:
                    print("  keep buffer", m["metric_id"], m["value"], "|", m["notes"][:110])
                continue
            target, why = (
                "box_thickness_um",
                "D1022: buried / lower oxide below the film, not the buffer under the electrodes",
            )
            key = "box"
        else:
            continue
        if (cid, target, m["value"]) in have:
            n["dup"] += 1
            print(f"DUP {m['metric_id']}: {target} {m['value']} already on the component (delete by hand if needed)")
            continue
        ops[m["metric_id"]] = {"parameter": target, "why": why}
        n[key] += 1
        if listing:
            print(f"  {key:4s}", m["metric_id"], m["value"], "|", m["notes"][:110])
    out.write_text(yaml.safe_dump({"metrics": ops}, sort_keys=True, allow_unicode=True, width=200))
    print(n)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
