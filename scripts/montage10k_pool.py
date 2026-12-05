"""Candidate pool for the 10k-components montage (DevLog-022).

Per montage class: open-access / arXiv papers with a cached PDF whose figure captions mention a device image
(SEM, micrograph, photograph, ...), ranked by the class headline metric. Writes one JSONL per class to
cache/showcase_video/montage10k/pool/. Read-only on data/ and references/.

    uv run python scripts/montage10k_pool.py [--dry-run]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cache/showcase_video/montage10k/pool"

# key, label on screen, families, headline parameter, direction
CLASSES = [
    ("waveguide", "Waveguides", ["waveguide_platform"], "prop_loss_db_per_cm", "min"),
    ("fiber_coupler", "Fiber-to-chip couplers", ["fiber_chip_coupler"], "insertion_loss_db", "min"),
    ("chip_coupler", "Chip-to-chip couplers", ["chip_chip_coupler"], "insertion_loss_db", "min"),
    ("splitter", "Splitters", ["splitter"], "excess_loss_db", "min"),
    ("crossing", "Crossings", ["crossing"], "crossing_loss_db", "min"),
    ("reflector", "Reflectors", ["reflector"], "reflectivity_pct", "max"),
    ("resonator", "Resonators", ["resonator"], "q_intrinsic", "max"),
    ("wdm", "Wavelength filters", ["wdm"], "insertion_loss_db", "min"),
    ("mode_pol", "Mode and polarization converters", ["mode_converter", "polarization"], "insertion_loss_db", "min"),
    ("phase_shifter", "Phase shifters", ["phase_shifter"], "p_pi_mw", "min"),
    ("switch", "Switches", ["switch_fabric"], "n_outputs", "max"),
    ("modulator", "Modulators", ["modulator"], "bw3db_ghz", "max"),
    ("photodetector", "Photodetectors", ["photodetector"], "bw3db_ghz", "max"),
    ("laser", "Lasers", ["laser"], "output_power_mw", "max"),
    ("amplifier", "Amplifiers", ["amplifier"], "gain_db", "max"),
    ("freq_converter", "Frequency converters", ["frequency_converter"], "power_conversion_efficiency_pct", "max"),
    ("emitter", "Beam emitters", ["free_space_emitter"], "n_channels", "max"),
    ("isolator", "Isolators and circulators", ["nonreciprocal"], "isolation_db", "max"),
]

# Option C beat grid (owner 2026-12-04): 48 intervals of 12 sixteenths -> 48 component types. Entries name a
# family ("laser") or a subclass ("laser.dfb"); a subclass entry wins over a family entry.
TYPES48 = [
    ("wg_straight", "Low-loss waveguides", ["waveguide_platform.straight"], "prop_loss_db_per_cm", "min"),
    ("wg_bend", "Waveguide bends", ["waveguide_platform.bend"], "bend_loss_db_per_90", "min"),
    ("wg_transition", "Tapers and layer transitions", ["waveguide_platform.transition"], "insertion_loss_db", "min"),
    ("edge_coupler", "Edge couplers", ["fiber_chip_coupler.edge"], "insertion_loss_db", "min"),
    ("grating_coupler", "Grating couplers", ["fiber_chip_coupler.grating"], "insertion_loss_db", "min"),
    ("chip_coupler", "Chip-to-chip couplers and wire bonds",
     ["chip_chip_coupler", "fiber_chip_coupler.photonic_wire_bond"], "insertion_loss_db", "min"),
    ("mmi", "MMI splitters", ["splitter.mmi"], "excess_loss_db", "min"),
    ("dc", "Directional couplers", ["splitter.directional_coupler"], "excess_loss_db", "min"),
    ("ybranch", "Y-branches and adiabatic splitters", ["splitter.y_branch", "splitter.adiabatic"], "excess_loss_db", "min"),
    ("crossing", "Waveguide crossings", ["crossing"], "crossing_loss_db", "min"),
    ("bragg", "Bragg reflectors", ["reflector.bragg"], "reflectivity_pct", "max"),
    ("mirror", "Loop mirrors and other reflectors", ["reflector.loop_mirror", "reflector.other"], "reflectivity_pct", "max"),
    ("ring", "Ring resonators", ["resonator.ring"], "q_intrinsic", "max"),
    ("disk", "Disk and wedge resonators", ["resonator.disk"], "q_intrinsic", "max"),
    ("phc", "Photonic crystal cavities", ["resonator.photonic_crystal"], "q_intrinsic", "max"),
    ("coupled_rings", "Coupled-ring resonators", ["resonator.coupled_rings"], "q_intrinsic", "max"),
    ("ring_filter", "Ring filters", ["wdm.mrr"], "insertion_loss_db", "min"),
    ("awg", "Arrayed waveguide gratings", ["wdm.awg"], "insertion_loss_db", "min"),
    ("mzi_filter", "Cascaded-MZI filters and interleavers", ["wdm.cascaded_mzi", "wdm.interleaver"], "insertion_loss_db", "min"),
    ("cdc", "Contra-directional and Bragg filters", ["wdm.bragg_cdc", "resonator.bragg"], "insertion_loss_db", "min"),
    ("mode_conv", "Mode converters", ["mode_converter.converter"], "insertion_loss_db", "min"),
    ("mdm", "Mode multiplexers", ["mode_converter.mdm_mux"], "insertion_loss_db", "min"),
    ("psr", "Polarization splitter-rotators", ["polarization.psr"], "insertion_loss_db", "min"),
    ("pbs", "Polarization beam splitters", ["polarization.pbs"], "insertion_loss_db", "min"),
    ("to_ps", "Thermo-optic phase shifters", ["phase_shifter.thermo_optic"], "p_pi_mw", "min"),
    ("other_ps", "MEMS, phase-change and stress-optic phase shifters", ["phase_shifter"], "insertion_loss_db", "min"),
    ("mzi_mesh", "MZI meshes", ["switch_fabric.mzi_mesh"], "n_outputs", "max"),
    ("switch", "Optical switches", ["switch_fabric"], "n_outputs", "max"),
    ("mzm", "Mach-Zehnder modulators", ["modulator.mzm", "modulator.iq_mzm"], "bw3db_ghz", "max"),
    ("ring_mod", "Ring and cavity modulators", ["modulator.ring", "modulator.cavity"], "bw3db_ghz", "max"),
    ("phase_mod", "Phase modulators and EAMs", ["modulator.phase", "modulator.eam"], "bw3db_ghz", "max"),
    ("ge_pd", "Germanium photodetectors", ["photodetector.ge_waveguide"], "bw3db_ghz", "max"),
    ("iii_v_pd", "III-V photodetectors on chip", ["photodetector.iii_v_on_platform"], "bw3db_ghz", "max"),
    ("apd", "Avalanche and vertical photodiodes", ["photodetector.apd", "photodetector.vertical"], "bw3db_ghz", "max"),
    ("novel_pd", "Graphene and superconducting detectors", ["photodetector.graphene", "photodetector.snspd"], "bw3db_ghz", "max"),
    ("comb", "Microcombs", ["laser.comb"], "output_power_mw", "max"),
    ("tunable", "Tunable lasers", ["laser.tunable"], "linewidth_hz", "min"),
    ("het_laser", "Heterogeneous lasers", ["laser.heterogeneous"], "output_power_mw", "max"),
    ("dfb", "DFB lasers", ["laser.dfb"], "output_power_mw", "max"),
    ("sil", "Self-injection-locked lasers", ["laser.sil"], "linewidth_hz", "min"),
    ("laser_diode", "Laser diodes", ["laser"], "output_power_mw", "max"),
    ("rare_earth", "Rare-earth waveguide amplifiers", ["amplifier.rare_earth"], "gain_db", "max"),
    ("soa", "Semiconductor optical amplifiers", ["amplifier.soa"], "gain_db", "max"),
    ("param_amp", "Parametric amplifiers", ["amplifier.parametric"], "gain_db", "max"),
    ("shg", "Second-harmonic generators", ["frequency_converter.shg"], "conversion_efficiency_pct_per_w", "max"),
    ("mixer", "Parametric oscillators and wave mixers", ["frequency_converter"], "power_conversion_efficiency_pct", "max"),
    ("emitter", "Optical phased arrays and emitters", ["free_space_emitter"], "n_channels", "max"),
    ("isolator", "Isolators and circulators", ["nonreciprocal"], "isolation_db", "max"),
]

# Owner 2026-12-04 (supersedes the 48): 16 flashes per type, one type per bar (16 sixteenths = 2.264 s),
# 36 types per loop. Each entry merges TYPES48 keys; headline metric from the first key.
TYPES36_SPEC = [
    ("wg_straight", "Low-loss waveguides", ["wg_straight"]),
    ("wg_bend", "Waveguide bends", ["wg_bend"]),
    ("wg_transition", "Tapers and layer transitions", ["wg_transition"]),
    ("edge_coupler", "Edge couplers", ["edge_coupler"]),
    ("grating_coupler", "Grating couplers", ["grating_coupler"]),
    ("chip_coupler", "Chip-to-chip couplers and wire bonds", ["chip_coupler"]),
    ("mmi", "MMI splitters", ["mmi"]),
    ("dc", "Directional couplers and Y-branches", ["dc", "ybranch"]),
    ("crossing", "Waveguide crossings", ["crossing"]),
    ("reflector", "Reflectors", ["bragg", "mirror"]),
    ("ring", "Ring resonators", ["ring", "coupled_rings"]),
    ("disk", "Disk and wedge resonators", ["disk"]),
    ("phc", "Photonic crystal cavities", ["phc"]),
    ("ring_filter", "Ring filters", ["ring_filter"]),
    ("awg", "Arrayed waveguide gratings", ["awg"]),
    ("mzi_filter", "MZI and Bragg filters", ["mzi_filter", "cdc"]),
    ("mode", "Mode converters and multiplexers", ["mode_conv", "mdm"]),
    ("pol", "Polarization splitters and rotators", ["psr", "pbs"]),
    ("to_ps", "Thermo-optic phase shifters", ["to_ps"]),
    ("other_ps", "MEMS, phase-change and stress-optic phase shifters", ["other_ps"]),
    ("switch", "Switches and MZI meshes", ["switch", "mzi_mesh"]),
    ("mzm", "Mach-Zehnder modulators", ["mzm"]),
    ("ring_mod", "Ring and cavity modulators", ["ring_mod"]),
    ("phase_mod", "Phase modulators and EAMs", ["phase_mod"]),
    ("ge_pd", "Germanium photodetectors", ["ge_pd"]),
    ("iii_v_pd", "III-V photodetectors on chip", ["iii_v_pd"]),
    ("other_pd", "Avalanche, graphene and superconducting detectors", ["apd", "novel_pd"]),
    ("comb", "Microcombs", ["comb"]),
    ("tunable", "Tunable and self-injection-locked lasers", ["tunable", "sil"]),
    ("het_laser", "Heterogeneous lasers", ["het_laser"]),
    ("dfb", "DFB lasers", ["dfb"]),
    ("laser_diode", "Laser diodes", ["laser_diode"]),
    ("amplifier", "Optical amplifiers", ["rare_earth", "soa", "param_amp"]),
    ("freq_conv", "Frequency converters", ["shg", "mixer"]),
    ("emitter", "Optical phased arrays and emitters", ["emitter"]),
    ("isolator", "Isolators and circulators", ["isolator"]),
]
_T48 = {t[0]: t for t in TYPES48}
TYPES36 = [
    (k, label, [m for kk in keys for m in _T48[kk][2]], _T48[keys[0]][3], _T48[keys[0]][4])
    for k, label, keys in TYPES36_SPEC
]

ALLOWED_ACCESS = {"open_access", "arxiv"}
DEVICE_RE = re.compile(
    r"\b(SEM|scanning electron|micrograph|microscop\w* (image|photo)|optical (image|photo)|photograph|photo of|"
    r"false[- ]colou?r|top[- ]view image|images? of the (fabricated|device)|fabricated (device|chip|sample)|"
    r"die photo|chip photo|AFM|TEM)\b",
    re.I,
)
CAP_START = re.compile(r"^\s*(fig(ure)?\.?\s*\d+|FIG\.\s*\d+)", re.I)


def ref_dir(source_id: str) -> Path | None:
    corpus, pid = source_id.split(":", 1)
    d = ROOT / "references" / ("eo/" + pid if corpus == "eo" else pid)
    return d if (d / "source.pdf").exists() else None


def page_texts(d: Path) -> dict[int, str]:
    p = d / "text.md"
    if not p.exists():
        return {}
    out: dict[int, str] = {}
    cur = None
    for line in p.read_text(errors="replace").splitlines():
        m = re.match(r"<!-- page (\d+) -->", line)
        if m:
            cur = int(m.group(1))
            out[cur] = ""
        elif cur is not None:
            out[cur] += line + "\n"
    return out


def full_captions(text: str) -> list[str]:
    """Caption paragraphs on a page: from a 'Fig. N' line up to about 700 chars or a blank-ish break."""
    lines = text.splitlines()
    caps = []
    for i, ln in enumerate(lines):
        if CAP_START.match(ln):
            buf = []
            for ln2 in lines[i : i + 14]:
                if buf and CAP_START.match(ln2):
                    break
                buf.append(ln2.strip())
            caps.append(" ".join(buf)[:700])
    return caps


def first_authors() -> dict[str, str]:
    out: dict[str, str] = {}
    with open(ROOT / "data/people/affiliation_observations.csv") as f:
        for r in csv.DictReader(f):
            sid, _, tail = r["obs_id"].partition("#")
            if tail.startswith("a1.") and sid not in out:
                out[sid] = r["printed_name"]
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--types48", action="store_true", help="48 option-C types -> pool48/ (superseded)")
    ap.add_argument("--types36", action="store_true", help="36 one-bar types -> pool36/")
    args = ap.parse_args()
    classes = TYPES36 if args.types36 else TYPES48 if args.types48 else CLASSES
    out_dir = OUT.parent / ("pool36" if args.types36 else "pool48" if args.types48 else "pool")

    src = {r["source_id"]: r for r in csv.DictReader(open(ROOT / "data/registry/sources.csv"))}
    comps = list(csv.DictReader(open(ROOT / "data/components/components.csv")))
    metrics: dict[str, dict[str, float]] = defaultdict(dict)
    for m in csv.DictReader(open(ROOT / "data/components/component_metrics.csv")):
        try:
            v = float(m["value"])
        except ValueError:
            continue
        metrics[m["component_id"]].setdefault(m["parameter"], v)
    fa = first_authors()
    fam2cls = {f: c for c in classes for f in c[2]}

    per_cls: dict[str, dict[str, dict]] = defaultdict(dict)
    for c in comps:
        cls = fam2cls.get(c["class"]) or fam2cls.get(c["class"].split(".")[0])
        if not cls or c["row_kind"] != "fabricated":
            continue
        s = src.get(c["source_id"])
        if not s or s["access"] not in ALLOWED_ACCESS:
            continue
        key, _, _, param, direction = cls
        val = metrics[c["component_id"]].get(param)
        if key in ("resonator", "ring", "disk", "phc", "coupled_rings") and val is None:
            val = metrics[c["component_id"]].get("q_loaded")
        e = per_cls[key].setdefault(
            c["source_id"], {"source_id": c["source_id"], "components": [], "best": None}
        )
        e["components"].append({"component_id": c["component_id"], "label": c["label"], param: val})
        if val is not None and (
            e["best"] is None or (val < e["best"] if direction == "min" else val > e["best"])
        ):
            e["best"] = val

    out_dir.mkdir(parents=True, exist_ok=True)
    for key, label, _fams, param, direction in classes:
        rows = []
        for sid, e in per_cls[key].items():
            d = ref_dir(sid)
            if d is None:
                continue
            figs_path = d / "figures/figures.json"
            figs = json.loads(figs_path.read_text()) if figs_path.exists() else []
            texts = page_texts(d)
            pages = []
            for pg in sorted({f.get("page") for f in figs if f.get("kind") == "page_render"}):
                caps = [cp for cp in full_captions(texts.get(pg, "")) if DEVICE_RE.search(cp)]
                if not caps:
                    continue
                emb = [
                    {"file": f["file"], "w": f["width"], "h": f["height"]}
                    for f in figs
                    if f.get("kind") == "embedded" and f.get("page") == pg
                ]
                pages.append({"page": pg, "render": f"page_{pg:02d}.png", "captions": caps, "embedded": emb})
            if not pages:
                continue
            s = src[sid]
            rows.append(
                {
                    **e,
                    "ref_dir": str(d.relative_to(ROOT)),
                    "title": s["title"],
                    "venue": s["venue"],
                    "year": s["year"],
                    "doi": s["doi"],
                    "first_author": fa.get(sid, ""),
                    "access": s["access"],
                    "param": param,
                    "pages": pages,
                }
            )
        rows.sort(key=lambda r: (r["best"] is None, (r["best"] or 0) * (1 if direction == "min" else -1)))
        print(f"{key:15s} {label:34s} papers_with_device_image={len(rows)}")
        if not args.dry_run:
            with open(out_dir / f"{key}.jsonl", "w") as f:
                for r in rows:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
