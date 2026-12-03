"""Convert the EO modulator atlas device rows (data/eo/devices.csv + data/eo/evidence/*.yaml) into a component staging
batch: modulator components, long-format metric rows and component attributes (DevLog-021 D1000-D1010).

One EO device row -> one component `cmp_<paper_id>_mod_<suffix>`; every numeric EO column with a value -> one metric row
with basis, locator and note from the evidence file (derived entries -> basis derived, formula in notes). A value is not
entered when no evidence entry gives it a main-text page (p.N): it goes to pending.csv for the re-ingestion pass.

Usage:
  uv run python scripts/eo_convert_devices.py --dry-run
  uv run python scripts/eo_convert_devices.py            # writes data/_staging/components/eo_mod/
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from typing import Any

import yaml

from photonics_atlas.csvio import read_csv, split_list, write_csv
from photonics_atlas.paths import ROOT, STAGING, eo_data
from photonics_atlas.runlog import RunLog
from photonics_atlas.schema import columns, load_parameters

OUT = STAGING / "components" / "eo_mod"

CLASS = {
    "mzm": "mzm",
    "plasmonic_mzm": "mzm",
    "iq_mzm": "iq_mzm",
    "ring": "ring",
    "resonator": "cavity",
    "eam": "eam",
    "phase_shifter": "phase",
    "free_space": "free_space",
    "other": "other",
}
MATERIAL = {
    "lithium_niobate": "LiNbO3",
    "lithium_tantalate": "LiTaO3",
    "barium_titanate": "BaTiO3",
    "eo_polymer": "EO polymer",
    "ferroelectric_nematic_lc": "ferroelectric nematic LC",
    "pzt": "PZT",
    "plzt": "PLZT",
    "strontium_titanate": "SrTiO3",
    "ktn": "KTN",
    "inp_mqw": "InP MQW",
    "algaas_gaas": "AlGaAs / GaAs",
    "silicon_plasma_dispersion": "Si (plasma dispersion)",
    "germanium_silicon_eam": "GeSi",
    "graphene_2d": "graphene / 2D",
    "transparent_conducting_oxide": "TCO",
}
IL_SCOPE = {
    "device_total": ("device_total", ""),
    "phase_section_only": ("per_component", "phase section only"),
    "excess_over_reference": ("on_chip_excess", "excess over a reference waveguide"),
    "free_space": ("device_total", "free-space device"),
    "undefined": ("unspecified", "scope not defined by the source"),
    "": ("unspecified", "scope not defined by the source"),
}
BW_REF = {"dc": "dc", "1ghz": "1 GHz", "10ghz": "10 GHz", "low_freq_unstated": "low frequency (not stated)"}
ENUM_ATTRS = (
    "eo_material",
    "eo_effect",
    "integration",
    "electrode_type",
    "drive",
    "vpi_convention",
    "temperature_class",
)
TEXT_ATTRS = ("crystal_cut", "waveguide_orientation", "electrode_metal", "substrate", "modulation_format", "driver")
ROW_BASIS = {  # row-level basis column used when the evidence entry has no basis
    "vpi_dc_v": "vpi_basis",
    "vpi_rf_v": "vpi_basis",
    "vpil_dc_vcm": "vpi_basis",
    "vpil_rf_vcm": "vpi_basis",
    "bw3db_ghz": "bw_basis",
    "bw6db_ghz": "bw_basis",
    "eo_rolloff_db": "bw_basis",
    "il_onchip_db": "il_basis",
    "il_fiber_to_fiber_db": "il_basis",
    "extinction_ratio_db": "il_basis",
}
PAGE = re.compile(r"\bpp?\.\s?([0-9]+(?:-[0-9]+)?)")


def fmt(x: float) -> str:
    return f"{x:.10g}"


def ghz(v: str) -> str:
    return f"{v} GHz"


def locator(raw: str) -> str | None:
    """Evidence locator -> component locator starting with p.N, or None when it names no main-text page."""
    s = raw.strip()
    if re.match(r"^p\.[0-9]+", s):
        return s
    if re.search(r"supp", s, re.I):
        return None
    m = PAGE.search(s)
    if not m:
        return None
    rest = (s[: m.start()] + s[m.end() :]).strip(" ,;")
    rest = re.sub(r"\s*[,;]\s*[,;]\s*", "; ", rest)
    return f"p.{m.group(1)}" + (f", {rest}" if rest else "")


class Converter:
    def __init__(self) -> None:
        self.eo = eo_data()
        self.devices = read_csv(self.eo / "devices.csv")
        self.params: dict[str, dict[str, Any]] = load_parameters()["parameters"]
        self.ev: dict[tuple[str, str], dict[str, Any]] = {}
        self.derived: dict[tuple[str, str], dict[str, Any]] = {}
        self.verified: dict[str, str] = {}
        for f in sorted((self.eo / "evidence").glob("*.yaml")):
            y = yaml.safe_load(f.read_text()) or {}
            self.verified[y.get("paper_id", f.stem)] = str(y.get("verified_on") or "")
            for e in y.get("entries") or []:
                self.ev[(e["device_id"], e["field"])] = e
            for d in y.get("derived") or []:
                self.derived[(d["device_id"], d["field"])] = d
        sources = {r["source_id"] for r in read_csv(ROOT / "data" / "registry" / "sources.csv")}
        self.sources = sources
        self.comps: list[dict[str, str]] = []
        self.mets: list[dict[str, str]] = []
        self.attrs: list[dict[str, str]] = []
        self.pending: list[dict[str, str]] = []
        self.stats: Counter[str] = Counter()
        self.fields_used: set[str] = set()

    # ---- evidence
    def evidence(self, d: dict[str, str], field: str) -> tuple[str, str, str] | None:
        """(basis, locator, note) for a value, or None (pending)."""
        did = d["device_id"]
        e = self.ev.get((did, field))
        dv = self.derived.get((did, field))
        if e:
            loc = locator(str(e.get("locator") or ""))
            if loc is None:
                self.pend(d, field, f"evidence locator without a main-text page: {e.get('locator')!r}")
                return None
            basis = {"predicted": "simulated"}.get(str(e.get("basis")), str(e.get("basis") or ""))
            if not basis:
                basis = d.get(ROW_BASIS.get(field, ""), "") or ""
            note = str(e.get("note") or "")
            if dv:
                note = (note + "; " if note else "") + f"formula: {dv['formula']}"
            if not basis:
                self.pend(d, field, "no basis")
                return None
            return basis, loc, note
        if dv:
            loc = locator(str(dv.get("locator") or "")) if dv.get("locator") else None
            for inp in dv.get("inputs") or []:
                if loc:
                    break
                ie = self.ev.get((did, inp))
                loc = locator(str(ie.get("locator") or "")) if ie else None
            if loc is None:
                self.pend(d, field, "derived value whose inputs have no main-text page")
                return None
            return str(dv.get("basis") or "derived"), loc, f"formula: {dv['formula']}"
        self.pend(d, field, "no evidence entry")
        return None

    def pend(self, d: dict[str, str], field: str, why: str) -> None:
        self.pending.append(
            {"device_id": d["device_id"], "paper_id": d["paper_id"], "field": field, "value": d[field], "why": why}
        )
        self.stats["pending"] += 1

    # ---- rows
    def run(self) -> None:
        phys: dict[str, list[dict[str, str]]] = defaultdict(list)
        for d in self.devices:
            if d["physical_device_id"]:
                phys[d["physical_device_id"]].append(d)
        seen: set[str] = set()
        for d in self.devices:
            pid = d["paper_id"]
            suffix = re.sub(r"[^a-z0-9]+", "_", d["device_id"][len(pid) + 1 :].lower()).strip("_")
            cid = f"cmp_{re.sub(r'[^a-z0-9]+', '_', pid.lower())}_mod_{suffix}"
            if cid in seen:
                raise SystemExit(f"duplicate component id {cid}")
            seen.add(cid)
            if f"eo:{pid}" not in self.sources:
                raise SystemExit(f"source eo:{pid} not in sources.csv")
            self.component(d, cid, phys)

    def component(self, d: dict[str, str], cid: str, phys: dict[str, list[dict[str, str]]]) -> None:
        tags = split_list(d["tags"])
        if d["device_class"] == "plasmonic_mzm" and "plasmonic" not in tags:
            tags.append("plasmonic")
        core = d["epitaxy_or_stack"]
        if not core and d["eo_material"] in MATERIAL:
            core = MATERIAL[d["eo_material"]] + (f", {d['crystal_cut']}" if d["crystal_cut"] else "")
        notes = [d["notes"]] if d["notes"] else []
        if d["optical_input_power_dbm"]:
            notes.append(f"Optical input power at the device {d['optical_input_power_dbm']} dBm.")
        sib = [x for x in phys.get(d["physical_device_id"], []) if x["device_id"] != d["device_id"]]
        if sib:
            notes.append("Same physical device as: " + "; ".join(x["device_label"] for x in sib) + ".")
        self.comps.append(
            {
                "component_id": cid,
                "source_id": f"eo:{d['paper_id']}",
                "class": "modulator." + CLASS[d["device_class"]],
                "label": d["device_label"],
                "row_kind": "fabricated" if d["row_kind"] == "device" else "design",
                "host_device_ids": d["device_id"],
                "platform": d["waveguide_platform"],
                "core_material": core,
                "cladding": d["cladding"],
                "fab_org_ids": "",
                "facility_org_ids": "",
                "process_name": "",
                "test_structure": "",
                "tags": ";".join(tags),
                "verified_on": self.verified.get(d["paper_id"]) or "2026-10-07",
                "notes": " ".join(notes),
            }
        )
        self.stats["components"] += 1
        for a in ENUM_ATTRS + TEXT_ATTRS:
            if d[a]:
                e = self.ev.get((d["device_id"], a))
                loc = locator(str(e.get("locator") or "")) if e else None
                basis = str(e.get("basis") or "") if e and loc else ""
                self.attrs.append(
                    {
                        "component_id": cid,
                        "attribute": a,
                        "value": d[a],
                        "basis": {"predicted": "simulated"}.get(basis, basis),
                        "locator": loc or "",
                        "notes": str(e.get("note") or "") if e and loc else "",
                    }
                )
                self.stats["attributes"] += 1
        self.metrics(d, cid)

    def metrics(self, d: dict[str, str], cid: str) -> None:
        quals = {k: v for k, _, v in (q.partition(":") for q in split_list(d["qualifiers"]))}
        n = 0

        def add(field: str, param: str, value: str | None = None, cond: list[str] | None = None, **extra: str) -> None:
            nonlocal n
            self.fields_used.add(field)
            if not d[field]:
                return
            ev = self.evidence(d, field)
            if ev is None:
                return
            basis, loc, note = ev
            p = self.params[param]
            perf = p["kind"] == "performance"
            n += 1
            row = dict.fromkeys(columns("component_metrics"), "")
            q = quals.get(field, "")
            row.update(
                metric_id=f"{cid}-m{n}",
                component_id=cid,
                parameter=param,
                value=value if value is not None else d[field],
                unit=str(p["unit"]),
                qualifier=q if q in ("lt", "gt", "approx", "le", "ge") else "",
                condition="; ".join(c for c in (cond or []) if c),
                basis=basis,
                locator=loc,
                notes=note,
            )
            if value is not None and value != d[field]:  # D256: a unit conversion is derived, printed value in notes
                row["basis"] = "derived"
                row["notes"] = (note + "; " if note else "") + (
                    f"unit converted from {d[field]} {UNIT_FROM[field]} (basis of the stored value: {basis})"
                )
            if perf:
                if d["wavelength_nm"]:
                    row["wavelength_nm"] = d["wavelength_nm"]
                if d["band"]:
                    row["band"] = d["band"]
                if row["wavelength_nm"] or row["band"]:
                    row["wavelength_inferred"] = "true"
                    row["notes"] = (row["notes"] + "; " if row["notes"] else "") + (
                        "wavelength from the device's operating wavelength"
                    )
                elif "wavelength" in (p.get("conditions") or []):
                    row["band"] = "unspecified"
                    row["notes"] = (row["notes"] + "; " if row["notes"] else "") + "no operating wavelength stated"
                if d["temperature_k"]:
                    row["temperature_k"] = d["temperature_k"]
                if d["statistic"] and field in HEADLINE:
                    row["statistic"] = d["statistic"]
            row.update(extra)
            self.mets.append(row)
            self.stats["metrics"] += 1
            self.stats[f"param:{param}"] += 1

        vpi_f = [f"at {ghz(d['vpi_dc_freq_ghz'])}"] if d["vpi_dc_freq_ghz"] else ["dc or <= 1 GHz"]
        rf_f = [f"at {ghz(d['vpi_rf_freq_ghz'])}"] if d["vpi_rf_freq_ghz"] else []
        bw_cond = []
        ref = d["bw3db_reference"]
        if ref == "other" and d["bw3db_reference_freq_ghz"]:
            bw_cond.append(f"referenced to {ghz(d['bw3db_reference_freq_ghz'])}")
        elif ref in BW_REF:
            bw_cond.append(f"referenced to {BW_REF[ref]}")
        if d["bw_measured_to_ghz"]:
            bw_cond.append(f"measured to {ghz(d['bw_measured_to_ghz'])}")
        method = d["bw_method"] or ""
        il_scope, il_note = IL_SCOPE[d["il_onchip_scope"]]
        pin = [f"optical input {d['optical_input_power_dbm']} dBm"] if d["optical_input_power_dbm"] else []
        er = d["er_type"]
        er_param = "dynamic_extinction_db" if er == "dynamic" else "extinction_db"
        er_cond = {"static": "static (dc) ER", "resonance_dip": "resonance dip", "dynamic": "eye ER"}.get(
            er, "ER type not stated"
        )

        add("vpi_dc_v", "v_pi_v", cond=vpi_f, bias_v=d["bias_for_vpi_v"])
        add("vpi_mzm_pushpull_dc_v", "v_pi_v", cond=["push-pull MZM equivalent", *vpi_f])
        add("vpi_rf_v", "v_pi_rf_v", cond=rf_f)
        add("vpil_dc_vcm", "vpi_l_v_cm", cond=vpi_f)
        add("vpil_rf_vcm", "vpi_l_rf_v_cm", cond=rf_f)
        add("bw3db_ghz", "bw3db_ghz", cond=bw_cond, method=method)
        add("bw6db_ghz", "bw6db_ghz", cond=bw_cond, method=method)
        roll = [f"at {ghz(d['eo_rolloff_freq_ghz'])}"] if d["eo_rolloff_freq_ghz"] else []
        add("eo_rolloff_db", "eo_rolloff_db", cond=roll, method=method)
        add(
            "il_onchip_db",
            "insertion_loss_db",
            cond=[il_note, *pin],
            scope=il_scope,
            ref_plane="on_chip",
            includes=d["il_onchip_includes"],
            excludes=d["il_onchip_excludes"],
        )
        add("il_fiber_to_fiber_db", "insertion_loss_db", cond=pin, scope="fiber_to_fiber", ref_plane="fiber")
        add("extinction_ratio_db", er_param, cond=[er_cond, *pin])
        add("prop_loss_db_per_cm", "prop_loss_db_per_cm")
        add("r_eff_pm_per_v", "r_eff_pm_per_v")
        add("drive_vpp_v", "drive_vpp_v")
        add("max_baud_gbd", "symbol_rate_gbd")
        add("max_line_rate_gbps", "data_rate_gbps")
        add("max_net_rate_gbps", "net_data_rate_gbps")
        e_pj = fmt(float(d["energy_per_bit_fj"]) / 1000) if d["energy_per_bit_fj"] else None
        add("energy_per_bit_fj", "energy_pj_per_bit", value=e_pj)
        add("capacitance_ff", "capacitance_ff")
        add("q_loaded", "q_loaded")
        add("fsr_nm", "fsr_nm")
        t_pm = fmt(float(d["tuning_nm_per_v"]) * 1000) if d["tuning_nm_per_v"] else None
        add("tuning_nm_per_v", "tuning_efficiency_pm_per_v", value=t_pm)
        rff = [f"at {ghz(d['rf_loss_freq_ghz'])}"] if d["rf_loss_freq_ghz"] else []
        add("rf_loss_db_per_cm", "rf_loss_db_per_cm", cond=rff)
        add("z0_ohm", "z0_ohm")
        add("n_rf", "n_rf")
        add("ng_opt", "group_index")
        add("optical_power_handling_dbm", "power_handling_dbm")
        l_um = fmt(float(d["length_mm"]) * 1000) if d["length_mm"] else None
        add("length_mm", "length_um", value=l_um)
        add("eo_film_thickness_nm", "eo_film_thickness_nm")
        add("etch_depth_nm", "etch_depth_nm")
        add("slab_thickness_nm", "slab_thickness_nm")
        add("rib_width_nm", "width_nm", cond=["rib (top) width"])
        add("sidewall_angle_deg", "sidewall_angle_deg")
        add("electrode_gap_um", "electrode_gap_um")
        add("signal_width_um", "signal_width_um")
        add("electrode_thickness_um", "electrode_thickness_um")
        add("buffer_oxide_um", "buffer_oxide_um")
        if n == 0 or not any(
            self.params[m["parameter"]]["kind"] == "performance" for m in self.mets if m["component_id"] == cid
        ):
            self.stats["no_performance"] += 1


UNIT_FROM = {"energy_per_bit_fj": "fJ/bit", "tuning_nm_per_v": "nm/V", "length_mm": "mm"}
HEADLINE = {
    "vpi_dc_v",
    "vpi_rf_v",
    "vpil_dc_vcm",
    "vpil_rf_vcm",
    "bw3db_ghz",
    "bw6db_ghz",
    "il_onchip_db",
    "il_fiber_to_fiber_db",
    "extinction_ratio_db",
}
MAPPED_OR_CONDITION = {
    # identity / categorical / row-level helpers handled outside the metric map
    "device_id", "paper_id", "device_label", "physical_device_id", "device_class", "row_kind", "tags",
    "waveguide_platform", "epitaxy_or_stack", "cladding", "notes", "evidence_ref", "qualifiers", "statistic",
    "wavelength_nm", "band", "temperature_k", "vpi_dc_freq_ghz", "vpi_rf_freq_ghz", "bias_for_vpi_v", "vpi_basis",
    "bw3db_reference", "bw3db_reference_freq_ghz", "bw_method", "bw_measured_to_ghz", "eo_rolloff_freq_ghz", "bw_basis",
    "il_onchip_scope", "il_onchip_includes", "il_onchip_excludes", "er_type", "optical_input_power_dbm", "il_basis",
    "rf_loss_freq_ghz", *ENUM_ATTRS, *TEXT_ATTRS,
}  # fmt: skip


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    with RunLog("eo_convert_devices", args.dry_run) as log:
        c = Converter()
        c.run()
        # every EO column must be mapped to a metric, a condition or an attribute; an unmapped one would be dropped
        unmapped = sorted(k for k in c.devices[0] if k not in MAPPED_OR_CONDITION and k not in c.fields_used)
        if unmapped:
            log.info(f"ERROR unmapped EO columns: {unmapped}")
            return 1
        for k, v in sorted(c.stats.items()):
            log.info(f"{k}: {v}")
        why = Counter(p["why"].split(":")[0] for p in c.pending)
        log.info(f"pending by reason: {dict(why)}")
        log.event("convert", "ok", **{k: v for k, v in c.stats.items() if not k.startswith("param:")})
        if args.dry_run:
            return 0
        OUT.mkdir(parents=True, exist_ok=True)
        for rows in (c.comps, c.mets, c.attrs):
            for r in rows:
                for key, val in r.items():
                    r[key] = " ".join(str(val).split()) if key == "notes" else str(val).strip()
        write_csv(OUT / "components.csv", columns("components"), c.comps)
        write_csv(OUT / "component_metrics.csv", columns("component_metrics"), c.mets)
        write_csv(OUT / "component_attributes.csv", columns("component_attributes"), c.attrs)
        write_csv(OUT / "pending.csv", ["device_id", "paper_id", "field", "value", "why"], c.pending)
        log.info(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
