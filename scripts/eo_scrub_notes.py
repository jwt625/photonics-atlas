"""Scrub EO-atlas vocabulary from the notes of the eo_mod staging batch (DevLog-021): EO column names become this atlas's
parameter names (same unit) or plain words, and references to the EO schema's lettered conventions ("convention (y)")
are removed. Run after all patches are applied and before the merge. Prints counts and samples; --write saves.

Usage: uv run --offline python scripts/eo_scrub_notes.py [--write] [batch_dir]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from photonics_atlas.csvio import read_csv, write_csv
from photonics_atlas.paths import STAGING

TABLES = ("components", "component_metrics", "component_attributes")

# EO column -> this atlas's parameter (same unit) or plain words (unit differs or no parameter).
RENAME = {
    "max_baud_gbd": "symbol_rate_gbd",
    "max_line_rate_gbps": "data_rate_gbps",
    "max_net_rate_gbps": "net_data_rate_gbps",
    "ng_opt": "group_index",
    "optical_power_handling_dbm": "power_handling_dbm",
    "rib_width_nm": "width_nm",
    "vpi_dc_v": "v_pi_v",
    "vpi_rf_v": "v_pi_rf_v",
    "vpil_dc_vcm": "vpi_l_v_cm",
    "vpil_rf_vcm": "vpi_l_rf_v_cm",
    "extinction_ratio_db": "extinction_db",
    "vpi_mzm_pushpull_dc_v": "push-pull MZM Vpi",
    "energy_per_bit_fj": "energy per bit",
    "tuning_nm_per_v": "tuning efficiency",
    "length_mm": "electrode length",
    "il_onchip_db": "on-chip insertion loss",
    "il_onchip_scope": "on-chip insertion-loss scope",
    "il_fiber_to_fiber_db": "fiber-to-fiber insertion loss",
    "physical_device_id": "physical device",
    "bw_measured_to_ghz": "measured-to frequency",
    "bw_method": "bandwidth method",
    "bw3db_reference": "bandwidth reference",
    "er_type": "extinction-ratio type",
    "foundry_or_fab": "fab",
    "device_class": "device class",
    "vpi_dc_freq_ghz": "Vpi frequency",
    "vpi_rf_freq_ghz": "Vpi frequency",
    "bias_for_vpi_v": "Vpi bias",
    "optical_input_power_dbm": "optical input power",
    "eo_rolloff_freq_ghz": "roll-off frequency",
    "max_baud": "maximum symbol rate",
}
RENAME_RE = re.compile(r"\b(" + "|".join(sorted(map(re.escape, RENAME), key=len, reverse=True)) + r")\b")
# "vpi_rf_*" style wildcards
WILD = [(re.compile(r"\bvpi_rf_\*"), "v_pi_rf_v / vpi_l_rf_v_cm"), (re.compile(r"\bvpi_\*"), "Vpi values")]

LETTER = r"\(?(?:[b-z]|aa|bb|cc|dd|ee|ff|gg)\)?"  # EO schema conventions (a)..(gg); bare 'a' is too ambiguous
CONV = [
    (re.compile(r"\s*\(convention " + LETTER + r"\)"), ""),  # "... (convention y)" / "(convention (d))"
    (re.compile(r"\(([^()]*?),\s*convention " + LETTER + r"\)"), r"(\1)"),  # "(notes, convention y)"
    (re.compile(r"\(convention " + LETTER + r",\s*([^()]*?)\)"), r"(\1)"),  # "(convention y, notes only)"
    (re.compile(r",?\s*per convention " + LETTER), ""),  # "proposed per convention (x)"
    (re.compile(r"\s*\(per convention " + LETTER + r"\)"), ""),
    (re.compile(r"which convention m would place in the DC columns"), "which would make it a quasi-static entry"),
    (re.compile(r"\s*(?:under|by) convention " + LETTER + r"(?=[;:.,)]|$)"), ""),
    (re.compile(r"[;,]?\s*convention " + LETTER + r"(?=[;:.,)]|$)"), ""),  # trailing "; convention y."
]


# Internal review / batch ids (rule: no internal shorthands in served text): "(audit F17, 2026-10-03)", "the
# 2026-10-03 EO audit F6", "(eo_gf_03, ...)", "audit R2-F4".
AUDIT = [
    (re.compile(r",\s*Contract v\d+(?=\))"), ""),
    (re.compile(r"\s*\(Contract v\d+\)"), ""),
    (re.compile(r"\s*\(D\d{3,4}[a-z]?(?:\s*[/,;]\s*D\d{3,4}[a-z]?)+\)"), ""),
    (re.compile(r",?\s*(?:measured )?(?:per|see|under) D\d{3,4}[a-z]?"), ""),
    (re.compile(r"\(D\d{3,4}[a-z]?[,;]\s*"), "("),
    (re.compile(r"[,;]\s*D\d{3,4}[a-z]?(?=\))"), ""),
    (re.compile(r"([;(]\s*)D\d{3,4}[a-z]?\s+(?=[a-z])"), r"\1"),
    (re.compile(r"\s*\((?:EO )?audit (?:R\d+-)?F\d+[a-z]?(?:,\s*\d{4}-\d{2}-\d{2})?\)"), ""),
    (re.compile(r"\s*\(eo_gf_\d+[^()]*\)"), ""),
    (re.compile(r",?\s*(?:per |by |in |see )?(?:the )?(?:\d{4}-\d{2}-\d{2} )?(?:EO )?audit (?:R\d+-)?F\d+[a-z]?"), ""),
    (re.compile(r",?\s*(?:per |in |see )?eo_gf_\d+(?: audit)?"), ""),
    (
        re.compile(
            r"\s*\((?:per |see )?(?:(?:SKILL )?rule \d+[a-z]?|D\d{2,4}[a-z]?)(?:,\s*(?:rule \d+[a-z]?|D\d{2,4}[a-z]?))*\)"
        ),
        "",
    ),
    (re.compile(r",\s*(?:per |see )?(?:SKILL )?rule \d+[a-z]?(?=\))"), ""),
]


def scrub(s: str) -> str:
    t = RENAME_RE.sub(lambda m: RENAME[m.group(1)], s)
    for rx, w in WILD:
        t = rx.sub(w, t)
    for rx, w in CONV + AUDIT:
        t = rx.sub(w, t)
    t = re.sub(r"\s+([;,)])", r"\1", t)
    t = re.sub(r"\(\s*\)", "", t)
    return " ".join(t.split())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("batch", nargs="?", type=Path, default=STAGING / "components" / "eo_mod")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    left = re.compile(
        r"convention \(?(?:[b-z]|aa|bb|cc|dd|ee|ff|gg)\)?(?![a-z])|audit (?:R\d+-)?F\d|eo_gf_\d|\brule \d|\bD\d{3,4}\b|Contract v\d"
    )
    for t in TABLES:
        path = args.batch / f"{t}.csv"
        rows = read_csv(path)
        n = 0
        for r in rows:
            new = scrub(r.get("notes", ""))
            if new != r.get("notes", ""):
                if n < 4:
                    print(f"--- {t}\n  {r['notes'][:300]}\n  {new[:300]}")
                r["notes"] = new
                n += 1
            hit = left.search(r.get("notes", ""))
            if hit:
                print(f"LEFT {t}: {hit.group(0)!r} in {r['notes'][:200]}")
        print(f"{t}: {n} notes changed")
        if args.write and n:
            write_csv(path, list(rows[0].keys()), rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
